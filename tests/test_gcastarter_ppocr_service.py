from __future__ import annotations

import threading
from types import MethodType
import time
from types import SimpleNamespace

import pytest

from agents._gcastarter.ppocr_service import PPOCRService


def test_production_ppocr_detector_uses_v6_tiny_native_resolution_profile(tmp_path):
    from agents._gcastarter import ppocr_worker

    captured = {}

    def detector_factory(**kwargs):
        captured.update(kwargs)
        return object()

    ppocr_worker._create_detector(detector_factory, tmp_path, "gpu:0")

    assert captured == {
        "model_name": "PP-OCRv6_tiny_det",
        "model_dir": str(tmp_path / "models/ocr/PP-OCRv6_tiny_det"),
        "device": "gpu:0",
        "limit_side_len": 4000,
        "limit_type": "max",
    }


def test_production_ppocr_recognizer_uses_project_model_directory(tmp_path):
    from agents._gcastarter import ppocr_worker

    captured = {}
    def recognizer_factory(**kwargs):
        captured.update(kwargs)
        return object()

    ppocr_worker._create_recognizer(recognizer_factory, tmp_path, "gpu:0")

    assert captured == {"model_name": "PP-OCRv6_tiny_rec",
        "model_dir": str(tmp_path / "models/ocr/PP-OCRv6_tiny_rec"),
        "device": "gpu:0"}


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


