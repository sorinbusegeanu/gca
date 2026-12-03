"""Bounded screenshot preparation and reusable CPU image primitives.

All coordinates exposed by this module are mapped to the original screenshot
viewport. Evaluator state is intentionally not accepted by these interfaces.
"""
from __future__ import annotations

from collections import OrderedDict, deque
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Literal

from PIL import Image


@dataclass(frozen=True, slots=True)
class ImageRepresentation:
    image: Image.Image
    original_size: tuple[int, int]
    scale_x: float
    scale_y: float

    def to_original(self, x: float, y: float) -> tuple[float, float]:
        return x / self.scale_x, y / self.scale_y


@dataclass(frozen=True, slots=True)
class VisualComponent:
    area: int
    bbox: tuple[int, int, int, int]
    centroid: tuple[float, float]


class ObservationImageCache:
    """Decode each observation once and retain a bounded set of prepared frames."""

    def __init__(self, max_entries: int = 8):
        if max_entries < 1:
            raise ValueError("max_entries must be positive")
        self.max_entries = max_entries
        self._images: OrderedDict[tuple[str, int, int], Image.Image] = OrderedDict()

    def clear(self) -> None:
        self._images.clear()

    def load(self, path: str | Path) -> Image.Image:
        source = Path(path).resolve()
        stat = source.stat()
        key = (str(source), stat.st_mtime_ns, stat.st_size)
        cached = self._images.get(key)
        if cached is not None:
            self._images.move_to_end(key)
            return cached.copy()
        with Image.open(source) as opened:
            decoded = opened.convert("RGB")
        self._images[key] = decoded
        while len(self._images) > self.max_entries:
            self._images.popitem(last=False)
        return decoded.copy()

    def prepare(self, path: str | Path, *, max_size: tuple[int, int],
                mode: Literal["RGB", "L", "HSV"] = "L") -> ImageRepresentation:
        image = self.load(path)
        original = image.size
        image.thumbnail(max_size, Image.Resampling.BILINEAR)
        if mode == "L":
            image = image.convert("L")
        elif mode == "HSV":
            image = image.convert("HSV")
        sx, sy = image.width / original[0], image.height / original[1]
        return ImageRepresentation(image, original, sx, sy)

    def crop(self, path: str | Path, region: tuple[float, float, float, float]) -> Image.Image:
        image = self.load(path)
        x, y, width, height = region
        box = (max(0, int(x * image.width)), max(0, int(y * image.height)),
               min(image.width, max(1, int((x + width) * image.width))),
               min(image.height, max(1, int((y + height) * image.height))))
        return image.crop(box)


OBSERVATION_IMAGE_CACHE = ObservationImageCache()


def _range_match(pixel: tuple[int, ...], lower: tuple[int, ...], upper: tuple[int, ...],
                 tolerance: int = 0) -> bool:
    return len(pixel) >= len(lower) and all(
        lower[i] - tolerance <= pixel[i] <= upper[i] + tolerance
        for i in range(len(lower)))


def color_mask(image: Image.Image, ranges: Iterable[dict], *,
               color_space: Literal["RGB", "HSV"] = "RGB", tolerance: int = 0) -> Image.Image:
    """Return a binary L mask for one or more inclusive foreground color ranges.

    Each range contains ``lower`` and ``upper`` 3-tuples in 0..255 channel
    space. HSV uses Pillow's H=0..255 representation for consistent portability.
    """
    if tolerance < 0:
        raise ValueError("tolerance must be non-negative")
    source = image.convert(color_space)
    parsed = []
    for item in ranges:
        lower, upper = tuple(item["lower"]), tuple(item["upper"])
        if len(lower) != 3 or len(upper) != 3 or any(
                not 0 <= int(v) <= 255 for v in (*lower, *upper)):
            raise ValueError("color ranges require three channels in [0,255]")
        parsed.append((tuple(map(int, lower)), tuple(map(int, upper))))
    if not parsed:
        raise ValueError("at least one foreground color range is required")
    result = bytearray(source.width * source.height)
    pixels = source.tobytes()
    for index in range(source.width * source.height):
        offset = index * 3
        pixel = pixels[offset:offset + 3]
        if any(_range_match(pixel, low, high, tolerance) for low, high in parsed):
            result[index] = 255
    mask = Image.new("L", source.size)
    mask.putdata(result)
    return mask


def subtract_background(mask: Image.Image, background_ranges: Iterable[dict], *,
                        source: Image.Image, color_space: Literal["RGB", "HSV"] = "RGB",
                        tolerance: int = 0) -> Image.Image:
    """Remove explicitly identified background colors from a foreground mask."""
    ranges = list(background_ranges)
    if not ranges:
        return mask.copy()
    background = color_mask(source, ranges, color_space=color_space, tolerance=tolerance)
    foreground = mask.convert("L")
    return Image.frombytes("L", foreground.size, bytes(
        255 if a and not b else 0 for a, b in zip(foreground.tobytes(), background.tobytes())))


def connected_components(mask: Image.Image, *, min_area: int = 1) -> list[VisualComponent]:
    """Extract 4-connected foreground components from a binary mask."""
    if min_area < 1:
        raise ValueError("min_area must be positive")
    width, height = mask.size
    pixels = mask.convert("L").tobytes()
    seen = bytearray(width * height)
    components: list[VisualComponent] = []
    for index, value in enumerate(pixels):
        if value == 0 or seen[index]:
            continue
        seen[index] = 1
        queue = [index]
        area = sx = sy = 0
        min_x = max_x = index % width
        min_y = max_y = index // width
        while queue:
            current = queue.pop()
            x, y = current % width, current // width
            area += 1; sx += x; sy += y
            min_x = min(min_x, x); max_x = max(max_x, x)
            min_y = min(min_y, y); max_y = max(max_y, y)
            for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                if 0 <= nx < width and 0 <= ny < height:
                    neighbor = ny * width + nx
                    if pixels[neighbor] and not seen[neighbor]:
                        seen[neighbor] = 1
                        queue.append(neighbor)
        if area >= min_area:
            components.append(VisualComponent(area, (min_x, min_y, max_x + 1, max_y + 1),
                (sx / area, sy / area)))
    return components


def foreground_occupancy(mask: Image.Image) -> float:
    values = mask.convert("L").tobytes()
    total = len(values)
    return sum(value > 0 for value in values) / total if total else 0.0


def fill_length(mask: Image.Image, *, orientation: Literal["horizontal", "vertical"] = "horizontal",
                threshold: float = 0.5) -> float:
    """Estimate contiguous foreground length from the left or top edge.

    Multiple scanlines are averaged to tolerate borders and antialiasing.
    """
    if orientation not in {"horizontal", "vertical"} or not 0 < threshold <= 1:
        raise ValueError("invalid fill orientation or threshold")
    width, height = mask.size
    pixels = mask.convert("L").load()
    lines = height if orientation == "horizontal" else width
    length = width if orientation == "horizontal" else height
    samples = [max(0, min(lines - 1, round((lines - 1) * fraction))) for fraction in (.25, .5, .75)]
    fills = []
    for line in samples:
        run = 0
        for offset in range(length):
            x, y = (offset, line) if orientation == "horizontal" else (line, offset)
            if pixels[x, y] / 255 >= threshold:
                run += 1
            elif run:
                break
        fills.append(run / max(1, length))
    return sum(fills) / len(fills)
