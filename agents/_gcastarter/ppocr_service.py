"""Asynchronous PP-OCRv5 service for source-correlated observations."""
from __future__ import annotations

from datetime import datetime, timezone
import json
import logging
import os
from pathlib import Path
import queue
import re
import subprocess
import threading
import time
from typing import Any, Callable, Mapping
from dataclasses import asdict

from agents._gcastarter.observation_tools import (
    GetHealth, GetScore, GetTextRegions, OCRToolInput, ReadInstructions,
    ScreenshotEvidence, SourceEvidence, StartRestart,
)


PPOCR_PROCESS_INIT_TIMEOUT_S = 60.0
PPOCR_PROCESS_INFERENCE_TIMEOUT_S = 30.0
PPOCR_SERVICE_READY_TIMEOUT_S = PPOCR_PROCESS_INIT_TIMEOUT_S + 5.0
_LOGGER = logging.getLogger(__name__)


class PPOCRServiceError(RuntimeError):
    """A required PP-OCR worker failed and gameplay must stop."""


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _child_cpu_seconds(processor):
    process = getattr(processor, "process", None)
    pid = getattr(process, "pid", None)
    stat_path = Path(f"/proc/{pid}/stat") if pid else None
    if stat_path is None or not stat_path.is_file():
        return None
    try:
        fields = stat_path.read_text(encoding="ascii").rsplit(")", 1)[1].split()
        ticks = int(fields[11]) + int(fields[12])
        return ticks / float(os.sysconf("SC_CLK_TCK"))
    except (OSError, ValueError, IndexError):
        return None