def test_ppocr_service_ocr_preserves_source_observation_correlation():
    writer = _Writer()
    worker = PPOCRService(writer, processor_factory=lambda: lambda image: {
        "regions": [{"text": image.decode(), "confidence": .9}],
        "ocr_passes": [{"pass_id": "original", "detected_region_count": 1,
            "analyzed_detected_region_count": 1, "disposition": "final_result"}],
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
    assert payload["ocr_passes"][0]["pass_id"] == "original"
    assert payload["ocr_passes"][0]["analyzed_detected_region_count"] == 1
    assert payload["tool_results"]["GetTextRegions"]["measurements"]["count"] == 1
    assert payload["tool_results"]["GetScore"]["status"] == "missing"
    assert kwargs["observation_id"] == "episode-A:17"
    assert kwargs["screenshot_bytes"] == b"screenshot-A"


def test_ppocr_service_traces_device_and_completion_without_debug_writer():
    class Trace:
        def __init__(self):
            self.events = []
        def emit(self, event_type, payload, **kwargs):
            self.events.append((event_type, dict(payload), kwargs))

    class Processor:
        inference_device = "gpu:0"
        def __call__(self, _image):
            return {"regions": [{"text": "private OCR text"}],
                "capabilities": {}, "latency_ms": {"total": 8}}

    trace = Trace()
    worker = PPOCRService(None, trace_writer=trace, processor_factory=Processor)
    try:
        assert worker.wait_until_ready(timeout_s=1) == "gpu:0"
        observation = SimpleNamespace(image_bytes=b"frame", screenshot_path=None,
            observation_id="episode:trace", episode_id="episode", t=1.0)
        assert worker.submit(observation, run_id="run", game_id="game")
        worker.flush()
    finally:
        worker.close()

    ready = next(payload for kind, payload, _ in trace.events
        if kind == "gcastarter.ppocrv5" and payload.get("state") == "worker_ready")
    completed = next(payload for kind, payload, _ in trace.events
        if kind == "gcastarter.ppocrv5" and payload.get("state") == "complete")
    assert ready["inference_device"] == "gpu:0"
    assert completed["inference_device"] == "gpu:0"
    assert completed["source_observation_id"] == "episode:trace"
    assert completed["region_count"] == 1
    assert "regions" not in completed


def test_ppocr_worker_honors_explicit_cpu_device_override(monkeypatch):
    from agents._gcastarter.ppocr_worker import _inference_device

    class GpuPaddle:
        @staticmethod
        def is_compiled_with_cuda():
            return True

        class device:
            class cuda:
                @staticmethod
                def device_count():
                    return 1

    monkeypatch.setenv("GCA_PPOCR_DEVICE", "cpu")
    assert _inference_device(GpuPaddle) == "cpu"


def test_ppocr_service_worker_delivers_source_correlated_resource_indicators():
    from agents._gcastarter.observation_tools import ScreenshotEvidence, ToolResult
    delivered = []
    worker = PPOCRService(None, processor_factory=lambda: lambda image: {
        "regions": [], "capabilities": {"GetHealth": {"status": "found",
            "indicators": [{"name": "Stone", "value": "12"}]}}},
        indicator_callback=lambda result, source: delivered.append((result, source)))
    observation = SimpleNamespace(image_bytes=b"frame", screenshot_path="/frame.jpg",
        observation_id="ep:4", episode_id="ep", t=2.0, public_info={})
    try:
        assert worker.submit(observation, run_id="run", game_id="game")
        assert _wait_for(lambda: bool(delivered))
    finally:
        worker.close()
    result, source = delivered[0]
    assert isinstance(result, ToolResult)
    assert result.measurements["indicators"] == [{"name": "Stone", "value": "12"}]
    assert isinstance(source, ScreenshotEvidence)
    assert source.observation_id == "ep:4"
    assert source.timestamp_s == 2.0


def test_ppocr_service_can_keep_instruction_and_lifecycle_without_gameplay_measurements():
    delivered = []
    debug_events = []
    class DebugWriter:
        def submit_event(self, event_type, payload, **kwargs):
            debug_events.append((event_type, payload))

    worker = PPOCRService(DebugWriter(), processor_factory=lambda: lambda image: {
        "regions": [{"text": "Score 99"}], "capabilities": {
            "GetScore": {"status": "found", "value": "99"},
            "GetHealth": {"status": "found", "indicators": [
                {"name": "Lives", "value": "3"}]},
            "ReadInstructions": {"status": "found", "text": "Press Space"},
            "StartRestart": {"status": "found", "state": "active"}}},
        enable_gameplay_measurements=False,
        score_callback=lambda *args: delivered.append(("score", args)),
        indicator_callback=lambda *args: delivered.append(("indicator", args)),
        text_callback=lambda *args: delivered.append(("text", args)),
        lifecycle_callback=lambda *args: delivered.append(("lifecycle", args)))
    observation = SimpleNamespace(image_bytes=b"frame", screenshot_path="/frame.jpg",
        observation_id="ep:measurements-disabled", episode_id="ep", t=2.0,
        public_info={})
    try:
        assert worker.submit(observation, run_id="run", game_id="game")
        assert _wait_for(lambda: any(kind == "lifecycle" for kind, _ in delivered))
    finally:
        worker.close()
    assert [kind for kind, _ in delivered] == ["lifecycle"]
    completed = next(payload for event, payload in debug_events
        if event == "gcastarter.ppocrv5")
    assert "ReadInstructions" in completed["tool_results"]
    assert "StartRestart" in completed["tool_results"]
    assert not {"GetScore", "GetHealth", "GetTextRegions"} & set(
        completed["tool_results"])
    assert not {"GetScore", "GetHealth", "GetTextRegions"} & set(
        completed["capabilities"])
    assert "ReadInstructions" in completed["capabilities"]
    assert "StartRestart" in completed["capabilities"]


def test_ppocr_service_worker_delivers_get_text_regions_with_source_evidence():
    from agents._gcastarter.observation_tools import ScreenshotEvidence, ToolResult
    delivered = []
    worker = PPOCRService(None, processor_factory=lambda: lambda image: {
        "regions": [{"text": "Cannot reach that block", "bbox": [5, 8, 120, 22],
            "confidence": .91}], "capabilities": {}},
        text_callback=lambda result, source: delivered.append((result, source)))
    observation = SimpleNamespace(image_bytes=b"frame", screenshot_path="/frame.jpg",
        observation_id="ep:8", episode_id="ep", t=4.25, public_info={})
    try:
        assert worker.submit(observation, run_id="run", game_id="game")
        assert _wait_for(lambda: bool(delivered))
    finally:
        worker.close()
    result, source = delivered[0]
    assert isinstance(result, ToolResult)
    assert result.measurements["regions"][0]["text"] == "Cannot reach that block"
    assert isinstance(source, ScreenshotEvidence)
    assert source.observation_id == "ep:8"
    assert source.timestamp_s == 4.25


def test_ppocr_service_worker_records_debug_cpu_utilization_with_observation_correlation():
    class DebugSink:
        def submit_event(self, *_args, **_kwargs):
            pass

    class TraceSink:
        def __init__(self):
            self.events = []
        def emit(self, event_type, payload, **kwargs):
            self.events.append((event_type, payload, kwargs))

    trace = TraceSink()
    worker = PPOCRService(DebugSink(), trace_writer=trace,
        processor_factory=lambda: lambda _image: {"regions": [], "capabilities": {}})
    observation = SimpleNamespace(image_bytes=b"frame", screenshot_path="/frame.jpg",
        observation_id="ep:cpu", episode_id="ep", t=3.0, public_info={})
    try:
        assert worker.submit(observation, run_id="run", game_id="game")
        assert _wait_for(lambda: any(event[0] == "gcastarter.performance"
            for event in trace.events))
    finally:
        worker.close()
    event = next(event for event in trace.events
        if event[0] == "gcastarter.performance")
    assert event[1]["metric_id"] == "P12"
    assert event[1]["process_role"] in {"ppocr_worker_process", "ppocr_worker_thread"}
    assert event[2]["correlations"]["observation_id"] == "ep:cpu"


def test_indicator_change_logging_preserves_missing_values_and_correlates_scripts():
    from agents._gcastarter.gameplay import GcaStarterGameplayMixin
    policy = SimpleNamespace(_pending_indicator_results=__import__("queue").SimpleQueue(),
        _indicator_baselines={}, _score_context_generation=0,
        _objective_indicators=[{"name": "Iron", "kind": "resource",
            "bbox_normalized": [0, 0, .1, .1],
            "reward_semantics": {"direction": "increase", "group": "upgrade"}}],
        _indicator_source_generations={}, _indicator_source_execution_snapshots={},
        _score_source_lock=threading.Lock(),
        _lifecycle_state="active", _gameplay_confirmed=True,
        _score_execution_history=[{"execution_id": "exec-1", "context_generation": 0,
            "arm": ("script", "script-A"),
            "started_at_s": 1.1, "completed_at_s": 1.8}], events=[],
        _lifecycle_confirmed_at=None)
    policy._take_lifecycle_buffered_evidence = MethodType(
        GcaStarterGameplayMixin._take_lifecycle_buffered_evidence, policy)
    policy._indicator_numeric_value = GcaStarterGameplayMixin._indicator_numeric_value
    policy._emit_debug_event = lambda kind, payload: policy.events.append((kind, dict(payload)))
    policy._emit_score_debug_events = lambda *_args: None
    policy._indicator_source_generations["o1"] = 0
    policy._indicator_source_execution_snapshots["o1"] = ()
    GcaStarterGameplayMixin._receive_indicator_result(policy,
        SimpleNamespace(measurements={"indicators": [{"name": "Iron", "value": "10"}]}),
        SimpleNamespace(observation_id="o1", timestamp_s=1.0))
    assert GcaStarterGameplayMixin._collect_indicator_changes(policy, 1.0) == []
    policy._indicator_source_generations["o2"] = 0
    policy._indicator_source_execution_snapshots["o2"] = ()
    GcaStarterGameplayMixin._receive_indicator_result(policy,
        SimpleNamespace(measurements={"indicators": [{"name": "Iron", "value": None}]}),
        SimpleNamespace(observation_id="o2", timestamp_s=1.5))
    assert GcaStarterGameplayMixin._collect_indicator_changes(policy, 1.5) == []
    policy._indicator_source_generations["o3"] = 0
    policy._indicator_source_execution_snapshots["o3"] = ({
        "execution_id": "exec-1", "context_generation": 0,
        "arm": ("script", "script-A"), "started_at_s": 1.1,
        "completed_at_s": 1.8, "physical_execution_status": "completed"},)
    GcaStarterGameplayMixin._receive_indicator_result(policy,
        SimpleNamespace(measurements={"indicators": [{"name": "Iron", "value": "13"}]}),
        SimpleNamespace(observation_id="o3", timestamp_s=2.0))
    # A later OCR result with a missing value must not replace or shadow the
    # source-time execution snapshot for the valid increase at o3.
    policy._indicator_source_generations["o4"] = 0
    policy._indicator_source_execution_snapshots["o4"] = ()
    GcaStarterGameplayMixin._receive_indicator_result(policy,
        SimpleNamespace(measurements={"indicators": [{"name": "Iron", "value": None}]}),
        SimpleNamespace(observation_id="o4", timestamp_s=2.0))
    reward_changes = GcaStarterGameplayMixin._collect_indicator_changes(policy, 2.0)
    assert reward_changes[0]["reward_semantics"] == {
        "direction": "increase", "group": "upgrade"}
    assert reward_changes[0]["executions"][0]["script_id"] == "script-A"
    changes = [payload for kind, payload in policy.events
        if kind == "gcastarter.objective_indicator_change"]
    assert len(changes) == 1
    assert changes[0]["indicator_name"] == "Iron"
    assert changes[0]["previous_value"] == 10.0
    assert changes[0]["current_value"] == 13.0
    assert changes[0]["direction"] == "positive"
    assert changes[0]["previous_source_observation_id"] == "o1"
    assert changes[0]["source_observation_id"] == "o3"
    assert changes[0]["executions"] == [{"script_id": "script-A",
        "execution_id": "exec-1", "started_at_s": 1.1, "completed_at_s": 1.8,
        "input_bearing": None, "physical_execution_status": "completed"}]
    policy._indicator_source_generations["o4"] = 0
    GcaStarterGameplayMixin._receive_indicator_result(policy,
        SimpleNamespace(measurements={"indicators": [{"name": "Iron", "value": "9"}]}),
        SimpleNamespace(observation_id="o4", timestamp_s=3.0))
    GcaStarterGameplayMixin._collect_indicator_changes(policy, 3.0)
    changes = [payload for kind, payload in policy.events
        if kind == "gcastarter.objective_indicator_change"]
    assert changes[1]["direction"] == "negative"
    assert changes[1]["delta"] == -4.0


def test_indicator_baseline_is_reset_with_lifecycle_score_context():
    from agents._gcastarter.gameplay import GcaStarterGameplayMixin
    resets = []
    policy = SimpleNamespace(_score_context_generation=0,
        _score_source_lock=threading.Lock(), _score_source_generations={"s": 0},
        _indicator_source_generations={"i": 0},
        _pending_score_results=__import__("queue").SimpleQueue(),
        _pending_indicator_results=__import__("queue").SimpleQueue(),
        _indicator_baselines={"iron": {"value": 10}},
        _score_execution_history=[], events=[], debug_dump_writer=None,
        _trace_writer=None,
        explorer=SimpleNamespace(reset_score_baseline=lambda **kwargs: resets.append(kwargs),
            take_score_debug_events=lambda: []))
    policy._emit_debug_event = lambda kind, payload: policy.events.append((kind, dict(payload)))
    policy._emit_score_debug_events = lambda *_args: None
    GcaStarterGameplayMixin._invalidate_score_context(policy, reason="lifecycle_restart",
        source_observation_id="o5", source_timestamp_s=4.0)
    assert policy._indicator_baselines == {}
    assert policy._indicator_source_generations == {}
    assert policy.events[-1][0] == "gcastarter.objective_indicator_baselines_reset"
    assert policy.events[-1][1]["reason"] == "lifecycle_restart"


def test_gameplay_text_observation_preserves_ocr_and_overlapping_execution_evidence():
    import queue
    from agents._gcastarter.gameplay import GcaStarterGameplayMixin
    policy = SimpleNamespace(debug_dump_writer=object(), _score_context_generation=0,
        _score_source_lock=threading.Lock(), _gameplay_text_source_generations={"o2": 0},
        _pending_gameplay_text_results=queue.SimpleQueue(),
        _gameplay_text_observations=__import__("collections").deque(maxlen=64),
        _score_execution_history=[{"execution_id": "exec-1", "context_generation": 0,
            "arm": ("script", "script-A"),
            "started_at_s": 1.0, "completed_at_s": 2.0}],
        _lifecycle_state="active", _gameplay_confirmed=True, events=[],
        _lifecycle_confirmed_at=None)
    policy._take_lifecycle_buffered_evidence = MethodType(
        GcaStarterGameplayMixin._take_lifecycle_buffered_evidence, policy)
    policy._emit_debug_event = lambda kind, payload: policy.events.append((kind, dict(payload)))
    GcaStarterGameplayMixin._receive_gameplay_text_result(policy,
        SimpleNamespace(measurements={"regions": [{"text": "Cannot reach that block",
            "bbox": [1, 2, 3, 4], "confidence": .9}]}),
        SimpleNamespace(observation_id="o2", timestamp_s=2.2))
    GcaStarterGameplayMixin._collect_gameplay_text_observations(policy, 2.2)
    event_type, payload = policy.events[0]
    assert event_type == "gcastarter.gameplay_text_observation"
    assert payload["source_observation_id"] == "o2"
    assert payload["source_timestamp_s"] == 2.2
    assert payload["regions"][0]["text"] == "Cannot reach that block"
    assert payload["executions"] == [{"script_id": "script-A", "execution_id": "exec-1",
        "started_at_s": 1.0, "completed_at_s": 2.0, "requested_inputs": None}]


def test_lifecycle_context_invalidation_clears_queued_text_and_failure_dedup_state():
    from agents._gcastarter.gameplay import GcaStarterGameplayMixin
    policy = SimpleNamespace(_score_context_generation=0,
        _score_source_lock=threading.Lock(), _score_source_generations={},
        _indicator_source_generations={}, _gameplay_text_source_generations={"o1": 0},
        _pending_score_results=__import__("queue").SimpleQueue(),
        _pending_indicator_results=__import__("queue").SimpleQueue(),
        _pending_gameplay_text_results=__import__("queue").SimpleQueue(),
        _indicator_baselines={}, _gameplay_text_observations=__import__("collections").deque([
            {"source_observation_id": "o1"}], maxlen=64),
        _failure_assessment_keys={("o1", "x", ())}, _score_execution_history=[],
        debug_dump_writer=None, _trace_writer=None,
        explorer=SimpleNamespace(reset_score_baseline=lambda **kwargs: None,
            take_score_debug_events=lambda: []))
    policy._pending_gameplay_text_results.put((0, [{"text": "cannot"}], 1.0, "o1"))
    policy._emit_score_debug_events = lambda *_args: None
    policy._emit_debug_event = lambda *_args: None
    GcaStarterGameplayMixin._invalidate_score_context(policy, reason="lifecycle_restart")
    assert policy._pending_gameplay_text_results.empty()
    assert not policy._gameplay_text_observations
    assert not policy._failure_assessment_keys
    assert not policy._gameplay_text_source_generations


def test_failure_assessment_requires_exact_ocr_and_source_execution_evidence():
    from agents._gcastarter.gameplay import GcaStarterGameplayMixin
    policy = SimpleNamespace(debug_dump_writer=object(), _failure_assessment_keys=set(), events=[],
        _gameplay_text_observations=[{"source_observation_id": "o2",
            "source_timestamp_s": 2.2, "regions": [{"text": "Cannot reach that block"}],
            "executions": [{"script_id": "script-A", "execution_id": "exec-1"}]}])
    policy._emit_debug_event = lambda kind, payload: policy.events.append((kind, dict(payload)))
    accepted = GcaStarterGameplayMixin._record_failure_assessments(policy, [
        {"source_observation_id": "o2", "failure_message": "Cannot reach that block",
         "associated_execution_ids": ["exec-1", "fabricated"],
         "script_relevance": "relevant", "relevance_assessment": "The message names a block interaction."},
        {"source_observation_id": "o2", "failure_message": "Enemy defeated",
         "associated_execution_ids": ["exec-1"], "script_relevance": "relevant",
         "relevance_assessment": "unsupported quote."}], request_id="req-1",
        request_source_observation_id="o3", response_timestamp_s=3.0)
    assert len(accepted) == 1
    assert accepted[0]["original_ocr_text"] == "Cannot reach that block"
    assert accepted[0]["identified_failure_message"] == "Cannot reach that block"
    assert accepted[0]["associated_executions"] == [{"script_id": "script-A",
        "execution_id": "exec-1"}]
    assert accepted[0]["request_source_observation_id"] == "o3"


def test_ppocr_service_worker_delivers_start_restart_with_its_source_screenshot():
    writer = _Writer()
    delivered = []
    worker = PPOCRService(writer, processor_factory=lambda: lambda image: {
        "regions": [], "capabilities": {"StartRestart": {
            "status": "found", "state": "restart", "text": "Game over. Press R to restart.",
            "restart_key": "r", "start_key": None,
            "button_coordinates_normalized": None}}},
        lifecycle_callback=lambda result, source, image: delivered.append(
            (result, source, image)))
    observation = SimpleNamespace(image_bytes=b"restart-screen", screenshot_path="/restart.jpg",
        observation_id="ep:restart", episode_id="ep", t=8.0,
        captured_at_monotonic_s=8.0, public_info={})
    try:
        assert worker.submit(observation, run_id="run", game_id="game")
        assert _wait_for(lambda: bool(delivered))
    finally:
        worker.close()

    result, source, image = delivered[0]
    assert result.measurements["state"] == "restart"
    assert result.source.observation_id == "ep:restart"
    assert source.observation_id == "ep:restart"
    assert image == b"restart-screen"


def test_ppocr_service_logs_callback_error_and_keeps_processing(caplog):
    delivered = []

    def broken_callback(_value, _source):
        raise RuntimeError("callback publication failed")

    worker = PPOCRService(None, processor_factory=lambda: lambda image: {
        "regions": [{"text": image.decode(), "confidence": .95}],
        "capabilities": {"GetScore": {"status": "found", "value": image.decode()}}},
        score_callback=broken_callback,
        text_callback=lambda result, _source: delivered.append(result))
    first = SimpleNamespace(image_bytes=b"first", screenshot_path="/first.jpg",
        observation_id="ep:1", episode_id="ep", t=1.0, public_info={})
    second = SimpleNamespace(image_bytes=b"second", screenshot_path="/second.jpg",
        observation_id="ep:2", episode_id="ep", t=2.0, public_info={})
    try:
        assert worker.submit(first, run_id="run", game_id="game")
        assert _wait_for(lambda: len(delivered) >= 1)
        assert worker.submit(second, run_id="run", game_id="game")
        assert _wait_for(lambda: len(delivered) >= 2)
    finally:
        worker.close()

    assert "PP-OCR score callback publication failed" in caplog.text


def test_ppocr_service_worker_passes_known_indicator_regions_and_keeps_result_source():
    writer = _Writer()
    received = []

    def processor(image, *, objective_indicators):
        received.append((image, objective_indicators))
        return {"regions": [], "capabilities": {"GetScore": {
            "status": "found", "value": "7"}}, "latency_ms": {"total": 1}}

    worker = PPOCRService(writer, processor_factory=lambda: processor)
    indicator = {"name": "Score", "kind": "score",
        "bbox_normalized": [.7, .01, .9, .06]}
    observation = SimpleNamespace(image_bytes=b"frame", screenshot_path="/frame.jpg",
        observation_id="ep:9", episode_id="ep", t=2.0,
        captured_at_monotonic_s=9.0, public_info={})
    try:
        assert worker.submit(observation, run_id="run", game_id="game",
            objective_indicators=[indicator])
        assert _wait_for(lambda: bool(writer.events))
    finally:
        worker.close()

    assert received == [(b"frame", [indicator])]
    event = writer.events[0][1]
    assert event["source_observation_id"] == "ep:9"
    assert event["tool_results"]["GetScore"]["source"]["observation_id"] == "ep:9"


def test_ppocr_latest_frame_discard_notifies_source_tracker():
    import queue
    import threading
    from types import SimpleNamespace
    from agents._gcastarter.ppocr_service import PPOCRService

    service = object.__new__(PPOCRService)
    service._queue = queue.Queue(maxsize=1)
    service._queue.put({"source_observation_id": "old-observation"})
    service._closed = False
    service._lock = threading.Lock()
    service_events = []
    service.trace_writer = SimpleNamespace(emit=lambda kind, payload, **kwargs:
        service_events.append((kind, dict(payload), kwargs)))
    discarded = []

    accepted = service.submit(SimpleNamespace(image_bytes=b"new", screenshot_path="",
        observation_id="new-observation", episode_id="episode", t=2.0,
        captured_at_monotonic_s=2.0), run_id="run", game_id="game",
        on_discard=discarded.append)

    assert accepted
    assert discarded == ["old-observation"]
    assert any(payload.get("state") == "discarded" and
        payload.get("status") == "discarded" and
        payload.get("source_observation_id") == "old-observation"
        for _kind, payload, _kwargs in service_events)


def test_indicator_result_is_rejected_when_submission_definition_changed():
    import queue
    import threading
    from types import SimpleNamespace
    from agents._gcastarter.gameplay import GcaStarterGameplayMixin

    policy = object.__new__(GcaStarterGameplayMixin)
    policy._score_source_lock = threading.Lock()
    policy._indicator_source_generations = {"obs": 0}
    policy._indicator_source_definitions = {"obs": [{"name": "Iron",
        "kind": "resource", "bbox_normalized": [0, 0, .1, .1]}]}
    policy._pending_indicator_results = queue.SimpleQueue()
    policy._objective_indicators = [{"name": "Iron", "kind": "resource",
        "bbox_normalized": [0, 0, .2, .2]}]
    policy._indicator_baselines = {"iron": {"name": "Iron", "value": 8,
        "source_observation_id": "old", "source_timestamp_s": 1}}
    policy._score_context_generation = 0
    policy._take_lifecycle_buffered_evidence = lambda _name, pending, _now: [pending.get_nowait()]
    policy._indicator_numeric_value = GcaStarterGameplayMixin._indicator_numeric_value
    policy._emit_debug_event = lambda *_args: None
    policy._score_execution_history = []
    policy._receive_indicator_result(SimpleNamespace(measurements={
        "indicators": [{"name": "Iron", "kind": "resource", "value": 10}]}),
        SimpleNamespace(observation_id="obs", timestamp_s=2))

    assert GcaStarterGameplayMixin._collect_indicator_changes(policy, 2) == []
    assert policy._indicator_baselines["iron"]["value"] == 8


def test_submits_retained_regions_to_ppocr_service(monkeypatch):
    import os
    import queue
    import threading

    from agents._gcastarter.gameplay import GcaStarterGameplayMixin

    class Worker:
        def __init__(self):
            self.kwargs = None

        def submit(self, observation, **kwargs):
            self.kwargs = kwargs
            return True

    policy = object.__new__(GcaStarterGameplayMixin)
    policy._ppocr_service = Worker()
    policy.debug_dump_writer = None
    policy._context = SimpleNamespace(game=SimpleNamespace(game_id="game"))
    policy._objective_indicators = [{"name": "Iron", "kind": "resource",
        "bbox_normalized": [.35, .9, .48, .98]}]
    policy._score_source_lock = threading.Lock()
    policy._score_source_generations = {}
    policy._indicator_source_generations = {}
    policy._score_context_generation = 0
    observation = SimpleNamespace(observation_id="ep:12")
    monkeypatch.setenv("GCA_GGA_RUN_ID", "run")

    assert policy._submit_ppocr_service(observation)
    assert policy._ppocr_service.kwargs["objective_indicators"] == policy._objective_indicators


def test_ppocr_service_ocr_processes_latest_waiting_frame_without_blocking_submitters():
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

    worker = PPOCRService(writer, processor_factory=lambda: process)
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


def test_ppocr_service_ocr_submission_is_inert_without_debug_writer():
    from agents._gcastarter.gameplay import GcaStarterGameplayMixin

    class Policy(GcaStarterGameplayMixin):
        debug_dump_enabled = False
        debug_dump_writer = None
        _ppocr_service = None

    policy = Policy()
    observation = SimpleNamespace(image_bytes=b"x")
    assert policy._submit_ppocr_service(observation) is False


def test_score_extraction_runs_without_debug_output_and_keeps_source_observation():
    scores = []
    worker = PPOCRService(None, processor_factory=lambda: lambda _image: {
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


def test_resource_split_label_and_zero_glyph_are_repaired():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "Iron:", "bbox": [10, 10, 60, 30]},
        {"text": "日", "bbox": [62, 10, 82, 30]},
    ], (640, 480))

    assert result["GetScore"]["status"] == "missing"
    assert result["GetHealth"]["status"] == "found"
    assert result["GetHealth"]["indicators"][0]["kind"].casefold() == "iron"
    assert result["GetHealth"]["indicators"][0]["value"] == "0"
    assert result["GetHealth"]["indicators"][0]["numeric_corrections"] == [
        {"from": "日", "to": "0"}]


def test_resource_numeric_glyph_repair_is_limited_to_known_label_value_context():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "Iron:日 Stone:5", "bbox": [10, 10, 180, 30]},
        {"text": "decorative 日", "bbox": [100, 100, 200, 120]},
    ], (640, 480))

    iron = next(item for item in result["GetHealth"]["indicators"]
        if item["kind"].casefold() == "iron")
    assert iron["value"] == "0"
    assert iron["text"] == "Iron:日 Stone:5"
    assert iron["numeric_corrections"] == [{"from": "日", "to": "0"}]
    stone = next(item for item in result["GetHealth"]["indicators"]
        if item["kind"].casefold() == "stone")
    assert stone["value"] == "5"
    assert "numeric_corrections" not in stone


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


