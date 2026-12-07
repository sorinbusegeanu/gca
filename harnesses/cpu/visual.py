"""Small, agent-visible visual features for closed-loop CPU gameplay."""

from __future__ import annotations

import hashlib
import time
from collections import deque
from dataclasses import dataclass, replace
from pathlib import Path

from PIL import Image, ImageChops, ImageStat

from harnesses.base import HarnessObservation
from harnesses.runtime import AssessmentSignal
from harnesses.cpu.perception import OBSERVATION_IMAGE_CACHE
from harnesses.cpu.frames import VisualAlgorithmWorker, VisualFrame


@dataclass(frozen=True, slots=True)
class VisualFeatures:
    difference: float
    motion_x: float
    motion_y: float
    changed_fraction: float
    change_distribution: tuple[float, float, float, float]
    perceptual_hash: str
    novelty: float
    scene_change: bool
    static: bool
    repetitive: bool
    source_frame_id: int | None = None
    source_capture_monotonic_s: float | None = None
    source_timestamp_uncertain: bool = False
    source_episode_id: str | None = None
    source_scene_id: str | None = None


class VisualFeatureExtractor:
    """Extract features from a small grayscale copy; retain bounded frame history."""

    def __init__(self, *, history_size: int = 8, width: int = 96, height: int = 54,
                 difference_threshold: float = 0.012, scene_change_threshold: float = 0.30):
        if history_size < 2 or width < 8 or height < 8:
            raise ValueError("history_size must be >=2 and image dimensions >=8")
        self.history_size = history_size
        self.width, self.height = width, height
        self.difference_threshold = difference_threshold
        self.scene_change_threshold = scene_change_threshold
        self._frames: deque[Image.Image] = deque(maxlen=history_size)
        self._hashes: deque[str] = deque(maxlen=history_size)

    def reset(self) -> None:
        self._frames.clear()
        self._hashes.clear()

    def _load(self, path: Path) -> Image.Image:
        return OBSERVATION_IMAGE_CACHE.prepare(path, max_size=(self.width, self.height),
                                               mode="L").image.resize(
                                                   (self.width, self.height), Image.Resampling.BILINEAR)

    @staticmethod
    def _hash(frame: Image.Image) -> str:
        # Binary average hash is stable, cheap, and sufficient for repeated-screen detection.
        small = frame.resize((8, 8), Image.Resampling.BILINEAR)
        pixels = small.tobytes()
        mean = sum(pixels) / len(pixels)
        bits = [pixel >= mean for pixel in pixels]
        return f"{int(''.join('1' if bit else '0' for bit in bits), 2):016x}"

    @staticmethod
    def _hash_distance(left: str, right: str) -> float:
        return (int(left, 16) ^ int(right, 16)).bit_count() / 64.0

    def extract(self, path: Path) -> VisualFeatures:
        return self.extract_image(self._load(path))

    def extract_image(self, image: Image.Image) -> VisualFeatures:
        frame = image.convert("L").resize((self.width, self.height), Image.Resampling.BILINEAR)
        digest = self._hash(frame)
        prior = self._frames[-1] if self._frames else None
        if prior is None:
            difference = changed = mx = my = 0.0
            distribution = (0.0, 0.0, 0.0, 0.0)
        else:
            delta = ImageChops.difference(frame, prior)
            difference = float(ImageStat.Stat(delta).mean[0]) / 255.0
            histogram = delta.histogram()
            changed = sum(histogram[16:]) / (self.width * self.height)
            midpoint_x, midpoint_y = self.width // 2, self.height // 2
            distribution = tuple(
                sum(ImageChops.difference(frame.crop(box), prior.crop(box)).histogram()[16:]) /
                max(1, (box[2] - box[0]) * (box[3] - box[1]))
                for box in ((0, 0, midpoint_x, midpoint_y), (midpoint_x, 0, self.width, midpoint_y),
                            (0, midpoint_y, midpoint_x, self.height), (midpoint_x, midpoint_y, self.width, self.height))
            )
            # Estimate translation by finding the lowest-error overlap in a 5x5 window.
            best_error, best_shift = float("inf"), (0, 0)
            for dy in range(-2, 3):
                for dx in range(-2, 3):
                    left = prior.crop((max(0, -dx), max(0, -dy),
                                       self.width - max(0, dx), self.height - max(0, dy)))
                    right = frame.crop((max(0, dx), max(0, dy),
                                        self.width - max(0, -dx), self.height - max(0, -dy)))
                    error = ImageStat.Stat(ImageChops.difference(left, right)).mean[0]
                    if error < best_error:
                        best_error, best_shift = error, (dx, dy)
            mx, my = best_shift
        distances = [self._hash_distance(digest, item) for item in self._hashes]
        novelty = min(1.0, min(distances)) if distances else 1.0
        scene_change = changed >= self.scene_change_threshold and difference >= 0.12
        same_count = sum(item == digest for item in self._hashes)
        repetitive = same_count >= max(1, self.history_size // 3)
        static = len(self._frames) >= 2 and difference <= self.difference_threshold
        self._frames.append(frame)
        self._hashes.append(digest)
        return VisualFeatures(difference, mx, my, changed, distribution, digest, novelty,
                              scene_change, static, repetitive)


class VisualPerformanceAssessor:
    """Produce assessment signals only from public screenshots."""

    def __init__(self, extractor: VisualFeatureExtractor | None = None, *, stagnation_window: int = 6):
        self.extractor = extractor or VisualFeatureExtractor()
        # The asynchronous worker and decision-thread fallback must not mutate
        # the same temporal extractor concurrently. Keep independent histories;
        # the current observation is the authoritative CPU assessment source.
        self._worker_extractor = VisualFeatureExtractor(
            history_size=self.extractor.history_size, width=self.extractor.width,
            height=self.extractor.height,
            difference_threshold=self.extractor.difference_threshold,
            scene_change_threshold=self.extractor.scene_change_threshold)
        self.stagnation_window = stagnation_window
        self._low_change: deque[bool] = deque(maxlen=stagnation_window)
        self.last_features: VisualFeatures | None = None
        self._last_worker_frame_id: tuple[str, int] | None = None
        self._last_assessed_frame: tuple[str, int] | None = None
        self._last_assessed_capture_s: float | None = None
        self._worker_enabled = False
        self._worker_episode_id: str | None = None
        self._assessment_episode_id: str | None = None
        self.worker: VisualAlgorithmWorker | None = None

    def enable_async_worker(self) -> VisualAlgorithmWorker:
        if self.worker is None or not self.worker.is_alive:
            self.worker = VisualAlgorithmWorker("visual_assessment", self._process_frame,
                                                frequency_hz=20.0, input_capacity=3)
        self._worker_enabled = True
        return self.worker

    def _process_frame(self, frame: VisualFrame) -> tuple[VisualFeatures, float]:
        if self._worker_episode_id != frame.episode_id:
            self._worker_extractor.reset()
            self._worker_episode_id = frame.episode_id
        features = self._worker_extractor.extract_image(frame.grayscale_image())
        return replace(features, source_frame_id=frame.frame_id,
            source_capture_monotonic_s=frame.captured_at_monotonic_s,
            source_timestamp_uncertain=frame.timestamp_uncertain,
            source_episode_id=frame.episode_id,
            source_scene_id=frame.source_scene_id), 1.0

    def reset(self) -> None:
        self.extractor.reset()
        self._worker_extractor.reset()
        self._low_change.clear()
        self.last_features = None
        self._last_worker_frame_id = None
        self._last_assessed_frame = None
        self._last_assessed_capture_s = None
        self._assessment_episode_id = None

    def close(self) -> None:
        if self.worker is not None:
            self.worker.close()

    async def assess(self, previous: HarnessObservation | None,
                     current: HarnessObservation) -> AssessmentSignal:
        if current.episode_id != self._assessment_episode_id:
            self.extractor.reset()
            self._worker_extractor.reset()
            self._low_change.clear()
            self._last_worker_frame_id = None
            self.last_features = None
            self._assessment_episode_id = current.episode_id
        if current.screenshot_path is None and current.visual_frame is None:
            self.last_features = None
            return AssessmentSignal(current.observation_id or str(current.step_index),
                                    current.captured_at_monotonic_s or 0.0,
                                    stagnated=None, evidence=("screenshot unavailable",), confidence=0.0)
        try:
            result = None
            if current.visual_frame is not None and self._worker_enabled:
                result = (self.worker.latest(episode_id=current.episode_id, max_age_s=.25,
                    not_after_monotonic_s=current.visual_frame.captured_at_monotonic_s)
                    if self.worker else None)
                if result is None:
                    # Never decode and compare a full gameplay frame on the
                    # decision thread while the bounded visual worker is still
                    # processing. CPU action selection continues without new
                    # visual evidence until source-grounded features are ready.
                    self.last_features = None
                    capture = current.visual_frame.captured_at_monotonic_s
                    return AssessmentSignal(current.observation_id or str(current.step_index),
                        capture, stagnated=None,
                        evidence=("visual assessment pending in background worker",),
                        confidence=0.0, source_frame_id=current.visual_frame.frame_id,
                        new_evidence=False)
            if current.visual_frame is not None and result is None:
                extraction_started = time.perf_counter()
                features = self.extractor.extract_image(current.visual_frame.grayscale_image())
                if time.perf_counter() - extraction_started > .05:
                    self.last_features = None
                    return AssessmentSignal(current.observation_id or str(current.step_index),
                        current.visual_frame.captured_at_monotonic_s, stagnated=None,
                        evidence=("visual extraction exceeded 50ms fallback budget",), confidence=0.0,
                        source_frame_id=current.visual_frame.frame_id)
                features = replace(features,
                    source_frame_id=current.visual_frame.frame_id,
                    source_capture_monotonic_s=current.visual_frame.captured_at_monotonic_s,
                    source_timestamp_uncertain=current.visual_frame.timestamp_uncertain,
                    source_episode_id=current.visual_frame.episode_id,
                    source_scene_id=current.visual_frame.source_scene_id)
            elif current.visual_frame is not None and result is not None:
                features = result.payload
                if not isinstance(features, VisualFeatures):
                    raise ValueError("visual worker returned an invalid feature payload")
            else:
                features = self.extractor.extract(current.screenshot_path)
                features = replace(features,
                    source_frame_id=None,
                    source_capture_monotonic_s=current.captured_at_monotonic_s,
                    source_timestamp_uncertain=current.capture_timestamp_uncertain,
                    source_episode_id=current.episode_id,
                    source_scene_id=getattr(current, "scene_id", None))
        except (OSError, ValueError):
            self.last_features = None
            return AssessmentSignal(current.observation_id or str(current.step_index),
                                    current.captured_at_monotonic_s or 0.0,
                                    stagnated=None,
                                    evidence=("screenshot missing or invalid; no visual evidence",),
                                    confidence=0.0)
        source_episode = features.source_episode_id or current.episode_id
        source_frame_id = features.source_frame_id
        source_capture_s = features.source_capture_monotonic_s
        source_frame_key = ((source_episode, source_frame_id)
            if source_episode is not None and source_frame_id is not None else None)
        if source_frame_key is not None and source_frame_key == self._last_assessed_frame:
            self.last_features = None
            return AssessmentSignal(
                observation_id=f"{source_frame_key[0]}:{source_frame_key[1]}",
                measured_at_monotonic_s=float(source_capture_s or 0.0),
                stagnated=None, evidence=("duplicate visual result",), confidence=0.0,
                source_frame_id=source_frame_id, new_evidence=False)
        if (source_frame_key is not None and self._last_assessed_capture_s is not None and
                source_capture_s is not None and source_capture_s <= self._last_assessed_capture_s):
            self.last_features = None
            return AssessmentSignal(current.observation_id or str(current.step_index),
                float(source_capture_s or 0.0), stagnated=None,
                evidence=("out-of-order visual frame",), confidence=0.0,
                source_frame_id=source_frame_id, new_evidence=False)
        self.last_features = features
        self._low_change.append(features.static)
        if source_frame_key is not None:
            self._last_assessed_frame = source_frame_key
            self._last_assessed_capture_s = source_capture_s
            if result is not None:
                self._last_worker_frame_id = source_frame_key
        stagnant = len(self._low_change) == self.stagnation_window and all(self._low_change)
        evidence = [f"changed_fraction={features.changed_fraction:.4f}",
                    f"change_distribution={','.join(f'{item:.3f}' for item in features.change_distribution)}",
                    f"motion={features.motion_x},{features.motion_y}",
                    f"novelty={features.novelty:.4f}"]
        if features.scene_change:
            evidence.append("scene_change")
        if features.repetitive:
            evidence.append("repetitive_screen")
        source_id = (f"{source_episode}:{source_frame_id}"
            if source_frame_id is not None
            else current.observation_id or str(current.step_index))
        measured_at = (source_capture_s if source_capture_s is not None
            else current.captured_at_monotonic_s or 0.0)
        return AssessmentSignal(
            observation_id=source_id,
            measured_at_monotonic_s=measured_at,
            visual_change=features.difference,
            stagnated=stagnant or features.repetitive,
            evidence=tuple(evidence),
            confidence=0.8 if previous is not None else 0.4,
            source_frame_id=source_frame_id,
            new_evidence=True,
        )
