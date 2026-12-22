from __future__ import annotations

import threading
import time
from types import SimpleNamespace

from agents._gcastarter.ppocr_shadow import PPOCRShadowWorker


class _Writer:
    def __init__(self):
        self.events = []

    def submit_event(self, event_type, payload, **kwargs):
        self.events.append((event_type, dict(payload), kwargs))

    def capture_observation(self, observation):
        self.observations = getattr(self, "observations", []) + [observation]

    def close(self):
        self.closed = True


def _wait_for(predicate, timeout=2.0):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if predicate():
            return True
        time.sleep(.005)
    return predicate()


def test_shadow_ocr_preserves_source_observation_correlation():
    writer = _Writer()
    worker = PPOCRShadowWorker(writer, processor_factory=lambda: lambda image: {
        "regions": [{"text": image.decode(), "confidence": .9}],
        "capabilities": {"GetScore": {"status": "missing"}},
        "latency_ms": {"detection": 1, "recognition": 2,
                       "extraction": 0, "total": 3}})
    try:
        observation = SimpleNamespace(image_bytes=b"screenshot-A", screenshot_path="/a.jpg",
            observation_id="episode-A:17", episode_id="episode-A", t=3.4,
            captured_at_monotonic_s=123.5, public_info={"game_id": "game-A"})
        assert worker.submit(observation, run_id="run-A", game_id="game-A")
        assert _wait_for(lambda: bool(writer.events))
    finally:
        worker.close()

    event_type, payload, kwargs = writer.events[0]
    assert event_type == "gcastarter.ppocrv5"
    assert payload["run_id"] == "run-A"
    assert payload["game_id"] == "game-A"
    assert payload["episode_id"] == "episode-A"
    assert payload["source_observation_id"] == "episode-A:17"
    assert payload["screenshot_path"] == "/a.jpg"
    assert payload["regions"][0]["text"] == "screenshot-A"
    assert payload["tool_results"]["GetTextRegions"]["measurements"]["count"] == 1
    assert payload["tool_results"]["GetScore"]["status"] == "missing"
    assert kwargs["observation_id"] == "episode-A:17"
    assert kwargs["screenshot_bytes"] == b"screenshot-A"


def test_shadow_ocr_processes_latest_waiting_frame_without_blocking_submitters():
    writer = _Writer()
    processing_started = threading.Event()
    release_processing = threading.Event()
    seen = []

    def process(image):
        seen.append(image.decode())
        if image == b"first":
            processing_started.set()
            assert release_processing.wait(2)
        return {"regions": [], "capabilities": {}, "latency_ms": {"total": 1}}

    worker = PPOCRShadowWorker(writer, processor_factory=lambda: process)
    try:
        def observation(index, image):
            return SimpleNamespace(image_bytes=image, screenshot_path=f"/{index}.jpg",
                observation_id=f"episode:{index}", episode_id="episode", t=index,
                captured_at_monotonic_s=float(index), public_info={})

        assert worker.submit(observation(1, b"first"), run_id="run", game_id="game")
        assert processing_started.wait(2)
        start = time.monotonic()
        assert worker.submit(observation(2, b"stale"), run_id="run", game_id="game")
        assert worker.submit(observation(3, b"latest"), run_id="run", game_id="game")
        assert time.monotonic() - start < .1
        release_processing.set()
        assert _wait_for(lambda: len(writer.events) == 2)
    finally:
        release_processing.set()
        worker.close()

    assert seen == ["first", "latest"]
    assert [event[1]["source_observation_id"] for event in writer.events] == [
        "episode:1", "episode:3"]


def test_shadow_ocr_submission_is_inert_without_debug_writer():
    from agents._gcastarter.v2 import GcaStarterV2Mixin

    class Policy(GcaStarterV2Mixin):
        debug_dump_enabled = False
        debug_dump_writer = None
        _ppocr_shadow = None

    policy = Policy()
    observation = SimpleNamespace(image_bytes=b"x")
    assert policy._submit_ppocr_shadow(observation) is False


def test_score_extraction_runs_without_debug_output_and_keeps_source_observation():
    scores = []
    worker = PPOCRShadowWorker(None, processor_factory=lambda: lambda _image: {
        "regions": [{"text": "Score 37", "confidence": .95}],
        "capabilities": {"GetScore": {"status": "found", "value": "37",
            "source_bbox": [3, 4, 40, 18]}},
        "latency_ms": {"total": 2}},
        score_callback=lambda value, source: scores.append((value, source)))
    observation = SimpleNamespace(image_bytes=b"latest", screenshot_path="/latest.jpg",
        observation_id="episode:7", episode_id="episode", t=1.4,
        captured_at_monotonic_s=11.2, public_info={})
    try:
        assert worker.submit(observation, run_id="run", game_id="game")
        assert _wait_for(lambda: bool(scores))
    finally:
        worker.close()

    score, source = scores[0]
    assert score == 37
    assert source.observation_id == "episode:7"
    assert source.timestamp_s == 1.4


