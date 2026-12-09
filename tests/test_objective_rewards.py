from __future__ import annotations

import asyncio
import time
from pathlib import Path
from types import SimpleNamespace

import pytest
from PIL import Image, ImageDraw

from harnesses.base import ActionOutcome, HarnessObservation
from harnesses.cpu import AdaptiveExplorer, ExplorerConfig
from harnesses.rewards import (ObjectiveRewardEngine, ProgressIndicator,
    assess_change, extract_indicator)
from harnesses.hybrid import _expand_initial_progress_indicator


def indicator(**updates):
    value = {
        "indicator_id": "resources", "objective_id": "primary",
        "label": "Resource counter", "category": "resource",
        "value_type": "proportional", "region": [0, 0, 1, 1],
        "extraction_method": "color_fill", "reward_direction": "increase",
        "importance": .8, "confidence": .95,
        "applicability": "active gameplay",
        "evidence": "Public task asks the player to collect resources",
        "extraction_parameters": {"foreground_ranges": [
            {"lower": [220, 0, 0], "upper": [255, 40, 40]}]},
    }
    value.update(updates)
    return value


def frame(path: Path, red_width: int) -> None:
    image = Image.new("RGB", (100, 50), "black")
    ImageDraw.Draw(image).rectangle((0, 0, red_width - 1, 20), fill="red")
    image.save(path)


def test_indicator_definition_validates_identity_semantics_and_regions(tmp_path):
    path = tmp_path / "screen.png"
    frame(path, 10)
    parsed = ProgressIndicator.from_mapping(indicator(), observation_id="obs-1",
                                             screenshot_path=str(path))
    assert parsed.source_observation_id == "obs-1"
    assert parsed.screenshot_provenance == str(path)
    with pytest.raises(ValueError, match="region"):
        ProgressIndicator.from_mapping(indicator(region=[.9, .9, .2, .2]),
                                       observation_id="obs-1", screenshot_path=str(path))
    with pytest.raises(ValueError, match="category"):
        ProgressIndicator.from_mapping(indicator(category="evaluator_score"),
                                       observation_id="obs-1", screenshot_path=str(path))


def test_compact_discovery_indicator_adapts_attribution_fields_to_runtime_contract(tmp_path):
    """Model-facing attribution fields belong in extraction parameters, not the runtime dataclass."""
    compact = {
        "indicator_id": "battery", "label": "Battery", "category": "resource",
        "value_type": "numeric", "region": [.05, .005, .11, .035],
        "extraction_method": "numeric_ocr", "reward_direction": "decrease",
        "importance": .8, "confidence": .95, "evidence": "Visible battery counter",
        "attribution_mode": "action_dependent",
        "expected_action_kinds": ["ArrowRight", "ArrowUp"],
    }
    expanded = _expand_initial_progress_indicator(compact)
    parsed = ProgressIndicator.from_mapping(expanded, observation_id="obs-160",
                                             screenshot_path=str(tmp_path / "frame.png"))
    assert parsed.indicator_id == "battery"
    assert parsed.extraction_parameters["attribution_mode"] == "action_dependent"
    assert parsed.extraction_parameters["expected_action_kinds"] == ["ArrowRight", "ArrowUp"]


def test_cpu_color_extractor_returns_value_confidence_timestamp_region(tmp_path):
    path = tmp_path / "screen.png"
    frame(path, 20)
    definition = ProgressIndicator.from_mapping(indicator(), observation_id="discovery",
                                                 screenshot_path=str(path))
    result = extract_indicator(definition, path, observation_id="obs-2",
                               captured_at_monotonic_s=12.5, episode_id="ep", scene_id="ep:0")
    assert result.valid
    assert result.value > 0
    assert result.confidence > 0
    assert result.captured_at_monotonic_s == 12.5
    assert result.source_region == (0, 0, 100, 50)
    assert result.scene_id == "ep:0"


def test_visual_template_extraction_compares_with_discovery_screenshot(tmp_path):
    source, same, changed = (tmp_path / name for name in ("source.png", "same.png", "changed.png"))
    frame(source, 20); frame(same, 20); frame(changed, 75)
    definition = ProgressIndicator.from_mapping(indicator(extraction_method="visual_template"),
        observation_id="discovery", screenshot_path=str(source))
    matched = extract_indicator(definition, same, observation_id="same",
        captured_at_monotonic_s=1.0)
    different = extract_indicator(definition, changed, observation_id="changed",
        captured_at_monotonic_s=2.0)
    assert matched.valid and matched.value == pytest.approx(1.0)
    assert different.valid and different.value < matched.value


def test_visual_template_rejects_zero_similarity_threshold(tmp_path):
    source = tmp_path / "non_discriminative-template.png"
    frame(source, 20)
    with pytest.raises(ValueError, match="threshold must be in \\[0.75, 1\\]"):
        ProgressIndicator.from_mapping(indicator(value_type="boolean",
            extraction_method="visual_template", reward_direction="event_occurrence",
            target_value=True,
            extraction_parameters={"threshold": 0,
                "event_appearance_polarity": "beneficial"}),
            observation_id="discovery", screenshot_path=str(source))


def test_visual_template_confident_absence_is_valid_boolean_evidence(tmp_path):
    source, empty = tmp_path / "source.png", tmp_path / "empty.png"
    Image.new("RGB", (30, 30), "white").save(source)
    Image.new("RGB", (30, 30), "black").save(empty)
    definition = ProgressIndicator.from_mapping(indicator(value_type="boolean",
        extraction_method="visual_template", reward_direction="state_transition",
        target_value=True, extraction_parameters={"threshold": .9, "transition_polarity": "beneficial"}),
        observation_id="discovery", screenshot_path=str(source))
    result = extract_indicator(definition, empty, observation_id="empty", captured_at_monotonic_s=1)
    assert result.valid and result.value is False and result.confidence >= .45


