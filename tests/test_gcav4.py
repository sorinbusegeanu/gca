import cv2
import numpy as np

from agents._gcav4.perception import Detector
from agents._gcav4.behaviour import combine_scores


def test_detector_preserves_multiple_same_colour_tracks():
    frame = np.zeros((200, 300, 3), np.uint8)
    cv2.circle(frame, (50, 50), 8, (0, 255, 0), -1)
    cv2.circle(frame, (200, 100), 8, (0, 255, 0), -1)
    detector = Detector()
    first = detector.detect(frame, ("green", None, None))
    second = detector.detect(frame, ("green", None, None))
    assert len(first) == 2
    assert {item.id for item in first} == {item.id for item in second}


def test_ucb_and_guidance_both_influence_selection():
    assert combine_scores({"a": 2, "b": 1}, {"a": 0, "b": 1}, 0.5) == "a"
    assert combine_scores({"a": 2, "b": 1}, {"a": 0, "b": 1}, 1.5) == "b"
    assert combine_scores({"a": 2, "b": 1}, {"a": 1, "b": 1}, 1.5) == "a"
