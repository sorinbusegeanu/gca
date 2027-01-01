"""Small image utilities owned by the independent GCA V4 package."""
from __future__ import annotations

import io
from functools import cached_property

import cv2

import numpy as np
from PIL import Image


def grayscale_thumbnail(jpeg: bytes, size: tuple[int, int] = (96, 60)) -> np.ndarray:
    """Decode a screenshot into a compact grayscale frame for visual comparison."""
    with Image.open(io.BytesIO(jpeg)) as image:
        image.draft("L", (size[0] * 4, size[1] * 4))
        return np.asarray(image.convert("L").resize(size, Image.Resampling.BILINEAR),
                          dtype=np.float32)


def observation_grayscale(image: Image.Image) -> Image.Image:
    """Share the grayscale representation of an immutable gameplay frame."""
    if image.mode == "L":
        return image
    gray = image.info.get("_gcav4_gray")
    return gray if gray is not None else image.convert("L")


class ObservationFrame:
    """One decoded screenshot with image representations shared by V4 consumers."""

    def __init__(self, rgb: Image.Image):
        self.rgb = rgb
        self.gray = rgb.convert("L")
        rgb.info["_gcav4_gray"] = self.gray

    @classmethod
    def decode(cls, image_bytes: bytes) -> ObservationFrame:
        with Image.open(io.BytesIO(image_bytes)) as source:
            return cls(source.convert("RGB"))

    @cached_property
    def bgr(self) -> np.ndarray:
        return cv2.cvtColor(np.asarray(self.rgb), cv2.COLOR_RGB2BGR)

    @cached_property
    def hsv(self) -> np.ndarray:
        return cv2.cvtColor(self.bgr, cv2.COLOR_BGR2HSV)