def test_resource_counters_are_health_indicators_and_not_score():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "Energy: 24 (+1.0)", "bbox": [10, 10, 160, 30]},
        {"text": "Iron: 0", "bbox": [170, 50, 230, 70]},
        {"text": "Stone: 7", "bbox": [240, 90, 310, 110]},
        {"text": "Wood: 12", "bbox": [320, 130, 400, 150]},
    ], (640, 480))

    assert result["GetScore"]["status"] == "missing"
    health = result["GetHealth"]
    assert health["status"] == "found"
    assert [(item["kind"].casefold(), item["value"]) for item in health["indicators"]] == [
        ("energy", "24"), ("iron", "0"), ("stone", "7"), ("wood", "12")]
    assert health["indicators"][1]["source_bbox"] == [170, 50, 230, 70]


def test_resource_label_is_reported_when_ocr_cannot_read_its_number():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "Iron:", "bbox": [10, 10, 60, 30]},
        {"text": "日", "bbox": [62, 10, 82, 30]},
    ], (640, 480))

    assert result["GetScore"]["status"] == "missing"
    assert result["GetHealth"]["status"] == "found"
    assert result["GetHealth"]["indicators"][0]["kind"].casefold() == "iron"
    assert result["GetHealth"]["indicators"][0]["value"] is None


def test_high_score_is_separate_and_never_substitutes_for_current_score():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    for text, expected in (("Score: 10 High Score: 100", "10"),
                           ("High Score: 100 Score: 10", "10")):
        result = extract_capabilities([{"text": text, "bbox": [1, 2, 200, 30]}],
            (640, 480))
        assert result["GetScore"]["status"] == "found"
        assert result["GetScore"]["value"] == expected
        assert result["GetScore"]["high_score"] == "100"

    high_only = extract_capabilities([{"text": "High Score: 100",
        "bbox": [1, 2, 200, 30]}], (640, 480))["GetScore"]
    assert high_only["status"] == "missing"
    assert high_only["value"] is None
    assert high_only["high_score"] == "100"


def test_standalone_numeric_counter_is_not_assumed_to_be_score():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "Battery", "bbox": [10, 10, 60, 30]},
        {"text": "50", "bbox": [10, 35, 30, 55]},
    ], (640, 480))
    assert result["GetScore"]["status"] == "missing"


def test_resource_values_preserve_decimals_and_current_maximum():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "Energy: 1.5", "bbox": [10, 10, 100, 30]},
        {"text": "Battery: 28/50", "bbox": [10, 50, 130, 70]},
        {"text": "Energy: 0.5", "bbox": [10, 90, 100, 110]},
    ], (640, 480))
    assert [(item["value"], item.get("max_value")) for item in
            result["GetHealth"]["indicators"]] == [
        ("1.5", None), ("28", "50"), ("0.5", None)]


def test_standalone_v2_debug_policy_starts_ppocr_and_captures_observation(monkeypatch, tmp_path):
    import asyncio

    from agents._gcastarter.agent import GcaStarterV2Policy
    from agents._gcastarter import debug_dump, ppocr_shadow

    writer = _Writer()
    monkeypatch.setattr(debug_dump, "AsyncDebugDumpWriter", lambda *args, **kwargs: writer)
    monkeypatch.setattr(ppocr_shadow, "PPOCRShadowWorker", lambda debug_writer, **kwargs:
        PPOCRShadowWorker(debug_writer, processor_factory=lambda: lambda image: {
            "regions": [{"text": image.decode(), "confidence": .99}],
            "capabilities": {"StartRestart": {"status": "found"}},
            "latency_ms": {"total": 1}}, **kwargs))
    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path))
    monkeypatch.setenv("GCA_GGA_RUN_ID", "run-1")

    policy = GcaStarterV2Policy({"gcastarter_cpu_only": True, "gcastarter_debug": True})
    trace_events = []
    policy.trace_writer = SimpleNamespace(emit=lambda kind, payload, **kwargs:
        trace_events.append((kind, dict(payload), kwargs)))
    policy._activate_v2_episode = lambda *args: None
    game = SimpleNamespace(game_id="game-1", player=SimpleNamespace(
        context=SimpleNamespace(control_notes="Press Space to start"),
        controls=SimpleNamespace(allowed_keys=["Space"])), description="test game",
        width=640, height=480)

    async def exercise():
        await policy.activate(SimpleNamespace(game=game, episode_id="episode-1"))
        observation = SimpleNamespace(image_bytes=b"visible start screen", screenshot_path="/screen.jpg",
            observation_id="episode-1:1", episode_id="episode-1", t=0.2,
            captured_at_monotonic_s=12.0, public_info={})
        writer.capture_observation(observation)
        assert policy._submit_ppocr_shadow(observation)
        assert _wait_for(lambda: bool(writer.events))
        await policy.finish_episode()

    asyncio.run(exercise())

    assert writer.observations
    event_type, payload, kwargs = writer.events[0]
    assert event_type == "gcastarter.ppocrv5"
    assert payload["source_observation_id"] == "episode-1:1"
    assert payload["regions"][0]["text"] == "visible start screen"
    assert payload["tool_results"]["StartRestart"]["status"] == "found"
    assert kwargs["observation_id"] == "episode-1:1"
    assert any(kind == "gcastarter.ppocrv5" and payload["state"] == "started"
        for kind, payload, _ in trace_events)
    assert any(kind == "gcastarter.ppocrv5" and payload["state"] == "complete"
        for kind, payload, _ in trace_events)
    assert writer.closed


