"""Episode-local colour components and short-range track association."""
from dataclasses import dataclass, replace
from collections import deque
from itertools import count
from math import dist, exp, floor, hypot, pi, sqrt
from time import monotonic, perf_counter

import cv2
import numpy as np
from scipy.spatial import cKDTree

HUES = {
    "red": ((0, 9), (171, 179)), "orange": ((10, 23),),
    "yellow": ((24, 36),), "green": ((37, 86),), "cyan": ((87, 101),),
    "blue": ((102, 128),), "purple": ((129, 151),), "pink": ((152, 170),),
    "brown": ((4, 23),),
}
COLOURS = (*HUES, "white", "gray", "black")
SHAPES = ("round", "rectangular", "elongated")
SIZES = ("tiny", "small", "medium", "large")
SIZE_DIMENSION_RANGES = {
    "tiny": (0.0, .04), "small": (.025, .13),
    "medium": (.07, .30), "large": (.20, .80),
}
MAX_APPEARANCE_DESCRIPTORS = 12
MAX_APPEARANCE_EXAMPLES = 4
MIN_SHAPE_COMPATIBILITY = {"round": .28, "rectangular": .65, "elongated": .58}
MIN_TEMPLATE_VARIANCE = 4.0
MIN_COMPONENT_AREA_PX = 18
MIN_COMPONENT_AREA_FRACTION = .000008


@dataclass(frozen=True)
class Object:
    id: int
    point: tuple[float, float]
    size: float
    confidence: float
    displacement: tuple[float, float] | None
    velocity: tuple[float, float] = (0.0, 0.0)
    age: int = 1
    last_observed_at: float | None = None
    position_uncertainty: float = 0.0
    velocity_uncertainty: float = 0.0
    state_covariance: tuple[float, ...] = ()
    process_noise: float = 25.0
    filtered_point: tuple[float, float] | None = None
    bbox: tuple[int, int, int, int] | None = None
    appearance_similarity: float | None = None
    object_type: str | None = None
    gameplay_role: str | None = None
    semantic_behaviour: str | None = None
    semantic_priority: float | None = None
    semantic_action: str | None = None
    detector_provenance: tuple | None = None
    appearance_signature: tuple[float, ...] | None = None
    displacement_start_at: float | None = None
    displacement_end_at: float | None = None
    component_id: int | None = None
    observation_id: str | None = None
    source_observation_id: str | None = None
    detected_at: float | None = None
    reused_unchanged: bool = False

    def predicted_point(self, seconds):
        seconds = max(0.0, float(seconds))
        anchor = self.filtered_point or self.point
        return tuple(value + speed * seconds for value, speed in
                     zip(anchor, self.velocity))

    def forecast_uncertainty(self, seconds):
        """Return position sigma growth from covariance propagation to `seconds`."""
        dt = max(0.0, float(seconds))
        if len(self.state_covariance) == 6:
            px, py, vx, vy, cross_x, cross_y = self.state_covariance
        else:
            px = py = self.position_uncertainty ** 2
            vx = vy = self.velocity_uncertainty ** 2
            cross_x = cross_y = 0.0
        process = max(0.0, self.process_noise) * dt ** 4 / 4.0
        future_x = max(0.0, px + 2 * dt * cross_x + dt ** 2 * vx + process)
        future_y = max(0.0, py + 2 * dt * cross_y + dt ** 2 * vy + process)
        future_sigma = sqrt((future_x + future_y) / 2.0)
        current_sigma = self.position_uncertainty or sqrt(max(0.0, (px + py) / 2.0))
        return max(0.0, future_sigma - current_sigma)


@dataclass
class _TrackState:
    identifier: int
    state: np.ndarray
    covariance: np.ndarray
    timestamp: float
    last_observed_at: float
    last_observed_point: tuple[float, float]
    size: float
    confidence: float
    bbox: tuple[int, int, int, int] = (0, 0, 0, 0)
    age: int = 1
    missed: int = 0

    def predict(self, timestamp):
        dt = max(0.0, float(timestamp) - self.timestamp)
        if dt:
            previous_position = tuple(float(value) for value in self.state[:2, 0])
            transition = np.array(((1, 0, dt, 0), (0, 1, 0, dt),
                                   (0, 0, 1, 0), (0, 0, 0, 1)), dtype=float)
            q = 25.0
            block = np.array(((dt ** 4 / 4, dt ** 3 / 2),
                              (dt ** 3 / 2, dt ** 2)), dtype=float) * q
            noise = np.zeros((4, 4), dtype=float)
            noise[np.ix_((0, 2), (0, 2))] = block
            noise[np.ix_((1, 3), (1, 3))] = block
            self.state = transition @ self.state
            self.covariance = transition @ self.covariance @ transition.T + noise
            self.timestamp = float(timestamp)
            dx = float(self.state[0, 0]) - previous_position[0]
            dy = float(self.state[1, 0]) - previous_position[1]
            x, y, width, height = self.bbox
            self.bbox = (int(round(x + dx)), int(round(y + dy)), width, height)
        return tuple(float(value) for value in self.state[:2, 0])

    def update(self, point, size, confidence, timestamp, bbox=None):
        measurement = np.asarray(point, dtype=float).reshape(2, 1)
        observation = np.array(((1, 0, 0, 0), (0, 1, 0, 0)), dtype=float)
        noise = np.eye(2, dtype=float) * 9.0
        innovation = measurement - observation @ self.state
        innovation_covariance = observation @ self.covariance @ observation.T + noise
        gain = self.covariance @ observation.T @ np.linalg.inv(innovation_covariance)
        self.state = self.state + gain @ innovation
        residual = np.eye(4) - gain @ observation
        self.covariance = (residual @ self.covariance @ residual.T +
                           gain @ noise @ gain.T)
        self.covariance = (self.covariance + self.covariance.T) * .5
        self.last_observed_point = tuple(map(float, point))
        self.last_observed_at = float(timestamp)
        self.timestamp = float(timestamp)
        self.size = float(size)
        self.confidence = float(confidence)
        if bbox is not None:
            self.bbox = tuple(int(value) for value in bbox)
        self.age += 1
        self.missed = 0

    def as_object(self, displacement=None, measured_point=None,
                  appearance_similarity=None, displacement_start_at=None,
                  displacement_end_at=None):
        position_sigma = sqrt(max(0.0, float(np.trace(self.covariance[:2, :2]) / 2)))
        velocity_sigma = sqrt(max(0.0, float(np.trace(self.covariance[2:, 2:]) / 2)))
        confidence = self.confidence * exp(-position_sigma / max(18.0, self.size * 1.5))
        point = (tuple(float(value) for value in self.state[:2, 0])
            if measured_point is None else tuple(map(float, measured_point)))
        return Object(self.identifier, point, self.size,
            max(.05, min(.99, confidence)), displacement,
            tuple(float(value) for value in self.state[2:, 0]), self.age,
            self.last_observed_at, position_sigma, velocity_sigma,
            (float(self.covariance[0, 0]), float(self.covariance[1, 1]),
             float(self.covariance[2, 2]), float(self.covariance[3, 3]),
             float(self.covariance[0, 2]), float(self.covariance[1, 3])),
            filtered_point=tuple(float(value) for value in self.state[:2, 0]),
            bbox=self.bbox, appearance_similarity=appearance_similarity,
            displacement_start_at=displacement_start_at,
            displacement_end_at=displacement_end_at)


