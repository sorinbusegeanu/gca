"""Current-observation target matching and one-step autonomous navigation."""
from __future__ import annotations

import math
from typing import Any, Mapping


_DIRECTION_KEYS = {
    (1, 0): "ArrowRight", (-1, 0): "ArrowLeft",
    (0, 1): "ArrowDown", (0, -1): "ArrowUp",
}


def locate_target(target: Mapping[str, Any] | None,
                  entities: list[Mapping[str, Any]]) -> tuple[Mapping[str, Any] | None,
                    Mapping[str, Any] | None]:
    """Return current player and matching target labels from semantic tracks."""
    if not isinstance(target, Mapping):
        return None, None
    player = next((row for row in entities if isinstance(row, Mapping) and
        row.get("semantic_role") == "player" and _point(row.get("centroid"))), None)
    wanted = " ".join(str(target.get("target_description") or "").casefold().split())
    wanted_type = str(target.get("target_type") or "").casefold()
    attributes = target.get("visual_attributes") or {}
    matches = []
    for row in entities:
        if not isinstance(row, Mapping) or not _point(row.get("centroid")) or row is player:
            continue
        if row.get("semantic_role") not in {"target", "resource", "objective", "interactable", "enemy"}:
            continue
        name = " ".join(str(row.get("entity_type") or "").casefold().split())
        role = str(row.get("semantic_role") or "").casefold()
        row_attributes = row.get("visual_attributes")
        visual = " ".join(str((row_attributes or {}).get(key) or row.get(key) or "").casefold()
            for key in ("colour", "shape", "appearance"))
        score = 0
        if wanted and wanted in name:
            score += 4
        if wanted_type and (wanted_type in name or wanted_type == role):
            score += 2
        for key, value in attributes.items():
            if isinstance(value, str) and value.casefold() in visual:
                score += 1
        if score:
            matches.append((score, float(row.get("confidence", 0.0) or 0.0), row))
    match = max(matches, key=lambda item: (item[0], item[1]))[2] if matches else None
    return player, match


def next_movement(player: Mapping[str, Any], target: Mapping[str, Any], *,
                  deadzone_px: float = 8.0,
                  allowed_keys: set[str] | None = None) -> str | None:
    """Choose one cardinal step toward the current target position."""
    p, t = _point(player.get("centroid")), _point(target.get("centroid"))
    if p is None or t is None:
        return None
    dx, dy = t[0] - p[0], t[1] - p[1]
    if math.hypot(dx, dy) <= deadzone_px:
        return None
    direction = (1 if abs(dx) >= abs(dy) and dx > 0 else
        -1 if abs(dx) >= abs(dy) else 0,
        1 if abs(dy) > abs(dx) and dy > 0 else
        -1 if abs(dy) > abs(dx) else 0)
    arrow = _DIRECTION_KEYS.get(direction)
    if allowed_keys is None or arrow in allowed_keys:
        return arrow
    wasd = {(1, 0): "d", (-1, 0): "a", (0, 1): "s", (0, -1): "w"}.get(direction)
    if wasd in allowed_keys:
        return wasd
    return None


def _point(value: Any) -> tuple[float, float] | None:
    if not isinstance(value, (tuple, list)) or len(value) != 2:
        return None
    try:
        x, y = map(float, value)
    except (TypeError, ValueError, OverflowError):
        return None
    return (x, y) if math.isfinite(x) and math.isfinite(y) else None


