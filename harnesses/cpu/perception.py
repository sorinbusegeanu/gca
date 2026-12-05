"""Bounded screenshot preparation and reusable CPU image primitives.

All coordinates exposed by this module are mapped to the original screenshot
viewport. Evaluator state is intentionally not accepted by these interfaces.
"""
from __future__ import annotations

from collections import OrderedDict, deque
from dataclasses import dataclass
from pathlib import Path
import threading
from typing import Iterable, Literal

from PIL import Image
from PIL import ImageChops

try:  # Headless native kernels; Pillow remains the minimal-runtime fallback.
    import numpy as np
    import cv2
except ImportError:  # pragma: no cover - downstream minimal installs
    cv2 = None
    np = None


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
    confidence: float = 1.0
    seed: tuple[int, int] | None = None


class ObservationImageCache:
    """Decode each observation once and retain a bounded set of prepared frames."""

    def __init__(self, max_entries: int = 8):
        if max_entries < 1:
            raise ValueError("max_entries must be positive")
        self.max_entries = max_entries
        self._images: OrderedDict[tuple[str, int, int], Image.Image] = OrderedDict()
        self._prepared: OrderedDict[tuple[tuple[str, int, int], tuple[int, int], str], ImageRepresentation] = OrderedDict()
        self._grayscale: OrderedDict[tuple[str, int, int], Image.Image] = OrderedDict()
        self._lock = threading.RLock()
        self.max_prepared_bytes = 32 * 1024 * 1024
        self.max_grayscale_bytes = 32 * 1024 * 1024

    def clear(self) -> None:
        with self._lock:
            self._images.clear()
            self._prepared.clear()
            self._grayscale.clear()

    def load(self, path: str | Path | object) -> Image.Image:
        # In-memory real-time frames carry immutable source RGB bytes. Consume
        # them directly instead of reopening or converting an archive file.
        rgb_factory = getattr(path, "rgb_image", None)
        if callable(rgb_factory):
            return rgb_factory()
        source = Path(path).resolve()
        stat = source.stat()
        key = (str(source), stat.st_mtime_ns, stat.st_size)
        with self._lock:
            cached = self._images.get(key)
            if cached is None:
                with Image.open(source) as opened:
                    cached = opened.convert("RGB")
                self._images[key] = cached
                while len(self._images) > self.max_entries:
                    evicted, _ = self._images.popitem(last=False)
                    self._grayscale.pop(evicted, None)
                    self._prepared.clear()
            else:
                self._images.move_to_end(key)
            return cached.copy()

    def load_grayscale(self, path: str | Path | object) -> Image.Image:
        """Return a cached full-resolution luminance view for read-only analysis.

        Recognition runs several localized template comparisons on one source
        frame. Cache this source-sized conversion so each decision does not
        repeatedly convert megapixel RGB frames to grayscale. The returned
        image is shared and must be treated as immutable.
        """
        rgb_factory = getattr(path, "rgb_image", None)
        if callable(rgb_factory):
            episode = str(getattr(path, "episode_id", ""))
            frame_id = int(getattr(path, "frame_id", -1))
            timestamp = int(float(getattr(path, "captured_at_monotonic_s", 0.0)) * 1e9)
            compressed = getattr(path, "compressed_rgb", b"")
            key = (f"ram://{episode}/{frame_id}", timestamp, len(compressed))
            make_rgb = rgb_factory
        else:
            source = Path(path).resolve()
            stat = source.stat()
            key = (str(source), stat.st_mtime_ns, stat.st_size)
            make_rgb = lambda: self.load(source)
        with self._lock:
            cached = self._grayscale.get(key)
            if cached is not None:
                self._grayscale.move_to_end(key)
                return cached
            cached = make_rgb().convert("L")
            self._grayscale[key] = cached
            while (len(self._grayscale) > self.max_entries or
                   sum(image.width * image.height for image in self._grayscale.values()) >
                   self.max_grayscale_bytes):
                self._grayscale.popitem(last=False)
            return cached

    def prepare(self, path: str | Path, *, max_size: tuple[int, int],
                mode: Literal["RGB", "L", "HSV"] = "L") -> ImageRepresentation:
        source = Path(path).resolve(); stat = source.stat()
        image_key = (str(source), stat.st_mtime_ns, stat.st_size)
        key = (image_key, max_size, mode)
        with self._lock:
            cached = self._prepared.get(key)
            if cached is not None:
                self._prepared.move_to_end(key)
                return ImageRepresentation(cached.image.copy(), cached.original_size,
                                           cached.scale_x, cached.scale_y)
        image = self.load(source)
        original = image.size
        image.thumbnail(max_size, Image.Resampling.BILINEAR)
        if mode == "L":
            image = image.convert("L")
        elif mode == "HSV":
            image = image.convert("HSV")
        sx, sy = image.width / original[0], image.height / original[1]
        result = ImageRepresentation(image.copy(), original, sx, sy)
        with self._lock:
            self._prepared[key] = result
            while sum(item.image.width * item.image.height * len(item.image.getbands())
                      for item in self._prepared.values()) > self.max_prepared_bytes:
                self._prepared.popitem(last=False)
        return result

    def crop(self, path: str | Path, region: tuple[float, float, float, float]) -> Image.Image:
        image = self.load(path)
        x, y, width, height = region
        box = (max(0, int(x * image.width)), max(0, int(y * image.height)),
               min(image.width, max(1, int((x + width) * image.width))),
               min(image.height, max(1, int((y + height) * image.height))))
        return image.crop(box)


