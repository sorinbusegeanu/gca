"""Small reusable closed-loop behavior primitives for CPU controllers."""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Sequence
from PIL import Image
try:
    from .perception import color_mask, connected_components, connected_component_mask
except ImportError:  # standalone file mounted into the isolated controller runtime
    from gca_controller_perception import color_mask, connected_components, connected_component_mask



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
    progress_px: float = 0.0
    lateral_deviation_px: float = 0.0


def follow_path_step(player: tuple[float, float] | None,
                     path: Sequence[tuple[float, float]],
                     config: FollowPathConfig, *,
                     previous_progress_px: float = 0.0,
                     forward: str = "increasing") -> FollowPathResult:
    """Steer toward a point ahead on the nearest forward path segment."""
    points = [(float(x), float(y)) for x, y in path[:config.max_waypoints]
              if math.isfinite(float(x)) and math.isfinite(float(y))]
    if player is None or not points:
        return FollowPathResult(None, None, False, "player or path is unavailable")
    if forward not in {"increasing", "decreasing"}:
        return FollowPathResult(None, None, False, "path forward direction is invalid")
    if forward == "decreasing":
        points.reverse()
    if len(points) == 1:
        if math.dist(player, points[0]) <= config.completion_radius_px:
            return FollowPathResult(None, points[0], True, "path endpoint reached")
        target = points[0]
        progress, lateral = 0.0, 0.0
    else:
        lengths = [math.dist(a, b) for a, b in zip(points, points[1:])]
        starts = [0.0]
        for length in lengths:
            starts.append(starts[-1] + length)
        candidates = []
        for index, (a, b) in enumerate(zip(points, points[1:])):
            dx, dy = b[0]-a[0], b[1]-a[1]
            denom = dx*dx + dy*dy
            fraction = 0.0 if denom <= 1e-9 else max(0.0, min(1.0,
                ((player[0]-a[0])*dx + (player[1]-a[1])*dy) / denom))
            projected = (a[0]+fraction*dx, a[1]+fraction*dy)
            distance = math.dist(player, projected)
            along = starts[index] + fraction*lengths[index]
            if along + 1e-6 >= previous_progress_px:
                candidates.append((distance, along, index, fraction, projected))
        if not candidates:
            return FollowPathResult(None, None, False, "no forward path segment is applicable")
        lateral, progress, segment, fraction, projected = min(candidates, key=lambda row: (row[0], row[1]))
        progress = max(progress, previous_progress_px)
        target_distance = min(config.lookahead_px, starts[-1] - progress)
        target_along = progress + target_distance
        target = points[-1]
        for index, length in enumerate(lengths):
            if target_along <= starts[index+1] or index == len(lengths)-1:
                ratio = 0.0 if length <= 1e-9 else (target_along-starts[index])/length
                a, b = points[index], points[index+1]
                target = (a[0]+(b[0]-a[0])*ratio, a[1]+(b[1]-a[1])*ratio)
                break
        if (math.dist(player, points[-1]) <= config.completion_radius_px and
                progress >= max(0.0, starts[-1] - max(config.completion_radius_px * 2,
                                                       config.lookahead_px))):
            return FollowPathResult(None, points[-1], True, "path endpoint reached", starts[-1], lateral)
    dx, dy = target[0] - player[0], target[1] - player[1]
    directions = []
    if abs(dx) >= 4:
        directions.append(config.controls.get("right" if dx > 0 else "left"))
    if abs(dy) >= 4:
        directions.append(config.controls.get("down" if dy > 0 else "up"))
    keys = [key for key in directions if key]
    if not keys:
        return FollowPathResult(None, target, False, "no applicable movement control")
    action = ({"action": "press_keys", "keys": keys, "duration": .2} if len(keys) > 1 else
              {"action": "press_key", "key": keys[0], "duration": .2})
    return FollowPathResult(action, target, False, "steer toward forward path lookahead",
                            progress, lateral)


