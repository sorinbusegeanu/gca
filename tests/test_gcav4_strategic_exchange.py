"""Regressions for V9 indicator discovery and strategic request scheduling."""
import pytest

from agents._gcav4.prompt_v9 import validate


def test_execution_aggregation_keeps_originating_policies_distinct():
    from agents._gcav4.prompt_v9 import serialize_execution_feedback

    base = {"stage_id": "move", "class_id": "goal", "target_id": 1,
        "input_status": "completed", "navigation_outcome": None,
        "objective_achieved": None, "action": {"keys": ["ArrowRight"], "buttons": []},
        "failure_reason": None}
    feedback = serialize_execution_feedback({"execution_attempts": [
        {**base, "action_id": "a", "policy_id": "old"},
        {**base, "action_id": "b", "policy_id": "new"}]})
    assert {row["policy_id"] for row in feedback["execution_attempts"]} == {"old", "new"}


def test_execution_feedback_keeps_latest_unsuccessful_outcome_in_three_row_budget():
    from agents._gcav4.prompt_v9 import serialize_execution_feedback

    base = {"stage_id": None, "class_id": None, "target_id": None,
        "input_status": "completed", "navigation_outcome": None,
        "objective_achieved": None, "action": {"keys": ["ArrowRight"], "buttons": []},
        "failure_reason": None}
    attempts = [{**base, "action_id": "failed-localization", "input_status": "failed",
            "failure_reason": "unreliable_localization"},
        {**base, "action_id": "recent-1", "action": {"keys": ["a"], "buttons": []}},
        {**base, "action_id": "recent-2", "action": {"keys": ["b"], "buttons": []}},
        {**base, "action_id": "recent-3", "action": {"keys": ["c"], "buttons": []}},]

    feedback = serialize_execution_feedback({"execution_attempts": attempts})

    rows = feedback["execution_attempts"]
    assert len(rows) == 3
    assert any(row["action_id"] == "failed-localization" and
        row["input_status"] == "failed" for row in rows)


@pytest.mark.parametrize("unreadable", [None, b"", b"corrupt image"])
def test_unreadable_frame_suspends_queued_strategy(unreadable):
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from harnesses.base import HarnessObservation

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_initial_wait_s": 30})
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=None)))
        policy.client = SimpleNamespace(debug_writer=None)
        policy._lifecycle_state = "active"
        strategy = policy.strategy
        try:
            strategy.publish(policy, HarnessObservation(1, 1., image_bytes=b"sample",
                observation_id="active"), active=True)
            assert strategy._schedule_handle is not None
            await policy.decide(HarnessObservation(2, 2., image_bytes=unreadable,
                observation_id="unreadable"))
            assert strategy._schedule_handle is None
            assert not strategy._context_is_active(policy._score_context_generation, policy)
        finally:
            await policy.finish_episode()

    asyncio.run(exercise())


def test_v9_followup_prompt_preserves_class_action_and_resource_bindings():
    from agents._gcav4.prompt_v9 import serialize_strategy

    definition = {"id": "pickup", "colour": "red", "shape": "round",
        "size": "small", "behaviour": "collect", "priority": 1,
        "action_name": "consume", "resource_indicator": "health", "critical_threshold": 0}
    accepted = validate({"objects": [definition], "measurements": {}})

    serialized = serialize_strategy(None, accepted["objects"])

    assert serialized["objects"] == [{**definition, "effect": {}}]


def test_v9_large_valid_sequence_fits_without_changing_live_policy():
    import json

    from agents._gcav4 import prompt_v9
    from agents._gcav4.strategy import Strategy, TEXT_INPUT_TOKEN_BUDGET

    target = {"colour": "red", "shape": "round", "size": "small"}
    condition = {"kind": "threat", "target": target, "operator": "gt", "value": 0,
        "indicator": None, "relation": None, "outcome": None}
    sequence = [{"id": f"stage-{index}", "behaviour": "collect", "target": target,
        **{key: [condition] for key in (
            "start_conditions", "success_conditions", "interrupt_conditions")}}
        for index in range(12)]
    accepted = validate({"behaviour_sequence": sequence, "measurements": {"score": 3}})
    strategy = {"objects": [{"id": "pickup", **target, "priority": 1}],
        "behaviour_sequence": accepted["behaviour_sequence"]}
    feedback = {"policy_stages": [
        {"id": f"stage-{i}", "state": "succeeded" if i < 7 else "pending"}
        for i in range(12)]}
    prompt = prompt_v9.USER.format(current_strategy=json.dumps(strategy),
        measurements='{"score":3}', gameplay_feedback=json.dumps({
            **feedback, "behaviour_outcomes": [
                {"class_id": "pickup", "outcome": "blocked", "recent": True}]}),
        memory='["Wait for the barrier to open."]')
    fitted, tokens = Strategy._fit_text_budget("system", prompt, tokenizer=len)
    current = json.loads(fitted.split("\n\n")[0].split("\n", 1)[1])

    assert tokens <= TEXT_INPUT_TOKEN_BUDGET
    assert "stage-7" in {stage["id"] for stage in current["behaviour_sequence"]}
    assert current["objects"] == strategy["objects"]
    assert len(strategy["behaviour_sequence"]) == 12
    assert '"score":3' in fitted
    assert '"outcome":"blocked"' in fitted
    assert "Wait for the barrier to open." in fitted


def test_v9_compacts_conditions_before_dropping_active_stage():
    import json

    from agents._gcav4 import prompt_v9
    from agents._gcav4.strategy import Strategy

    stage = {"id": "collect", "behaviour": "collect", "class_id": "pickup",
        "start_conditions": [{"kind": "threat", "class_id": "danger",
            "operator": "gt", "value": i} for i in range(8)]}
    strategy = {"objects": [{"id": "pickup"}, {"id": "danger"}],
        "behaviour_sequence": [stage]}
    prompt = prompt_v9.USER.format(current_strategy=json.dumps(strategy),
        measurements="{}", gameplay_feedback="{}", memory="[]")
    fitted, _ = Strategy._fit_text_budget("s" * 2400, prompt, tokenizer=len)
    compact = json.loads(fitted.split("\n\n")[0].split("\n", 1)[1])
    assert compact["behaviour_sequence"][0]["id"] == "collect"
    assert compact["objects"] == strategy["objects"]


