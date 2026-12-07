from __future__ import annotations

import asyncio
from dataclasses import replace
from pathlib import Path
import pytest

from harnesses.actions import ActionPlan
from harnesses.base import Decision, HarnessContext, HarnessObservation
from harnesses.macros import (ActionProgramError, MacroExecutor, MacroRuntimeConstraints,
                              compile_action_program, compile_typed_macro,
                              macro_command_schema, validate_typed_macro)
from harnesses.runtime import StrategicGuidance, StrategicProposal, StrategicRequest


def test_compile_action_language_to_canonical_actions() -> None:
    program = compile_action_program(
        "tap ArrowRight 2; hold w+d 800; click 500 300 right; move 10 20; "
        "drag 10 20 30 40 200; wait 100",
        allowed_keys={"ArrowRight", "w", "d"}, width=640, height=480,
    )
    assert [action["action"] for action in program.actions] == [
        "press_key", "press_key", "key_chunk", "click", "mouse_move", "drag", "wait",
    ]
    assert program.actions[2] == {
        "action": "key_chunk", "steps": [{"keys": ["w", "d"], "duration": 0.8}],
        "release_after": True,
    }
    assert program.actions[3]["button"] == "right"
    assert program.actions[4]["duration"] == 0.0
    assert program.duration_s == 1.25
    assert program.coordinate_sensitive and program.scene_dependent
    assert program.max_observation_age_s == 1.0


def test_key_only_program_can_have_strategic_freshness() -> None:
    program = compile_action_program(
        "hold Space+ArrowUp 700; tap Enter 2", allowed_keys={"Space", "ArrowUp", "Enter"}
    )
    assert not program.coordinate_sensitive
    assert not program.scene_dependent
    assert program.max_observation_age_s == 30.0
    assert program.duration_s == 0.8


def test_repeat_tap_cadence_includes_200ms_keydown_spacing_in_horizon() -> None:
    program = compile_action_program(
        "tap ArrowLeft 3", allowed_keys={"ArrowLeft"}, repeat_interval_ms=200,
    )
    assert [action["action"] for action in program.actions] == [
        "press_key", "wait", "press_key", "wait", "press_key",
    ]
    assert abs(program.actions[1]["duration"] - 0.15) < 1e-9
    assert abs(program.duration_s - 0.45) < 1e-9
    assert program.duration_s <= 5.0


def test_action_program_rejects_invalid_controls_coordinates_and_horizon() -> None:
    invalid = (
        ("hold w+notakey 200", {}),
        ("hold w+d 200", {"allowed_keys": {"w"}}),
        ("click 640 10", {"width": 640}),
        ("move 1 1", {"allow_mouse": False}),
        ("wait 5001", {}),
        ("hold w 3000; wait 2500", {}),
        ("fly ArrowUp", {}),
        ("tap ArrowUp 0", {}),
        ("wait 2.5", {}),
    )
    for source, options in invalid:
        try:
            compile_action_program(source, **options)
        except ActionProgramError:
            pass
        else:
            raise AssertionError(f"invalid action program was accepted: {source}")


def test_action_program_never_allows_non_scene_dependent_coordinates() -> None:
    program = compile_action_program("click 20 30", scene_dependent=False)
    assert program.coordinate_sensitive
    assert program.scene_dependent


def test_macro_executor_sequences_actions_and_releases_inputs() -> None:
    class Authority:
        def __init__(self):
            self.executed = []
            self.released = 0

        async def execute_actions(self, actions):
            self.executed.extend(actions)

        async def release_all_inputs(self):
            self.released += 1

    async def run():
        authority = Authority()
        program = compile_action_program("hold w 200; tap Space 2")
        runner = MacroExecutor(authority)
        await runner.run(program)
        assert len(authority.executed) == 3
        assert runner.completed_action_count == len(program.actions)
        assert authority.released == 1
        assert not runner.active

    asyncio.run(run())


def test_macro_executor_cancellation_releases_inputs() -> None:
    class Authority:
        def __init__(self):
            self.entered = asyncio.Event()
            self.released = 0

        async def execute_actions(self, _actions):
            self.entered.set()
            await asyncio.Event().wait()

        async def release_all_inputs(self):
            self.released += 1

    async def run():
        authority = Authority()
        runner = MacroExecutor(authority)
        program = compile_action_program("hold ArrowLeft 5000")
        task = asyncio.create_task(runner.run(program))
        await authority.entered.wait()
        await runner.interrupt()
        assert task.cancelled()
        assert authority.released >= 1
        assert not runner.active

    asyncio.run(run())


def test_macro_executor_enforces_wall_clock_horizon_and_releases_inputs() -> None:
    class Authority:
        def __init__(self):
            self.released = 0

        async def execute_actions(self, _actions):
            await asyncio.Event().wait()

        async def release_all_inputs(self):
            self.released += 1

    async def run():
        authority = Authority()
        runner = MacroExecutor(authority, max_horizon_s=0.01)
        await runner.run(compile_action_program("wait 5000"))
        assert runner.horizon_reached
        assert runner.completed_action_count == 0
        assert not runner.active
        assert authority.released == 1

    asyncio.run(run())