def _movement_toward(player, target, controls, *, away=False, duration=.2):
    if player is None or target is None:
        return None
    dx, dy = target[0]-player[0], target[1]-player[1]
    if away: dx, dy = -dx, -dy
    keys = []
    if abs(dx) > 4: keys.append(controls.get("right" if dx > 0 else "left"))
    if abs(dy) > 4: keys.append(controls.get("down" if dy > 0 else "up"))
    keys = [key for key in keys if isinstance(key, str) and key]
    if len(keys) > 1: return {"action": "press_keys", "keys": keys, "duration": duration}
    if keys: return {"action": "press_key", "key": keys[0], "duration": duration}
    return {"action": "wait", "duration": duration}


def follow_target(player, target, *, controls, duration=.2):
    """Parameterized action for approaching a fresh recognized target."""
    return _movement_toward(player, target, controls, duration=duration)


def avoid_threat(player, threat, *, controls, duration=.2):
    """Parameterized action for moving directly away from a fresh threat."""
    return _movement_toward(player, threat, controls, away=True, duration=duration)


def intercept_target(player, target, velocity, *, controls, lookahead_s=.35, duration=.2):
    """Predict a bounded target position and approach it."""
    if player is None or target is None or velocity is None:
        return None
    horizon = max(0.0, min(1.5, float(lookahead_s)))
    predicted = (target[0]+velocity[0]*horizon, target[1]+velocity[1]*horizon)
    return _movement_toward(player, predicted, controls, duration=duration)


def maintain_position(player, desired, *, controls, tolerance_px=12.0, duration=.2):
    """Correct drift from a desired point and otherwise hold position."""
    if player is None or desired is None:
        return None
    if math.dist(player, desired) <= max(0.0, float(tolerance_px)):
        return {"action": "wait", "duration": duration}
    return _movement_toward(player, desired, controls, duration=duration)


def repeat_interaction(action: dict, *, allowed_keys=(), allow_mouse=True):
    """Return a validated copy of one documented interaction action."""
    if not isinstance(action, dict) or action.get("action") not in {
            "press_key", "press_keys", "click", "click_hold"}:
        return None
    if action["action"] in {"press_key", "press_keys"}:
        keys = action.get("keys", [action.get("key")] if action.get("key") else [])
        if not keys or not set(keys).issubset(set(allowed_keys)):
            return None
    elif not allow_mouse:
        return None
    return dict(action)


def extract_path_centerline(image: Image.Image, color_ranges: list[dict], *,
                           color_space: str = "RGB", horizontal: bool = True,
                           samples: int = 64, min_pixels: int = 2,
                           player_xy: tuple[float, float] | None = None,
                           forward: str = "auto") -> list[tuple[float, float]]:
    """Extract an ordered centerline from a color-segmented visible corridor."""
    if samples < 2 or min_pixels < 1:
        raise ValueError("samples and min_pixels must be positive")
    if not color_ranges:
        raise ValueError("at least one path color range is required")
    mask = color_mask(image, color_ranges, color_space=color_space)
    width, height = mask.size
    components = connected_components(mask, min_area=min_pixels)
    if not components:
        return []
    component = min(components, key=lambda item: math.dist(item.centroid, player_xy)) if player_xy else max(components, key=lambda item: item.area)
    seed = component.seed or (round(component.centroid[0]), round(component.centroid[1]))
    component_mask = connected_component_mask(mask, seed)
    if component_mask.getbbox() is None:
        return []
    mask = component_mask
    x0,y0,x1,y1 = component.bbox
    # Restrict extraction to the connected component selected near the player;
    # disconnected parallel paths can never pull the centerline between paths.
    pixels = mask.load()
    points = []
    for index in range(samples):
        if horizontal:
            x = round(x0 + index * max(0,x1-x0-1) / (samples-1))
            ys = [y for y in range(y0,y1) if pixels[x, y] > 0]
            if len(ys) >= min_pixels:
                points.append((float(x), sum(ys)/len(ys)))
        else:
            y = round(y0 + index * max(0,y1-y0-1) / (samples-1))
            xs = [x for x in range(x0,x1) if pixels[x, y] > 0]
            if len(xs) >= min_pixels:
                points.append((sum(xs)/len(xs), float(y)))
    if forward not in {"auto", "increasing", "decreasing"}:
        raise ValueError("forward must be auto, increasing, or decreasing")
    if forward == "decreasing":
        points.reverse()
    return points