def test_v9_omits_unused_condition_dependencies_when_required_to_fit():
    import json

    from agents._gcav4 import prompt_v9
    from agents._gcav4.strategy import Strategy

    rows = [{"id": f"threat-{index}", "colour": "red", "shape": "round", "size": "small",
        "behaviour": "avoid", "priority": 1} for index in range(24)]
    conditions = [{"class_id": row["id"], "kind": "threat", "operator": "gt", "value": 0}
        for row in rows]
    stage = {"id": "collect", "behaviour": "collect", "class_id": "pickup",
        "start_conditions": conditions[:8], "success_conditions": conditions[8:16],
        "interrupt_conditions": conditions[16:]}
    prompt = prompt_v9.USER.format(current_strategy=json.dumps({
        "objects": [{"id": "pickup"}, *rows], "behaviour_sequence": [stage]}),
        measurements="{}", gameplay_feedback='{"player":{"confidence":0.9}}',
        memory='["Wait for the barrier."]')
    fitted, _ = Strategy._fit_text_budget("s" * 900, prompt, tokenizer=len)
    compact = json.loads(fitted.split("\n\n")[0].split("\n", 1)[1])
    assert compact["behaviour_sequence"][0]["id"] == "collect"
    assert compact["objects"] == [{"id": "pickup"}]
    assert '"confidence":0.9' in fitted
    assert "Wait for the barrier." in fitted


def test_scheduler_resumes_from_queued_sample_with_bound_visual_feedback(monkeypatch):
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu",
            "gcav4_screenshot_frequency_s": 1, "gcav4_initial_wait_s": 0})
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=None)))
        policy.client = object()
        policy._lifecycle_state = "active"
        strategy = policy.strategy
        prepared = asyncio.Event()
        snapshots = []

        async def prepare(_client, frozen, _observation, _entries, **_kwargs):
            snapshots.append(frozen)
            prepared.set()

        monkeypatch.setattr(strategy, "_prepare_snapshot_and_request", prepare)
        task = asyncio.create_task(asyncio.sleep(0))
        strategy.inflight = task

        def publish(t, name):
            strategy.publish(policy, SimpleNamespace(t=t, observation_id=name,
                image_bytes=b"frame", screenshot_path=None), active=True)

        policy.behaviour.viewport = (640, 480)
        publish(1, "sampled-during-inference")
        await task
        strategy.inflight = None
        policy.behaviour.viewport = (800, 600)
        policy._v9_objects = {"new": {"id": "new"}}
        publish(1.1, "unsampled-after-response")
        await asyncio.wait_for(prepared.wait(), .25)
        assert strategy.source["source_observation_id"] == "sampled-during-inference"
        assert strategy.source["source_timestamp_s"] == 1
        assert snapshots[0].behaviour.viewport == (640, 480)
        assert snapshots[0]._v9_objects == {"new": {"id": "new"}}
        snapshot = strategy._snapshot(snapshots[0], SimpleNamespace(t=1))
        assert "new" in snapshot["v9_objects"]
        assert not snapshot["feedback"]["current_matches"]
        await strategy.close(policy)

    asyncio.run(exercise())


def test_new_indicator_can_be_measured_in_its_discovery_response():
    accepted = validate({"objective_indicators": [
        {"name": "health", "direction": "maintain"},
        {"name": "invalid", "direction": "random"}],
        "measurements": {"score": 120, "health": 80, "invalid": 1}})
    assert accepted["measurements"] == {"score": 120, "health": 80}
    assert accepted["objective_indicators"] == [{"name": "health", "kind": "resource",
        "reward_semantics": {"direction": "maintain"}}]


def test_scheduler_starts_after_initial_wait_without_another_cpu_decision(monkeypatch):
    import asyncio
    import threading
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.strategy import Strategy

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=None)))
        policy.client = object()
        policy._strategic_initial_wait_s = .02
        policy._active_gameplay = True
        policy._lifecycle_state = "active"
        started = asyncio.Event()
        strategy = policy.strategy
        owner = threading.get_ident()
        validation_threads = []
        original = strategy._validate_response

        def validate_off_loop(*args, **kwargs):
            validation_threads.append(threading.get_ident())
            return original(*args, **kwargs)

        async def prepared(*args, **kwargs):
            started.set()
            return (({"parsed": {"measurements": {}}}, .01), 0, ("sampled",))

        monkeypatch.setattr(Strategy, "_prepare_and_request", prepared)
        monkeypatch.setattr(strategy, "_validate_response", validate_off_loop)
        frame = SimpleNamespace(t=1., observation_id="sampled", image_bytes=b"ref",
            screenshot_path=None)
        strategy.publish(policy, frame, active=True)
        assert strategy.inflight is None
        await asyncio.wait_for(started.wait(), .5)
        assert strategy.source["source_observation_id"] == "sampled"
        await strategy.inflight
        assert validation_threads and validation_threads[0] != owner
        explorer, controller = policy.explorer, policy.behaviour
        strategy.harvest(policy, frame)
        assert strategy.last_applied_request_id
        assert policy.explorer is explorer and policy.behaviour is controller
        await strategy.close(policy)

    asyncio.run(exercise())


@pytest.mark.parametrize("interruption", ["recovery", "unreadable"])
def test_inactive_observation_defers_a_request_still_preparing_its_payload(
        monkeypatch, interruption):
    import asyncio
    import threading
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.strategy import Strategy
    from harnesses.base import HarnessObservation

    async def exercise():
        loop = asyncio.get_running_loop()
        preparing = asyncio.Event()
        resume_preparation = threading.Event()
        trace = []
        calls = []

        def prepare(_snapshot, _entries, _max_images):
            loop.call_soon_threadsafe(preparing.set)
            assert resume_preparation.wait(timeout=2)
            return "system", "prompt", [("active-frame", b"image")], 4, ()

        async def request(**kwargs):
            calls.append(kwargs)
            return {"parsed": {"measurements": {}}}, .01

        monkeypatch.setattr(Strategy, "_prepare_request", staticmethod(prepare))
        policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_initial_wait_s": 0})
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=None)))
        policy.client = SimpleNamespace(run_structured=request)
        policy._emit_debug_event = lambda kind, payload: trace.append((kind, payload))
        policy._lifecycle_state = "active"
        strategy = policy.strategy
        strategy.publish(policy, SimpleNamespace(t=1.0, observation_id="active-frame",
            image_bytes=b"image", screenshot_path=None), active=True)
        try:
            await asyncio.wait_for(preparing.wait(), timeout=2)
            pending = strategy.inflight
            observation = HarnessObservation(2, 2., image_bytes=b"unreadable",
                observation_id=interruption)
            if interruption == "unreadable":
                await policy.decide(observation)
            else:
                policy._lifecycle_state = "restart"
                strategy.publish(policy, observation, active=False)
            assert strategy.inflight is pending
            resume_preparation.set()
            await asyncio.gather(strategy.inflight, return_exceptions=True)
            strategy.harvest(policy, observation)
            assert not calls
            assert not any(kind == "model.request.created" for kind, _ in trace)
            assert any(kind == "gca_v4.strategy" and payload["state"] == "deferred"
                for kind, payload in trace)
        finally:
            resume_preparation.set()
            await strategy.close(policy)

    asyncio.run(exercise())