OBSERVATION_IMAGE_CACHE = ObservationImageCache()


def color_mask(image: Image.Image, ranges: Iterable[dict], *,
               color_space: Literal["RGB", "HSV"] = "RGB", tolerance: int = 0,
               deadline_s: float | None = None, progress: dict | None = None,
               rows_per_slice: int = 8) -> Image.Image | None:
    """Return a binary L mask for one or more inclusive foreground color ranges.

    Each range contains ``lower`` and ``upper`` 3-tuples in 0..255 channel
    space. HSV uses Pillow's H=0..255 representation for consistent portability.
    """
    import time
    if isinstance(tolerance, bool) or not isinstance(tolerance, int) or not 0 <= tolerance <= 255:
        raise ValueError("tolerance must be an integer in [0,255]")
    if rows_per_slice < 1:
        raise ValueError("rows_per_slice must be positive")
    parsed = []
    for item in ranges:
        lower, upper = tuple(item["lower"]), tuple(item["upper"])
        if len(lower) != 3 or len(upper) != 3 or any(
            isinstance(v, bool) or not isinstance(v, (int, float)) or
            not 0 <= int(v) <= 255 for v in (*lower, *upper)):
            raise ValueError("color ranges require three channels in [0,255]")
        parsed.append((tuple(map(int, lower)), tuple(map(int, upper))))
    if not parsed:
        raise ValueError("at least one foreground color range is required")
    signature = (image.size, color_space, tuple(parsed), tolerance, rows_per_slice)
    state = progress if progress is not None else {}
    if state.get("signature") != signature:
        state.clear()
        state.update({"signature": signature, "row": 0, "complete": False})
    if "mask_image" not in state:
        if deadline_s is not None and time.perf_counter() >= deadline_s:
            return None
        state["mask_image"] = Image.new("L", image.size, 0)

    if cv2 is not None and np is not None:
        width, height = image.size
        while int(state["row"]) < height:
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                return None
            y0 = int(state["row"])
            y1 = min(height, y0 + rows_per_slice)
            rgb = np.asarray(image.crop((0, y0, width, y1)).convert("RGB"), dtype=np.uint8)
            if color_space == "HSV":
                channels = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV).copy()
                # Discovery ranges use Pillow hue [0,255], OpenCV uses [0,179].
                channels[..., 0] = np.rint(channels[..., 0].astype(np.float32) * (255.0 / 179.0)).clip(0, 255).astype(np.uint8)
            else:
                channels = rgb
            band = np.zeros((y1-y0, width), dtype=np.uint8)
            for low, high in parsed:
                if deadline_s is not None and time.perf_counter() >= deadline_s:
                    return None
                lower = np.maximum(0, np.asarray(low, dtype=np.int16)-tolerance).astype(np.uint8)
                upper = np.minimum(255, np.asarray(high, dtype=np.int16)+tolerance).astype(np.uint8)
                if color_space == "HSV" and lower[0] > upper[0]:
                    hue = channels[..., 0]
                    selected = ((hue >= lower[0]) | (hue <= upper[0]))
                    selected &= (channels[..., 1] >= lower[1]) & (channels[..., 1] <= upper[1])
                    selected &= (channels[..., 2] >= lower[2]) & (channels[..., 2] <= upper[2])
                else:
                    if np.any(lower > upper):
                        raise ValueError("color range lower bounds must not exceed upper bounds")
                    selected = cv2.inRange(channels, lower, upper) != 0
                band[selected] = 255
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                return None
            state["mask_image"].paste(Image.frombytes("L", (width, y1-y0), band.tobytes()), (0, y0))
            state["row"] = y1
        state["complete"] = True
        return state["mask_image"]

    def make_band(source_band: Image.Image) -> Image.Image:
        source = source_band.convert(color_space)
        channels = source.split()
        result = Image.new("L", source.size, 0)
        for low, high in parsed:
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                return result
            if any(low[i] > high[i] for i in range(3)):
                if color_space != "HSV" or low[0] <= high[0] or any(low[i] > high[i] for i in (1, 2)):
                    raise ValueError("color range lower bounds must not exceed upper bounds (except wrapped HSV hue)")
            masks = []
            for channel_index in range(3):
                if deadline_s is not None and time.perf_counter() >= deadline_s:
                    return result
                channel = channels[channel_index]
                lo, hi = max(0, low[channel_index] - tolerance), min(255, high[channel_index] + tolerance)
                at_least_lut = [255 if value >= lo else 0 for value in range(256)]
                at_most_lut = [255 if value <= hi else 0 for value in range(256)]
                at_least = channel.point(at_least_lut)
                at_most = channel.point(at_most_lut)
                if color_space == "HSV" and channel_index == 0 and lo > hi:
                    masks.append(ImageChops.lighter(at_least, at_most))
                else:
                    masks.append(ImageChops.darker(at_least, at_most))
            range_mask = ImageChops.darker(ImageChops.darker(masks[0], masks[1]), masks[2])
            result = ImageChops.lighter(result, range_mask)
        return result

    width, height = image.size
    while int(state["row"]) < height:
        if deadline_s is not None and time.perf_counter() >= deadline_s:
            return None
        y0 = int(state["row"])
        y1 = min(height, y0 + rows_per_slice)
        if deadline_s is not None and time.perf_counter() >= deadline_s:
            return None
        band = make_band(image.crop((0, y0, width, y1)))
        # If a range operation exhausted the slice, retry this unfinished band
        # next time instead of publishing a partially combined range mask.
        if deadline_s is not None and time.perf_counter() >= deadline_s:
            return None
        row_bytes = band.tobytes()
        state["mask_image"].paste(Image.frombytes("L", (width, y1-y0), row_bytes), (0, y0))
        state["row"] = y1
    state["complete"] = int(state["row"]) >= height
    return state["mask_image"] if state["complete"] else None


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