@pytest.mark.parametrize("direction,previous,current,target,rng,expected", [
    ("increase", 10, 11, None, None, "beneficial"),
    ("decrease", 10, 9, None, None, "beneficial"),
    ("target", 3, 4, 5, None, "beneficial"),
    ("target_range", 1, 4, None, (3, 5), "beneficial"),
    ("state_transition", "alive", "dead", None, None, "uncertain"),
    ("event_occurrence", False, True, True, None, "beneficial"),
])
def test_reward_semantics_cover_direction_target_and_uncertainty(
        direction, previous, current, target, rng, expected):
    raw = indicator(reward_direction=direction, target_value=target, target_range=rng,
        value_type=("event" if direction == "event_occurrence" else
                    "categorical" if direction == "state_transition" else "proportional"),
        extraction_method=("visual_template" if direction in {"event_occurrence", "state_transition"} else "color_fill"),
        extraction_parameters=({"event_polarity": "beneficial"} if direction == "event_occurrence" else {}))
    definition = ProgressIndicator.from_mapping(raw, observation_id="obs", screenshot_path="screen.png")
    classification, reward, confidence, components = assess_change(
        definition, previous, current, extraction_confidence=.9, objective_relevance=1)
    assert classification == expected
    assert -1 <= reward <= 1
    assert 0 <= confidence <= 1
    assert components


def test_spatial_reward_tracks_approach_retreat_and_equal_distance():
    definition = ProgressIndicator.from_mapping(indicator(value_type="spatial",
        extraction_method="spatial_measurement", reward_direction="target",
        target_value=[.5, .4, .2, .2]), observation_id="o", screenshot_path="frame.png")
    approach = assess_change(definition, (.1, .5), (.3, .5), extraction_confidence=.9)
    retreat = assess_change(definition, (.3, .5), (.1, .5), extraction_confidence=.9)
    equal = assess_change(definition, (.3, .5), (.3, .5), extraction_confidence=.9)
    assert approach[0] == "beneficial" and approach[1] > 0
    assert retreat[0] == "detrimental" and retreat[1] < 0
    assert equal[0] == "neutral" and equal[1] == 0


def test_target_range_satisfied_values_are_neutral_and_event_disappearance_is_explicit():
    ranged = ProgressIndicator.from_mapping(indicator(reward_direction="target_range",
        target_range=[3, 6]), observation_id="o", screenshot_path="frame.png")
    assert assess_change(ranged, 4, 5, extraction_confidence=.9)[:2] == ("neutral", 0.0)
    event = ProgressIndicator.from_mapping(indicator(value_type="event", extraction_method="visual_template",
        reward_direction="event_occurrence", target_value="upgrade",
        extraction_parameters={"event_appearance_polarity": "beneficial"}),
        observation_id="o", screenshot_path="frame.png")
    assert assess_change(event, "upgrade", "absent", extraction_confidence=.9)[0] == "neutral"
    harmful_disappearance = ProgressIndicator.from_mapping(indicator(value_type="event",
        extraction_method="visual_template", reward_direction="event_occurrence", target_value="upgrade",
        extraction_parameters={"event_appearance_polarity": "beneficial",
                              "event_disappearance_polarity": "detrimental"}),
        observation_id="o", screenshot_path="frame.png")
    assert assess_change(harmful_disappearance, "upgrade", "absent", extraction_confidence=.9)[0] == "detrimental"


def test_invalid_semantic_contract_and_region_change_without_objective_meaning():
    with pytest.raises(ValueError, match="cannot extract|semantics require"):
        ProgressIndicator.from_mapping(indicator(value_type="boolean", reward_direction="increase"),
            observation_id="o", screenshot_path="frame.png")
    definition = ProgressIndicator.from_mapping(indicator(value_type="proportional",
        extraction_method="region_change", reward_direction="increase"),
        observation_id="o", screenshot_path="frame.png")
    assert assess_change(definition, .1, .8, extraction_confidence=.9)[0] == "neutral"


def test_action_dependent_indicator_requires_causal_action_semantics():
    with pytest.raises(ValueError, match="requires expected_action_ids or expected_action_kinds"):
        ProgressIndicator.from_mapping(indicator(extraction_parameters={
            "attribution_mode": "action_dependent"}),
            observation_id="discover", screenshot_path="screen.png")
    definition = ProgressIndicator.from_mapping(indicator(extraction_parameters={
        "attribution_mode": "action_dependent",
        "expected_action_kinds": ["ArrowUp", "ArrowDown"]}),
        observation_id="discover", screenshot_path="screen.png")
    assert definition.extraction_parameters["expected_action_kinds"] == ["ArrowUp", "ArrowDown"]


def test_first_applicable_event_appearance_is_attributed_and_learned(tmp_path):
    async def run():
        source, current = tmp_path / "event-template.png", tmp_path / "event-current.png"
        frame(source, 20)
        frame(current, 20)
        definition = ProgressIndicator.from_mapping(indicator(
            indicator_id="mission_complete", category="terminal", value_type="boolean",
            extraction_method="visual_template", reward_direction="event_occurrence",
            target_value=True,
            extraction_parameters={"threshold": .8, "event_value": True,
                "absence_value": False, "event_appearance_polarity": "beneficial",
                "attribution_mode": "action_dependent",
                "expected_action_kinds": ["arrow-key move"],
                "delayed_effect_window_s": 1.0},
            applicability_conditions={"lifecycle_states": ["success"]}),
            observation_id="discovery", screenshot_path=str(source))
        engine = ObjectiveRewardEngine(enabled=True, confirmation_samples=2)
        engine.register([definition])
        now = time.monotonic()
        outcome = ActionOutcome(
            actions=({"action": "press_key", "key": "ArrowDown"},),
            execution_events=({"execution_id": "exec-success", "candidate_id": "candidate-down",
                "trial_id": "trial-down", "context_key": "ctx|objective=primary",
                "state": "completed", "owner": "cpu"},),
            input_events=({"execution_id": "exec-success", "action_index": 0,
                "source_observation_id": "obs-before", "pre_action_observation_id": "obs-before",
                "trial_id": "trial-down", "candidate_id": "candidate-down",
                "action": {"action": "press_key", "key": "ArrowDown"},
                "input_dispatch_monotonic_s": now + .15,
                "input_dispatch_game_time_s": .15,
                "input_dispatch_timestamp_uncertain": False},))
        observation = HarnessObservation(1, .2, screenshot_path=current,
            episode_id="ep", observation_id="obs-event", captured_at_monotonic_s=now + .2,
            action_outcome=outcome)
        engine.record_executions(observation, scene_id="scene-1")
        engine.observe(observation, scene_id="scene-1", objective_ids={"primary"},
            lifecycle_state="success")
        await asyncio.sleep(.04)
        emitted = engine.observe(HarnessObservation(2, .3, screenshot_path=current,
            episode_id="ep", observation_id="obs-after", captured_at_monotonic_s=now + .3),
            scene_id="scene-1", objective_ids={"primary"}, lifecycle_state="success")

        event = next(item for item in emitted if item.classification == "beneficial")
        assert event.attributed_execution_ids == ("exec-success",)
        assert event.attributed_trial_ids == ("trial-down",)
        assert event.learning_eligible
        await asyncio.sleep(.04)
        engine.observe(HarnessObservation(3, .4, screenshot_path=current,
            episode_id="ep", observation_id="obs-active", captured_at_monotonic_s=now + .4),
            scene_id="scene-1", objective_ids={"primary"}, lifecycle_state="active")
        engine.observe(HarnessObservation(4, .5, screenshot_path=current,
            episode_id="ep", observation_id="obs-success-again", captured_at_monotonic_s=now + .5),
            scene_id="scene-1", objective_ids={"primary"}, lifecycle_state="success")
        await asyncio.sleep(.04)
        repeated = engine.observe(HarnessObservation(5, .6, screenshot_path=current,
            episode_id="ep", observation_id="obs-success-stable", captured_at_monotonic_s=now + .6),
            scene_id="scene-1", objective_ids={"primary"}, lifecycle_state="success")
        assert not any(item.classification == "beneficial" for item in repeated)
        explorer = AdaptiveExplorer(ExplorerConfig(objective_reward_enabled=True))
        assert explorer.apply_objective_reward(event_id=event.reward_event_id,
            candidate_id=event.candidate_id, context_key=event.context_key,
            reward=event.reward, confidence=event.confidence,
            source_observation_id=event.source_observation_id,
            measurement_confidence=event.extraction_confidence,
            indicator_confidence=event.semantic_confidence,
            objective_relevance=event.objective_relevance,
            attribution_confidence=event.attribution_confidence,
            trial_ids=event.attributed_trial_ids,
            physical_dispatch_ids=event.attributed_dispatch_ids)
        assert len(explorer.objective_reward_updates) == 1

    asyncio.run(run())


