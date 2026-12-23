from agents._gcastarter.ocr_comparison import OCRComparisonMetrics
from types import SimpleNamespace

from agents._gcastarter.ppocr_shadow import PPOCRShadowWorker
from agents._gcastarter.start_restart import LifecycleRecognition


def test_ocr_comparison_reports_only_aggregate_pair_metrics():
    metrics = OCRComparisonMetrics()
    metrics.record(tesseract_text="Press R to restart",
        ppocr_text="Press R to restart", tesseract_latency_ms=20,
        ppocr_latency_ms=100, tesseract_state="restart",
        ppocr_state="restart", combined_state="restart")
    metrics.record(tesseract_text="Score 10", ppocr_text="Score 11",
        tesseract_latency_ms=40, ppocr_latency_ms=120,
        tesseract_state="unknown", ppocr_state="active", combined_state="active")

    summary = metrics.summary()
    assert summary["paired_observations"] == 2
    assert summary["accuracy_ground_truth_available"] is False
    assert summary["exact_text_agreement_pct"] == 50.0
    assert summary["nonempty_transcript_pct"] == {"tesseract": 100.0, "ppocr": 100.0}
    assert summary["latency_ms"]["tesseract"]["mean"] == 30.0
    assert summary["latency_ms"]["ppocr"]["p95"] == 120.0
    assert summary["hypothetical_lifecycle_decision_counts"]["ppocr_only"] == 1
    assert summary["hypothetical_lifecycle_decision_counts"][
        "ppocr_changed_combined_state"] == 1
    assert "Press R" not in str(summary)


def test_shadow_worker_pairs_both_ocr_results_on_same_screenshot():
    class Writer:
        def __init__(self):
            self.events = []
        def submit_event(self, event_type, payload, **kwargs):
            self.events.append((event_type, dict(payload), kwargs))

    writer = Writer()
    tesseract_images = []
    worker = PPOCRShadowWorker(writer,
        processor_factory=lambda: lambda _image: {
            "regions": [{"text": "Press R to restart"}],
            "capabilities": {"StartRestart": {"state": "restart"}},
            "latency_ms": {"total": 90.0}},
        tesseract_comparator=lambda image: (tesseract_images.append(image) or
            LifecycleRecognition("unknown", "Press R to restart")))
    observation = SimpleNamespace(image_bytes=b"one-source-frame",
        screenshot_path="/frame.png", observation_id="ep:1",
        episode_id="ep", t=1.0, public_info={})
    try:
        assert worker.submit(observation, run_id="run", game_id="game")
        worker.flush()
    finally:
        worker.close()

    summaries = [payload for event, payload, _kwargs in writer.events
        if event == "gcastarter.ocr_comparison_summary"]
    assert len(summaries) == 1
    assert summaries[0]["paired_observations"] == 1
    assert summaries[0]["comparison_attempts"] == {
        "eligible_observations": 1, "submitted_observations": 1,
        "skipped_busy": 0, "comparison_errors": 0}
    assert summaries[0]["exact_text_agreement_pct"] == 100.0
    assert summaries[0]["hypothetical_lifecycle_decision_counts"]["ppocr_only"] == 1
    assert summaries[0]["hypothetical_lifecycle_decision_counts"][
        "ppocr_changed_combined_state"] == 1
    assert "Press R" not in str(summaries[0])
    assert tesseract_images == [b"one-source-frame"]


def test_shadow_worker_reports_comparison_failure_with_source_observation_id():
    class Writer:
        def __init__(self):
            self.events = []
        def submit_event(self, event_type, payload, **kwargs):
            self.events.append((event_type, dict(payload), kwargs))

    writer = Writer()
    worker = PPOCRShadowWorker(writer,
        processor_factory=lambda: lambda _image: {"regions": [],
            "capabilities": {}, "latency_ms": {"total": 1}},
        tesseract_comparator=lambda _image: (_ for _ in ()).throw(
            RuntimeError("tesseract unavailable")))
    observation = SimpleNamespace(image_bytes=b"same-source-frame",
        screenshot_path="/frame.png", observation_id="ep:failure",
        episode_id="ep", t=1.0, public_info={})
    try:
        assert worker.submit(observation, run_id="run", game_id="game")
        worker.flush()
    finally:
        worker.close()

    failures = [payload for event, payload, _kwargs in writer.events
        if event == "gcastarter.ocr_comparison"]
    assert failures == [{"status": "comparison_error",
        "source_observation_id": "ep:failure",
        "error": "RuntimeError: tesseract unavailable"}]


def test_shadow_worker_reports_busy_comparison_skips_in_pairing_coverage():
    import threading
    import time

    class Writer:
        def __init__(self):
            self.events = []
            self.second_ppocr_finished = threading.Event()
        def submit_event(self, event_type, payload, **kwargs):
            self.events.append((event_type, dict(payload), kwargs))
            if (event_type == "gcastarter.ppocrv5" and
                    payload.get("source_observation_id") == "ep:2" and
                    payload.get("status") == "complete"):
                self.second_ppocr_finished.set()

    writer = Writer()
    tesseract_started = threading.Event()
    release_tesseract = threading.Event()
    def compare(_image):
        tesseract_started.set()
        release_tesseract.wait(timeout=2)
        return LifecycleRecognition("unknown", "visible text")

    worker = PPOCRShadowWorker(writer,
        processor_factory=lambda: lambda _image: {"regions": [{"text": "visible text"}],
            "capabilities": {}, "latency_ms": {"total": 1}},
        tesseract_comparator=compare)
    def observation(number):
        return SimpleNamespace(image_bytes=f"frame-{number}".encode(),
            screenshot_path=f"/frame-{number}.png", observation_id=f"ep:{number}",
            episode_id="ep", t=float(number), public_info={})
    try:
        assert worker.submit(observation(1), run_id="run", game_id="game")
        assert tesseract_started.wait(timeout=1)
        assert worker.submit(observation(2), run_id="run", game_id="game")
        assert writer.second_ppocr_finished.wait(timeout=1)
        release_tesseract.set()
        worker.flush()
    finally:
        release_tesseract.set()
        worker.close()

    summaries = [payload for event, payload, _kwargs in writer.events
        if event == "gcastarter.ocr_comparison_summary"]
    assert len(summaries) == 1
    assert summaries[0]["comparison_attempts"] == {
        "eligible_observations": 2, "submitted_observations": 1,
        "skipped_busy": 1, "comparison_errors": 0}
    assert summaries[0]["paired_observations"] == 1
