import asyncio
import base64
from io import BytesIO
from pathlib import Path
from types import SimpleNamespace

from PIL import Image

from env.browser_manager import CDPScreenshotter, ScreenshotConfig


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
        callback({"data": base64.b64encode(b"frame").decode(), "sessionId": 3,
                  "metadata": {"timestamp": 1.25}})
        await asyncio.sleep(0)
        frame = screenshotter.latest_screencast_frame()
        assert frame and frame.data == b"frame" and frame.cdp_timestamp == 1.25
        assert len(screenshotter.screencast_frames) == 1
        assert any(method == "Page.screencastFrameAck" for method, _ in session.calls)
        await screenshotter.stop_screencast()
        assert "Page.screencastFrame" not in session.handlers

    asyncio.run(run())