def test_temporal_tracking_attributes_one_change_to_physical_dispatch_and_deduplicates(tmp_path):
    async def run():
        engine = ObjectiveRewardEngine(enabled=True, confirmation_samples=2)
        path0, path1 = tmp_path / "f0.png", tmp_path / "f1.png"
        path2, path3 = tmp_path / "f2.png", tmp_path / "f3.png"
        for path, width in ((path0, 10), (path1, 10), (path2, 25), (path3, 25)):
            frame(path, width)
        definition = ProgressIndicator.from_mapping(indicator(extraction_parameters={
            "foreground_ranges": [{"lower": [220, 0, 0], "upper": [255, 40, 40]}],
            "attribution_mode": "action_dependent", "expected_action_ids": ["candidate-1"]}),
            observation_id="discovery", screenshot_path=str(path0))
        engine.register([definition])
        origin = time.monotonic()

        def observation(step, path, capture, outcome=None):
            return HarnessObservation(step, capture - origin, screenshot_path=path,
                episode_id="ep", observation_id=f"obs-{step}",
                captured_at_monotonic_s=capture, action_outcome=outcome)

        outputs = []
        diagnostic_outcomes = []
        for step, path in enumerate((path0, path1, path2, path3, path3)):
            capture = origin + step * .2
            outcome = None
            if step == 2:
                outcome = ActionOutcome(actions=({"action": "click"},),
                    execution_events=({"execution_id": "exec-1", "candidate_id": "candidate-1",
                                       "trial_id": "trial-1", "state": "completed"},
                                      {"execution_id": "exec-2", "candidate_id": "candidate-1",
                                       "trial_id": "trial-1", "state": "completed"}),
                    input_events=({"execution_id": "exec-1", "action_index": 0,
                                   "source_observation_id": "obs-2",
                                   "pre_action_observation_id": "obs-1",
                                   "intended_effect": "activate the target",
                                   "component_influence": {"cpu_candidate_id": "candidate-1",
                                       "strategic": {"proposal_id": "proposal-1",
                                           "action_selection_changed": True}},
                                   "input_dispatch_monotonic_s": origin + .3},
                                  {"execution_id": "exec-2", "action_index": 0,
                                   "source_observation_id": "obs-2",
                                   "component_influence": {"tactical": {
                                       "request_id": "tactical-1", "selected": True,
                                       "changed_cpu_decision": True}},
                                   "input_dispatch_monotonic_s": origin + .31}))
            obs = observation(step, path, capture, outcome)
            engine.record_executions(obs, scene_id="ep:0", context_key="scene:quiet")
            outputs.extend(engine.observe(obs, scene_id="ep:0", objective_ids={"primary"},
                                          lifecycle_state="active"))
            diagnostic_outcomes.extend(item["outcome"] for item in
                engine.last_measurement_diagnostics)
            await asyncio.sleep(.04)
        assert len(outputs) == 1
        event = outputs[0]
        assert event.classification == "beneficial"
        assert event.attributed_execution_ids == ("exec-1", "exec-2")
        assert event.attributed_dispatch_ids == ("exec-1:obs-2:action:0", "exec-2:obs-2:action:0")
        assert event.execution_type == "cpu_action"
        assert event.execution_elapsed_s is not None and event.execution_elapsed_s >= 0
        assert event.execution_terminal_state == "completed"
        assert event.candidate_id == "candidate-1"
        assert event.attributed_components == ("cpu", "tactical_llm", "strategic_llm")
        assert event.pre_action_observation_ids == ("obs-1",)
        assert event.intended_effects == ("activate the target",)
        assert event.previous_observation_id is not None
        assert event.reward_event_id
        assert len(engine.events) == 1
        assert "baseline_initialized" in diagnostic_outcomes
        assert "no_change_observed" in diagnostic_outcomes
        assert "change_confirmed" in diagnostic_outcomes

    asyncio.run(run())


def test_objective_reward_component_influence_requires_actual_decision_change():
    from harnesses.rewards import _influencing_components

    assert _influencing_components({"candidate_id": "cpu-choice", "owner": "cpu",
        "component_influence": {"cpu_candidate_id": "cpu-choice",
            "tactical": {"selected": True, "changed_cpu_decision": False},
            "strategic": {"action_selection_changed": False}}}) == {"cpu"}
    assert _influencing_components({"candidate_id": "model-choice", "owner": "cpu",
        "component_influence": {"cpu_candidate_id": "cpu-choice",
            "tactical": {"selected": True, "changed_cpu_decision": True},
            "strategic": {"action_selection_changed": True}}}) == {
                "tactical_llm", "strategic_llm"}


