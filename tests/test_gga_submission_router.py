from __future__ import annotations

from types import SimpleNamespace

import pytest

from agents.gga_submission_router import SPECIALIST_TYPES, SubmissionAgent


class FakeLumineAgent:
    def __init__(self):
        self.calls = []
        self.adapter = SimpleNamespace(harness=SimpleNamespace(controller_id="lumine2-cpu"))

    def step(self, obs, tools):
        self.calls.append(obs.info["game_id"])
        return "lumine-action"

    def close(self):
        pass


class FakeSpecialist:
    def __init__(self, label, instances):
        self.label = label
        self.last_action = SimpleNamespace(tool="wait", params={"duration_ms": 100}, meta={})
        instances.append(self)

    def step(self, obs, tools):
        return self.last_action


def _obs(game_id, elapsed=0.0, frame=0):
    return SimpleNamespace(info={"game_id": game_id, "description": "brief",
                                 "controls": "press space", "width": 640, "height": 360},
                           elapsed_s=elapsed, frame=frame, last_action={"ok": True})


def test_official_four_games_route_to_specialists_and_others_to_lumine():
    lumine = FakeLumineAgent()
    instances = []
    factories = {
        game_id: (lambda game_id=game_id: FakeSpecialist(game_id, instances))
        for game_id in SPECIALIST_TYPES
    }
    router = SubmissionAgent(lumine_agent_factory=lambda: lumine,
                             specialist_factories=factories)

    for game_id in SPECIALIST_TYPES:
        result = router.step(_obs(game_id), tools=None)
        expected = router._specialist.last_action
        assert result is expected
        assert result.tool == "wait"
        assert result.meta == {}
    assert len(instances) == 4

    assert router.step(_obs("unseen_game"), tools=None) == "lumine-action"
    assert lumine.calls == ["unseen_game"]
    assert set(SPECIALIST_TYPES) == {
        "off_line", "blarglike", "asteroid_capitalist", "cavebots"}


def test_specialist_instance_resets_when_episode_clock_restarts():
    instances = []
    factories = {"off_line": lambda: FakeSpecialist("off_line", instances)}
    router = SubmissionAgent(lumine_agent_factory=FakeLumineAgent,
                             specialist_factories=factories)

    router.step(_obs("off_line", elapsed=1.0, frame=20), tools=None)
    router.step(_obs("off_line", elapsed=2.0, frame=40), tools=None)
    router.step(_obs("off_line", elapsed=0.0, frame=0), tools=None)

    assert len(instances) == 2


def test_reference_episode_detection_reinitializes_on_metadata_and_same_time_no_action():
    instances = []
    factories = {"off_line": lambda: FakeSpecialist("off_line", instances)}
    router = SubmissionAgent(lumine_agent_factory=FakeLumineAgent,
                             specialist_factories=factories)

    router.step(_obs("off_line", elapsed=1.0, frame=20), tools=None)
    router.step(_obs("off_line", elapsed=1.2, frame=24), tools=None)
    changed = _obs("off_line", elapsed=1.2, frame=24)
    changed.info["controls"] = "press enter"
    router.step(changed, tools=None)
    same_time_new_game = _obs("off_line", elapsed=1.2, frame=24)
    same_time_new_game.last_action = {}
    router.step(same_time_new_game, tools=None)

    assert len(instances) == 3


@pytest.mark.parametrize("game_id", tuple(SPECIALIST_TYPES))
def test_specialist_failures_fall_back_to_cpu_and_stop_after_five_until_new_episode(game_id):
    class BrokenSpecialist:
        def __init__(self):
            self.calls = 0

        def step(self, obs, tools):
            self.calls += 1
            raise RuntimeError("starter failure")

    lumine = FakeLumineAgent()
    specialist_instances = []

    def make_broken():
        value = BrokenSpecialist()
        specialist_instances.append(value)
        return value

    router = SubmissionAgent(lumine_agent_factory=lambda: lumine,
                             specialist_factories={game_id: make_broken})
    for index in range(5):
        result = router.step(_obs(game_id, elapsed=1.0 + index * 0.2,
                                  frame=20 + index * 4), tools=None)
        assert result == "lumine-action"
    assert specialist_instances[0].calls == 5
    assert lumine.calls == [game_id] * 5

    router.step(_obs(game_id, elapsed=2.0, frame=40), tools=None)
    assert specialist_instances[0].calls == 5
    assert lumine.calls == [game_id] * 6

    # The reference resets its five-failure circuit breaker on a new episode.
    restarted = _obs(game_id, elapsed=0.0, frame=0)
    router.step(restarted, tools=None)
    assert len(specialist_instances) == 2
    assert specialist_instances[1].calls == 1


def test_specialist_modules_are_exact_source_cells_from_gga_starter():
    import json
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    notebook = json.loads((root / "docs/gga-starter.ipynb").read_text())
    source_cells = {
        4: "agents/gga_starter_specialists/off_line.py",
        5: "agents/gga_starter_specialists/blarglike.py",
        6: "agents/gga_starter_specialists/asteroid_capitalist.py",
        7: "agents/gga_starter_specialists/cavebots.py",
    }
    for cell_index, relative_path in source_cells.items():
        source = "".join(notebook["cells"][cell_index]["source"]).splitlines(keepends=True)
        assert source[0].startswith("%%writefile ")
        assert "".join(source[1:]) == (root / relative_path).read_text()


def test_force_general_disables_specialists_but_keeps_the_lumine_cpu_fallback():
    lumine = FakeLumineAgent()
    instances = []
    router = SubmissionAgent(
        lumine_agent_factory=lambda: lumine,
        specialist_factories={"off_line": lambda: FakeSpecialist("off_line", instances)},
        force_general=True,
    )

    assert router.step(_obs("off_line"), tools=None) == "lumine-action"
    assert not instances
    assert lumine.calls == ["off_line"]


def test_cpu_adapter_is_initialized_before_the_first_observation():
    instances = []

    def make_cpu_agent():
        agent = FakeLumineAgent()
        instances.append(agent)
        return agent

    router = SubmissionAgent(lumine_agent_factory=make_cpu_agent,
                             specialist_factories={})

    assert len(instances) == 1
    assert router.adapter.harness.controller_id == "lumine2-cpu"

