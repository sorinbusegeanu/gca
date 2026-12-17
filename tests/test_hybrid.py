from __future__ import annotations

import asyncio
import json
import time
import pytest
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace
from tempfile import TemporaryDirectory

from PIL import Image

from catalog.models import load_model
from agents.codecs import chat_tool_arguments, parse_qwen_action
from agents.backends import HttpChatBackend
from agents.types import ContextEntry, Observation
from harnesses.actions import ActionContract, ActionPlan
from harnesses.base import Decision, HarnessContext, HarnessObservation
from harnesses.cpu import AdaptiveExplorer
from harnesses.hybrid import (HybridHarness, parse_guidance,
                              parse_macro_first_response, parse_strategic_response,
                              validate_compact_response, structured_response_schema,
                              COMPACT_RESPONSE_SCHEMA_VERSION, V6_RESPONSE_SCHEMA,
                              _request_audit_payload, _context_size_metrics)
from harnesses.macros import compile_action_program
from harnesses.runtime import (ControllerProposal, StrategicGuidance,
                               StrategicProposal, StrategicRequest)
from gca.gga import load_practice_games
from gca.gga_benchmark import _game_context


def test_tactical_request_context_uses_recent_confirmed_dispatches_when_effects_are_missing():
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching", objective_initialization_reasoning_effort="low")
    event = {
        "event": "keydown", "execution_id": "execution-1", "action_index": 0,
        "physical_dispatch_id": "dispatch-1", "candidate_id": "candidate-right",
        "action": {"action": "press_key", "key": "ArrowRight", "duration": .05},
        "input_dispatch_monotonic_s": 10.0,
    }
    outcome = SimpleNamespace(input_events=(event,))
    harness._record_tactical_dispatches(SimpleNamespace(action_outcome=outcome))
    harness._record_tactical_dispatches(SimpleNamespace(action_outcome=outcome))
    harness.last_trace = {"action_effects": []}

    recent = harness._recent_tactical_action_context()

    assert len(recent) == 1
    assert "ArrowRight" in recent[0]
    assert "effect not yet assessed" in recent[0]
    assert "execution-1" in recent[0]


def test_tactical_behavior_metadata_survives_cpu_arbitration_context():
    explorer = AdaptiveExplorer()
    explorer.set_tactical_recommendation("action:right", weight=.2,
        authority="preferred", behavior="approach exit", target_id="exit-2",
        expected_effect="player moves closer to exit")
    assert explorer._tactical_behavior == {
        "behavior": "approach exit", "target_id": "exit-2",
        "expected_effect": "player moves closer to exit"}


def test_fresh_coaching_goal_is_not_replaced_by_stale_objective_claim():
    from harnesses.hybrid import _coaching_sub_objective

    objective_model = {"primary": {"text": "Complete the maze"},
        "intermediate": [{"id": "start", "claim": {"text": "Begin the run"}}],
        "current_id": "start"}

    assert _coaching_sub_objective("Gather the visible nutrient", objective_model) == (
        "Gather the visible nutrient")
    assert _coaching_sub_objective("", objective_model) == "Begin the run"


def test_tactical_submission_separates_public_goal_from_full_controls(tmp_path):
    from dataclasses import replace

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching", objective_initialization_reasoning_effort="low")
    description = "Traverse the level and collect resources."
    controls = "Press a key to start; use arrows. Every move costs energy."
    harness._harness_context = HarnessContext(
        game_id="test", game=SimpleNamespace(game_rules=description,
            player=SimpleNamespace(context=SimpleNamespace(control_notes=controls))),
        task=SimpleNamespace(task_prompt=f"{description}\nControls: {controls}"),
        action_contract=ActionContract())
    harness.capabilities = replace(harness.capabilities, tactical_vlm=True)
    harness.scene_id = "scene"
    harness.strategic_state = {"provisional_objective": {
        "text": f"{description} {description} Controls: {controls}"}}
    harness._proposal = None
    harness._current_entity_evidence = lambda: []
    harness._stored_tactical_guidance = lambda _scene: None
    harness._applicable_active_strategy = lambda _scene: None
    harness.mechanics_memory.prioritize = lambda **_kwargs: ()
    harness.explorer.action_candidates = lambda: [
        {"id": "down", "action": {"action": "press_key", "key": "ArrowDown"}}]
    captured = {}
    harness.tactical_worker = SimpleNamespace(
        submit=lambda observation, **kwargs: captured.update(kwargs), metrics={})
    observation = HarnessObservation(step_index=1, t=.2, screenshot_path=tmp_path / "frame.png",
        episode_id="episode", observation_id="episode:1",
        visual_frame=SimpleNamespace(frame_id=1, captured_at_monotonic_s=1.0))

    harness._submit_tactical_request(observation,
        SimpleNamespace(candidate_id="down"), "scene", "down")

    assert captured["objective"] == description
    assert captured["controls"] == controls


def test_context_size_metrics_report_components_and_attached_image_bytes(tmp_path):
    image = tmp_path / "context.jpg"
    Image.new("RGB", (12, 10), "black").save(image)
    entries = (
        ContextEntry(type="text", role="user", text="instructions", field="public_instructions"),
        ContextEntry(type="text", role="user", text="candidate list", field="cpu_candidates"),
        ContextEntry(type="image", role="user", image_path=str(image), field="current_screenshot"),
    )

    metrics = _context_size_metrics(entries, "system prompt", {"type": "object"})

    assert metrics["context_text_chars"] == len("instructions") + len("candidate list")
    assert metrics["context_total_tokens"] >= metrics["context_text_input_tokens"]
    assert metrics["context_capacity"] == 8192
    assert 0 < metrics["context_utilization"] < 1
    assert metrics["context_component_bytes"]["public_instructions"] == len(b"instructions")
    assert metrics["context_component_bytes"]["cpu_candidates"] == len(b"candidate list")
    assert metrics["context_component_bytes"]["current_screenshot:image_bytes"] == image.stat().st_size
    assert metrics["context_system_prompt_bytes"] == len(b"system prompt")
    assert metrics["context_schema_bytes"] == len(b'{"type":"object"}')


def test_entity_discovery_request_retains_source_pointer_after_observation_compaction():
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching", objective_initialization_reasoning_effort="low")
    harness._game = SimpleNamespace(width=1600, height=900, player=None)
    harness.scene_id = "scene"
    harness._minimal_context = lambda *_args: ()
    harness._macro_runtime_constraints = lambda: None
    captured = {}

    async def capture(request, observation):
        captured["request"] = request
        captured["observation"] = observation
        return None

    harness.propose = capture

    async def schedule():
        observation = HarnessObservation(step_index=0, t=0,
            screenshot_path=Path("/tmp/source-frame.jpg"), episode_id="episode",
            observation_id="episode:42", captured_at_monotonic_s=100.0,
            held_state={"pointer": (800, 450)})
        harness._schedule_minimal(observation, (), "entity_discovery")
        await harness._task

    asyncio.run(schedule())
    assert captured["request"].source_pointer_normalized == (.5, .5)
    assert captured["observation"].held_state is None


def test_episode_cancellation_emits_terminal_response_for_scheduled_request():
    harness = HybridHarness.__new__(HybridHarness)
    harness.metrics = {
        "inference_events": [{"request_id": "request-1", "request_type": "minimal_coaching",
            "episode_id": "episode-1", "observation_id": "episode-1:4", "state": "scheduled"}],
        "inference_requests_cancelled": 0,
    }

    class Writer:
        def __init__(self):
            self.events = []
        def emit(self, event_type, payload, **kwargs):
            self.events.append((event_type, payload, kwargs))

    harness.trace_writer = Writer()
    harness._mark_inference_cancelled("request-1", "episode cleanup discarded an unfinished request")

    terminal = [payload for event_type, payload, _kwargs in harness.trace_writer.events
        if event_type == "model.response"]
    assert len(terminal) == 1
    assert terminal[0]["request_id"] == "request-1"
    assert terminal[0]["state"] == "cancelled"
    assert terminal[0]["observation_id"] == "episode-1:4"
    assert harness.metrics["inference_requests_cancelled"] == 1


def test_objective_understanding_context_binds_attached_image_to_source_observation(tmp_path):
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    harness._game = SimpleNamespace(width=1600, height=900, player=SimpleNamespace(
        controls=SimpleNamespace(allowed_keys=("ArrowLeft", "ArrowRight"),
            lifecycle_keys=(), allow_clicks=True)))
    harness.explorer.public_brief = "Destroy rivals and survive. Use arrows and mouse."
    harness.temporal_memory.historical_context = lambda *_args, **_kwargs: ()
    image = tmp_path / "objective-source.jpg"
    Image.new("RGB", (32, 32), "black").save(image)
    observation = HarnessObservation(step_index=4, t=.8, screenshot_path=image,
        episode_id="objective-episode", observation_id="objective-episode:4",
        frame_number=17, captured_at_monotonic_s=123.45,
        capture_timestamp_uncertain=False)

    entries = harness._minimal_context(observation, "objective_understanding", ())
    source_entry = next(entry for entry in entries
        if entry.field == "current_observation_provenance")
    provenance = json.loads(source_entry.text.split(": ", 1)[1])
    assert provenance == {
        "episode_id": "objective-episode",
        "observation_id": "objective-episode:4",
        "frame_id": 17,
        "capture_timestamp_monotonic_s": 123.45,
        "capture_timestamp_uncertain": False,
        "current_screenshot_attached": True,
    }


def test_objective_initialization_uses_compact_actionable_contract_and_context(tmp_path):
    from harnesses.hybrid import V81C_RESPONSE_SCHEMA_VERSION, structured_response_schema

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    harness.fast_objective_initialization = True
    harness._game = SimpleNamespace(width=1600, height=900, player=SimpleNamespace(
        controls=SimpleNamespace(allowed_keys=("ArrowLeft", "ArrowRight"),
            lifecycle_keys=("r",), allow_clicks=True)))
    harness.explorer.public_brief = "Traverse the rooms and reach the exit.\n\nUse arrow keys to move."
    harness.temporal_memory.historical_context = lambda *_args, **_kwargs: ()
    harness.strategic_state = {}
    image = tmp_path / "objective-screen.jpg"
    Image.new("RGB", (32, 32), "black").save(image)
    observation = HarnessObservation(step_index=1, t=.2, screenshot_path=image,
        episode_id="episode", observation_id="episode:1", captured_at_monotonic_s=123.0)

    entries = harness._minimal_context(observation, "objective_understanding", (
        {"id": "unused-candidate", "action": {"action": "press_key", "key": "ArrowRight"}},))
    schema = structured_response_schema(
        V81C_RESPONSE_SCHEMA_VERSION + ":objective_understanding_v2", {"unused-candidate"})
    prompt = harness._minimal_system_prompt("objective_understanding",
        candidate_ids={"unused-candidate"})

    assert {entry.field for entry in entries} == {
        "current_observation_provenance", "public_game_instructions"}
    assert all("unused-candidate" not in (entry.text or "") for entry in entries)
    assert "preferred_actions" not in schema["properties"]
    assert "progress_indicators" in schema["properties"]
    assert "progress_indicators" in schema["required"]
    assert schema["properties"]["progress_indicators"]["maxItems"] == 4
    indicator_schema = schema["properties"]["progress_indicators"]["items"]
    assert {"attribution_mode", "expected_action_kinds"} <= set(indicator_schema["required"])
    assert "initial_mechanics_hypotheses" not in schema["properties"]
    model_schema = schema["properties"]["objective_model"]
    assert model_schema["properties"]["intermediate"]["maxItems"] == 2
    assert "Response schema:" not in prompt
    assert "indicators" in prompt.lower()
    assert "visible measurable hud" in prompt.lower()
    assert "immediate objective" in prompt.lower()


def test_fast_objective_initialization_adapts_visible_progress_indicators():
    from harnesses.hybrid import (
        V81C_OBJECTIVE_INIT_V2_SCHEMA_VERSION,
        adapt_v81_minimal_response,
        structured_response_schema,
    )

    schema = structured_response_schema(V81C_OBJECTIVE_INIT_V2_SCHEMA_VERSION, set())
    assert "progress_indicators" in schema["properties"]
    indicator = {
        "indicator_id": "battery", "label": "Battery", "category": "resource",
        "value_type": "numeric", "region": [0.05, 0.01, 0.1, 0.03],
        "extraction_method": "numeric_ocr", "reward_direction": "increase",
        "importance": 0.9, "confidence": 0.95,
        "evidence": "Battery value is visible in the current HUD.",
        "attribution_mode": "action_dependent",
        "expected_action_kinds": ["ArrowUp", "ArrowDown"],
    }
    response = adapt_v81_minimal_response({
        "objective_model": {"primary": {"text": "Reach the exit"},
            "intermediate": [], "current_id": "", "refinement_reason": "visible goal"},
        "progress_indicators": [indicator],
    }, "objective_understanding", set())

    assert response["progress_indicators"] == [indicator]


def test_objective_initialization_reasoning_override_is_request_scoped():
    import asyncio
    from harnesses.vlm.harness import VLMConfig, VLMHarness

    vlm = VLMHarness(model_id="catalog/models/codex-player.yaml", config=VLMConfig(
        thinking="medium", minimal_context=True,
        request_thinking_overrides={"objective_understanding": "low"}))

    assert vlm._request_profile(None).request_options["effort"] == "medium"
    assert vlm._request_profile(None, thinking=vlm.request_reasoning_effort(
        "objective_understanding")).request_options["effort"] == "low"
    assert vlm._request_profile(None, thinking=vlm.request_reasoning_effort(
        "minimal_coaching")).request_options["effort"] == "medium"

    class FakeClient:
        config = SimpleNamespace(action_contract=vlm.action_contract,
            profile=vlm._request_profile(None))
        def get_actions(self, *_args, **kwargs):
            self.request_profile = kwargs.get("request_profile", self.config.profile)
            return []
        def pop_logged_interaction(self):
            return {}

    async def exercise():
        vlm._client = FakeClient()
        vlm.capture_request_type = "objective_understanding"
        await vlm.step(HarnessObservation(step_index=1, t=0, screenshot_path="unused.jpg"))
        assert vlm._client.request_profile.request_options["effort"] == "low"
        vlm.capture_request_type = "minimal_coaching"
        await vlm.step(HarnessObservation(step_index=2, t=1, screenshot_path="unused.jpg"))
        assert vlm._client.request_profile.request_options["effort"] == "medium"

    asyncio.run(exercise())


def test_official_medium_gpt_profile_accepts_low_only_for_objective_request():
    from harnesses.vlm.harness import VLMConfig, VLMHarness

    vlm = VLMHarness(model_id=".cache/model_profiles/gpt-6-luna-medium-hybrid.yaml",
        config=VLMConfig(thinking="medium", minimal_context=True,
            request_thinking_overrides={"objective_understanding": "low"}))

    assert vlm._request_profile(None).request_options["effort"] == "medium"
    assert vlm._request_profile(None, thinking="low").request_options["effort"] == "low"
    assert vlm._request_profile(None, thinking="medium").request_options["effort"] == "medium"


def test_hybrid_profile_override_sets_only_initial_objective_effort():
    from harnesses.vlm.harness import VLMConfig

    harness = HybridHarness(model_id="catalog/models/codex-player.yaml",
        response_mode="v8.1b-coaching", config=VLMConfig(thinking="medium"),
        objective_initialization_reasoning_effort="low")

    assert harness.vlm.request_reasoning_effort("objective_understanding") == "low"
    assert harness.vlm.request_reasoning_effort("minimal_coaching") == "medium"


def test_compact_initial_objective_response_remains_valid_and_actionable():
    from harnesses.hybrid import adapt_v81_minimal_response
    from harnesses.objectives import validate_objective_model_components

    raw = {"objective_model": {
        "primary": {"text": "Reach the exit before energy runs out", "source": "documented",
            "evidence": {"kind": "public_instruction", "reference": "game instructions"},
            "confidence": 0.95},
        "intermediate": [{"id": "find_exit", "priority": 1,
            "claim": {"text": "Move through the open passage to the exit", "source": "visual",
                "evidence": {"kind": "screenshot", "reference": "visible passage",
                    "observation_id": "episode:1"}, "confidence": 0.8}}],
        "current_id": "find_exit", "refinement_reason": "Initial objective from instructions and screen"}}

    adapted = adapt_v81_minimal_response(raw,
        "objective_understanding", set())
    assert "objective_model" in adapted
    validated, errors = validate_objective_model_components(
        adapted["objective_model"], observation_ids={"episode:1"})

    assert errors == []
    assert validated["primary"]["text"] == "Reach the exit before energy runs out"
    assert adapted["objective"] == "Move through the open passage to the exit"


def test_v10_coaching_context_includes_bounded_spatial_state_and_agent_provenance(tmp_path):
    from harnesses.capabilities import CapabilityConfig
    image = tmp_path / "spatial.png"
    Image.new("RGB", (64, 64), "black").save(image)
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching", capabilities=CapabilityConfig(spatial_world_model=True))
    harness._game = SimpleNamespace(width=64, height=64, player=SimpleNamespace(controls=
        SimpleNamespace(allowed_keys=("ArrowRight",), lifecycle_keys=(), allow_clicks=False)))
    harness.temporal_memory.historical_context = lambda *_args, **_kwargs: ()
    observation = HarnessObservation(step_index=1, t=.2, screenshot_path=image,
        episode_id="spatial-episode", observation_id="spatial-episode:1",
        captured_at_monotonic_s=100.2)
    entries = harness._minimal_context(observation, "minimal_coaching", ())
    spatial_entry = next(entry for entry in entries if entry.field == "spatial_world_model")
    payload = json.loads(spatial_entry.text.split(": ", 1)[1])
    assert payload["status"] == "unavailable"
    assert payload["physical_inputs_between_observations"] == []
    assert "evaluator" not in json.dumps(payload).casefold()


def test_minimal_context_serializes_tuple_keyed_spatial_evidence(tmp_path):
    from harnesses.capabilities import CapabilityConfig
    image = tmp_path / "spatial-tuple.png"
    Image.new("RGB", (32, 32), "black").save(image)
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching",
        capabilities=CapabilityConfig(spatial_world_model=True))
    harness._game = SimpleNamespace(width=32, height=32, player=None)
    harness.temporal_memory.historical_context = lambda *_args, **_kwargs: ()
    observation = HarnessObservation(step_index=1, t=.2, screenshot_path=image,
        episode_id="spatial-episode", observation_id="spatial-episode:1")
    harness._spatial_latest_result = SimpleNamespace(
        context={"grid": {(1, 2): {"status": "traversable"}}},
        snapshot=SimpleNamespace(episode_id="spatial-episode", scene_id=harness.scene_id,
            timestamp_s=.2))
    entries = harness._minimal_context(observation, "minimal_coaching", ())
    spatial_entry = next(entry for entry in entries if entry.field == "spatial_world_model")
    payload = json.loads(spatial_entry.text.split(": ", 1)[1])
    assert payload["grid"]["(1, 2)"]["status"] == "traversable"