class PPOCRService:
    """Process replaceable latest-frame jobs off the gameplay decision thread."""

    def __init__(self, debug_writer: Any, *, root: Path | None = None,
                 processor_factory: Callable[[], Any] | None = None,
                 trace_writer: Any = None,
                 score_callback: Callable[[float | int | None, SourceEvidence], None] | None = None,
                 indicator_callback: Callable[[Any, SourceEvidence], None] | None = None,
                 text_callback: Callable[[Any, SourceEvidence], None] | None = None,
                 lifecycle_callback: Callable[[Any, SourceEvidence, bytes], None] | None = None,
                 enable_gameplay_measurements: bool = True):
        self.debug_writer = debug_writer
        self.trace_writer = trace_writer
        self.score_callback = score_callback
        self.indicator_callback = indicator_callback
        self.text_callback = text_callback
        self.lifecycle_callback = lifecycle_callback
        self.enable_gameplay_measurements = bool(enable_gameplay_measurements)
        self.root = Path(root) if root is not None else Path(__file__).resolve().parents[2]
        self.processor_factory = processor_factory or (lambda: _PPOCRProcess(self.root))
        self._queue: queue.Queue[Any] = queue.Queue(maxsize=1)
        self._closed = False
        self._lock = threading.Lock()
        self._ready = threading.Event()
        self._startup_error: str | None = None
        self._fatal_error: str | None = None
        self._inference_device = "unknown"
        self._worker_pid: int | None = None
        self._thread = threading.Thread(target=self._run, name="gcastarter-ppocr-service",
                                        daemon=True)
        self._thread.start()

    def wait_until_ready(self, timeout_s: float = PPOCR_SERVICE_READY_TIMEOUT_S) -> str:
        """Wait for model initialization and raise if OCR cannot start."""
        if not self._ready.wait(max(0.0, float(timeout_s))):
            error = TimeoutError(
                f"PP-OCR worker did not become ready within {timeout_s:g}s")
            self._fail("initialization_timeout", error)
            raise PPOCRServiceError(str(error)) from error
        if self._startup_error:
            raise PPOCRServiceError(self._startup_error)
        self.raise_if_failed()
        return self._inference_device

    def raise_if_failed(self) -> None:
        """Fail the gameplay request after any worker or inference failure."""
        if self._fatal_error:
            raise PPOCRServiceError(f"PP-OCR worker failed: {self._fatal_error}")

    def _report_worker_state(self, state: str, *, error: str | None = None,
                             job: Mapping[str, Any] | None = None) -> None:
        payload = {"state": state, "inference_device": self._inference_device}
        if self._worker_pid is not None:
            payload["worker_pid"] = self._worker_pid
        if error:
            payload["error"] = str(error)[:1000]
        if job is not None:
            payload["source_observation_id"] = job.get("source_observation_id")
            elapsed_s = job.get("game_timestamp_s")
            correlation_id = job.get("source_observation_id")
        else:
            elapsed_s = None
            correlation_id = None
        if state == "worker_ready":
            _LOGGER.info("PP-OCR worker ready on %s", self._inference_device)
        if self.trace_writer is not None:
            try:
                self.trace_writer.emit("gcastarter.ppocrv5", payload, elapsed_s=elapsed_s,
                    correlations={"observation_id": correlation_id} if correlation_id else None,
                    critical=state == "worker_error")
            except Exception:
                _LOGGER.exception("Failed to write PP-OCR %s trace event", state)
        if self.debug_writer is not None and state != "worker_ready":
            try:
                self.debug_writer.submit_event("gcastarter.ppocrv5", payload,
                    elapsed_s=elapsed_s,
                    observation_id=correlation_id)
            except Exception:
                _LOGGER.exception("Failed to write PP-OCR %s debug event", state)

    def _fail(self, phase: str, error: BaseException,
              job: Mapping[str, Any] | None = None) -> str:
        message = f"{type(error).__name__}: {error}"
        if self._fatal_error is None:
            self._fatal_error = message
            if phase.startswith("initialization"):
                self._startup_error = message
                _LOGGER.error("PP-OCR worker %s failed: %s", phase, message,
                    exc_info=(type(error), error, error.__traceback__))
                self._ready.set()
            else:
                _LOGGER.error("PP-OCR inference failed: %s", message,
                    exc_info=(type(error), error, error.__traceback__))
            self._report_worker_state("worker_error", error=f"{phase}: {message}", job=job)
        return self._fatal_error

    def submit(self, observation: Any, *, run_id: str, game_id: str,
               objective_indicators=(), on_discard=None) -> bool:
        image = getattr(observation, "image_bytes", None)
        if not isinstance(image, (bytes, bytearray)):
            path = getattr(observation, "screenshot_path", None)
            try:
                image = Path(path).read_bytes() if path else None
            except OSError:
                image = None
        observation_id = getattr(observation, "observation_id", None)
        if not isinstance(image, (bytes, bytearray)) or not observation_id:
            return False
        # The debug writer stores a given observation's screenshot on the
        # initial capture using its default `.jpg` reference. Reuse that exact
        # reference for OCR results rather than inventing a second extension.
        extension = "jpg"
        metadata = {"run_id": str(run_id), "game_id": str(game_id),
            "episode_id": str(getattr(observation, "episode_id", None) or ""),
            "source_observation_id": str(observation_id),
            "screenshot_path": str(getattr(observation, "screenshot_path", None) or ""),
            "game_timestamp_s": float(getattr(observation, "t", 0.0) or 0.0),
            "source_captured_at_monotonic": getattr(
                observation, "captured_at_monotonic_s", None),
            "objective_indicators": [dict(item) for item in objective_indicators
                if isinstance(item, Mapping)],
            "screenshot_bytes": bytes(image), "screenshot_extension": extension}
        discarded = None
        with self._lock:
            if self._closed:
                return False
            try:
                self._queue.put_nowait(metadata)
            except queue.Full:
                try:
                    discarded = self._queue.get_nowait()
                    self._queue.task_done()
                except queue.Empty:
                    pass
                self._queue.put_nowait(metadata)
        if isinstance(discarded, Mapping) and callable(on_discard):
            try:
                on_discard(str(discarded.get("source_observation_id") or ""))
            except Exception:
                _LOGGER.exception("PP-OCR discard callback failed")
        if isinstance(discarded, Mapping) and self.trace_writer is not None:
            discarded_id = str(discarded.get("source_observation_id") or "")
            self.trace_writer.emit("gcastarter.ppocrv5", {
                "state": "discarded", "status": "discarded",
                "reason": "queue_capacity_replaced_oldest_request",
                "source_observation_id": discarded_id,
                "game_timestamp_s": discarded.get("game_timestamp_s"),
            }, elapsed_s=discarded.get("game_timestamp_s"),
                correlations={"observation_id": discarded_id} if discarded_id else None,
                critical=False)
        if self.trace_writer is not None:
            self.trace_writer.emit("gcastarter.ppocrv5", {
                "state": "started",
                "source_observation_id": str(observation_id),
                "screenshot_path": metadata["screenshot_path"],
                "game_timestamp_s": metadata["game_timestamp_s"],
                "source_captured_at_monotonic": metadata[
                    "source_captured_at_monotonic"],
            }, elapsed_s=metadata["game_timestamp_s"],
                correlations={"observation_id": str(observation_id)})
        return True

    def _emit(self, job: Mapping[str, Any], result: Mapping[str, Any]) -> None:
        payload = {key: value for key, value in job.items()
            if key not in {"screenshot_bytes", "screenshot_extension"}}
        payload.update(dict(result))
        if not self.enable_gameplay_measurements:
            capabilities = payload.get("capabilities")
            if isinstance(capabilities, Mapping):
                payload["capabilities"] = {key: capabilities[key]
                    for key in ("ReadInstructions", "StartRestart")
                    if key in capabilities}
        source = ScreenshotEvidence(bytes(job.get("screenshot_bytes") or b""),
            str(job.get("source_observation_id") or "") or None,
            str(job.get("screenshot_path") or "") or None,
            float(job["game_timestamp_s"]) if job.get("game_timestamp_s") is not None else None)
        capability_input = OCRToolInput(source=source,
            regions=tuple(result.get("regions", ()) or ()),
            capabilities=(result.get("capabilities", {})
                if isinstance(result.get("capabilities"), Mapping) else {}))
        tool_results = {"ReadInstructions": asdict(ReadInstructions(capability_input)),
            "StartRestart": asdict(StartRestart(capability_input))}
        if self.enable_gameplay_measurements:
            tool_results.update({"GetTextRegions": asdict(GetTextRegions(capability_input)),
                "GetScore": asdict(GetScore(capability_input)),
                "GetHealth": asdict(GetHealth(capability_input))})
        payload["tool_results"] = tool_results
        payload["screenshot_ref"] = "screenshots/" + re.sub(
            r"[^A-Za-z0-9_.-]", "_", str(job["source_observation_id"])) + "." + str(
                job.get("screenshot_extension", "jpg"))
        def publish(name: str, callback, *args):
            if callback is None:
                return
            try:
                callback(*args)
            except Exception as exc:
                _LOGGER.exception("PP-OCR %s callback publication failed", name)
                if self.trace_writer is not None:
                    try:
                        self.trace_writer.emit("gcastarter.ppocrv5", {
                            "state": "callback_error", "callback": name,
                            "error": f"{type(exc).__name__}: {exc}",
                            "source_observation_id": job.get("source_observation_id")},
                            elapsed_s=job.get("game_timestamp_s"),
                            correlations={"observation_id": job.get("source_observation_id")})
                    except Exception:
                        _LOGGER.exception("PP-OCR callback error trace publication failed")

        if self.enable_gameplay_measurements:
            try:
                score = GetScore(capability_input)
            except Exception:
                _LOGGER.exception("PP-OCR score extraction failed")
            else:
                score_source = SourceEvidence(
                    observation_id=source.observation_id,
                    screenshot_path=source.screenshot_path,
                    timestamp_s=source.timestamp_s,
                    recognition=dict(score.measurements),
                    regions=tuple(dict(item) for item in result.get("regions", ())
                        if isinstance(item, Mapping)),
                    image_size=(tuple(result.get("image_size"))
                        if isinstance(result.get("image_size"), (tuple, list)) and
                        len(result.get("image_size")) == 2 else None),
                    objective_indicators=tuple(dict(item) for item in
                        job.get("objective_indicators", ()) if isinstance(item, Mapping)))
                publish("score", self.score_callback,
                    score.measurements.get("value"), score_source)
            publish("indicator", self.indicator_callback, GetHealth(capability_input), source)
            publish("text", self.text_callback, GetTextRegions(capability_input), source)
        publish("lifecycle", self.lifecycle_callback, StartRestart(capability_input), source,
            bytes(job.get("screenshot_bytes") or b""))
        if self.debug_writer is not None:
            self.debug_writer.submit_event("gcastarter.ppocrv5", payload,
                elapsed_s=job.get("game_timestamp_s"), episode_id=job.get("episode_id"),
                observation_id=job.get("source_observation_id"),
                screenshot_bytes=job.get("screenshot_bytes"),
                screenshot_extension=job.get("screenshot_extension", "jpg"))
        if self.trace_writer is not None:
            if self.debug_writer is not None:
                trace_payload = {**payload, "state": payload.get("status")}
            else:
                trace_payload = {"state": payload.get("status"),
                    "source_observation_id": job.get("source_observation_id"),
                    "inference_device": payload.get("inference_device", "unknown"),
                    "worker_pid": payload.get("worker_pid"),
                    "latency_ms": payload.get("latency_ms"),
                    "region_count": len(payload.get("regions", ()) or ())}
                if payload.get("error"):
                    trace_payload["error"] = str(payload["error"])[:1000]
            self.trace_writer.emit("gcastarter.ppocrv5", trace_payload,
                elapsed_s=job.get("game_timestamp_s"),
                correlations={"observation_id": job.get("source_observation_id")})

    def _run(self) -> None:
        processor = None

        def close_processor(value):
            close = getattr(value, "close", None)
            if callable(close):
                try:
                    close()
                except Exception:
                    pass

        def subprocess_exited(value) -> bool:
            process = getattr(value, "process", None)
            poll = getattr(process, "poll", None)
            if not callable(poll):
                return False
            try:
                return poll() is not None
            except Exception:
                return True

        try:
            processor = self.processor_factory()
            if self._fatal_error:
                close_processor(processor)
                processor = None
            else:
                self._inference_device = str(getattr(
                    processor, "inference_device", "unknown") or "unknown")
                process = getattr(processor, "process", None)
                pid = getattr(process, "pid", None)
                self._worker_pid = int(pid) if pid is not None else None
                self._ready.set()
                self._report_worker_state("worker_ready")
        except Exception as exc:
            self._fail("initialization", exc)

        while True:
            job = self._queue.get()
            try:
                if job is None:
                    close = getattr(processor, "close", None)
                    if callable(close):
                        try:
                            close()
                        except Exception:
                            pass
                    return
                started_utc = _utc_now()
                started_mono = time.monotonic()
                started_cpu = time.thread_time()
                child_cpu_started = _child_cpu_seconds(processor)
                if self._fatal_error:
                    result = {"status": "error", "error": self._fatal_error,
                        "inference_started_at_utc": started_utc,
                        "inference_completed_at_utc": _utc_now(),
                        "latency_ms": {"detection": None, "recognition": None,
                            "extraction": None, "total": (time.monotonic()-started_mono)*1000}}
                elif processor is not None and subprocess_exited(processor):
                    exit_code = getattr(getattr(processor, "process", None), "poll", lambda: None)()
                    error = RuntimeError(f"PP-OCR subprocess exited with code {exit_code}")
                    self._fail("process_exit", error, job)
                    close_processor(processor)
                    processor = None
                    result = {"status": "error", "error": self._fatal_error,
                        "inference_device": self._inference_device,
                        "inference_started_at_utc": started_utc,
                        "inference_completed_at_utc": _utc_now(),
                        "latency_ms": {"detection": None, "recognition": None,
                            "extraction": None,
                            "total": round((time.monotonic()-started_mono)*1000, 3)}}
                else:
                    try:
                        if job.get("objective_indicators"):
                            result = processor(job["screenshot_bytes"],
                                objective_indicators=job["objective_indicators"])
                        else:
                            result = processor(job["screenshot_bytes"])
                        if not isinstance(result, Mapping):
                            raise TypeError("PP-OCRv5 processor returned a non-object result")
                        result = {"status": "complete", **dict(result),
                            "inference_device": str(getattr(
                                processor, "inference_device", self._inference_device)),
                            "worker_pid": self._worker_pid,
                            "inference_started_at_utc": started_utc,
                            "inference_completed_at_utc": _utc_now(),
                            "worker_total_ms": round((time.monotonic()-started_mono)*1000, 3)}
                    except Exception as exc:
                        error = self._fail("inference", exc, job)
                        if getattr(processor, "process", None) is not None:
                            close_processor(processor)
                            processor = None
                        result = {"status": "error", "error": error,
                            "inference_device": self._inference_device,
                            "inference_started_at_utc": started_utc,
                            "inference_completed_at_utc": _utc_now(),
                            "latency_ms": {"detection": None, "recognition": None,
                                "extraction": None,
                                "total": round((time.monotonic()-started_mono)*1000, 3)}}
                try:
                    self._emit(job, result)
                except Exception as exc:
                    self._report_publication_error(job, exc)
                if self.trace_writer is not None:
                    try:
                        duration = max(1e-9, time.monotonic() - started_mono)
                        child_cpu_finished = _child_cpu_seconds(processor)
                        if child_cpu_started is not None and child_cpu_finished is not None:
                            cpu_pct = max(0.0, (child_cpu_finished - child_cpu_started) /
                                duration * 100.0)
                            process_role = "ppocr_worker_process"
                        else:
                            cpu_pct = max(0.0, (time.thread_time() - started_cpu) /
                                duration * 100.0)
                            process_role = "ppocr_worker_thread"
                        self.trace_writer.emit("gcastarter.performance", {
                            "metric_id": "P12", "value": cpu_pct,
                            "process_role": process_role},
                            elapsed_s=job.get("game_timestamp_s"),
                            correlations={"observation_id": job.get("source_observation_id")},
                            critical=False)
                    except Exception:
                        pass
            finally:
                self._queue.task_done()

    def _report_publication_error(self, job: Mapping[str, Any], error: Exception) -> None:
        """Best-effort report a sink failure without allowing the worker to die."""
        payload = {"status": "publication_error",
            "source_observation_id": job.get("source_observation_id"),
            "error": f"{type(error).__name__}: {error}"[:240]}
        try:
            if self.debug_writer is not None:
                self.debug_writer.submit_event("gcastarter.ppocrv5", payload,
                    elapsed_s=job.get("game_timestamp_s"),
                    episode_id=job.get("episode_id"),
                    observation_id=job.get("source_observation_id"))
        except Exception:
            pass
        try:
            if self.trace_writer is not None:
                self.trace_writer.emit("gcastarter.ppocrv5", payload,
                    elapsed_s=job.get("game_timestamp_s"),
                    correlations={"observation_id": job.get("source_observation_id")},
                    critical=False)
        except Exception:
            pass

    def close(self) -> None:
        with self._lock:
            if self._closed:
                return
            self._closed = True
            self._queue.join()
            self._queue.put(None)
        self._thread.join()
        self.flush()

    def flush(self) -> None:
        """Wait until all submitted observations have been processed."""
        self._queue.join()

    def update_sinks(self, debug_writer: Any, trace_writer: Any) -> None:
        """Switch episode-scoped output after all prior evidence is committed."""
        self.flush()
        with self._lock:
            if self._closed:
                raise RuntimeError("cannot update sinks on a closed PP-OCR worker")
            self.debug_writer = debug_writer
            self.trace_writer = trace_writer


