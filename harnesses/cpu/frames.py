"""Bounded immutable visual frames and preprocessing workers for real-time input."""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from io import BytesIO
import queue
import logging
import threading
import time
from typing import Callable, Generic, TypeVar

from PIL import Image

logger = logging.getLogger(__name__)


STANDARD_SIZE = (160, 120)


@dataclass(frozen=True, slots=True)
class CapturedFrame:
    frame_id: int
    episode_id: str
    captured_at_monotonic_s: float
    received_at_monotonic_s: float
    compressed_rgb: bytes
    source_format: str = "jpeg"
    source: str = "cdp_screencast"
    cdp_timestamp: float | None = None
    timestamp_uncertainty_s: float | None = None
    source_scene_id: str | None = None
    source_lifecycle_state: str | None = None


@dataclass(frozen=True, slots=True)
class VisualFrame:
    """Immutable source and standard grayscale pixels with viewport transform."""
    frame_id: int
    episode_id: str
    captured_at_monotonic_s: float
    received_at_monotonic_s: float
    compressed_rgb: bytes
    rgb_pixels: bytes
    grayscale_160x120: bytes
    original_size: tuple[int, int]
    active_box: tuple[int, int, int, int]
    timestamp_uncertain: bool = False
    source_format: str = "jpeg"
    source: str = "cdp_screencast"
    cdp_timestamp: float | None = None
    timestamp_uncertainty_s: float | None = None
    source_scene_id: str | None = None
    source_lifecycle_state: str | None = None
    preprocessed_at_monotonic_s: float | None = None

    @property
    def grayscale_size(self) -> tuple[int, int]:
        return STANDARD_SIZE

    def grayscale_image(self) -> Image.Image:
        return Image.frombytes("L", STANDARD_SIZE, self.grayscale_160x120)

    def rgb_image(self) -> Image.Image:
        return Image.frombytes("RGB", self.original_size, self.rgb_pixels)

    def normalized_to_viewport(self, x: float, y: float) -> tuple[float, float]:
        """Map normalized coordinates in the padded 160x120 image to viewport pixels."""
        left, top, right, bottom = self.active_box
        px = min(max(x * STANDARD_SIZE[0], left), right)
        py = min(max(y * STANDARD_SIZE[1], top), bottom)
        ox, oy = self.original_size
        return ((px - left) * ox / max(1, right - left),
                (py - top) * oy / max(1, bottom - top))


def preprocess_frame(frame: CapturedFrame, *, timestamp_uncertain: bool = False) -> VisualFrame:
    """Decode once; preserve aspect ratio and pad the standard grayscale view."""
    with Image.open(BytesIO(frame.compressed_rgb)) as opened:
        rgb = opened.convert("RGB")
        rgb.load()
    original_size = rgb.size
    width, height = original_size
    scale = min(STANDARD_SIZE[0] / width, STANDARD_SIZE[1] / height)
    out_w = max(1, min(STANDARD_SIZE[0], round(width * scale)))
    out_h = max(1, min(STANDARD_SIZE[1], round(height * scale)))
    left = (STANDARD_SIZE[0] - out_w) // 2
    top = (STANDARD_SIZE[1] - out_h) // 2
    gray = rgb.resize((out_w, out_h), Image.Resampling.BILINEAR).convert("L")
    canvas = Image.new("L", STANDARD_SIZE, 0)
    canvas.paste(gray, (left, top))
    return VisualFrame(frame.frame_id, frame.episode_id,
        frame.captured_at_monotonic_s, frame.received_at_monotonic_s,
        bytes(frame.compressed_rgb), rgb.tobytes(), canvas.tobytes(), original_size,
        (left, top, left + out_w, top + out_h), timestamp_uncertain,
        frame.source_format, frame.source, frame.cdp_timestamp,
        frame.timestamp_uncertainty_s, frame.source_scene_id,
        frame.source_lifecycle_state, time.monotonic())


