"""Bounded, incrementally persisted benchmark event traces."""
from __future__ import annotations

from collections import deque
import json
import logging
import math
import os
import copy
import threading
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

LOGGER = logging.getLogger(__name__)


def redact_multimodal_request(serialized: str | None) -> tuple[Any, list[dict[str, Any]]]:
    """Decode a provider payload, replacing image bytes with ordered references."""
    if not serialized:
        return None, []
    try:
        payload = json.loads(serialized)
    except (TypeError, json.JSONDecodeError):
        return {"serialized": str(serialized)[:50000]}, []
    refs: list[dict[str, Any]] = []
    for mi, message in enumerate(payload.get("messages", []) if isinstance(payload, dict) else []):
        content = message.get("content") if isinstance(message, dict) else None
        if not isinstance(content, list):
            continue
        for ci, part in enumerate(content):
            if not isinstance(part, dict):
                continue
            image = part.get("image_url")
            if isinstance(image, dict) and isinstance(image.get("url"), str):
                url = image["url"]
                refs.append({"message_index": mi, "content_index": ci,
                             "data_url_characters": len(url)})
                image["url"] = f"[screenshot reference {len(refs) - 1}]"
    return payload, refs


def read_trace_jsonl(path: Path) -> tuple[dict[str, Any] | None, list[dict[str, Any]]]:
    """Read a trace header and events; hydrate file identity for legacy consumers."""
    header = None
    events: list[dict[str, Any]] = []
    try:
        lines = Path(path).read_text(encoding="utf-8").splitlines()
    except OSError:
        return None, []
    for line in lines:
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(row, dict):
            continue
        if row.get("record_type") == "trace.header":
            header = row
            continue
        if header:
            row.setdefault("schema_version", header.get("schema_version", 1))
            for key in ("run_id", "game_id", "episode_id"):
                if header.get(key) is not None:
                    row.setdefault(key, header[key])
        events.append(row)
    return header, events