def test_discovered_indicator_keeps_last_valid_value_after_unreadable_reading():
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy

    class Complete:
        def __init__(self, parsed):
            self.parsed = parsed

        def done(self):
            return True

        def result(self):
            return (({"parsed": self.parsed}, .1), 0, ())

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    asyncio.run(policy.activate(SimpleNamespace(game=SimpleNamespace(player=None))))
    trace = []
    policy._emit_debug_event = lambda kind, payload: trace.append((kind, payload))
    for time_s, parsed in [
        (1., {"objective_indicators": [{"name": "health", "direction": "maintain"}],
            "behaviour_sequence": [{"id": "observe", "behaviour": "wait"}],
            "measurements": {"health": 80}}),
        (2., {"measurements": {"health": None}}),
        (3., {"measurements": {"health": None}, "behaviour_sequence": []}),
    ]:
        policy.strategy.inflight = Complete(parsed)
        policy.strategy.source = {"request_id": str(time_s), "score_generation": 0,
            "source_observation_id": str(time_s), "source_timestamp_s": time_s}
        policy.strategy.harvest(policy, SimpleNamespace(t=time_s))
    assert policy._objective_indicators[0]["reward_semantics"] == {"direction": "maintain"}
    reading, = policy._last_measurements["indicator_values"]
    assert reading["value"] == 80 and reading["observed_at_s"] == 1.
    responses = [payload for kind, payload in trace if kind == "gca_v4.strategy"]
    assert [row["policy_stage_count"] for row in responses] == [1, 1, 0]
    assert [row["policy_output_applied"] for row in responses] == [True, False, True]
    from tools.abti.capability_health import build_capability_health

    config = {"agent": "gcastarter", "games": ["test"],
        "gcastarter_architecture": "target_v4", "gcastarter_backend": "gamescaling",
        "capabilities": {"slow_llm": True}}
    events = [{"event_type": "gca_v4.strategy", "payload": row} for row in responses]
    health = build_capability_health({"test": events}, config)["aggregate"]
    scheduling = next(row for row in health
        if row["capability_id"] == "strategic_llm_scheduling_guidance")
    assert scheduling["successful_outputs"] == 2


def test_discovery_capability_needs_an_applied_indicator_definition():
    from tools.abti.capability_health import build_capability_health

    config = {"agent": "gcastarter", "games": ["test"],
        "gcastarter_architecture": "target_v4", "gcastarter_backend": "gamescaling",
        "gcav4_strategic_prompt": "v9"}
    opportunity = {"event_type": "model.request.created", "payload": {"prompt_variant": "v9"}}
    accepted = {"event_type": "model.response", "payload": {"prompt_variant": "v9",
        "state": "completed", "objective_indicators": [{"name": "health"}],
        "object_registry_applied": True, "source_observation_id": "frame"}}
    def status(events):
        rows = build_capability_health({"test": events}, config)["aggregate"]
        return next(row["status"] for row in rows
            if row["capability_id"] == "gcav4_objective_indicator_discovery")
    assert status([opportunity]) == "NOT_EXERCISED"
    assert status([opportunity, accepted]) == "PASS"


def test_learning_variants_change_only_the_selection_signal():
    from agents._gcav4.cpu import ActionCandidate, V4UCBExplorer

    explorer = V4UCBExplorer()
    signatures = [("press_keys", (key,), (), None, 0, 200) for key in ("a", "d")]
    first, second = [ActionCandidate(("keys", signature[1]), {}, signature,
        (signature, (None, ())), score, 1., (), {}, True, {}, ("approach",))
        for signature, score in zip(signatures, (1., 0.))]
    explorer.execution_counts[first.learning_identity] = 20.
    explorer.stats[first.learning_identity] = [4., 1.]
    assert explorer.select_gameplay_candidate([first, second], .1, .7,
        fallback=first, ablation="E01")[0] is first
    assert explorer.select_gameplay_candidate([first, second], .1, .7,
        fallback=first, ablation="E02")[0] is second
    assert explorer.select_gameplay_candidate([first, second], .1, .7,
        fallback=first, ablation="E03")[0] is first


def test_ablation_never_publishes_a_standard_benchmark_row():
    from gca.gga_official_benchmark import _should_publish_standard_result
    from gca.gga_benchmark import OFFICIAL_GAME_ORDER

    config = {"benchmark_version": "V4.5.138-GCA-Starter", "gcav4_learning_ablation": "E01"}
    assert not _should_publish_standard_result(config, {"status": "complete"},
        OFFICIAL_GAME_ORDER, 300.)


def test_invalid_optional_controls_preserve_indicator_discovery_and_valid_stage():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._gameplay_keys = set()
    policy._gameplay_mouse_buttons = set()
    accepted = policy.strategy._validate_response(policy, {
        "controls": {"shoot": {"key": "unsupported", "mouse_button": None}},
        "behaviour_sequence": [{"id": "pause", "behaviour": "wait"}],
        "objective_indicators": [{"name": "health", "direction": "maintain"}],
        "measurements": {"health": 80},
    })
    assert "controls" not in accepted
    assert accepted["behaviour_sequence"][0]["id"] == "pause"
    assert accepted["measurements"] == {"health": 80}
    assert accepted["_object_rejections"][0]["field"] == "controls.shoot"


