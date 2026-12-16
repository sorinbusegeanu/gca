"""Kaggle routing that preserves GGA Starter specialist behavior and falls back to Lumine2 CPU."""
from __future__ import annotations

from collections.abc import Callable, Mapping
from typing import Any


SPECIALIST_TYPES = {
    "off_line": "OffLineController",
    "blarglike": "BlarglikeController",
    "asteroid_capitalist": "ArcadeTracker",
    "cavebots": "CaveBuilder",
}


def _default_specialist_factories() -> dict[str, Callable[[], Any]]:
    from agents.gga_starter_specialists import factory

    return {game_id: (lambda name=solver: factory(name)())
            for game_id, solver in SPECIALIST_TYPES.items()}


class SubmissionAgent:
    """Keep the starter's routing, episode detection, and five-error fallback.

    Official starter solvers receive their original observations and tools and
    return their original actions unchanged. The current GGA adapter runs the
    Lumine2 CPU policy for all other games and after the starter's five-failure
    limit is reached.
    """

    def __init__(self, *, lumine_agent_factory: Callable[[], Any] | None = None,
                 specialist_factories: Mapping[str, Callable[[], Any]] | None = None,
                 force_general: bool = False):
        self._lumine_agent_factory = lumine_agent_factory
        self._lumine_agent = None
        self._specialist_factories = dict(
            _default_specialist_factories() if specialist_factories is None else specialist_factories)
        self._force_general = bool(force_general)
        self._key = None
        self._last_elapsed = float("inf")
        self._specialist = None
        self._failures = 0
        # Prepare the general policy before the first game step, as the starter
        # prepares its general fallback at Agent construction time.
        self._get_lumine_agent()

    @property
    def adapter(self):
        """Expose the generalist adapter used by the notebook smoke checks."""
        return self._get_lumine_agent().adapter

    def _get_lumine_agent(self):
        if self._lumine_agent is None:
            factory = self._lumine_agent_factory
            if factory is None:
                from agents.gga_adapter import Agent as GGAAgent
                factory = GGAAgent
            self._lumine_agent = factory()
        return self._lumine_agent

    def _new_game(self, obs: Any) -> None:
        self._failures = 0
        game_id = obs.info.get("game_id")
        factory = None if self._force_general else self._specialist_factories.get(game_id)
        self._specialist = factory() if factory is not None else None

    def step(self, obs: Any, tools: Any) -> Any:
        info = obs.info
        key = (info.get("game_id"), info.get("description"), info.get("controls"))
        elapsed = float(getattr(obs, "elapsed_s", 0.0))
        if (key != self._key or elapsed < self._last_elapsed or
                (elapsed == self._last_elapsed and not getattr(obs, "last_action", None))):
            self._key = key
            self._new_game(obs)
        self._last_elapsed = elapsed

        if self._specialist is not None and self._failures < 5:
            try:
                return self._specialist.step(obs, tools)
            except Exception:
                self._failures += 1
        return self._get_lumine_agent().step(obs, tools)

    def close(self) -> None:
        if self._lumine_agent is not None:
            self._lumine_agent.close()


__all__ = ["SPECIALIST_TYPES", "SubmissionAgent"]
