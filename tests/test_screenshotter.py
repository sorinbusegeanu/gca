import asyncio
import base64
import time
import threading
from io import BytesIO
from pathlib import Path
from types import SimpleNamespace

from PIL import Image

from env.browser_manager import BrowserConfig, BrowserGameManager, CDPScreenshotter, ScreenshotConfig
from env.browser_manager import ScreencastFrame
from harnesses.cpu.frames import CapturedFrame, preprocess_frame


def test_capture_reports_individual_timing_stages(tmp_path):
    image = Image.new("RGB", (8, 8), "white")
    buffer = BytesIO(); image.save(buffer, format="PNG")

    class Session:
        async def send(self, method, params):
            assert method == "Page.captureScreenshot"
            return {"data": base64.b64encode(buffer.getvalue()).decode()}

    async def run():
        screenshotter = CDPScreenshotter(ScreenshotConfig(8, 8, tmp_path))
        path = await screenshotter.capture(context=object(), page=object(), name="frame.png",
            new_cdp_session=lambda: asyncio.sleep(0, result=Session()))
        assert path.is_file()
        assert set(screenshotter.last_capture_timing_s) == {
            "session_acquisition_s", "screenshot_rpc_s", "decode_s",
            "normalization_s", "persistence_s", "total_s"}
        assert all(value >= 0 for value in screenshotter.last_capture_timing_s.values())

    asyncio.run(run())


def test_lean_capture_returns_ram_frame_without_persisting_screenshot(tmp_path):
    image = Image.new("RGB", (8, 8), "white")
    buffer = BytesIO(); image.save(buffer, format="PNG")
    class Session:
        async def send(self, method, params):
            return {"data": base64.b64encode(buffer.getvalue()).decode()}
    async def run():
        screenshotter = CDPScreenshotter(ScreenshotConfig(8, 8, tmp_path,
            persist_captures=False))
        capture = await screenshotter.capture_with_metadata(context=object(), page=object(),
            name="volatile.png", new_cdp_session=lambda: asyncio.sleep(0, result=Session()))
        assert capture.compressed_data and capture.visual_frame is not None
        assert not capture.path.exists()
        assert screenshotter._archive_queue.empty()
        await screenshotter.close()
    asyncio.run(run())


def test_unscored_warmup_capture_does_not_require_preprocessed_frame(tmp_path):
    image = Image.new("RGB", (8, 8), "white")
    buffer = BytesIO(); image.save(buffer, format="PNG")

    class Session:
        def __init__(self):
            self.calls = []

        async def send(self, method, params):
            self.calls.append(method)
            assert method == "Page.captureScreenshot"
            return {"data": base64.b64encode(buffer.getvalue()).decode()}

    async def run():
        manager = BrowserGameManager(BrowserConfig(game_url="http://example.test",
            width=8, height=8, screenshot_dir=tmp_path, persist_screenshots=False,
            capture_mode="periodic"))
        session = Session()
        manager.context = object()
        manager.page = object()
        manager._new_cdp_session = lambda: asyncio.sleep(0, result=session)
        manager._screenshotter.frame_preprocessor.latest = lambda **_kwargs: pytest.fail(
            "unscored warmup must not require a preprocessed gameplay frame")
        try:
            path = await manager.warmup_screenshot("warmup.png")
            assert session.calls == ["Page.captureScreenshot"]
            assert not path.exists()
            assert manager._screenshotter._episode_id == "unassigned"
            assert manager._screenshotter.frame_preprocessor.input.empty()
            assert manager._screenshotter.frame_preprocessor.output.occupancy == 0
        finally:
            await manager._screenshotter.close()

    asyncio.run(run())