def test_strategic_request_is_registered_with_spatial_context_enabled(tmp_path):
    from harnesses.capabilities import CapabilityConfig
    image = tmp_path / "strategic-source.png"
    Image.new("RGB", (32, 32), "black").save(image)
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching",
        capabilities=CapabilityConfig(spatial_world_model=True))
    harness._game = SimpleNamespace(width=32, height=32, player=None)
    harness.scene_id = "scene"
    harness.spatial_world_model.strategic_context = lambda: {"grid": {(1, 2): "open"}}
    harness._macro_runtime_constraints = lambda: None
    captured = {}

    async def capture(request, observation):
        captured["request"] = request
        return None

    harness.propose = capture
    async def schedule():
        observation = HarnessObservation(step_index=1, t=.2, screenshot_path=image,
            episode_id="episode", observation_id="episode:1", captured_at_monotonic_s=10.0)
        harness._schedule(observation)
        assert harness._task is not None
        await harness._task

    asyncio.run(schedule())
    assert captured["request"].request_type == "objective_understanding"
    assert harness.metrics["inference_requests_started"] == 1


def test_tactical_worker_events_are_connected_to_episode_trace():
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    captured = []
    class Writer:
        def emit(self, event_type, payload, **kwargs):
            captured.append((event_type, payload, kwargs))
    harness.trace_writer = Writer()
    harness._tactical_event_game_time_s = 1.25
    harness.tactical_worker._emit_event("tactical.request", {
        "request_id": "req-1", "observation_id": "ep:5", "episode_id": "ep"})
    assert captured[0][0] == "tactical.request"
    assert captured[0][2]["elapsed_s"] == 1.25
    assert captured[0][2]["correlations"] == {
        "request_id": "req-1", "observation_id": "ep:5", "episode_id": "ep"}


def test_objective_initialization_context_omits_historical_action_ledger(tmp_path):
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1-coaching")
    screenshot = tmp_path / "current.png"
    Image.new("RGB", (32, 32), "black").save(screenshot)
    harness._game = SimpleNamespace(width=32, height=32,
        player=SimpleNamespace(controls=SimpleNamespace(allowed_keys={"ArrowUp"},
            lifecycle_keys=set(), allow_clicks=False)))
    harness.explorer.public_brief = "Collect objectives and reach the exit."
    entries = harness._minimal_context(HarnessObservation(step_index=20, t=4,
        screenshot_path=screenshot, episode_id="episode", observation_id="episode:20"),
        "objective_understanding", ({"id": "up", "action": {"action": "press_key",
            "key": "ArrowUp"}},))

    fields = {entry.field for entry in entries}
    assert "current_observation_provenance" in fields
    assert "public_game_instructions" in fields
    assert "allowed_controls" in fields
    assert "cpu_candidates" in fields
    assert "recent_actions" not in fields
    assert all(entry.type == "text" for entry in entries)


def test_initial_objective_pause_tracks_discovery_phase_not_request_identity():
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1-coaching")
    harness._task = SimpleNamespace(done=lambda: False)
    harness._task_request_type = "minimal_coaching"
    harness._objective_discovery_phase_started_s = 100.0
    harness._discrete_objective_next_action_s = 102.0
    harness._game = SimpleNamespace(player=SimpleNamespace(controls=SimpleNamespace(
        input_semantics={"ArrowUp": "discrete", "ArrowDown": "discrete"})))
    assert harness._initial_objective_pending_for_discrete_controls()

    harness._task_request_type = "lifecycle_recovery"
    assert harness._initial_objective_pending_for_discrete_controls()
    harness.strategic_state = {"objective_model": {"primary": {"text": "Reach exit"}}}
    assert not harness._initial_objective_pending_for_discrete_controls()
    harness.strategic_state = {}
    harness._game.player.controls.input_semantics["ArrowUp"] = "continuous"
    assert not harness._initial_objective_pending_for_discrete_controls()


def test_initial_objective_discrete_pause_is_bounded_and_resumes_at_safe_cadence(monkeypatch):
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1-coaching")
    harness._task = SimpleNamespace(done=lambda: False)
    harness._task_request_id = "objective-request"
    harness._task_request_type = "objective_understanding"
    harness._objective_discovery_phase_started_s = 100.0
    harness._discrete_objective_next_action_s = 102.0
    harness._game = SimpleNamespace(player=SimpleNamespace(controls=SimpleNamespace(
        input_semantics={"ArrowUp": "discrete", "ArrowDown": "discrete"})))
    now = [100.0]
    monkeypatch.setattr("harnesses.hybrid.time.monotonic", lambda: now[0])

    # Preserve a brief startup grace period, then allow one discrete action
    # every two seconds while the slow objective request remains in flight.
    assert harness._should_pause_initial_objective_discrete_input()
    now[0] += 1.9
    assert harness._should_pause_initial_objective_discrete_input()
    now[0] += 0.2
    assert not harness._should_pause_initial_objective_discrete_input()
    now[0] += 0.5
    assert not harness._should_pause_initial_objective_discrete_input()

    harness._task_request_type = "lifecycle_recovery"
    assert not harness._should_pause_initial_objective_discrete_input()


def test_objective_discovery_grace_survives_replacement_strategic_requests(monkeypatch):
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1-coaching")
    harness._task = SimpleNamespace(done=lambda: False)
    harness._task_request_id = "replacement-coaching"
    harness._task_request_type = "minimal_coaching"
    harness._objective_discovery_phase_started_s = 100.0
    harness.strategic_state = {}
    harness._game = SimpleNamespace(player=SimpleNamespace(controls=SimpleNamespace(
        input_semantics={"ArrowUp": "discrete", "ArrowDown": "discrete"})))
    now = [101.9]
    monkeypatch.setattr("harnesses.hybrid.time.monotonic", lambda: now[0])

    assert harness._initial_objective_pending_for_discrete_controls()
    assert harness._should_pause_initial_objective_discrete_input()
    now[0] = 102.1
    assert not harness._should_pause_initial_objective_discrete_input()
    # A decision permission does not restart the cadence; only confirmed input
    # dispatch does that.
    now[0] = 102.2
    assert not harness._should_pause_initial_objective_discrete_input()


def test_discrete_fallback_gate_checks_ownership_and_limits_one_action():
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1-coaching")
    harness._objective_discovery_phase_started_s = 10.0
    harness._discrete_objective_next_action_s = 12.0
    harness.strategic_state = {}
    harness._game = SimpleNamespace(player=SimpleNamespace(controls=SimpleNamespace(
        input_semantics={"ArrowUp": "discrete", "ArrowDown": "discrete"})))
    observation = HarnessObservation(step_index=9, t=1.8, episode_id="episode",
        observation_id="episode:9")
    plan = ActionPlan([{"action": "press_key", "key": "ArrowUp", "duration": .05},
        {"action": "press_key", "key": "ArrowDown", "duration": .05}])

    owned, owned_permit = harness._gate_initial_objective_discrete_fallback(
        plan, observation, higher_priority_owner=True)
    assert owned is plan
    assert not owned_permit
    assert harness._discrete_objective_pending_observation_id is None

    selected, permitted = harness._gate_initial_objective_discrete_fallback(
        plan, observation, higher_priority_owner=False)
    assert permitted
    assert len(selected.actions) == 1
    assert selected.actions[0]["key"] == "ArrowUp"
    assert harness._discrete_objective_pending_observation_id == "episode:9"


def test_discrete_fallback_cadence_advances_only_after_confirmed_input_dispatch(monkeypatch):
    from harnesses.base import ActionOutcome
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1-coaching")
    harness._objective_discovery_phase_started_s = 10.0
    harness._discrete_objective_next_action_s = 12.0
    harness._discrete_objective_pending_observation_id = "episode:9"
    harness.strategic_state = {}
    harness._game = SimpleNamespace(player=SimpleNamespace(controls=SimpleNamespace(
        input_semantics={"ArrowUp": "discrete", "ArrowDown": "discrete"})))
    now = [12.1]
    monkeypatch.setattr("harnesses.hybrid.time.monotonic", lambda: now[0])
    dispatched = HarnessObservation(step_index=10, t=2.0, episode_id="episode",
        observation_id="episode:10", action_outcome=ActionOutcome(input_events=(
            {"event": "keydown", "source_observation_id": "episode:9",
             "input_dispatch_monotonic_s": 12.1},)))

    harness._confirm_discrete_objective_fallback_dispatch(dispatched)

    assert harness._discrete_objective_pending_observation_id is None
    assert harness._discrete_objective_next_action_s == pytest.approx(14.1)
    assert harness._should_pause_initial_objective_discrete_input()
    now[0] = 14.2
    assert not harness._should_pause_initial_objective_discrete_input()


def test_failed_discrete_fallback_dispatch_does_not_consume_cadence(monkeypatch):
    from harnesses.base import ActionOutcome
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1-coaching")
    harness._objective_discovery_phase_started_s = 10.0
    harness._discrete_objective_next_action_s = 12.0
    harness._discrete_objective_pending_observation_id = "episode:9"
    harness.strategic_state = {}
    monkeypatch.setattr("harnesses.hybrid.time.monotonic", lambda: 12.1)
    failed = HarnessObservation(step_index=10, t=2.0, episode_id="episode",
        observation_id="episode:10", action_outcome=ActionOutcome(
            completed=False, errors=("dispatch failed",)))

    harness._confirm_discrete_objective_fallback_dispatch(failed)

    assert harness._discrete_objective_pending_observation_id is None
    assert harness._discrete_objective_next_action_s == 12.0
    assert not harness._should_pause_initial_objective_discrete_input()


def test_visual_worker_caches_exact_screencast_bytes_in_ram_ring():
    from gca.gga_benchmark import _RamScreenshotStore

    store = _RamScreenshotStore("visual-source-cache", capacity=8)
    try:
        harness = SimpleNamespace(_ram_screenshot_store=store)
        frame = SimpleNamespace(frame_id=91, episode_id="visual-source-cache",
            compressed_rgb=b"source-jpeg", source_format="jpeg")
        HybridHarness._cache_visual_source_frame(harness, frame)
        capture = store.frame_capture(91)
        assert capture is not None
        assert capture.compressed_data == b"source-jpeg"
        assert capture.metadata["episode_id"] == "visual-source-cache"
    finally:
        store.close()


def test_guidance_parser_normalizes_model_output_and_rejects_bad_fields() -> None:
    guidance = parse_guidance("GUIDANCE_JSON:" + json.dumps({
        "scene_interpretation": "player near exit",
        "immediate_objective": "reach the exit",
        "discovered_mechanics": ["jump"],
        "preferred_actions": ["3:ArrowRight:set_keys"],
        "ineffective_actions": [],
        "recommended_trial_duration_s": 0.4,
        "rationale": "right moves toward the visible exit",
    }))
    assert guidance.immediate_objective == "reach the exit"
    assert guidance.preferred_actions == ("3:ArrowRight:set_keys",)
    assert guidance.recommended_trial_duration_s == 0.4

    try:
        parse_guidance('{"preferred_actions":"not-a-list"}')
    except ValueError as exc:
        assert "list of strings" in str(exc)
    else:
        raise AssertionError("malformed guidance was accepted")


def test_model_independent_response_parses_optional_macro_program() -> None:
    guidance, source, dependent = parse_strategic_response(json.dumps({
        "guidance": {"scene_interpretation": "menu", "immediate_objective": "start"},
        "action_program": {"source": "click 50 80", "scene_dependent": True},
    }))
    compiled = compile_action_program(source or "", width=100, height=100,
                                      scene_dependent=dependent)
    assert guidance.immediate_objective == "start"
    assert compiled.actions[0]["action"] == "click"
    assert compiled.scene_dependent


def test_native_qwen_hybrid_preserves_original_action_codec_without_structured_schema() -> None:
    controller = HybridHarness(
        model_id="catalog/models/game2player-4b.yaml",
        response_mode="native-qwen",
    )
    assert controller.vlm.profile.codec == "qwen"
    assert controller.vlm.action_contract.structured_schema is None
    assert controller.vlm.config.prompt_suffix is None
    assert controller.vlm.config.history_steps <= 8
    assert controller.vlm.config.images_max == 0


def test_compact_structured_contract_validates_and_translates_candidate_guidance():
    ids = {"move-left", "jump"}
    raw = {"objective": "reach the exit", "preferred_actions": ["jump"],
           "ineffective_actions": ["move-left"], "macro": None}
    response = validate_compact_response(raw, candidate_ids=ids)
    assert response["mode"] == "cpu"
    assert response["guidance"]["preferred_actions"] == ["jump"]
    assert response["guidance"]["ineffective_actions"] == ["move-left"]
    assert response["sub_objective"] == "reach the exit"
    macro = validate_compact_response({**raw, "macro": "tap Space 2"}, candidate_ids=ids)
    assert macro["mode"] == "macro" and macro["program"]["source"] == "tap Space 2"
    try:
        validate_compact_response({**raw, "preferred_actions": ["invented"]}, candidate_ids=ids)
    except ValueError as exc:
        assert "candidate IDs" in str(exc)
    else:
        raise AssertionError("unknown candidate ID was accepted")


def test_compact_mode_uses_matching_prompt_schema_name_and_decoder_contract():
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
                            response_mode="compact-structured")
    assert harness.vlm.action_contract.structured_name == "compact_gameplay_response"
    assert harness.vlm.action_contract.structured_schema["required"] == [
        "objective", "preferred_actions", "ineffective_actions", "macro"]
    assert "The complete DSL is" in harness.vlm.config.prompt_suffix
    assert "Do not use CPU candidate action names" in harness.vlm.config.prompt_suffix


def test_native_qwen_decoder_converts_normalized_tool_coordinates_to_viewport_pixels():
    actions, _ = parse_qwen_action(
        '<tool_call>{"name":"computer_use","arguments":{"action":"click",'
        '"coordinate":[500,250]}}</tool_call>', 640, 480)
    assert actions == [{"action": "click", "x": 320, "y": 120}]


def test_tactical_mouse_candidate_stays_normalized_until_explorer_execution():
    from types import SimpleNamespace
    harness = object.__new__(HybridHarness)
    captured = {}
    explorer = SimpleNamespace(viewport=(640, 480), _allowed_keys=set(), _allow_mouse=True,
        action_candidates=lambda: [{"id": "click:center", "action": {
            "action": "click", "x": .5, "y": .25, "coordinate_space": "normalized"}}],
        register_tactical_candidate=lambda action, **kwargs: captured.update(action=action) or "tactical:mouse")
    harness.explorer = explorer
    harness._current_entity_evidence = lambda: []
    observation = HarnessObservation(step_index=0, t=1, episode_id="ep", observation_id="o")
    recommendation = SimpleNamespace(kind="action", proposal={"action": {
        "action": "click", "x": .5, "y": .25}}, entity_id=None)
    candidate_id, candidate, error = harness._resolve_tactical_recommendation(
        recommendation, observation, "scene")
    assert error is None and candidate_id == "click:center"
    assert candidate["x"] == .5 and candidate["y"] == .25
    assert candidate["coordinate_space"] == "normalized"
    assert not captured


def test_tactical_direct_action_must_match_a_current_cpu_candidate():
    """A structured action cannot bypass the supplied candidate snapshot."""
    from types import SimpleNamespace

    candidates = [
        {"id": "cpu:right", "action": {"action": "press_key", "key": "ArrowRight",
            "duration": .05}},
    ]
    registered = []
    explorer = SimpleNamespace(
        viewport=(640, 480), _allowed_keys={"ArrowRight"}, _allow_mouse=True,
        action_candidates=lambda: candidates,
        register_tactical_candidate=lambda action, **kwargs:
            registered.append(action) or "synthetic:unexpected",
    )
    harness = object.__new__(HybridHarness)
    harness.explorer = explorer
    harness._current_entity_evidence = lambda: []
    observation = HarnessObservation(step_index=1, t=.2, episode_id="ep", observation_id="o1")

    valid = SimpleNamespace(kind="action", candidate_id=None, entity_id=None,
        proposal={"action": {"action": "press_key", "key": "ArrowRight"}})
    candidate_id, action, reason = harness._resolve_tactical_recommendation(valid,
        observation, "scene")
    assert (candidate_id, action, reason) == (
        "cpu:right", candidates[0]["action"], None)
    assert not registered

    ungrounded = SimpleNamespace(kind="action", candidate_id=None, entity_id=None,
        proposal={"action": {"action": "mouse_move", "x": 0, "y": 0}})
    candidate_id, action, reason = harness._resolve_tactical_recommendation(ungrounded,
        observation, "scene")
    assert candidate_id is None and action is None
    assert reason == "action_not_in_current_candidate_set"
    assert not registered


def test_entity_worker_publishes_scaled_viewport_geometry_and_velocity():
    from io import BytesIO
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.cpu.tracking import ObjectTracker, VisualEntityDescription
    image = Image.new("RGB", (1024, 512), "black")
    from PIL import ImageDraw
    ImageDraw.Draw(image).rectangle((800, 250, 819, 269), fill=(250, 0, 0))
    buffer = BytesIO(); image.save(buffer, format="PNG")
    frame = preprocess_frame(CapturedFrame(4, "ep", 1, 1, buffer.getvalue(),
        source_format="png", source="test"))
    description = VisualEntityDescription("orb", "resource",
        color_ranges=({"lower": [240, 0, 0], "upper": [255, 20, 20]},),
        min_area=100, max_area=1000)
    harness = SimpleNamespace(explorer=SimpleNamespace(viewport=(1024, 512)),
        visual_entity_descriptions=[description], visual_entity_trackers={"orb": ObjectTracker()},
        entity_worker=None, scene_id="scene")
    entities, _ = HybridHarness._process_visual_entity_frame(harness, frame)
    assert entities
    entity = entities[0]
    assert entity["coordinate_space"] == "viewport_pixels"
    assert 804 <= entity["centroid"][0] <= 815
    assert 254 <= entity["centroid"][1] <= 265
    assert 795 <= entity["bbox"][0] <= 805 and entity["bbox"][2] >= 815