class Detector:
    def __init__(self):
        self.tracks = {}
        self.dormant = {}
        self.ids = count(1)
        self._states = {}
        self._last_timestamp = None
        # Time is the reacquisition bound. An observation-count cutoff is too
        # short for animated or briefly occluded sprites at variable FPS.
        self.max_missed_observations = 2
        self.max_dormant_seconds = 2.5
        self.appearance_templates = {}
        self.track_appearance_templates = {}
        self._last_identifier = 0
        self.component_ids = count(1_000_000_001)
        self.component_memory = {}
        self._component_identity_by_track = {}
        self._last_component_identifier = 1_000_000_000
        self._component_ids_by_frame_bbox = {}
        self._component_frame_token = None
        self._shared_working_frame_token = None
        self._shared_working_frame = None
        self._shared_working_hsv = None
        self.incremental_detection_enabled = True
        self.incremental_full_reconcile_interval = 20
        self._incremental_frame = None
        self._incremental_frame_observation = None
        self._incremental_frame_context = None
        self._incremental_frame_sequence = 0
        self._incremental_candidates = {}

    def __deepcopy__(self, memo):
        """Copy episode-local tracker state while rebuilding its ID counter."""
        import copy
        clone = type(self)()
        memo[id(self)] = clone
        for name in ("tracks", "dormant", "_states", "_last_timestamp",
                     "max_missed_observations", "max_dormant_seconds",
                     "appearance_templates", "track_appearance_templates",
                     "_last_identifier", "component_memory",
                     "_component_identity_by_track",
                     "_last_component_identifier", "_component_ids_by_frame_bbox",
                     "_component_frame_token",
                     "_shared_working_frame_token", "_shared_working_frame",
                     "_shared_working_hsv",
                     "incremental_detection_enabled",
                     "incremental_full_reconcile_interval",
                     "_incremental_frame", "_incremental_frame_observation",
                     "_incremental_frame_context", "_incremental_frame_sequence",
                     "_incremental_candidates"):
            setattr(clone, name, copy.deepcopy(getattr(self, name), memo))
        clone.ids = count(clone._last_identifier + 1)
        clone.component_ids = count(clone._last_component_identifier + 1)
        return clone

    def _component_id_for(self, descriptor, track_id, bbox):
        """Return the stable physical ID associated by detector tracking."""
        descriptor = tuple(descriptor)
        track_key = (descriptor, int(track_id))
        component_id = self._component_identity_by_track.get(track_key)
        frame_key = (descriptor[0], tuple(int(value) for value in bbox))
        frame_component_id = self._component_ids_by_frame_bbox.get(frame_key)
        if component_id is None:
            component_id = frame_component_id
            if component_id is None:
                component_id = next(self.component_ids)
                self._last_component_identifier = component_id
            self._component_identity_by_track[track_key] = component_id
        self._component_ids_by_frame_bbox[frame_key] = component_id
        return component_id

    def observe_components(self, bgr, *, hsv=None, now=None, observation_id=None,
            colours=COLOURS, operation_timings_ms=None, component_cache=None,
            template_mask_cache=None, appearance_cache=None,
            template_gray_cache=None, pipeline_profile=None, profile_stage="p04",
            max_width=640):
        """Return incremental component views from the shared detector collection."""
        if now is None:
            now = monotonic()
        source_height, source_width = bgr.shape[:2]
        scale = (min(1.0, float(max_width) / source_width)
            if max_width is not None and source_width > max_width else 1.0)
        if scale < 1.0:
            working_token = (id(bgr), float(now), int(max_width))
            if working_token == self._shared_working_frame_token:
                working, hsv = (self._shared_working_frame,
                    self._shared_working_hsv)
            else:
                working_width = max(1, int(round(source_width * scale)))
                working_height = max(1, int(round(source_height * scale)))
                working = cv2.resize(bgr, (working_width, working_height),
                    interpolation=cv2.INTER_AREA)
                hsv = cv2.cvtColor(working, cv2.COLOR_BGR2HSV)
                self._shared_working_frame_token = working_token
                self._shared_working_frame = working
                self._shared_working_hsv = hsv
        else:
            working = bgr
            if hsv is None:
                hsv = cv2.cvtColor(working, cv2.COLOR_BGR2HSV)
        component_cache = {} if component_cache is None else component_cache
        template_mask_cache = ({} if template_mask_cache is None else
            template_mask_cache)
        appearance_cache = {} if appearance_cache is None else appearance_cache
        template_gray_cache = {} if template_gray_cache is None else template_gray_cache
        observed = []
        profile_rows = (pipeline_profile.setdefault("shared_component_calls", [])
            if pipeline_profile is not None else None)
        for colour in dict.fromkeys(colours):
            rows = self.detect(working, (colour, None, None), hsv=hsv, now=now,
                observation_id=observation_id, incremental=True,
                minimum_component_area_px=max(1, int(
                    MIN_COMPONENT_AREA_PX * scale * scale + .999999)),
                operation_timings_ms=operation_timings_ms,
                component_cache=component_cache,
                template_mask_cache=template_mask_cache,
                appearance_cache=appearance_cache,
                template_gray_cache=template_gray_cache,
                include_appearance_signature=False,
                pipeline_profile=pipeline_profile, profile_stage=profile_stage)
            if scale < 1.0:
                for item in rows:
                    bbox = (tuple(int(round(value / scale)) for value in item.bbox)
                        if item.bbox is not None else None)
                    if bbox is not None:
                        self._component_ids_by_frame_bbox[(colour, bbox)] = \
                            self._component_id_for((colour, None, None), item.id,
                                item.bbox)
                        record = self.component_memory.get(item.component_id)
                        if record is not None:
                            record["bbox"] = bbox
                    observed.append(replace(item,
                        point=tuple(float(value / scale) for value in item.point),
                        size=float(item.size / scale),
                        displacement=(tuple(float(value / scale)
                            for value in item.displacement)
                            if item.displacement is not None else None),
                        velocity=tuple(float(value / scale) for value in item.velocity),
                        filtered_point=(tuple(float(value / scale)
                            for value in item.filtered_point)
                            if item.filtered_point is not None else None),
                        bbox=bbox,
                        position_uncertainty=float(item.position_uncertainty / scale),
                        velocity_uncertainty=float(item.velocity_uncertainty / scale),
                        state_covariance=(tuple(float(value / (scale * scale))
                            for value in item.state_covariance)
                            if item.state_covariance else ())))
            else:
                observed.extend(rows)
            if profile_rows is not None:
                profile_rows.append({"colour": colour, "candidate_count": len(rows)})
        return tuple(sorted(observed, key=lambda item: (
            item.bbox[1] if item.bbox else item.point[1],
            item.bbox[0] if item.bbox else item.point[0],
            item.component_id or 0)))

    @staticmethod
    def _boxes_intersect(first, second):
        return (first[0] < second[0] + second[2] and
            second[0] < first[0] + first[2] and
            first[1] < second[1] + second[3] and
            second[1] < first[1] + first[3])

    @staticmethod
    def _merge_region_boxes(boxes):
        merged = []
        for box in sorted(boxes, key=lambda item: (item[1], item[0], item[3], item[2])):
            current = list(box)
            changed = True
            while changed:
                changed = False
                retained = []
                for previous in merged:
                    if Detector._boxes_intersect(current, previous):
                        x1, y1 = min(current[0], previous[0]), min(current[1], previous[1])
                        x2 = max(current[0] + current[2], previous[0] + previous[2])
                        y2 = max(current[1] + current[3], previous[1] + previous[3])
                        current = [x1, y1, x2 - x1, y2 - y1]
                        changed = True
                    else:
                        retained.append(previous)
                merged = retained
            merged.append(tuple(current))
        return tuple(merged)

    def _prepare_incremental_frame(self, bgr, now, observation_id=None):
        context = self._incremental_frame_context
        observation_token = (float(now), str(observation_id)
            if observation_id is not None else None)
        same_frame = (context is not None and
            context.get("observation_token") == observation_token and
            self._incremental_frame is not None and
            self._incremental_frame.shape == bgr.shape and
            np.array_equal(self._incremental_frame, bgr))
        if same_frame:
            return context
        previous = self._incremental_frame
        previous_observation = self._incremental_frame_observation
        self._incremental_frame_sequence += 1
        height, width = bgr.shape[:2]
        full_frame = (not self.incremental_detection_enabled or previous is None or
            previous.shape != bgr.shape or
            self._incremental_frame_sequence % max(1,
                self.incremental_full_reconcile_interval) == 0)
        reason = ("disabled" if not self.incremental_detection_enabled else
            "initial_or_resize" if previous is None or previous.shape != bgr.shape else
            "periodic_reconcile" if self._incremental_frame_sequence % max(1,
                self.incremental_full_reconcile_interval) == 0 else None)
        regions = ()
        changed_fraction = 1.0 if full_frame else 0.0
        if not full_frame:
            difference = cv2.absdiff(previous, bgr)
            changed = np.any(difference > 12, axis=2).astype(np.uint8)
            changed = cv2.dilate(changed, np.ones((3, 3), np.uint8), iterations=1)
            changed_fraction = float(np.count_nonzero(changed)) / max(1, width * height)
            if changed_fraction > .35:
                full_frame, reason = True, "large_frame_delta"
            elif np.any(changed):
                count_labels, _labels, stats, _centres = cv2.connectedComponentsWithStats(changed)
                margin = 12
                boxes = []
                for index in range(1, count_labels):
                    x, y, box_width, box_height, area = map(int, stats[index])
                    if area < 2:
                        continue
                    left, top = max(0, x - margin), max(0, y - margin)
                    right = min(width, x + box_width + margin)
                    bottom = min(height, y + box_height + margin)
                    boxes.append((left, top, right - left, bottom - top))
                regions = self._merge_region_boxes(boxes)
                region_fraction = sum(box[2] * box[3] for box in regions) / max(1, width * height)
                if len(regions) > 48 or region_fraction > .45:
                    full_frame, reason, regions = True, "large_or_fragmented_delta", ()
        self._incremental_frame = bgr.copy()
        self._incremental_frame_observation = now
        context = {"observation_id": now, "observation_token": observation_token,
            "source_observation_id": (str(observation_id)
                if observation_id is not None else None),
            "previous_observation_id": previous_observation,
            "frame_identity": id(bgr),
            # Candidate caches are keyed by the caller's decoded-frame object,
            # not by the private copy retained for frame-delta analysis.
            "previous_frame_identity": (context.get("frame_identity")
                if context is not None else None),
            "previous_frame": previous, "regions": regions, "full_frame": full_frame,
            "reason": reason, "changed_fraction": changed_fraction}
        self._incremental_frame_context = context
        return context

    @staticmethod
    def _appearance_features(bgr, bbox):
        height, width = bgr.shape[:2]
        x, y, box_width, box_height = (int(round(value)) for value in bbox)
        x1, y1 = max(0, x), max(0, y)
        x2 = min(width, max(x1 + 1, x + box_width))
        y2 = min(height, max(y1 + 1, y + box_height))
        object_width, object_height = x2 - x1, y2 - y1
        pad_x, pad_y = max(2, round(object_width * .25)), max(2, round(object_height * .25))
        crop = bgr[max(0, y1 - pad_y):min(height, y2 + pad_y),
                   max(0, x1 - pad_x):min(width, x2 + pad_x)]
        if crop.size == 0:
            return None
        hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
        histogram = cv2.calcHist([hsv], [0, 1], None, [18, 8], [0, 180, 0, 256])
        cv2.normalize(histogram, histogram, alpha=1.0, norm_type=cv2.NORM_L1)
        gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
        template = cv2.resize(gray, (28, 28), interpolation=cv2.INTER_AREA)
        template_variance = float(np.var(template))
        _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        moments = cv2.moments(binary)
        hu = cv2.HuMoments(moments).flatten()
        hu = tuple(float(-np.sign(value) * np.log10(abs(value) + 1e-30)) for value in hu)
        return {"histogram": histogram, "template": template,
            "template_raw": gray.copy(), "hu": hu,
            "template_variance": template_variance,
            "template_valid": template_variance >= MIN_TEMPLATE_VARIANCE,
            "aspect": float((x2 - x1) / max(1, y2 - y1)),
            "size": (object_width, object_height),
            "offset": (x1 - max(0, x1 - pad_x), y1 - max(0, y1 - pad_y))}

    @staticmethod
    def _appearance_signature(bgr, bbox):
        """Build a track signature without unused exemplar shape features."""
        height, width = bgr.shape[:2]
        x, y, box_width, box_height = (int(round(value)) for value in bbox)
        x1, y1 = max(0, x), max(0, y)
        x2 = min(width, max(x1 + 1, x + box_width))
        y2 = min(height, max(y1 + 1, y + box_height))
        pad_x, pad_y = max(2, round((x2 - x1) * .25)), max(2, round((y2 - y1) * .25))
        crop = bgr[max(0, y1 - pad_y):min(height, y2 + pad_y),
                   max(0, x1 - pad_x):min(width, x2 + pad_x)]
        if crop.size == 0:
            return None
        hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
        histogram = cv2.calcHist([hsv], [0, 1], None, [18, 8], [0, 180, 0, 256])
        cv2.normalize(histogram, histogram, alpha=1.0, norm_type=cv2.NORM_L1)
        gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
        template = cv2.resize(gray, (28, 28), interpolation=cv2.INTER_AREA)
        return tuple(float(value) for value in np.concatenate((histogram.reshape(-1),
            cv2.resize(template, (8, 8)).reshape(-1) / 255.0)))

    @staticmethod
    def _appearance_similarity(sample, examples):
        if sample is None or not examples:
            return None
        scores = []
        for example in examples:
            hist = (cv2.compareHist(sample["histogram"], example["histogram"],
                cv2.HISTCMP_CORREL) + 1.0) * .5
            template_valid = (sample.get("template_valid", False) and
                example.get("template_valid", False))
            if template_valid:
                correlation = float(cv2.matchTemplate(sample["template"],
                    example["template"], cv2.TM_CCOEFF_NORMED)[0, 0])
                template = max(0.0, min(1.0, (correlation + 1.0) * .5))
            else:
                template = None
            shape_distance = sum(abs(a - b) for a, b in zip(sample["hu"], example["hu"]))
            shape = float(np.exp(-shape_distance * .08))
            aspect = float(np.exp(-abs(np.log(max(1e-6,
                sample["aspect"] / max(1e-6, example["aspect"]))))))
            if template is None:
                scores.append((.28 * max(0.0, hist) + .20 * shape + .10 * aspect) / .58)
            else:
                scores.append(.42 * template + .28 * max(0.0, hist) + .20 * shape + .10 * aspect)
        return max(scores)

    @staticmethod
    def _shape_fit(shape, width, height, fill, circularity, corners):
        ratio = min(width, height) / max(1.0, max(width, height))
        if shape == "round":
            return .25 + .55 * circularity + .20 * min(1.0, corners / 8)
        if shape == "rectangular":
            corner_fit = max(0.0, 1.0 - abs(corners - 4) / 4.0)
            return .25 + .35 * fill + .20 * ratio + .20 * corner_fit
        if shape == "elongated":
            return .35 + .65 * (1.0 - ratio)
        return 1.0

    @staticmethod
    def _shape_compatible(shape, fit, width, height, circularity, corners):
        if shape is None:
            return True
        if fit < MIN_SHAPE_COMPATIBILITY[shape]:
            return False
        ratio = min(width, height) / max(1.0, max(width, height))
        if shape == "round":
            return circularity >= .12
        if shape == "rectangular":
            return 3 <= corners <= 7
        return ratio <= .50

    @staticmethod
    def _size_fit(size, width, height, frame_width, frame_height, shape):
        expected = SIZE_DIMENSION_RANGES.get(size)
        if expected is None:
            return 1.0
        dimension = ((max(width, height) if shape == "elongated" else min(width, height)) /
            min(frame_width, frame_height))
        lower, upper = expected
        if dimension < lower:
            return max(0.0, dimension / max(lower, 1e-9))
        if dimension > upper:
            return max(0.0, upper / dimension)
        return 1.0

    @staticmethod
    def _colour_mask(hsv, colour):
        height, width = hsv.shape[:2]
        if colour in {"red", "orange", "yellow", "pink"}:
            mask = np.zeros((height, width), np.uint8)
            if colour == "red":
                for low, high in HUES["red"]:
                    mask |= cv2.inRange(hsv, (low, 150, 100), (high, 255, 255))
            elif colour == "orange":
                mask = cv2.inRange(hsv, (8, 65, 45), (23, 255, 255))
            elif colour == "yellow":
                mask = cv2.inRange(hsv, (24, 55, 45), (42, 255, 255))
            else:
                mask = cv2.inRange(hsv, (152, 55, 80), (179, 149, 255))
                mask |= cv2.inRange(hsv, (0, 55, 80), (5, 149, 255))
            return mask
        if colour in {"white", "gray", "black"}:
            ranges = {"white": (179, 255), "gray": (48, 178), "black": (0, 47)}
            saturation = 55 if colour == "white" else 72 if colour == "black" else 55
            low, high = ranges[colour]
            return cv2.inRange(hsv, (0, 0, low), (179, saturation, high))
        mask = np.zeros((height, width), np.uint8)
        for low, high in HUES.get(colour, ()):
            minimum_value = 32 if colour == "brown" else 55
            mask |= cv2.inRange(hsv, (low, 75, minimum_value), (high, 255, 255))
        return mask

    @staticmethod
    def _merge_components(candidates, kernel_size):
        """Merge overlapping components using nearby center cells only."""
        merged = []
        cell_size = float(kernel_size * 2)
        cells = {}
        instance_cells = []
        for candidate in candidates:
            point, diameter, area, confidence, bbox = candidate
            cell = (floor(point[0] / cell_size), floor(point[1] / cell_size))
            nearby = set()
            for cell_x in range(cell[0] - 1, cell[0] + 2):
                for cell_y in range(cell[1] - 1, cell[1] + 2):
                    nearby.update(cells.get((cell_x, cell_y), ()))
            match = next((index for index in sorted(nearby)
                if dist(point, merged[index][0]) <= cell_size and
                .15 <= diameter / max(1.0, merged[index][1]) <= 5.0 and
                (bbox[0] < merged[index][4][0] + merged[index][4][2] and
                 bbox[0] + bbox[2] > merged[index][4][0] and
                 bbox[1] < merged[index][4][1] + merged[index][4][3] and
                 bbox[1] + bbox[3] > merged[index][4][1])), None)
            if match is None:
                index = len(merged)
                merged.append(candidate)
                instance_cells.append(cell)
                cells.setdefault(cell, set()).add(index)
                continue
            old_point, old_diameter, old_area, old_confidence, old_bbox = merged[match]
            total_area = old_area + area
            center = tuple((old_point[axis] * old_area + point[axis] * area) /
                max(1, total_area) for axis in (0, 1))
            left, top = min(old_bbox[0], bbox[0]), min(old_bbox[1], bbox[1])
            right, bottom = max(old_bbox[0] + old_bbox[2], bbox[0] + bbox[2]), max(
                old_bbox[1] + old_bbox[3], bbox[1] + bbox[3])
            merged[match] = (center, max(old_diameter, diameter,
                dist(old_point, point) + min(old_diameter, diameter)),
                total_area, max(old_confidence, confidence),
                (left, top, right - left, bottom - top))
            new_cell = (floor(center[0] / cell_size), floor(center[1] / cell_size))
            old_cell = instance_cells[match]
            if new_cell != old_cell:
                cells[old_cell].discard(match)
                cells.setdefault(new_cell, set()).add(match)
                instance_cells[match] = new_cell
        return merged

    @staticmethod
    def _template_descriptor_compatibility(bgr, bbox, descriptor, template_similarity,
            *, hsv=None, colour_mask=None):
        colour, shape, size = descriptor
        x, y, width, height = bbox
        image_height, image_width = bgr.shape[:2]
        x1, y1 = max(0, x), max(0, y)
        x2, y2 = min(image_width, x + width), min(image_height, y + height)
        if x2 <= x1 or y2 <= y1:
            return None
        hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV) if hsv is None else hsv
        colour_mask = (Detector._colour_mask(hsv, colour)
            if colour_mask is None else colour_mask)
        crop = colour_mask[y1:y2, x1:x2]
        colour_fit = float(np.count_nonzero(crop)) / max(1, crop.size)
        if colour_fit < .025 and template_similarity < .94:
            return None
        contours, _ = cv2.findContours(crop, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if contours:
            contour = max(contours, key=cv2.contourArea)
            area = cv2.contourArea(contour)
            perimeter = cv2.arcLength(contour, True)
            circularity = min(1.0, 4 * pi * area / max(1.0, perimeter ** 2))
            corners = len(cv2.approxPolyDP(contour, .04 * perimeter, True))
            fill = min(1.0, float(area) / max(1, (x2 - x1) * (y2 - y1)))
        else:
            circularity, corners, fill = 0.0, 0, 0.0
        shape_fit = Detector._shape_fit(shape, x2 - x1, y2 - y1,
            fill, circularity, corners)
        if not Detector._shape_compatible(shape, shape_fit, x2 - x1, y2 - y1,
                circularity, corners):
            return None
        size_fit = Detector._size_fit(size, x2 - x1, y2 - y1,
            image_width, image_height, shape)
        if size_fit < .5:
            return None
        return shape_fit, size_fit, min(1.0, colour_fit * 4.0)

    def learn_appearance(self, bgr, descriptor, bbox, *, track_id=None):
        """Store multiple CPU appearance examples for a semantic visual type."""
        descriptor = tuple(descriptor)
        sample = self._appearance_features(bgr, bbox)
        if sample is None or not sample.get("template_valid", False):
            return False
        if descriptor not in self.appearance_templates and len(
                self.appearance_templates) >= MAX_APPEARANCE_DESCRIPTORS:
            expired = next(iter(self.appearance_templates))
            self.appearance_templates.pop(expired)
            for key in tuple(self.track_appearance_templates):
                if key[0] == expired:
                    self.track_appearance_templates.pop(key, None)
        self.appearance_templates.setdefault(descriptor,
            deque(maxlen=MAX_APPEARANCE_EXAMPLES)).append(sample)
        self._incremental_candidates.pop(descriptor, None)
        if track_id is not None:
            self.track_appearance_templates.setdefault((descriptor, int(track_id)),
                deque(maxlen=MAX_APPEARANCE_EXAMPLES)).append(sample)
        return True

    def _template_candidates(self, bgr, descriptor, candidates, *, hsv=None,
                             colour_mask_cache=None, gray_cache=None, profile=None):
        examples = self.appearance_templates.get(tuple(descriptor), ())
        if not examples:
            return candidates
        if gray_cache is None:
            gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
        else:
            gray_key = id(bgr)
            gray = gray_cache.get(gray_key)
            if gray is None:
                gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
                gray_cache[gray_key] = gray
        hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV) if hsv is None else hsv
        if colour_mask_cache is None:
            colour_mask_cache = {}
        mask_key = (id(hsv), descriptor[0])
        colour_mask = colour_mask_cache.get(mask_key)
        if colour_mask is None:
            colour_mask = self._colour_mask(hsv, descriptor[0])
            colour_mask_cache[mask_key] = colour_mask
        additions = []
        for example in examples:
            if (not example.get("template_valid", False) or
                    example.get("template_raw") is None):
                continue
            template = example["template_raw"]
            if gray.shape[0] < template.shape[0] or gray.shape[1] < template.shape[1]:
                continue
            match_started_at = perf_counter() if profile is not None else None
            response = cv2.matchTemplate(gray, template, cv2.TM_CCOEFF_NORMED)
            if match_started_at is not None:
                profile["template_matching_ms"] = profile.get(
                    "template_matching_ms", 0.0) + (perf_counter() - match_started_at) * 1000.0
            for _ in range(8):
                _minimum, maximum, _min_location, location = cv2.minMaxLoc(response)
                if maximum < .82:
                    break
                template_width, template_height = example["size"]
                box_width = max(4, int(template_width))
                box_height = max(4, int(template_height))
                match_x, match_y = location
                x = location[0] + int(example["offset"][0])
                y = location[1] + int(example["offset"][1])
                bbox = (x, y, box_width, box_height)
                compatibility = self._template_descriptor_compatibility(
                    bgr, bbox, descriptor, float(maximum), hsv=hsv,
                    colour_mask=colour_mask)
                center = (x + box_width / 2.0, y + box_height / 2.0)
                overlaps = any(abs(center[0] - row[0][0]) <= max(box_width, row[4][2]) * .65
                    and abs(center[1] - row[0][1]) <= max(box_height, row[4][3]) * .65
                    for row in [*candidates, *additions])
                if not overlaps and compatibility is not None:
                    shape_fit, size_fit, colour_fit = compatibility
                    descriptor_fit = .25 + .30 * shape_fit + .30 * size_fit + .15 * colour_fit
                    confidence = min(.97, max(.05,
                        .65 + .35 * (.65 * float(maximum) + .35 * descriptor_fit)))
                    additions.append((center, max(box_width, box_height),
                        box_width * box_height, confidence, bbox))
                cv2.rectangle(response,
                    (max(0, match_x - 3), max(0, match_y - 3)),
                    (min(response.shape[1] - 1, match_x + template.shape[1] + 3),
                     min(response.shape[0] - 1, match_y + template.shape[0] + 3)), -1.0, -1)
        return sorted([*candidates, *additions], key=lambda row: -row[2])[:96]

    def has_track(self, descriptor, identifier):
        """Whether a descriptor track is still inside its active/dormant lifetime."""
        return int(identifier) in self._states.get(tuple(descriptor), {})

    def has_component(self, component_id):
        """Whether any detector track still owns a physical component identity."""
        component_id = int(component_id)
        return component_id in self.component_memory and component_id in set(
            self._component_identity_by_track.values())

    @staticmethod
    def _local_assignment(candidate_edges, *, profile=None):
        """Match sparse local edges in deterministic cost order without a matrix."""
        started_at = perf_counter() if profile is not None else None
        ordered_edges = [tuple(sorted(((int(track_index), float(cost))
            for track_index, cost in edges), key=lambda edge: (edge[1], edge[0])))
            for edges in candidate_edges]
        candidate_order = sorted(range(len(ordered_edges)), key=lambda index: (
            len(ordered_edges[index]), ordered_edges[index][0][1]
                if ordered_edges[index] else float("inf"), index))
        track_to_candidate = {}
        candidate_to_track = {}

        def place(candidate_index, visited_tracks, visited_candidates):
            if candidate_index in visited_candidates:
                return False
            visited_candidates.add(candidate_index)
            for track_index, _cost in ordered_edges[candidate_index]:
                if track_index in visited_tracks:
                    continue
                visited_tracks.add(track_index)
                previous_candidate = track_to_candidate.get(track_index)
                if (previous_candidate is None or place(previous_candidate,
                        visited_tracks, visited_candidates)):
                    track_to_candidate[track_index] = candidate_index
                    candidate_to_track[candidate_index] = track_index
                    return True
            return False

        for candidate_index in candidate_order:
            place(candidate_index, set(), set())
        assignments = {candidate_index: track_index
            for candidate_index, track_index in candidate_to_track.items()}
        if started_at is not None:
            profile["local_matching_ms"] = profile.get("local_matching_ms", 0.0) + (
                perf_counter() - started_at) * 1000.0
            profile["local_matching_edge_count"] = sum(map(len, ordered_edges))
            profile["local_matching_count"] = len(assignments)
        return assignments

    @staticmethod
    def _connected_colour_components(hsv, colour, *, profile=None,
                                    kernel_size_override=None):
        """Return the colour mask components shared by shape/size descriptors."""
        height, width = hsv.shape[:2]
        segmentation_started_at = perf_counter() if profile is not None else None
        if colour == "red":
            mask = np.zeros((height, width), np.uint8)
            for low, high in HUES["red"]:
                mask |= cv2.inRange(hsv, (low, 150, 100), (high, 255, 255))
        elif colour == "pink":
            # Pale magenta sprites can wrap through hue zero after JPEG conversion.
            mask = cv2.inRange(hsv, (152, 55, 80), (179, 149, 255))
            mask |= cv2.inRange(hsv, (0, 55, 80), (5, 149, 255))
        elif colour in {"orange", "yellow"}:
            hue_ranges = ((8, 23),) if colour == "orange" else ((24, 42),)
            mask = np.zeros((height, width), np.uint8)
            saturation_min = 65 if colour == "orange" else 55
            for low, high in hue_ranges:
                mask |= cv2.inRange(hsv, (low, saturation_min, 45),
                    (high, 255, 255))
        elif colour == "white":
            mask = cv2.inRange(hsv, (0, 0, 179), (179, 55, 255))
            mask |= cv2.inRange(hsv, (90, 56, 185), (120, 85, 255))
        elif colour == "gray":
            neutral_gray = cv2.inRange(hsv, (0, 0, 48), (179, 55, 178))
            cool_gray = cv2.inRange(hsv, (90, 56, 185), (120, 85, 255))
            mask = neutral_gray | cool_gray
        elif colour in HUES:
            mask = np.zeros((height, width), np.uint8)
            for low, high in HUES[colour]:
                v_min, v_max = (32, 155) if colour == "brown" else (55, 255)
                mask |= cv2.inRange(hsv, (low, 75, v_min), (high, 255, v_max))
        else:
            v_min, v_max = (0, 47) if colour == "black" else (48, 178)
            mask = cv2.inRange(hsv, (0, 0, v_min), (179, 255, v_max))

        kernel_size = (min(7, max(3, round(min(width, height) / 150) | 1))
            if kernel_size_override is None else int(kernel_size_override))
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE,
            (kernel_size, kernel_size))
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        if segmentation_started_at is not None:
            profile["colour_segmentation_ms"] = (perf_counter() -
                segmentation_started_at) * 1000.0
        components_started_at = perf_counter() if profile is not None else None
        count_labels, labels, stats, centers = cv2.connectedComponentsWithStats(mask)
        if components_started_at is not None:
            profile["component_extraction_ms"] = (perf_counter() -
                components_started_at) * 1000.0
            profile["component_label_count"] = max(0, int(count_labels) - 1)
        return kernel_size, count_labels, labels, stats, centers, mask, {}

    @staticmethod
    def _component_shape_features(labels, index, stats_row):
        x, y, width, height, area = map(int, stats_row)
        component = (labels[y:y + height, x:x + width] == index).astype(np.uint8)
        contours, _ = cv2.findContours(component, cv2.RETR_EXTERNAL,
                                        cv2.CHAIN_APPROX_SIMPLE)
        contour = contours[0]
        perimeter = cv2.arcLength(contour, True)
        circularity = min(1.0, 4 * pi * cv2.contourArea(contour) /
            max(1.0, perimeter ** 2))
        corners = len(cv2.approxPolyDP(contour, .04 * perimeter, True))
        fill = min(1.0, float(area) / max(1, width * height))
        return circularity, corners, fill

    def _appearance_data(self, bgr, bbox, cache, *, profile=None,
                         include_features=True):
        """Reuse appearance features and signature for equal boxes in one frame."""
        if cache is None:
            cache = {}
        key = (id(bgr), tuple(int(value) for value in bbox))
        result = cache.get(key)
        if result is None or include_features and result[0] is None:
            started_at = perf_counter() if profile is not None else None
            sample = self._appearance_features(bgr, bbox) if include_features else None
            signature = (self._appearance_signature(bgr, bbox) if sample is None else
                tuple(float(value) for value in np.concatenate((
                    sample["histogram"].reshape(-1),
                    cv2.resize(sample["template"], (8, 8)).reshape(-1) / 255.0))))
            result = (sample, signature)
            cache[key] = result
            if started_at is not None:
                profile["appearance_feature_ms"] = profile.get(
                    "appearance_feature_ms", 0.0) + (perf_counter() - started_at) * 1000.0
        return result

    def _filter_component_sets(self, component_sets, descriptor, width, height,
                               minimum_area, *, profile=None):
        colour, shape, size = descriptor
        candidates = []
        shape_size_validation_ms = 0.0
        label_count = 0
        for components, offset_x, offset_y in component_sets:
            kernel_size, count_labels, labels, stats, centers, _mask, geometry_cache = components
            label_count += max(0, count_labels - 1)
            for index in range(1, count_labels):
                x, y, box_width, box_height, area = map(int, stats[index])
                if area < minimum_area or area / (width * height) > .24:
                    continue
                if .77 + .18 * self._size_fit(size, box_width, box_height,
                        width, height, shape) < .80:
                    continue
                geometry = geometry_cache.get(index)
                if geometry is None:
                    geometry = self._component_shape_features(labels, index,
                        stats[index])
                    geometry_cache[index] = geometry
                circularity, corners, fill = geometry
                shape_started_at = perf_counter() if profile is not None else None
                shape_fit = self._shape_fit(shape, box_width, box_height,
                    fill, circularity, corners)
                compatible = self._shape_compatible(shape, shape_fit,
                    box_width, box_height, circularity, corners)
                size_fit = (self._size_fit(size, box_width, box_height,
                    width, height, shape) if compatible else 0.0)
                if shape_started_at is not None:
                    shape_size_validation_ms += (perf_counter() -
                        shape_started_at) * 1000.0
                if not compatible:
                    continue
                confidence = .65 + .30 * (.15 + .25 * shape_fit + .60 * size_fit)
                if confidence < .80:
                    continue
                point = centers[index]
                candidates.append(((float(point[0]) + offset_x,
                    float(point[1]) + offset_y), max(box_width, box_height), area,
                    confidence, (x + offset_x, y + offset_y,
                        box_width, box_height)))
        if profile is not None:
            profile["component_label_count"] = label_count
            profile["shape_size_validation_ms"] = shape_size_validation_ms
        return candidates

    def detect(self, bgr, descriptor, *, hsv=None, now=None,
               operation_timings_ms=None, component_cache=None,
               template_mask_cache=None, appearance_cache=None,
               template_gray_cache=None, include_appearance_signature=True,
               pipeline_profile=None, profile_stage="p03",
               incremental=True, observation_id=None,
               minimum_component_area_px=MIN_COMPONENT_AREA_PX):
        if (not isinstance(descriptor, (tuple, list)) or len(descriptor) != 3 or
                descriptor[0] not in COLOURS or
                descriptor[1] is not None and descriptor[1] not in SHAPES or
                descriptor[2] is not None and descriptor[2] not in SIZES):
            raise ValueError("invalid visual object descriptor")
        colour, shape, size = descriptor
        if now is None:
            now = (self._last_timestamp + 1 / 30 if self._last_timestamp is not None
                   else monotonic())
        now = float(now)
        self._last_timestamp = now
        detector_started_at = perf_counter() if pipeline_profile is not None else None
        detector_profile = ({"descriptor": list(descriptor), "colour": colour,
            "component_cache_hit": False, "component_label_count": 0,
            "candidate_count_before_template": 0, "candidate_count": 0,
            "total_duration_ms": 0.0,
            "incremental_mode": "full_frame", "changed_region_count": 0,
            "reused_candidate_count": 0, "incremental_fallback_reason": None,
            "colour_segmentation_ms": 0.0, "component_extraction_ms": 0.0,
            "descriptor_filter_ms": 0.0, "shape_size_validation_ms": 0.0,
            "appearance_feature_ms": 0.0, "appearance_similarity_ms": 0.0,
            "template_matching_ms": 0.0, "appearance_template_ms": 0.0,
            "association_ms": 0.0, "candidate_track_comparison_count": 0,
            "potential_candidate_track_pair_count": 0,
            "eligibility_check_count": 0, "track_history_lookup_count": 0,
            "track_history_lookup_avoided_count": 0,
            "cost_calculation_count": 0, "eligibility_check_ms": 0.0,
            "track_history_lookup_ms": 0.0, "cost_calculation_ms": 0.0,
            "assignment_preparation_ms": 0.0}
            if pipeline_profile is not None else None)
        hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV) if hsv is None else hsv
        height, width = hsv.shape[:2]
        descriptor = tuple(descriptor)
        frame_context = (self._prepare_incremental_frame(bgr, now, observation_id)
            if incremental
            else {"observation_id": now, "previous_observation_id": None,
                "previous_frame": None, "regions": (), "full_frame": True,
                "reason": "incremental_disabled_for_call", "changed_fraction": 1.0})
        previous_candidate_cache = (self._incremental_candidates.get(descriptor)
            if incremental else None)
        same_observation_cache = (previous_candidate_cache is not None and
            previous_candidate_cache["observation_id"] == now and
            previous_candidate_cache.get("frame_identity") == id(bgr) and
            previous_candidate_cache.get("source_observation_id") ==
                (str(observation_id) if observation_id is not None else None))
        prior_observation_cache = (previous_candidate_cache is not None and
            previous_candidate_cache["observation_id"] ==
                frame_context["previous_observation_id"] and
            previous_candidate_cache.get("frame_identity") ==
                frame_context.get("previous_frame_identity"))
        frame_token = (id(bgr), now)
        if self._component_frame_token != frame_token:
            self._component_frame_token = frame_token
            self._component_ids_by_frame_bbox = {}
        if same_observation_cache and previous_candidate_cache.get("objects") is not None:
            current = list(previous_candidate_cache["objects"])
            if detector_profile is not None:
                detector_profile.update({"incremental_mode": "same_observation_reuse",
                    "reused_candidate_count": len(current),
                    "candidate_count": len(current),
                    "total_duration_ms": (perf_counter() - detector_started_at) * 1000.0})
                p06_profile = {"descriptor": list(descriptor),
                    "candidate_count": len(current), "track_count": 0,
                    "eligible_pair_count": 0, "spatial_query_ms": 0.0,
                    "spatial_query_result_count": 0,
                    "spatial_query_group_count": 0, "local_matching_ms": 0.0,
                    "local_matching_edge_count": 0, "local_matching_count": 0,
                    "association_algorithm": "same_observation_cache"}
                pipeline_profile.setdefault("p06_calls", []).append(p06_profile)
                pipeline_profile.setdefault(f"{profile_stage}_calls", []).append(
                    detector_profile)
            return current
        can_increment = (incremental and (same_observation_cache or
            (self.incremental_detection_enabled and not frame_context["full_frame"] and
                prior_observation_cache))
            )
        regions = (() if same_observation_cache else frame_context["regions"])
        reused_appearance = {}
        candidates = []
        use_cached_candidates = False
        if can_increment and previous_candidate_cache is not None:
            if same_observation_cache or not regions:
                candidates = list(previous_candidate_cache["candidates"])
                reused_appearance = dict(previous_candidate_cache["appearance"])
                use_cached_candidates = True
                if detector_profile is not None:
                    detector_profile["incremental_mode"] = "unchanged_reuse"
                    detector_profile["reused_candidate_count"] = len(candidates)
            else:
                prior_rows = previous_candidate_cache["candidates"]
                old_appearance = previous_candidate_cache["appearance"]
                old_origins = previous_candidate_cache.get("origins", {})
                expanded_regions = list(regions)
                margin = 12
                while True:
                    additions = []
                    for row in prior_rows:
                        if not any(self._boxes_intersect(row[4], region)
                                for region in expanded_regions):
                            continue
                        x, y, box_width, box_height = row[4]
                        left, top = max(0, x - margin), max(0, y - margin)
                        right, bottom = min(width, x + box_width + margin), min(
                            height, y + box_height + margin)
                        additions.append((left, top, right - left, bottom - top))
                    merged_regions = self._merge_region_boxes(
                        [*expanded_regions, *additions])
                    if len(merged_regions) == len(expanded_regions) and all(
                            a == b for a, b in zip(merged_regions, expanded_regions)):
                        break
                    expanded_regions = list(merged_regions)
                    if sum(box[2] * box[3] for box in expanded_regions) > \
                            width * height * .45:
                        break
                regions = tuple(expanded_regions)
                if sum(box[2] * box[3] for box in regions) > width * height * .45:
                    can_increment = False
                    if detector_profile is not None:
                        detector_profile["incremental_fallback_reason"] = \
                            "candidate_region_expansion_too_large"
                if not can_increment:
                    prior_rows = ()
                for row in prior_rows:
                    if not any(self._boxes_intersect(row[4], region) for region in regions):
                        candidates.append(row)
                        if row[4] in old_appearance:
                            reused_appearance[row[4]] = old_appearance[row[4]]
                candidate_origins = {row[4]: old_origins.get(row[4], {
                    "source_observation_id": previous_candidate_cache.get(
                        "source_observation_id"),
                    "detected_at": previous_candidate_cache.get("detected_at")})
                    for row in candidates}
                component_sets = []
                local_profiles = []
                local_edges_touch = False
                full_kernel_size = min(7, max(3,
                    round(min(width, height) / 150) | 1))
                for region in regions if can_increment else ():
                    x, y, region_width, region_height = region
                    region_key = (id(hsv), "changed_region", colour, region)
                    local_components = (component_cache.get(region_key)
                        if component_cache is not None else None)
                    local_profile = {} if detector_profile is not None else None
                    if local_components is None:
                        local_components = self._connected_colour_components(
                            hsv[y:y + region_height, x:x + region_width], colour,
                            profile=local_profile,
                            kernel_size_override=full_kernel_size)
                        if component_cache is not None:
                            component_cache[region_key] = local_components
                    elif local_profile is not None:
                        local_profile["colour_segmentation_ms"] = 0.0
                        local_profile["component_extraction_ms"] = 0.0
                        local_profile["component_label_count"] = max(
                            0, int(local_components[1]) - 1)
                    if detector_profile is not None and local_profile is not None:
                        local_profiles.append(local_profile)
                    local_width, local_height = region_width, region_height
                    for component_index in range(1, local_components[1]):
                        cx, cy, cw, ch, area = map(int,
                            local_components[3][component_index])
                        if (area >= max(int(minimum_component_area_px),
                                int(width * height * MIN_COMPONENT_AREA_FRACTION)) and
                                (cx == 0 or cy == 0 or cx + cw >= local_width or
                                    cy + ch >= local_height)):
                            local_edges_touch = True
                            break
                    component_sets.append((local_components, x, y))
                    if local_edges_touch:
                        break
                if local_edges_touch:
                    can_increment = False
                    candidates = []
                    reused_appearance = {}
                    if detector_profile is not None:
                        detector_profile["incremental_fallback_reason"] = \
                            "component_touches_changed_region_edge"
                elif can_increment:
                    filter_started_at = perf_counter() if detector_profile is not None else None
                    local_profile = ({} if detector_profile is not None else None)
                    minimum = max(int(minimum_component_area_px),
                        int(width * height * MIN_COMPONENT_AREA_FRACTION))
                    candidates.extend(self._filter_component_sets(component_sets,
                        descriptor, width, height, minimum, profile=local_profile))
                    for row in candidates:
                        candidate_origins.setdefault(row[4], {
                            "source_observation_id": observation_id,
                            "detected_at": now})
                    if detector_profile is not None:
                        detector_profile["descriptor_filter_ms"] = (
                            perf_counter() - filter_started_at) * 1000.0
                        detector_profile["incremental_mode"] = "changed_regions"
                        detector_profile["changed_region_count"] = len(regions)
                        detector_profile["reused_candidate_count"] = len(
                            previous_candidate_cache["candidates"]) - sum(
                                any(self._boxes_intersect(row[4], region)
                                    for region in regions)
                                for row in previous_candidate_cache["candidates"])
                        for field in ("colour_segmentation_ms",
                                "component_extraction_ms"):
                            detector_profile[field] = detector_profile.get(field, 0.0) + sum(
                                float(row.get(field, 0.0)) for row in local_profiles)
                        if local_profile is not None:
                            detector_profile["descriptor_filter_ms"] = float(
                                local_profile.get("descriptor_filter_ms", 0.0))
                            detector_profile["shape_size_validation_ms"] = float(
                                local_profile.get("shape_size_validation_ms", 0.0))
                            detector_profile["component_label_count"] = sum(
                                int(row.get("component_label_count", 0))
                                for row in local_profiles)
        if not can_increment:
            cache_key = (id(hsv), colour, tuple(hsv.shape), hsv.dtype.str)
            components = (component_cache.get(cache_key)
                if component_cache is not None else None)
            if components is None:
                if detector_profile is None:
                    components = self._connected_colour_components(hsv, colour)
                else:
                    component_profile = {}
                    components = self._connected_colour_components(hsv, colour,
                        profile=component_profile)
                    detector_profile.update(component_profile)
                if component_cache is not None:
                    component_cache[cache_key] = components
            elif detector_profile is not None:
                detector_profile["component_cache_hit"] = True
                detector_profile["component_label_count"] = max(
                    0, int(components[1]) - 1)
            minimum = max(int(minimum_component_area_px),
                int(width * height * MIN_COMPONENT_AREA_FRACTION))
            filter_profile = ({} if detector_profile is not None else None)
            filter_started_at = perf_counter() if detector_profile is not None else None
            candidates = self._filter_component_sets(((components, 0, 0),),
                descriptor, width, height, minimum, profile=filter_profile)
            candidate_origins = {row[4]: {"source_observation_id": observation_id,
                "detected_at": now} for row in candidates}
            if detector_profile is not None and filter_profile is not None:
                detector_profile["descriptor_filter_ms"] = (
                    perf_counter() - filter_started_at) * 1000.0
                detector_profile["descriptor_filter_ms"] = float(
                    filter_profile.get("descriptor_filter_ms", 0.0))
                detector_profile["shape_size_validation_ms"] = float(
                    filter_profile.get("shape_size_validation_ms", 0.0))
                detector_profile["component_label_count"] = int(
                    filter_profile.get("component_label_count", 0))
                detector_profile["candidate_count_before_template"] = len(candidates)
                if detector_profile["incremental_fallback_reason"] is None:
                    detector_profile["incremental_fallback_reason"] = frame_context["reason"]
        if detector_profile is not None and not use_cached_candidates:
            detector_profile["candidate_count_before_template"] = len(candidates)
        kernel_size = min(7, max(3, round(min(width, height) / 150) | 1))
        if not use_cached_candidates:
            candidates.sort(key=lambda row: -row[2])
            component_merge_started_at = (perf_counter()
                if operation_timings_ms is not None else None)
            merged = self._merge_components(candidates, kernel_size)
            if component_merge_started_at is not None:
                operation_timings_ms["component_merge_ms"] = (
                    operation_timings_ms.get("component_merge_ms", 0.0) +
                    (perf_counter() - component_merge_started_at) * 1000.0)
            template_started_at = perf_counter() if detector_profile is not None else None
            candidates = self._template_candidates(bgr, descriptor, merged,
                hsv=hsv, colour_mask_cache=template_mask_cache,
                gray_cache=template_gray_cache, profile=detector_profile)
            if template_started_at is not None:
                detector_profile["appearance_template_ms"] = (perf_counter() -
                    template_started_at) * 1000.0
        else:
            if detector_profile is not None:
                detector_profile["appearance_template_ms"] = 0.0
        if use_cached_candidates:
            candidate_origins = previous_candidate_cache.get("origins", {})
        if detector_profile is not None:
            detector_profile["candidate_count"] = len(candidates)
        reused_appearance_by_bbox = reused_appearance
        association_started_at = (perf_counter()
            if operation_timings_ms is not None or detector_profile is not None else None)
        states = self._states.setdefault(descriptor, {})
        for identifier, state in tuple(states.items()):
            if now - state.last_observed_at > self.max_dormant_seconds:
                states.pop(identifier, None)
                self.track_appearance_templates.pop((descriptor, identifier), None)
                self._component_identity_by_track.pop((descriptor, identifier), None)
            else:
                state.predict(now)
        previous = tuple(states.values())
        if detector_profile is not None:
            detector_profile["track_count"] = len(previous)
        limit = .09 * max(width, height)
        candidate_edges = [[] for _ in candidates]
        if appearance_cache is None:
            appearance_cache = {}
        appearance_data = [None] * len(candidates)
        appearance_ready = [False] * len(candidates)
        for candidate_index, candidate in enumerate(candidates):
            cached_appearance = reused_appearance_by_bbox.get(candidate[4])
            if cached_appearance is not None:
                appearance_data[candidate_index] = cached_appearance
                appearance_ready[candidate_index] = True
        descriptor_examples = self.appearance_templates.get(descriptor, ())
        history_started_at = perf_counter() if detector_profile is not None else None
        track_examples_by_index = [self.track_appearance_templates.get(
            (descriptor, state.identifier), descriptor_examples) for state in previous]
        has_track_examples = any(track_examples_by_index)
        if history_started_at is not None:
            detector_profile["track_history_lookup_ms"] += (
                perf_counter() - history_started_at) * 1000.0
            detector_profile["track_history_lookup_count"] = len(previous)

        def appearance_for(index):
            if not appearance_ready[index]:
                needs_features = bool(descriptor_examples or has_track_examples)
                if detector_profile is None:
                    appearance_data[index] = self._appearance_data(
                        bgr, candidates[index][4], appearance_cache,
                        include_features=needs_features)
                else:
                    appearance_data[index] = self._appearance_data(
                        bgr, candidates[index][4], appearance_cache,
                        profile=detector_profile, include_features=needs_features)
                appearance_ready[index] = True
            return appearance_data[index]

        appearance_started_at = perf_counter() if detector_profile is not None else None
        appearance_scores = [self._appearance_similarity(
            appearance_for(index)[0], descriptor_examples)
            for index in range(len(candidates))] if descriptor_examples else [
                None] * len(candidates)
        if appearance_started_at is not None:
            detector_profile["appearance_similarity_ms"] += (perf_counter() -
                appearance_started_at) * 1000.0
        if candidates and previous:
            spatial_query_started_at = perf_counter() if detector_profile is not None else None
            predicted_points = [tuple(float(value) for value in state.state[:2, 0])
                for state in previous]
            track_slacks = [min(16.0, state.missed * 4.0 +
                .15 * hypot(*state.state[2:, 0])) for state in previous]
            group_count = min(8, max(1, (len(previous) + 127) // 128))
            ordered_tracks = sorted(range(len(previous)), key=lambda track_index: (
                previous[track_index].size,
                track_slacks[track_index], track_index))
            group_width = max(1, (len(ordered_tracks) + group_count - 1) // group_count)
            spatial_groups = []
            for start in range(0, len(ordered_tracks), group_width):
                track_indices = ordered_tracks[start:start + group_width]
                maximum_track_size = max(previous[i].size for i in track_indices)
                maximum_prediction_slack = max(track_slacks[i] for i in track_indices)
                spatial_groups.append((track_indices,
                    cKDTree([predicted_points[i] for i in track_indices]),
                    maximum_track_size, maximum_prediction_slack))
            spatial_query_results = 0
            candidate_points = np.asarray([row[0] for row in candidates], dtype=float)
            candidate_diameters = [row[1] for row in candidates]
            comparisons = 0
            eligibility_checks = 0
            cost_calculations = 0
            for track_indices, spatial_index, maximum_track_size, maximum_prediction_slack in spatial_groups:
                # Batch each group's candidate queries. The per-candidate radius
                # remains a conservative upper bound; exact track gates below
                # still define the eligible graph.
                radii = np.asarray([max(14.0, min(limit,
                    1.5 * (diameter + maximum_track_size) + 12.0)) +
                    maximum_prediction_slack for diameter in candidate_diameters],
                    dtype=float)
                nearby_by_candidate = spatial_index.query_ball_point(
                    candidate_points, radii)
                for index, nearby_tracks in enumerate(nearby_by_candidate):
                    spatial_query_results += len(nearby_tracks)
                    comparisons += len(nearby_tracks)
                    point = candidates[index][0]
                    diameter = candidate_diameters[index]
                    for local_track_index in nearby_tracks:
                        eligibility_started_at = (perf_counter()
                            if detector_profile is not None else None)
                        eligibility_checks += 1
                        track_index = track_indices[local_track_index]
                        state = previous[track_index]
                        predicted = predicted_points[track_index]
                        delta_x = point[0] - predicted[0]
                        delta_y = point[1] - predicted[1]
                        size_ratio = diameter / max(1.0, state.size)
                        x, y, box_width, box_height = candidates[index][4]
                        tx, ty, track_width, track_height = state.bbox
                        intersection = max(0, min(x + box_width,
                            tx + track_width) - max(x, tx)) * max(0,
                            min(y + box_height, ty + track_height) - max(y, ty))
                        union = box_width * box_height + track_width * track_height - intersection
                        overlap = intersection / union if union > 0 else 0.0
                        local_limit = max(14.0, min(limit,
                            1.5 * (diameter + state.size) + 12.0))
                        exact_radius = local_limit + track_slacks[track_index]
                        near = (delta_x * delta_x + delta_y * delta_y <=
                            exact_radius * exact_radius)
                        eligible = ((near or overlap >= .05) and
                            .30 <= size_ratio <= 3.0)
                        if eligibility_started_at is not None:
                            detector_profile["eligibility_check_ms"] += (
                                perf_counter() - eligibility_started_at) * 1000.0
                        if not eligible:
                            continue
                        cost_started_at = (perf_counter()
                            if detector_profile is not None else None)
                        distance = hypot(delta_x, delta_y)
                        size_error = abs(np.log(max(1e-6, size_ratio)))
                        track_examples = track_examples_by_index[track_index]
                        similarity_started_at = (perf_counter()
                            if detector_profile is not None else None)
                        appearance = self._appearance_similarity(
                            appearance_for(index)[0] if track_examples else None,
                            track_examples)
                        if similarity_started_at is not None:
                            detector_profile["appearance_similarity_ms"] += (
                                perf_counter() - similarity_started_at) * 1000.0
                        appearance_penalty = ((1.0 - appearance) * 30.0
                            if appearance is not None else 0.0)
                        cost = (distance + 100.0 * size_error + appearance_penalty -
                            8.0 * overlap + state.identifier * 1e-9 + index * 1e-10)
                        candidate_edges[index].append((track_index, cost))
                        cost_calculations += 1
                        if cost_started_at is not None:
                            detector_profile["cost_calculation_ms"] += (
                                perf_counter() - cost_started_at) * 1000.0
            if detector_profile is not None:
                detector_profile["candidate_track_comparison_count"] = comparisons
                detector_profile["potential_candidate_track_pair_count"] = (
                    len(candidates) * len(previous))
                detector_profile["eligibility_check_count"] = eligibility_checks
                detector_profile["cost_calculation_count"] = cost_calculations
                detector_profile["track_history_lookup_avoided_count"] = max(
                    0, cost_calculations - len(previous))
            if spatial_query_started_at is not None:
                detector_profile["spatial_query_ms"] = (perf_counter() -
                    spatial_query_started_at) * 1000.0
                detector_profile["spatial_query_result_count"] = spatial_query_results
                detector_profile["spatial_query_group_count"] = len(spatial_groups)
        elif detector_profile is not None:
            detector_profile["spatial_query_ms"] = 0.0
        if include_appearance_signature:
            for index in range(len(candidates)):
                appearance_for(index)
        associated = {}
        matched = set()
        p06_profile = ({"spatial_query_ms": float(detector_profile.get(
            "spatial_query_ms", 0.0)),
            "spatial_query_result_count": int(detector_profile.get(
                "spatial_query_result_count", 0)),
            "spatial_query_group_count": int(detector_profile.get(
                "spatial_query_group_count", 0)), "local_matching_ms": 0.0,
            "local_matching_edge_count": 0, "local_matching_count": 0}
            if detector_profile is not None else None)
        for index, track_index in self._local_assignment(
                candidate_edges, profile=p06_profile).items():
            state = previous[track_index]
            associated[index] = state
            matched.add(state.identifier)
        if detector_profile is not None:
            detector_profile["spatial_query_result_count"] = int(p06_profile.get(
                "spatial_query_result_count", 0))
            detector_profile["assignment_preparation_ms"] = (
                float(p06_profile.get("local_matching_ms", 0.0)))
        current = []
        for index, (point, diameter, area, confidence, bbox) in enumerate(candidates):
            state = associated.get(index)
            similarity = appearance_scores[index]
            if similarity is not None:
                confidence = min(.99, max(.05, .55 * confidence + .45 * similarity))
            if state is None:
                identifier = next(self.ids)
                self._last_identifier = identifier
                state = _TrackState(identifier,
                    np.asarray((*point, 0.0, 0.0), dtype=float).reshape(4, 1),
                    np.diag((9.0, 9.0, 10_000.0, 10_000.0)), now, now,
                    tuple(map(float, point)), float(diameter), float(confidence),
                    tuple(int(value) for value in bbox))
                states[identifier] = state
                matched.add(identifier)
                delta = None
                displacement_start_at = None
                displacement_end_at = None
            else:
                displacement_start_at = state.last_observed_at
                delta = tuple(a - b for a, b in
                    zip(point, state.last_observed_point))
                state.update(point, diameter,
                    min(.99, confidence + (.04 if area >= 12 else 0.0)), now, bbox)
                displacement_end_at = now
            signature = (appearance_data[index][1]
                if include_appearance_signature else None)
            component_id = self._component_id_for(descriptor, state.identifier, bbox)
            origin = candidate_origins.get(tuple(bbox), {
                "source_observation_id": observation_id, "detected_at": now})
            source_observation_id = origin.get("source_observation_id")
            detected_at = origin.get("detected_at", now)
            current_observation_id = (str(observation_id)
                if observation_id is not None else None)
            reused_unchanged = (source_observation_id is not None and
                (current_observation_id is None or
                    str(source_observation_id) != current_observation_id))
            current_object = replace(state.as_object(delta, measured_point=point,
                appearance_similarity=similarity,
                displacement_start_at=displacement_start_at,
                displacement_end_at=displacement_end_at), detector_provenance=descriptor,
                appearance_signature=signature, component_id=component_id,
                observation_id=current_observation_id,
                source_observation_id=(str(source_observation_id)
                    if source_observation_id is not None else current_observation_id),
                detected_at=float(detected_at), reused_unchanged=reused_unchanged)
            record = self.component_memory.setdefault(component_id, {
                "component_id": component_id,
                "bbox": tuple(int(value) for value in bbox),
                "colour": colour,
                "descriptor": tuple(descriptor) if descriptor is not None else None,
                "llm_descriptor": None,
                "descriptors": (),
                "first_seen_observation": (current_observation_id or now),
                "last_seen_observation": now,
                "last_seen_observation_id": current_observation_id,
                "source_observation_id": current_object.source_observation_id,
                "detected_at": current_object.detected_at,
                "semantics": {},
            })
            seen_descriptors = list(record.get("descriptors", ()))
            if tuple(descriptor) not in seen_descriptors:
                seen_descriptors.append(tuple(descriptor))
            record.update({"bbox": tuple(int(value) for value in bbox),
                "colour": colour, "descriptors": tuple(seen_descriptors),
                "last_seen_observation": now,
                "last_seen_observation_id": current_observation_id,
                "source_observation_id": current_object.source_observation_id,
                "detected_at": current_object.detected_at,
                "reused_unchanged": reused_unchanged})
            if record.get("descriptor") is None:
                record["descriptor"] = tuple(descriptor)
            current.append(current_object)
        if incremental:
            self._incremental_candidates[descriptor] = {
                "observation_id": now,
                "observation_token": frame_context.get("observation_token"),
                "frame_identity": id(bgr),
                "source_observation_id": (str(observation_id)
                    if observation_id is not None else None),
                "detected_at": now,
                "candidates": tuple(candidates),
                "appearance": {row[4]: appearance_data[index]
                    for index, row in enumerate(candidates)},
                "origins": {bbox: candidate_origins.get(bbox, {
                    "source_observation_id": observation_id,
                    "detected_at": now}) for bbox in (row[4] for row in candidates)},
                "objects": tuple(current),
            }
        dormant = {}
        for identifier, state in tuple(states.items()):
            if identifier not in matched and state.missed < self.max_missed_observations:
                state.missed += 1
                state.age += 1
                if now - state.last_observed_at <= self.max_dormant_seconds:
                    displacement = tuple(a - b for a, b in
                        zip(state.state[:2, 0], state.last_observed_point))
                    dormant[identifier] = (state.as_object(displacement), state.missed)
            elif identifier not in matched and now - state.last_observed_at > self.max_dormant_seconds:
                states.pop(identifier, None)
                self._component_identity_by_track.pop((descriptor, identifier), None)
        self.tracks[descriptor] = current
        self.dormant[descriptor] = dormant
        active_component_ids = set(self._component_identity_by_track.values())
        for memory_id, record in tuple(self.component_memory.items()):
            if (memory_id not in active_component_ids and
                    now - float(record.get("last_seen_observation", now)) >
                        self.max_dormant_seconds):
                self.component_memory.pop(memory_id, None)
        if association_started_at is not None and operation_timings_ms is not None:
            operation_timings_ms["candidate_association_ms"] = (
                operation_timings_ms.get("candidate_association_ms", 0.0) +
                (perf_counter() - association_started_at) * 1000.0)
        if detector_profile is not None:
            detector_profile["eligible_pair_count"] = sum(
                len(edges) for edges in candidate_edges)
            detector_profile["association_ms"] = (perf_counter() -
                association_started_at) * 1000.0 if association_started_at is not None else 0.0
            detector_profile["total_duration_ms"] = (perf_counter() -
                detector_started_at) * 1000.0
            p06_profile.update({"descriptor": list(descriptor),
                "candidate_count": len(candidates), "track_count": len(previous),
                "eligible_pair_count": sum(len(edges) for edges in candidate_edges),
                "spatial_query_result_count": int(detector_profile.get(
                    "spatial_query_result_count", 0)),
                "spatial_query_group_count": int(detector_profile.get(
                    "spatial_query_group_count", 0)),
                "association_algorithm": "deterministic_local_matching"})
            pipeline_profile.setdefault("p06_calls", []).append(p06_profile)
            pipeline_profile.setdefault(f"{profile_stage}_calls", []).append(detector_profile)
        return current