def test_semantic_classes_share_appearance_and_keep_distinct_action_associations():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._gameplay_keys = {"e", "q"}
    policy._gameplay_mouse_buttons = set()
    common = {"colour": "green", "shape": "round", "size": "small",
        "behaviour": "collect", "priority": .7}
    accepted = policy.strategy._validate_response(policy, {
        "controls": {"actions": [{"name": "pickup", "key": "e", "mouse_button": None},
            {"name": "heal", "key": "q", "mouse_button": None}]},
        "objects": [
            {**common, "id": "energy_cell", "action_name": "pickup",
                "resource_indicator": "energy", "critical_threshold": 10},
            {**common, "id": "health_cell", "action_name": "heal",
                "resource_indicator": "health", "critical_threshold": 20},
        ],
        "measurements": {},
    })
    native = policy.strategy._normalize_v9_response(policy, accepted)
    first, second = native["guidance"]
    assert first["target"] == second["target"]
    assert [(row["class_id"], row["action_name"]) for row in native["guidance"]] == [
        ("energy_cell", "pickup"), ("health_cell", "heal")]
    assert [(row["class_id"], row["resource_indicator"])
        for row in native["resource_associations"]] == [
        ("energy_cell", "energy"), ("health_cell", "health")]


def test_architecture_variants_keep_strategic_memory_and_gate_only_cpu_capabilities():
    from agents._gcav4.agent import GcaV4Policy

    for variant, expected in {"E01": (True, True), "E02": (True, False),
                              "E03": (False, False)}.items():
        policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_architecture_variant": variant})
        assert (policy.explorer.learn_actions, policy.behaviour.advanced_prediction) == expected
        assert policy.behaviour.graph_recovery_enabled == expected[1]
        assert policy._learning_ablation is None
        assert policy.strategic_prompt_variant == "v9"


def test_architecture_capability_health_requires_trace_evidence():
    from tools.abti.capability_health import build_capability_health

    config = {"agent": "gcastarter", "games": ["test"], "gcastarter_architecture": "target_v4",
        "gcastarter_backend": "gamescaling", "gcav4_strategic_prompt": "v9"}
    selected = {"event_type": "gcav4.action_selection",
        "payload": {"stage_id": "shoot", "action_id": "stage-action"}}
    feedback = {"event_type": "action.execution_feedback",
        "payload": {"state": "completed", "gca_action_id": "stage-action", "actual_input": False}}
    dispatch = {"event_type": "action.execution_feedback",
        "payload": {"state": "running", "gca_action_id": "stage-action", "actual_input": True}}
    learning = {"event_type": "gcav4.cpu_reward_update", "payload": {
        "execution_id": "verified", "learning_updated": True,
        "measurement_availability": {"objective": True}, "learning_levels": ["general", "context"]}}
    route = {"event_type": "gcastarter.target_navigation", "payload": {
        "state": "move", "navigation_mode": "astar", "planned_control_keys": ["d"],
        "selected_control_keys": ["d"]}}

    def statuses(events, variant):
        health = build_capability_health({"test": events}, {**config, "gcav4_architecture_variant": variant})
        return {row["capability_id"]: row["status"] for row in health["aggregate"]}

    assert statuses([], "E01")["gcav4_hierarchical_action_learning"] == "NOT_EXERCISED"
    score = statuses([selected, learning, route], "E01")
    assert score["gcav4_policy_stage_execution"] != "PASS"
    assert statuses([selected, feedback], "E01")["gcav4_policy_stage_execution"] != "PASS"
    assert statuses([selected, dispatch, feedback], "E01")["gcav4_policy_stage_execution"] == "PASS"
    assert score["gcav4_hierarchical_action_learning"] == "PASS"
    assert score["gcav4_graph_navigation_recovery"] == "PASS"
    reactive = statuses([learning, route], "E03")
    assert reactive["gcav4_hierarchical_action_learning"] != "PASS"
    assert reactive["gcav4_graph_navigation_recovery"] != "PASS"


def test_recovery_scheduler_preserves_initial_wait_and_single_flight(monkeypatch):
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.strategy import Strategy

    async def exercise():
        requests = []

        async def prepare(self, _client, snapshot, _observation, entries, **kwargs):
            source = kwargs["source"]
            requests.append((source["source_timestamp_s"], source["request_phase"],
                [row[1] for row in entries]))
            return (({"parsed": {"measurements": {"score": 99}}}, .1), 1, ())

        monkeypatch.setattr(Strategy, "_prepare_snapshot_and_request", prepare)
        policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_strategy_interval_s": 5,
            "gcav4_initial_wait_s": 8})
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=None)))
        policy.client = SimpleNamespace(debug_writer=None)
        strategy = policy.strategy
        try:
            for t, state, stable in [(1, "start", False), (6, "restart", False),
                    (9, "active", False), (10, "restart", False), (14, "restart", False),
                    (19, "active", True)]:
                policy._lifecycle_state = state
                frame = SimpleNamespace(t=float(t), observation_id=str(t),
                    image_bytes=b"frame", screenshot_path=None)
                evidence = None if stable else {"eligible": t >= 6, "state": state}
                strategy.publish(policy, frame, active=stable, recovery=evidence)
                strategy._cancel_schedule()
                if strategy.initial_wait_started_at is not None and (
                        t >= strategy.initial_wait_started_at + 8 and t >= strategy.next_at):
                    strategy._run_scheduled_request(t)
                if strategy.inflight is not None:
                    pending = strategy.inflight
                    await pending
                    strategy.harvest(policy, frame)
                assert policy._last_score is None or stable
            assert requests == [(9., "recovery", ["6", "9"]),
                (14., "recovery", ["9", "10", "14"]), (19., "gameplay", ["19"])]
        finally:
            await policy.finish_episode()

    asyncio.run(exercise())


def test_confirmed_active_handoff_immediately_ends_strategic_recovery():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_strategy_interval_s": 10})
    policy._context_interruption_latched = True
    policy._strategic_recovery_since_s = 0.0
    policy._start_restart = SimpleNamespace(raw_recognition_for=lambda _id: None)
    lifecycle = SimpleNamespace(state="active", action=None, owns_input=False,
        active_evidence_current=True, transition_confirmed=True)
    assert policy._stable_strategic_gameplay(lifecycle, True, "active-frame", 12.0)
    policy._record_strategic_lifecycle(lifecycle, True, "active-frame", 12.0, "completed")
    assert policy._strategic_recovery_evidence is None
    assert not policy._context_interruption_latched