def test_r6_template_track_reaches_cpu_entity_evidence_with_source_provenance():
    from types import SimpleNamespace
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.cpu.tracking import ObjectTracker, VisualEntityDescription

    evidence = (Path(__file__).resolve().parents[1] / "abti/f07" /
        "F07-20261205-entity-tracking-final-r6/episodes/"
        "F07-20261205-entity-tracking-final-r6_r01_cavebots/evidence")
    source = evidence / "frame_00000589.jpg"
    current = evidence / "frame_00000993.jpg"
    if not source.is_file() or not current.is_file():
        pytest.skip("retained R6 Cavebots evidence screenshots are unavailable")
    region = (.888, .485, .03, .045)
    description = VisualEntityDescription("core", "player", min_area=250,
        max_area=2500, region=region, shape="roundish", recognition_method="template",
        template_screenshot=str(source), template_region=region, template_threshold=.75)
    tracker = ObjectTracker()
    episode, scene = "r6-episode", "r6-scene"
    capture_time = time.monotonic()

    def visual_frame(path: Path, frame_id: int, captured_at: float):
        data = path.read_bytes()
        packet = CapturedFrame(frame_id, episode, captured_at, captured_at, data,
            source_format="jpeg", source="r6-replay", source_scene_id=scene,
            source_lifecycle_state="active")
        return preprocess_frame(packet)

    harness = SimpleNamespace(explorer=SimpleNamespace(viewport=(1600, 900)),
        visual_entity_descriptions=[description], visual_entity_trackers={"core": tracker},
        entity_worker=None, scene_id=scene, _episode_id=episode,
        _entity_detection_results={}, _entity_detector_revisions={"core": "r6-revision"},
        entity_detector_budget=1, entity_detector_budget_s=.012)

    old_frame = visual_frame(source, 589, capture_time - 20.0)
    for _ in range(4):
        HybridHarness._process_visual_entity_frame(harness, old_frame)
        if "core" not in tracker._template_progress:
            break
    assert any(row["frame_id"] == 589 for row in
               harness._entity_detection_results["core"])

    latest_frame = visual_frame(current, 993, capture_time)
    entities = []
    for _ in range(12):
        entities, _ = HybridHarness._process_visual_entity_frame(harness, latest_frame)
        if any(row["frame_id"] == 993 for row in entities):
            break
    published = next(row for row in entities if row["frame_id"] == 993)
    assert published["episode_id"] == episode
    assert published["scene_id"] == scene
    assert published["detector_revision"] == "r6-revision"
    assert published["source_observation_id"] == f"frame:{episode}:993"
    assert published["captured_at_monotonic_s"] == capture_time
    assert published["freshness_s"] == 0
    assert abs(published["centroid"][0] - 561) < 15

    # Exercise the same published result through the CPU-facing evidence gate.
    from harnesses.cpu.frames import VisualProcessingResult
    result = VisualProcessingResult("entity_recognition", episode, 993,
        capture_time, capture_time, 1.0, entities, 0.01)
    harness.entity_worker = SimpleNamespace(episode_id=episode, is_alive=True,
        latest=lambda **_kwargs: result)
    harness.lifecycle_manager = SimpleNamespace(state="active")
    harness._latest_observation_capture_time = capture_time
    harness._entity_row_is_fresh = HybridHarness._entity_row_is_fresh
    cpu_entities = HybridHarness._current_entity_evidence(harness)
    assert len(cpu_entities) == 1
    assert cpu_entities[0]["frame_id"] == 993
    assert cpu_entities[0]["detector_revision"] == "r6-revision"


def test_entity_detector_schedule_rotates_past_first_eight_descriptions():
    from io import BytesIO
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.cpu.tracking import VisualEntityDescription
    image = Image.new("RGB", (32, 32), "black")
    buffer = BytesIO(); image.save(buffer, format="PNG")
    frame = preprocess_frame(CapturedFrame(1, "ep", 1, 1, buffer.getvalue(),
        source_format="png", source="test"))
    seen = []
    class Tracker:
        def update(self, image, description, **kwargs):
            seen.append(description.entity_type)
            return []
    descriptions = [VisualEntityDescription(f"type_{i}", "environment") for i in range(11)]
    harness = SimpleNamespace(explorer=SimpleNamespace(viewport=(32, 32)),
        visual_entity_descriptions=descriptions,
        visual_entity_trackers={item.entity_type: Tracker() for item in descriptions},
        entity_worker=None, scene_id="scene", entity_detector_budget=8,
        entity_detector_budget_s=1, _entity_detector_cursor=0)
    HybridHarness._process_visual_entity_frame(harness, frame)
    HybridHarness._process_visual_entity_frame(harness, frame)
    assert set(seen) == {item.entity_type for item in descriptions}


def test_one_entity_detector_failure_does_not_block_healthy_detectors():
    from io import BytesIO
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.cpu.tracking import VisualEntityDescription
    image = Image.new("RGB", (32, 32), "black")
    buffer = BytesIO(); image.save(buffer, format="PNG")
    frame = preprocess_frame(CapturedFrame(1, "ep", 1, 1, buffer.getvalue(),
        source_format="png", source="test"))
    seen = []
    class Broken:
        def update(self, *args, **kwargs):
            raise ValueError("broken detector")
    class Healthy:
        def update(self, *args, **kwargs):
            seen.append("healthy")
            return []
    descriptions = [VisualEntityDescription("broken", "environment"),
        VisualEntityDescription("healthy", "obstacle")]
    harness = SimpleNamespace(explorer=SimpleNamespace(viewport=(32, 32)),
        visual_entity_descriptions=descriptions,
        visual_entity_trackers={"broken": Broken(), "healthy": Healthy()},
        entity_worker=None, scene_id="scene", entity_detector_budget=2,
        entity_detector_budget_s=1, _entity_detector_cursor=0)
    HybridHarness._process_visual_entity_frame(harness, frame)
    assert seen == ["healthy"]


def test_visual_definition_change_resets_tracker_and_invalidates_entity_candidates():
    from harnesses.cpu.tracking import ObjectTracker, VisualEntityDescription
    explorer = AdaptiveExplorer()
    explorer._tactical_candidates["tactical:entity"] = {
        "_candidate_key": "tactical:entity", "_tactical_entity_id": "orb-1", "action": "click"}
    explorer.candidates = [dict(explorer._tactical_candidates["tactical:entity"])]
    original = ObjectTracker()
    original._next_id = 9
    harness = SimpleNamespace(visual_entity_descriptions=[], visual_entity_trackers={"orb": original},
        explorer=explorer)
    first = VisualEntityDescription("orb", "resource", min_area=4)
    HybridHarness.configure_visual_entities(harness, [first])
    assert harness.visual_entity_trackers["orb"] is not original
    tracker = harness.visual_entity_trackers["orb"]
    tracker._next_id = 12
    HybridHarness.configure_visual_entities(harness,
        [replace(first, source_observation_id="later-observation", evidence="same detector")])
    assert harness.visual_entity_trackers["orb"] is tracker
    second = replace(first, min_area=8)
    HybridHarness.configure_visual_entities(harness, [second])
    assert harness.visual_entity_trackers["orb"] is tracker
    assert harness.visual_entity_trackers["orb"]._next_id == 12
    assert not explorer._tactical_candidates and not explorer.candidates


def test_productive_macro_repeat_gets_fresh_identity_and_recompilation(tmp_path, monkeypatch):
    from types import SimpleNamespace
    from harnesses.capabilities import CapabilityConfig
    from harnesses.cpu.programs import ExecutionProgressTracker
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching", capabilities=CapabilityConfig(productive_persistence=True))
    harness._game = SimpleNamespace(width=100, height=100, player=SimpleNamespace(
        controls=SimpleNamespace(allowed_keys=("Space",), lifecycle_keys=(), allow_clicks=True)))
    harness.lifecycle_manager.state = "active"
    harness.scene_id = "scene-1"
    harness.metrics = {"response_mode_events": []}
    screenshot = tmp_path / "current.png"
    Image.new("RGB", (100, 100), "black").save(screenshot)
    now = time.monotonic()
    request = StrategicRequest("old-request", "ep", "old-observation", now-1,
        now, "collect", source_scene_id="scene-1", source_screenshot_path=str(screenshot))
    program = compile_action_program("tap Space", allowed_keys={"Space"}, width=100,
        height=100, scene_dependent=True)
    source = StrategicProposal(request, ActionPlan.empty(), now-1, response_mode="macro",
        action_program=program, macro_id="macro-old", proposal_id="proposal-old")
    harness._productive_macro_sources["macro-old"] = source
    tracker = ExecutionProgressTracker()
    record = tracker.start("macro-old", execution_type="macro", objective="collect",
        timestamp_s=now-1, max_repetitions=2, duration_budget_s=15)
    record.positive_rewards = .8
    tracker.finish("macro-old", state="completed", reason="end of bounded sequence")
    harness.execution_progress_tracker = tracker
    harness._productive_repeat_queue = ["macro-old"]
    monkeypatch.setattr(harness, "_applicability_failures", lambda proposal, obs: [])
    observation = HarnessObservation(1, 1, screenshot_path=screenshot,
        episode_id="ep", observation_id="fresh", captured_at_monotonic_s=now)
    repeated = harness._build_productive_repeat(observation)
    assert repeated is not None
    assert repeated.macro_id != "macro-old" and repeated.proposal_id != "proposal-old"
    assert repeated.request.observation_id == "fresh"
    assert repeated.action_program.source == "tap Space"
    assert repeated.repetition_count == 1




def test_current_visual_opportunity_schedules_behavior_development_before_episode_end():
    from harnesses.base import HarnessObservation
    from harnesses.capabilities import CapabilityConfig
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching", capabilities=CapabilityConfig(entity_discovery=False))
    harness.lifecycle_enabled = False
    harness.objective_reward_mode = "disabled"
    harness._objective_init_attempts = 5
    harness._entity_discovery_attempts = 8
    harness.strategic_state["objective_model"] = {"current_id": "collect"}
    harness._current_entity_evidence = lambda: [{"semantic_role": "resource", "entity_type": "coin"}]
    observation = HarnessObservation(0, 2.0, remaining_s=25.0,
        episode_id="episode", observation_id="opportunity")
    assert harness._select_v81c_request_type(observation) == "strategy_reassessment"
    assert "behavior plan" in harness._last_capability_route_reason


@pytest.mark.parametrize(("failure", "expected_request"), [
    ("lifecycle_recovery_exhausted", "lifecycle_recovery"),
    ("entity_discovery_failure", "entity_discovery"),
    ("player_track_lost", "entity_discovery"),
    ("spatial_navigation_failure", "strategy_reassessment"),
])
def test_detected_failure_routes_next_strategic_request_to_its_correction(failure, expected_request):
    from harnesses.learning import CorrectiveAdaptationRouter

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    correction = CorrectiveAdaptationRouter().route(failure, {
        "observation_id": "episode:obs-2", "evidence": ["reproduced runtime failure"]})
    harness.corrective_adaptation.records[correction.correction_id] = correction
    harness._active_corrective_adaptation_id = correction.correction_id
    harness._strategy_version = 0
    harness.objective_reward_mode = "disabled"
    harness._entity_discovery_attempts = 8
    observation = HarnessObservation(2, 2.0, episode_id="episode",
        observation_id="episode:obs-2", remaining_s=100)

    assert harness._select_v81c_request_type(observation) == expected_request


def test_behavior_development_is_not_started_when_inference_cannot_finish():
    from harnesses.base import HarnessObservation
    from harnesses.capabilities import CapabilityConfig
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching", capabilities=CapabilityConfig(entity_discovery=False))
    harness.lifecycle_enabled = False
    harness.objective_reward_mode = "disabled"
    harness._objective_init_attempts = 5
    harness._entity_discovery_attempts = 8
    harness.strategic_state["objective_model"] = {"current_id": "collect"}
    harness._current_entity_evidence = lambda: [{"semantic_role": "resource", "entity_type": "coin"}]
    observation = HarnessObservation(0, 58.0, remaining_s=2.0,
        episode_id="episode", observation_id="late-opportunity")
    assert harness._select_v81c_request_type(observation) != "strategy_reassessment"


def test_strategy_reassessment_schema_accepts_native_behavior_plans():
    from harnesses.hybrid import V81C_PROMPTS, V81C_RESPONSE_SCHEMA_VERSION
    from harnesses.cpu.behaviors import validate_behavior_plan
    plan = {"steps": [{"id": "approach-coin", "priority": 4,
        "condition": {"kind": "entity_present", "entity_type": "coin"},
        "behavior": {"behavior_type": "follow_target", "objective": "collect coin",
            "target_entity_type": "coin", "target_region": None,
            "controls": {"right": "ArrowRight"}, "parameters": {"duration_s": .2},
            "completion_condition": {"kind": "entity_absent", "entity_type": "coin"},
            "failure_condition": {}}}]}
    schema = structured_response_schema(V81C_RESPONSE_SCHEMA_VERSION + ":strategy_reassessment", set())
    assert "behavior_plan" in schema["properties"]
    behavior_plan_schema = schema["properties"]["behavior_plan"]
    assert behavior_plan_schema["required"] == ["mode", "steps"]
    assert "sequence" in behavior_plan_schema["properties"]["mode"]["enum"]
    step_condition = behavior_plan_schema["properties"]["steps"]["items"]["properties"]["condition"]
    assert "spatial" in step_condition["properties"]["kind"]["enum"]
    assert "relative_velocity_x_px_s" in step_condition["properties"]["measure"]["enum"]
    assert "controller" not in schema["properties"]
    assert "follow_target" in V81C_PROMPTS["strategy_reassessment"]
    assert "resume the saved sequence position" in V81C_PROMPTS["strategy_reassessment"]
    assert validate_behavior_plan(plan, allowed_keys={"ArrowRight"})[0]["behavior"]["behavior_type"] == "follow_target"



def test_missing_player_entity_discovery_outranks_routine_coaching():
    from harnesses.base import HarnessObservation
    from harnesses.hybrid import HybridHarness

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    harness.lifecycle_manager.state = "active"
    harness.objective_reward_mode = "disabled"
    harness._objective_init_attempts = 5
    harness._strategic_requests_since_coaching = 0
    harness._entity_discovery_attempts = 0
    harness.strategic_state["objective_model"] = {"current_id": "primary"}
    observation = HarnessObservation(0, 0.0, episode_id="episode", observation_id="obs",
        screenshot_path="fresh-frame.jpg")
    assert "player" in harness._missing_entity_discovery_roles()
    assert harness._select_v81c_request_type(observation) == "entity_discovery"
    assert harness._last_capability_route_reason == "missing player definition"


def test_initial_objective_understanding_precedes_nonblocking_lifecycle_reasoning(monkeypatch):
    """CPU lifecycle controls remain live while initial objective inference uses the slot."""
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching", objective_reward_mode="coach")
    harness.lifecycle_manager.state = "title"
    harness._select_mandatory_capability_request = lambda _observation: "lifecycle_recovery"
    observation = HarnessObservation(0, 0.4, episode_id="episode", observation_id="fresh",
        screenshot_path="fresh-frame.jpg")

    selected = harness._select_v81c_request_type(observation)

    assert selected == "objective_understanding"
    assert harness._last_capability_route_reason.startswith("initialize_objective_from_public_instructions")


def test_active_lifecycle_transition_advances_locally_without_redundant_objective_refresh():
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching", objective_reward_mode="disabled")
    harness.lifecycle_enabled = False
    harness.lifecycle_manager.state = "title"
    harness._objective_init_attempts = 1
    harness._objective_refresh_pending = False
    harness._strategic_requests_since_coaching = 0
    public_claim = lambda text: {"text": text, "source": "documented",
        "evidence": {"kind": "public_instruction", "reference": "game instructions"},
        "confidence": .9}
    harness.strategic_state["objective_model"] = {
        "primary": public_claim("Collect items and reach the exit"),
        "success_conditions": [], "failure_conditions": [], "constraints": [],
        "progress_indicators": [], "unknowns": [], "resources": [],
        "intermediate": [
            {"id": "begin_run", "priority": 1,
                    "claim": public_claim("Begin the game by pressing a key")},
            {"id": "collect", "priority": 2,
                "claim": public_claim("Collect items")},
        ], "current_id": "begin_run", "refinement_reason": "Initial objective"}
    harness._advance_lifecycle_entry_objective(
        HarnessObservation(4, 4.0, remaining_s=50, episode_id="ep", observation_id="ep:4"),
        previous_state="title", current_state="active", transition="title->active",
        evidence=("confirmed gameplay",))
    assert harness.strategic_state["objective_model"]["current_id"] == "collect"
    assert harness._objective_refresh_pending is False
    observation = HarnessObservation(5, 5.0, remaining_s=50,
        episode_id="ep", observation_id="active-refresh")

    selected = harness._select_v81c_request_type(observation)

    # The lifecycle transition already advances the entry objective locally;
    # do not spend the next model slot repeating that transition.
    assert selected != "objective_understanding"
    assert harness._objective_refresh_pending is False


def test_entity_discovery_contract_can_return_progress_indicators_with_player_template():
    from harnesses.hybrid import (V81C_RESPONSE_SCHEMA_VERSION,
        adapt_v81_minimal_response, structured_response_schema)

    schema = structured_response_schema(
        V81C_RESPONSE_SCHEMA_VERSION + ":entity_discovery", set())
    assert "progress_indicators" in schema["properties"]
    assert "progress_indicators" in schema["required"]
    assert schema["properties"]["progress_indicators"]["maxItems"] == 4
    prompt = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")._minimal_system_prompt("entity_discovery")
    assert "clearly visible numeric hud" in prompt.lower()
    indicator = {
        "indicator_id": "score", "label": "Score", "category": "score",
        "value_type": "numeric", "region": [0.3, 0.01, 0.08, 0.03],
        "extraction_method": "numeric_ocr", "reward_direction": "increase",
        "importance": 1.0, "confidence": .9,
        "evidence": "A labeled score value is visible in the current screenshot.",
        "attribution_mode": "action_dependent",
        "expected_action_kinds": ["ArrowUp", "ArrowDown"],
    }
    adapted = adapt_v81_minimal_response({"visual_entities": [],
        "progress_indicators": [indicator]}, "entity_discovery", set())
    assert adapted["progress_indicators"] == [indicator]

    from harnesses.hybrid import _expand_initial_progress_indicator
    expanded = _expand_initial_progress_indicator(indicator)
    assert expanded["extraction_parameters"]["attribution_mode"] == "action_dependent"
    assert expanded["extraction_parameters"]["expected_action_kinds"] == ["ArrowUp", "ArrowDown"]