def test_high_and_best_score_whitespace_never_become_current_score():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    for label in ("High   Score", "Best Score"):
        score = extract_capabilities([{"text": f"{label}: 100",
            "bbox": [1, 2, 200, 30]}], (640, 480))["GetScore"]
        assert score["status"] == "missing"
        assert score["value"] is None
        assert score["high_score"] == "100"


def test_numeric_target_crop_keeps_synthetic_score_label_at_lowest_priority():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    regions = [
        {"text": "8", "bbox": [5, 5, 25, 20], "confidence": .99,
         "targeted": True, "indicator_kind": "score", "indicator_name": "Score"},
        {"text": "Score: 5", "bbox": [30, 5, 90, 20], "confidence": .75},
    ]
    score = extract_capabilities(regions, (100, 100))["GetScore"]

    assert score["value"] == "5"
    assert any(candidate.get("synthetic_label") is True and
        candidate.get("label_rank") == 0 for candidate in score["candidates"])
    assert any(candidate.get("label_rank") == 1 for candidate in score["candidates"])


@pytest.mark.parametrize(("raw", "expected"), [
    ("0.125", "0.125"), ("0.500", "0.500"), ("-0.125", "-0.125"),
    ("1.234", None), ("1,234,567", "1234567"), ("1.234,56", "1234.56"),
])
def test_complete_numeric_reading_preserves_decimals_and_rejects_ambiguous_locale(raw, expected):
    from agents._gcastarter.ppocr_worker import _complete_numeric_reading

    assert _complete_numeric_reading(raw) == expected


