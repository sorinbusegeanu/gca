"""Episode-local colour components and short-range track association."""
from dataclasses import dataclass
from itertools import count
from math import dist, exp, hypot, pi, sqrt
from time import monotonic

import cv2
import numpy as np
from scipy.optimize import linear_sum_assignment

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
    age: int = 1
    missed: int = 0

    def predict(self, timestamp):
        dt = max(0.0, float(timestamp) - self.timestamp)
        if dt:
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
        return tuple(float(value) for value in self.state[:2, 0])

    def update(self, point, size, confidence, timestamp):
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
        self.age += 1
        self.missed = 0

    def as_object(self, displacement=None, measured_point=None):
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
            filtered_point=tuple(float(value) for value in self.state[:2, 0]))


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

    @staticmethod
    def _global_assignment(pair_costs, eligible):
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
        matrix = np.full((rows, columns + rows), forbidden_cost, dtype=float)
        matrix[:, :columns] = np.where(eligible, pair_costs, forbidden_cost)
        for index in range(rows):
            matrix[index, columns + index] = unmatched_cost + index * 1e-9
        assigned_rows, assigned_columns = linear_sum_assignment(matrix)
        return {int(row): int(column) for row, column in zip(assigned_rows, assigned_columns)
                if column < columns and eligible[row, column]}

    def detect(self, bgr, descriptor, *, hsv=None, now=None):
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
        hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV) if hsv is None else hsv
        height, width = hsv.shape[:2]
        if colour == "red":
            mask = np.zeros((height, width), np.uint8)
            for low, high in HUES["red"]:
                mask |= cv2.inRange(hsv, (low, 150, 100), (high, 255, 255))
        elif colour == "pink":
            # Blarglike's pale magenta sprites sit near hue 174 and can wrap
            # through hue zero after JPEG conversion. Saturation separates them
            # from saturated red targets.
            mask = cv2.inRange(hsv, (152, 55, 80), (179, 149, 255))
            mask |= cv2.inRange(hsv, (0, 55, 80), (5, 149, 255))
        elif colour in {"orange", "yellow"}:
            hue_ranges = HUES[colour]
            if colour == "orange":
                hue_ranges = ((8, 23),)
            else:
                hue_ranges = ((24, 42),)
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
            if colour == "pink":
                for low, high in HUES["red"]:
                    mask |= cv2.inRange(hsv, (low, 55, 150), (high, 180, 255))
        else:
            saturation = 255 if colour == "black" else 72
            v_min, v_max = {"black": (0, 47), "gray": (48, 178),
                            "white": (179, 255)}[colour]
            mask = cv2.inRange(hsv, (0, 0, v_min), (179, saturation, v_max))
        # Pixel-art sprites are often outlines and small disjoint colour blocks.
        # Close only tiny gaps so one sprite yields one colour component.
        kernel_size = min(7, max(3, round(min(width, height) / 150) | 1))
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE,
            cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kernel_size, kernel_size)))
        count_labels, labels, stats, centers = cv2.connectedComponentsWithStats(mask)
        minimum = max(7, int(width * height * .000008))
        expected_dimension = SIZE_DIMENSION_RANGES.get(size)
        candidates = []
        for index in range(1, count_labels):
            x, y, w, h, area = map(int, stats[index])
            if area < minimum or area / (width * height) > .24:
                continue
            ratio = min(w, h) / max(w, h)
            component = (labels[y:y+h, x:x+w] == index).astype(np.uint8)
            contours, _ = cv2.findContours(component, cv2.RETR_EXTERNAL,
                                            cv2.CHAIN_APPROX_SIMPLE)
            contour = contours[0]
            perimeter = cv2.arcLength(contour, True)
            circularity = min(1.0, 4 * pi * cv2.contourArea(contour) /
                max(1.0, perimeter ** 2))
            corners = len(cv2.approxPolyDP(contour, .04 * perimeter, True))
            fill = min(1.0, float(area) / max(1, w * h))
            shape_fit = 1.0
            if shape == "round":
                shape_fit = .25 + .55 * circularity + .20 * min(1.0, corners / 8)
            elif shape == "rectangular":
                shape_fit = .25 + .45 * fill + .30 * ratio
            elif shape == "elongated":
                shape_fit = .35 + .65 * (1.0 - ratio)
            dimension = min(w, h) / min(width, height)
            if expected_dimension is None:
                size_fit = 1.0
            else:
                lower, upper = expected_dimension
                if dimension < lower:
                    size_fit = max(0.0, dimension / max(lower, 1e-9))
                elif dimension > upper:
                    size_fit = max(0.0, upper / dimension)
                else:
                    size_fit = 1.0
            # Colour establishes the candidate. Shape and size adjust confidence
            # without acting as brittle gates for animated or irregular sprites.
            confidence = .65 + .30 * (.15 + .25 * shape_fit + .60 * size_fit)
            if confidence < .80:
                continue
            candidates.append((tuple(map(float, centers[index])), max(w, h), area,
                               confidence))
        candidates.sort(key=lambda row: -row[2])
        merged = []
        for point, diameter, area, confidence in candidates:
            match = next((index for index, prior in enumerate(merged)
                if dist(point, prior[0]) <= kernel_size * 2 and
                .15 <= diameter / max(1.0, prior[1]) <= 5.0), None)
            if match is None:
                merged.append((point, diameter, area, confidence))
                continue
            old_point, old_diameter, old_area, old_confidence = merged[match]
            total_area = old_area + area
            center = tuple((old_point[axis] * old_area + point[axis] * area) /
                max(1, total_area) for axis in (0, 1))
            merged[match] = (center, max(old_diameter, diameter,
                dist(old_point, point) + min(old_diameter, diameter)),
                total_area, max(old_confidence, confidence))
        candidates = sorted(merged, key=lambda row: -row[2])
        candidates = candidates[:96]
        descriptor = tuple(descriptor)
        states = self._states.setdefault(descriptor, {})
        for identifier, state in tuple(states.items()):
            if now - state.last_observed_at > self.max_dormant_seconds:
                states.pop(identifier, None)
            else:
                state.predict(now)
        previous = tuple(states.values())
        limit = .09 * max(width, height)
        pair_costs = np.zeros((len(candidates), len(previous)), dtype=float)
        eligible = np.zeros(pair_costs.shape, dtype=bool)
        for index, (point, diameter, _area, _confidence) in enumerate(candidates):
            for track_index, state in enumerate(previous):
                predicted = tuple(float(value) for value in state.state[:2, 0])
                distance = dist(point, predicted)
                size_ratio = diameter / max(1.0, state.size)
                local_limit = max(14.0, min(limit,
                    1.5 * (diameter + state.size) + 12.0))
                prediction_slack = min(16.0, state.missed * 4.0 +
                    .15 * hypot(*state.state[2:, 0]))
                if distance > local_limit + prediction_slack or not .30 <= size_ratio <= 3.0:
                    continue
                size_error = abs(np.log(max(1e-6, size_ratio)))
                # The predicted-position residual already incorporates the
                # Kalman velocity estimate; size remains an independent cue.
                pair_costs[index, track_index] = (distance + 100.0 * size_error +
                    state.identifier * 1e-9 + index * 1e-10)
                eligible[index, track_index] = True
        associated = {}
        matched = set()
        for index, track_index in self._global_assignment(pair_costs, eligible).items():
            state = previous[track_index]
            associated[index] = state
            matched.add(state.identifier)
        current = []
        for index, (point, diameter, area, confidence) in enumerate(candidates):
            state = associated.get(index)
            if state is None:
                identifier = next(self.ids)
                state = _TrackState(identifier,
                    np.asarray((*point, 0.0, 0.0), dtype=float).reshape(4, 1),
                    np.diag((9.0, 9.0, 10_000.0, 10_000.0)), now, now,
                    tuple(map(float, point)), float(diameter), float(confidence))
                states[identifier] = state
                matched.add(identifier)
                delta = None
            else:
                delta = tuple(a - b for a, b in
                    zip(point, state.last_observed_point))
                state.update(point, diameter,
                    min(.99, confidence + (.04 if area >= 12 else 0.0)), now)
            current.append(state.as_object(delta, measured_point=point))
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
        return current
