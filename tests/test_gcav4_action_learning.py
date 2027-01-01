"""Regression tests for native V4 execution identities."""
from dataclasses import replace

from agents._gcav4.gameplay import _canonical_actions, _action_signature, _learning_identity
from agents._gcav4.perception import Object


def test_final_native_signature_distinguishes_inputs_and_timing():
    base = {"keys": ["w"], "duration_ms": 200}
    action = _action_signature(_canonical_actions(base))
    assert action == ("press_keys", ("w",), (), None, 0, 200)
    assert _action_signature(_canonical_actions({**base, "keys": ["w", "Space"]})) != action
    assert _action_signature(_canonical_actions({**base, "duration_ms": 250})) != action


def test_target_instances_share_learning_identity():
    target = Object(1, (20, 30), 8, .9, None, component_id=1, semantic_class_id="enemy")
    actions = [_action_signature(_canonical_actions({"buttons": ["left"],
        "x": x, "y": 30, "duration_ms": 100})) for x in (20, 80)]
    assert actions[0] != actions[1]
    assert _learning_identity(actions[0], None, [("attack", (), target, 1)]) == (
        _learning_identity(actions[1], None, [("attack", (),
            replace(target, point=(80, 30), component_id=2), 1)]))


def test_reliable_unexpected_movement_is_learned():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install({"player": {"mode": "visual", "identity": None}, "guidance": [],
        "controls": {"motion": "continuous", "movement": [{"key": "d", "direction": "right"}]}})
    cpu.now = 1.
    cpu.player = Object(1, (50., 50.), 10., .95, None, component_id=1)
    cpu.dispatched({"keys": ["d"]}, ("approach",), action_id="move", targets=())
    cpu.player = replace(cpu.player, point=(40., 50.))
    cpu.now = 1.25
    outcome = cpu._feedback("completed", "move")
    assert outcome["movement_status"] == "unexpected_movement"
    assert cpu.effects[("d",)] == (-10., 0.)
    assert cpu.movement_dynamics[("d",)][0]["displacement"] == (-10., 0.)


def _execution(cpu, action_id, keys, *, start=1., status="completed"):
    from types import SimpleNamespace

    arm = ("keys", tuple(keys))
    record = cpu._register_action(action_id, {"keys": keys}, arm, {}, start,
        source_observation_id="source")
    native = _canonical_actions(record["action"])[0]
    dispatch = {"gca_action_id": action_id, "physical_dispatch_id": action_id,
        "source_observation_id": "source", "action": native}
    outcome = SimpleNamespace(input_events=(dispatch,) if status == "completed" else (),
        execution_events=({"gca_action_id": action_id, "state": status,
            "actual_input": status == "completed"},))
    cpu._resolve_action_feedback({"attempt_id": action_id}, status, start + .2, outcome)
    return record


def test_delayed_feedback_uses_final_identity_and_reconciles_sources():
    from agents._gcav4.agent import GcaV4Policy

    cpu = GcaV4Policy({"gcav4_backend": "cpu"})
    action = _execution(cpu, "fire", ["w", "Space"])
    identity = action["learning_identity"]
    cpu.explorer.arms = [("idle",)]
    cpu._last_score = 10.
    result = cpu._apply_strategic_measurements({"score": 20},
        {"measurement_interval_s": [0, 2], "request_id": "r", "source_timestamp_s": 2}, None)
    assert result["attributed_action_ids"] == ["fire"]
    assert cpu.explorer.execution_counts == {identity: 1.}
    cpu.explorer.finalize_execution_rewards(now_s=20.)
    assert cpu.explorer.stats[identity] == [.05, 1.]
    cpu._credit_strategic_measurements(result)
    assert cpu.explorer.stats[identity] == [.05, 1.]
    cpu._credit_strategic_measurements({**result, "score_delta": 20.})
    assert cpu.explorer.stats[identity] == [.1, 1.]


def test_ambiguous_score_stays_at_policy_level_until_verified():
    from agents._gcav4.agent import GcaV4Policy

    cpu = GcaV4Policy({"gcav4_backend": "cpu"})
    cpu._last_score = 10.
    _execution(cpu, "first", ["a"])
    action = _execution(cpu, "second", ["d"], start=1.3)
    _execution(cpu, "cancelled", ["Space"], status="cancelled")
    result = cpu._apply_strategic_measurements({"score": 30},
        {"measurement_interval_s": [0, 2], "request_id": "r", "source_timestamp_s": 2}, None)
    assert not cpu.explorer.stats
    assert sum(cpu.explorer.execution_counts.values()) == 2
    cpu._credit_strategic_measurements(result, [{"action_id": "second",
        "achievement_confirmed": True, "attributed_indicator_changes": {"score": 20.}}])
    cpu.explorer.finalize_execution_rewards(now_s=20.)
    assert cpu.explorer.stats == {level: [.1, 1.]
        for level in cpu.explorer._learning_levels(action["learning_identity"])}