@pytest.mark.parametrize("raw", ["12-34", "12+34", "Score: 12-34", "Score: 12+34"])
def test_targeted_numeric_score_requires_the_complete_ocr_value(raw):
    from agents._gcastarter.ppocr_worker import extract_capabilities

    score = extract_capabilities([{"text": raw, "bbox": [1, 2, 50, 20],
        "confidence": .99, "targeted": True, "indicator_kind": "score",
        "indicator_name": "Score"}], (100, 100))["GetScore"]
    assert score["status"] == "uncertain"
    assert score["value"] is None


@pytest.mark.parametrize("raw", ["12-34", "12+34", "Iron: 12-34"])
def test_targeted_numeric_resource_requires_the_complete_ocr_value(raw):
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([{"text": raw, "bbox": [1, 2, 50, 20],
        "confidence": .99, "targeted": True, "indicator_kind": "resource",
        "indicator_name": "Iron"}], (100, 100))["GetHealth"]
    assert result["status"] == "uncertain"
    assert result["indicators"][0]["value"] is None


def test_conflicting_targeted_numeric_scores_remain_excluded():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    regions = [
        {"text": "10", "bbox": [10, 10, 30, 25], "confidence": .95,
         "targeted": True, "indicator_kind": "score", "indicator_name": "Score A"},
        {"text": "90", "bbox": [330, 10, 350, 25], "confidence": .95,
         "targeted": True, "indicator_kind": "score", "indicator_name": "Score B"},
    ]

    score = extract_capabilities(regions, (640, 100))["GetScore"]

    assert score["status"] == "uncertain"
    assert score["value"] is None


def test_score_ocr_normalizes_complete_decimal_and_grouped_values():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "Score: 1,234.5", "bbox": [0, 0, 100, 20], "confidence": .99},
        {"text": "Health: 1 250 / 2 000", "bbox": [0, 30, 120, 50],
         "confidence": .99},
    ], (200, 100))

    assert result["GetScore"]["value"] == "1234.5"
    resource = result["GetHealth"]["indicators"][0]
    assert resource["value"] == "1250"
    assert resource["max_value"] == "2000"