def test_player_template_with_small_search_region_rounding_mismatch_is_retained(tmp_path):
    from PIL import ImageDraw

    screenshot = tmp_path / "player-template.png"
    image = Image.new("RGB", (1600, 1000), "black")
    draw = ImageDraw.Draw(image)
    draw.rectangle((984, 96, 1023, 135), fill=(255, 225, 0), outline="white", width=2)
    draw.point((994, 108), fill="black")
    draw.point((1012, 108), fill="black")
    draw.rectangle((991, 133, 996, 140), fill="white")
    draw.rectangle((1012, 133, 1017, 140), fill="white")
    image.save(screenshot)
    entity = {
        "entity_type": "yellow_square_bot", "semantic_role": "player",
        "source_observation_id": "obs-164",
        "visual_evidence": "Small yellow outlined square figure with two dark eyes and short feet near the upper center.",
        "search_region": [.61, .095, .025, .04], "recognition_method": "template",
        "min_area": 30, "max_area": 200,
        "applicability": {"scene_ids": ["scene-0"], "lifecycle_states": ["active"]},
        "template_region": [.615, .096, .025, .04], "template_threshold": .75,
    }
    harness = HybridHarness.__new__(HybridHarness)
    harness.metrics = {}
    accepted = harness._validate_visual_entity_discovery([entity],
        observation_id="obs-164", source_screenshot=str(screenshot))
    assert len(accepted) == 1
    assert accepted[0].semantic_role == "player"
    assert accepted[0].region == pytest.approx((.61, .095, .03, .041))
    assert harness.metrics["visual_entity_search_region_expansions"][0]["pixels"] == 8


def test_lifecycle_recovery_accepts_fresh_same_state_evidence_key_refinement():
    from harnesses.hybrid import _lifecycle_recovery_evidence_matches

    assert _lifecycle_recovery_evidence_matches(
        requested_key=("success", "MISSION SUCCESS", "obs:1"),
        current_key=("success", "MISSION SUCCESS Press R", "obs:2"),
        requested_state="success", current_state="success",
        current_evidence=("ocr:success:obs:2",), visual_matches=(),
        current_observation_id="obs:2")
    assert not _lifecycle_recovery_evidence_matches(
        requested_key=("success", "MISSION SUCCESS", "obs:1"),
        current_key=("active", "gameplay HUD", "obs:2"),
        requested_state="success", current_state="active",
        current_evidence=("ocr:active:obs:2",), visual_matches=(),
        current_observation_id="obs:2")
    assert not _lifecycle_recovery_evidence_matches(
        requested_key=("success", "MISSION SUCCESS", "obs:1"),
        current_key=("success", "MISSION SUCCESS", "obs:2"),
        requested_state="success", current_state="success",
        current_evidence=(), visual_matches=(), current_observation_id="obs:2")


def test_spatial_semantic_player_claims_are_bound_to_fresh_validated_templates():
    now = 500.0
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    harness.visual_entity_descriptions = [SimpleNamespace(
        entity_type="core_bot", semantic_role="player", recognition_method="template")]
    observation = HarnessObservation(1, 1.0, episode_id="ep", observation_id="obs-current",
        captured_at_monotonic_s=now)
    entities = [
        {"track_id": "p1", "entity_type": "core_bot", "semantic_role": "player",
         "confidence": .58, "captured_at_monotonic_s": now-.1,
         "source_observation_id": "obs-source", "episode_id": "ep", "scene_id": "scene"},
        {"track_id": "stale", "entity_type": "core_bot", "semantic_role": "player",
         "confidence": .9, "captured_at_monotonic_s": now-.8,
         "source_observation_id": "obs-old", "episode_id": "ep", "scene_id": "scene"},
        {"track_id": "other", "entity_type": "enemy", "semantic_role": "player",
         "confidence": .9, "captured_at_monotonic_s": now,
         "source_observation_id": "obs-current", "episode_id": "ep", "scene_id": "scene"},
    ]

    claims = harness._spatial_semantic_player_claims(entities, observation, scene_id="scene")

    assert len(claims) == 1
    assert claims[0]["track_id"] == "p1"
    assert claims[0]["observation_id"] == "obs-source"
    assert claims[0]["confidence"] >= .7


def test_required_player_discovery_beats_first_indicator_when_both_due():
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    harness.lifecycle_manager.state = "active"
    harness.objective_reward_mode = "visual"
    harness._objective_init_attempts = 5
    harness._entity_discovery_attempts = 0
    harness._reward_discovery_attempts = 0
    harness._strategic_requests_since_coaching = 0
    harness.strategic_state["objective_model"] = {"current_id": "primary"}
    observation = HarnessObservation(0, 12.0, episode_id="episode", observation_id="fresh",
        screenshot_path="fresh-frame.jpg")

    assert harness._select_v81c_request_type(observation) == "entity_discovery"
    assert harness._last_capability_route_reason == "missing player definition"


def test_missing_player_discovery_retries_promptly_after_low_yield_response():
    from harnesses.base import HarnessObservation
    from harnesses.hybrid import HybridHarness

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    harness.lifecycle_manager.state = "active"
    harness.objective_reward_mode = "disabled"
    harness._objective_init_attempts = 5
    harness._entity_discovery_attempts = 1
    harness._entity_discovery_last_request_s = 0.0
    harness.strategic_state["objective_model"] = {"current_id": "primary"}
    harness.metrics["strategic_request_outcomes"] = {"entity_discovery": [
        {"request_id": "prior", "outcome": "empty_or_rejected"}]}
    observation = HarnessObservation(0, 0.0, episode_id="episode", observation_id="fresh",
        screenshot_path="fresh-frame.jpg")

    # A still-required role should not inherit the diagnostic low-yield penalty
    # or the long backoff used once useful entity definitions exist.
    assert harness._select_v81c_request_type(observation) == "entity_discovery"
    assert harness._last_capability_route_reason == "missing player definition"


def test_missing_player_discovery_retries_even_when_other_entity_definitions_exist(monkeypatch):
    import time
    from types import SimpleNamespace
    from harnesses.base import HarnessObservation
    from harnesses.hybrid import HybridHarness

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching", objective_reward_mode="disabled")
    harness.lifecycle_manager.state = "active"
    harness._objective_init_attempts = 5
    harness._entity_discovery_attempts = 1
    harness._entity_discovery_last_request_s = time.monotonic() - 3.0
    harness.strategic_state["objective_model"] = {"current_id": "primary"}
    harness.visual_entity_descriptions = [SimpleNamespace(entity_type="pink_flower",
        semantic_role="resource", applicable_lifecycle_states=("active",))]
    monkeypatch.setattr(harness, "_visual_entity_refinement_due", lambda: False)
    observation = HarnessObservation(1, 4.0, episode_id="episode",
        observation_id="fresh-player-frame", screenshot_path="fresh-frame.jpg")

    assert "player" in harness._missing_entity_discovery_roles()
    assert harness._select_v81c_request_type(observation) == "entity_discovery"
    assert harness._last_capability_route_reason == "missing player definition"


def test_missing_player_definition_preempts_reserved_coaching_when_tracking_is_disabled():
    from harnesses.base import HarnessObservation
    from harnesses.hybrid import HybridHarness

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching", objective_reward_mode="disabled",
        capabilities={"slow_llm": True, "entity_discovery": True,
            "entity_tracking": False})
    harness.lifecycle_manager.state = "active"
    harness._objective_init_attempts = 5
    harness._strategic_requests_since_coaching = 2
    harness.strategic_state["objective_model"] = {"current_id": "primary"}
    observation = HarnessObservation(0, 0.0, episode_id="episode",
        observation_id="fresh-player-frame", screenshot_path="fresh-frame.jpg")

    assert "player" in harness._missing_entity_discovery_roles()
    assert harness._select_v81c_request_type(observation) == "entity_discovery"
    assert harness._last_capability_route_reason == "missing player definition"


def test_entity_discovery_waits_for_current_gameplay_frame_after_repeated_title_ocr():
    from harnesses.base import HarnessObservation
    from harnesses.hybrid import HybridHarness

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1c-coaching", objective_reward_mode="disabled",
        capabilities={"slow_llm": True, "entity_discovery": True,
            "entity_tracking": False})
    harness.lifecycle_manager.state = "active"
    harness._objective_init_attempts = 5
    harness._strategic_requests_since_coaching = 0
    harness.scene_id = "scene:1"
    harness.strategic_state["objective_model"] = {"current_id": "primary"}
    harness.metrics["lifecycle_source_recognitions"] = [
        {"state": "title", "source_observation_id": "obs:8",
         "source_capture_monotonic_s": 98.8, "source_capture_timestamp_uncertain": False,
         "source_episode_id": "episode", "source_scene_id": "scene:1"},
        {"state": "title", "source_observation_id": "obs:9",
         "source_capture_monotonic_s": 99.4, "source_capture_timestamp_uncertain": False,
         "source_episode_id": "episode", "source_scene_id": "scene:1"},
    ]
    observation = HarnessObservation(0, 100.0, episode_id="episode",
        observation_id="obs:10", captured_at_monotonic_s=100.0,
        screenshot_path="current.jpg")

    assert harness._select_v81c_request_type(observation) == "minimal_coaching"
    assert harness.metrics["entity_discovery_source_skips"][-1][
        "source_observation_ids"] == ["obs:8", "obs:9"]

    # A new, source-grounded gameplay OCR result reopens discovery immediately.
    harness.metrics["lifecycle_source_recognitions"].append({
        "state": "active", "source_observation_id": "obs:10",
        "source_capture_monotonic_s": 100.0, "source_capture_timestamp_uncertain": False,
        "source_episode_id": "episode", "source_scene_id": "scene:1"})
    assert harness._select_v81c_request_type(observation) == "entity_discovery"


def test_fresh_active_lifecycle_event_overrides_conflicting_offline_title_ocr():
    """Discovery should use fresh active evidence even when OCR lags on title text."""
    import time
    from pathlib import Path
    from harnesses.base import HarnessObservation
    from harnesses.hybrid import HybridHarness

    fixture = Path(__file__).parent / "fixtures/f07/off_line_active_source.jpg"
    captured = time.monotonic()
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1c-coaching", objective_reward_mode="disabled",
        capabilities={"slow_llm": True, "entity_discovery": True,
            "entity_tracking": False})
    harness.lifecycle_manager.state = "title"
    harness._objective_init_attempts = 5
    harness._strategic_requests_since_coaching = 0
    harness.scene_id = "scene:offline"
    harness.strategic_state["objective_model"] = {"current_id": "primary"}
    harness.metrics["lifecycle_source_recognitions"] = [
        {"state": "title", "source_observation_id": "offline:title:1",
         "source_capture_monotonic_s": captured - .6,
         "source_capture_timestamp_uncertain": False,
         "source_episode_id": "episode", "source_scene_id": "scene:offline"},
        {"state": "title", "source_observation_id": "offline:title:2",
         "source_capture_monotonic_s": captured - .3,
         "source_capture_timestamp_uncertain": False,
         "source_episode_id": "episode", "source_scene_id": "scene:offline"},
    ]
    harness.metrics["lifecycle_evidence_chain"] = [{
        "phase": "lifecycle_evaluated", "state": "active",
        "observation_id": "offline:active:26", "scene_id": "scene:offline",
        "source_episode_id": "episode", "source_frame_id": 26,
        "source_capture_monotonic_s": captured - 2.24,
        "source_timestamp_uncertain": False,
        "positive_gameplay_evidence": True,
        "evidence": ["numeric_indicator:changed_after_input"],
    }]
    observation = HarnessObservation(0, 0.0, episode_id="episode",
        observation_id="offline:active:27", captured_at_monotonic_s=captured,
        screenshot_path=str(fixture))

    assert harness._entity_discovery_source_block(observation) is None
    assert harness._select_v81c_request_type(observation) == "entity_discovery"
    assert harness.metrics["entity_discovery_lifecycle_conflict_overrides"][-1][
        "conflicting_ocr_state"] == "title"


def test_post_dispatch_active_frame_reopens_offline_entity_discovery():
    """Fresh gameplay pixels after a lifecycle input outrank repeated title OCR."""
    import time
    from pathlib import Path
    from types import SimpleNamespace
    from PIL import Image
    from harnesses.hybrid import HybridHarness

    fixtures = Path(__file__).parent / "fixtures/f07"
    captured = time.monotonic()
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1c-coaching", objective_reward_mode="disabled",
        capabilities={"slow_llm": True, "entity_discovery": True,
            "entity_tracking": False})
    harness.lifecycle_manager.state = "title"
    harness.lifecycle_manager._awaiting_transition = True
    harness.lifecycle_manager._last_dispatch_monotonic_s = captured - .3
    harness._objective_init_attempts = 5
    harness._strategic_requests_since_coaching = 0
    harness.scene_id = "scene:offline"
    harness.strategic_state["objective_model"] = {"current_id": "primary"}
    title = str(fixtures / "off_line_title_source.jpg")
    harness.metrics["lifecycle_source_recognitions"] = [
        {"state": "title", "source_observation_id": "offline:title:1",
         "source_capture_monotonic_s": captured - .6,
         "source_capture_timestamp_uncertain": False,
         "source_episode_id": "episode", "source_scene_id": "scene:offline",
         "source_screenshot": title},
        {"state": "title", "source_observation_id": "offline:title:2",
         "source_capture_monotonic_s": captured - .3,
         "source_capture_timestamp_uncertain": False,
         "source_episode_id": "episode", "source_scene_id": "scene:offline",
         "source_screenshot": title},
    ]
    active_image = Image.open(fixtures / "off_line_active_source.jpg").convert("RGB")
    observation = SimpleNamespace(episode_id="episode", observation_id="offline:active:3",
        captured_at_monotonic_s=captured, capture_timestamp_uncertain=False,
        screenshot_path=None, screenshot_archive_path=None,
        visual_frame=SimpleNamespace(captured_at_monotonic_s=captured,
            rgb_image=lambda: active_image))

    assert harness._entity_discovery_source_block(observation) is None
    assert harness._select_v81c_request_type(observation) == "entity_discovery"
    override = harness.metrics["entity_discovery_lifecycle_conflict_overrides"][-1]
    assert override["reason"] == "post_dispatch_visual_transition_after_title"
    assert override["decision_observation_id"] == observation.observation_id


def test_post_dispatch_title_frame_does_not_reopen_entity_discovery():
    import time
    from pathlib import Path
    from types import SimpleNamespace
    from PIL import Image
    from harnesses.hybrid import HybridHarness

    fixtures = Path(__file__).parent / "fixtures/f07"
    captured = time.monotonic()
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1c-coaching", objective_reward_mode="disabled",
        capabilities={"slow_llm": True, "entity_discovery": True,
            "entity_tracking": False})
    harness.lifecycle_manager.state = "title"
    harness.lifecycle_manager._awaiting_transition = True
    harness.lifecycle_manager._last_dispatch_monotonic_s = captured - .3
    harness._objective_init_attempts = 5
    harness.scene_id = "scene:offline"
    title = str(fixtures / "off_line_title_source.jpg")
    harness.metrics["lifecycle_source_recognitions"] = [
        {"state": "title", "source_observation_id": "offline:title:1",
         "source_capture_monotonic_s": captured - .6,
         "source_capture_timestamp_uncertain": False,
         "source_episode_id": "episode", "source_scene_id": "scene:offline",
         "source_screenshot": title},
        {"state": "title", "source_observation_id": "offline:title:2",
         "source_capture_monotonic_s": captured - .3,
         "source_capture_timestamp_uncertain": False,
         "source_episode_id": "episode", "source_scene_id": "scene:offline",
         "source_screenshot": title},
    ]
    title_image = Image.open(fixtures / "off_line_title_after_active_source.jpg").convert("RGB")
    observation = SimpleNamespace(episode_id="episode", observation_id="offline:title:3",
        captured_at_monotonic_s=captured, capture_timestamp_uncertain=False,
        screenshot_path=None, screenshot_archive_path=None,
        visual_frame=SimpleNamespace(captured_at_monotonic_s=captured,
            rgb_image=lambda: title_image))

    assert harness._entity_discovery_source_block(observation) is not None
    assert not harness.metrics.get("entity_discovery_lifecycle_conflict_overrides")


