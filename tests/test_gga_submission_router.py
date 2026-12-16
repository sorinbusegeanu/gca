from __future__ import annotations

from types import SimpleNamespace

from agents.gga_submission_router import SPECIALIST_TYPES, SubmissionAgent


class FakeProtocol:
    def __init__(self):
        self.validated = []

    def validate(self, tool, params, width, height):
        self.validated.append((tool, params, width, height))
        return params


class FakeLumineAgent:
    def __init__(self):
        self.calls = []
        self.protocol = FakeProtocol()
        self.adapter = SimpleNamespace(
            runtime=SimpleNamespace(protocol=self.protocol),
            harness=SimpleNamespace(controller_id="lumine2"),
        )

    def step(self, obs, tools):
        self.calls.append(obs.info["game_id"])
        return "lumine-action"

    def close(self):
        pass


class FakeSpecialist:
    def __init__(self, label, instances):
        self.label = label
        instances.append(self)

    def step(self, obs, tools):
        return SimpleNamespace(tool="wait", params={"duration_ms": 100}, meta={})


def _obs(game_id, elapsed=0.0, frame=0):
    return SimpleNamespace(info={"game_id": game_id, "width": 640, "height": 360},
                           elapsed_s=elapsed, frame=frame)


def test_official_four_games_route_to_specialists_and_others_to_lumine():
    lumine = FakeLumineAgent()
    instances = []
    factories = {
        game_id: (lambda game_id=game_id: FakeSpecialist(game_id, instances))
        for game_id in SPECIALIST_TYPES
    }
    router = SubmissionAgent(lumine_agent_factory=lambda: lumine,
                             specialist_factories=factories,
                             protocol_factory=lambda: lumine.protocol)

    for game_id in SPECIALIST_TYPES:
        result = router.step(_obs(game_id), tools=None)
        assert result.tool == "wait"
        assert result.meta["source"] == "starter-specialist"
        assert result.meta["owner"] == game_id
    assert len(instances) == 4
    assert [row[0] for row in lumine.protocol.validated] == ["wait"] * 4

    assert router.step(_obs("unseen_game"), tools=None) == "lumine-action"
    assert lumine.calls == ["unseen_game"]
    assert set(SPECIALIST_TYPES) == {
        "off_line", "blarglike", "asteroid_capitalist", "cavebots"}


def test_specialist_instance_resets_when_episode_clock_restarts():
    instances = []
    factories = {"off_line": lambda: FakeSpecialist("off_line", instances)}
    router = SubmissionAgent(lumine_agent_factory=FakeLumineAgent,
                             specialist_factories=factories,
                             protocol_factory=lambda: FakeProtocol())

    router.step(_obs("off_line", elapsed=1.0, frame=20), tools=None)
    router.step(_obs("off_line", elapsed=2.0, frame=40), tools=None)
    router.step(_obs("off_line", elapsed=0.0, frame=0), tools=None)

    assert len(instances) == 2

