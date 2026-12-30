"""Episode-local colour components and short-range track association."""
from dataclasses import dataclass, replace
from collections import deque
from itertools import count
from math import dist, exp, floor, hypot, pi, sqrt
from time import monotonic, perf_counter

import cv2
import numpy as np
from scipy.optimize import linear_sum_assignment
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


@dataclass
class ComponentRecord:
    """Persistent identity and lifecycle for one colour-segmented component."""
    identifier: int
    bbox: tuple[int, int, int, int]
    centre: tuple[float, float]
    colour: str
    shape: str
    width: int
    height: int
    area: int
    confidence: float
    first_seen_observation: object
    last_seen_observation: object
    miss_count: int = 0
    lifecycle_status: str = "provisional"
    seen_count: int = 1


class ComponentRegistry:
    """Small deterministic, colour-scoped registry for consecutive observations."""

    def __init__(self, *, removal_misses=3):
        self.removal_misses = max(1, int(removal_misses))
        self.records = {}
        self._next_identifier = 1
        self._last_observation_by_colour = {}
        self._last_ids_by_colour = {}

    @staticmethod
    def _overlap(a, b):
        ax, ay, aw, ah = a
        bx, by, bw, bh = b
        left, top = max(ax, bx), max(ay, by)
        right, bottom = min(ax + aw, bx + bw), min(ay + ah, by + bh)
        intersection = max(0, right - left) * max(0, bottom - top)
        union = aw * ah + bw * bh - intersection
        return intersection / union if union else 0.0

    @staticmethod
    def _match_cost(record, component):
        bbox = tuple(int(value) for value in component["bbox"])
        centre = tuple(float(value) for value in component["centre"])
        width, height, area = (int(component[name]) for name in
            ("width", "height", "area"))
        if record.colour != component["colour"]:
            return None
        if (record.shape not in ("unknown", component["shape"]) and
                component["shape"] != "unknown"):
            return None
        size_ratios = (width / max(1, record.width),
            height / max(1, record.height), area / max(1, record.area))
        if not (.25 <= size_ratios[0] <= 4.0 and
                .25 <= size_ratios[1] <= 4.0 and
                .20 <= size_ratios[2] <= 5.0):
            return None
        overlap = ComponentRegistry._overlap(record.bbox, bbox)
        distance = hypot(centre[0] - record.centre[0],
            centre[1] - record.centre[1])
        diagonal = hypot(max(record.width, width), max(record.height, height))
        radius = max(12.0, diagonal * .75 + record.miss_count * 8.0)
        if distance > radius and overlap <= .05:
            return None
        shape_penalty = (0.0 if record.shape in ("unknown", component["shape"])
            or component["shape"] == "unknown" else .5)
        size_error = sum(abs(np.log(max(1e-6, ratio)))
            for ratio in size_ratios)
        return (distance / radius + (1.0 - overlap) * .65 +
            size_error * .12 + shape_penalty)

    def update(self, components, *, colour, observation_id):
        """Return component IDs aligned with input order; repeats are idempotent."""
        observation_id = observation_id if observation_id is not None else 0
        if self._last_observation_by_colour.get(colour) == observation_id:
            return self._last_ids_by_colour[colour]
        components = tuple(components)
        eligible_records = [record for record in self.records.values()
            if record.colour == colour and record.lifecycle_status != "removed"]
        possible = []
        for component_index, component in enumerate(components):
            for record in eligible_records:
                cost = self._match_cost(record, component)
                if cost is not None:
                    possible.append((cost, record.identifier, component_index))
        possible.sort()
        matched_records, matched_components = set(), set()
        assignments = {}
        for _cost, identifier, component_index in possible:
            if identifier in matched_records or component_index in matched_components:
                continue
            matched_records.add(identifier)
            matched_components.add(component_index)
            assignments[component_index] = identifier

        for record in eligible_records:
            if record.identifier in matched_records:
                continue
            record.miss_count += 1
            record.lifecycle_status = ("removed" if record.miss_count >=
                self.removal_misses else "inactive")

        result = []
        for component_index, component in enumerate(components):
            identifier = assignments.get(component_index)
            bbox = tuple(int(value) for value in component["bbox"])
            centre = tuple(float(value) for value in component["centre"])
            width, height, area = (int(component[name]) for name in
                ("width", "height", "area"))
            if identifier is None:
                identifier = self._next_identifier
                self._next_identifier += 1
                record = ComponentRecord(identifier, bbox, centre, colour,
                    component.get("shape", "unknown"), width, height, area,
                    float(component.get("confidence", 1.0)), observation_id,
                    observation_id)
                self.records[identifier] = record
            else:
                record = self.records[identifier]
                record.bbox = bbox
                record.centre = centre
                record.width, record.height, record.area = width, height, area
                record.confidence = float(component.get("confidence", 1.0))
                record.last_seen_observation = observation_id
                record.miss_count = 0
                record.seen_count += 1
                if record.shape == "unknown" and component.get("shape", "unknown") != "unknown":
                    record.shape = component["shape"]
                record.lifecycle_status = ("confirmed" if record.seen_count >= 2
                    else "provisional")
            result.append(identifier)
        result = tuple(result)
        self._last_observation_by_colour[colour] = observation_id
        self._last_ids_by_colour[colour] = result
        return result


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
        self.component_registry = ComponentRegistry()

    def __deepcopy__(self, memo):
        """Copy episode-local tracker state while rebuilding its ID counter."""
        import copy
        clone = type(self)()
        memo[id(self)] = clone
        for name in ("tracks", "dormant", "_states", "_last_timestamp",
                     "max_missed_observations", "max_dormant_seconds",
                     "appearance_templates", "track_appearance_templates",
                     "_last_identifier", "component_registry"):
            setattr(clone, name, copy.deepcopy(getattr(self, name), memo))
        clone.ids = count(clone._last_identifier + 1)
        return clone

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

    @staticmethod
    def _global_assignment(pair_costs, eligible, *, row_tiebreak=None,
                           profile=None, component_record=None):
        """Assign candidates by maximum eligible cardinality, then minimum cost."""
        pair_costs = np.asarray(pair_costs, dtype=float)
        eligible = np.asarray(eligible, dtype=bool)
        if pair_costs.shape != eligible.shape:
            raise ValueError("association costs and eligibility must have matching shapes")
        rows, columns = pair_costs.shape
        if rows == 0:
            return {}
        largest = float(np.max(pair_costs[eligible])) if np.any(eligible) else 1.0
        unmatched_cost = (rows + 1) * max(1.0, largest) + 1.0
        forbidden_cost = unmatched_cost * (rows + columns + 2)
        matrix_started_at = perf_counter() if profile is not None else None
        matrix = np.full((rows, columns + rows), forbidden_cost, dtype=float)
        matrix[:, :columns] = np.where(eligible, pair_costs, forbidden_cost)
        row_tiebreak = (tuple(range(rows)) if row_tiebreak is None else
            tuple(row_tiebreak))
        if len(row_tiebreak) != rows:
            raise ValueError("row tie-break values must match assignment rows")
        for index in range(rows):
            matrix[index, columns + index] = unmatched_cost + row_tiebreak[index] * 1e-9
        if matrix_started_at is not None:
            profile["matrix_construction_ms"] = profile.get(
                "matrix_construction_ms", 0.0) + (perf_counter() - matrix_started_at) * 1000.0
            if component_record is not None:
                component_record["assignment_matrix_rows"] = int(rows)
                component_record["assignment_matrix_columns"] = int(columns + rows)
        assignment_started_at = perf_counter() if profile is not None else None
        assigned_rows, assigned_columns = linear_sum_assignment(matrix)
        if assignment_started_at is not None:
            elapsed_ms = (perf_counter() - assignment_started_at) * 1000.0
            profile["hungarian_ms"] = profile.get("hungarian_ms", 0.0) + elapsed_ms
            if component_record is not None:
                component_record["hungarian_ms"] = elapsed_ms
        return {int(row): int(column) for row, column in zip(assigned_rows, assigned_columns)
                if column < columns and eligible[row, column]}

    @classmethod
    def _component_assignment(cls, candidate_edges, track_count, *, profile=None,
                              component_records=None):
        """Solve each independent component of the eligible candidate/track graph."""
        candidate_count = len(candidate_edges)
        graph_started_at = perf_counter() if profile is not None else None
        track_edges = [[] for _ in range(track_count)]
        for candidate_index, edges in enumerate(candidate_edges):
            for track_index, _cost in edges:
                track_edges[track_index].append(candidate_index)

        if graph_started_at is not None:
            profile["graph_construction_ms"] = profile.get(
                "graph_construction_ms", 0.0) + (perf_counter() - graph_started_at) * 1000.0

        assignments = {}
        visited_candidates = set()
        for seed in range(candidate_count):
            if seed in visited_candidates or not candidate_edges[seed]:
                continue
            graph_started_at = perf_counter() if profile is not None else None
            component_candidates = set()
            component_tracks = set()
            pending_candidates = [seed]
            while pending_candidates:
                candidate_index = pending_candidates.pop()
                if candidate_index in component_candidates:
                    continue
                component_candidates.add(candidate_index)
                visited_candidates.add(candidate_index)
                for track_index, _cost in candidate_edges[candidate_index]:
                    if track_index in component_tracks:
                        continue
                    component_tracks.add(track_index)
                    pending_candidates.extend(track_edges[track_index])

            if graph_started_at is not None:
                profile["graph_construction_ms"] = profile.get(
                    "graph_construction_ms", 0.0) + (perf_counter() - graph_started_at) * 1000.0
            rows = sorted(component_candidates)
            columns = sorted(component_tracks)
            column_indexes = {track_index: index
                for index, track_index in enumerate(columns)}
            matrix_started_at = perf_counter() if profile is not None else None
            costs = np.zeros((len(rows), len(columns)), dtype=float)
            eligible = np.zeros(costs.shape, dtype=bool)
            for local_row, candidate_index in enumerate(rows):
                for track_index, cost in candidate_edges[candidate_index]:
                    local_column = column_indexes[track_index]
                    costs[local_row, local_column] = cost
                    eligible[local_row, local_column] = True
            component_record = None
            if component_records is not None:
                component_record = {"candidate_count": len(rows),
                    "track_count": len(columns), "pair_matrix_rows": len(rows),
                    "pair_matrix_columns": len(columns)}
                component_records.append(component_record)
            if matrix_started_at is not None:
                profile["matrix_construction_ms"] = profile.get(
                    "matrix_construction_ms", 0.0) + (perf_counter() - matrix_started_at) * 1000.0
            for local_row, local_column in cls._global_assignment(
                    costs, eligible, row_tiebreak=rows, profile=profile,
                    component_record=component_record).items():
                assignments[rows[local_row]] = columns[local_column]
        return assignments

    @staticmethod
    def _connected_colour_components(hsv, colour, *, profile=None):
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

        kernel_size = min(7, max(3, round(min(width, height) / 150) | 1))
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

    def detect(self, bgr, descriptor, *, hsv=None, now=None,
               operation_timings_ms=None, component_cache=None,
               template_mask_cache=None, appearance_cache=None,
               template_gray_cache=None, include_appearance_signature=True,
               pipeline_profile=None, profile_stage="p03"):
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
        (kernel_size, count_labels, labels, stats, centers, _mask,
            component_geometry) = components
        minimum = max(MIN_COMPONENT_AREA_PX,
            int(width * height * MIN_COMPONENT_AREA_FRACTION))
        registry_cache_key = (cache_key, "persistent_component_ids")
        component_ids_by_label = (component_cache.get(registry_cache_key)
            if component_cache is not None else None)
        if component_ids_by_label is None:
            component_observations = []
            component_labels = []
            for component_index in range(1, count_labels):
                x, y, box_width, box_height, area = map(int, stats[component_index])
                if area < minimum or area / (width * height) > .24:
                    continue
                component_observations.append({
                    "bbox": (x, y, box_width, box_height),
                    "centre": tuple(map(float, centers[component_index])),
                    "width": box_width, "height": box_height, "area": area,
                    "colour": colour, "shape": "unknown", "confidence": 1.0})
                component_labels.append(component_index)
            persistent_ids = self.component_registry.update(component_observations,
                colour=colour, observation_id=now)
            component_ids_by_label = dict(zip(component_labels, persistent_ids))
            if component_cache is not None:
                component_cache[registry_cache_key] = component_ids_by_label
        component_bbox_ids = {}
        for component_index, identifier in component_ids_by_label.items():
            x, y, box_width, box_height, area = map(int, stats[component_index])
            component_bbox_ids[(x, y, box_width, box_height)] = (area, identifier)
        candidates = []
        descriptor_filter_started_at = perf_counter() if detector_profile is not None else None
        shape_size_validation_ms = 0.0
        for index in range(1, count_labels):
            x, y, w, h, area = map(int, stats[index])
            if area < minimum or area / (width * height) > .24:
                continue
            # Even a perfect shape score cannot meet the existing confidence
            # floor when .77 + .18 * size_fit is below .80.
            if .77 + .18 * self._size_fit(size, w, h, width, height, shape) < .80:
                continue
            geometry = component_geometry.get(index)
            if geometry is None:
                geometry = self._component_shape_features(labels, index,
                    stats[index])
                component_geometry[index] = geometry
            circularity, corners, fill = geometry
            shape_started_at = perf_counter() if detector_profile is not None else None
            shape_fit = self._shape_fit(shape, w, h, fill, circularity, corners)
            compatible = self._shape_compatible(shape, shape_fit, w, h,
                circularity, corners)
            if compatible:
                size_fit = self._size_fit(size, w, h, width, height, shape)
            else:
                size_fit = 0.0
            if shape_started_at is not None:
                shape_size_validation_ms += (perf_counter() - shape_started_at) * 1000.0
            if not compatible:
                continue
            # Colour establishes the candidate. Shape and size adjust confidence
            # without acting as brittle gates for animated or irregular sprites.
            confidence = .65 + .30 * (.15 + .25 * shape_fit + .60 * size_fit)
            if confidence < .80:
                continue
            candidates.append((tuple(map(float, centers[index])), max(w, h), area,
                               confidence, (x, y, w, h)))
        if descriptor_filter_started_at is not None:
            detector_profile["descriptor_filter_ms"] = (perf_counter() -
                descriptor_filter_started_at) * 1000.0
            detector_profile["shape_size_validation_ms"] = shape_size_validation_ms
            detector_profile["candidate_count_before_template"] = len(candidates)
        candidates.sort(key=lambda row: -row[2])
        component_merge_started_at = (perf_counter()
            if operation_timings_ms is not None else None)
        merged = self._merge_components(candidates, kernel_size)
        if component_merge_started_at is not None:
            operation_timings_ms["component_merge_ms"] = (
                operation_timings_ms.get("component_merge_ms", 0.0) +
                (perf_counter() - component_merge_started_at) * 1000.0)
        descriptor = tuple(descriptor)
        template_started_at = perf_counter() if detector_profile is not None else None
        candidates = self._template_candidates(bgr, descriptor, merged,
            hsv=hsv, colour_mask_cache=template_mask_cache,
            gray_cache=template_gray_cache, profile=detector_profile)
        if template_started_at is not None:
            detector_profile["appearance_template_ms"] = (perf_counter() -
                template_started_at) * 1000.0
        if detector_profile is not None:
            detector_profile["candidate_count"] = len(candidates)
        association_started_at = (perf_counter()
            if operation_timings_ms is not None or detector_profile is not None else None)
        states = self._states.setdefault(descriptor, {})
        for identifier, state in tuple(states.items()):
            if now - state.last_observed_at > self.max_dormant_seconds:
                states.pop(identifier, None)
                self.track_appearance_templates.pop((descriptor, identifier), None)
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
                        local_limit = max(14.0, min(limit,
                            1.5 * (diameter + state.size) + 12.0))
                        exact_radius = local_limit + track_slacks[track_index]
                        eligible = (delta_x * delta_x + delta_y * delta_y <=
                            exact_radius * exact_radius and .30 <= size_ratio <= 3.0)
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
                        cost = (distance + 100.0 * size_error + appearance_penalty +
                            state.identifier * 1e-9 + index * 1e-10)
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
                "spatial_query_group_count", 0)), "graph_construction_ms": 0.0,
            "matrix_construction_ms": 0.0, "hungarian_ms": 0.0}
            if detector_profile is not None else None)
        component_records = [] if detector_profile is not None else None
        for index, track_index in self._component_assignment(
                candidate_edges, len(previous), profile=p06_profile,
                component_records=component_records).items():
            state = previous[track_index]
            associated[index] = state
            matched.add(state.identifier)
        if detector_profile is not None:
            detector_profile["spatial_query_result_count"] = int(p06_profile.get(
                "spatial_query_result_count", 0))
            detector_profile["assignment_preparation_ms"] = (
                float(p06_profile.get("graph_construction_ms", 0.0)) +
                float(p06_profile.get("matrix_construction_ms", 0.0)))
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
            component_match = component_bbox_ids.get(tuple(bbox))
            component_id = component_match[1] if component_match is not None else None
            if component_id is None:
                best_component = None
                for component_bbox, (component_area, persistent_id) in component_bbox_ids.items():
                    overlap = ComponentRegistry._overlap(bbox, component_bbox)
                    if overlap > 0 and (best_component is None or
                            (overlap, component_area, -persistent_id) > best_component[:3]):
                        best_component = (overlap, component_area, -persistent_id,
                            persistent_id)
                if best_component is not None:
                    component_id = best_component[3]
            if component_id is not None and shape is not None:
                record = self.component_registry.records[component_id]
                if record.shape == "unknown":
                    record.shape = shape
            current.append(replace(state.as_object(delta, measured_point=point,
                appearance_similarity=similarity,
                displacement_start_at=displacement_start_at,
                displacement_end_at=displacement_end_at), detector_provenance=descriptor,
                appearance_signature=signature, component_id=component_id))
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
        self.tracks[descriptor] = current
        self.dormant[descriptor] = dormant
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
                "component_count": len(component_records),
                "components": component_records})
            pipeline_profile.setdefault("p06_calls", []).append(p06_profile)
            pipeline_profile.setdefault(f"{profile_stage}_calls", []).append(detector_profile)
        return current