def test_entity_worker_track_reaches_dynamic_candidate_pool_and_cpu_selection():
    from catalog.games._base import GameDefinition, PlayerRole, RoleContext, RoleControls
    from harnesses.actions import ActionContract
    from harnesses.base import HarnessContext
    from harnesses.capabilities import CapabilityConfig
    from harnesses.cpu.frames import VisualProcessingResult
    from harnesses.cpu.tracking import VisualEntityDescription

    async def run():
        harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
            response_mode="v8.1b-coaching", capabilities=CapabilityConfig(
                entity_tracking=True, dynamic_cpu_candidates=True,
                entity_discovery=False, semantic_learning=False,
                reusable_behaviors=False, productive_persistence=False,
                mechanics_experiments=False, continuous_capture=True,
                spatial_control_primitives=True, slow_llm=False, tactical_vlm=False))
        controls = RoleControls(allowed_keys={"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"},
            allow_clicks=True)
        game = GameDefinition(game_name="fixture", game_rules="Click visible resources.",
            game_roles=[PlayerRole("player", controls, RoleContext())], width=1600, height=900)
        await harness.explorer.activate(HarnessContext("fixture-game-id", game, None,
            ActionContract(), 67))
        harness._episode_id = "episode"
        harness.scene_id = "episode:1"
        harness.lifecycle_manager.state = "active"
        definition = VisualEntityDescription("crystal", "resource",
            applicable_scenes=("episode:1",), applicable_lifecycle_states=("active",))
        harness.visual_entity_descriptions = [definition]
        revision = HybridHarness._entity_detection_revision(definition)
        harness._entity_detector_revisions = {"crystal": revision}
        captured = time.monotonic()
        row = {"track_id": "entity:hash:crystal:42", "entity_type": "crystal",
            "semantic_role": "resource", "centroid": (1200.0, 360.0),
            "bbox": (1180, 340, 1220, 380), "velocity": (0.0, 0.0),
            "confidence": .92, "missed_observations": 0,
            "captured_at_monotonic_s": captured - .03,
            "episode_id": "episode", "scene_id": "episode:1",
            "detector_revision": revision, "coordinate_space": "viewport_pixels"}
        stale_revision_row = {**row, "track_id": "entity:hash:crystal:stale",
            "detector_revision": "obsolete-revision"}
        published = VisualProcessingResult("entities", "episode", 20,
            captured - .03, captured, .92, [row, stale_revision_row], .004)
        trace_events = []
        harness.trace_writer = SimpleNamespace(emit=lambda event_type, payload, **kwargs:
            trace_events.append((event_type, payload, kwargs)))
        harness._entity_worker_enabled = True
        harness.entity_worker = SimpleNamespace(is_alive=True,
            latest=lambda **_kwargs: published)
        harness.explorer.candidates.append({"_candidate_key": "spatial-plan:right",
            "action": "press_key", "key": "ArrowRight"})
        original_candidate_update = harness.explorer.update_visual_candidates
        def update_with_spatial_plan(*args, **kwargs):
            original_candidate_update(*args, **kwargs)
            harness.explorer.candidates.append({"_candidate_key": "spatial-plan:right",
                "action": "press_key", "key": "ArrowRight"})
        harness.explorer.update_visual_candidates = update_with_spatial_plan
        observation = HarnessObservation(step_index=1, t=.2, episode_id="episode",
            observation_id="episode:1", captured_at_monotonic_s=captured,
            visual_frame=SimpleNamespace(frame_id=21, original_size=(1600, 900)))

        HybridHarness._update_visual_entity_candidates(harness, observation, "episode:1")
        dynamic = [item for item in harness.explorer.candidates
            if str(item.get("_candidate_key", "")).startswith("click:resource:crystal:entity:hash:crystal:42")]
        assert len(dynamic) == 1
        assert dynamic[0]["action"] == "click"
        assert dynamic[0]["x"] == .75 and dynamic[0]["y"] == .4
        index, rationale = harness.explorer._select(
            "ctx|objective=primary|lifecycle=active", force_explore=False)
        chosen = harness.explorer.candidates[index]
        assert chosen["_candidate_key"] == dynamic[0]["_candidate_key"]
        assert "entity-candidate coverage" in rationale
        telemetry = next(payload for event, payload, _ in trace_events
            if event == "cpu.dynamic_candidate_evaluation")
        assert "entity:hash:crystal:42" in telemetry["input_track_ids"]
        assert telemetry["candidates"][0]["track_id"] == "entity:hash:crystal:42"
        assert telemetry["explorer_candidate_diagnostics"]["episode_id"] == "episode"
        assert telemetry["explorer_candidate_diagnostics"]["accepted_track_ids"] == ["entity:hash:crystal:42"]
        assert telemetry["spatial_control_candidate_count"] == 1
        assert "spatial-plan:right" not in telemetry["added_candidate_keys"]
        assert "spatial-plan:right" not in telemetry["removed_candidate_keys"]
        assert any(item["candidate_key"] == "spatial-plan:right"
            for item in telemetry["candidates"])
        assert any(item["track_id"] == "entity:hash:crystal:stale" and
            "detector_revision_mismatch" in item["reason"]
            for item in telemetry["filter_rejections"])

    asyncio.run(run())


def test_episode_activation_loads_prior_entity_knowledge_as_a_detector_hypothesis(tmp_path):
    from catalog.games._base import GameDefinition, PlayerRole, RoleContext, RoleControls
    from harnesses.capabilities import CapabilityConfig
    from harnesses.learning import GameKnowledgeStore

    async def run():
        store = GameKnowledgeStore(tmp_path)
        store.remember("fixture-game", "entity_definitions", {
            "entity_type": "avatar", "semantic_role": "player",
            "color_ranges": [{"lower": [200, 20, 20], "upper": [255, 80, 80]}],
            "color_space": "RGB", "min_area": 4, "applicable_scenes": [],
            "source_observation_id": None, "region": None, "shape": "any",
            "recognition_method": "color", "max_area": 500,
            "template_screenshot": None, "template_region": None,
            "template_threshold": .82, "evidence": "red controlled entity",
            "applicable_lifecycle_states": ["active"], "min_width": 1,
            "max_width": 80, "min_height": 1, "max_height": 80}, confidence=.9,
            provenance={"source": "visual_discovery"}, evidence=["prior screenshot detector"])
        harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
            response_mode="v8.1b-coaching", capabilities=CapabilityConfig(
                entity_discovery=True, entity_tracking=True, continuous_capture=False,
                spatial_world_model=False, tactical_vlm=False))
        harness.knowledge_store = store
        game = GameDefinition(game_name="fixture", game_rules="Move the avatar.",
            game_roles=[PlayerRole("player", RoleControls(allowed_keys={"ArrowRight"}),
                RoleContext())], width=320, height=240)
        await harness.activate(HarnessContext("fixture-game", game, None, ActionContract()))
        assert any(item.entity_type == "avatar" for item in harness.visual_entity_descriptions)
        assert harness._cross_episode_knowledge_candidates[0]["revalidation_status"] == "pending"
        await harness.close()

    asyncio.run(run())


def test_confirmed_spatial_player_identity_reaches_semantic_candidate_generation():
    from harnesses.cpu.spatial import SpatialEntity, SpatialSnapshot
    from harnesses.hybrid import _merge_confirmed_spatial_player

    now = 50.0
    episode_id, scene_id, observation_id = "episode", "scene:active", "obs:12"
    player_state = SpatialEntity(track_id="cpu-provisional:player-7",
        semantic_role="unknown", viewport_position=(100.0, 120.0),
        world_position=(100.0, 120.0), velocity=(0.0, 0.0),
        acceleration=(0.0, 0.0), direction=(0.0, 0.0),
        predicted_positions=((100.0, 120.0),), confidence=.9, freshness_s=.05,
        source_observation_id=observation_id, source_timestamp_s=now-.05,
        previous_position=(100.0, 120.0))
    snapshot = SpatialSnapshot(episode_id=episode_id, scene_id=scene_id,
        observation_id=observation_id, timestamp_s=now-.05,
        camera_motion=(0.0, 0.0), camera_confidence=.9,
        entities={player_state.track_id: player_state},
        player_track_id=player_state.track_id, player_identity_confidence=.82,
        player_identity_provenance="confirmed_input_motion_correlation",
        scene_changed=False, processing_ms=2.0)

    # Semantic VLM tracks are fresh, but asynchronous entity filtering has
    # omitted the visual track selected by input-motion correlation.
    entities = [{"track_id": "resource-1", "entity_type": "resource",
        "semantic_role": "resource", "centroid": (700.0, 120.0),
        "confidence": .9, "missed_observations": 0,
        "captured_at_monotonic_s": now-.02, "episode_id": episode_id,
        "scene_id": scene_id},
        {"track_id": "target-1", "entity_type": "target",
         "semantic_role": "target", "centroid": (650.0, 200.0),
         "velocity": (0.0, 20.0), "confidence": .9, "missed_observations": 0,
         "captured_at_monotonic_s": now-.02, "episode_id": episode_id,
         "scene_id": scene_id},
        {"track_id": "threat-1", "entity_type": "hazard",
         "semantic_role": "threat", "centroid": (400.0, 120.0),
         "velocity": (-15.0, 0.0), "confidence": .9, "missed_observations": 0,
         "captured_at_monotonic_s": now-.02, "episode_id": episode_id,
         "scene_id": scene_id}]
    merged = _merge_confirmed_spatial_player(entities, snapshot,
        episode_id=episode_id, scene_id=scene_id, decision_timestamp_s=now)

    explorer = AdaptiveExplorer()
    explorer.viewport = (800, 600)
    explorer._allowed_keys = {"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"}
    explorer._allow_mouse = True
    explorer.update_visual_candidates(merged, timestamp_s=now, episode_id=episode_id,
        scene_id=scene_id, spatial_control=True)
    keys = {str(row.get("_candidate_key", "")) for row in explorer.candidates}
    assert any(key.startswith("approach:resource:") for key in keys)
    assert any(key.startswith("approach:target:") for key in keys)
    assert any(key.startswith("avoid:threat:") for key in keys)
    assert any(key.startswith("spatial-plan:") for key in keys)
    assert any(row.get("semantic_role") == "player" and
        row.get("track_id") == player_state.track_id for row in merged)
    selected_index, _ = explorer._select("spatial-fixture", force_explore=True)
    assert 0 <= selected_index < len(explorer.candidates)


def test_spatial_player_identity_is_not_merged_across_scene_or_when_stale():
    from harnesses.cpu.spatial import SpatialEntity, SpatialSnapshot
    from harnesses.hybrid import _merge_confirmed_spatial_player

    state = SpatialEntity(track_id="player", semantic_role="unknown",
        viewport_position=(20.0, 30.0), world_position=(20.0, 30.0),
        velocity=(0.0, 0.0), acceleration=(0.0, 0.0), direction=(0.0, 0.0),
        predicted_positions=(), confidence=.9, freshness_s=.1,
        source_observation_id="obs", source_timestamp_s=10.0)
    snapshot = SpatialSnapshot("episode", "old-scene", "obs", 10.0,
        (0.0, 0.0), .9, {"player": state}, "player", .9,
        "confirmed_input_motion_correlation", False, 1.0)
    entities = []
    assert _merge_confirmed_spatial_player(entities, snapshot,
        episode_id="episode", scene_id="new-scene",
        decision_timestamp_s=10.1) == []
    assert _merge_confirmed_spatial_player(entities, snapshot,
        episode_id="episode", scene_id="old-scene",
        decision_timestamp_s=10.8) == []


def test_tactical_selection_event_reflects_final_lifecycle_arbitration():
    from harnesses.hybrid import _tactical_selection_event

    suppressed = _tactical_selection_event(request_id="request-1",
        candidate_id="tactical-action", cpu_preferred_candidate_id="cpu-action",
        final_candidate_id=None, final_owner="lifecycle", has_executable_action=False,
        observation_id="obs-9", arbitrated_at_monotonic_s=123.0)
    assert suppressed["selected"] is False
    assert suppressed["changed_cpu_decision"] is False
    assert suppressed["final_owner"] == "lifecycle"

    selected = _tactical_selection_event(request_id="request-1",
        candidate_id="tactical-action", cpu_preferred_candidate_id="cpu-action",
        final_candidate_id="tactical-action", final_owner="cpu", has_executable_action=True,
        observation_id="obs-10", arbitrated_at_monotonic_s=124.0)
    assert selected["selected"] is True
    assert selected["changed_cpu_decision"] is True
    assert selected["observation_id"] == "obs-10"


def test_tactical_recommendation_is_reconciled_with_current_arbitration_not_prior_decision():
    from harnesses.hybrid import _reconcile_tactical_recommendation_event

    recommendation = {"request_id": "request-72", "observation_id": "obs-72",
        "candidate_id": "tactical-down", "cpu_preferred_candidate_id": "cpu-up",
        "changed_cpu_decision": True}
    prior_selection = {"request_id": "request-71", "observation_id": "obs-71",
        "selected": False, "changed_cpu_decision": False}
    current_selection = {"request_id": "request-72", "observation_id": "obs-72",
        "selected": True, "changed_cpu_decision": True, "final_owner": "cpu",
        "cpu_candidate_id": "tactical-down"}

    _reconcile_tactical_recommendation_event(recommendation, current_selection)

    assert recommendation["changed_cpu_decision"] is True
    assert recommendation["selected"] is True
    assert recommendation["final_owner"] == "cpu"
    assert recommendation["cpu_candidate_id"] == "tactical-down"
    assert prior_selection["changed_cpu_decision"] is False


def test_uncertain_lifecycle_with_fresh_cpu_tracks_schedules_semantic_discovery(monkeypatch):
    import harnesses.hybrid as hybrid_module
    from types import SimpleNamespace

    captured = 70_000.0
    monkeypatch.setattr(hybrid_module.time, "monotonic", lambda: captured)
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1c-coaching", objective_reward_mode="disabled",
        capabilities={"slow_llm": True, "entity_discovery": True,
            "entity_tracking": True, "autonomous_object_discovery": True})
    harness.lifecycle_manager.state = "uncertain"
    harness._episode_id = "episode"
    harness.scene_id = "scene:1"
    harness._latest_observation_capture_time = captured
    harness._objective_init_attempts = 5
    harness.strategic_state["objective_model"] = {"current_id": "primary"}
    provisional = [{"track_id": f"cpu-provisional:{i}",
        "entity_type": "provisional_object", "semantic_role": "unknown",
        "confidence": .8, "missed_observations": 0,
        "captured_at_monotonic_s": captured - .02,
        "episode_id": "episode", "scene_id": "scene:1", "provisional": True}
        for i in range(3)]
    harness.entity_worker = SimpleNamespace(is_alive=True, latest=lambda **kwargs:
        SimpleNamespace(payload=provisional, episode_id="episode",
            timestamp_s=captured - .02))
    observation = HarnessObservation(0, 0.0, episode_id="episode",
        observation_id="episode:1", captured_at_monotonic_s=captured,
        screenshot_path="fresh.png")

    assert harness._select_v81c_request_type(observation) == "entity_discovery"
    assert harness._last_capability_route_reason in {
        "missing player definition", "provisional tracks need semantic enrichment"}


def test_unlabelled_cpu_tracks_are_not_rejected_for_missing_vlm_definition():
    from catalog.games._base import GameDefinition, PlayerRole, RoleContext, RoleControls
    from harnesses.actions import ActionContract
    from harnesses.base import HarnessContext
    from harnesses.capabilities import CapabilityConfig
    from harnesses.cpu.frames import VisualProcessingResult

    async def run():
        harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
            response_mode="v8.1b-coaching", capabilities=CapabilityConfig(
                entity_tracking=True, autonomous_object_discovery=True,
                dynamic_cpu_candidates=True, slow_llm=False, tactical_vlm=False))
        controls = RoleControls(allowed_keys={"ArrowLeft", "ArrowRight"}, allow_clicks=True)
        game = GameDefinition(game_name="fixture", game_rules="Move toward visible objects.",
            game_roles=[PlayerRole("player", controls, RoleContext())], width=1600, height=900)
        await harness.explorer.activate(HarnessContext("fixture-game", game, None,
            ActionContract(), 67))
        harness._episode_id = "episode"
        harness.scene_id = "episode:1"
        harness.lifecycle_manager.state = "title"
        captured = time.monotonic()
        row = {"track_id": "cpu-provisional:episode:1", "entity_type": "provisional_object",
            "semantic_role": "unknown", "centroid": (800.0, 450.0),
            "bbox": (790, 440, 810, 460), "velocity": (1.0, 0.0),
            "confidence": .8, "missed_observations": 0, "provisional": True,
            "captured_at_monotonic_s": captured - .01, "track_timestamp_s": captured - .01,
            "episode_id": "episode", "scene_id": "episode:1",
            "coordinate_space": "viewport_pixels"}
        result = VisualProcessingResult("entities", "episode", 1, captured - .01,
            captured, .8, [row], .002)
        events = []
        harness.trace_writer = SimpleNamespace(emit=lambda event_type, payload, **kwargs:
            events.append((event_type, payload)))
        harness._entity_worker_enabled = True
        harness.entity_worker = SimpleNamespace(is_alive=True,
            latest=lambda **_kwargs: result)
        observation = HarnessObservation(step_index=1, t=.2, episode_id="episode",
            observation_id="episode:1", captured_at_monotonic_s=captured,
            visual_frame=SimpleNamespace(frame_id=1, original_size=(1600, 900)))
        HybridHarness._update_visual_entity_candidates(harness, observation, "episode:1")
        telemetry = next(payload for event_type, payload in events
            if event_type == "cpu.dynamic_candidate_evaluation")
        assert telemetry["entity_count"] == 1
        assert not any(item.get("reason") == "lifecycle_or_definition_not_applicable"
            for item in telemetry["filter_rejections"])

    asyncio.run(run())


def test_delayed_entity_discovery_keeps_template_and_rebases_stale_search_region():
    from harnesses.cpu.tracking import VisualEntityDescription
    from harnesses.hybrid import _broaden_stale_entity_search_regions

    description = VisualEntityDescription("player", "player", min_area=20,
        recognition_method="template", template_screenshot="frame.png",
        template_region=(.3, .4, .05, .06), region=(.3, .4, .05, .06))
    fresh, age, stale = _broaden_stale_entity_search_regions([description],
        source_capture_timestamp_s=10.0, registered_at_monotonic_s=10.3)
    assert age == pytest.approx(.3)
    assert not stale and fresh[0].region == description.region

    delayed, age, stale = _broaden_stale_entity_search_regions([description],
        source_capture_timestamp_s=10.0, registered_at_monotonic_s=37.0)
    assert age == pytest.approx(27.0)
    assert stale and delayed[0].region is None
    assert delayed[0].template_screenshot == description.template_screenshot
    assert delayed[0].template_region == description.template_region


def test_v83_minimal_profile_routes_mechanics_from_its_own_action_loop_events():
    from harnesses.vlm.temporal_memory import ActionEffect
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    harness.lifecycle_enabled = False
    harness.objective_reward_mode = "disabled"
    harness._entity_discovery_attempts = 3
    harness.scene_id = "gameplay"
    harness._episode_id = "episode"
    for index in range(5):
        harness.temporal_memory._effects.append(ActionEffect(
            observation_id=f"obs-{index}", t=index, actions=("ArrowLeft",),
            completed=True, errors=(), visual_change=False, scene_changed=False,
            assessment="stagnant", episode_id="episode", scene_id="gameplay",
            context_key="quiet:novel", controller_id=harness.controller_id,
            candidate_id="same-action", execution_id=f"execution-{index}",
            actual_input=True, trial_id=f"trial-{index}"))
        harness.action_sequence_memory.record_trial(trial_id=f"trial-{index}",
            candidate_id="same-action", scene_id="gameplay", context_key="quiet:novel",
            objective_id="primary")
    observation = HarnessObservation(5, 5.0, episode_id="episode", observation_id="obs-5")
    harness._observe_strategic_events(observation, "gameplay", [])
    assert any(event["kind"] == "action_loop" for event in harness._v7_trigger_events)
    assert harness.action_sequence_memory.action_preferences(
        scene_id="gameplay", context_key="quiet:novel", objective_id="primary")["same-action"] < 0
    assert harness._select_v81c_request_type(observation) == "mechanics_discovery"