def test_periodic_capture_timestamp_is_rpc_start_and_keeps_rpc_completion(tmp_path):
    image = Image.new("RGB", (8, 8), "white")
    buffer = BytesIO(); image.save(buffer, format="PNG")
    class Session:
        async def send(self, method, params):
            assert method == "Page.captureScreenshot"
            await asyncio.sleep(.01)
            return {"data": base64.b64encode(buffer.getvalue()).decode()}
    async def run():
        screenshotter = CDPScreenshotter(ScreenshotConfig(8, 8, tmp_path))
        capture = await screenshotter.capture_with_metadata(
            context=object(), page=object(), name="periodic.png",
            new_cdp_session=lambda: asyncio.sleep(0, result=Session()))
        assert capture.metadata["captured_at_monotonic_s"] < capture.metadata["rpc_completed_monotonic_s"]
        assert capture.metadata["timestamp_uncertain"] is False
        assert capture.metadata["persistence_latency_s"] is None
        assert capture.metadata["archive_enqueue_s"] >= 0
        await screenshotter.close()
    asyncio.run(run())


def test_harness_observation_accepts_capture_timestamp_uncertainty():
    from harnesses.base import HarnessObservation
    observation = HarnessObservation(step_index=1, t=0.2,
        captured_at_monotonic_s=12.0, capture_completed_monotonic_s=12.01,
        capture_timestamp_uncertain=True)
    assert observation.capture_timestamp_uncertain


def test_optional_screencast_keeps_bounded_fresh_frames_and_acks(tmp_path):
    class Session:
        def __init__(self):
            self.handlers = {}
            self.calls = []
        def on(self, name, handler):
            self.handlers[name] = handler
        def remove_listener(self, name, handler):
            self.handlers.pop(name, None)
        async def send(self, method, params=None):
            self.calls.append((method, params))

    async def run():
        session = Session()
        screenshotter = CDPScreenshotter(ScreenshotConfig(8, 8, tmp_path, screencast_max_frames=1))
        await screenshotter.start_screencast(context=object(), page=object(),
            new_cdp_session=lambda: asyncio.sleep(0, result=session), frames_per_second=20)
        callback = session.handlers["Page.screencastFrame"]
        for index in range(3):
            callback({"data": base64.b64encode(f"frame-{index}".encode()).decode(), "sessionId": index + 3,
                      "metadata": {"timestamp": 1.25 + index * .05}})
            if index < 2:
                await asyncio.sleep(.051)
        await asyncio.sleep(0)
        frame = screenshotter.latest_screencast_frame()
        assert frame and frame.data == b"frame-2" and frame.cdp_timestamp == 1.35
        assert len(screenshotter.screencast_frames) == 2
        start_params = next(params for method, params in session.calls
                            if method == "Page.startScreencast")
        assert start_params["everyNthFrame"] == 1
        assert screenshotter.screencast_frames_received == 3
        assert screenshotter.screencast_frames_accepted == 3
        assert screenshotter.screencast_frames_throttled == 0
        assert any(method == "Page.screencastFrameAck" for method, _ in session.calls)
        await screenshotter.stop_screencast()
        assert "Page.screencastFrame" not in session.handlers
        await screenshotter.close()

    asyncio.run(run())


def test_screencast_capture_preserves_jpeg_and_records_source_timestamp(tmp_path):
    class Session:
        def __init__(self): self.handlers = {}; self.calls = []
        def on(self, name, handler): self.handlers[name] = handler
        def remove_listener(self, name, handler): self.handlers.pop(name, None)
        async def send(self, method, params=None):
            self.calls.append(method)
            if method == "Page.captureScreenshot":
                raise AssertionError("fresh screencast frame should be selected")

    async def run():
        session = Session()
        image = Image.new("RGB", (8, 8), "red")
        buffer = BytesIO(); image.save(buffer, format="JPEG")
        screenshotter = CDPScreenshotter(ScreenshotConfig(8, 8, tmp_path,
            capture_mode="screencast"))
        await screenshotter.start_screencast(context=object(), page=object(),
            new_cdp_session=lambda: asyncio.sleep(0, result=session))
        session.handlers["Page.screencastFrame"]({"data": base64.b64encode(buffer.getvalue()).decode(),
            "sessionId": 1, "metadata": {"timestamp": 2.0}})
        await asyncio.sleep(0)
        result = await screenshotter.capture_with_metadata(context=object(), page=object(), name="stream.png",
            new_cdp_session=lambda: asyncio.sleep(0, result=session))
        path = result.path
        assert result.visual_frame is not None
        assert result.metadata["frame_id"] == result.visual_frame.frame_id
        assert result.metadata["captured_at_monotonic_s"] == result.visual_frame.captured_at_monotonic_s
        await screenshotter.await_archives((path,))
        with Image.open(path) as persisted:
            assert persisted.format == "JPEG" and persisted.size == (8, 8)
        assert path.suffix == ".jpg"
        assert result.metadata["source"] == "cdp_screencast"
        assert result.metadata["cdp_timestamp"] == 2.0
        assert result.metadata["timestamp_uncertain"] is True
        prior_frame = screenshotter.latest_screencast_frame()
        screenshotter.begin_episode(time.monotonic() + .001)
        assert screenshotter.latest_screencast_frame() is None
        assert prior_frame is not None and len(screenshotter.screencast_frames) == 0
        await screenshotter.stop_screencast()
        await screenshotter.close()

    asyncio.run(run())