def test_shadow_extractor_reports_capabilities_with_regions_or_missing_status():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    regions = [
        {"text": "Score:", "bbox": [5, 5, 40, 20]},
        {"text": "46", "bbox": [41, 5, 55, 20]},
        {"text": "Health: 3", "bbox": [5, 25, 70, 42]},
        {"text": "Press Space to start", "bbox": [10, 60, 140, 80]},
    ]
    result = extract_capabilities(regions, (160, 100))

    assert result["GetTextRegions"] == {"status": "found", "count": 4}
    assert result["GetScore"]["status"] == "found"
    assert result["GetScore"]["value"] == "46"
    assert result["GetScore"]["source_region_indices"] == [0, 1]
    assert result["GetHealth"]["indicators"][0]["value"] == "3"
    assert result["StartRestart"]["start_key"] == "Space"
    assert result["ReadInstructions"]["status"] == "found"

    missing = extract_capabilities([], (160, 100))
    assert missing["GetTextRegions"]["status"] == "missing"
    assert missing["GetScore"]["status"] == "missing"
    assert missing["GetHealth"]["status"] == "missing"
    assert missing["StartRestart"]["status"] == "missing"
    assert missing["ReadInstructions"]["status"] == "missing"


def test_shadow_score_extractor_accepts_currency_symbols_as_score_identifiers():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    for text in ("$ 260", "£ 260", "€ 260", "$260", "£260", "€260"):
        result = extract_capabilities([{"text": text, "bbox": [5, 5, 70, 22]}],
            (160, 100))
        assert result["GetScore"]["status"] == "found"
        assert result["GetScore"]["value"] == "260"
        assert result["GetScore"]["text"] == text


def test_shadow_score_extractor_accepts_points_and_rejects_standalone_counter():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    for text in ("260 pts", "260 points", "260 pt"):
        result = extract_capabilities([{"text": text, "bbox": [5, 5, 70, 22]}],
            (160, 100))
        assert result["GetScore"]["status"] == "found"
        assert result["GetScore"]["value"] == "260"

    standalone = extract_capabilities([{"text": "260", "bbox": [5, 5, 40, 22]}],
        (160, 100))["GetScore"]
    assert standalone["status"] == "missing"
    assert standalone["value"] is None


def test_shadow_score_extractor_ignores_unlabeled_numeric_counters():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    score = extract_capabilities([
        {"text": "260", "bbox": [5, 5, 40, 22]},
        {"text": "3", "bbox": [5, 40, 20, 58]},
    ], (160, 100))["GetScore"]
    assert score["status"] == "missing"
    assert score["value"] is None


def test_ppocr_worker_iterates_numpy_detection_polygons_without_truth_check():
    import io
    import numpy as np
    from PIL import Image

    from agents._gcastarter.ppocr_worker import _regions_and_text

    image = Image.new("RGB", (20, 20), "white")
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")

    class Detector:
        def __init__(self, polygons):
            self.polygons = polygons

        def predict(self, _array):
            return [{"dt_polys": self.polygons}]

    class Recognizer:
        def predict(self, _crop):
            return [{"rec_text": "score", "rec_score": .9}]

    polygon = np.array([[[1, 1], [10, 1], [10, 8], [1, 8]]])
    size, regions, _, _ = _regions_and_text(Detector(polygon), Recognizer(), buffer.getvalue())
    assert size == (20, 20)
    assert len(regions) == 1
    assert regions[0]["text"] == "score"

    size, regions, _, _ = _regions_and_text(Detector(np.empty((0, 4, 2))), Recognizer(),
        buffer.getvalue())
    assert size == (20, 20)
    assert regions == []