def test_productive_repeat_rechecks_negative_reward_and_original_scene(tmp_path, monkeypatch):
    from types import SimpleNamespace
    from harnesses.capabilities import CapabilityConfig
    from harnesses.cpu.programs import ExecutionProgressTracker
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching", capabilities=CapabilityConfig(productive_persistence=True))
    harness._game = SimpleNamespace(width=100, height=100, player=SimpleNamespace(
        controls=SimpleNamespace(allowed_keys=("Space",), lifecycle_keys=(), allow_clicks=True)))
    harness.lifecycle_manager.state = "active"
    harness.scene_id = "scene-new"
    screenshot = tmp_path / "current.png"
    Image.new("RGB", (100, 100), "black").save(screenshot)
    now = time.monotonic()
    request = StrategicRequest("old", "ep", "old-obs", now-1, now,
        "collect", source_scene_id="scene-old", source_screenshot_path=str(screenshot))
    program = compile_action_program("tap Space", allowed_keys={"Space"}, width=100,
        height=100, scene_dependent=True)
    proposal = StrategicProposal(request, ActionPlan.empty(), now-1,
        action_program=program, macro_id="old", proposal_id="old-proposal",
        applicability_conditions={"scene_id": "scene-old"})
    harness._productive_macro_sources["old"] = proposal
    tracker = ExecutionProgressTracker()
    record = tracker.start("old", execution_type="macro", objective="collect",
        timestamp_s=now-1, max_repetitions=2, duration_budget_s=15)
    record.positive_rewards = .8
    record.negative_rewards = .9
    tracker.finish("old", state="completed", reason="complete")
    harness.execution_progress_tracker = tracker
    harness._productive_repeat_queue = ["old"]
    observation = HarnessObservation(1, 1, screenshot_path=screenshot,
        episode_id="ep", observation_id="new-obs", captured_at_monotonic_s=now)
    assert harness._build_productive_repeat(observation) is None


def test_repeat_condition_blocks_repetition_when_objective_is_complete(tmp_path, monkeypatch):
    from types import SimpleNamespace
    from harnesses.capabilities import CapabilityConfig
    from harnesses.cpu.programs import ExecutionProgressTracker
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching", capabilities=CapabilityConfig(productive_persistence=True))
    harness._game = SimpleNamespace(width=100, height=100, player=SimpleNamespace(
        controls=SimpleNamespace(allowed_keys=("Space",), lifecycle_keys=(), allow_clicks=True)))
    harness.lifecycle_manager.state = "active"
    harness.scene_id = "scene"
    screenshot = tmp_path / "complete.png"
    Image.new("RGB", (100, 100), "black").save(screenshot)
    now = time.monotonic()
    request = StrategicRequest("old", "ep", "old-obs", now-1, now, "collect",
        source_scene_id="scene", source_screenshot_path=str(screenshot))
    program = compile_action_program("tap Space", allowed_keys={"Space"}, width=100,
        height=100, scene_dependent=True)
    proposal = StrategicProposal(request, ActionPlan.empty(), now-1,
        action_program=program, macro_id="old", proposal_id="old-proposal")
    harness._productive_macro_sources["old"] = proposal
    tracker = ExecutionProgressTracker()
    record = tracker.start("old", execution_type="macro", objective="collect",
        timestamp_s=now-1, max_repetitions=2, duration_budget_s=15,
        completion_condition={"kind": "lifecycle", "state": "active"})
    record.positive_rewards = .8
    tracker.finish("old", state="completed", reason="complete")
    harness.execution_progress_tracker = tracker
    harness._productive_repeat_queue = ["old"]
    monkeypatch.setattr(harness, "_applicability_failures", lambda proposal, obs: [])
    observation = HarnessObservation(1, 1, screenshot_path=screenshot,
        episode_id="ep", observation_id="new-obs", captured_at_monotonic_s=now)
    assert harness._build_productive_repeat(observation) is None


def test_active_program_completion_predicate_requests_immediate_cpu_handoff():
    from harnesses.capabilities import CapabilityConfig
    from harnesses.cpu.programs import ExecutionProgressTracker
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching", capabilities=CapabilityConfig(productive_persistence=True))
    harness.lifecycle_manager.state = "success"
    tracker = ExecutionProgressTracker()
    outcome = tracker.start("macro-1", execution_type="macro", objective="finish level",
        timestamp_s=time.monotonic(), completion_condition={"kind": "lifecycle", "state": "success"})
    harness.execution_progress_tracker = tracker
    harness._evaluate_active_programs(HarnessObservation(1, 1, episode_id="ep"), "scene")
    assert outcome.decision == "complete"
    assert harness._pending_execution_interrupt_reason == "objective_condition_completed"


def test_visual_novelty_or_stagnation_alone_does_not_create_action_penalty():
    from harnesses.vlm.temporal_memory import ActionEffect
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    harness._episode_id = "ep"
    candidate = "action:semantic:approach:target:bot:track-1"
    for index in range(2):
        harness.temporal_memory._effects.append(ActionEffect(
            observation_id=f"o{index}", t=float(index), actions=(), completed=True,
            errors=(), visual_change=False, scene_changed=False, assessment="stagnant",
            episode_id="ep", scene_id="scene", context_key="ctx",
            controller_id=harness.controller_id, candidate_id=candidate,
            execution_id=f"exec-{index}", actual_input=True, trial_id=f"trial-{index}",
            target_id="target:bot:track-1"))
    assert candidate not in harness._ineffective_penalties("scene", "ctx")
    assert harness._ineffective_penalties("scene", "unrelated") == {}
    # Visual change cannot create objective success or offset missing evidence.
    harness.temporal_memory._effects.append(ActionEffect(
        observation_id="o3", t=3.0, actions=(), completed=True, errors=(),
        visual_change=True, scene_changed=False, assessment="changed", episode_id="ep",
        scene_id="scene", context_key="ctx", controller_id=harness.controller_id,
        candidate_id=candidate, execution_id="exec-3", actual_input=True, trial_id="trial-3"))
    assert candidate not in harness._ineffective_penalties("scene", "ctx")


def test_dynamic_response_schemas_are_cached_per_contract_and_candidate_set():
    first = structured_response_schema(COMPACT_RESPONSE_SCHEMA_VERSION, {"a", "b"})
    second = structured_response_schema(COMPACT_RESPONSE_SCHEMA_VERSION, {"b", "a"})
    changed = structured_response_schema(COMPACT_RESPONSE_SCHEMA_VERSION, {"a", "c"})
    assert first == second
    assert first["properties"]["preferred_actions"]["items"]["enum"] == ["a", "b"]
    assert changed["properties"]["preferred_actions"]["items"]["enum"] == ["a", "c"]
    first["properties"]["objective"]["maxLength"] = 1
    assert structured_response_schema(COMPACT_RESPONSE_SCHEMA_VERSION, {"a", "b"})["properties"]["objective"]["maxLength"] == 160


def test_compact_macro_adapter_normalizes_qwen_key_action_vocabulary():
    from harnesses.macros import normalize_provider_program
    assert normalize_provider_program("set_keys Space") == "hold Space 200"
    assert normalize_provider_program("press_keys [ArrowUp, ArrowRight]") == "hold ArrowUp+ArrowRight 200"
    assert normalize_provider_program("set_keys [ArrowRight, ArrowUp] duration 0.2") == "hold ArrowRight+ArrowUp 200"
    assert normalize_provider_program("Space; ArrowDown 0.2; ArrowLeft 200ms") == "tap Space; hold ArrowDown 200; hold ArrowLeft 200"


def test_model_request_audit_keeps_prompts_and_redacts_image_bytes():
    payload = {"messages": [{"role": "system", "content": "the assembled prompt"},
        {"role": "user", "content": [{"type": "text", "text": "controls"},
         {"type": "image_url", "image_url": {"url": "data:image/png;base64,ABCDEF"}}]}],
        "chat_template_kwargs": {"enable_thinking": False}}
    audit = _request_audit_payload(json.dumps(payload))
    assert audit["messages"][0]["content"] == "the assembled prompt"
    assert audit["messages"][1]["content"][0]["text"] == "controls"
    assert "redacted image" in audit["messages"][1]["content"][1]["image_url"]["url"]
    assert audit["chat_template_kwargs"]["enable_thinking"] is False


def test_native_qwen_response_becomes_scene_bound_delayed_keyboard_proposal() -> None:
    async def run() -> None:
        controller = HybridHarness(
            model_id="catalog/models/game2player-4b.yaml",
            response_mode="native-qwen",
            immediate_max_age_s=1.0,
            guidance_max_age_s=30.0,
        )
        controller.vlm = _NativeQwenVLM()
        controller.scene_id = "scene:stable"
        with TemporaryDirectory() as temporary:
            frame = Path(temporary) / "frame.png"
            Image.new("RGB", (64, 64), "black").save(frame)
            observation = HarnessObservation(
                4, 4.0, screenshot_path=frame, remaining_s=90,
                episode_id="ep", observation_id="ep:4",
                captured_at_monotonic_s=time.monotonic(),
            )
            request = StrategicRequest(
                request_id="request-1", episode_id="ep", observation_id="ep:4",
                observation_monotonic_s=time.monotonic() - 10,
                deadline_monotonic_s=time.monotonic() + 30,
                objective="advance gameplay", source_scene_id="scene:stable",
                source_screenshot_path=str(frame),
            )
            proposal = await controller.propose(request, observation)
            assert proposal.response_mode == "native-qwen"
            assert proposal.immediate_action == {"action": "press_key", "key": "Space"}
            assert proposal.max_observation_age_s == 30.0
            assert proposal.applicability_conditions == {"scene_id": "scene:stable"}
            assert proposal.is_valid_for(observation, time.monotonic())
            assert controller.metrics["native_actions_proposed"] == 1
            assert controller.metrics["model_response_events"][0]["thinking_observed"] is False
        await controller.close()

    asyncio.run(run())


def test_registered_detectors_process_captured_cavebots_and_asteroid_streams():
    from pathlib import Path
    import threading
    from types import SimpleNamespace
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.cpu.tracking import ObjectTracker, VisualEntityDescription
    from harnesses.hybrid import HybridHarness

    fixtures = Path(__file__).parent / "fixtures" / "visual_stream"

    def make_harness(description, viewport):
        tracker = ObjectTracker(max_distance=96)
        return SimpleNamespace(
            visual_entity_descriptions=[description], visual_entity_trackers={description.entity_type: tracker},
            _entity_detection_results={}, _entity_worker_lock=threading.RLock(), entity_worker=None,
            scene_id="fixture-scene", lifecycle_manager=SimpleNamespace(state="active"),
            explorer=SimpleNamespace(viewport=viewport), entity_detector_budget=1,
            entity_detector_budget_s=.012,
            _entity_detector_revisions={description.entity_type:
                HybridHarness._entity_detection_revision(description)},
            _entity_detector_health={})

    cave_dir = fixtures / "cavebots"
    cave_source = cave_dir / "frame_00000589.jpg"
    cave_region = (.888, .485, .03, .045)
    cave = VisualEntityDescription("core", "player", min_area=250, max_area=2500,
        region=cave_region, recognition_method="template", template_screenshot=str(cave_source),
        template_region=cave_region, template_threshold=.75)
    cave_harness = make_harness(cave, (1600, 900))
    cave_results = []
    def replay_cave_source(raw_id, replay_start):
        image_bytes = (cave_dir / f"frame_{raw_id}.jpg").read_bytes()
        source_id = int(raw_id)
        frame = preprocess_frame(CapturedFrame(source_id, "cave-episode", replay_start,
            replay_start, image_bytes, source_format="jpeg", source="captured-fixture",
            source_scene_id="fixture-scene", source_lifecycle_state="active"))
        rows = []
        # The worker may spend multiple scheduled detector slices on this
        # immutable source frame. Keep its real ID and capture time stable;
        # processing retries are not new observations.
        for _slice_index in range(10):
            rows, _ = HybridHarness._process_visual_entity_frame(cave_harness, frame)
            if not cave_harness.visual_entity_trackers["core"].has_pending_search:
                break
        return rows
    for raw_id, replay_start in (("00000589", 1000.0), ("00000993", 1000.7),
                                 ("00002020", 1001.4), ("00002244", 1002.1)):
        rows = replay_cave_source(raw_id, replay_start)
        cave_results.append((int(raw_id), rows))
    assert any(row["frame_id"] == 589 for row in cave_results[0][1])
    assert any(row["frame_id"] == 993 for row in cave_results[1][1])
    assert all(not any(row["frame_id"] == frame_id for row in rows)
               for frame_id, rows in cave_results[2:])
    assert len({row["track_id"] for _, rows in cave_results[:2] for row in rows}) == 1

    asteroid_dir = fixtures / "asteroid_capitalist"
    threat = VisualEntityDescription("red_ship", "threat",
        color_ranges=({"lower": [100, 0, 0], "upper": [255, 95, 95]},),
        min_area=10, max_area=10000)
    asteroid_harness = make_harness(threat, (1600, 900))
    fresh_counts = []
    captured_ids = (806, 809, 813, 818, 822, 826, 830, 833)
    for frame_id in captured_ids:
        captured_at = 2000.0 + frame_id / 20.0
        frame = preprocess_frame(CapturedFrame(frame_id, "asteroid-episode", captured_at,
            captured_at, (asteroid_dir / f"frame_{frame_id:08d}.jpg").read_bytes(),
            source_format="jpeg", source="captured-fixture",
            source_scene_id="fixture-scene", source_lifecycle_state="active"))
        rows, _ = HybridHarness._process_visual_entity_frame(asteroid_harness, frame)
        fresh_counts.append(sum(row["frame_id"] == frame_id for row in rows))
    assert all(count > 0 for count in fresh_counts)
    assert asteroid_harness.visual_entity_trackers["red_ship"].processing_stats["completed_searches"] >= len(captured_ids)

    # This is the actual player definition returned by the recorded Asteroid
    # Capitalist discovery response (source observation 958), tested against
    # its retained source frame (frame 3813), rather than a proxy color label.
    discovered_player = VisualEntityDescription("player_ship", "player",
        min_area=100, max_area=1800, region=(.009, .419, .035, .064),
        recognition_method="color", color_space="RGB", shape="any",
        color_ranges=({"lower": [80, 150, 35], "upper": [180, 255, 150]},
                      {"lower": [190, 190, 190], "upper": [255, 255, 255]}))
    player_harness = make_harness(discovered_player, (1600, 900))
    player_frame = preprocess_frame(CapturedFrame(3813, "asteroid-episode", 3000.0,
        3000.0, (asteroid_dir / "frame_00003813.jpg").read_bytes(),
        source_format="jpeg", source="captured-fixture", source_scene_id="fixture-scene",
        source_lifecycle_state="active"))
    player_rows, _ = HybridHarness._process_visual_entity_frame(player_harness, player_frame)
    assert any(row["semantic_role"] == "player" and row["frame_id"] == 3813 and
               row["source_observation_id"].endswith(":3813") and
               row["captured_at_monotonic_s"] == 3000.0
               for row in player_rows)


def test_detector_priority_services_player_then_actionable_before_environment():
    import threading
    from types import SimpleNamespace
    from io import BytesIO
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.cpu.tracking import ObjectTracker, VisualEntityDescription
    from harnesses.hybrid import HybridHarness

    image = Image.new("RGB", (40, 30), "black")
    buf = BytesIO(); image.save(buf, format="PNG")
    descriptions = [VisualEntityDescription("z_environment", "environment"),
        VisualEntityDescription("b_target", "target"),
        VisualEntityDescription("a_player", "player")]
    order = []
    class Tracker(ObjectTracker):
        def update(self, image, description, **kwargs):
            order.append(description.entity_type)
            return []
    harness = SimpleNamespace(visual_entity_descriptions=descriptions,
        visual_entity_trackers={row.entity_type: Tracker() for row in descriptions},
        _entity_detection_results={}, _entity_worker_lock=threading.RLock(), entity_worker=None,
        scene_id="scene", lifecycle_manager=SimpleNamespace(state="active"),
        explorer=SimpleNamespace(viewport=(40, 30)), entity_detector_budget=2,
        entity_detector_budget_s=.012, _entity_detector_cursor=0)
    frame = preprocess_frame(CapturedFrame(1, "ep", 1, 1, buf.getvalue(),
        source_format="png", source_scene_id="scene", source_lifecycle_state="active"))
    HybridHarness._process_visual_entity_frame(harness, frame)
    assert order == ["a_player", "b_target"]


def test_detector_refinement_retains_entity_identity_until_fresh_match():
    from pathlib import Path
    from types import SimpleNamespace
    from PIL import ImageDraw
    from harnesses.cpu.tracking import ObjectTracker, VisualEntityDescription
    from harnesses.hybrid import HybridHarness

    red = VisualEntityDescription("orb", "resource",
        color_ranges=({"lower": [200, 0, 0], "upper": [255, 30, 30]},), min_area=4)
    green = replace(red, color_ranges=({"lower": [0, 200, 0], "upper": [30, 255, 30]},))
    tracker = ObjectTracker()
    image = Image.new("RGB", (80, 40), "black")
    ImageDraw.Draw(image).rectangle((30, 15, 38, 23), fill=(240, 0, 0))
    old_track = tracker.update(image, red, observation_id="source", timestamp_s=1.0,
        scene_id="scene", frame_id=1)[0]
    harness = SimpleNamespace(visual_entity_descriptions=[red],
        visual_entity_trackers={"orb": tracker}, explorer=SimpleNamespace(
            invalidate_visual_candidates=lambda _items: None),
        _entity_worker_lock=__import__("threading").RLock(), _entity_detection_results={},
        _previous_entity_descriptions=(red,), capabilities=SimpleNamespace(entity_tracking=True))
    HybridHarness.configure_visual_entities(harness, [green])
    assert harness.visual_entity_trackers["orb"] is tracker
    assert tracker.tracks[old_track.track_id].track_id == old_track.track_id
    assert "orb" in tracker._refinement_pending_types
    revised = image.copy(); ImageDraw.Draw(revised).rectangle((31, 15, 39, 23), fill=(0, 240, 0))
    result = tracker.update(revised, green, observation_id="refined", timestamp_s=1.1,
        scene_id="scene", frame_id=2)
    assert result and result[0].track_id == old_track.track_id
    assert result[0].last_frame_id == 2
    assert "orb" not in tracker._refinement_pending_types


def test_detector_health_counts_resumes_expiration_and_completion():
    import time
    from types import SimpleNamespace
    from PIL import ImageDraw
    from harnesses.cpu.tracking import ObjectTracker, VisualEntityDescription
    from harnesses.hybrid import HybridHarness

    image = Image.new("RGB", (64, 48), "black")
    ImageDraw.Draw(image).rectangle((10, 10, 25, 25), fill=(240, 0, 0))
    description = VisualEntityDescription("red", "target",
        ({"lower": [200, 0, 0], "upper": [255, 20, 20]},), min_area=1)
    tracker = ObjectTracker()
    now = time.monotonic()
    harness = SimpleNamespace(_entity_detector_health={}, _entity_detector_revisions={"red": "rev"})
    first = SimpleNamespace(episode_id="ep", frame_id=1, captured_at_monotonic_s=now)
    tracker.update(image, description, observation_id="old", timestamp_s=now,
        scene_id="scene", frame_id=1, deadline_s=time.perf_counter()-1)
    HybridHarness._record_entity_detector_health(harness, "red", frame=first, tracker=tracker)
    second = SimpleNamespace(episode_id="ep", frame_id=2,
        captured_at_monotonic_s=now+.7)
    tracks = tracker.update(image, description, observation_id="new", timestamp_s=now+.7,
        scene_id="scene", frame_id=2, deadline_s=time.perf_counter()+.1)
    HybridHarness._record_entity_detector_health(harness, "red", frame=second,
        tracker=tracker, tracks=tracks)
    health = harness._entity_detector_health["red"]
    assert health["searches_started"] == 2
    assert health["resumed_slices"] == 1
    assert health["expired_searches"] == 1
    assert health["completed_searches"] == 1


