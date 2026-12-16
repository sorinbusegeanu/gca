"""Kaggle-only routing between the four official starter solvers and Lumine2."""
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
    """Route the four official practice games to their starter solvers.

    Every other game uses the repository's current GGA adapter configured for
    standalone Lumine2. Specialist code is loaded only when its game is seen.
    """

    def __init__(self, *, lumine_agent_factory: Callable[[], Any] | None = None,
                 specialist_factories: Mapping[str, Callable[[], Any]] | None = None,
                 protocol_factory: Callable[[], Any] | None = None):
        self._lumine_agent_factory = lumine_agent_factory
        self._lumine_agent = None
        self._protocol_factory = protocol_factory
        self._protocol = None
        self._specialist_factories = dict(
            _default_specialist_factories() if specialist_factories is None else specialist_factories)
        self._specialist = None
        self._specialist_game_id: str | None = None
        self._last_elapsed: float | None = None
        self._last_frame: int | None = None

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

    def _get_protocol(self):
        if self._protocol is None:
            factory = self._protocol_factory
            if factory is None:
                from agents.gga_adapter import discover_official_gga_runtime
                factory = lambda: discover_official_gga_runtime().activate().protocol
            self._protocol = factory()
        return self._protocol

    def _reset_specialist(self, game_id: str, obs: Any) -> None:
        self._specialist_game_id = game_id
        self._specialist = self._specialist_factories[game_id]()
        self._last_elapsed = float(getattr(obs, "elapsed_s", 0.0))
        frame = getattr(obs, "frame", None)
        self._last_frame = int(frame) if frame is not None else None

    def _episode_restarted(self, obs: Any) -> bool:
        elapsed = float(getattr(obs, "elapsed_s", 0.0))
        frame = getattr(obs, "frame", None)
        frame = int(frame) if frame is not None else None
        restarted = ((self._last_elapsed is not None and elapsed + 1e-6 < self._last_elapsed)
                     or (frame is not None and self._last_frame is not None
                         and frame < self._last_frame))
        self._last_elapsed = elapsed
        self._last_frame = frame
        return restarted

    def step(self, obs: Any, tools: Any) -> Any:
        info = getattr(obs, "info", {}) or {}
        game_id = str(info.get("game_id") or "unknown-game")
        if game_id not in self._specialist_factories:
            self._specialist = None
            self._specialist_game_id = None
            self._last_elapsed = None
            self._last_frame = None
            return self._get_lumine_agent().step(obs, tools)

        if (self._specialist is None or self._specialist_game_id != game_id
                or self._episode_restarted(obs)):
            self._reset_specialist(game_id, obs)
        try:
            action = self._specialist.step(obs, tools)
            width, height = int(info.get("width") or 0), int(info.get("height") or 0)
            protocol = self._get_protocol()
            protocol.validate(action.tool, action.params, width, height)
            action.meta.update({"source": "starter-specialist", "owner": game_id})
            return action
        except Exception as exc:
            print(f"starter specialist failed for {game_id}: {type(exc).__name__}: {exc}; using Lumine2")
            self._specialist = None
            self._specialist_game_id = None
            self._last_elapsed = None
            self._last_frame = None
            return self._get_lumine_agent().step(obs, tools)

    def close(self) -> None:
        if self._lumine_agent is not None:
            self._lumine_agent.close()


__all__ = ["SPECIALIST_TYPES", "SubmissionAgent"]
