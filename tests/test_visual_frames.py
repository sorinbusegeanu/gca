from __future__ import annotations

from io import BytesIO
import time

from PIL import Image

from harnesses.cpu.frames import (CapturedFrame, FramePreprocessor,
    LatestQueue, VisualAlgorithmWorker, analyze_color, preprocess_frame)


def _packet(frame_id=1, *, episode="ep-a", size=(320, 120), color=(255, 0, 0)):
    image = Image.new("RGB", size, color)
    buffer = BytesIO(); image.save(buffer, format="JPEG", quality=90)
    now = time.monotonic()
    return CapturedFrame(frame_id, episode, now, now, buffer.getvalue())


def test_standard_representation_preserves_aspect_and_maps_coordinates():
    frame = preprocess_frame(_packet(size=(320, 120)))
    assert frame.grayscale_size == (160, 120)
    assert len(frame.grayscale_160x120) == 160 * 120
    assert frame.original_size == (320, 120)
    assert frame.active_box == (0, 30, 160, 90)
    assert frame.normalized_to_viewport(.5, .5) == (160.0, 60.0)
    # Letterbox coordinates map to the closest valid viewport edge.
    assert frame.normalized_to_viewport(.5, 0) == (160.0, 0.0)
    assert frame.rgb_image().size == (320, 120)


def test_latest_queue_is_bounded_and_replaces_oldest():
    queue = LatestQueue[int](2)
    queue.publish(1); queue.publish(2); queue.publish(3)
    assert queue.occupancy == 2 and queue.dropped == 1
    assert queue.latest() == 3 and queue.drain() == (2, 3)


def test_preprocessor_publishes_fresh_episode_local_frame_and_drops_old_work():
    processor = FramePreprocessor()
    try:
        processor.reset_episode("ep-a")
        processor.submit(_packet(1, episode="ep-a"))
        deadline = time.monotonic() + 2
        frame = None
        while time.monotonic() < deadline:
            frame = processor.latest(episode_id="ep-a")
            if frame:
                break
            time.sleep(.005)
        assert frame is not None and frame.frame_id == 1
        performance = processor.performance_snapshot()
        assert performance["processed_frames"] == 1
        assert performance["throughput_hz"] is None or performance["throughput_hz"] >= 0
        assert performance["last_latency_s"] >= 0
        processor.reset_episode("ep-b")
        assert processor.latest(episode_id="ep-b") is None
        assert processor.latest(episode_id="ep-a") is None
        processor.submit(_packet(2, episode="ep-a"))
        time.sleep(.03)
        assert processor.latest(episode_id="ep-b") is None
    finally:
        processor.close()


def test_preprocessor_does_not_offer_stale_frame_as_fresh():
    processor = FramePreprocessor()
    try:
        old = _packet(8, episode="old")
        packet = CapturedFrame(old.frame_id, old.episode_id,
            time.monotonic() - 2, time.monotonic(), old.compressed_rgb)
        processor.reset_episode("old")
        processor.submit(packet)
        deadline = time.monotonic() + 1
        while processor.find(8, episode_id="old") is None and time.monotonic() < deadline:
            time.sleep(.005)
        assert processor.find(8, episode_id="old") is not None
        assert processor.latest(episode_id="old", max_age_s=.25) is None
    finally:
        processor.close()


def test_independent_color_worker_publishes_correlated_frame_result():
    worker = VisualAlgorithmWorker("color-test", analyze_color)
    processor = FramePreprocessor()
    processor.subscribe(worker)
    try:
        processor.reset_episode("colors")
        processor.submit(_packet(4, episode="colors", color=(220, 20, 20)))
        deadline = time.monotonic() + 2
        result = None
        while time.monotonic() < deadline:
            result = worker.latest(episode_id="colors")
            if result:
                break
            time.sleep(.005)
        assert result is not None and result.frame_id == 4
        assert result.producer_id == "color-test" and result.confidence > 0
        assert result.payload["dominant_colors"]
    finally:
        processor.close()
        worker.close()
    assert not processor._thread.is_alive()
    assert not worker._thread.is_alive()


def test_visual_worker_logs_failure_and_recovers_on_later_frame(caplog):
    calls = []
    def flaky(frame):
        calls.append(frame.frame_id)
        if len(calls) == 1:
            raise RuntimeError("synthetic detector failure")
        return {"ok": True}, .9
    worker = VisualAlgorithmWorker("flaky-test", flaky, frequency_hz=100)
    try:
        first = preprocess_frame(_packet(1, episode="worker-recovery"))
        second = preprocess_frame(_packet(2, episode="worker-recovery"))
        worker.publish(first)
        deadline = time.monotonic() + 1
        while worker.error_count == 0 and time.monotonic() < deadline:
            time.sleep(.005)
        worker.publish(second)
        deadline = time.monotonic() + 2
        result = None
        while time.monotonic() < deadline:
            result = worker.latest(episode_id="worker-recovery")
            if result and result.frame_id == 2:
                break
            time.sleep(.005)
        assert result is not None and result.frame_id == 2
        assert worker.error_count == 1
        assert "visual worker flaky-test failed" in caplog.text
    finally:
        worker.close()