def test_detector_health_trace_preserves_unreported_search_deltas():
    import time
    from types import SimpleNamespace
    from PIL import ImageDraw
    from harnesses.cpu.tracking import ObjectTracker, VisualEntityDescription
    from harnesses.hybrid import HybridHarness

    class Writer:
        def __init__(self):
            self.events = []
        def emit(self, event_type, payload, **_kwargs):
            self.events.append((event_type, payload))

    image = Image.new("RGB", (128, 96), "black")
    ImageDraw.Draw(image).rectangle((20, 20, 50, 55), fill=(240, 0, 0))
    description = VisualEntityDescription("red", "target",
        ({"lower": [200, 0, 0], "upper": [255, 20, 20]},), min_area=1)
    tracker, writer = ObjectTracker(), Writer()
    now = time.monotonic()
    harness = SimpleNamespace(_entity_detector_health={}, _entity_detector_revisions={"red": "rev"},
        trace_writer=writer)
    for index, deadline in ((1, time.perf_counter()-1),
                            (2, time.perf_counter()-1),
                            (3, time.perf_counter()+.2)):
        timestamp = now + (index-1)*.1
        tracker.update(image, description, observation_id=f"obs:{index}",
            timestamp_s=timestamp, scene_id="scene", frame_id=index, deadline_s=deadline)
        frame = SimpleNamespace(episode_id="ep", frame_id=index,
            captured_at_monotonic_s=timestamp, elapsed_gameplay_s=index*.1)
        HybridHarness._record_entity_detector_health(harness, "red", frame=frame,
            tracker=tracker)
    payloads = [payload for event, payload in writer.events if event == "visual.detector_search"]
    assert sum(row["searches_started_delta"] for row in payloads) == tracker.processing_stats["searches_started"]
    assert sum(row["completed_searches_delta"] for row in payloads) == tracker.processing_stats["completed_searches"]
    assert sum(row["resumed_slices_delta"] for row in payloads) == tracker.processing_stats["resumed_slices"]
    assert payloads[-1]["searches_started_total"] == 1
    assert payloads[-1]["completed_searches_total"] == 1


def test_entity_tracking_evidence_uses_source_frame_and_missing_frame():
    from types import SimpleNamespace
    from harnesses.hybrid import HybridHarness

    class Writer:
        def emit(self, *_args, **_kwargs):
            pass

    source = SimpleNamespace(episode_id="ep", frame_id=10,
        captured_at_monotonic_s=1.0, compressed_rgb=b"source")
    observation = SimpleNamespace(episode_id="ep", frame_id=11,
        captured_at_monotonic_s=1.1, compressed_rgb=b"later")
    missing = SimpleNamespace(episode_id="ep", frame_id=12,
        captured_at_monotonic_s=1.2, compressed_rgb=b"missing")
    retained = []
    track = SimpleNamespace(entity_type="player", track_id="p:1",
        missed_observations=0, last_timestamp_s=1.0, confidence=.9,
        centroid=(5.0, 6.0), bbox=(1.0, 2.0, 9.0, 10.0),
        last_frame_id=10, last_observation_id="obs:10")
    harness = SimpleNamespace(trace_writer=Writer(), _entity_track_event_state={},
        _entity_detector_revisions={"player": "rev"},
        visual_entity_descriptions=[SimpleNamespace(entity_type="player", semantic_role="player")],
        _entity_source_frame_cache={("ep", "10"): source},
        _retain_entity_evidence_frame=lambda frame, reason: retained.append((frame.frame_id, reason)))

    HybridHarness._record_entity_track_transitions(harness, "player", frame=observation,
        tracker=None, tracks=[track], image_size=(20, 20), viewport_size=(20, 20),
        scene_id="scene")
    assert retained == [(10, "entity_tracking_source:appeared:player")]

    HybridHarness._record_entity_track_transitions(harness, "player", frame=missing,
        tracker=None, tracks=[], image_size=(20, 20), viewport_size=(20, 20),
        scene_id="scene")
    assert retained[-2:] == [
        (10, "entity_tracking_source:missing:player"),
        (12, "entity_tracking_absence:missing:player"),
    ]


def test_detector_health_trace_includes_bounded_viewport_track_provenance():
    import time
    from types import SimpleNamespace
    from PIL import ImageDraw
    from harnesses.cpu.tracking import ObjectTracker, VisualEntityDescription
    from harnesses.hybrid import HybridHarness

    class Writer:
        def __init__(self):
            self.events = []
        def emit(self, event_type, payload, **_kwargs):
            self.events.append((event_type, payload))

    image = Image.new("RGB", (64, 48), "black")
    ImageDraw.Draw(image).rectangle((10, 10, 25, 25), fill=(240, 0, 0))
    description = VisualEntityDescription("red", "target",
        ({"lower": [200, 0, 0], "upper": [255, 20, 20]},), min_area=1)
    tracker, writer = ObjectTracker(), Writer()
    now = time.monotonic()
    harness = SimpleNamespace(_entity_detector_health={}, _entity_detector_revisions={"red": "rev"},
        trace_writer=writer, _visual_entity_scene_id="scene")
    tracks = tracker.update(image, description, observation_id="obs:9", timestamp_s=now,
        scene_id="scene", frame_id=9, deadline_s=time.perf_counter()+.2)
    frame = SimpleNamespace(episode_id="ep", frame_id=9, captured_at_monotonic_s=now,
        elapsed_gameplay_s=0.0)
    HybridHarness._record_entity_detector_health(harness, "red", frame=frame,
        tracker=tracker, tracks=tracks, image_size=image.size, viewport_size=(128, 96),
        scene_id="scene")
    payload = next(payload for kind, payload in writer.events if kind == "visual.detector_search")
    assert payload["fresh_track_count"] == 1
    row = payload["fresh_tracks"][0]
    assert row["track_id"] == tracks[0].track_id
    assert row["source_observation_id"] == "obs:9"
    assert row["source_frame_id"] == 9
    assert row["episode_id"] == "ep"
    assert row["scene_id"] == "scene"
    assert row["detector_revision"] == "rev"
    assert payload["coordinate_space"] == "viewport_pixels"
    assert row["bbox_viewport_px"] == [20, 20, 52, 52]
    assert len(row["velocity_viewport_px_s"]) == 2


def test_detector_health_does_not_label_expired_tracks_as_fresh():
    from types import SimpleNamespace
    from harnesses.hybrid import HybridHarness

    class Writer:
        def __init__(self): self.events = []
        def emit(self, kind, payload, **_kwargs): self.events.append((kind, payload))

    writer = Writer()
    old_track = SimpleNamespace(entity_type="avatar", track_id="player-1",
        missed_observations=0, last_timestamp_s=10.0, confidence=.95,
        bbox=(1.0, 2.0, 9.0, 10.0), centroid=(5.0, 6.0), velocity=(0.0, 0.0),
        last_frame_id=5, last_observation_id="obs:5")
    tracker = SimpleNamespace(has_pending_search=False, last_search_diagnostics={})
    harness = SimpleNamespace(_entity_detector_health={}, _entity_detector_revisions={"avatar": "rev"},
        trace_writer=writer, _visual_entity_scene_id="scene")

    HybridHarness._record_entity_detector_health(harness, "avatar",
        frame=SimpleNamespace(episode_id="ep", frame_id=20,
            captured_at_monotonic_s=11.0, elapsed_gameplay_s=1.0),
        tracker=tracker, tracks=[old_track], image_size=(20, 20), viewport_size=(20, 20),
        scene_id="scene")

    payload = next(data for kind, data in writer.events if kind == "visual.detector_search")
    assert payload["fresh_track_count"] == 0
    assert payload["fresh_tracks"] == []
    assert payload["stale_track_count"] == 1


class _NativeQwenVLM:
    async def step(self, _observation):
        return Decision(
            plan=ActionPlan([{"action": "press_key", "key": "Space"}]),
            model_output='<tool_call>{"name":"computer_use","arguments":{"action":"press_key","key":"Space"}}</tool_call>',
            finish_reason="stop",
        )

    async def close(self):
        return None


def test_macro_first_contract_requires_explicit_macro_or_cpu_mode() -> None:
    guidance = {"scene_interpretation": "menu", "immediate_objective": "start"}
    mode, parsed, source, dependent, reason = parse_macro_first_response(json.dumps({
        "mode": "macro", "action_program": {"source": "tap Space", "scene_dependent": True},
        "reason": "start the game", "guidance": guidance,
    }))
    assert (mode, source, dependent, reason) == ("macro", "tap Space", True, "start the game")
    assert parsed.immediate_objective == "start"
    mode, _, source, _, reason = parse_macro_first_response(json.dumps({
        "mode": "cpu", "action_program": None, "reason": "screen is ambiguous",
        "guidance": guidance,
    }))
    assert mode == "cpu" and source is None and reason == "screen is ambiguous"
    for invalid in (
        {"mode": "macro", "action_program": None, "reason": "x", "guidance": guidance},
        {"mode": "cpu", "action_program": {"source": "tap Space"}, "reason": "x", "guidance": guidance},
    ):
        try:
            parse_macro_first_response(json.dumps(invalid))
        except ValueError:
            pass
        else:
            raise AssertionError("incomplete macro-first response was accepted")


def test_qwen_tool_call_decodes_shared_guidance_note() -> None:
    note = json.dumps({"scene_interpretation": "arena", "immediate_objective": "survive"})
    content = "<tool_call>" + json.dumps({
        "name": "computer_use", "arguments": {"action": "wait", "note": note},
    }) + "</tool_call>"
    actions, _ = parse_qwen_action(content, 320, 240)
    arguments = chat_tool_arguments({"choices": [{"message": {"content": content}}]})
    assert actions == [{"action": "wait"}]
    assert arguments is not None
    assert parse_guidance(arguments["note"]).immediate_objective == "survive"


def test_qwen_backend_prompt_includes_current_hybrid_context(monkeypatch) -> None:
    profile = load_model("game2player-4b")
    from dataclasses import replace
    profile = replace(profile, base_url="http://127.0.0.1:30000/v1",
                      request_options=profile.thinking_request("off"))
    note = json.dumps({"scene_interpretation": "arena", "immediate_objective": "survive"})
    response_text = "<tool_call>" + json.dumps({
        "name": "computer_use", "arguments": {"action": "wait", "note": note},
    }) + "</tool_call>"
    sent = {}

    def fake_post(_url, payload, **_kwargs):
        sent.update(payload)
        return {"choices": [{"message": {"content": response_text}}]}

    import agents.backends as backend_module
    monkeypatch.setattr(backend_module, "_post_json", fake_post)
    turn = HttpChatBackend().run(
        profile,
        Observation(Path("unused.png"), 320, 240, "data:image/png;base64,AA==", "AA=="),
        "hybrid instructions",
        [
            ContextEntry("text", "user", text='{"cpu_action_candidates":["2:ArrowRight:set_keys"]}', field="game_knowledge"),
            ContextEntry("text", "user", text="Game time remaining: 20 seconds.", field="timing"),
        ],
        ActionContract(),
    )
    user_content = sent["messages"][-1]["content"]
    assert any("cpu_action_candidates" in part.get("text", "") for part in user_content)
    assert any("Game time remaining" in part.get("text", "") for part in user_content)
    assert "response_format" not in sent and "tools" not in sent
    assert sent["chat_template_kwargs"] == {"enable_thinking": False}
    assert turn.actions == [{"action": "wait"}]


def test_qwen_backend_sends_sglang_json_schema_mode_for_structured_responses(monkeypatch) -> None:
    from dataclasses import replace
    from agents.codecs import structured_response_arguments

    profile = load_model("game2player-4b")
    profile = replace(profile, base_url="http://127.0.0.1:30000/v1")
    expected = {"objective": "move", "controller": {"source": "class Controller: ..."}}
    content = json.dumps(expected)
    sent = {}
    def fake_post(_url, payload, **_kwargs):
        sent.update(payload)
        return {"choices": [{"message": {"content": content}}]}

    import agents.backends as backend_module
    monkeypatch.setattr(backend_module, "_post_json", fake_post)
    contract = ActionContract(
        structured_schema={"type": "object", "properties": {
            "objective": {"type": "string"}, "controller": {"type": "object"}},
            "required": ["objective", "controller"]},
        structured_name="gameplay_response")
    turn = HttpChatBackend().run(
        profile,
        Observation(Path("unused.png"), 320, 240, "data:image/png;base64,AA==", "AA=="),
        "structured prompt", [], contract)
    assert sent["response_format"]["type"] == "json_schema"
    assert sent["response_format"]["json_schema"]["name"] == "gameplay_response"
    assert sent["response_format"]["json_schema"]["schema"] == contract.structured_schema
    assert "tools" not in sent
    assert turn.actions == []
    assert structured_response_arguments(turn.response, "gameplay_response") == expected


def test_strata_profile_resolves_openai_multimodal_v6_configuration():
    profile = load_model("strata-qwen3.8-flash-next-iq3_s")
    assert profile.backend == "http_chat"
    assert profile.codec == "qwen"
    assert profile.model == "qwen3.8-flash-next-iq3_s"
    assert profile.base_url == "http://127.0.0.1:8080/v1"
    assert profile.api_key_env == ()
    assert profile.context_capacity == 65536
    assert profile.max_tokens == 4096
    assert profile.thinking_request("medium") == {"reasoning_effort": "medium"}
    assert profile.thinking_request("off") == {"chat_template_kwargs": {"enable_thinking": False}}


def test_strata_backend_serializes_image_and_decodes_full_v6_schema(monkeypatch):
    from agents.codecs import structured_response_arguments

    profile = load_model("strata-qwen3.8-flash-next-iq3_s")
    profile = replace(profile, request_options=profile.thinking_request("medium"))
    payload_seen = {}
    expected = {"mode": "cpu", "objective": "move toward the door"}

    def fake_post(url, payload, **kwargs):
        payload_seen.update({"url": url, "payload": payload, "kwargs": kwargs})
        return {"choices": [{"finish_reason": "stop", "message": {
            "content": json.dumps(expected),
        }}], "usage": {"prompt_tokens": 1200, "completion_tokens": 90}}

    import agents.backends as backend_module
    monkeypatch.setattr(backend_module, "_post_json", fake_post)
    contract = ActionContract(structured_schema=V6_RESPONSE_SCHEMA,
                              structured_name="gameplay_response")
    screenshot = "data:image/png;base64,AAECAw=="
    turn = HttpChatBackend().run(
        profile,
        Observation(Path("existing-benchmark.png"), 640, 480, screenshot, "AAECAw=="),
        "full V6 instructions", [], contract)

    assert payload_seen["url"] == "http://127.0.0.1:8080/v1/chat/completions"
    content = payload_seen["payload"]["messages"][-1]["content"]
    image = next(part for part in content if part["type"] == "image_url")
    assert image["image_url"]["url"] == screenshot
    assert payload_seen["payload"]["response_format"]["type"] == "json_schema"
    assert payload_seen["payload"]["response_format"]["json_schema"]["schema"] == V6_RESPONSE_SCHEMA
    assert payload_seen["payload"]["max_tokens"] == 4096
    assert payload_seen["payload"]["reasoning_effort"] == "medium"
    assert structured_response_arguments(turn.response, "gameplay_response") == expected


def test_qwen_native_decoder_rejects_truncated_tool_calls(monkeypatch) -> None:
    profile = load_model("game2player-4b")
    profile = __import__("dataclasses").replace(profile, base_url="http://127.0.0.1:30000/v1")
    import agents.backends as backend_module
    monkeypatch.setattr(backend_module, "_post_json", lambda *_args, **_kwargs: {
        "choices": [{"finish_reason": "length", "message": {"content":
            '<tool_call>{"name":"computer_use","arguments":{"action":"press_key","key":"a"}}</tool_call>'}}]})
    turn = HttpChatBackend().run(
        profile, Observation(Path("unused.png"), 320, 240,
            "data:image/png;base64,AA==", "AA=="), "native prompt", [], ActionContract())
    assert turn.actions == []
    assert turn.error == "model response truncated at output-token limit"
    assert turn.finish_reason == "length"


def test_game2player_profiles_are_configured_for_sglang() -> None:
    for model_id in ("game2player-4b", "game2player-9b"):
        profile = load_model(model_id)
        assert profile.backend == "http_chat"
        assert profile.codec == "qwen"
        assert profile.serve is not None
        assert profile.serve.engine == "sglang"


def test_official_games_receive_documented_input_semantics_and_lifecycle_keys() -> None:
    games = load_practice_games()
    blarg = _game_context(games["blarglike"], 67, ActionContract())
    blarg_controls = blarg.game.player.controls
    assert all(blarg_controls.input_semantics[key] == "discrete" for key in
               ("ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"))
    assert blarg_controls.lifecycle_keys == {"r"}
    assert not blarg_controls.allow_clicks
    offline = _game_context(games["off_line"], 67, ActionContract()).game.player.controls
    assert offline.lifecycle_keys == {"Space"}
    cavebots = _game_context(games["cavebots"], 67, ActionContract()).game.player.controls
    assert cavebots.input_semantics["ArrowLeft"] == "continuous"
    assert cavebots.input_semantics["q"] == "discrete"
    assert cavebots.allow_clicks


def test_strategic_guidance_has_longer_age_than_immediate_actions() -> None:
    request = StrategicRequest("r", "ep", "ep:0", 10.0, 100.0, "survive")
    guidance = StrategicGuidance("arena", "survive")
    proposal = StrategicProposal(
        request, ActionPlan.empty(),
        created_at_monotonic_s=11.0, guidance=guidance, guidance_max_age_s=30.0,
        max_observation_age_s=1.0,
    )
    observation = HarnessObservation(
        1, 2.0, episode_id="ep", captured_at_monotonic_s=20.0,
    )
    assert proposal.is_guidance_valid_for(observation, 20.0)
    assert not proposal.is_valid_for(observation, 20.0)
    other = HarnessObservation(1, 2.0, episode_id="other", captured_at_monotonic_s=20.0)
    assert not proposal.is_guidance_valid_for(other, 20.0)