def test_objective_reward_semantic_kind_matches_held_directional_keys():
    from harnesses.rewards import ObjectiveRewardEngine

    assert ObjectiveRewardEngine._action_matches_expected({"action": {
        "action": "set_keys", "keys": ["ArrowRight"]}}, set(), {"arrow-key move"})


def test_objective_reward_generic_move_semantics_match_directional_inputs_only():
    from harnesses.rewards import ObjectiveRewardEngine

    assert ObjectiveRewardEngine._action_matches_expected({"action": {
        "action": "press_key", "key": "ArrowRight"}}, set(), {"move"})
    assert ObjectiveRewardEngine._action_matches_expected({"action": {
        "action": "press_key", "key": "ArrowRight"}}, set(), {"arrow_key_step"})
    assert ObjectiveRewardEngine._action_matches_expected({"action": {
        "action": "set_keys", "keys": ["ArrowUp", "ArrowLeft"]}}, set(),
        {"directional movement"})
    assert not ObjectiveRewardEngine._action_matches_expected({"action": {
        "action": "press_key", "key": "Space"}}, set(), {"move"})
    assert not ObjectiveRewardEngine._action_matches_expected({"action": {
        "action": "click", "x": 0.5, "y": 0.5}}, set(), {"move"})


def test_objective_reward_matches_discovered_canonical_action_kind():
    from harnesses.rewards import ObjectiveRewardEngine

    assert ObjectiveRewardEngine._action_matches_expected({"action": {
        "action": "press_key", "key": "ArrowDown"}}, set(),
        {"press_key:ArrowDown"})


def test_reward_remains_unattributed_when_two_physical_actions_are_eligible(tmp_path):
    async def run():
        engine = ObjectiveRewardEngine(enabled=True, confirmation_samples=2)
        paths = [tmp_path / f"ambiguous-{index}.png" for index in range(5)]
        for path, width in zip(paths, (10, 10, 25, 25, 25)):
            frame(path, width)
        definition = ProgressIndicator.from_mapping(indicator(extraction_parameters={
            "foreground_ranges": [{"lower": [220, 0, 0], "upper": [255, 40, 40]}],
            "attribution_mode": "action_dependent",
            "expected_action_ids": ["click-candidate", "key-candidate"]}),
            observation_id="discovery", screenshot_path=str(paths[0]))
        engine.register([definition])
        origin = time.monotonic()
        def obs(step, capture, outcome=None):
            return HarnessObservation(step, capture-origin, screenshot_path=paths[step],
                episode_id="ep", observation_id=f"obs-{step}", captured_at_monotonic_s=capture,
                action_outcome=outcome)
        emitted = []
        for step in range(5):
            capture = origin + step * .2
            outcome = None
            if step == 2:
                outcome = ActionOutcome(actions=({"action": "click"}, {"action": "press_key"}),
                    execution_events=({"execution_id": "exec", "state": "completed"},),
                    input_events=({"execution_id": "exec", "action_index": 0,
                        "event_id": "d1", "candidate_id": "click-candidate",
                        "input_dispatch_monotonic_s": origin + .31},
                        {"execution_id": "exec", "action_index": 1,
                         "event_id": "d2", "candidate_id": "key-candidate",
                         "input_dispatch_monotonic_s": origin + .32}))
            current = obs(step, capture, outcome)
            engine.record_executions(current, scene_id="ep:0")
            emitted.extend(engine.observe(current, scene_id="ep:0", lifecycle_state="active"))
            await asyncio.sleep(.04)
        assert len(emitted) == 1
        assert emitted[0].attributed_execution_ids == ()
        assert emitted[0].candidate_id is None
        assert emitted[0].attribution_confidence == 0
    asyncio.run(run())


@pytest.mark.parametrize("uncertain_step", [1, 2, 3])
def test_uncertain_baseline_change_or_confirmation_time_keeps_reward_unattributed(
        tmp_path, uncertain_step):
    async def run():
        engine = ObjectiveRewardEngine(enabled=True, confirmation_samples=2)
        paths = [tmp_path / f"uncertain-{uncertain_step}-{i}.png" for i in range(5)]
        for path, width in zip(paths, (10, 10, 25, 25, 25)):
            frame(path, width)
        engine.register([ProgressIndicator.from_mapping(indicator(extraction_parameters={
            "foreground_ranges": [{"lower": [220, 0, 0], "upper": [255, 40, 40]}],
            "attribution_mode": "action_dependent", "expected_action_ids": ["candidate"]}),
            observation_id="discovery", screenshot_path=str(paths[0]))])
        original_extract = engine._extract
        async def lower_confidence(*args, **kwargs):
            from dataclasses import replace
            return replace(await original_extract(*args, **kwargs), confidence=.7)
        engine._extract = lower_confidence
        origin = time.monotonic()
        events = []
        for step, path in enumerate(paths):
            capture = origin + step * .2
            outcome = None
            if step == 2:
                outcome = ActionOutcome(actions=({"action": "click"},),
                    execution_events=({"execution_id": "exec", "candidate_id": "candidate",
                        "trial_id": "trial", "state": "completed"},),
                    input_events=({"execution_id": "exec", "action_index": 0,
                        "candidate_id": "candidate", "trial_id": "trial",
                        "input_dispatch_monotonic_s": capture - .01},))
            obs = HarnessObservation(step, capture-origin, screenshot_path=path,
                episode_id="ep", observation_id=f"obs-{step}", captured_at_monotonic_s=capture,
                capture_timestamp_uncertain=step == uncertain_step, action_outcome=outcome)
            engine.record_executions(obs, scene_id="ep:0")
            events.extend(engine.observe(obs, scene_id="ep:0", objective_ids={"primary"},
                lifecycle_state="active"))
            await asyncio.sleep(.035)
        reward = next(event for event in events if event.classification == "beneficial")
        assert reward.source_observation_id
        assert reward.attributed_execution_ids == ()
        assert reward.attribution_confidence == 0
        assert reward.learning_eligible is False
    asyncio.run(run())