def _json_safe(value: Any) -> Any:
    """Replace non-finite numbers before they can poison an asynchronous batch."""
    if isinstance(value, float):
        return value if math.isfinite(value) else None
    if isinstance(value, dict):
        return {str(key): _json_safe(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_safe(item) for item in value]
    return value


def _compact_v2_value(value: Any) -> Any:
    """Drop absent diagnostics while preserving zero, false and empty input arrays."""
    if isinstance(value, dict):
        result = {}
        for key, item in value.items():
            if "lumine" in str(key).casefold() or item is None:
                continue
            cleaned = _compact_v2_value(item)
            if isinstance(cleaned, dict) and not cleaned:
                continue
            result[str(key)] = cleaned
        return result
    if isinstance(value, (list, tuple)):
        return [_compact_v2_value(item) for item in value]
    return _json_safe(value)


def _compact_v2_payload(payload: dict[str, Any], correlations: dict[str, Any]) -> dict[str, Any]:
    result = _compact_v2_value(payload)
    if not isinstance(result, dict):
        return {}
    decision_latency = result.get("decision_latency_s")
    if (isinstance(decision_latency, (int, float)) and
            result.get("unattributed_latency_s") == decision_latency):
        result.pop("unattributed_latency_s", None)
    for key in ("decision_phase_latency_s", "decision_phase_monotonic_s",
                "cpu_internal_stage_latency_s"):
        if not result.get(key):
            result.pop(key, None)
    for key, value in correlations.items():
        if key in result and result[key] == value:
            result.pop(key, None)
    return result


class TraceWriter:
    """Bounded asynchronous writer for the episode's authoritative event trace."""

    def __init__(self, episode_dir: Path, *, run_id: str, game_id: str,
                 episode_id: str, capacity: int = 4096, batch_size: int = 64,
                 artifact_profile: str = "diagnostic",
                 compact_gcastarter_v2: bool = False,
                 episode_started_utc: str | None = None,
                 trace_metadata: dict[str, Any] | None = None):
        if artifact_profile not in {"lean", "diagnostic"}:
            raise ValueError("artifact_profile must be 'lean' or 'diagnostic'")
        self.episode_dir = Path(episode_dir)
        self.episode_dir.mkdir(parents=True, exist_ok=True)
        self.path = self.episode_dir / "trace.jsonl"
        self.run_id, self.game_id, self.episode_id = run_id, game_id, episode_id
        self.started = time.monotonic()
        self.episode_started_utc = episode_started_utc or datetime.now(timezone.utc).isoformat()
        self.compact_gcastarter_v2 = bool(compact_gcastarter_v2)
        self._pending_routine_timing: tuple[dict[str, Any], dict[str, Any], float | None] | None = None
        self.capacity, self.batch_size = max(64, capacity), max(1, batch_size)
        self.artifact_profile = artifact_profile
        self._queue: deque[tuple[dict[str, Any], bool]] = deque()
        self._condition = threading.Condition()
        self._inflight = 0
        self._closed = False
        self._write_lock = threading.Lock()
        self._sequence = 0
        self._thread = threading.Thread(target=self._worker, name="gca-trace-writer", daemon=True)
        self._thread.start()
        self._counts = {"events": 0, "written": 0, "dropped": 0,
                        "dropped_essential": 0, "saturation": 0, "write_errors": 0}
        self._overhead_s = 0.0
        self._producer_overhead_s = 0.0
        self._serialization_s = 0.0
        self._writer_busy_s = 0.0
        self._bytes_written = 0
        self._queue_peak = 0
        self._event_keys: set[tuple[str, str]] = set()
        if self.compact_gcastarter_v2:
            header = {"record_type": "trace.header", "schema_version": 1,
                "run_id": self.run_id, "game_id": self.game_id,
                "episode_id": self.episode_id,
                "episode_started_utc": self.episode_started_utc}
            if trace_metadata:
                header["metadata"] = trace_metadata
            with self.path.open("w", encoding="utf-8") as stream:
                stream.write(json.dumps(header, ensure_ascii=False, allow_nan=False) + "\n")
            self._bytes_written = self.path.stat().st_size

    def emit(self, event_type: str, payload: dict[str, Any] | None = None, *,
             elapsed_s: float | None = None, correlations: dict[str, Any] | None = None,
             critical: bool = False) -> dict[str, Any]:
        before = time.perf_counter()
        now = time.monotonic()
        if self.compact_gcastarter_v2:
            kind = str(event_type)
            source_payload = dict(payload or {})
            raw_correlations = dict(correlations or {})
            if kind == "runtime.decision_timing" and source_payload.get("status") in {
                    "completed_within_budget", "completed_late"}:
                timing = _compact_v2_payload(source_payload, raw_correlations)
                self._pending_routine_timing = (timing, raw_correlations, elapsed_s)
                return {"event_type": kind, "coalesced": True}
            if kind == "gcastarter.script_arbitration" and self._pending_routine_timing:
                timing, timing_correlations, timing_elapsed = self._pending_routine_timing
                self._pending_routine_timing = None
                source_payload["decision_timing"] = timing
                raw_correlations = {**timing_correlations, **raw_correlations}
                if elapsed_s is None:
                    elapsed_s = timing_elapsed
            elif self._pending_routine_timing:
                timing, timing_correlations, timing_elapsed = self._pending_routine_timing
                self._pending_routine_timing = None
                self._emit_compact_v2("runtime.decision_timing", timing,
                    elapsed_s=timing_elapsed, correlations=timing_correlations, critical=False)
            return self._emit_compact_v2(kind, source_payload, elapsed_s=elapsed_s,
                correlations=raw_correlations, critical=critical, now=now, before=before)
        # Project verbose payloads before copying them across the async boundary.
        # Producers often hold base64 images, full prompts and cumulative metrics.
        source_payload = payload or {}
        if self.artifact_profile == "lean" and str(event_type).startswith("model."):
            omit = {"request_payload", "serialized_request", "image_parts", "screenshot_data",
                    "image_base64", "system_prompt", "prompt", "context_entries",
                    "screenshot_references"}
            clean_payload = {key: value for key, value in source_payload.items() if key not in omit}
            request_context = source_payload.get("request_payload")
            screenshot_references = source_payload.get("screenshot_references")
            if isinstance(screenshot_references, list):
                clean_payload["screenshot_frame_ids"] = [item.get("frame_id") for item in
                    screenshot_references if isinstance(item, dict) and item.get("frame_id") is not None]
            if request_context is not None:
                clean_payload["context_summary"] = str(request_context)[:2000]
            for key in ("raw_response", "response"):
                if isinstance(clean_payload.get(key), str):
                    clean_payload[key] = clean_payload[key][:1000]
            clean_payload = copy.deepcopy(clean_payload)
        else:
            clean_payload = copy.deepcopy(source_payload)
        clean_payload = _json_safe(clean_payload)
        correlation_snapshot = copy.deepcopy(correlations or {})
        if self.artifact_profile == "lean" and event_type in {"model.request", "model.response"}:
            request_id = correlation_snapshot.get("request_id") or clean_payload.get("request_id")
            if request_id is not None:
                key = (str(event_type), str(request_id))
                with self._condition:
                    if key in self._event_keys:
                        return {"event_type": event_type, "event_id": None,
                                "duplicate_suppressed": True, "correlations": correlation_snapshot}
                    self._event_keys.add(key)
        event = {
            "schema_version": 1, "sequence": 0,
            "event_id": uuid.uuid4().hex, "event_type": str(event_type),
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "timestamp_monotonic": now, "elapsed_gameplay_s": elapsed_s if elapsed_s is not None else max(0.0, now - self.started),
            "run_id": self.run_id, "game_id": self.game_id, "episode_id": self.episode_id,
            "correlations": correlation_snapshot, "payload": clean_payload,
        }
        with self._condition:
            self._sequence += 1
            event["sequence"] = self._sequence
            if self._closed:
                self._counts["dropped"] += 1
                self._counts["dropped_essential"] += int(critical)
            else:
                if len(self._queue) >= self.capacity:
                    self._counts["saturation"] += 1
                    # Reserve bounded queue capacity for essential evidence by
                    # replacing an older, non-critical diagnostic event.
                    replace_index = next((i for i, (_, essential) in enumerate(self._queue)
                                          if not essential), None) if critical else None
                    if replace_index is not None:
                        del self._queue[replace_index]
                        self._counts["dropped"] += 1
                        self._counts["events"] -= 1
                    else:
                        self._counts["dropped"] += 1
                        self._counts["dropped_essential"] += int(critical)
                        self._overhead_s += time.perf_counter() - before
                        return event
                self._queue.append((event, bool(critical)))
                self._counts["events"] += 1
                self._queue_peak = max(self._queue_peak, len(self._queue))
                self._condition.notify()
        self._overhead_s += time.perf_counter() - before
        return event

    def _emit_compact_v2(self, event_type: str, payload: dict[str, Any] | None, *,
                         elapsed_s: float | None, correlations: dict[str, Any] | None,
                         critical: bool, now: float | None = None,
                         before: float | None = None) -> dict[str, Any]:
        now = time.monotonic() if now is None else now
        before = time.perf_counter() if before is None else before
        if (event_type in {"episode.started", "gcastarter.debug_evidence"} or
                "lumine" in event_type.casefold()):
            return {"event_type": event_type, "omitted": True}
        clean_payload = _compact_v2_payload(dict(payload or {}), dict(correlations or {}))
        correlation_snapshot = dict(correlations or {})
        for key in ("schema_version", "run_id", "game_id", "episode_id"):
            correlation_snapshot.pop(key, None)
        for key in ("run_id", "game_id", "episode_id"):
            clean_payload.pop(key, None)
        for key in ("observation_id", "request_id", "execution_id", "native_execution_id",
                    "proposal_id", "candidate_id", "script_execution_id", "physical_dispatch_id"):
            if key in clean_payload:
                value = clean_payload.pop(key)
                if value is not None:
                    correlation_snapshot.setdefault(key, value)
        event = {"sequence": 0, "event_id": uuid.uuid4().hex,
            "event_type": str(event_type), "timestamp_monotonic": now,
            "elapsed_gameplay_s": (elapsed_s if elapsed_s is not None else
                                    max(0.0, now - self.started))}
        if correlation_snapshot:
            event["correlations"] = correlation_snapshot
        if clean_payload:
            event["payload"] = clean_payload
        with self._condition:
            self._sequence += 1
            event["sequence"] = self._sequence
            if self._closed:
                self._counts["dropped"] += 1
                self._counts["dropped_essential"] += int(critical)
            else:
                if len(self._queue) >= self.capacity:
                    self._counts["saturation"] += 1
                    replace_index = next((i for i, (_, essential) in enumerate(self._queue)
                                          if not essential), None) if critical else None
                    if replace_index is not None:
                        del self._queue[replace_index]
                        self._counts["dropped"] += 1
                        self._counts["events"] -= 1
                    else:
                        self._counts["dropped"] += 1
                        self._counts["dropped_essential"] += int(critical)
                        return event
                self._queue.append((event, bool(critical)))
                self._counts["events"] += 1
                self._queue_peak = max(self._queue_peak, len(self._queue))
                self._condition.notify()
        self._overhead_s += time.perf_counter() - before
        return event

    def record_producer_overhead(self, duration_s: float) -> None:
        """Include lean event projection cost in instrumentation accounting."""
        with self._condition:
            self._producer_overhead_s += max(0.0, float(duration_s))

    def archive_screenshot(self, source: Path, *, name: str | None = None) -> str:
        """Create a local hardlink alias (copy fallback) without duplicating bytes."""
        source = Path(source)
        target = self.episode_dir / "screenshots" / (name or source.name)
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            try:
                os.link(source, target)
            except OSError:
                import shutil
                shutil.copyfile(source, target)
        return str(target.relative_to(self.episode_dir))

    def append_artifact_jsonl(self, name: str, payload: dict[str, Any]) -> None:
        if self.artifact_profile == "lean":
            compact = {key: value for key, value in payload.items()
                       if key not in {"serialized_request", "raw_payload", "screenshot_data",
                                      "image_base64", "full_prompt", "request_payload",
                                      "system_prompt", "prompt", "raw_response"}}
            if isinstance(payload.get("request_payload"), dict):
                compact["context_summary"] = str(payload["request_payload"])[:2000]
            stem = Path(name).stem
            event_type = ("model.request" if stem == "model_requests" else
                          "model.response" if stem == "model_responses" else
                          f"artifact.{stem}")
            self.emit(event_type, compact,
                      correlations={key: payload[key] for key in
                          ("request_id", "observation_id", "proposal_id", "execution_id")
                          if payload.get(key) is not None}, critical=True)
            return
        path = self.episode_dir / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with self._write_lock, path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(payload, ensure_ascii=False, default=str, allow_nan=False) + "\n")
            stream.flush()

    def _worker(self) -> None:
        stream = None
        try:
            while True:
                with self._condition:
                    while not self._queue and not self._closed:
                        self._condition.wait(timeout=.1)
                    if not self._queue and self._closed:
                        return
                    batch = [self._queue.popleft()[0]]
                    while self._queue and len(batch) < self.batch_size:
                        batch.append(self._queue.popleft()[0])
                    self._inflight += len(batch)
                busy_started = time.perf_counter()
                write_succeeded = False
                try:
                    if stream is None:
                        self.path.parent.mkdir(parents=True, exist_ok=True)
                        stream = self.path.open("a", encoding="utf-8")
                    for event in batch:
                        serialize_started = time.perf_counter()
                        line = json.dumps(event, ensure_ascii=False, default=str,
                                          allow_nan=False) + "\n"
                        self._serialization_s += time.perf_counter() - serialize_started
                        stream.write(line)
                        self._bytes_written += len(line.encode("utf-8"))
                    stream.flush()
                    write_succeeded = True
                except Exception:
                    with self._condition:
                        self._counts["write_errors"] += 1
                        self._counts["dropped"] += len(batch)
                        # A failed batch may contain execution/scoring events;
                        # conservatively report all failed writes as essential loss.
                        self._counts["dropped_essential"] += len(batch)
                    LOGGER.error("Trace writer failed to persist %d event(s) to %s",
                                 len(batch), self.path, exc_info=True)
                finally:
                    self._writer_busy_s += time.perf_counter() - busy_started
                    with self._condition:
                        if write_succeeded:
                            self._counts["written"] += len(batch)
                        self._inflight -= len(batch)
                        self._condition.notify_all()
        finally:
            if stream is not None:
                stream.close()

    def flush(self, timeout_s: float = 10.0) -> dict[str, Any]:
        deadline = time.monotonic() + timeout_s
        started = time.monotonic()
        with self._condition:
            while (self._queue or self._inflight) and time.monotonic() < deadline:
                self._condition.wait(timeout=min(.01, deadline - time.monotonic()))
            complete = not self._queue and not self._inflight
        return {"complete": complete, "duration_s": time.monotonic() - started,
                "remaining_queue": len(self._queue)}

    def close(self, *, timeout_s: float = 10.0) -> dict[str, Any]:
        if self.compact_gcastarter_v2 and self._pending_routine_timing:
            timing, correlations, elapsed = self._pending_routine_timing
            self._pending_routine_timing = None
            self._emit_compact_v2("runtime.decision_timing", timing,
                elapsed_s=elapsed, correlations=correlations, critical=False)
        flush_result = {"complete": not self._queue, "duration_s": 0.0}
        if not self._closed:
            flush_result = self.flush(timeout_s=max(0.0, timeout_s))
            with self._condition:
                self._closed = True
                self._condition.notify_all()
            self._thread.join(timeout=min(2.0, max(0.0, timeout_s)))
        return self.metrics_snapshot(flush_complete=flush_result.get("complete", not self._queue),
                                     flush_duration_s=flush_result.get("duration_s", 0.0))

    def metrics_snapshot(self, *, flush_complete: bool = False,
                         flush_duration_s: float = 0.0) -> dict[str, Any]:
        """Return current bounded writer metrics without closing or waiting for its queue."""
        with self._condition:
            counts = dict(self._counts)
            queue_occupancy = len(self._queue)
            queue_peak = self._queue_peak
            overhead = self._overhead_s
            producer_overhead = self._producer_overhead_s
            serialization = self._serialization_s
            writer_busy = self._writer_busy_s
            bytes_written = self._bytes_written
            writer_terminated = not self._thread.is_alive()
        metrics = {**counts, "queue_capacity": self.capacity,
                   "instrumentation_overhead_s": overhead,
                   "producer_overhead_s": producer_overhead,
                   "total_instrumentation_overhead_s": overhead + producer_overhead,
                   "serialization_s": serialization,
                   "writer_busy_s": writer_busy,
                   "queue_occupancy": queue_occupancy, "queue_peak": queue_peak,
                   "bytes_written": bytes_written,
                   "trace_bytes": self.path.stat().st_size if self.path.exists() else 0,
                   "writer_terminated": writer_terminated,
                   "flush_complete": bool(flush_complete),
                   "flush_duration_s": float(flush_duration_s)}
        return metrics

    def __enter__(self) -> "TraceWriter":
        return self

    def __exit__(self, *_: Any) -> None:
        self.close()