T = TypeVar("T")


class LatestQueue(Generic[T]):
    """Thread-safe bounded latest-value queue; overflow replaces the oldest item."""
    def __init__(self, capacity: int):
        if capacity < 1:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self._items: deque[T] = deque()
        self._lock = threading.Lock()
        self.dropped = 0

    def publish(self, item: T) -> None:
        with self._lock:
            if len(self._items) >= self.capacity:
                self._items.popleft()
                self.dropped += 1
            self._items.append(item)

    def latest(self) -> T | None:
        with self._lock:
            return self._items[-1] if self._items else None

    def find(self, predicate: Callable[[T], bool]) -> T | None:
        with self._lock:
            return next((item for item in reversed(self._items) if predicate(item)), None)

    def snapshot(self) -> tuple[T, ...]:
        with self._lock:
            return tuple(self._items)

    def drain(self) -> tuple[T, ...]:
        with self._lock:
            result = tuple(self._items)
            self._items.clear()
            return result

    @property
    def occupancy(self) -> int:
        with self._lock:
            return len(self._items)


class FramePreprocessor:
    """Resident decode worker with two-frame input and output retention."""
    def __init__(self, *, frequency_hz: float = 20.0):
        if frequency_hz <= 0:
            raise ValueError("frequency_hz must be positive")
        self.frequency_hz = frequency_hz
        self.input: queue.Queue[tuple[CapturedFrame, bool] | None] = queue.Queue(maxsize=2)
        self.output: LatestQueue[VisualFrame] = LatestQueue(2)
        self.dropped_input = 0
        self.last_error: str | None = None
        self.processing_s: deque[float] = deque(maxlen=256)
        self.completed_at_monotonic_s: deque[float] = deque(maxlen=256)
        self.processed_count = 0
        self._lock = threading.Lock()
        self.episode_id = "unassigned"
        self._subscribers: list[VisualAlgorithmWorker] = []
        self._thread = threading.Thread(target=self._run, name="gca-frame-preprocessor", daemon=True)
        self._thread.start()

    def subscribe(self, worker: "VisualAlgorithmWorker") -> None:
        self._subscribers.append(worker)

    def performance_snapshot(self) -> dict[str, object]:
        with self._lock:
            stamps = tuple(self.completed_at_monotonic_s)
            count = self.processed_count
            latency = self.processing_s[-1] if self.processing_s else None
            dropped = self.dropped_input
        dropped_output = self.output.dropped
        throughput = ((len(stamps) - 1) / (stamps[-1] - stamps[0])
                      if len(stamps) > 1 and stamps[-1] > stamps[0] else None)
        return {"processed_frames": count, "throughput_hz": throughput,
            "last_latency_s": latency, "dropped_frames": dropped,
            "dropped_input_frames": dropped, "replaced_output_frames": dropped_output,
            "queue_occupancy": self.input.qsize()}

    def submit(self, frame: CapturedFrame, *, timestamp_uncertain: bool = False) -> None:
        try:
            self.input.put_nowait((frame, timestamp_uncertain))
        except queue.Full:
            try:
                self.input.get_nowait()
                self.dropped_input += 1
            except queue.Empty:
                pass
            try:
                self.input.put_nowait((frame, timestamp_uncertain))
            except queue.Full:
                self.dropped_input += 1

    def latest(self, *, episode_id: str | None = None, max_age_s: float = .25) -> VisualFrame | None:
        candidates = [item for item in self.output.snapshot()
                      if episode_id is None or item.episode_id == episode_id]
        frame = max(candidates, key=lambda item: item.captured_at_monotonic_s, default=None)
        if frame is None or (episode_id is not None and frame.episode_id != episode_id):
            return None
        if time.monotonic() - frame.captured_at_monotonic_s > max_age_s:
            return None
        return frame

    def find(self, frame_id: int, *, episode_id: str) -> VisualFrame | None:
        return self.output.find(lambda frame: frame.frame_id == frame_id and
                                frame.episode_id == episode_id)

    def reset_episode(self, episode_id: str) -> None:
        # Old work is harmless but is discarded before publication by generation.
        self.episode_id = episode_id
        self.output.drain()
        while True:
            try:
                self.input.get_nowait()
            except queue.Empty:
                break
        for subscriber in tuple(self._subscribers):
            subscriber.reset_episode(episode_id)
        with self._lock:
            self.completed_at_monotonic_s.clear()
            self.processing_s.clear()
            self.processed_count = 0

    def _run(self) -> None:
        while True:
            item = self.input.get()
            if item is None:
                return
            packet, uncertain = item
            started = time.perf_counter()
            try:
                result = preprocess_frame(packet, timestamp_uncertain=uncertain)
                if getattr(self, "episode_id", packet.episode_id) == packet.episode_id:
                    self.output.publish(result)
                    for subscriber in tuple(self._subscribers):
                        subscriber.publish(result)
                    with self._lock:
                        self.processed_count += 1
                        self.completed_at_monotonic_s.append(time.monotonic())
                else:
                    self.last_error = f"episode mismatch: worker={self.episode_id} frame={packet.episode_id}"
            except (OSError, ValueError) as exc:
                self.last_error = f"{type(exc).__name__}: {exc}"
                continue
            finally:
                self.processing_s.append(time.perf_counter() - started)

    def close(self, timeout_s: float = 1.0) -> None:
        if not self._thread.is_alive():
            return
        try:
            self.input.put_nowait(None)
        except queue.Full:
            try:
                self.input.get_nowait()
            except queue.Empty:
                pass
            self.input.put_nowait(None)
        self._thread.join(timeout_s)