def test_macro_action_failure_is_reported_as_failed_and_releases_inputs(caplog):
    class Authority:
        def __init__(self):
            self.released = 0

        async def execute_actions(self, _actions):
            raise AssertionError("custom execute_step expected")

        async def release_all_inputs(self):
            self.released += 1

    async def run():
        authority = Authority()
        runner = MacroExecutor(authority)

        async def fail_step(_action):
            raise RuntimeError("macro dispatch fixture failure")

        with pytest.raises(RuntimeError, match="macro dispatch fixture failure"):
            await runner.run(compile_action_program("tap ArrowLeft"), execute_step=fail_step)
        assert runner.termination_reason == "execution_failed"
        assert runner.failure_reason == "RuntimeError: macro dispatch fixture failure"
        assert authority.released == 1
        assert not runner.active

    asyncio.run(run())
    assert "Macro execution failed" in caplog.text


def test_strategy_proposal_uses_actual_monotonic_age_and_scene_id() -> None:
    request = StrategicRequest(
        "r", "episode", "episode:0", 10.0, 100.0, "reach target", source_scene_id="episode:0",
    )
    guidance = StrategicGuidance("scene", "reach target")
    proposal = StrategicProposal(
        request, ActionPlan.empty(), 11.0, guidance=guidance, guidance_max_age_s=30.0,
    )
    observation = HarnessObservation(1, 2.0, episode_id="episode", captured_at_monotonic_s=10.1)
    assert proposal.is_guidance_valid_for(observation, 20.0, scene_id="episode:0")
    assert not proposal.is_guidance_valid_for(observation, 20.0, scene_id="episode:1")
    assert not proposal.is_guidance_valid_for(observation, 41.0, scene_id="episode:0")


def test_macro_proposal_checks_scene_and_execution_time_freshness() -> None:
    request = StrategicRequest(
        "r", "episode", "episode:0", 10.0, 100.0, "click target", source_scene_id="episode:2",
    )
    from harnesses.runtime import StrategicGuidance
    from harnesses.actions import ActionPlan
    from harnesses.runtime import StrategicProposal

    compiled = compile_action_program("click 50 50", width=100, height=100)
    proposal = StrategicProposal(
        request, ActionPlan.empty(), 10.5, guidance=StrategicGuidance("target", "click"),
        action_program=compiled,
    )
    observation = HarnessObservation(1, 2.0, episode_id="episode", captured_at_monotonic_s=10.1)
    assert proposal.is_action_program_valid_for(observation, 10.9, scene_id="episode:2")
    assert not proposal.is_action_program_valid_for(observation, 11.1, scene_id="episode:2")
    assert not proposal.is_action_program_valid_for(observation, 10.9, scene_id="episode:3")
    assert proposal.action_program_provenance_failures(
        replace(observation, episode_id="other"), 10.9, scene_id="episode:2") == ("episode_mismatch",)
    assert proposal.action_program_provenance_failures(
        observation, 10.9, scene_id="episode:3") == ("scene_mismatch",)


def test_typed_macro_compiles_every_command_to_canonical_actions() -> None:
    constraints = MacroRuntimeConstraints(
        allowed_keys=frozenset({"a", "Space"}), viewport=(100, 80))
    macro = compile_typed_macro([
        {"command": "tap", "key": "a", "count": 3, "interval_ms": 200},
        {"command": "hold", "keys": ["a", "Space"], "duration_ms": 300},
        {"command": "click", "x": 10, "y": 20, "button": "right"},
        {"command": "move", "x": 30.5, "y": 40},
        {"command": "drag", "x1": 30, "y1": 40, "x2": 50, "y2": 60,
         "duration_ms": 200, "button": "left"},
        {"command": "wait", "duration_ms": 100},
    ], constraints)
    assert [action["action"] for action in macro.actions] == [
        "press_key", "wait", "press_key", "wait", "press_key", "key_chunk",
        "click", "mouse_move", "drag", "wait",
    ]
    assert macro.actions[1]["duration"] == pytest.approx(0.15)
    assert macro.actions[5] == {
        "action": "key_chunk", "steps": [{"keys": ["a", "Space"], "duration": 0.3}],
        "release_after": True,
    }
    assert macro.actions[6]["button"] == "right"
    assert macro.actions[7]["duration"] == 0.0
    assert macro.coordinate_sensitive and macro.scene_dependent
    assert macro.duration_s == pytest.approx(1.1)


def test_typed_tap_interval_is_keydown_to_keydown_and_minimum_is_keydown_duration() -> None:
    constraints = MacroRuntimeConstraints(allowed_keys=frozenset({"Space"}))
    macro = compile_typed_macro([{
        "command": "tap", "key": "Space", "count": 3, "interval_ms": 50,
    }], constraints)
    assert [action["action"] for action in macro.actions] == ["press_key"] * 3
    assert all(action["duration"] == pytest.approx(0.05) for action in macro.actions)
    assert macro.duration_s == pytest.approx(0.15)
    with pytest.raises(ActionProgramError, match="tap interval"):
        compile_typed_macro([{
            "command": "tap", "key": "Space", "count": 2, "interval_ms": 49,
        }], constraints)


