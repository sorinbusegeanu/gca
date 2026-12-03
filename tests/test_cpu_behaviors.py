from PIL import Image, ImageDraw

from harnesses.cpu.behaviors import FollowPathConfig, extract_path_centerline, follow_path_step


def test_follow_path_is_closed_loop_and_completes_at_endpoint():
    config = FollowPathConfig({"right": "ArrowRight", "left": "ArrowLeft",
                              "up": "ArrowUp", "down": "ArrowDown"})
    step = follow_path_step((10, 10), [(100, 10), (100, 100)], config)
    assert step.action == {"action": "press_keys", "keys": ["ArrowRight", "ArrowDown"], "duration": .2}
    turn = follow_path_step((100, 10), [(100, 10), (100, 100)], config)
    assert turn.action == {"action": "press_key", "key": "ArrowDown", "duration": .2}
    assert follow_path_step((98, 98), [(100, 100)], config).complete


def test_follow_path_has_no_action_without_recognized_control():
    step = follow_path_step((0, 0), [(100, 0)], FollowPathConfig({}))
    assert step.action is None
    assert "control" in step.reason


def test_follow_path_uses_nearest_forward_segment_and_progress():
    config = FollowPathConfig({"right": "d", "left": "a", "up": "w", "down": "s"}, lookahead_px=20)
    path = [(0, 0), (50, 0), (50, 50)]
    step = follow_path_step((50, 15), path, config, previous_progress_px=55)
    assert step.progress_px >= 55
    assert step.target[1] > 15
    assert step.action["key"] == "s"


def test_path_centerline_extraction_from_screenshot():
    image = Image.new("RGB", (80, 30), "black")
    ImageDraw.Draw(image).line((2, 15, 77, 15), fill=(255, 0, 0), width=5)
    points = extract_path_centerline(image,
        [{"lower": [230, 0, 0], "upper": [255, 30, 30]}], samples=16)
    assert len(points) >= 14
    assert all(abs(y - 15) <= 1 for _, y in points)
