"""Small game-independent image utilities shared by GCA Starter versions."""
from __future__ import annotations

import io

import numpy as np
from PIL import Image


def grayscale_thumbnail(jpeg: bytes, size: tuple[int, int] = (96, 60)) -> np.ndarray:
    """Decode a screenshot into a compact grayscale frame for visual comparison."""
    with Image.open(io.BytesIO(jpeg)) as image:
        image.draft("L", (size[0] * 4, size[1] * 4))
        return np.asarray(image.convert("L").resize(size, Image.Resampling.BILINEAR),
                          dtype=np.float32)