def test_score_ocr_preserves_uncertainty_for_malformed_complete_number():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "Score: 1,,234.5", "bbox": [0, 0, 100, 20], "confidence": .99},
    ], (200, 100))

    assert result["GetScore"]["status"] == "uncertain"
    assert result["GetScore"]["value"] is None


def test_numeric_reader_preserves_decimal_scale_sign_and_rejects_locale_ambiguity():
    from agents._gcastarter.ppocr_worker import _complete_numeric_reading

    assert _complete_numeric_reading("0.125") == "0.125"
    assert _complete_numeric_reading("0.750") == "0.750"
    assert _complete_numeric_reading("-0.125") == "-0.125"
    assert _complete_numeric_reading("+0.750") == "+0.750"
    assert _complete_numeric_reading("1,234,567") == "1234567"
    assert _complete_numeric_reading("1,234") is None


def test_conflicting_targeted_scores_keep_each_source_candidate_for_later_validation():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "10", "bbox": [0, 0, 20, 15], "confidence": .95,
         "targeted": True, "indicator_kind": "score", "indicator_name": "Old score"},
        {"text": "12", "bbox": [30, 0, 50, 15], "confidence": .96,
         "targeted": True, "indicator_kind": "score", "indicator_name": "Current score"},
    ], (100, 50))

    candidates = result["GetScore"]["candidates"]
    assert result["GetScore"]["status"] == "uncertain"
    assert {candidate["value"] for candidate in candidates} == {"10", "12"}
    assert {tuple(candidate["source_region_indices"]) for candidate in candidates} == {
        (0,), (1,)}


def test_ppocr_button_candidate_uses_visual_button_center_and_ignores_instruction_text():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    instruction = extract_capabilities([
        {"text": "Press R to restart", "bbox": [40, 40, 180, 64]},
        {"text": "Play", "bbox": [190, 115, 230, 135]},
        {"text": "Main Menu", "bbox": [190, 145, 300, 165]},
    ], (640, 480))
    # Contextual text can identify a start state, but text bounds alone are not
    # a clickable button target.
    assert instruction["StartRestart"]["button_candidates_normalized"] == []

    grounded = extract_capabilities([
        {"text": "Play", "bbox": [190, 115, 230, 135]},
    ], (640, 480), visual_button_boxes=[(160, 100, 320, 160)])
    assert grounded["StartRestart"]["button_candidates_normalized"] == [[.375, .2708333333333333]]
    assert grounded["StartRestart"]["button_regions_normalized"] == [{
        "label": "play", "bbox": [.25, 100 / 480, .5, 160 / 480]}]


def test_multiple_unlabeled_configured_score_regions_report_uncertainty():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "150", "bbox": [400, 5, 450, 28], "targeted": True,
            "indicator_name": "Score", "indicator_kind": "score"},
        {"text": "140", "bbox": [500, 5, 550, 28], "targeted": True,
            "indicator_name": "Points", "indicator_kind": "score"},
    ], (640, 480))["GetScore"]
    assert result["status"] == "uncertain"
    assert result["value"] is None


def test_adjacent_score_regions_are_combined_to_separate_score_from_high_score():
    from io import BytesIO
    import numpy as np
    from PIL import Image
    from agents._gcastarter.ppocr_worker import _regions_and_text, extract_capabilities

    output = BytesIO()
    Image.new("RGB", (100, 100), "white").save(output, format="PNG")

    class Detector:
        def predict(self, _array):
            return [{"dt_polys": []}]

    class Recognizer:
        def __init__(self):
            self.widths = []

        def predict(self, crop):
            self.widths.append(crop.shape[1])
            text = "Score: 0 | High Score: 2" if crop.shape[1] >= 25 else "High Score: 2"
            return [{"rec_text": text, "rec_score": .95}]

    recognizer = Recognizer()
    indicators = [
        {"name": "Floor", "kind": "score", "bbox_normalized": [.33, 0, .42, .30]},
        {"name": "Score", "kind": "score", "bbox_normalized": [.43, 0, .52, .30]},
    ]
    _size, regions, _detect_ms, _recognize_ms, _detected_count = _regions_and_text(
        Detector(), recognizer, output.getvalue(), objective_indicators=indicators)
    score = extract_capabilities(regions, (100, 100))["GetScore"]

    assert max(recognizer.widths) >= 25
    assert score["value"] == "0"
    assert score["high_score"] == "2"
    combined = next(region for region in regions if region.get("targeted") and
        region.get("indicator_name") == "Floor | Score")
    assert [item["name"] for item in combined["contributing_indicators"]] == [
        "Floor", "Score"]
    from agents._gcastarter.gameplay import GcaStarterGameplayMixin
    policy = object.__new__(GcaStarterGameplayMixin)
    policy._objective_indicators = indicators
    value, valid = policy._validated_score_measurement(score, regions, indicators, (100, 100))
    assert (value, valid) == (0, True)


def test_targeted_score_does_not_promote_adjacent_labeled_value_from_partial_text():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    score = extract_capabilities([
        {"text": "I Floor:1| sco", "bbox": [400, 0, 560, 40],
            "confidence": .738, "targeted": True,
            "indicator_name": "Score", "indicator_kind": "score"}],
        (1600, 1000))["GetScore"]

    assert score["value"] is None
    assert score["status"] == "uncertain"


def test_standalone_numeric_counter_is_not_assumed_to_be_score():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "Battery", "bbox": [10, 10, 60, 30]},
        {"text": "50", "bbox": [10, 35, 30, 55]},
    ], (640, 480))
    assert result["GetScore"]["status"] == "missing"


def test_low_confidence_score_and_resource_measurements_are_uncertain():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "Score: 37", "bbox": [5, 5, 70, 22], "confidence": .42},
        {"text": "Energy: 24", "bbox": [5, 35, 90, 52], "confidence": .41},
    ], (160, 100))
    assert result["GetScore"]["status"] == "uncertain"
    assert result["GetScore"]["value"] is None
    energy = result["GetHealth"]["indicators"][0]
    assert energy["status"] == "uncertain"
    assert energy["value"] is None


def test_conflicting_score_candidates_use_confidence_or_remain_uncertain():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    regions = [
        {"text": "Score: 37", "bbox": [5, 5, 70, 22], "confidence": .91},
        {"text": "Score: 73", "bbox": [5, 35, 70, 52], "confidence": .62},
    ]
    assert extract_capabilities(regions, (160, 100))["GetScore"]["value"] == "37"
    regions[1]["confidence"] = .89
    score = extract_capabilities(regions, (160, 100))["GetScore"]
    assert score["status"] == "uncertain" and score["value"] is None


def test_score_deduplication_preserves_explicit_current_label_priority():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    score = extract_capabilities([
        {"text": "Score: 12", "bbox": [5, 5, 70, 22], "confidence": .99},
        {"text": "Current Score: 12", "bbox": [5, 35, 100, 52], "confidence": .72},
    ], (160, 100))["GetScore"]

    assert score["value"] == "12"
    assert score["source_region_indices"] == [1]


def test_unlabelled_currency_is_resource_not_score():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "$ 260", "bbox": [5, 5, 70, 22], "confidence": .95}],
        (160, 100))
    assert result["GetScore"]["status"] == "missing"
    assert result["GetHealth"]["indicators"][0]["kind"] == "currency"
    assert result["GetHealth"]["indicators"][0]["value"] == "260"

    named = extract_capabilities([
        {"text": "Gold: $260", "bbox": [5, 5, 90, 22], "confidence": .95}],
        (160, 100))
    assert named["GetScore"]["status"] == "missing"
    assert [(item["kind"].casefold(), item["value"])
        for item in named["GetHealth"]["indicators"]] == [("gold", "260")]

    labelled_score = extract_capabilities([
        {"text": "Score: $260", "bbox": [5, 5, 90, 22], "confidence": .95}],
        (160, 100))
    assert labelled_score["GetScore"]["value"] == "260"
    assert labelled_score["GetHealth"]["indicators"] == []