@pytest.mark.parametrize("active", [False, True])
def test_recovery_response_uses_originating_context_and_discards_obsolete_advice(active):
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=None)))
        events = []
        policy._emit_debug_event = lambda kind, payload: events.append((kind, payload))
        strategy = policy.strategy
        strategy.latest_lifecycle_snapshot = {"active": active, "lifecycle_state":
            "active" if active else "restart", "score_generation": policy._score_context_generation,
            "recovery": None if active else {"eligible": True}}
        future = asyncio.get_running_loop().create_future()
        future.set_result((({"parsed": {"measurements": {}, "gameplay_failures": [
            {"description": "Start screen remains visible", "observed": True}]}}, .1), 1, ()))
        strategy.inflight = future
        strategy.source = {"request_id": "recovery", "request_phase": "recovery",
            "score_generation": policy._score_context_generation,
            "source_observation_id": "recovery-frame", "image_index": []}
        strategy.harvest(policy, SimpleNamespace(t=2.0))
        result = next(payload for kind, payload in events if kind == "model.response")
        assert result["state"] == ("obsolete" if active else "observed_recovery")
        assert bool(strategy._recovery_advice) is not active
        assert policy.behaviour.strategy is None
        await policy.finish_episode()

    asyncio.run(exercise())


def test_memory_keeps_mechanics_that_mention_object_descriptors():
    from agents._gcav4.prompt_v9 import serialize_memory

    mechanic = "Right-click the gray small cave area to move before digging."
    assert serialize_memory({"episode": [{"category": "MECHANICS", "content": mechanic}]},
        [{"colour": "gray", "size": "small"}]) == [mechanic]


def test_prompt_budget_records_sections_and_keeps_established_mechanics():
    import json

    from agents._gcav4 import prompt_v9
    from agents._gcav4.strategy import Strategy

    notes = ["Right-click cave area to move.", "Diggable blocks require left-click."]
    telemetry = {}
    prompt = prompt_v9.USER.format(current_strategy='{"objects":[]}',
        measurements='{"score":3}', gameplay_feedback=json.dumps({
            "object_update_rejections": ["repeated observation " * 10] * 25,
            "policy_feedback": {"new_failures": ["Unreachable block"]}}),
        memory=json.dumps(notes))
    fitted, tokens = Strategy._fit_text_budget("system", prompt, tokenizer=len,
        diagnostics=telemetry)
    assert all(note in fitted for note in notes)
    assert "Unreachable block" in fitted
    assert telemetry["tokens_before"] > tokens == telemetry["tokens_after"]
    assert telemetry["sections"]["execution_feedback"]["tokens_removed"] > 0
    assert telemetry["sections"]["memory"]["tokens_removed"] == 0


def test_compacted_prompt_retains_execution_and_rejection_together():
    import json
    from agents._gcav4 import prompt_v9
    from agents._gcav4.strategy import Strategy

    feedback = {"execution_attempts": [{"action_id": "attempt-1", "policy_id": "policy-1",
        "stage_id": "move", "input_status": "failed", "failure_reason": "blocked"}],
        "object_update_rejections": [{"field": "controls", "reason": "unknown action"}],
        "object_classes": [{"class_id": str(i), "actionable_count": 1, "actionable_positions": [[.1, .2]]}
            for i in range(40)]}
    prompt = prompt_v9.USER.format(current_strategy=json.dumps({"objects": []}),
        measurements='{"score":3}', gameplay_feedback=json.dumps(feedback),
        memory=json.dumps(["earlier finding " * 300]))
    fitted, tokens = Strategy._fit_text_budget("system", prompt, tokenizer=len)
    result = json.loads(fitted.split("\n\n")[2].split("\n", 1)[1])
    assert tokens <= 3000
    assert result["execution_attempts"][0]["action_id"] == "attempt-1"
    assert result["object_update_rejections"][0]["field"] == "controls"


def test_bootstrap_token_allocation_accepts_all_four_practice_game_bootstraps():
    import json
    from pathlib import Path

    from agents._gcav4 import prompt_v9
    from agents._gcav4.strategy import Strategy, TEXT_INPUT_TOKEN_BUDGET

    games = json.loads(Path("games/benchmark/gga-practice/games.json").read_text())["games"]
    system = prompt_v9.SYSTEM.format(max_words=100)
    count = Strategy._input_token_counter("qwen4-35b-a3b-compact")
    bootstraps = {}
    game_controls = {
        "asteroid_capitalist": (["KeyW", "KeyA", "KeyS", "KeyD"], ["left"]),
        "blarglike": (["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"], []),
        "cavebots": (["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight",
            "KeyQ", "KeyW", "KeyE", "KeyR"], ["left", "right"]),
        "off_line": (["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"], []),
    }
    for game_id, game in games.items():
        keys, buttons = game_controls[game_id]
        snapshot = {"game_name": game["title"], "game_rules": game["description"],
            "notes": game["controls"], "controls": {"allowed_keys": keys,
                "mouse_buttons": buttons}}
        bootstrap = Strategy._build_bootstrap_message(snapshot)
        bootstraps[game_id] = Strategy._fit_bootstrap_message(system, bootstrap,
            model="qwen4-35b-a3b-compact")
        assert count(system, bootstraps[game_id]) <= TEXT_INPUT_TOKEN_BUDGET
        assert game["description"] in bootstraps[game_id]
        assert game["controls"] in bootstraps[game_id]
        request_snapshot = {**snapshot, "guidance": {}, "measurements": {},
            "feedback": {}, "objective_indicators": [], "memory": {},
            "gameplay_plan": "", "v9_objects": {}, "max_words": 100,
            "model": "qwen4-35b-a3b-compact", "prompt_variant": "v9"}
        for index in range(3):
            _system, _prompt, _images, tokens, _candidates, request_bootstrap = (
                Strategy._prepare_request(request_snapshot,
                    [(float(index), f"frame-{index}", b"image", 0, b"image")], 1))
            assert tokens <= TEXT_INPUT_TOKEN_BUDGET
            assert game["description"] in request_bootstrap
            assert game["controls"] in request_bootstrap

    assert count(system, bootstraps["blarglike"]) > 1800
    assert count(system, bootstraps["cavebots"]) > 1800


