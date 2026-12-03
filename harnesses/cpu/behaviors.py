"""Small reusable closed-loop behavior primitives for CPU controllers."""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Sequence


@dataclass(frozen=True, slots=True)
class FollowPathConfig:
    controls: dict[str, str]
    lookahead_px: float = 48.0
    completion_radius_px: float = 18.0
    max_waypoints: int = 128


@dataclass(frozen=True, slots=True)
class FollowPathResult:
    action: dict | None
    target: tuple[float, float] | None
    complete: bool
    reason: str


def follow_path_step(player: tuple[float, float] | None,
                     path: Sequence[tuple[float, float]],
                     config: FollowPathConfig) -> FollowPathResult:
    """Choose one documented directional control toward a bounded path target."""
    points = list(path[:config.max_waypoints])
    if player is None or not points:
        return FollowPathResult(None, None, False, "player or path is unavailable")
    target = points[-1]
    for point in points:
        if math.dist(player, point) > config.completion_radius_px:
            target = point
            break
    if math.dist(player, points[-1]) <= config.completion_radius_px:
        return FollowPathResult(None, points[-1], True, "path endpoint reached")
    dx, dy = target[0] - player[0], target[1] - player[1]
    directions = []
    if abs(dx) >= config.lookahead_px * .25:
        directions.append(config.controls.get("right" if dx > 0 else "left"))
    if abs(dy) >= config.lookahead_px * .25:
        directions.append(config.controls.get("down" if dy > 0 else "up"))
    keys = [key for key in directions if key]
    if not keys:
        return FollowPathResult(None, target, False, "no applicable movement control")
    return FollowPathResult({"action": "press_keys" if len(keys) > 1 else "press_key",
                             "keys": keys}, target, False, "move toward path lookahead")