class _PPOCRProcess:
    """Persistent local PaddleOCR subprocess used across game episodes."""

    def __init__(self, root: Path):
        self.root = Path(root)
        python = Path(os.environ.get("GCA_PPOCR_PYTHON", str(
            self.root / "data/experiments/.ppocrv5-venv/bin/python")))
        worker = Path(__file__).with_name("ppocr_worker.py")
        if not python.is_file():
            raise FileNotFoundError(f"PP-OCR worker Python interpreter not found: {python}")
        env = os.environ.copy()
        env["PYTHONPATH"] = os.pathsep.join(filter(None,
            [str(self.root), env.get("PYTHONPATH", "")]))
        self.process = subprocess.Popen([str(python), str(worker)], cwd=self.root,
            env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=None,
            text=True, encoding="utf-8", bufsize=1)
        self._stdout_lines: queue.Queue[str | None] = queue.Queue()
        self._stdout_reader = threading.Thread(target=self._read_stdout,
            name="gcastarter-ppocr-subprocess-reader", daemon=True)
        self._stdout_reader.start()
        try:
            ready_line = self._stdout_lines.get(timeout=max(0.01,
                float(PPOCR_PROCESS_INIT_TIMEOUT_S)))
        except queue.Empty as exc:
            self.close()
            raise TimeoutError("PP-OCRv5 subprocess initialization timed out") from exc
        ready_line = ready_line or ""
        if not ready_line:
            self.close()
            raise RuntimeError("PP-OCRv5 worker did not initialize")
        try:
            ready = __import__("json").loads(ready_line)
        except (TypeError, ValueError):
            self.close()
            raise RuntimeError("PP-OCRv5 worker returned invalid initialization data")
        if not isinstance(ready, Mapping) or not ready.get("ready"):
            self.close()
            reason = ready.get("error") if isinstance(ready, Mapping) else None
            raise RuntimeError(str(reason or "PP-OCRv5 worker initialization failed"))
        self.inference_device = str(ready.get("inference_device") or "unknown")

    def _read_stdout(self) -> None:
        try:
            stream = self.process.stdout
            if stream is not None:
                for line in iter(stream.readline, ""):
                    self._stdout_lines.put(line)
        except Exception:
            pass
        finally:
            self._stdout_lines.put(None)

    def __call__(self, image: bytes, *, objective_indicators=()) -> Mapping[str, Any]:
        import json
        import base64
        if self.process.poll() is not None or self.process.stdin is None or self.process.stdout is None:
            raise RuntimeError("PP-OCRv5 worker exited")
        self.process.stdin.write(json.dumps({"image_b64": base64.b64encode(image).decode("ascii"),
            "objective_indicators": list(objective_indicators)}) + "\n")
        self.process.stdin.flush()
        try:
            line = self._stdout_lines.get(timeout=max(0.01,
                float(PPOCR_PROCESS_INFERENCE_TIMEOUT_S)))
        except queue.Empty as exc:
            raise TimeoutError("PP-OCRv5 inference response timed out") from exc
        if not line:
            raise RuntimeError("PP-OCRv5 worker returned no result")
        result = json.loads(line)
        if result.get("error"):
            raise RuntimeError(str(result["error"]))
        return result

    def close(self) -> None:
        process = self.process
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=2)
            except subprocess.TimeoutExpired:
                process.kill()
                try:
                    process.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    pass
        for stream_name in ("stdin", "stdout"):
            stream = getattr(process, stream_name, None)
            if stream is not None:
                try:
                    stream.close()
                except Exception:
                    pass

