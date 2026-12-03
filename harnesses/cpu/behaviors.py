"""Small reusable closed-loop behavior primitives for CPU controllers."""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Sequence
from PIL import Image, ImageChops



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
                     previous_progress_px: float = 0.0) -> FollowPathResult:
    """Steer toward a point ahead on the nearest forward path segment."""
    points = [(float(x), float(y)) for x, y in path[:config.max_waypoints]
              if math.isfinite(float(x)) and math.isfinite(float(y))]
    if player is None or not points:
        return FollowPathResult(None, None, False, "player or path is unavailable")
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
        if math.dist(player, points[-1]) <= config.completion_radius_px:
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


def extract_path_centerline(image: Image.Image, color_ranges: list[dict], *,
                           color_space: str = "RGB", horizontal: bool = True,
                           samples: int = 64, min_pixels: int = 2) -> list[tuple[float, float]]:
    """Extract an ordered centerline from a color-segmented visible corridor."""
    if samples < 2 or min_pixels < 1:
        raise ValueError("samples and min_pixels must be positive")
    source = image.convert(color_space)
    channels = source.split()
    if not color_ranges:
        raise ValueError("at least one path color range is required")
    mask = Image.new("L", source.size, 0)
    for row in color_ranges:
        low, high = tuple(row["lower"]), tuple(row["upper"])
        if len(low) != 3 or len(high) != 3 or any(not 0 <= int(v) <= 255 for v in (*low, *high)):
            raise ValueError("path color ranges require three channels in [0,255]")
        parts = []
        for index, channel in enumerate(channels):
            if index == 0 and color_space == "HSV" and int(low[index]) > int(high[index]):
                parts.append(ImageChops.lighter(
                    channel.point([255 if v >= int(low[index]) else 0 for v in range(256)]),
                    channel.point([255 if v <= int(high[index]) else 0 for v in range(256)])))
            else:
                parts.append(ImageChops.darker(
                    channel.point([255 if v >= int(low[index]) else 0 for v in range(256)]),
                    channel.point([255 if v <= int(high[index]) else 0 for v in range(256)])))
        mask = ImageChops.lighter(mask, ImageChops.darker(ImageChops.darker(parts[0], parts[1]), parts[2]))
    pixels = mask.load(); width, height = mask.size
    points = []
    for index in range(samples):
        if horizontal:
            x = round(index * (width-1) / (samples-1))
            ys = [y for y in range(height) if pixels[x, y] > 0]
            if len(ys) >= min_pixels:
                points.append((float(x), sum(ys)/len(ys)))
        else:
            y = round(index * (height-1) / (samples-1))
            xs = [x for x in range(width) if pixels[x, y] > 0]
            if len(xs) >= min_pixels:
                points.append((sum(xs)/len(xs), float(y)))
    return points
