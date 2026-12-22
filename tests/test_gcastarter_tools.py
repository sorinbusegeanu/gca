from __future__ import annotations

from types import SimpleNamespace

import numpy as np


def _source(observation_id="obs-1", timestamp_s=1.0):
    from agents._gcastarter.observation_tools import ScreenshotEvidence
    return ScreenshotEvidence(image_bytes=b"source", observation_id=observation_id,
        screenshot_path="screenshots/obs-1.jpg", timestamp_s=timestamp_s)


def test_ocr_tools_return_consistent_measurements_and_source_evidence():
    from agents._gcastarter.observation_tools import (
        GetHealth, GetScore, GetTextRegions, OCRToolInput, ReadInstructions)

    request = OCRToolInput(source=_source(), regions=({"bbox": [1, 2, 20, 12],
        "text": "Score 12", "confidence": 0.93},), capabilities={
            "GetScore": {"status": "found", "value": "12", "source_bbox": [1, 2, 20, 12]},
            "GetHealth": {"status": "missing", "indicators": []},
            "ReadInstructions": {"status": "found", "text": "Press Space to start."}})

    regions = GetTextRegions(request)
    score = GetScore(request)
    health = GetHealth(request)
    instructions = ReadInstructions(request)

    assert regions.status == "found"
    assert regions.measurements["regions"][0]["confidence"] == 0.93
    assert score.measurements["value"] == 12
    assert score.source.observation_id == "obs-1"
    assert health.status == "missing" and health.uncertainty
    assert instructions.measurements["text"] == "Press Space to start."


def test_missing_ocr_capability_is_uncertain_and_keeps_screenshot_reference():
    from agents._gcastarter.observation_tools import GetScore, OCRToolInput

    result = GetScore(OCRToolInput(source=_source("obs-9", 9.0)))

    assert result.status == "uncertain"
    assert result.source.observation_id == "obs-9"
    assert result.uncertainty
    assert result.measurements["value"] is None


def test_get_score_is_stateless_and_returns_none_for_unreliable_numeric_text():
    from agents._gcastarter.observation_tools import GetScore, OCRToolInput

    first = GetScore(OCRToolInput(source=_source("obs-a"), capabilities={
        "GetScore": {"status": "found", "value": "Score 12"}}))
    second = GetScore(OCRToolInput(source=_source("obs-b"), capabilities={
        "GetScore": {"status": "found", "value": "13"}}))

    assert first.measurements["value"] is None
    assert first.status == "uncertain"
    assert second.measurements["value"] == 13
    assert second.source.observation_id == "obs-b"


def test_v2_queues_scalar_score_readings_without_owning_score_history():
    import queue
    from agents._gcastarter.v2 import GcaStarterV2Mixin
    from agents.gcastarter import NotebookExplorer
    from agents._gcastarter.observation_tools import GetScore, OCRToolInput

    policy = object.__new__(GcaStarterV2Mixin)
    policy.explorer = NotebookExplorer(seed=7)
    policy._pending_score_results = queue.SimpleQueue()
    policy._score_context_generation = 0
    for timestamp, value in ((1.0, "20"), (2.0, "24")):
        result = GetScore(OCRToolInput(source=_source(f"obs-{timestamp}", timestamp),
            capabilities={"GetScore": {"status": "found", "value": value}}))
        policy._pending_score_results.put((0, result.measurements["value"], timestamp,
            f"obs-{timestamp}", ("script", "script-a"), f"exec-{timestamp}", True))

    readings = policy._collect_v2_score_readings(2.0)
    assert [item["value"] for item in readings] == [20, 24]
    assert all(item["arm"] == ("script", "script-a") for item in readings)
    assert all(item["execution_id"].startswith("exec-") for item in readings)
    assert policy.explorer.last_cumulative_score is None


