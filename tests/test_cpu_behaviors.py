from harnesses.cpu.behaviors import FollowPathConfig, follow_path_step


def test_follow_path_is_closed_loop_and_completes_at_endpoint():
    config = FollowPathConfig({"right": "ArrowRight", "left": "ArrowLeft",
                              "up": "ArrowUp", "down": "ArrowDown"})
    step = follow_path_step((10, 10), [(100, 10), (100, 100)], config)
    assert step.action == {"action": "press_key", "keys": ["ArrowRight"]}
    turn = follow_path_step((100, 10), [(100, 10), (100, 100)], config)
    assert turn.action == {"action": "press_key", "keys": ["ArrowDown"]}
    assert follow_path_step((98, 98), [(100, 100)], config).complete


def test_follow_path_has_no_action_without_recognized_control():
    step = follow_path_step((0, 0), [(100, 0)], FollowPathConfig({}))
    assert step.action is None
    assert "control" in step.reason