def test_bootstrap_budget_is_charged_before_dynamic_feedback_compaction():
    import json

    from agents._gcav4 import prompt_v9
    from agents._gcav4.strategy import Strategy, TEXT_INPUT_TOKEN_BUDGET

    snapshot = {"game_name": "Blarglike", "game_rules": "Verified rules. " * 30,
        "notes": "Arrow keys move one grid step; every move spends battery. " * 10,
        "controls": {"allowed_keys": ["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"],
            "mouse_buttons": []}}
    bootstrap = Strategy._fit_bootstrap_message("system", Strategy._build_bootstrap_message(snapshot),
        model="qwen4-35b-a3b-compact")
    prompt = prompt_v9.USER.format(current_strategy='{"objects":[]}', measurements='{}',
        gameplay_feedback=json.dumps({"execution_attempts": [{
            "action_id": f"attempt-{index}", "input_status": "failed",
            "failure_reason": "blocked while moving toward target"} for index in range(120)],
            "object_update_rejections": [{"field": "controls", "reason": "unknown action"}]
                * 30}),
        memory=json.dumps(["Verified battery mechanics."] * 20))
    fitted, total = Strategy._fit_text_budget("system", prompt, tokenizer=len,
        context_messages=({"role": "user", "content": bootstrap},))

    assert total <= TEXT_INPUT_TOKEN_BUDGET
    assert "attempt-0" in fitted
    assert '"object_update_rejections"' in fitted
    assert "Verified battery mechanics." in fitted


def test_source_bound_execution_feedback_separates_input_and_selected_target():
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.prompt_v9 import serialize_execution_feedback

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy.behaviour.player = SimpleNamespace(point=(12, 10), confidence=1)
    target = SimpleNamespace(id=8, component_id=8, point=(20, 10), confidence=1,
        semantic_class_id="stairs")
    policy.behaviour.visible = [("approach", ("gray", None, None), [target], 1)]
    record = policy._register_action("move", {"keys": ["ArrowLeft"]}, None, {},
        1., source_observation_id="before", targets=[
            ("approach", ("gray", None, None), target, 1)], stage_id="approach")
    record.update(status="completed", dispatch_confirmed=True)
    policy.behaviour.player = SimpleNamespace(point=(8, 10), confidence=1)
    report = policy._record_strategic_execution({"attempt_id": "move"}, {
        "outcomes": [{"target_id": 8, "outcome": "movement_away"},
            {"target_id": 9, "outcome": "distance_improved"}],
        "movement_status": "moved"}, "after")
    serialized = serialize_execution_feedback({"execution_attempts": [report]})
    row, = serialized["execution_attempts"]
    assert row["input_status"] == "completed"
    assert row["objective_achieved"] is None
    assert row["navigation_outcome"] == "movement_away"
    assert row["distance_change_px"] == 4
    assert row["player_displacement_px"] == [-4, 0]
    assert row["before"]["observation_id"] == "before"
    assert row["after"]["observation_id"] == "after"


def test_stagnation_counts_unique_selected_objective_failures_and_resets():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    base = {"policy_id": "policy", "stage_id": "approach", "class_id": "stairs",
        "target_id": 8, "behaviour": "approach", "input_status": "completed",
        "dispatch_confirmed": True, "objective_achieved": None, "action": {"keys": ["ArrowLeft"]},
        "navigation_outcome": "movement_away", "distance_change_px": 4,
        "after": {"observation_id": "source"}}

    def observe(action_id, **changes):
        row = {**base, **changes, "action_id": action_id}
        policy._strategic_executions.append(row)
        policy._assess_strategic_execution(row)

    observe("first")
    observe("first")
    observe("unknown", input_status="unavailable")
    assert policy._strategic_stagnation is None
    observe("second")
    evidence = policy._strategic_stagnation
    assert evidence["failure_count"] == 2
    assert evidence["stage_id"] == "approach"
    assert evidence["reason"] == "repeated_movement_away"
    assert policy._strategic_reassessment_pending
    observe("progress", navigation_outcome="distance_improved", distance_change_px=-4)
    assert policy._strategic_stagnation is None
    observe("third")
    assert policy._strategic_stagnation is None


def test_verified_failure_memory_consolidates_and_persists_only_with_game_scope(tmp_path):
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy

    async def exercise():
        path = tmp_path / "strategic.md"
        policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_memory_path": str(path),
            "gcastarter_training_memory": True})
        original = SimpleNamespace(game_id="practice-a", game=SimpleNamespace(player=None))
        await policy.activate(original)
        report = {"objective": ("policy", "collect", "collect", "resource", 4),
            "stage_id": "collect", "reason": "repeated_movement_away",
            "failure_count": 2, "source_observation_id": "source",
            "attempted_actions": [{"action_id": action_id, "action": {"keys": ["ArrowLeft"]},
                "input_status": "completed", "outcome": "movement_away", "distance_change_px": 5}
                for action_id in ("a", "b")]}
        policy._request_strategic_reassessment(report)
        policy._request_strategic_reassessment({**report, "failure_count": 3})
        policy._invalidate_gameplay_context("restart", 10)
        failures = [row for row in policy._episode_memory if row["category"] == "FAILURES"]
        assert len(failures) == 1 and "3 attempts" in failures[0]["content"]
        await policy.finish_episode()
        assert "movement away" in path.read_text()
        await policy.activate(SimpleNamespace(game_id="practice-b", game=original.game))
        assert "movement away" not in policy._persistent_memory
        await policy.activate(original)
        assert "movement away" in policy._persistent_memory
        await policy.finish_episode()

    asyncio.run(exercise())


