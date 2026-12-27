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
        self.ids = count(1)

    def detect(self, bgr, descriptor, *, hsv=None):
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
                perimeter = cv2.arcLength(contours[0], True)
                circularity = 4 * pi * cv2.contourArea(contours[0]) / max(1, perimeter ** 2)
                if shape == "round" and (ratio < .60 or circularity < .47):
                    continue
                if shape == "rectangular" and cv2.contourArea(contours[0]) / (w * h) < .54:
                    continue
            if shape == "elongated" and ratio > .60:
                continue
            candidates.append((tuple(map(float, centers[index])), max(w, h), area))
        candidates.sort(key=lambda row: -row[2])
        candidates = candidates[:96]
        previous = self.tracks.get(descriptor, ())
        limit = .09 * max(width, height)
        pairs = sorted((dist(point, obj.point), index, obj.id, obj)
                       for index, (point, _, _) in enumerate(candidates)
                       for obj in previous)
        associated = {}
        used = set()
        for distance, index, identifier, obj in pairs:
            if distance > limit:
                break
            if index not in associated and identifier not in used:
                associated[index] = obj
                used.add(identifier)
        current = []
        for index, (point, diameter, area) in enumerate(candidates):
            old = associated.get(index)
            delta = tuple(a - b for a, b in zip(point, old.point)) if old else None
            current.append(Object(old.id if old else next(self.ids), point, diameter,
                                  .95 if old and area >= 12 else .65, delta))
        self.tracks[descriptor] = current
        return current
