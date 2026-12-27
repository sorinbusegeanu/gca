"""Episode-local colour components and short-range track association."""
from dataclasses import dataclass
from itertools import count
from math import dist, pi

import cv2
import numpy as np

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


class Detector:
    def __init__(self):
        self.tracks = {}
        self.dormant = {}
        self.ids = count(1)

    def detect(self, bgr, descriptor, *, hsv=None):
        if (not isinstance(descriptor, (tuple, list)) or len(descriptor) != 3 or
                descriptor[0] not in COLOURS or
                descriptor[1] is not None and descriptor[1] not in SHAPES or
                descriptor[2] is not None and descriptor[2] not in SIZES):
            raise ValueError("invalid visual object descriptor")
        colour, shape, size = descriptor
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
            confidence = .65 + .30 * (.65 * shape_fit + .35 * size_fit)
            if confidence < .85:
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
        previous = [(obj, 0) for obj in self.tracks.get(descriptor, ())]
        previous.extend((obj, missed) for obj, missed in
            self.dormant.get(descriptor, {}).values() if missed <= 2)
        limit = .09 * max(width, height)
        pairs = []
        for index, (point, diameter, _, _confidence) in enumerate(candidates):
            for obj, missed in previous:
                predicted = obj.point
                if obj.displacement is not None:
                    predicted = tuple(value + delta * (missed + 1)
                        for value, delta in zip(obj.point, obj.displacement))
                distance = dist(point, predicted)
                size_ratio = diameter / max(1.0, obj.size)
                local_limit = max(14.0, min(limit,
                    1.5 * (diameter + obj.size) + 12.0))
                if distance <= local_limit and .30 <= size_ratio <= 3.0:
                    size_error = abs(np.log(max(1e-6, size_ratio)))
                    motion_error = 0.0
                    if obj.displacement is not None and not missed:
                        observed = tuple(a - b for a, b in zip(point, obj.point))
                        motion_error = dist(observed, obj.displacement)
                    # Rank with predicted motion and sprite size as well as
                    # distance. This avoids assigning an identity to whichever
                    # similar component happens to be nearest in this frame.
                    association_cost = distance + 10.0 * size_error + .15 * motion_error
                    pairs.append((association_cost, distance, index, obj.id,
                                  obj, missed))
        pairs.sort(key=lambda row: row[:4])
        ambiguous_candidates = set()
        ambiguous_tracks = set()
        by_candidate = {}
        by_track = {}
        for pair in pairs:
            by_candidate.setdefault(pair[2], []).append(pair)
            by_track.setdefault(pair[3], []).append(pair)

        def close_costs(rows):
            return (len(rows) > 1 and
                rows[1][0] - rows[0][0] <= max(2.0, .08 * rows[0][4].size))

        ambiguous_candidates.update(index for index, rows in by_candidate.items()
                                    if close_costs(rows))
        ambiguous_tracks.update(identifier for identifier, rows in by_track.items()
                                 if close_costs(rows))
        associated = {}
        used = set()
        matched = set()
        for _, _distance, index, identifier, obj, _missed in pairs:
            if index in ambiguous_candidates or identifier in ambiguous_tracks:
                continue
            if index not in associated and identifier not in used:
                associated[index] = obj
                used.add(identifier)
                matched.add(identifier)
        current = []
        for index, (point, diameter, area, confidence) in enumerate(candidates):
            old = associated.get(index)
            delta = tuple(a - b for a, b in zip(point, old.point)) if old else None
            current.append(Object(old.id if old else next(self.ids), point, diameter,
                min(.99, confidence + (.04 if old and area >= 12 else 0.0)), delta))
        dormant = {}
        for obj in self.tracks.get(descriptor, ()):
            if obj.id not in matched:
                dormant[obj.id] = (obj, 1)
        for obj, missed in self.dormant.get(descriptor, {}).values():
            if obj.id not in matched and missed < 2:
                dormant[obj.id] = (obj, missed + 1)
        self.tracks[descriptor] = current
        self.dormant[descriptor] = dormant
        return current