@pytest.mark.parametrize("commands, constraints, reason", [
    ([{"command": "tap", "key": "x", "count": 1, "interval_ms": 50}],
     MacroRuntimeConstraints(allowed_keys=frozenset({"a"})), "not listed"),
    ([{"command": "hold", "keys": ["a"], "duration_ms": 0}],
     MacroRuntimeConstraints(allowed_keys=frozenset({"a"})), "duration"),
    ([{"command": "click", "x": 100, "y": 0, "button": "left"}],
     MacroRuntimeConstraints(viewport=(100, 80)), "outside viewport"),
    ([{"command": "move", "x": 1, "y": 1}],
     MacroRuntimeConstraints(allow_mouse=False), "not permitted"),
    ([{"command": "click", "x": 1, "y": 1, "button": "back"}],
     MacroRuntimeConstraints(), "unsupported mouse button"),
    ([{"command": "wait", "duration_ms": True}],
     MacroRuntimeConstraints(), "integer"),
    ([{"command": "wait", "duration_ms": 3000},
      {"command": "wait", "duration_ms": 2001}],
     MacroRuntimeConstraints(), "horizon"),
    ([{"command": "wait", "duration_ms": 1, "seconds": 1}],
     MacroRuntimeConstraints(), "unsupported fields"),
])
def test_typed_macro_rejects_invalid_runtime_constraints(commands, constraints, reason) -> None:
    with pytest.raises(ActionProgramError, match=reason):
        compile_typed_macro(commands, constraints)


def test_typed_macro_bounds_expanded_action_count() -> None:
    constraints = MacroRuntimeConstraints(
        allowed_keys=frozenset({"a"}), max_expanded_actions=10)
    with pytest.raises(ActionProgramError, match="expands"):
        compile_typed_macro([{
            "command": "tap", "key": "a", "count": 6, "interval_ms": 200,
        }], constraints)


def test_typed_macro_schema_and_validator_reject_duplicate_and_malformed_keys() -> None:
    constraints = MacroRuntimeConstraints(allowed_keys=frozenset({"a", "A"}))
    hold_schema = next(item for item in macro_command_schema(constraints)["anyOf"]
                       if item["properties"]["command"]["enum"] == ["hold"])
    assert hold_schema["properties"]["keys"]["uniqueItems"] is True
    assert hold_schema["properties"]["keys"]["items"]["enum"] == ["a"]
    with pytest.raises(ActionProgramError, match="duplicate key"):
        validate_typed_macro([{"command": "hold", "keys": ["a", "a"],
                               "duration_ms": 100}], constraints)
    with pytest.raises(ActionProgramError, match="canonical key spelling"):
        validate_typed_macro([{"command": "hold", "keys": ["a", "A"],
                               "duration_ms": 100}], constraints)
    malformed = [
        ({"command": "tap", "key": 1, "count": 1, "interval_ms": 50}, "key must be a string"),
        ({"command": "hold", "keys": ["a", 2], "duration_ms": 100}, "each key must be a string"),
        ({"command": "click", "x": 1, "y": 1, "button": []}, "button must be a string"),
        ({"command": "wait", "duration_ms": 100, 2: "bad"}, "field names must be strings"),
    ]
    for command, reason in malformed:
        with pytest.raises(ActionProgramError, match=reason):
            validate_typed_macro([command], constraints)


def test_macro_executor_reports_only_successfully_returned_actions() -> None:
    class Authority:
        def __init__(self):
            self.calls = 0
            self.released = 0
        async def execute_actions(self, _actions):
            self.calls += 1
            if self.calls == 2:
                raise RuntimeError("action failed")
        async def release_all_inputs(self):
            self.released += 1

    async def run():
        authority = Authority()
        runner = MacroExecutor(authority)
        with pytest.raises(RuntimeError, match="action failed"):
            await runner.run(compile_action_program("wait 10; wait 10; wait 10"))
        assert runner.completed_action_count == 1
        assert authority.released == 1

    asyncio.run(run())


def test_typed_macro_executor_releases_inputs_after_interruption() -> None:
    class Authority:
        def __init__(self):
            self.entered = asyncio.Event()
            self.released = 0

        async def execute_actions(self, _actions):
            self.entered.set()
            await asyncio.Event().wait()

        async def release_all_inputs(self):
            self.released += 1

    async def run():
        authority = Authority()
        program = compile_typed_macro([{
            "command": "hold", "keys": ["ArrowLeft"], "duration_ms": 5000,
        }], MacroRuntimeConstraints(allowed_keys=frozenset({"ArrowLeft"})))
        runner = MacroExecutor(authority)
        task = asyncio.create_task(runner.run(program))
        await authority.entered.wait()
        await runner.interrupt()
        assert task.cancelled()
        assert authority.released >= 1
        assert not runner.active

    asyncio.run(run())