@dataclass(frozen=True, slots=True)
class VisualProcessingResult:
    producer_id: str
    episode_id: str
    frame_id: int
    captured_at_monotonic_s: float
    created_at_monotonic_s: float
    confidence: float
    payload: object
    latency_s: float


class VisualAlgorithmWorker:
    """Independent bounded latest-frame worker for a CPU visual primitive."""
    def __init__(self, producer_id: str, process: Callable[[VisualFrame], tuple[object, float]],
                 *, frequency_hz: float = 20.0, input_capacity: int = 5):
        if frequency_hz <= 0 or input_capacity < 1:
            raise ValueError("worker frequency and queue capacity must be positive")
        self.producer_id, self.process = producer_id, process
        self.frequency_hz, self.input_capacity = frequency_hz, input_capacity
        self._input: queue.Queue[VisualFrame] = queue.Queue(input_capacity)
        self.output: LatestQueue[VisualProcessingResult] = LatestQueue(5)
        self.dropped = 0
        self._last_processed_at = 0.0
        self.processed_count = 0
        self.processing_s: deque[float] = deque(maxlen=256)
        self.completed_at_monotonic_s: deque[float] = deque(maxlen=256)
        self._stats_lock = threading.Lock()
        self.error_count = 0
        self.consecutive_errors = 0
        self.episode_id = "unassigned"
        self._thread = threading.Thread(target=self._run,
            name=f"gca-visual-{producer_id}", daemon=True)
        self._thread.start()

    def publish(self, frame: VisualFrame) -> None:
        self.episode_id = frame.episode_id
        try:
            self._input.put_nowait(frame)
        except queue.Full:
            try:
                self._input.get_nowait()
                self.dropped += 1
            except queue.Empty:
                pass
            try:
                self._input.put_nowait(frame)
            except queue.Full:
                self.dropped += 1

    @property
    def is_alive(self) -> bool:
        return self._thread.is_alive()

    def latest(self, *, episode_id: str | None = None, max_age_s: float = .5,
               not_after_monotonic_s: float | None = None) -> VisualProcessingResult | None:
        now = time.monotonic()
        candidates = [result for result in self.output.snapshot()
            if (episode_id is None or result.episode_id == episode_id) and
            now - result.captured_at_monotonic_s <= max_age_s and
            (not_after_monotonic_s is None or
             result.captured_at_monotonic_s <= not_after_monotonic_s + .001)]
        return max(candidates, key=lambda result: result.captured_at_monotonic_s, default=None)

    def performance_snapshot(self) -> dict[str, object]:
        with self._stats_lock:
            stamps = tuple(self.completed_at_monotonic_s)
            count = self.processed_count
            latency = self.processing_s[-1] if self.processing_s else None
            dropped = self.dropped
        throughput = ((len(stamps) - 1) / (stamps[-1] - stamps[0])
                      if len(stamps) > 1 and stamps[-1] > stamps[0] else None)
        return {"processed_frames": count, "throughput_hz": throughput,
            "last_latency_s": latency, "dropped_frames": dropped,
            "queue_occupancy": self._input.qsize()}

    def reset_episode(self, episode_id: str) -> None:
        self.episode_id = episode_id
        while True:
            try:
                self._input.get_nowait()
            except queue.Empty:
                break
        self.output.drain()
        with self._stats_lock:
            self.completed_at_monotonic_s.clear()
            self.processing_s.clear()
            self.processed_count = 0

    def _run(self) -> None:
        while True:
            frame = self._input.get()
            if frame is None:
                return
            interval = 1.0 / self.frequency_hz
            delay = interval - (time.monotonic() - self._last_processed_at)
            if self._last_processed_at and delay > 0:
                time.sleep(delay)
            started = time.perf_counter()
            try:
                payload, confidence = self.process(frame)
                created = time.monotonic()
                if frame.episode_id == self.episode_id:
                    self.output.publish(VisualProcessingResult(self.producer_id,
                        frame.episode_id, frame.frame_id, frame.captured_at_monotonic_s,
                        created, max(0.0, min(1.0, float(confidence))), payload,
                        time.perf_counter() - started))
                    with self._stats_lock:
                        self.processed_count += 1
                        self.processing_s.append(time.perf_counter() - started)
                        self.completed_at_monotonic_s.append(time.monotonic())
            except Exception:
                self.error_count += 1
                self.consecutive_errors += 1
                logger.exception("visual worker %s failed on frame %s/%s (failure %d)",
                    self.producer_id, frame.episode_id, frame.frame_id, self.consecutive_errors)
                # Keep the worker available to healthy later frames while
                # bounding the retry rate for a consistently failing primitive.
                if self.consecutive_errors >= 3:
                    time.sleep(min(.5, .05 * (2 ** min(4, self.consecutive_errors - 3))))
            else:
                self.consecutive_errors = 0
            finally:
                self._last_processed_at = time.monotonic()

    def close(self, timeout_s: float = 1.0) -> None:
        if not self._thread.is_alive():
            return
        try:
            self._input.put_nowait(None)  # type: ignore[arg-type]
        except queue.Full:
            try:
                self._input.get_nowait()
            except queue.Empty:
                pass
            self._input.put_nowait(None)  # type: ignore[arg-type]
        self._thread.join(timeout_s)


def analyze_color(frame: VisualFrame) -> tuple[dict[str, object], float]:
    """Coarse independent RGB color summary for visual subscribers."""
    image = frame.rgb_image().resize((min(80, frame.original_size[0]),
                                     min(60, frame.original_size[1])),
                                    Image.Resampling.BILINEAR)
    quantized = image.quantize(colors=8)
    colors = quantized.getcolors(maxcolors=80 * 60) or []
    palette = quantized.getpalette() or []
    colors.sort(reverse=True)
    dominant = []
    total = max(1, image.width * image.height)
    for count, index in colors[:5]:
        offset = index * 3
        dominant.append({"rgb": palette[offset:offset + 3], "fraction": count / total})
    confidence = dominant[0]["fraction"] if dominant else 0.0
    return {"dominant_colors": dominant}, float(confidence)


