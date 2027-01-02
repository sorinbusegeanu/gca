"""Regressions for V9 indicator discovery and strategic request scheduling."""
from agents._gcav4.prompt_v9 import validate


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
        measurements='{"score":3}', gameplay_feedback=json.dumps(feedback), memory="[]")
    fitted, tokens = Strategy._fit_text_budget("system", prompt, tokenizer=len)
    current = json.loads(fitted.split("\n\n")[0].split("\n", 1)[1])

    assert tokens <= TEXT_INPUT_TOKEN_BUDGET
    assert "stage-7" in {stage["id"] for stage in current["behaviour_sequence"]}
    assert current["objects"] == strategy["objects"]
    assert len(strategy["behaviour_sequence"]) == 12
    assert '"score":3' in fitted


def test_scheduler_publishes_feedback_only_with_its_sampled_frame():
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu",
            "gcav4_screenshot_frequency_s": 1, "gcav4_initial_wait_s": 20})
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=None)))
        policy.client = object()
        policy._lifecycle_state = "active"
        strategy = policy.strategy
        task = asyncio.create_task(asyncio.sleep(0))
        strategy.inflight = task

        def publish(t, name):
            strategy.publish(policy, SimpleNamespace(t=t, observation_id=name,
                image_bytes=b"frame", screenshot_path=None), active=True)

        publish(1, "sampled-during-inference")
        await task
        strategy.inflight = None
        policy.behaviour.viewport = (800, 600)
        publish(1.1, "unsampled-after-response")
        assert strategy._publication is None
        publish(2, "fresh-sample")
        assert strategy._publication[6] == "fresh-sample"
        assert strategy._publication[1].behaviour.viewport == (800, 600)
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


def test_recovery_defers_a_request_still_preparing_its_payload(monkeypatch):
    import asyncio
    import threading
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.strategy import Strategy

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
            policy._lifecycle_state = "restart"
            recovery = SimpleNamespace(t=2.0, observation_id="recovery",
                image_bytes=b"image", screenshot_path=None)
            strategy.publish(policy, recovery, active=False)
            resume_preparation.set()
            await asyncio.gather(strategy.inflight, return_exceptions=True)
            strategy.harvest(policy, recovery)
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
    ]:
        policy.strategy.inflight = Complete(parsed)
        policy.strategy.source = {"request_id": str(time_s), "score_generation": 0,
            "source_observation_id": str(time_s), "source_timestamp_s": time_s}
        policy.strategy.harvest(policy, SimpleNamespace(t=time_s))
    assert policy._objective_indicators[0]["reward_semantics"] == {"direction": "maintain"}
    reading, = policy._last_measurements["indicator_values"]
    assert reading["value"] == 80 and reading["observed_at_s"] == 1.
    responses = [payload for kind, payload in trace if kind == "gca_v4.strategy"]
    assert [row["policy_stage_count"] for row in responses] == [1, 1]
    assert [row["policy_output_applied"] for row in responses] == [True, False]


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
    assert accepted["_object_rejections"][0]["field"] == "controls"


def test_semantic_classes_share_appearance_and_keep_distinct_action_associations():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._gameplay_keys = set()
    policy._gameplay_mouse_buttons = set()
    common = {"colour": "green", "shape": "round", "size": "small",
        "behaviour": "collect", "priority": .7}
    accepted = policy.strategy._validate_response(policy, {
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