def connected_components(mask: Image.Image, *, min_area: int = 1,
                         max_components: int = 256, deadline_s: float | None = None,
                         progress: dict | None = None) -> list[VisualComponent]:
    """Extract 4-connected foreground components, optionally across bounded slices.

    When ``progress`` is supplied, the first mask is copied into immutable bytes
    and all scan/flood-fill cursors are retained there. Callers must not associate
    components with tracks until ``progress['complete']`` is true.
    """
    import time
    started = time.perf_counter()
    if min_area < 1:
        raise ValueError("min_area must be positive")
    if max_components < 1:
        raise ValueError("max_components must be positive")
    width, height = mask.size
    signature = (width, height, min_area, max_components)
    deadline_reached = lambda: deadline_s is not None and time.perf_counter() >= deadline_s
    state = progress if progress is not None else {}
    if state.get("signature") != signature:
        state.clear()
        state.update({"signature": signature, "source_mask_image": mask,
            "initialization_phase": "convert", "scan_position": 0,
            "flood_queue": [], "flood_cursor": 0, "neighbor_cursor": 0,
            "current_accumulated": False, "components": [],
            "component": None, "complete": False})
    if cv2 is not None and np is not None:
        if deadline_reached():
            return list(state.get("components", ()))
        # Use the immutable first-call image when a deadline deferred native
        # extraction. A later caller may pass a newer mask, but it cannot
        # replace the source of this in-progress component pass.
        source_mask = state["source_mask_image"]
        binary = np.asarray(source_mask.convert("L"), dtype=np.uint8)
        binary = np.where(binary != 0, 255, 0).astype(np.uint8, copy=False)
        # OpenCV performs the scan and flood fill in native code. Calls cannot
        # be interrupted internally, so check the budget on both sides and
        # retain completed work if the native call crosses the slice boundary.
        count, _, stats, centroids = cv2.connectedComponentsWithStats(
            binary, connectivity=4, ltype=cv2.CV_32S)
        components = []
        for label in range(1, count):
            area = int(stats[label, cv2.CC_STAT_AREA])
            if area < min_area:
                continue
            x = int(stats[label, cv2.CC_STAT_LEFT]); y = int(stats[label, cv2.CC_STAT_TOP])
            w = int(stats[label, cv2.CC_STAT_WIDTH]); h = int(stats[label, cv2.CC_STAT_HEIGHT])
            components.append(VisualComponent(area, (x, y, x+w, y+h),
                (float(centroids[label, 0]), float(centroids[label, 1])), 1.0, (x, y)))
            if len(components) >= max_components:
                break
        state["source_mask_image"] = mask
        state["components"] = components
        state["complete"] = True
        state["native_elapsed_s"] = time.perf_counter() - started
        return list(components)
    if not state.get("complete") and ("source_mask" not in state or "visited" not in state):
        if deadline_reached():
            return list(state["components"])
        if state.get("initialization_phase") == "convert":
            source = state["source_mask_image"]
            state["source_mask_l"] = source if source.mode == "L" else source.convert("L")
            state["initialization_phase"] = "binarize"
        if deadline_s is not None and time.perf_counter() >= deadline_s:
            return list(state["components"])
        if state.get("initialization_phase") == "binarize":
            source = state["source_mask_l"]
            state["source_mask_binary"] = source.point([0] + [255] * 255)
            state["initialization_phase"] = "bytes"
        if deadline_s is not None and time.perf_counter() >= deadline_s:
            return list(state["components"])
        if state.get("initialization_phase") == "bytes":
            state["source_mask"] = bytes(state["source_mask_binary"].tobytes())
            state.pop("source_mask_l", None)
            state.pop("source_mask_binary", None)
            state["initialization_phase"] = "visited"
        if deadline_reached():
            return list(state["components"])
        if state.get("initialization_phase") == "visited":
            state["visited"] = bytearray(width * height)
            state["initialization_phase"] = "scan"
    pixels = state["source_mask"]
    seen = state["visited"]
    components = state["components"]
    while not state["complete"]:
        if deadline_reached():
            break
        pending = state["flood_queue"]
        cursor = int(state["flood_cursor"])
        if cursor >= len(pending):
            component = state.get("component")
            if component is not None:
                area, sx, sy, min_x, min_y, max_x, max_y, seed = component
                if area >= min_area:
                    components.append(VisualComponent(area,
                        (min_x, min_y, max_x + 1, max_y + 1),
                        (sx / area, sy / area), 1.0, seed))
                state["component"] = None
                state["flood_queue"] = []
                state["flood_cursor"] = 0
                state["neighbor_cursor"] = 0
                state["current_accumulated"] = False
                if len(components) >= max_components:
                    state["complete"] = True
                    break
            scan = int(state["scan_position"])
            # Masks produced by the perception pipeline are binary. ``bytes.find``
            # skips long empty spans in optimized C code, while still preserving
            # the resumable scan cursor and bounding Python work per slice.
            while scan < width * height:
                if deadline_reached():
                    state["scan_position"] = scan
                    return list(components)
                foreground = pixels.find(b"\xff", scan)
                if foreground < 0:
                    scan = width * height
                    break
                if not seen[foreground]:
                    scan = foreground
                    break
                scan = foreground + 1
            state["scan_position"] = scan
            if scan >= width * height:
                state["complete"] = True
                break
            if deadline_reached():
                break
            x, y = scan % width, scan // width
            seen[scan] = 1
            state["flood_queue"] = [scan]
            state["flood_cursor"] = 0
            state["neighbor_cursor"] = 0
            state["current_accumulated"] = False
            state["component"] = [0, 0, 0, x, y, x, y, (x, y)]
            continue
        while cursor < len(pending):
            if deadline_reached():
                state["flood_cursor"] = cursor
                return list(components)
            current = pending[cursor]
            x, y = current % width, current // width
            component = state["component"]
            if not state["current_accumulated"]:
                component[0] += 1; component[1] += x; component[2] += y
                component[3] = min(component[3], x); component[4] = min(component[4], y)
                component[5] = max(component[5], x); component[6] = max(component[6], y)
                state["current_accumulated"] = True
            neighbors = ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))
            neighbor_cursor = int(state["neighbor_cursor"])
            while neighbor_cursor < len(neighbors):
                if deadline_reached():
                    state["neighbor_cursor"] = neighbor_cursor
                    state["flood_cursor"] = cursor
                    return list(components)
                nx, ny = neighbors[neighbor_cursor]
                neighbor_cursor += 1
                state["neighbor_cursor"] = neighbor_cursor
                if 0 <= nx < width and 0 <= ny < height:
                    neighbor = ny * width + nx
                    if pixels[neighbor] and not seen[neighbor]:
                        seen[neighbor] = 1
                        pending.append(neighbor)
            cursor += 1
            state["flood_cursor"] = cursor
            state["neighbor_cursor"] = 0
            state["current_accumulated"] = False
        state["flood_cursor"] = cursor
        # The next outer iteration finalizes the component only after its queue
        # has been fully consumed.
    return list(components)