def test_screencast_observation_uses_latest_completed_frame_not_dropped_raw_frame(tmp_path):
    image = Image.new("RGB", (16, 9), "purple")
    buffer = BytesIO(); image.save(buffer, format="JPEG")
    compressed = buffer.getvalue()

    class Session:
        async def send(self, method, params=None):
            if method == "Page.captureScreenshot":
                raise AssertionError("fresh prepared stream frame should avoid periodic fallback")

    async def run():
        screenshotter = CDPScreenshotter(ScreenshotConfig(
            16, 9, tmp_path, capture_mode="screencast", persist_captures=False))
        boundary = time.monotonic() - .01
        screenshotter.begin_episode(boundary, "stream-episode")
        received = time.monotonic()
        captured = received - .001
        prepared = preprocess_frame(CapturedFrame(
            41, "stream-episode", captured, received, compressed,
            source_format="jpeg", source="cdp_screencast", cdp_timestamp=12.5,
            timestamp_uncertainty_s=.005))
        screenshotter.frame_preprocessor.output.publish(prepared)
        screenshotter._frame_id = 42
        screenshotter.screencast_frames.append(ScreencastFrame(
            compressed, received, 12.55, 42, .005, received, False, "stream-episode"))
        result = await screenshotter.capture_with_metadata(
            context=object(), page=object(), name="stream.jpg",
            new_cdp_session=lambda: asyncio.sleep(0, result=Session()))
        assert result.visual_frame is prepared
        assert result.metadata["source"] == "cdp_screencast"
        assert result.metadata["frame_id"] == 41
        assert result.metadata["episode_id"] == "stream-episode"
        assert result.compressed_data == compressed
        assert result.metadata["captured_at_monotonic_s"] == captured
        await screenshotter.close()

    asyncio.run(run())


def test_screencast_mode_periodic_fallback_uses_shared_preprocessor(tmp_path):
    image = Image.new("RGB", (12, 8), "green")
    buffer = BytesIO(); image.save(buffer, format="PNG")
    class Session:
        async def send(self, method, params):
            assert method == "Page.captureScreenshot"
            return {"data": base64.b64encode(buffer.getvalue()).decode()}
    async def run():
        screenshotter = CDPScreenshotter(ScreenshotConfig(12, 8, tmp_path, capture_mode="screencast"))
        screenshotter.begin_episode(time.monotonic(), "fallback-ep")
        result = await screenshotter.capture_with_metadata(context=object(), page=object(), name="fallback.png",
            new_cdp_session=lambda: asyncio.sleep(0, result=Session()))
        assert result.visual_frame is not None
        assert result.visual_frame.episode_id == "fallback-ep"
        assert result.visual_frame.frame_id == result.metadata["frame_id"]
        assert result.visual_frame.source == "periodic_cdp_screenshot"
        assert result.metadata["source_frame_id"] == result.visual_frame.frame_id
        await screenshotter.close()
    asyncio.run(run())


