from types import SimpleNamespace

from harnesses.actions import ActionContract
from harnesses.base import HarnessContext


def basic_harness_context():
    game = SimpleNamespace(
        game_rules="Move left and right.", width=24, height=24,
        player=SimpleNamespace(
            controls=SimpleNamespace(allowed_keys={"a", "d"}, lifecycle_keys=set(), allow_clicks=False),
            context=SimpleNamespace(role_description="You control a player.",
                                    control_notes="A and D move."),
        ),
    )
    return HarnessContext("episode-1", game, None, ActionContract(), seed=67)