def test_resource_values_preserve_decimals_and_current_maximum():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "Energy: 1.5", "bbox": [10, 10, 100, 30]},
        {"text": "Battery: 28/50", "bbox": [10, 50, 130, 70]},
        {"text": "Energy: 0.5", "bbox": [10, 90, 100, 110]},
    ], (640, 480))
    assert [(item["value"], item.get("max_value")) for item in
            result["GetHealth"]["indicators"]] == [
        ("0.5", None), ("28", "50")]


def test_unreliable_targeted_resource_does_not_replace_reliable_fullscreen_value():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "Energy: 24", "bbox": [10, 10, 100, 30], "confidence": .92},
        {"text": "99", "bbox": [10, 50, 100, 70], "confidence": .35,
            "targeted": True, "indicator_name": "Energy",
            "indicator_kind": "resource"}], (160, 100))
    energy = result["GetHealth"]["indicators"][0]
    assert energy["value"] == "24"
    assert energy["status"] == "found"
    assert energy["targeted"] is False


def test_targeted_resource_crop_cannot_override_neighboring_indicator_value():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "Battery: 9 / 50 | Nutrients: 1", "bbox": [80, 8, 390, 28],
            "confidence": .98},
        {"text": "Battery: 9 / 50 | Nutrients: 11", "bbox": [80, 10, 400, 40],
            "confidence": .90, "targeted": True, "indicator_name": "Battery",
            "indicator_kind": "resource"},
        {"text": "Floor: 1 | Score: 1", "bbox": [400, 10, 560, 40],
            "confidence": .89, "targeted": True, "indicator_name": "Nutrients",
            "indicator_kind": "resource"},
    ], (1600, 900))

    indicators = {item["kind"].casefold(): item for item in
        result["GetHealth"]["indicators"]}
    assert indicators["battery"]["value"] == "9"
    assert indicators["nutrients"]["value"] == "1"
    assert indicators["nutrients"]["targeted"] is False


def test_incomplete_targeted_resource_does_not_replace_fullscreen_numeric_value():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "Stone: 1", "bbox": [10, 10, 100, 30], "confidence": .90},
        {"text": "Stone:", "bbox": [12, 12, 102, 32], "confidence": .98,
            "targeted": True, "indicator_name": "Stone", "indicator_kind": "resource"},
    ], (640, 480))

    stone = next(item for item in result["GetHealth"]["indicators"]
        if item["kind"].casefold() == "stone")
    assert stone["value"] == "1"
    assert stone["targeted"] is False
    assert stone["source_bbox"] == [10, 10, 100, 30]


def test_targeted_resource_crop_isolates_requested_indicator_on_either_side():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    regions = [
        {"text": "Iron: 7 | Stone: 12", "bbox": [1, 1, 140, 20], "confidence": .96},
        {"text": "Stone: 12 | Iron: 99", "bbox": [1, 1, 140, 20],
            "confidence": .99, "targeted": True, "indicator_name": "Iron",
            "indicator_kind": "resource"},
        {"text": "Iron: 99 | Stone: 12", "bbox": [1, 1, 140, 20],
            "confidence": .99, "targeted": True, "indicator_name": "Stone",
            "indicator_kind": "resource"},
    ]
    indicators = {item["kind"].casefold(): item for item in
        extract_capabilities(regions, (200, 100))["GetHealth"]["indicators"]}
    assert indicators["iron"]["value"] == "99"
    assert indicators["stone"]["value"] == "12"
    assert indicators["iron"]["targeted"] is True
    assert indicators["stone"]["targeted"] is True


@pytest.mark.parametrize("text", ["Score: 12-34", "Battery: 12+34"])
def test_fullscreen_numeric_measurements_validate_the_complete_token(text):
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([{"text": text, "bbox": [1, 1, 140, 20],
        "confidence": .99}], (200, 100))
    if text.startswith("Score"):
        assert result["GetScore"]["status"] == "uncertain"
        assert result["GetScore"]["value"] is None
    else:
        assert result["GetHealth"]["indicators"][0]["status"] == "uncertain"
        assert result["GetHealth"]["indicators"][0]["value"] is None


@pytest.mark.parametrize(("currency", "expected"), [("$180", "180"),
    ("€180", "180"), ("¥180", "180")])
def test_registered_targeted_score_accepts_currency_formatted_values(currency, expected):
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([{"text": currency, "bbox": [2, 3, 70, 22],
        "confidence": .98, "targeted": True, "indicator_name": "Score",
        "indicator_kind": "score"}], (100, 100))["GetScore"]
    assert result["status"] == "found"
    assert result["value"] == expected
    assert result["candidates"][0]["source_region_indices"] == [0]


def test_resource_maximum_requires_complete_numeric_measurement_and_missing_value_is_uncertain():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    malformed = extract_capabilities([{"text": "Health: 12/12-34",
        "bbox": [1, 1, 100, 20], "confidence": .99}], (120, 40))["GetHealth"]
    assert malformed["status"] == "uncertain"
    assert malformed["indicators"][0]["value"] is None
    missing = extract_capabilities([{"text": "Health:", "bbox": [1, 1, 100, 20],
        "confidence": .99}], (120, 40))["GetHealth"]
    assert missing["status"] == "uncertain"


def test_synthesized_targeted_measurement_cannot_create_lifecycle_evidence():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([{"text": "", "bbox": [1, 1, 90, 20],
        "confidence": .99, "targeted": True, "indicator_name": "Restart",
        "indicator_kind": "resource"}], (120, 40))
    assert result["StartRestart"]["state"] == "unknown"


def test_instruction_extraction_covers_objectives_mechanics_and_prerequisites():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    result = extract_capabilities([
        {"text": "Collect 5 crystals to unlock the exit", "bbox": [5, 5, 240, 25]},
        {"text": "Avoid enemies; press E to open the gate", "bbox": [5, 35, 245, 55]},
    ], (320, 100))["ReadInstructions"]
    assert result["status"] == "found"
    assert "Collect 5 crystals" in result["text"]
    assert "press E to open the gate" in result["text"]


def test_text_regions_require_vertical_and_horizontal_proximity_for_line_grouping():
    from agents._gcastarter.ppocr_worker import _joined_lines

    lines = _joined_lines([
        {"text": "Score:", "bbox": [5, 10, 45, 28]},
        {"text": "37", "bbox": [49, 11, 65, 27]},
        {"text": "Press R", "bbox": [220, 10, 280, 28]},
        {"text": "to restart", "bbox": [5, 45, 75, 63]},
    ])
    assert [line["text"] for line in lines] == ["Score: 37", "Press R", "to restart"]


def test_standalone_debug_policy_starts_ppocr_and_captures_observation(monkeypatch, tmp_path):
    import asyncio

    from agents._gcastarter.agent import GcaStarterGameplayPolicy
    from agents._gcastarter import debug_dump, ppocr_service

    writer = _Writer()
    monkeypatch.setattr(debug_dump, "AsyncDebugDumpWriter", lambda *args, **kwargs: writer)
    monkeypatch.setattr(ppocr_service, "PPOCRService", lambda debug_writer, **kwargs:
        PPOCRService(debug_writer, processor_factory=lambda: lambda image: {
            "regions": [{"text": image.decode(), "confidence": .99}],
            "capabilities": {"StartRestart": {"status": "found"}},
            "latency_ms": {"total": 1}}, **kwargs))
    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path))
    monkeypatch.setenv("GCA_GGA_RUN_ID", "run-1")

    policy = GcaStarterGameplayPolicy({"gcastarter_cpu_only": True, "gcastarter_debug": True})
    trace_events = []
    policy.trace_writer = SimpleNamespace(emit=lambda kind, payload, **kwargs:
        trace_events.append((kind, dict(payload), kwargs)))
    policy._activate_episode = lambda *args: None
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
        assert policy._submit_ppocr_service(observation)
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


def test_ppocr_service_extractor_reports_capabilities_with_regions_or_missing_status():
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


def test_currency_symbols_without_score_indicator_are_resources_not_scores():
    from agents._gcastarter.ppocr_worker import extract_capabilities

    for text in ("$ 260", "£ 260", "€ 260", "$260", "£260", "€260"):
        result = extract_capabilities([{"text": text, "bbox": [5, 5, 70, 22]}],
            (160, 100))
        assert result["GetScore"]["status"] == "missing"
        assert result["GetHealth"]["indicators"][0]["kind"] == "currency"
        assert result["GetHealth"]["indicators"][0]["value"] == "260"