def test_selector_deduplicates_final_actions_and_excludes_infeasible():
    from agents._gcav4.cpu import ActionCandidate, V4UCBExplorer

    cpu = V4UCBExplorer()
    signature = _action_signature(_canonical_actions({"keys": ["w"]}))
    move = ActionCandidate(("keys", ("w",)), {"keys": ["w"]}, signature,
        (signature, (None, ())), 0., .3, (), {}, True, {}, ())
    better = replace(move, proposed_arm=("keys", ("x",)), behaviour_score=.7,
        behaviour_confidence=.8, kinds=("approach",))
    invalid = replace(move, behaviour_score=2., feasible=False)
    selected, pool, *_ = cpu.select_gameplay_candidate(
        [move, invalid, better], 2.4, .7, fallback=move)
    assert pool == [better]
    assert selected is better


def test_semantic_conflict_withholds_guidance_until_physical_association(monkeypatch):
    from io import BytesIO

    from PIL import Image

    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.visuals import ObservationFrame

    stream = BytesIO()
    Image.new("RGB", (100, 80)).save(stream, format="PNG")
    image = stream.getvalue()
    cpu = BehaviourController()
    visual = {"colour": "green", "shape": "round", "size": "small"}
    rows = [{"target": visual, "behaviour": "approach", "class_id": "friend", "priority": .7},
        {"target": visual, "behaviour": "avoid", "class_id": "enemy", "priority": .7}]
    obj = Object(1, (20., 30.), 8., .95, None, component_id=1)
    cpu.detector.component_memory[1] = {"semantics": {}}
    seen = []
    monkeypatch.setattr(cpu.detector, "detect",
        lambda _frame, descriptor, **_kwargs: seen.append(descriptor) or [obj])
    cpu.install({"player": {"mode": "unknown", "anchor": None}, "controls": {"movement": []},
        "guidance": rows})
    cpu.observe(image, 1., decoded_frame=ObservationFrame.decode(image), localization_eligible=False)
    assert seen == [("green", "round", "small")]
    assert cpu.visible == []
    cpu.detector.component_memory[1]["semantics"]["enemy"] = {"verified": True}
    cpu.observe(image, 2., decoded_frame=ObservationFrame.decode(image), localization_eligible=False)
    assert cpu.visible[0][0] == "avoid"
    assert cpu.visible[0][2][0].semantic_class_id == "enemy"


def test_camera_motion_clears_screen_graph_but_keeps_movement_model():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.viewport = (100, 100)
    cpu._add_graph_transition((10, 10), (20, 10), ("d",), .2, 1.)
    cpu.effects[("d",)] = (10, 0)
    cpu._learn_movement_dynamics(("d",), (10, 0), .2, motion="discrete")
    cpu.environment_displacement = (2., 0.)
    cpu.environment_motion_confidence = .9
    assert cpu.navigation_decision(())["mode"] == "reactive"
    assert not cpu.navigation_graph
    assert cpu.effects[("d",)] == (10, 0)
    assert cpu.movement_dynamics[("d",)]


def test_missing_score_and_visual_only_evidence_do_not_update_learned_reward():
    from agents._gcav4.agent import GcaV4Policy

    cpu = GcaV4Policy({"gcav4_backend": "cpu"})
    cpu._last_score = 10.
    action = _execution(cpu, "move", ["w"])
    identity = action["learning_identity"]
    cpu.explorer._credit_execution_reward("move", identity, .8, component="visual")
    measurements = cpu._apply_strategic_measurements({"score": None},
        {"measurement_interval_s": [0, 2], "source_timestamp_s": 2}, None)
    cpu.explorer.finalize_execution_rewards(now_s=20.)
    assert measurements["score"] == 10. and measurements["score_delta"] is None
    assert not cpu.explorer.stats
    assert cpu.explorer.visual_stats[identity] == [.8, 1.]
    assert cpu.explorer._ucb_value(identity, 1.) > 1.