def test_held_input_overlapping_measurement_interval_can_be_attributed(tmp_path):
    async def run():
        engine = ObjectiveRewardEngine(enabled=True, confirmation_samples=2)
        paths = [tmp_path / f"held-{i}.png" for i in range(5)]
        for path, width in zip(paths, (10, 10, 25, 25, 25)):
            frame(path, width)
        engine.register([ProgressIndicator.from_mapping(indicator(extraction_parameters={
            "foreground_ranges": [{"lower": [220, 0, 0], "upper": [255, 40, 40]}],
            "attribution_mode": "held_input", "expected_action_kinds": ["set_keys"]}),
            observation_id="discovery", screenshot_path=str(paths[0]))])
        origin = time.monotonic()
        events = []
        for step, path in enumerate(paths):
            capture = origin + step * .2
            outcome = None
            if step == 2:
                outcome = ActionOutcome(actions=({"action": "set_keys"},),
                    execution_events=({"execution_id": "held", "candidate_id": "candidate",
                        "trial_id": "trial", "state": "running"},),
                    input_events=({"execution_id": "held", "action_index": 0,
                        "candidate_id": "candidate", "trial_id": "trial",
                        "held_keys": ["Space"], "input_dispatch_monotonic_s": origin - 5},))
            obs = HarnessObservation(step, capture-origin, screenshot_path=path,
                episode_id="ep", observation_id=f"obs-{step}", captured_at_monotonic_s=capture,
                action_outcome=outcome)
            engine.record_executions(obs, scene_id="ep:0")
            events.extend(engine.observe(obs, scene_id="ep:0", objective_ids={"primary"},
                lifecycle_state="active"))
            await asyncio.sleep(.035)
        event = next(item for item in events if item.classification == "beneficial")
        assert event.attributed_execution_ids == ("held",)
        assert event.attributed_dispatch_ids
    asyncio.run(run())


def test_objective_reward_attribution_matches_expected_control_key_in_action_kinds(tmp_path):
    async def run():
        engine = ObjectiveRewardEngine(enabled=True, confirmation_samples=2)
        paths = [tmp_path / f"expected-control-{i}.png" for i in range(5)]
        for path, width in zip(paths, (10, 10, 25, 25, 25)):
            frame(path, width)
        engine.register([ProgressIndicator.from_mapping(indicator(extraction_parameters={
            "foreground_ranges": [{"lower": [220, 0, 0], "upper": [255, 40, 40]}],
            "attribution_mode": "action_dependent",
            # Compact discovery can return an action-specific canonical kind;
            # attribution must match the kind and control as one identity.
            "expected_action_kinds": ["press_key:ArrowRight"]}),
            observation_id="discovery", screenshot_path=str(paths[0]))])
        origin = time.monotonic()
        rewards = []
        for step, path in enumerate(paths):
            outcome = None
            if step == 2:
                outcome = ActionOutcome(actions=({"action": "press_key", "key": "ArrowRight"},),
                    execution_events=({"execution_id": "exec-arrow", "candidate_id": "right",
                        "trial_id": "trial-arrow", "context_key": "scene|active",
                        "state": "completed"},),
                    input_events=({"execution_id": "exec-arrow", "action_index": 0,
                        "candidate_id": "right", "trial_id": "trial-arrow",
                        "action": {"action": "press_key", "key": "ArrowRight"},
                        "input_dispatch_monotonic_s": origin + .39},))
            obs = HarnessObservation(step, step * .2, screenshot_path=path,
                episode_id="ep", observation_id=f"control-{step}",
                captured_at_monotonic_s=origin + step * .2, action_outcome=outcome)
            engine.record_executions(obs, scene_id="ep:0")
            rewards.extend(engine.observe(obs, scene_id="ep:0", objective_ids={"primary"},
                lifecycle_state="active"))
            await asyncio.sleep(.04)
        event = next(item for item in rewards if item.classification == "beneficial")
        assert event.attributed_execution_ids == ("exec-arrow",)
        assert event.candidate_id == "right"
        assert event.learning_eligible
    asyncio.run(run())


def test_official_frame_clock_supports_attribution_when_host_capture_time_is_uncertain(tmp_path):
    async def run():
        engine = ObjectiveRewardEngine(enabled=True, confirmation_samples=2)
        paths = [tmp_path / f"frame-clock-{i}.png" for i in range(5)]
        for path, width in zip(paths, (10, 10, 25, 25, 25)):
            frame(path, width)
        definition = ProgressIndicator.from_mapping(indicator(extraction_parameters={
            "foreground_ranges": [{"lower": [220, 0, 0], "upper": [255, 40, 40]}],
            "attribution_mode": "action_dependent", "expected_action_ids": ["right"]}),
            observation_id="discover", screenshot_path=str(paths[0]))
        engine.register([definition])
        origin = time.monotonic()
        rewards = []
        for step, path in enumerate(paths):
            outcome = None
            if step == 2:
                outcome = ActionOutcome(actions=({"action": "press_key", "key": "ArrowRight"},),
                    execution_events=({"execution_id": "exec-frame", "candidate_id": "right",
                        "trial_id": "trial-frame", "context_key": "scene|active",
                        "state": "completed"},),
                    input_events=({"execution_id": "exec-frame", "action_index": 0,
                        "candidate_id": "right", "trial_id": "trial-frame",
                        "input_dispatch_monotonic_s": origin + .31,
                        "input_dispatch_game_time_s": .31,
                        "input_dispatch_timestamp_uncertain": False},))
            obs = HarnessObservation(step, step * .2, screenshot_path=path,
                episode_id="ep", observation_id=f"frame-{step}",
                captured_at_monotonic_s=origin + step * .2,
                capture_timestamp_uncertain=True, action_outcome=outcome)
            engine.record_executions(obs, scene_id="ep:0")
            rewards.extend(engine.observe(obs, scene_id="ep:0", objective_ids={"primary"},
                lifecycle_state="active"))
            await asyncio.sleep(.04)
        event = next(item for item in rewards if item.classification == "beneficial")
        assert event.attributed_execution_ids == ("exec-frame",)
        assert event.attributed_dispatch_ids == ("exec-frame:frame-2:action:0",)
        assert event.learning_eligible is True
    asyncio.run(run())


@pytest.mark.parametrize(("second_candidate", "grouped"), [
    ("follow-target", True), ("different-candidate", False)])
