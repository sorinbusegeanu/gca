from pathlib import Path

from PIL import Image

from harnesses.base import ActionOutcome, HarnessObservation
from harnesses.vlm.temporal_memory import TemporalVisualMemory


def _frame(path: Path, color: tuple[int, int, int]) -> None:
    Image.new("RGB", (48, 32), color).save(path)


def test_temporal_memory_bounds_retains_scene_samples_and_actual_effects(tmp_path):
    memory = TemporalVisualMemory(recent_limit=3, representative_limit=3, effects_limit=4)
    paths = []
    for index in range(6):
        path = tmp_path / f"{index}.png"
        archive = tmp_path / f"archive_{index}.png"
        _frame(path, (index * 30, 10, 15))
        _frame(archive, (index * 30, 10, 15))
        paths.append(path)
        outcome = None if index == 0 else ActionOutcome(
            actions=({"action": "press_key", "key": "a"},), completed=True)
        memory.observe(HarnessObservation(
            step_index=index, t=index * 0.2, screenshot_path=path,
            episode_id="ep", observation_id=f"ep:{index}",
            scene_id="ep:0" if index < 4 else "ep:1", action_outcome=outcome,
            screenshot_archive_path=archive,
        ))
    assert len(memory._recent) == 3
    assert len(memory._representative) <= 3
    assert len(memory._effects) == 4
    assert all(effect.actions == ({"action": "press_key", "key": "a"},)
               for effect in memory._effects)
    assert any(effect.scene_changed for effect in memory._effects)
    selected = memory.selected(max_images=2)
    assert len(selected) <= 2
    assert selected[-1].screenshot == tmp_path / "archive_5.png"


def test_temporal_memory_is_episode_resettable(tmp_path):
    memory = TemporalVisualMemory()
    path = tmp_path / "screen.png"
    _frame(path, (0, 0, 0))
    memory.observe(HarnessObservation(step_index=0, t=0, screenshot_path=path))
    memory.clear()
    assert memory.summary() == {
        "observations_retained": 0,
        "representative_screenshots": 0,
        "effects": [],
    }


def test_temporal_memory_fingerprints_ram_only_visual_frame():
    from io import BytesIO
    import time
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame

    buffer = BytesIO()
    Image.new("RGB", (48, 32), (12, 34, 56)).save(buffer, format="PNG")
    now = time.monotonic()
    frame = preprocess_frame(CapturedFrame(7, "ram-ep", now, now, buffer.getvalue(),
        source_format="png", source="test"))
    memory = TemporalVisualMemory()
    effect = memory.observe(HarnessObservation(step_index=0, t=0,
        episode_id="ram-ep", observation_id="ram-ep:0", visual_frame=frame))
    assert effect is None
    assert len(memory._recent) == 1
    assert memory._recent[0].fingerprint
    assert memory._recent[0].fingerprint != "missing"


def test_action_effect_history_marks_repeated_no_change_as_stagnant(tmp_path):
    memory = TemporalVisualMemory(recent_limit=4, representative_limit=2)
    path = tmp_path / "unchanged.png"
    _frame(path, (30, 30, 30))
    memory.observe(HarnessObservation(step_index=0, t=0.0, screenshot_path=path,
                                     observation_id="ep:0", episode_id="ep"))
    effects = []
    for index in range(1, 5):
        effect = memory.observe(HarnessObservation(
            step_index=index, t=index * 0.2, screenshot_path=path,
            observation_id=f"ep:{index}", episode_id="ep",
            action_outcome=ActionOutcome(actions=({"action": "press_key", "key": "a"},)),
        ))
        effects.append(effect)
    assert [effect.assessment for effect in effects] == ["stagnant"] * 4
    assert effects[-1].actions == ({"action": "press_key", "key": "a"},)


def test_temporal_selector_retains_recent_strategic_frames(tmp_path):
    memory = TemporalVisualMemory(recent_limit=12, representative_limit=12)
    paths = []
    for index in range(12):
        path = tmp_path / f"strategic_{index}.png"
        _frame(path, (index * 18, 10, 20))
        paths.append(path)
        memory.observe(HarnessObservation(step_index=index, t=index, screenshot_path=path,
            episode_id="ep", observation_id=f"ep:{index}", scene_id="scene"))
    memory.mark_strategically_relevant("ep:3")
    memory.mark_strategically_relevant("ep:6")
    selected = memory.selected(max_images=6)
    ids = {item.observation_id for item in selected}
    assert "ep:3" in ids
    assert "ep:6" in ids
    assert len(selected) == 6