def test_reward_capability_requires_native_objective_credit():
    from tools.abti.capability_health import build_capability_health

    config = {"agent": "gcastarter", "games": ["test"], "gcastarter_architecture": "target_v4",
        "gcastarter_backend": "gamescaling"}
    event = {"event_type": "gcav4.cpu_reward_update", "payload": {
        "learning_identity": [["press_keys", ["w"]], [None, []]],
        "execution_id": "action", "learning_updated": True,
        "measurement_availability": {"score": True}}}
    rows = build_capability_health({"test": [event]}, config)["aggregate"]
    assert next(row["status"] for row in rows if
        row["capability_id"] == "gcastarter_objective_reward_learning") == "PASS"


def test_adapter_input_slice_credits_verified_keys_when_they_differ():
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy

    cpu = GcaV4Policy({"gcav4_backend": "cpu"})
    arm = ("keys", ("w",))
    record = cpu._register_action("move", {"keys": ["w"]}, arm, {}, 1.,
        source_observation_id="source")
    assert not cpu.explorer.execution_counts
    actual = {"action": "gamescaling_chunk", "slice_index": 0,
        "steps": [{"keys": ["a"], "buttons": [], "wheel": 0, "duration_ms": 150}]}
    dispatch = {"gca_action_id": "move", "physical_dispatch_id": "dispatch",
        "source_observation_id": "source", "action": actual}
    feedback = SimpleNamespace(input_events=(dispatch,),
        execution_events=({"gca_action_id": "move", "state": "completed"},))
    cpu._resolve_action_feedback({"attempt_id": "move"}, "completed", 1.2, feedback)
    assert record["action_signature"] == ("press_keys", ("w",), (), None, 0, 200)
    assert record["actual_action_signature"] == ("press_keys", ("a",), (), None, 0, 150)
    assert cpu.explorer.execution_counts == {record["learning_identity"]: 1.}


def test_corrected_score_for_same_source_replaces_original_part():
    from agents._gcav4.agent import GcaV4Policy

    cpu = GcaV4Policy({"gcav4_backend": "cpu"})
    action = _execution(cpu, "move", ["w"])
    cpu._last_score = 10.
    source = {"source_observation_id": "measurement", "source_timestamp_s": 2,
        "measurement_interval_s": [0, 2]}
    cpu._apply_strategic_measurements({"score": 20}, {**source, "request_id": "first"}, None)
    correction = cpu._apply_strategic_measurements({"score": 25}, {
        **source, "request_id": "revised", "measurement_interval_s": None}, None)
    cpu.explorer.finalize_execution_rewards(now_s=20.)
    assert correction["score_delta"] == 15.
    assert cpu.explorer.stats[action["learning_identity"]] == [.075, 1.]


def test_target_reselection_retains_valid_target_and_excludes_failed_targets():
    from agents._gcav4.behaviour import BehaviourController, TARGET_RESELECTION_FAILURES

    controller = BehaviourController()
    descriptor = ("orange", None, "small")
    first = Object(1, (20, 20), 8, .95, None, component_id=1)
    second = Object(2, (30, 20), 8, .95, None, component_id=2)
    controller.player = Object(3, (10, 20), 8, .95, None)
    controller.visible = [("collect", descriptor, [first, second], .5)]
    controller.selected_target = ("collect", descriptor, 1)
    assert controller.targets()[0][2] == first
    controller.target_failures[("collect", descriptor, 1)] = TARGET_RESELECTION_FAILURES
    assert controller.targets()[0][2] == second
    controller.target_failures[("collect", descriptor, 2)] = TARGET_RESELECTION_FAILURES
    assert controller.targets() == ()


def test_learning_levels_transfer_general_and_behaviour_evidence():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer()
    signature = ("press_keys", ("d",), (), None, 0, 200)
    first = signature, ("gather", (("collect", "ore"),))
    second = signature, ("gather", (("collect", "fuel"),))
    unrelated = signature, ("evade", (("avoid", "enemy"),))
    general, behaviour, _ = explorer._learning_levels(first)
    assert explorer._learning_levels(second)[:2] == (general, behaviour)
    assert explorer._learning_levels(unrelated)[0] == general
    explorer.stats[general] = [.4, 2.]
    explorer.stats[behaviour] = [1.4, 2.]
    assert explorer._ucb_value(second, 2) > explorer._ucb_value(unrelated, 2)