class TargetNavigator:
    """Preserve a target and wait for movement evidence before another step."""

    def __init__(self, *, movement_timeout_s: float = 1.5,
                 allowed_keys: set[str] | None = None):
        self.movement_timeout_s = float(movement_timeout_s)
        self.target: dict[str, Any] | None = None
        self._pending_start: tuple[float, float] | None = None
        self._pending_at_s: float | None = None
        self._pending_last_point: tuple[float, float] | None = None
        self._stable_after_move = 0
        self._pending_moved = False
        self.completed = False
        self.allowed_keys = set(allowed_keys) if allowed_keys is not None else None
        self._movement_failures = 0
        self._unreachable = False
        self._last_player_point: tuple[float, float] | None = None
        self._last_target_point: tuple[float, float] | None = None

    def set_allowed_keys(self, keys: set[str] | None) -> None:
        self.allowed_keys = set(keys) if keys is not None else None

    def set_target(self, target: Mapping[str, Any] | None) -> None:
        new = dict(target) if isinstance(target, Mapping) else None
        if new != self.target or self._unreachable:
            self.target = new
            self._pending_start = self._pending_at_s = None
            self._pending_last_point = None
            self._stable_after_move = 0
            self._pending_moved = False
            self.completed = False
            self._movement_failures = 0
            self._unreachable = False
            self._last_player_point = self._last_target_point = None

    def observe(self, entities: list[Mapping[str, Any]], *, now_s: float,
                collected: bool = False) -> dict[str, Any]:
        player, target = locate_target(self.target, entities)
        if self.target is None:
            return {"state": "idle", "action": None, "player": player, "target": None}
        if self._unreachable:
            return {"state": "target_unreachable", "action": None,
                "player": player, "target": target}
        player_point = _point(player.get("centroid")) if player is not None else None
        target_point = _point(target.get("centroid")) if target is not None else None
        reached = (player_point is not None and target_point is not None and
            math.dist(player_point, target_point) <= 32.0)
        disappeared_near_player = (target is None and player_point is not None and
            self._last_player_point is not None and self._last_target_point is not None and
            math.dist(self._last_player_point, self._last_target_point) <= 48.0 and
            math.dist(player_point, self._last_player_point) <= 24.0)
        if collected and (reached or disappeared_near_player):
            self.completed = True
            self.target = None
            self._pending_start = self._pending_at_s = None
            self._pending_last_point = None
            self._stable_after_move = 0
            self._pending_moved = False
            return {"state": "completed", "action": None, "player": player, "target": None}
        if player_point is not None:
            self._last_player_point = player_point
        if target_point is not None:
            self._last_target_point = target_point
        if player is None:
            return {"state": "player_unlocated", "action": None, "player": None, "target": target}
        if target is None:
            return {"state": "target_unlocated", "action": None, "player": player, "target": None}
        point = _point(player.get("centroid"))
        if self._pending_start is not None:
            moved = math.dist(point, self._pending_start) >= 2.0
            expired = self._pending_at_s is not None and now_s - self._pending_at_s >= self.movement_timeout_s
            if moved:
                self._pending_moved = True
                if self._pending_last_point is not None and math.dist(
                        point, self._pending_last_point) < 1.5:
                    self._stable_after_move += 1
                else:
                    self._stable_after_move = 0
            self._pending_last_point = point
            if not expired and (not self._pending_moved or self._stable_after_move < 2):
                return {"state": "waiting_for_movement", "action": None,
                    "player": player, "target": target}
            self._pending_start = self._pending_at_s = None
            self._pending_last_point = None
            movement_stable = self._stable_after_move >= 2
            self._stable_after_move = 0
            did_move = self._pending_moved
            self._pending_moved = False
            if expired and (not did_move or not movement_stable):
                self._movement_failures += 1
                self._unreachable = self._movement_failures >= 3
                return {"state": "movement_timeout", "action": None,
                    "player": player, "target": target}
        key = next_movement(player, target, allowed_keys=self.allowed_keys)
        if key is None:
            return {"state": "in_range", "action": None, "player": player, "target": target}
        self._pending_start, self._pending_at_s = point, float(now_s)
        self._pending_last_point = point
        self._stable_after_move = 0
        self._pending_moved = False
        return {"state": "move", "action": {"keys": [key], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0, "duration_ms": 100},
            "player": player, "target": target}


__all__ = ["TargetNavigator", "locate_target", "next_movement"]