def test_multiple_trial_reward_attribution_requires_one_stable_candidate(
        tmp_path, second_candidate, grouped):
    async def run():
        engine = ObjectiveRewardEngine(enabled=True, confirmation_samples=2)
        paths = [tmp_path / f"same-candidate-{index}.png" for index in range(5)]
        for path, width in zip(paths, (10, 10, 10, 25, 25)):
            frame(path, width)
        definition = ProgressIndicator.from_mapping(indicator(extraction_parameters={
            "foreground_ranges": [{"lower": [220, 0, 0], "upper": [255, 40, 40]}],
            "attribution_mode": "action_dependent", "expected_action_ids": [
                "follow-target", "different-candidate"],
            "delayed_effect_window_s": 1.0}), observation_id="discover",
            screenshot_path=str(paths[0]))
        engine.register([definition])
        origin = time.monotonic()
        rewards = []
        for step, path in enumerate(paths):
            outcome = None
            if step in {2, 3}:
                suffix = step
                candidate_id = "follow-target" if step == 2 else second_candidate
                outcome = ActionOutcome(
                    actions=({"action": "press_key", "key": "ArrowRight"},),
                    execution_events=({"execution_id": f"exec-{suffix}",
                        "candidate_id": candidate_id, "trial_id": f"trial-{suffix}",
                        # A stable behavior can span a legitimate context
                        # refinement (for example, target movement or resource
                        # level changes) between short physical trials.
                        "context_key": f"scene|objective={'collect' if step == 2 else 'resource-low'}",
                        "state": "completed"},),
                    input_events=({"execution_id": f"exec-{suffix}", "action_index": 0,
                        "candidate_id": candidate_id, "trial_id": f"trial-{suffix}",
                        "context_key": f"scene|objective={'collect' if step == 2 else 'resource-low'}",
                        "action": {"action": "press_key", "key": "ArrowRight"},
                        "input_dispatch_monotonic_s": origin + (step - 1) * .2 + .11,
                        "input_dispatch_game_time_s": (step - 1) * .2 + .11,
                        "input_dispatch_timestamp_uncertain": False},))
            observation = HarnessObservation(step, step * .2, screenshot_path=path,
                episode_id="ep", observation_id=f"seq-{step}",
                captured_at_monotonic_s=origin + step * .2,
                capture_timestamp_uncertain=True, action_outcome=outcome)
            engine.record_executions(observation, scene_id="ep:0")
            rewards.extend(engine.observe(observation, scene_id="ep:0",
                objective_ids={"primary"}, lifecycle_state="active"))
            await asyncio.sleep(.04)
        event = next(item for item in rewards if item.classification == "beneficial")
        if grouped:
            assert event.candidate_id == "follow-target"
            assert set(event.attributed_execution_ids) == {"exec-2", "exec-3"}
            assert set(event.attributed_trial_ids) == {"trial-2", "trial-3"}
            assert len(event.attributed_dispatch_ids) == 2
            assert event.attribution_confidence > 0
            assert event.learning_eligible
            assert event.context_key is None
            assert set(event.attributed_context_keys) == {
                "scene|objective=collect", "scene|objective=resource-low"}
            explorer = AdaptiveExplorer(ExplorerConfig(objective_reward_enabled=True))
            assert explorer.apply_objective_reward(event_id=event.reward_event_id,
                candidate_id=event.candidate_id, context_key=event.context_key,
                reward=event.reward, confidence=event.confidence,
                source_observation_id=event.source_observation_id,
                measurement_confidence=event.extraction_confidence,
                indicator_confidence=event.semantic_confidence,
                objective_relevance=event.objective_relevance,
                attribution_confidence=event.attribution_confidence,
                trial_ids=event.attributed_trial_ids,
                physical_dispatch_ids=event.attributed_dispatch_ids,
                context_keys=event.attributed_context_keys)
            assert all(explorer.objective_reward_stats[(context,
                "follow-target")][1] > 0 for context in event.attributed_context_keys)
        else:
            assert event.candidate_id is None
            assert event.attributed_execution_ids == ()
            assert event.attribution_confidence == 0
            assert not event.learning_eligible
    asyncio.run(run())


def test_passive_indicator_progress_does_not_reinforce_nearby_cpu_action(tmp_path):
    async def run():
        engine = ObjectiveRewardEngine(enabled=True, confirmation_samples=2)
        paths = [tmp_path / f"passive-{i}.png" for i in range(5)]
        for path, width in zip(paths, (10, 10, 25, 25, 25)):
            frame(path, width)
        definition = ProgressIndicator.from_mapping(indicator(extraction_parameters={
            "foreground_ranges": [{"lower": [220, 0, 0], "upper": [255, 40, 40]}],
            "attribution_mode": "passive"}), observation_id="discovery",
            screenshot_path=str(paths[0]))
        engine.register([definition])
        origin = time.monotonic()
        result = []
        for step, path in enumerate(paths):
            outcome = None
            if step == 2:
                outcome = ActionOutcome(actions=({"action": "press_key", "key": "Space"},),
                    execution_events=({"execution_id": "exec", "candidate_id": "space",
                        "trial_id": "trial", "context_key": "scene|quiet", "state": "completed"},),
                    input_events=({"execution_id": "exec", "candidate_id": "space",
                        "source_observation_id": "o2", "input_dispatch_monotonic_s": origin+.31},))
            obs = HarnessObservation(step, step*.2, screenshot_path=path,
                episode_id="ep", observation_id=f"o{step}",
                captured_at_monotonic_s=origin+step*.2, action_outcome=outcome)
            engine.record_executions(obs, scene_id="ep:0")
            result.extend(engine.observe(obs, scene_id="ep:0", objective_ids={"primary"},
                lifecycle_state="active"))
            await asyncio.sleep(.04)
        assert result and result[0].classification == "beneficial"
        assert not result[0].attributed_execution_ids
        assert not result[0].learning_eligible
    asyncio.run(run())