def test_v9_dialogue_capabilities_need_boundary_outputs():
    from tools.abti.capability_health import build_capability_health

    config = {"agent": "gcastarter", "games": ["test"], "gcastarter_architecture": "target_v4",
        "gcastarter_backend": "gamescaling", "gcav4_strategic_prompt": "v9"}
    events = [
        ("gca_v4.lifecycle_recovery", {"state": "selected"}),
        ("model.request.created", {"request_phase": "recovery"}),
        ("model.response", {"request_phase": "recovery", "state": "observed_recovery",
            "model_response_received": True}),
        ("model.request.created", {"prompt_compaction": {"tokens_before": 4000,
            "tokens_after": 2800, "sections": {"memory": {"notes_before": 3, "notes_after": 1}}}}),
        ("gcav4.strategic_execution_feedback", {"action_id": "attempt",
            "input_status": "completed", "dispatch_confirmed": True,
            "before": {"observation_id": "earlier"}, "after": {"observation_id": "later"}}),
        ("gcav4.strategic_stagnation", {"state": "reassessment_requested"}),
        ("model.request.created", {"reassessment_evidence_id": "attempt",
            "prepared_stagnation_id": "attempt"}),
        ("gcav4.strategic_failure_memory", {"state": "retained", "entry_id": "failure"}),
        ("gca_v4.strategy", {"state": "completed", "object_rejections": [{"field": "controls"}]}),
        ("model.request.created", {"prepared_policy_rejections": 1}),
        ("model.response", {"state": "completed", "objective_indicators": [{
            "semantic_status": "rule_grounded", "reward_semantics": {"direction": "increase"}}]}),
        ("gca_v4.behaviour", {"visual_localization_attempted": True,
            "player_position_current": True, "source_observation_id": "frame"}),
    ]
    ids = {"gcav4_recovery_dialogue", "gcav4_prompt_preservation", "gcav4_execution_feedback",
        "gcav4_stagnation_reassessment", "gcav4_failure_memory", "gcav4_policy_validation_feedback",
        "gcav4_objective_semantics", "gcav4_fresh_visual_grounding"}

    def covered(events):
        trace = [{"event_type": kind, "payload": payload} for kind, payload in events]
        return {row["capability_id"]: row["status"] for row in
            build_capability_health({"test": trace}, config)["aggregate"]
            if row["capability_id"] in ids}

    assert covered([]) == dict.fromkeys(ids, "NOT_EXERCISED")
    assert covered(events) == dict.fromkeys(ids, "PASS")
    unverified = [
        ("gca_v4.strategy", {"state": "completed", "object_rejections": [{"field": "controls"}]}),
        ("model.response", {"state": "completed", "objective_indicators": [{
            "semantic_status": "uncertain", "reward_semantics": {"direction": "increase"}}]}),
        ("gca_v4.behaviour", {"visual_localization_attempted": True,
            "player_position_current": False, "source_observation_id": "frame"}),
    ]
    assert all(covered(unverified)[key] == "FAIL" for key in (
        "gcav4_policy_validation_feedback", "gcav4_objective_semantics",
        "gcav4_fresh_visual_grounding"))


def test_stagnation_uses_measured_stage_goal_and_ignores_unrelated_resource_progress():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_strategy_interval_s": 5})
    policy.behaviour.strategy = {"behaviour_sequence": [{"success_conditions": [
        {"kind": "objective_progress", "indicator": "objective-resource"}]}]}
    source = {"policy_feedback": {"policies": [{"id": "p"}]}, "score_delta": None}
    for start, end, before, after in [(0, 5, 4, 4), (5, 10, 4, 4), (10, 15, 4, 5)]:
        key = str(end)
        policy._action_records[key] = {"action_id": key, "policy_id": "p", "stage_id": "collect",
            "action": {"keys": ["ArrowLeft"]}, "status": "completed", "dispatch_confirmed": True}
        row = {"previous_value": before, "current_value": after, "measurement_interval": (start, end),
            "reward_semantics": {"direction": "increase"}}
        policy._assess_strategic_measurement({**source, "source_observation_id": key,
            "measurement_source_timestamp_s": end,
            "indicator_evidence": {"objective-resource": row,
                "unrelated-resource": {**row, "current_value": before + 10}},
            "attributed_action_ids_by_indicator": {"objective-resource": [key],
                "unrelated-resource": [key]}}, (), "p")
        if end == 10:
            assert policy._strategic_stagnation["reason"] == "sustained_no_objective_progress"
            assert policy._strategic_stagnation["consequences"]["unchanged_indicator"] == "objective-resource"
    assert policy._strategic_stagnation is None


def test_active_stage_overrides_general_semantic_behaviour_and_priority():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object
    from dataclasses import replace

    controller = BehaviourController()
    descriptor = {"colour": "orange", "shape": None, "size": "small"}
    stage = {"id": "approach-first", "behaviour": "approach", "class_id": "pickup",
        "target": descriptor, "priority": .7, "max_attempts": 2, "start_conditions": [],
        "success_conditions": [], "interrupt_conditions": []}
    controller.strategy = {"behaviour_sequence": [stage], "guidance": [],
        "resource_associations": []}
    controller.behaviour_sequence_state = [{"id": stage["id"], "state": "pending", "attempts": 0}]
    controller.player = Object(1, (30, 30), 10, .99, None)
    target = replace(Object(2, (60, 30), 10, .99, None), semantic_class_id="pickup",
        semantic_behaviour="collect", semantic_priority=.1)
    controller.visible = [("approach", ("orange", None, "small"), [target], .7)]
    (kind, _, selected, priority), = controller.targets()
    assert kind == "approach" and selected.id == target.id and priority == .7


def test_class_resource_threshold_preempts_sticky_general_target_and_releases_it():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object
    from dataclasses import replace

    controller = BehaviourController()
    controller.strategy = {"guidance": [], "resource_associations": [
        {"class_id": "supply", "resource_indicator": "power", "critical_threshold": 5}]}
    controller.player = Object(1, (30, 30), 10, .99, None)
    supply = replace(Object(2, (60, 30), 10, .99, None), semantic_class_id="supply")
    points = replace(Object(3, (45, 30), 10, .99, None), semantic_class_id="points")
    controller.visible = [("collect", ("orange", None, "small"), [supply], .2),
        ("collect", ("pink", None, "small"), [points], .9)]

    assert controller.targets()[0][2].id == points.id
    controller.resource_measurement_values["power"] = 5
    assert controller.targets()[0][2].id == supply.id
    controller.resource_measurement_values["power"] = 6
    assert controller.targets()[0][2].id == points.id


def test_running_spatial_stage_blocks_unrelated_direct_actions():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    pickup = {"colour": "orange", "shape": None, "size": "small"}
    build = {"colour": "green", "shape": None, "size": "small"}
    controller.strategy = {"viewport": (300, 200),
        "controls": {"actions": [{"name": "build", "key": None, "mouse_button": "right"}]},
        "behaviour_sequence": [{"id": "collect-first", "behaviour": "collect", "target": pickup,
            "start_conditions": [], "success_conditions": [], "interrupt_conditions": [],
            "max_attempts": 2}],
        "guidance": [{"behaviour": "interact", "target": build, "action_name": "build"}]}
    controller.behaviour_sequence_state = [{"id": "collect-first", "state": "running", "attempts": 0}]
    controller.viewport = (300, 200)
    controller.visible = [("interact", ("green", None, "small"),
        [Object(7, (100, 100), 15, .9, None)], .9)]
    step = {"keys": [], "mouse_buttons": [], "mouse_position": None}
    assert controller.unlocalized_action(step) == (step, (), ())