def test_visual_assessment_worker_accepts_ram_only_frame_and_tracks_source():
    import asyncio
    from harnesses.base import HarnessObservation
    from harnesses.cpu.visual import VisualPerformanceAssessor
    assessor = VisualPerformanceAssessor(stagnation_window=2)
    worker = assessor.enable_async_worker()
    processor = FramePreprocessor()
    processor.subscribe(worker)
    try:
        processor.reset_episode("ram-episode")
        packet = _packet(19, episode="ram-episode")
        frame = preprocess_frame(packet)
        worker.publish(frame)
        deadline = time.monotonic() + 2
        while worker.latest(episode_id="ram-episode") is None and time.monotonic() < deadline:
            time.sleep(.005)
        observation = HarnessObservation(step_index=2, t=.2, screenshot_path=None,
            visual_frame=frame, episode_id="ram-episode", observation_id="obs-19",
            captured_at_monotonic_s=frame.captured_at_monotonic_s)
        signal = asyncio.run(assessor.assess(None, observation))
        assert assessor.last_features is not None
        assert signal.observation_id == "ram-episode:19"
        assert signal.measured_at_monotonic_s == frame.captured_at_monotonic_s
        assert signal.source_frame_id == 19 and signal.new_evidence
        duplicate = asyncio.run(assessor.assess(None, observation))
        assert not duplicate.new_evidence
        assert duplicate.source_frame_id == 19 and assessor.last_features is None
    finally:
        processor.close()
        worker.close()


def test_visual_assessor_falls_back_to_current_periodic_frame_when_worker_is_late():
    import asyncio
    from harnesses.base import HarnessObservation
    from harnesses.cpu.visual import VisualPerformanceAssessor
    assessor = VisualPerformanceAssessor(stagnation_window=3)
    worker = assessor.enable_async_worker()
    try:
        signals = []
        frames = []
        for frame_id in range(10, 16):
            frame = preprocess_frame(_packet(frame_id, episode="periodic", color=(20, 20, 20)))
            frames.append(frame)
            obs = HarnessObservation(step_index=frame_id, t=frame_id / 5,
                screenshot_path=None, visual_frame=frame, episode_id="periodic",
                observation_id=f"periodic:{frame_id}",
                captured_at_monotonic_s=frame.captured_at_monotonic_s)
            signals.append(asyncio.run(assessor.assess(None, obs)))
        assert all(signal.new_evidence for signal in signals)
        assert [signal.source_frame_id for signal in signals] == list(range(10, 16))
        assert all("visual assessment pending" not in signal.evidence for signal in signals)
        assert signals[-1].stagnated is True
        assert assessor.last_features.source_episode_id == "periodic"
        duplicate = asyncio.run(assessor.assess(None, obs))
        assert not duplicate.new_evidence and "duplicate visual result" in duplicate.evidence
    finally:
        worker.close()


def test_reused_visual_workers_reset_cleanly_between_game_episodes():
    from harnesses.hybrid import HybridHarness
    harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
    workers = harness.enable_visual_workers()
    first = FramePreprocessor()
    second = FramePreprocessor()
    try:
        for worker in workers:
            first.subscribe(worker)
        first.reset_episode("game-one")
        first.submit(_packet(41, episode="game-one"))
        deadline = time.monotonic() + 2
        while workers[0].latest(episode_id="game-one") is None and time.monotonic() < deadline:
            time.sleep(.005)
        assert workers[0].latest(episode_id="game-one") is not None
        first.close()
        # Closing the browser-owned preprocessor must not close harness-owned workers.
        assert all(worker.is_alive for worker in workers)
        for worker in workers:
            second.subscribe(worker)
        second.reset_episode("game-two")
        assert all(worker.latest(episode_id="game-one") is None for worker in workers)
        second.submit(_packet(42, episode="game-two"))
        deadline = time.monotonic() + 2
        while workers[0].latest(episode_id="game-two") is None and time.monotonic() < deadline:
            time.sleep(.005)
        assert workers[0].latest(episode_id="game-two") is not None
        assert all(worker.is_alive for worker in workers)
        for worker in workers:
            worker.close()
        restarted = harness.enable_visual_workers()
        assert all(worker.is_alive for worker in restarted)
        assert all(old is not new for old, new in zip(workers, restarted))
        workers = restarted
    finally:
        first.close(); second.close()
        for worker in workers:
            worker.close()