def test_cpu_explorer_selection_responds_to_guidance() -> None:
    explorer = AdaptiveExplorer()
    explorer.candidates = [
        {"action": "set_keys", "keys": ["a"]},
        {"action": "set_keys", "keys": ["d"]},
    ]
    for index, candidate in enumerate(explorer.candidates):
        action_id = explorer._action_id(index, candidate)
        explorer.stats[("ctx", action_id)] = [0.0, 1.0]
    recommended = explorer._action_id(1, explorer.candidates[1])
    explorer.set_guidance(StrategicGuidance("screen", "move right", preferred_actions=(recommended,)))
    chosen, rationale = explorer._select("ctx", force_explore=False)
    assert chosen == 1
    assert "VLM-preferred" in rationale


class _WaitingVLM:
    def __init__(self):
        self.gate = asyncio.Event()

    async def reset(self, _context):
        return None

    async def step(self, _observation):
        await self.gate.wait()

    async def close(self):
        self.gate.set()


class _GuidingVLM:
    async def reset(self, _context):
        return None

    async def step(self, observation):
        facts = observation.game_knowledge.facts
        candidates = next(json.loads(item.value) for item in facts if item.key == "cpu_action_candidates")
        return Decision(
            plan=ActionPlan([{"action": "wait"}]),
            note=json.dumps({
                "scene_interpretation": "play screen",
                "immediate_objective": "keep moving",
                "preferred_actions": [candidates[-1]["id"]],
                "ineffective_actions": [],
                "recommended_trial_duration_s": 0.4,
                "rationale": "try the last available candidate",
            }),
        )

    async def close(self):
        return None


class _MacroVLM:
    def __init__(self, source: str = "tap Space 2", scene_dependent: bool = False):
        self.source = source
        self.scene_dependent = scene_dependent

    async def reset(self, _context):
        return None

    async def step(self, _observation):
        return Decision(
            plan=ActionPlan([{"action": "wait"}]),
            note=json.dumps({
                "guidance": {"scene_interpretation": "active game",
                             "immediate_objective": "move forward"},
                "action_program": {"source": self.source,
                                   "scene_dependent": self.scene_dependent},
            }),
        )

    async def close(self):
        return None


def test_cpu_decision_does_not_wait_for_background_inference() -> None:
    async def run() -> None:
        game = SimpleNamespace(
            game_rules="Survive and press Space to fire.", width=320, height=240,
            player=SimpleNamespace(
                controls=SimpleNamespace(allowed_keys={"Space"}, allow_clicks=False),
                context=SimpleNamespace(control_notes="Press Space to fire."),
            ),
        )
        controller = HybridHarness(model_id=str(Path("catalog/models/codex-player.yaml")))
        waiting = _WaitingVLM()
        controller.vlm = waiting
        context = HarnessContext("game", game, None, ActionContract(), seed=67)
        await controller.activate(context)
        controller.explorer.candidates.append({
            "_candidate_key": "behavior:follow_target:resource:goal:resource-1",
            "_behavior_type": "follow_target", "_behavior_objective": "reach the resource",
            "_behavior_objective_id": "goal", "_behavior_target_track_id": "resource-1",
            "_behavior_expected_effect": "player moves closer to resource",
            "action": "press_key", "key": "Space"})
        controller._update_visual_entity_candidates = lambda *args, **kwargs: None
        trace_events = []
        controller.trace_writer = SimpleNamespace(emit=lambda event_type, payload, **kwargs:
            trace_events.append((event_type, payload, kwargs)))
        with TemporaryDirectory() as temporary:
            frame = Path(temporary) / "frame.png"
            Image.new("RGB", (64, 64), "black").save(frame)
            observation = HarnessObservation(
                0, 0.0, screenshot_path=frame, remaining_s=100.0,
                episode_id="episode", observation_id="episode:0",
                captured_at_monotonic_s=time.monotonic(),
            )
            started = time.monotonic()
            proposal = await controller.decide(observation)
            elapsed = time.monotonic() - started
            assert elapsed < 0.5
            assert proposal.decision.plan.actions
            selection = next(payload for kind, payload, _ in trace_events
                             if kind == "cpu.action_selection")
            assert selection["observation_id"] == "episode:0"
            assert selection["candidate_scores"]
            assert all("action" in row and "score" in row and "expected_effect" in row
                       for row in selection["candidate_scores"])
            pool = next(payload for kind, payload, _ in trace_events
                if kind == "cpu.dynamic_candidate_pool")
            assert pool["candidate_count"] > 0
            assert pool["source_observation_id"] == "episode:0"
            assert any(row["candidate_id"] == next(score["candidate_id"]
                for score in selection["candidate_scores"]
                if score.get("behavior_metadata", {}).get("behavior_type") == "follow_target")
                for row in pool["behavior_candidates"])
            behavior_score = next(row for row in selection["candidate_scores"]
                if row.get("behavior_metadata", {}).get("behavior_type") == "follow_target")
            assert behavior_score["eligible"] is True
            assert behavior_score["applicable"] is True
            assert behavior_score["applicability"] == "generated_from_current_observation"
            assert isinstance(behavior_score["score_components"], dict)
            assert selection["candidate_id"] == proposal.candidate_id
            assert controller.last_trace["entity_tracking"]["track_count"] == 0
            assert controller._task is not None and not controller._task.done()
            await controller.close()

    asyncio.run(run())


def test_structured_guidance_is_applied_on_shared_cpu_path() -> None:
    async def run() -> None:
        game = SimpleNamespace(
            game_rules="Survive and press Space to fire.", width=320, height=240,
            player=SimpleNamespace(
                controls=SimpleNamespace(allowed_keys={"Space"}, allow_clicks=False),
                context=SimpleNamespace(control_notes="Press Space to fire."),
            ),
        )
        controller = HybridHarness(model_id=str(Path("catalog/models/codex-player.yaml")))
        controller.vlm = _GuidingVLM()
        await controller.activate(HarnessContext("game", game, None, ActionContract(), seed=5))
        with TemporaryDirectory() as temporary:
            frame = Path(temporary) / "frame.png"
            Image.new("RGB", (64, 64), "black").save(frame)
            first = HarnessObservation(0, 0.0, screenshot_path=frame, remaining_s=100,
                                      episode_id="ep", observation_id="ep:0",
                                      captured_at_monotonic_s=time.monotonic())
            first_proposal = await controller.decide(first)
            assert first_proposal.candidate_id is not None
            assert controller.explorer.confirm_physical_dispatch(
                first_proposal.candidate_id, first_proposal.candidate_trial_id,
                time.monotonic())
            await asyncio.sleep(0)
            second = HarnessObservation(1, 0.2, screenshot_path=frame, remaining_s=99.8,
                                        episode_id="ep", observation_id="ep:1",
                                        captured_at_monotonic_s=time.monotonic())
            proposal = await controller.decide(second)
            assert controller.last_trace["guidance_valid"]
            assert "VLM-preferred" in (proposal.decision.thinking or "")
            assert controller.metrics["guidance_influence_proposals"] == 1
            assert controller.last_trace["selected_action"] == proposal.decision.plan.actions[0]
            await controller.close()

    asyncio.run(run())


def test_fresh_macro_proposal_appears_on_the_controller_contract() -> None:
    async def run() -> None:
        game = SimpleNamespace(
            game_rules="Use Space to jump.", width=320, height=240,
            player=SimpleNamespace(
                controls=SimpleNamespace(allowed_keys={"Space"}, allow_clicks=False),
                context=SimpleNamespace(control_notes="Press Space to jump."),
            ),
        )
        controller = HybridHarness(model_id=str(Path("catalog/models/codex-player.yaml")))
        controller.vlm = _MacroVLM()
        await controller.activate(HarnessContext("game", game, None, ActionContract(), seed=67))
        with TemporaryDirectory() as temporary:
            frame = Path(temporary) / "frame.png"
            Image.new("RGB", (64, 64), "black").save(frame)
            first = HarnessObservation(0, 0.0, screenshot_path=frame, remaining_s=100,
                                      episode_id="ep", observation_id="ep:0",
                                      captured_at_monotonic_s=time.monotonic())
            await controller.decide(first)
            assert controller._task is not None
            await controller._task
            second = HarnessObservation(1, 0.2, screenshot_path=frame, remaining_s=99.8,
                                        episode_id="ep", observation_id="ep:1",
                                        captured_at_monotonic_s=time.monotonic())
            proposal = await controller.decide(second)
            assert proposal.macro_proposal is not None
            assert proposal.macro_proposal.action_program is not None
            assert proposal.macro_proposal.action_program.source == "tap Space 2"
            assert proposal.macro_proposal.request.source_scene_id == controller.scene_id
            await controller.close()

    asyncio.run(run())


def test_scene_change_during_inference_rejects_coordinate_macro() -> None:
    async def run() -> None:
        game = SimpleNamespace(
            game_rules="Click the visible target.", width=320, height=240,
            player=SimpleNamespace(
                controls=SimpleNamespace(allowed_keys=set(), allow_clicks=True),
                context=SimpleNamespace(control_notes="Click target."),
            ),
        )
        controller = HybridHarness(model_id=str(Path("catalog/models/codex-player.yaml")))
        controller.vlm = _MacroVLM("click 50 50", True)
        await controller.activate(HarnessContext("game", game, None, ActionContract(), seed=67))
        with TemporaryDirectory() as temporary:
            dark = Path(temporary) / "dark.png"
            bright = Path(temporary) / "bright.png"
            Image.new("RGB", (64, 64), "black").save(dark)
            Image.new("RGB", (64, 64), "white").save(bright)
            first = HarnessObservation(0, 0.0, screenshot_path=dark, remaining_s=100,
                                      episode_id="ep", observation_id="ep:0",
                                      captured_at_monotonic_s=time.monotonic())
            await controller.decide(first)
            assert controller._task is not None
            await controller._task
            changed = HarnessObservation(1, 0.2, screenshot_path=bright, remaining_s=99.8,
                                         episode_id="ep", observation_id="ep:1",
                                         captured_at_monotonic_s=time.monotonic())
            proposal = await controller.decide(changed)
            assert controller.last_trace["scene_changed"]
            assert proposal.macro_proposal is None
            assert controller.metrics["proposal_scene_invalidations"] == 1
            assert controller.metrics["macro_scene_invalidations"] == 1
            await controller.close()

    asyncio.run(run())


def test_required_player_discovery_precedes_first_indicator_discovery(monkeypatch):
    import harnesses.hybrid as hybrid_module
    from types import SimpleNamespace

    now = 80_000.0
    monkeypatch.setattr(hybrid_module.time, "monotonic", lambda: now)
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching", objective_reward_mode="coach",
        capabilities={"slow_llm": True, "entity_discovery": True,
            "entity_tracking": True, "autonomous_object_discovery": True})
    harness.lifecycle_manager.state = "active"
    harness._episode_id = "episode"
    harness.scene_id = "scene:1"
    harness._latest_observation_capture_time = now
    harness._objective_init_attempts = 1
    harness.strategic_state["objective_model"] = {"primary": {"text": "survive"}}
    harness.entity_worker = SimpleNamespace(is_alive=True,
        latest=lambda **kwargs: SimpleNamespace(payload=[{"track_id": "cpu-provisional:1"}],
            episode_id="episode", timestamp_s=now))
    observation = HarnessObservation(0, 1.0, episode_id="episode",
        observation_id="episode:1", captured_at_monotonic_s=now,
        screenshot_path="fresh.png")

    selected = harness._select_v81c_request_type(observation)

    assert selected == "entity_discovery"
    assert harness.objective_reward_engine.indicators == {}


def test_initial_indicator_discovery_is_not_blocked_by_reserved_coaching(monkeypatch):
    import harnesses.hybrid as hybrid_module

    now = 81_000.0
    monkeypatch.setattr(hybrid_module.time, "monotonic", lambda: now)
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching", objective_reward_mode="coach",
        capabilities={"slow_llm": True, "entity_discovery": False})
    harness.lifecycle_manager.state = "active"
    harness._episode_id = "episode"
    harness.scene_id = "scene:1"
    harness._latest_observation_capture_time = now
    harness._objective_init_attempts = 1
    harness._strategic_requests_since_coaching = 2
    harness.strategic_state["objective_model"] = {"primary": {"text": "reach the exit"}}
    observation = HarnessObservation(0, 20.0, episode_id="episode",
        observation_id="episode:20", captured_at_monotonic_s=now,
        screenshot_path="fresh.png")

    selected = harness._select_v81c_request_type(observation)

    assert selected == "indicator_discovery"
    assert harness.objective_reward_engine.indicators == {}


def test_initial_objective_response_carries_typed_progress_indicators():
    from harnesses.hybrid import (
        V81C_RESPONSE_SCHEMA_VERSION,
        adapt_v81_minimal_response,
    )

    schema = structured_response_schema(
        V81C_RESPONSE_SCHEMA_VERSION + ":objective_understanding", {"move-up"})
    assert "progress_indicators" in schema["required"]
    assert schema["properties"]["progress_indicators"]["maxItems"] == 4
    assert "extraction_parameters" not in schema["properties"]["progress_indicators"]["items"]["properties"]

    indicator = {
        "indicator_id": "battery", "label": "Battery",
        "category": "resource", "value_type": "numeric", "region": [0.1, 0.1, 0.2, 0.05],
        "extraction_method": "numeric_ocr", "reward_direction": "decrease",
        "importance": 1.0, "confidence": 0.9,
        "evidence": "Battery value in the current screenshot",
        "attribution_mode": "action_dependent",
        "expected_action_kinds": ["ArrowUp", "ArrowDown"],
    }
    response = adapt_v81_minimal_response({
        "objective_model": {"primary": {"text": "Reach the exit"}},
        "initial_guidance": {"immediate_sub_objective": "Move toward the exit",
            "approach": "Follow open passages", "preferred_actions": ["move-up"],
            "ineffective_actions": []},
        "initial_mechanics_hypotheses": [],
        "progress_indicators": [indicator],
    }, "objective_understanding", {"move-up"})

    assert response["progress_indicators"] == [indicator]

    from harnesses.hybrid import _expand_initial_progress_indicator
    expanded = _expand_initial_progress_indicator(indicator)
    assert expanded["objective_id"] == "primary"
    assert expanded["max_effect_delay_s"] == 2.0
    assert expanded["extraction_parameters"]["numeric_format"] == "auto"
    assert expanded["extraction_parameters"]["expected_action_kinds"] == ["ArrowUp", "ArrowDown"]
    assert expanded["extraction_parameters"]["expected_action_kinds"] == ["ArrowUp", "ArrowDown"]


def test_action_dependent_compact_indicator_without_action_semantics_is_rejected():
    from harnesses.hybrid import _expand_initial_progress_indicator

    indicator = {
        "indicator_id": "battery", "label": "Battery", "category": "resource",
        "value_type": "numeric", "region": [.05, .01, .1, .03],
        "extraction_method": "numeric_ocr", "reward_direction": "decrease",
        "importance": .9, "confidence": .95, "evidence": "Battery shown in HUD",
        "attribution_mode": "action_dependent", "expected_action_kinds": [],
    }

    with pytest.raises(ValueError, match="requires expected_action_kinds"):
        _expand_initial_progress_indicator(indicator)


def test_indicator_discovery_eligibility_emits_specific_blocking_gate_once():
    events = []
    harness = object.__new__(HybridHarness)
    harness.objective_reward_mode = "coach"
    harness.objective_reward_engine = SimpleNamespace(
        indicators={}, extraction_health={}, rediscovery_diagnostics=lambda: [])
    harness.strategic_state = {}
    harness._reward_discovery_attempts = 0
    harness._reward_discovery_last_request_s = 0.0
    harness._strategic_requests_since_coaching = 0
    harness.metrics = {}
    harness.trace_writer = SimpleNamespace(emit=lambda *args, **kwargs: events.append(args))

    harness._emit_indicator_discovery_eligibility(
        HarnessObservation(0, .2, episode_id="ep", observation_id="obs-1"), None)
    harness._emit_indicator_discovery_eligibility(
        HarnessObservation(1, .4, episode_id="ep", observation_id="obs-2"), None)

    assert len(events) == 1
    assert events[0][0] == "reward.indicator_discovery_eligibility"
    assert events[0][1]["stop_reasons"] == ["objective_model_unavailable"]


def test_behavior_lifecycle_traces_confirmed_physical_dispatch():
    from types import SimpleNamespace
    from harnesses.cpu import AdaptiveExplorer

    explorer = AdaptiveExplorer()
    candidate = {"_candidate_key": "behavior:follow_target:coin:goal:coin-1",
        "_behavior_type": "follow_target", "_behavior_objective": "collect coin",
        "_behavior_objective_id": "goal", "_behavior_target_track_id": "coin-1",
        "_behavior_source": "strategic_proposal", "action": "press_key", "key": "ArrowRight"}
    explorer.candidates = [candidate]
    candidate_id = explorer._action_id(0, candidate)
    emitted = []
    fake = SimpleNamespace(explorer=explorer,
        trace_writer=SimpleNamespace(emit=lambda *args, **kwargs: emitted.append((args, kwargs))))
    observation = SimpleNamespace(episode_id="episode-1", observation_id="obs-after",
        t=2.0, action_outcome=SimpleNamespace(
            input_events=[{"event": "keydown", "key": "ArrowRight", "execution_id": "exec-1",
                "physical_dispatch_id": "dispatch-1", "source_observation_id": "obs-before",
                "owner": "cpu"}],
            execution_events=[{"execution_id": "exec-1", "candidate_id": candidate_id,
                "state": "completed"}]))

    HybridHarness._trace_behavior_dispatches(fake, observation)

    assert len(emitted) == 1
    assert emitted[0][0][0] == "behavior.lifecycle"
    assert emitted[0][0][1]["state"] == "physical_dispatch"
    assert emitted[0][0][1]["source"] == "strategic_proposal"
    assert emitted[0][0][1]["physical_dispatch_id"] == "dispatch-1"


def test_behavior_selection_trace_uses_declared_execution_owner_note():
    from harnesses.hybrid import _proposal_selection_reason

    proposal = ControllerProposal(
        controller_id="cpu", decision=Decision(plan=ActionPlan.empty(), note="follow target"),
        episode_id="episode", observation_id="observation",
        source_observation_monotonic_s=1.0, created_at_monotonic_s=1.0,
        valid_until_monotonic_s=2.0)

    assert _proposal_selection_reason(proposal) == "follow target"
