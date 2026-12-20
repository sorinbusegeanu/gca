"""Frame quantization shared by the GGA adapter and execution verifier.

The official GGA runtime computes a step's frame count as
``round(Fraction(duration_ms * FPS, 1000))``. Python's exact rational ``round``
uses ties-to-even, matching ``official_kaggle_gga/gga/inputs.py`` schedule().
"""
from __future__ import annotations

from fractions import Fraction
import math


def quantize_duration_frames(duration_ms: int | float, fps: int | float) -> int:
    """Return the official GGA frame count for a duration, rounded ties-to-even."""
    duration = float(duration_ms)
    rate = float(fps)
    if not math.isfinite(duration) or duration < 0:
        raise ValueError("duration_ms must be a finite non-negative number")
    if not math.isfinite(rate) or rate <= 0:
        raise ValueError("fps must be a finite positive number")
    duration_fraction = Fraction(str(duration_ms))
    fps_fraction = Fraction(str(fps))
    return max(0, round(duration_fraction * fps_fraction / 1000))