def test_ppocr_service_score_extractor_accepts_points_and_rejects_standalone_counter():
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


def test_ppocr_service_score_extractor_ignores_unlabeled_numeric_counters():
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
    size, regions, _, _, _ = _regions_and_text(Detector(polygon), Recognizer(), buffer.getvalue())
    assert size == (20, 20)
    assert len(regions) == 1
    assert regions[0]["text"] == "score"

    size, regions, _, _, _ = _regions_and_text(Detector(np.empty((0, 4, 2))), Recognizer(),
        buffer.getvalue())
    assert size == (20, 20)
    assert regions == []


def test_targeted_ocr_recovers_missed_blarglike_score_from_synthetic_screenshot():
    from io import BytesIO
    from PIL import Image

    from agents._gcastarter.ppocr_worker import _regions_and_text, extract_capabilities

    image = Image.new("RGB", (1600, 900), (32, 48, 64))
    buffer = BytesIO()
    image.save(buffer, format="JPEG")
    image_bytes = buffer.getvalue()
    requested = [{"name": "Score", "kind": "score",
        "bbox_normalized": [515 / image.width, 0, 650 / image.width, 35 / image.height]}]

    class Detector:
        def predict(self, _array):
            return [{"dt_polys": []}]

    class Recognizer:
        def __init__(self):
            self.shapes = []

        def predict(self, crop):
            self.shapes.append(crop.shape[:2])
            return [{"rec_text": "0", "rec_score": .81}]

    recognizer = Recognizer()
    size, regions, _, _, _ = _regions_and_text(Detector(), recognizer, image_bytes,
        objective_indicators=requested)
    result = extract_capabilities(regions, size)

    assert size == image.size
    assert len(regions) == 1 and regions[0]["targeted"] is True
    assert regions[0]["text"] == "0"
    assert result["GetScore"]["value"] == "0"
    assert result["GetScore"]["source_bbox"] == [515, 0, 650, 35]
    assert recognizer.shapes[0][0] > 35


def test_targeted_ocr_extracts_cavebots_resources_from_synthetic_screenshot():
    from io import BytesIO
    from PIL import Image

    from agents._gcastarter.ppocr_worker import _regions_and_text, extract_capabilities

    image = Image.new("RGB", (1600, 900), (32, 48, 64))
    buffer = BytesIO()
    image.save(buffer, format="JPEG")
    image_bytes = buffer.getvalue()
    boxes = [("Energy", "resource", [19, 826, 421, 877]),
        ("Iron", "resource", [553, 826, 729, 878]),
        ("Stone", "resource", [1086, 828, 1284, 876]),
        ("Geodes", "resource", [1300, 828, 1500, 876])]
    requested = [{"name": name, "kind": kind, "bbox_normalized": [
        box[0] / image.width, box[1] / image.height,
        box[2] / image.width, box[3] / image.height]} for name, kind, box in boxes]

    class Detector:
        def predict(self, _array):
            return [{"dt_polys": []}]

    class Recognizer:
        def __init__(self):
            self.results = iter(("Energy: 20 (+1.0)", "Iron: 0", "Stone: 0", "6"))

        def predict(self, _crop):
            return [{"rec_text": next(self.results), "rec_score": .9}]

    size, regions, _, _, _ = _regions_and_text(Detector(), Recognizer(), image_bytes,
        objective_indicators=requested)
    result = extract_capabilities(regions, size)

    assert result["GetScore"]["status"] == "missing"
    assert [(item["kind"].casefold(), item["value"]) for item in
            result["GetHealth"]["indicators"]] == [
        ("energy", "20"), ("iron", "0"), ("stone", "0"), ("geodes", "6")]


def test_targeted_resource_crop_expands_horizontally_to_keep_trailing_value():
    from io import BytesIO
    from PIL import Image

    from agents._gcastarter.ppocr_worker import _regions_and_text

    image = Image.new("RGB", (1600, 900), (32, 48, 64))
    buffer = BytesIO()
    image.save(buffer, format="JPEG")
    requested = [{"name": "Stone", "kind": "resource",
        "bbox_normalized": [.67, .93, .77, .98]}]

    class Detector:
        def predict(self, _array):
            return [{"dt_polys": []}]

    class Recognizer:
        def __init__(self):
            self.shape = None

        def predict(self, crop):
            self.shape = crop.shape
            return [{"rec_text": "Stone: 1", "rec_score": .9}]

    recognizer = Recognizer()
    _regions_and_text(Detector(), recognizer, buffer.getvalue(),
        objective_indicators=requested)

    # The 160 px localization box clips a HUD label extending 47 px farther
    # right. Rightward resource padding reaches beyond that detected edge.
    assert recognizer.shape[1] >= 220


def test_targeted_resource_crop_stops_before_neighboring_indicator():
    from io import BytesIO
    from PIL import Image

    from agents._gcastarter.ppocr_worker import _regions_and_text

    image = Image.new("RGB", (1600, 900), (32, 48, 64))
    buffer = BytesIO()
    image.save(buffer, format="JPEG")
    requested = [
        {"name": "Stone", "kind": "resource",
            "bbox_normalized": [.67, .93, .77, .98]},
        {"name": "Gems", "kind": "resource",
            "bbox_normalized": [.78125, .93, .84, .98]},
    ]

    class Detector:
        def predict(self, _array):
            return [{"dt_polys": []}]

    class Recognizer:
        def __init__(self):
            self.shapes = []

        def predict(self, crop):
            self.shapes.append(crop.shape)
            return [{"rec_text": "Stone: 1", "rec_score": .9}]

    recognizer = Recognizer()
    _regions_and_text(Detector(), recognizer, buffer.getvalue(),
        objective_indicators=requested)

    # The first ROI ends at the next indicator's left edge (1250 px).
    assert recognizer.shapes[0][1] == 184


def test_ppocr_worker_survives_result_publication_failure_and_closes():
    from types import SimpleNamespace
    import threading
    from agents._gcastarter.ppocr_service import PPOCRService

    published = []
    first = threading.Event()

    class Writer:
        def submit_event(self, event_type, payload, **kwargs):
            if payload.get("source_observation_id") == "obs-1":
                first.set()
                raise RuntimeError("debug sink unavailable")
            published.append(payload["source_observation_id"])

    worker = PPOCRService(Writer(), processor_factory=lambda: (
        lambda _image: {"regions": [], "capabilities": {}}))
    assert worker.submit(SimpleNamespace(image_bytes=b"one", observation_id="obs-1",
        screenshot_path=None, t=1.0), run_id="run", game_id="game")
    assert first.wait(1.0)
    assert worker.submit(SimpleNamespace(image_bytes=b"two", observation_id="obs-2",
        screenshot_path=None, t=2.0), run_id="run", game_id="game")
    worker.flush()
    worker.close()

    assert published == ["obs-2"]


def test_ppocr_worker_does_not_retry_failed_initialization_silently():
    import pytest
    import agents._gcastarter.ppocr_service as ppocr_service

    attempts = []
    def factory():
        attempts.append(1)
        raise RuntimeError("model initialization failed")

    worker = ppocr_service.PPOCRService(None, processor_factory=factory)
    try:
        with pytest.raises(RuntimeError, match="model initialization failed"):
            worker.wait_until_ready(timeout_s=1)
        with pytest.raises(RuntimeError, match="PP-OCR worker failed"):
            worker.raise_if_failed()
    finally:
        worker.close()

    assert len(attempts) == 1


def test_ppocr_startup_failure_is_logged_and_fails_readiness_without_debug(caplog):
    import pytest
    import agents._gcastarter.ppocr_service as ppocr_service

    class Trace:
        def __init__(self):
            self.events = []
        def emit(self, event_type, payload, **kwargs):
            self.events.append((event_type, dict(payload), kwargs))

    trace = Trace()

    def fail_startup():
        raise RuntimeError("CUDA model initialization failed")

    worker = ppocr_service.PPOCRService(None, trace_writer=trace,
        processor_factory=fail_startup)
    try:
        with pytest.raises(RuntimeError, match="CUDA model initialization failed"):
            worker.wait_until_ready(timeout_s=1)
    finally:
        worker.close()

    assert "PP-OCR worker initialization failed" in caplog.text
    assert any(kind == "gcastarter.ppocrv5" and
        payload.get("state") == "worker_error" and
        "CUDA model initialization failed" in payload.get("error", "")
        for kind, payload, _ in trace.events)