def test_periodic_fallback_uses_exact_capture_when_preprocessor_misses_freshness_window(
        tmp_path, monkeypatch):
    image = Image.new("RGB", (12, 8), "orange")
    buffer = BytesIO(); image.save(buffer, format="PNG")

    class Session:
        async def send(self, method, params):
            assert method == "Page.captureScreenshot"
            return {"data": base64.b64encode(buffer.getvalue()).decode()}

    async def run():
        screenshotter = CDPScreenshotter(ScreenshotConfig(
            12, 8, tmp_path, capture_mode="screencast", persist_captures=False))
        screenshotter.begin_episode(time.monotonic(), "fresh-fallback-episode")
        # Reproduce a live preprocessor that is still running but cannot publish
        # within the freshness window. The current CDP response is still valid.
        monkeypatch.setattr(screenshotter.frame_preprocessor, "submit",
            lambda *_args, **_kwargs: None)
        result = await screenshotter.capture_with_metadata(
            context=object(), page=object(), name="fresh-fallback.png",
            new_cdp_session=lambda: asyncio.sleep(0, result=Session()))

        assert result.visual_frame is not None
        assert result.visual_frame.episode_id == "fresh-fallback-episode"
        assert result.visual_frame.frame_id == result.metadata["frame_id"]
        assert result.visual_frame.source == "periodic_cdp_screenshot"
        assert result.visual_frame.rgb_image().getpixel((0, 0)) == (255, 165, 0)
        assert result.metadata["preprocessing_fallback"] == "synchronous_current_capture"
        assert result.metadata["synchronous_preprocessing_s"] >= 0
        await screenshotter.close()

    asyncio.run(run())


def test_capture_returns_while_slow_archive_is_pending(tmp_path, monkeypatch):
    image = Image.new("RGB", (8, 8), "white")
    buffer = BytesIO(); image.save(buffer, format="PNG")
    entered, release = threading.Event(), threading.Event()
    original_write = Path.write_bytes
    def slow_write(path, data):
        entered.set()
        release.wait(2)
        return original_write(path, data)
    monkeypatch.setattr(Path, "write_bytes", slow_write)
    class Session:
        async def send(self, method, params): return {"data": base64.b64encode(buffer.getvalue()).decode()}
    async def run():
        screenshotter = CDPScreenshotter(ScreenshotConfig(8, 8, tmp_path))
        result = await asyncio.wait_for(screenshotter.capture_with_metadata(context=object(), page=object(),
            name="slow.png", new_cdp_session=lambda: asyncio.sleep(0, result=Session())), .5)
        assert result.visual_frame is not None
        assert entered.wait(1)
        release.set()
        await screenshotter.close()
    asyncio.run(run())


def test_archive_queue_overflow_materializes_from_bounded_memory_fallback(tmp_path, monkeypatch):
    image = Image.new("RGB", (8, 8), "white")
    buffer = BytesIO(); image.save(buffer, format="PNG")
    entered, release = threading.Event(), threading.Event()
    original_write = Path.write_bytes
    def slow_write(path, data):
        if path.name == "first.png":
            entered.set(); release.wait(2)
        return original_write(path, data)
    monkeypatch.setattr(Path, "write_bytes", slow_write)
    async def run():
        from env.browser_manager import ScreenshotCapture
        screenshotter = CDPScreenshotter(ScreenshotConfig(8, 8, tmp_path))
        first = ScreenshotCapture(tmp_path / "source.png", {}, compressed_data=buffer.getvalue())
        screenshotter._archive_queue.maxsize = 1
        assert screenshotter.schedule_archive(first.compressed_data, (tmp_path / "first.png",))
        assert entered.wait(1)
        occupied = tmp_path / "queued.png"
        assert screenshotter.schedule_archive(first.compressed_data, (occupied,))
        second = tmp_path / "second.png"
        assert not screenshotter.schedule_archive(first.compressed_data, (second,))
        release.set()
        assert await screenshotter.await_archives((tmp_path / "first.png", occupied, second))
        assert (tmp_path / "first.png").is_file() and occupied.is_file() and second.is_file()
        assert screenshotter.dropped_archive_requests >= 1
        await screenshotter.close()
    asyncio.run(run())