def test_v2_score_readings_keep_source_observation_and_execution_attribution(monkeypatch):
    import queue
    import threading
    from agents._gcastarter.v2 import GcaStarterV2Mixin
    from agents.gcastarter import NotebookExplorer

    policy = object.__new__(GcaStarterV2Mixin)
    policy.explorer = NotebookExplorer(seed=7)
    policy._pending_score_results = queue.SimpleQueue()
    policy._score_context_generation = 3
    policy._score_source_generations = {}
    policy._score_source_lock = threading.Lock()
    policy._ppocr_shadow = SimpleNamespace(submit=lambda *args, **kwargs: True)
    policy._context = SimpleNamespace(game=SimpleNamespace(game_id="game"))
    monkeypatch.setenv("GCA_GGA_RUN_ID", "run")
    observation = SimpleNamespace(observation_id="ep:22")
    previous = {"script_id": "script-a", "script_execution_id": "exec-a"}
    assert policy._submit_ppocr_shadow(observation, previous=previous,
        reward_eligible=True)
    policy._receive_v2_score_result(15, _source("ep:22", 2.2))

    reading, = policy._collect_v2_score_readings(3.0)
    assert reading == {"value": 15, "source_observation_id": "ep:22",
        "source_timestamp_s": 2.2,
        "arm": ("script", "script-a"), "execution_id": "exec-a"}


def test_start_restart_tool_preserves_controller_result_and_source():
    from agents._gcastarter.observation_tools import StartRestart, StartRestartInput
    expected = SimpleNamespace(state="restart", action={"keys": ["r"]},
        owns_input=True, reason="visible restart prompt", transition_confirmed=False,
        attempt_id="attempt-1")
    calls = []

    class Controller:
        def observe(self, image, **kwargs):
            calls.append((image, kwargs))
            return expected

    result = StartRestart(StartRestartInput(controller=Controller(), source=_source(),
        elapsed_s=1.0, instructions="Press R to restart."))

    assert result.value is expected
    assert result.measurements["state"] == "restart"
    assert result.measurements["owns_input"] is True
    assert result.source.observation_id == "obs-1"
    assert calls[0][0] == b"source"


def test_visual_change_tool_reuses_cpu_mean_and_changed_fraction_measurements():
    from agents._gcastarter.observation_tools import DetectVisualChange, VisualChangeInput

    prior = np.zeros((60, 96), dtype=np.float32)
    current = prior.copy()
    current[0, 0] = 24
    result = DetectVisualChange(VisualChangeInput(previous=prior, current=current,
        previous_observation_id="obs-1", observation_id="obs-2", timestamp_s=2.0))

    assert np.isclose(result.measurements["mean_absolute_pixel_change"], 24 / (60 * 96))
    assert np.isclose(result.measurements["changed_fraction"], 1 / (60 * 96))
    assert result.source.related_observation_ids == ("obs-1", "obs-2")


def test_stability_and_visual_reference_tools_return_scored_evidence():
    from io import BytesIO
    from PIL import Image
    from agents._gcastarter.observation_tools import (
        DetectScreenStability, MatchVisualReference, ScreenStabilityInput,
        ScreenshotEvidence, VisualReferenceInput)

    def image_bytes(color):
        stream = BytesIO()
        Image.new("RGB", (96, 60), color).save(stream, format="PNG")
        return stream.getvalue()

    first = image_bytes("#333333")
    second = image_bytes("#333333")
    sources = (ScreenshotEvidence(first, "obs-1", None, 1.0),
        ScreenshotEvidence(second, "obs-2", None, 1.2),
        ScreenshotEvidence(second, "obs-3", None, 1.4))
    stable = DetectScreenStability(ScreenStabilityInput(screenshots=sources))
    matched = MatchVisualReference(VisualReferenceInput(
        screenshot=Image.open(BytesIO(second)).convert("RGB"),
        reference=Image.open(BytesIO(first)).convert("RGB"),
        source=__import__("agents._gcastarter.observation_tools",
            fromlist=["SourceEvidence"]).SourceEvidence(observation_id="obs-3")))

    assert stable.measurements["is_stable"] is True
    assert stable.source.related_observation_ids == ("obs-1", "obs-2", "obs-3")
    assert matched.measurements["matches"] is True
    assert matched.measurements["similarity"] == 1.0