def test_ppocr_inference_failure_is_fatal_and_reported_without_debug(caplog):
    import pytest
    import agents._gcastarter.ppocr_service as ppocr_service

    class Trace:
        def __init__(self):
            self.events = []
        def emit(self, event_type, payload, **kwargs):
            self.events.append((event_type, dict(payload), kwargs))

    trace = Trace()
    worker = ppocr_service.PPOCRService(None, trace_writer=trace,
        processor_factory=lambda: lambda _image: (_ for _ in ()).throw(
            RuntimeError("CUDA inference failed")))
    try:
        assert worker.wait_until_ready(timeout_s=1) == "unknown"
        observation = SimpleNamespace(image_bytes=b"frame", screenshot_path=None,
            observation_id="episode:failure", episode_id="episode", t=1.0)
        assert worker.submit(observation, run_id="run", game_id="game")
        worker.flush()
        with pytest.raises(RuntimeError, match="CUDA inference failed"):
            worker.raise_if_failed()
    finally:
        worker.close()

    assert "PP-OCR inference failed" in caplog.text
    assert any(kind == "gcastarter.ppocrv5" and
        payload.get("state") == "worker_error" and
        payload.get("source_observation_id") == "episode:failure"
        for kind, payload, _ in trace.events)


def test_ppocr_worker_does_not_hide_or_retry_failed_subprocess_processor():
    from types import SimpleNamespace
    import pytest
    import agents._gcastarter.ppocr_service as ppocr_service

    class Process:
        def __init__(self):
            self.exited = False
        def poll(self):
            return 1 if self.exited else None

    class Processor:
        def __init__(self, *, fails):
            self.process = Process()
            self.fails = fails
            self.closed = False
        def __call__(self, _image):
            if self.fails:
                self.process.exited = True
                raise RuntimeError("PP-OCR subprocess exited during request")
            return {"regions": [], "capabilities": {}}
        def close(self):
            self.closed = True

    processors = []
    def factory():
        processor = Processor(fails=True)
        processors.append(processor)
        return processor

    worker = ppocr_service.PPOCRService(None, processor_factory=factory)
    try:
        assert worker.wait_until_ready(timeout_s=1) == "unknown"
        assert worker.submit(SimpleNamespace(image_bytes=b"first", observation_id="obs-1",
            screenshot_path=None, t=1.0), run_id="r", game_id="g")
        worker.flush()
        with pytest.raises(RuntimeError, match="PP-OCR subprocess exited"):
            worker.raise_if_failed()
    finally:
        worker.close()

    assert len(processors) == 1 and processors[0].closed


def test_ppocr_subprocess_init_and_inference_reads_are_bounded(monkeypatch, tmp_path):
    import queue
    import pytest
    import agents._gcastarter.ppocr_service as service_module

    class Stream:
        def __init__(self, initial=()):
            self.lines = queue.Queue()
            for line in initial:
                self.lines.put(line)
        def readline(self):
            value = self.lines.get()
            return value or ""
        def close(self):
            self.lines.put(None)

    class Input:
        def write(self, _value):
            pass
        def flush(self):
            pass
        def close(self):
            pass

    class Process:
        next_stdout = None
        instances = []
        def __init__(self, *_args, **_kwargs):
            self.stdout = self.next_stdout
            self.stdin = Input()
            self.returncode = None
            self.instances.append(self)
        def poll(self):
            return self.returncode
        def terminate(self):
            self.returncode = -15
            self.stdout.close()
        def kill(self):
            self.returncode = -9
            self.stdout.close()
        def wait(self, timeout=None):
            assert timeout is not None
            return self.returncode

    monkeypatch.setattr(service_module.subprocess, "Popen", Process)
    monkeypatch.setattr(service_module, "PPOCR_PROCESS_INIT_TIMEOUT_S", .02, raising=False)
    monkeypatch.setattr(service_module, "PPOCR_PROCESS_INFERENCE_TIMEOUT_S", .02, raising=False)
    python = tmp_path / "python"
    python.touch()
    monkeypatch.setenv("GCA_PPOCR_PYTHON", str(python))

    Process.next_stdout = Stream()
    with pytest.raises(TimeoutError, match="initialization timed out"):
        service_module._PPOCRProcess(tmp_path)
    assert Process.instances[-1].returncode is not None

    Process.next_stdout = Stream(['{"ready":true}\n'])
    processor = service_module._PPOCRProcess(tmp_path)
    with pytest.raises(TimeoutError, match="inference response timed out"):
        processor(b"image")
    processor.close()
    assert Process.instances[-1].returncode is not None


def test_ppocr_lifecycle_classifier_accepts_ocr_space_loss_in_restart_instruction():
    from agents._gcastarter.start_restart import _classify_lifecycle

    result = _classify_lifecycle("press torestart!", (), (1600, 1000))

    assert result.state == "restart"


def test_ppocr_does_not_run_a_second_image_pass_for_punctuation_only_text():
    import io
    import numpy as np
    from PIL import Image

    from agents._gcastarter.ppocr_worker import _recognize_screenshot

    image = Image.new("RGB", (40, 20), "white")
    pixels = image.load()
    for x in range(5, 30):
        pixels[x, 10] = (40, 40, 40)
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    polygon = np.array([[[1, 1], [30, 1], [30, 12], [1, 12]]])

    class Detector:
        def __init__(self):
            self.calls = 0

        def predict(self, _array):
            self.calls += 1
            return [{"dt_polys": polygon}]

    class Recognizer:
        def __init__(self):
            self.calls = 0

        def predict(self, _crop):
            self.calls += 1
            text = "=="
            return [{"rec_text": text, "rec_score": .95}]

    detector, recognizer = Detector(), Recognizer()
    _size, _regions, capabilities, _latency, _passes = _recognize_screenshot(
        detector, recognizer, buffer.getvalue())

    assert detector.calls == 1
    assert capabilities["StartRestart"]["state"] == "unknown"
    assert [item["pass_id"] for item in _passes] == ["original"]


def test_ppocr_logs_single_original_pass_when_lifecycle_text_is_inconclusive():
    import io
    import numpy as np
    from PIL import Image

    from agents._gcastarter.ppocr_worker import _recognize_screenshot

    buffer = io.BytesIO()
    Image.new("RGB", (40, 20), "white").save(buffer, format="PNG")
    polygon = np.array([[[1, 1], [30, 1], [30, 12], [1, 12]]])

    class Detector:
        calls = 0
        def predict(self, _array):
            self.calls += 1
            return [{"dt_polys": polygon}]

    class Recognizer:
        calls = 0
        def predict(self, _crop):
            self.calls += 1
            return [{"rec_text": "==", "rec_score": .95}]

    result = _recognize_screenshot(Detector(), Recognizer(), buffer.getvalue())

    assert len(result) == 5
    passes = result[4]
    assert [item["pass_id"] for item in passes] == ["original"]
    assert passes[0]["regions"][0]["text"] == "=="
    assert passes[0]["disposition"] == "final_result"


def test_lifecycle_classifier_accepts_fused_completion_text_with_trailing_ocr_error():
    from agents._gcastarter.start_restart import _classify_lifecycle

    result = _classify_lifecycle("Battery 0 MISSIONSUCCESSF", (), (1600, 1000))
    unrelated = _classify_lifecycle("Battery 0 MISSILESUCCESSF", (), (1600, 1000))

    assert result.state == "restart"
    assert unrelated.state == "unknown"


def test_ppocr_does_not_retry_clean_active_lifecycle_text():
    import io
    import numpy as np
    from PIL import Image

    from agents._gcastarter.ppocr_worker import _recognize_screenshot

    buffer = io.BytesIO()
    Image.new("RGB", (40, 20), "white").save(buffer, format="PNG")
    polygon = np.array([[[1, 1], [30, 1], [30, 12], [1, 12]]])

    class Detector:
        calls = 0
        def predict(self, _array):
            self.calls += 1
            return [{"dt_polys": polygon}]

    class Recognizer:
        def predict(self, _crop):
            return [{"rec_text": "Score: 5", "rec_score": .95}]

    detector = Detector()
    _size, _regions, capabilities, _latency, _passes = _recognize_screenshot(
        detector, Recognizer(), buffer.getvalue())

    assert detector.calls == 1
    assert capabilities["StartRestart"]["state"] == "active"