def test_gradual_numeric_progress_accumulates_against_confirmed_baseline(tmp_path):
    async def run():
        engine = ObjectiveRewardEngine(enabled=True, confirmation_samples=2)
        widths = (10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 20, 20)
        paths = [tmp_path / f"gradual-{i}.png" for i in range(len(widths))]
        for path, width in zip(paths, widths): frame(path, width)
        definition = ProgressIndicator.from_mapping(indicator(extraction_parameters={
            "foreground_ranges": [{"lower": [220, 0, 0], "upper": [255, 40, 40]}],
            "value_tolerance": .025, "attribution_mode": "passive"}),
            observation_id="discovery", screenshot_path=str(paths[0]))
        engine.register([definition])
        origin = time.monotonic(); events = []
        for step, path in enumerate(paths):
            obs = HarnessObservation(step, step*.2, screenshot_path=path,
                episode_id="ep", observation_id=f"g{step}",
                captured_at_monotonic_s=origin+step*.2)
            events.extend(engine.observe(obs, scene_id="scene", objective_ids={"primary"},
                lifecycle_state="active"))
            await asyncio.sleep(.04)
        assert len(events) == 1
        assert events[0].previous_value < events[0].current_value
    asyncio.run(run())


def test_scene_transition_resets_indicator_baseline_without_reward(tmp_path):
    async def run():
        engine = ObjectiveRewardEngine(enabled=True)
        one, two = tmp_path / "one.png", tmp_path / "two.png"
        frame(one, 10); frame(two, 30)
        definition = ProgressIndicator.from_mapping(indicator(), observation_id="d",
                                                     screenshot_path=str(one))
        engine.register([definition])
        now = time.monotonic()
        for step, (path, scene) in enumerate(((one, "s1"), (two, "s2"), (two, "s2"))):
            obs = HarnessObservation(step, step * .2, screenshot_path=path,
                episode_id="ep", observation_id=f"o{step}",
                captured_at_monotonic_s=now + step * .2)
            result = engine.observe(obs, scene_id=scene, lifecycle_state="active")
            await asyncio.sleep(.04)
            assert not result
        assert not engine.events
    asyncio.run(run())


def test_cpu_learning_applies_objective_component_once_and_changes_preferences():
    explorer = AdaptiveExplorer(ExplorerConfig(objective_reward_enabled=True))
    explorer.candidates = [
        {"action": "left"}, {"action": "right"},
    ]
    first = explorer._action_id(0, explorer.candidates[0])
    second = explorer._action_id(1, explorer.candidates[1])
    explorer.stats[("scene", first)] = [.5, 1]
    explorer.stats[("scene", second)] = [.5, 1]
    explorer.rng.seed(1)
    baseline, _ = explorer._select("scene", force_explore=False)
    baseline_id = explorer._action_id(baseline, explorer.candidates[baseline])
    assert explorer.apply_objective_reward(event_id="reward-1", candidate_id=baseline_id,
        context_key="scene", reward=-1, confidence=.9, source_observation_id="obs-2",
        trial_ids=("trial-1",), physical_dispatch_ids=("dispatch-1",))
    assert not explorer.apply_objective_reward(event_id="reward-1", candidate_id=baseline_id,
        context_key="scene", reward=-1, confidence=.9, source_observation_id="obs-2",
        trial_ids=("trial-1",), physical_dispatch_ids=("dispatch-1",))
    explorer.rng.seed(1)
    selected, _ = explorer._select("scene", force_explore=False)
    assert selected != baseline
    assert len(explorer.objective_reward_updates) == 1


def test_reward_pipeline_has_no_evaluator_state_interface():
    observation_fields = set(HarnessObservation.__dataclass_fields__)
    assert "evaluator_score" not in observation_fields
    assert "score_reader" not in ObjectiveRewardEngine.__init__.__code__.co_varnames


def test_reward_engine_clears_measurement_evidence_when_no_indicators_are_registered():
    engine = ObjectiveRewardEngine(enabled=True)
    engine.last_measurements = [SimpleNamespace(observation_id="old")]
    observation = HarnessObservation(1, .2, screenshot_path="frame.jpg",
        episode_id="ep", observation_id="current")

    engine.observe(observation, scene_id="scene", lifecycle_state="active")

    assert engine.last_measurements == []


def test_uncertain_lifecycle_measures_only_with_indicator_specific_visible_anchor(tmp_path):
    async def run():
        paths = [tmp_path / f"uncertain-{i}.png" for i in range(3)]
        for path, width in zip(paths, (18, 18, 28)):
            frame(path, width)
        raw = indicator(applicability_conditions={
            "lifecycle_states": ["active"], "required_anchors": ["Score HUD"],
            "uncertain_state_anchors": ["Score HUD"]})
        definition = ProgressIndicator.from_mapping(raw, observation_id="discover",
            screenshot_path=str(paths[0]))
        engine = ObjectiveRewardEngine(enabled=True, confirmation_samples=1)
        engine.register([definition])
        origin = time.monotonic()
        no_anchor = HarnessObservation(0, 0, screenshot_path=paths[0], episode_id="ep",
            observation_id="uncertain-0", captured_at_monotonic_s=origin)
        engine.observe(no_anchor, scene_id="s", objective_ids={"primary"},
            lifecycle_state="uncertain")
        assert engine.last_skips[0]["reason"] == "lifecycle_state_not_applicable:uncertain"
        assert engine.last_skips[0]["required_anchors"] == ["Score HUD"]
        assert engine.last_skips[0]["visible_anchors"] == []

        for step, path in enumerate(paths[1:], 1):
            obs = HarnessObservation(step, step * .2, screenshot_path=path, episode_id="ep",
                observation_id=f"uncertain-{step}", captured_at_monotonic_s=origin + step * .2)
            engine.observe(obs, scene_id="s", objective_ids={"primary"},
                lifecycle_state="uncertain", visible_anchors={"Score: 12"})
            await asyncio.sleep(.05)
        assert engine.metrics["scheduled"] >= 1
        assert engine.metrics["valid_measurements"] >= 1
        assert not engine.last_skips

    asyncio.run(run())


def test_uncertain_lifecycle_accepts_all_required_anchors_without_override():
    definition = ProgressIndicator.from_mapping(indicator(applicability_conditions={
        "lifecycle_states": ["active"], "required_anchors": ["Score HUD", "Health bar"]}),
        observation_id="discover", screenshot_path="fixture.png")
    engine = ObjectiveRewardEngine(enabled=True)
    assert engine._applicability_reason(definition, scene_id=None,
        lifecycle_state="uncertain", objective_ids={"primary"},
        visible_anchors={"Score: 12", "Health bar: 3/5"}, has_screenshot=True) is None
    assert engine._applicability_reason(definition, scene_id=None,
        lifecycle_state="uncertain", objective_ids={"primary"},
        visible_anchors={"Score: 12"}, has_screenshot=True) == "lifecycle_state_not_applicable:uncertain"