def connected_component_mask(mask: Image.Image, seed: tuple[int, int]) -> Image.Image:
    """Return the bounded 4-connected foreground region containing seed."""
    source = mask.convert("L")
    width, height = source.size
    sx, sy = int(seed[0]), int(seed[1])
    if not (0 <= sx < width and 0 <= sy < height):
        return Image.new("L", source.size, 0)
    pixels = source.tobytes()
    start = sy * width + sx
    if pixels[start] == 0:
        return Image.new("L", source.size, 0)
    selected = bytearray(width * height)
    selected[start] = 255
    queue = [start]
    while queue:
        index = queue.pop()
        x, y = index % width, index // width
        for nx, ny in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if 0 <= nx < width and 0 <= ny < height:
                neighbor = ny*width+nx
                if pixels[neighbor] and not selected[neighbor]:
                    selected[neighbor] = 255
                    queue.append(neighbor)
    return Image.frombytes("L", source.size, bytes(selected))


def foreground_occupancy(mask: Image.Image) -> float:
    values = mask.convert("L").tobytes()
    total = len(values)
    return sum(value > 0 for value in values) / total if total else 0.0


def fill_length(mask: Image.Image, *, orientation: Literal["horizontal", "vertical"] = "horizontal",
                direction: Literal["left", "right", "top", "bottom"] | None = None,
                threshold: float = 0.5) -> float:
    """Estimate contiguous foreground length along a selected edge.

    Multiple scanlines are averaged to tolerate borders and antialiasing.
    """
    direction = direction or ("left" if orientation == "horizontal" else "top")
    if (orientation not in {"horizontal", "vertical"} or direction not in {"left", "right", "top", "bottom"}
            or (orientation == "horizontal") != (direction in {"left", "right"})
            or not 0 < threshold <= 1):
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
        if direction in {"right", "bottom"}:
            run = 0
            for offset in range(length - 1, -1, -1):
                x, y = (offset, line) if orientation == "horizontal" else (line, offset)
                if pixels[x, y] / 255 >= threshold:
                    run += 1
                elif run:
                    break
        fills.append(run / max(1, length))
    return sum(fills) / len(fills)
