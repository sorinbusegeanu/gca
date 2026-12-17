"""Shared closed-loop feedback for spatial movement and navigation.

Adapters remain responsible for observations and physical dispatch. This
controller consumes confirmed dispatches and fresh world snapshots so every
proposal source learns from the same measured movement and route outcomes.
"""

from __future__ import annotations

import math
from typing import Any, Mapping


_DIRECTION_KEYS = {
    "left": {"arrowleft", "a"}, "right": {"arrowright", "d"},
    "up": {"arrowup", "w"}, "down": {"arrowdown", "s"},
}
_WINDOW_ACTIONS = {"lumine_chunk", "gamescaling_chunk"}
_MOVEMENT_ACTIONS = _WINDOW_ACTIONS | {
    "press_key", "press_keys", "set_keys", "key_down", "move", "mouse_move", "drag",
}
_VECTORS = {(1, 0): "right", (-1, 0): "left", (0, 1): "down", (0, -1): "up"}


class SpatialController:
    """Attribute confirmed movement to observed displacement and route steps."""

    def __init__(self, explorer, route_progress):
        self.explorer = explorer
        self.route_progress = route_progress
        self.input_history: list[dict[str, Any]] = []
        self.last_snapshot = None
        self.direction_effects: dict[str, float] = {}
        self.timing_effects: dict[str, float] = {}
        self.context_direction_effects: dict[str, float] = {}
        self.context_timing_effects: dict[str, float] = {}
        self.consumed_measurements: set[str] = set()
        self.consumed_route_outcomes: set[tuple[Any, ...]] = set()

    def reset(self) -> None:
        self.input_history.clear()
        self.last_snapshot = None
        self.direction_effects.clear()
        self.timing_effects.clear()
        self.context_direction_effects.clear()
        self.context_timing_effects.clear()
        self.consumed_measurements.clear()
        self.consumed_route_outcomes.clear()

    @staticmethod
    def direction(action: Any) -> tuple[int, int] | None:
        if not isinstance(action, Mapping):
            return None
        kind = str(action.get("action") or "").casefold()
        if kind and kind not in _MOVEMENT_ACTIONS:
            return None
        sources = (action.get("steps") if
            str(action.get("action") or "").casefold() in _WINDOW_ACTIONS else None)
        sources = sources if isinstance(sources, list) else [action]
        vectors = {"arrowright": (1, 0), "d": (1, 0), "arrowleft": (-1, 0), "a": (-1, 0),
                   "arrowdown": (0, 1), "s": (0, 1), "arrowup": (0, -1), "w": (0, -1)}
        found: set[tuple[int, int]] = set()
        for source in sources:
            if not isinstance(source, Mapping):
                continue
            keys = source.get("keys", ())
            if isinstance(keys, str):
                keys = (keys,)
            if source.get("key"):
                keys = (*keys, source["key"])
            for key in keys:
                vector = vectors.get(str(key).casefold())
                if vector:
                    found.add(vector)
            dx, dy = _sign(source.get("dx")), _sign(source.get("dy"))
            if dx or dy:
                if dx and dy:
                    return None
                found.add((dx, dy))
        return next(iter(found)) if len(found) == 1 else None

    @staticmethod
    def duration_ms(action: Any) -> int | None:
        if not isinstance(action, Mapping):
            return None
        sources = (action.get("steps") if
            str(action.get("action") or "").casefold() in _WINDOW_ACTIONS else None)
        sources = sources if isinstance(sources, list) else [action]
        total, observed = 0.0, False
        for source in sources:
            if not isinstance(source, Mapping):
                continue
            value = source.get("duration_ms")
            if isinstance(value, (int, float)) and math.isfinite(float(value)):
                total += max(0.0, float(value)); observed = True
            elif isinstance(source.get("duration"), (int, float)):
                value = float(source["duration"])
                if math.isfinite(value):
                    total += max(0.0, value * 1000); observed = True
        return int(max(0, min(30000, round(total / 50) * 50))) if observed else None

    @classmethod
    def event_duration_s(cls, action: Any) -> float | None:
        duration = cls.duration_ms(action)
        if duration is not None:
            return duration / 1000
        if isinstance(action, Mapping):
            for key in ("executed_duration_s", "physical_duration_s", "duration_s"):
                value = action.get(key)
                if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(float(value)):
                    return max(0.0, min(30.0, float(value)))
        return None

    @staticmethod
    def _event_key(event: Mapping[str, Any]) -> str:
        return str(event.get("physical_dispatch_id") or event.get("event_id") or
            f"{event.get('execution_id')}:{event.get('action_index')}:{event.get('input_dispatch_monotonic_s')}")

    @staticmethod
    def _local_context(snapshot) -> str | None:
        player_id = getattr(snapshot, "player_track_id", None)
        player = (getattr(snapshot, "entities", {}) or {}).get(player_id) if player_id else None
        if player is None:
            return None
        return (f"{snapshot.episode_id}:{snapshot.scene_id}:"
            f"{int(player.world_position[0] // 64)}:{int(player.world_position[1] // 64)}")

    @classmethod
    def _timing_key(cls, direction: tuple[int, int], action: Any) -> str | None:
        duration = cls.duration_ms(action)
        return f"{_VECTORS[direction]}:{duration}ms" if duration is not None else None

    def effect_value(self, direction_name: str, timing_key: str | None, snapshot=None) -> float:
        context = self._local_context(snapshot or self.last_snapshot)
        if context:
            value = self.context_direction_effects.get(f"{context}:{direction_name}", 0.0)
            if timing_key:
                value += self.context_timing_effects.get(f"{context}:{timing_key}", 0.0)
        else:
            value = self.direction_effects.get(direction_name, 0.0)
            if timing_key:
                value += self.timing_effects.get(timing_key, 0.0)
        return max(-.25, min(.25, value))

    def observe(self, snapshot, *, timestamp_s: float, input_events=(), observation=None) -> tuple[dict[str, Any] | None, dict[str, Any] | None]:
        """Update route verification and movement learning exactly once."""
        route = self.route_progress.observe(snapshot, timestamp_s=timestamp_s,
            input_events=input_events)
        if route is not None:
            route_key = (route.get("source_observation_id"),
                route.get("result_observation_id"), route.get("execution_id"),
                route.get("candidate_id"), route.get("state"))
            if route_key in self.consumed_route_outcomes:
                route = None
            else:
                self.consumed_route_outcomes.add(route_key)
                if len(self.consumed_route_outcomes) > 256:
                    self.consumed_route_outcomes = set(list(self.consumed_route_outcomes)[-192:])
        effect = self.learn_movement(snapshot)
        if route is not None:
            learn = getattr(self.explorer, "record_verified_route_progress", None)
            if callable(learn) and observation is not None:
                learn(route, observation)
        return route, effect

    def learn_movement(self, snapshot) -> dict[str, Any] | None:
        previous = self.last_snapshot
        self.last_snapshot = snapshot
        player_id = getattr(snapshot, "player_track_id", None)
        entities = getattr(snapshot, "entities", {}) or {}
        player = entities.get(player_id) if player_id else None
        prior = (getattr(previous, "entities", {}) or {}).get(player_id) if (
            previous is not None and getattr(previous, "episode_id", None) == snapshot.episode_id
            and getattr(previous, "scene_id", None) == snapshot.scene_id
            and getattr(previous, "player_track_id", None) == player_id) else None
        if (player is None or prior is None or getattr(snapshot, "player_identity_confidence", 0) < .6
                or getattr(player, "confidence", 0) < .5
                or getattr(player, "source_observation_id", None) != snapshot.observation_id):
            return None
        delta = (player.world_position[0] - prior.world_position[0],
                 player.world_position[1] - prior.world_position[1])
        distance = math.hypot(*delta)
        eligible: dict[str, list[tuple[Mapping[str, Any], Any, str, float, float]]] = {}
        for event in self.input_history:
            dispatched = event.get("input_dispatch_monotonic_s")
            if not isinstance(dispatched, (int, float)) or isinstance(dispatched, bool):
                continue
            action = event.get("action") if isinstance(event.get("action"), Mapping) else event
            key = self._event_key(event)
            duration = self.event_duration_s(action) or .05
            if (key in self.consumed_measurements or float(dispatched) > snapshot.timestamp_s
                    or float(dispatched) < previous.timestamp_s - .8):
                continue
            response_delay = min(.8, max(.1, float(getattr(player, "input_response_delay_s", 0) or 0)))
            completed = float(event.get("input_completed_monotonic_s",
                event.get("physical_end_monotonic_s", float(dispatched) + duration)))
            if completed < previous.timestamp_s or completed + response_delay > snapshot.timestamp_s:
                continue
            group = (f"{event.get('execution_id')}:{event.get('action_index')}"
                if event.get("execution_id") is not None and event.get("action_index") is not None else key)
            eligible.setdefault(group, []).append((event, action, key, float(dispatched), completed))
        if len(eligible) != 1:
            return None
        group, rows = next(iter(eligible.items()))
        directions = {self.direction(row[1]) for row in rows}
        directions.discard(None)
        if len(directions) != 1:
            return None
        event, action, _, dispatched, completed = max(rows, key=lambda row: row[4])
        direction = next(iter(directions))
        self.consumed_measurements.add(group)
        self.consumed_measurements.update(row[2] for row in rows)
        if len(self.consumed_measurements) > 256:
            retained = set(list(self.consumed_measurements)[-192:])
            self.consumed_measurements.clear()
            self.consumed_measurements.update(retained)
        duration_s = max(.01, completed - dispatched)
        speed = max(float(getattr(player, "estimated_speed_px_s", 0) or 0),
                    float(getattr(prior, "estimated_speed_px_s", 0) or 0))
        uncertainty = (float(getattr(player, "tracking_uncertainty_px", 0) or 0) +
                       float(getattr(prior, "tracking_uncertainty_px", 0) or 0))
        identity_uncertainty = (1 - max(0, min(1, float(snapshot.player_identity_confidence)))) * 8
        threshold = max(3.0, uncertainty + identity_uncertainty, speed * duration_s * .3)
        if distance >= threshold:
            alignment = (delta[0] * direction[0] + delta[1] * direction[1]) / distance
            if alignment < .5:
                return None
            outcome, preference = "displacement_confirmed", .12
        else:
            alignment = None
            outcome, preference = "movement_blocked_or_unresponsive", -.12
        name = _VECTORS[direction]
        context = self._local_context(snapshot)
        timing = self._timing_key(direction, action)
        self.direction_effects[name] = _bounded_update(self.direction_effects.get(name, 0), preference)
        if context:
            key = f"{context}:{name}"
            self.context_direction_effects[key] = _bounded_update(self.context_direction_effects.get(key, 0), preference)
        if timing:
            self.timing_effects[timing] = _bounded_update(self.timing_effects.get(timing, 0), preference)
            if context:
                key = f"{context}:{timing}"
                self.context_timing_effects[key] = _bounded_update(self.context_timing_effects.get(key, 0), preference)
        preferences = {}
        for index, candidate in enumerate(getattr(self.explorer, "candidates", ()) or ()):
            candidate_direction = self.direction(candidate)
            if candidate_direction is None:
                continue
            candidate_name = _VECTORS[candidate_direction]
            candidate_timing = self._timing_key(candidate_direction, candidate)
            value = self.effect_value(candidate_name, candidate_timing, snapshot)
            if value:
                preferences[self.explorer._action_id(index, candidate)] = value
        setter = getattr(self.explorer, "set_effect_preferences", None)
        if callable(setter):
            setter(preferences)
        return {"candidate_id": event.get("candidate_id"), "direction": name,
            "outcome": outcome, "displacement_px": round(distance, 2),
            "alignment": round(alignment, 3) if alignment is not None else None,
            "duration_ms": self.duration_ms(action),
            "minimum_displacement_px": round(threshold, 2), "local_context": context,
            "effect_preference": self.effect_value(name, timing, snapshot),
            "timing_effect_preference": self.timing_effects.get(timing) if timing else None,
            "source_observation_id": snapshot.observation_id}

    def start_route_action(self, navigation, snapshot, observation, action,
                           candidate_id=None, *, cell_size_px=32) -> bool:
        if not isinstance(navigation, Mapping) or not isinstance(action, Mapping):
            return False
        direction = navigation.get("direction")
        if direction not in _DIRECTION_KEYS:
            return False
        action_direction = self.direction(action)
        if action_direction != {"left": (-1, 0), "right": (1, 0),
                                "up": (0, -1), "down": (0, 1)}[direction]:
            return False
        player_id = getattr(snapshot, "player_track_id", None)
        player = (getattr(snapshot, "entities", {}) or {}).get(player_id) if player_id else None
        if player is None or getattr(player, "source_observation_id", None) != getattr(snapshot, "observation_id", None):
            return False
        capture = getattr(observation, "captured_at_monotonic_s", None)
        return bool(self.route_progress.start(navigation, action,
            observation_id=str(getattr(observation, "observation_id", "")),
            episode_id=str(getattr(snapshot, "episode_id", "")),
            scene_id=getattr(snapshot, "scene_id", None),
            player_position=tuple(player.viewport_position),
            timestamp_s=float(capture if isinstance(capture, (int, float)) else snapshot.timestamp_s),
            cell_size_px=float(cell_size_px),
            candidate_id=str(candidate_id) if candidate_id is not None else None,
            require_execution_correlation=True))


def _sign(value) -> int:
    try:
        number = float(value or 0)
        return 1 if number > 0 else -1 if number < 0 else 0
    except (TypeError, ValueError):
        return 0


def _bounded_update(current: float, evidence: float) -> float:
    return max(-.25, min(.25, .7 * current + .3 * evidence))
