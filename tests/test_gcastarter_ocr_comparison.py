from agents._gcastarter.ocr_comparison import OCRComparisonMetrics
from agents._gcastarter import start_restart
from agents._gcastarter.start_restart import LifecycleRecognition, StartRestart
from PIL import Image
from io import BytesIO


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
    assert summary["text_coverage_pct"] == {"tesseract": 100.0, "ppocr": 100.0}
    assert summary["latency_ms"]["tesseract"]["mean"] == 30.0
    assert summary["latency_ms"]["ppocr"]["p95"] == 120.0
    assert summary["lifecycle_decision_counts"]["ppocr_only"] == 1
    assert summary["lifecycle_decision_counts"]["ppocr_changed_combined_state"] == 1
    assert "Press R" not in str(summary)


def test_start_restart_pairs_only_same_observation_engine_results(monkeypatch):
    monkeypatch.setattr(start_restart, "recognize_lifecycle",
        lambda _image: LifecycleRecognition("unknown", "HP 5"))
    stream = BytesIO()
    Image.new("RGB", (40, 30), "black").save(stream, format="PNG")
    controller = StartRestart(asynchronous_ocr=False)

    controller.observe(stream.getvalue(), elapsed_s=0.0, observation_id="obs-1",
        ppocr_lifecycle={"state": "active", "text": "HP 5",
            "inference_latency_ms": 90.0},
        ppocr_source_observation_id="obs-1")
    controller.observe(stream.getvalue(), elapsed_s=0.2, observation_id="obs-2",
        ppocr_lifecycle={"state": "active", "text": "HP 5",
            "inference_latency_ms": 90.0},
        ppocr_source_observation_id="different-obs")

    summary = controller.ocr_comparison_summary()
    assert summary["paired_observations"] == 1
    assert summary["lifecycle_decision_counts"]["ppocr_only"] == 1
    assert summary["lifecycle_decision_counts"]["ppocr_changed_combined_state"] == 1
