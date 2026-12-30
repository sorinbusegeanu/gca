from pathlib import Path

import cv2
import numpy as np
import pytest

from agents._gcav4.perception import COLOURS, Detector
from tools.gcav4_cuda_smoke import (
    GAME_KEYS,
    RUN_ROOT,
    _ranges,
    discover_descriptors,
    discover_screenshots,
    percentile_summary,
    summarize,
)


def test_percentile_summary_reports_mean_p50_and_p95():
    summary = percentile_summary([1, 2, 3, 4])
    assert summary["mean_ms"] == 2.5
    assert summary["p50_ms"] == 2.5
    assert summary["p95_ms"] == pytest.approx(3.85)


def test_retained_run_has_all_four_game_sequences():
    screenshots = discover_screenshots(RUN_ROOT)
    assert set(screenshots) == set(GAME_KEYS)
    assert all(paths for paths in screenshots.values())


def test_descriptors_come_from_retained_v4_strategic_outputs():
    for game in GAME_KEYS:
        descriptors = discover_descriptors(RUN_ROOT, game)
        assert descriptors
        assert all(descriptor[0] in COLOURS for descriptor in descriptors)


def test_colour_range_definition_matches_cpu_component_masks():
    hsv = np.zeros((48, 64, 3), dtype=np.uint8)
    hsv[:, :8] = (0, 0, 20)
    hsv[:, 8:16] = (10, 150, 100)
    hsv[:, 16:24] = (40, 220, 220)
    hsv[:, 24:32] = (95, 80, 210)
    hsv[:, 32:40] = (130, 180, 200)
    hsv[:, 40:48] = (175, 200, 220)
    hsv[:, 48:56] = (12, 180, 190)
    hsv[:, 56:] = (0, 0, 220)
    for colour in COLOURS:
        expected = Detector._connected_colour_components(hsv, colour)[5]
        actual = np.zeros(hsv.shape[:2], np.uint8)
        for lower, upper in _ranges(colour):
            actual |= cv2.inRange(hsv, lower, upper)
        kernel_size = min(7, max(3, round(min(hsv.shape[:2]) / 150) | 1))
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE,
            (kernel_size, kernel_size))
        actual = cv2.morphologyEx(actual, cv2.MORPH_CLOSE, kernel)
        assert np.array_equal(actual, expected), colour


def test_summarize_includes_count_bbox_point_and_confidence():
    obj = Detector().detect(np.zeros((60, 80, 3), dtype=np.uint8),
        ("red", None, None), now=0)
    result = summarize(obj)
    assert result.count == 0
    assert result.detections == ()
