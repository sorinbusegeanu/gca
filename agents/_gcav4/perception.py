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
SIZE_RANGES = {
    "tiny": (0, .001), "small": (.00003, .009),
    "medium": (.001, .07), "large": (.01, .30),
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
        if colour in HUES:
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
        count_labels, labels, stats, centers = cv2.connectedComponentsWithStats(mask)
        minimum, maximum = SIZE_RANGES.get(size, (0, .24))
        candidates = []
        for index in range(1, count_labels):
            x, y, w, h, area = map(int, stats[index])
            if area < 5 or not minimum <= area / (width * height) <= maximum:
                continue
            ratio = min(w, h) / max(w, h)
            if shape in {"round", "rectangular"}:
                component = (labels[y:y+h, x:x+w] == index).astype(np.uint8)
                contours, _ = cv2.findContours(component, cv2.RETR_EXTERNAL,
                                                cv2.CHAIN_APPROX_SIMPLE)
                contour = contours[0]
                perimeter = cv2.arcLength(contour, True)
                circularity = 4 * pi * cv2.contourArea(contour) / max(1, perimeter ** 2)
                corners = len(cv2.approxPolyDP(contour, .04 * perimeter, True))
                if shape == "round" and (ratio < .60 or circularity < .80 or corners < 6):
                    continue
                if shape == "rectangular" and (cv2.contourArea(contour) / (w * h) < .54 or
                                                corners > 6):
                    continue
            if shape == "elongated" and ratio > .60:
                continue
            candidates.append((tuple(map(float, centers[index])), max(w, h), area))
        candidates.sort(key=lambda row: -row[2])
        candidates = candidates[:96]
        descriptor = tuple(descriptor)
        previous = [(obj, 0) for obj in self.tracks.get(descriptor, ())]
        previous.extend((obj, missed) for obj, missed in
            self.dormant.get(descriptor, {}).values() if missed <= 2)
        limit = .09 * max(width, height)
        pairs = []
        for index, (point, diameter, _) in enumerate(candidates):
            for obj, missed in previous:
                predicted = obj.point
                if obj.displacement is not None:
                    predicted = tuple(value + delta * (missed + 1)
                        for value, delta in zip(obj.point, obj.displacement))
                distance = dist(point, predicted)
                size_ratio = diameter / max(1.0, obj.size)
                if distance <= limit and .45 <= size_ratio <= 2.2:
                    pairs.append((distance, index, obj.id, obj, missed))
        pairs.sort(key=lambda row: row[:3])
        associated = {}
        used = set()
        matched = set()
        for _, index, identifier, obj, _missed in pairs:
            if index not in associated and identifier not in used:
                associated[index] = obj
                used.add(identifier)
                matched.add(identifier)
        current = []
        for index, (point, diameter, area) in enumerate(candidates):
            old = associated.get(index)
            delta = tuple(a - b for a, b in zip(point, old.point)) if old else None
            current.append(Object(old.id if old else next(self.ids), point, diameter,
                                  .95 if old and area >= 12 else .65, delta))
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