def test_v9_retains_player_descriptor_when_a_partial_update_confirms_its_colour():
    from types import SimpleNamespace
    from agents._gcav4.strategy import Strategy

    player = {"mode": "visual", "identity": {"colour": "cyan", "shape": "round",
        "size": "small"}, "anchor": None}
    controls = {"attack": {}, "interact": {}, "shoot": {}, "movement": [], "actions": []}
    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy={"player": player,
        "controls": controls}), _game_info={"controls": "Right-click to move the Core."},
        _v9_objects={"core": {"id": "core", "colour": "white", "shape": "round", "size": "small"}},
        _strategic_max_words=100, _objective_indicators=[], strategy_controls=lambda: (set(), set()))
    strategy = Strategy()
    validated = strategy._validate_response(policy, {"player": {"colour": "cyan"}, "measurements": {}})
    assert strategy._normalize_v9_response(policy, validated)["player"] == player


def test_v9_binding_patch_preserves_valid_dependencies_and_rejects_individual_stages():
    from types import SimpleNamespace
    from agents._gcav4.strategy import Strategy

    descriptor = {"colour": "orange", "shape": None, "size": "small"}
    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy=None), _strategic_max_words=100,
        _v9_objects={}, _objective_indicators=[], strategy_controls=lambda: ({"e", "q"}, {"left"}))
    strategy = Strategy()
    initial = {"controls": {"actions": [{"name": "dig", "key": None, "mouse_button": "left"}]},
        "objects": [{"id": "wall", **descriptor, "behaviour": "interact", "priority": .8}],
        "behaviour_sequence": [{"id": "dig-wall", "behaviour": "interact", "class_id": "wall",
            "action_name": "dig"}], "measurements": {}}
    installed = strategy._normalize_v9_response(policy, strategy._validate_response(policy, initial))
    policy.behaviour.strategy = installed
    policy._v9_objects = installed["_v9_objects"]
    update = {"controls": {"actions": [{"name": "build", "key": "e", "mouse_button": None},
            {"name": "invalid-key", "key": "x", "mouse_button": None}]},
        "behaviour_sequence": [
            {"id": "dig-wall", "behaviour": "interact", "class_id": "wall", "action_name": "dig"},
            {"id": "bad", "behaviour": "action", "action_name": "wait"},
            {"id": "build", "behaviour": "action", "action_name": "build"},
        ], "measurements": {"score": 5}}
    corrected = strategy._normalize_v9_response(policy, strategy._validate_response(policy, update))
    assert [row["id"] for row in corrected["behaviour_sequence"]] == ["dig-wall", "build"]
    assert [row["name"] for row in corrected["controls"]["actions"]] == ["build", "dig"]
    assert corrected["score"] == 5
    assert any(row.get("stage_id") == "bad" for row in corrected["_object_rejections"])


def test_v9_frozen_request_delivers_consolidated_rejections_with_valid_references():
    import asyncio
    import json
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.prompt_v9 import consolidate_policy_rejections
    from agents._gcav4.strategy import Strategy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    asyncio.run(policy.activate(SimpleNamespace(game=SimpleNamespace(player=None))))
    issue = {"field": "behaviour_sequence", "stage_id": "move",
        "reason": "mouse stage action move requires a visual target",
        "available_actions": ["move"], "available_classes": ["core"]}
    first_exchange = consolidate_policy_rejections([issue, dict(issue)])
    policy._v9_rejections = consolidate_policy_rejections([issue], first_exchange)
    assert consolidate_policy_rejections([], first_exchange) == []
    policy.behaviour._localization_rejection_reason = "unverified_player_identity_change"
    frozen, _, _ = Strategy._freeze_snapshot_policy(policy)
    sample = SimpleNamespace(t=1., observation_id="frame")
    prompt = Strategy._build_prompt(Strategy._snapshot(frozen, sample))
    feedback = json.loads(prompt.split("\n\n", 4)[2].split("\n", 1)[1])
    assert feedback["object_update_rejections"] == [{**issue, "count": 3}]
    assert feedback["localization_failures"] == [
        {"reason": "unverified_player_identity_change", "observation_id": "frame"}]


def test_terminal_resource_depletion_cannot_be_a_positive_objective():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._game_info = {"controls": "When the charge reaches 0 the run ends.",
        "description": "Collect packs for charge before it runs out."}
    policy._gameplay_keys = set()
    policy._gameplay_mouse_buttons = set()
    incoming = {"objective_indicators": [{"name": "charge", "direction": "decrease"}],
        "measurements": {"charge": 11}}
    normalized = policy.strategy._normalize_v9_response(policy,
        policy.strategy._validate_response(policy, incoming))
    (definition,) = normalized["objective_indicators"]
    assert definition["kind"] == "resource"
    assert definition["purpose"] == "survival_resource"
    assert definition["reward_semantics"]["direction"] == "increase"
    policy._objective_indicators = [definition]
    policy._last_measurements = {"indicator_values": [{"name": "charge", "value": 31,
        "observed_at_s": 2}]}
    result = policy._apply_strategic_measurements(normalized,
        {"request_id": "charge-drain", "source_observation_id": "later", "source_timestamp_s": 4},
        SimpleNamespace(t=4), defer_credit=True)
    assert result["resource_indicator_changes"] == {"charge": -20}
    assert result["reward"] <= 0
    assert result["indicator_evidence"]["charge"]["progress_attribution"] == "resource_cost"


def test_unknown_indicator_takes_corrected_semantics_with_public_evidence():
    from types import SimpleNamespace
    from agents._gcav4.strategy import Strategy

    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy=None), _strategic_max_words=100,
        _game_info={}, _v9_objects={}, _objective_indicators=[], strategy_controls=lambda: (set(), set()))
    strategy = Strategy()
    response = {"objective_indicators": [{"name": "pressure", "direction": "increase"}],
        "measurements": {"pressure": 6}}
    normalized = strategy._normalize_v9_response(policy, strategy._validate_response(policy, response))
    (indicator,) = normalized["objective_indicators"]
    assert indicator["semantic_status"] == "uncertain"
    policy._objective_indicators = [indicator]
    policy._game_info = {"description": "Reduce pressure to reach safety."}
    response["objective_indicators"][0]["direction"] = "decrease"
    normalized = strategy._normalize_v9_response(policy, strategy._validate_response(policy, response))
    (indicator,) = normalized["objective_indicators"]
    assert indicator["semantic_status"] == "rule_grounded"
    assert indicator["reward_semantics"]["direction"] == "decrease"