def test_indicator_inapplicability_timer_starts_when_existing_value_is_none(tmp_path):
    path = tmp_path / "not-applicable.png"
    frame(path, 18)
    definition = ProgressIndicator.from_mapping(indicator(applicability_conditions={
        "lifecycle_states": ["active"]}), observation_id="discover", screenshot_path=str(path))
    engine = ObjectiveRewardEngine(enabled=True)
    engine.register([definition])
    engine.extraction_health[definition.indicator_id]["last_inapplicable_at"] = None
    now = time.monotonic()
    obs = HarnessObservation(0, 0, screenshot_path=path, episode_id="ep",
        observation_id="title", captured_at_monotonic_s=now)
    engine.observe(obs, scene_id="s", objective_ids={"primary"}, lifecycle_state="title")
    assert engine.extraction_health[definition.indicator_id]["last_inapplicable_at"] is not None
    assert engine.extraction_health[definition.indicator_id]["last_inapplicable_at"] >= now


def test_reward_reset_preserves_skip_reason_counter_shape(tmp_path):
    path = tmp_path / "not-applicable-after-reset.png"
    frame(path, 18)
    definition = ProgressIndicator.from_mapping(indicator(applicability_conditions={
        "lifecycle_states": ["active"]}), observation_id="discover", screenshot_path=str(path))
    engine = ObjectiveRewardEngine(enabled=True)
    engine.register([definition])
    engine.reset()
    engine.register([definition])
    obs = HarnessObservation(0, 0, screenshot_path=path, episode_id="ep",
        observation_id="title", captured_at_monotonic_s=time.monotonic())

    engine.observe(obs, scene_id="s", objective_ids={"primary"}, lifecycle_state="title")

    assert engine.metrics["skip_reasons"] == {"lifecycle_state_not_applicable:title": 1}


def test_required_anchors_gate_uncertain_states_and_alternatives_use_token_matches(tmp_path):
    from harnesses.rewards import ObjectiveRewardEngine
    path = tmp_path / "anchors.png"; frame(path, 10)
    definition = ProgressIndicator.from_mapping(indicator(applicability_conditions={
        "lifecycle_states": ["active", "uncertain"],
        "required_anchors": ["health bar", "score counter"],
        "uncertain_state_anchors": ["gameplay indicator"],
        "any_anchors": ["battery icon", "energy meter"]}),
        observation_id="obs", screenshot_path=str(path))
    engine = ObjectiveRewardEngine(enabled=True)
    kwargs = dict(scene_id="s", lifecycle_state="active", objective_ids={"primary"},
        has_screenshot=True)
    required_only = ProgressIndicator.from_mapping(indicator(applicability_conditions={
        "lifecycle_states": ["active"],
        "required_anchors": ["health bar", "score counter"]}),
        observation_id="obs", screenshot_path=str(path))
    assert engine._applicability_reason(required_only, **kwargs,
        visible_anchors=set()) is None  # confirmed active; region extraction is OCR-independent
    uncertain_kwargs = {**kwargs, "lifecycle_state": "uncertain"}
    assert engine._applicability_reason(definition, **uncertain_kwargs,
        visible_anchors={"gameplay indicator", "health bar", "score counter", "battery icon"}) is None
    assert engine._applicability_reason(definition, **kwargs,
        visible_anchors={"health bar", "battery icon"}) is None
    assert engine._applicability_reason(definition, **uncertain_kwargs,
        visible_anchors={"gameplay indicator", "battery icon"}) == "required_visual_anchor_missing"
    assert engine._applicability_reason(definition, **kwargs,
        visible_anchors={"health bar", "score counter", "batteries backup"}) is None
    assert engine._applicability_reason(definition,
        **{**kwargs, "lifecycle_state": "uncertain"},
        visible_anchors={"gameplay indicator", "health bar", "score counter"}) == (
            "alternative_visual_anchor_missing")
    assert not engine._anchor_matches({"score"}, {"scoreboard"})


def test_numeric_ocr_parses_ratio_and_respects_configured_format(monkeypatch):
    from types import SimpleNamespace
    import harnesses.rewards as rewards

    monkeypatch.setattr(rewards.shutil, "which", lambda _: "/usr/bin/tesseract")
    row = "5\t1\t1\t1\t1\t1\t0\t0\t10\t10\t90\t3/5"
    monkeypatch.setattr(rewards.subprocess, "run", lambda *args, **kwargs:
        SimpleNamespace(stdout=("level\tpage\tblock\tpar\tline\tword\tleft\ttop\twidth\theight\tconf\ttext\n"+row).encode(), returncode=0))
    value, confidence = rewards._ocr_value(Image.new("RGB", (32, 16), "white"),
                                            {"numeric_format": "ratio"})
    assert value == .6
    assert confidence == .9


def test_numeric_ocr_explicitly_requests_tsv_output(monkeypatch):
    import harnesses.rewards as rewards

    monkeypatch.setattr(rewards.shutil, "which", lambda _: "/usr/bin/tesseract")
    rows = [
        "1\t1\t0\t0\t0\t0\t0\t0\t32\t16\t-1\t",
        "2\t1\t1\t0\t0\t0\t0\t0\t32\t16\t-1\t",
        "3\t1\t1\t1\t0\t0\t0\t0\t32\t16\t-1\t",
        "4\t1\t1\t1\t1\t0\t0\t0\t32\t16\t-1\t",
        "5\t1\t1\t1\t1\t1\t0\t0\t10\t10\t90\t7",
    ]
    tsv = ("level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext\n" + "\n".join(rows))
    captured = {}

    def run(command, **kwargs):
        captured["command"] = command
        return SimpleNamespace(stdout=tsv.encode(), returncode=0)

    monkeypatch.setattr(rewards.subprocess, "run", run)
    value, confidence = rewards._ocr_value(Image.new("RGB", (32, 16), "white"))

    assert "tessedit_create_tsv=1" in captured["command"]
    assert not any("tessedit_char_whitelist" in str(arg) for arg in captured["command"])
    assert value == 7
    assert confidence == .9
