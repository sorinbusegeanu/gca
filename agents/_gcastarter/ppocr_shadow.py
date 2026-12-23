"""Asynchronous PP-OCRv5 debug-only shadow observation worker."""
from __future__ import annotations

from datetime import datetime, timezone
import json
import os
from pathlib import Path
import queue
import re
import subprocess
import threading
import time
from concurrent.futures import Future, ThreadPoolExecutor
from typing import Any, Callable, Mapping
from dataclasses import asdict

from agents._gcastarter.observation_tools import (
    GetHealth, GetScore, GetTextRegions, OCRToolInput, ReadInstructions,
    ScreenshotEvidence, SourceEvidence, StartRestart,
)
from agents._gcastarter.ocr_comparison import OCRComparisonMetrics


PPOCR_INITIALIZATION_RETRY_INTERVAL_S = 5.0
PPOCR_PROCESS_INIT_TIMEOUT_S = 60.0
PPOCR_PROCESS_INFERENCE_TIMEOUT_S = 30.0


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


class PPOCRShadowWorker:
    """Process replaceable latest-frame jobs off the gameplay decision thread."""

    def __init__(self, debug_writer: Any, *, root: Path | None = None,
                 processor_factory: Callable[[], Any] | None = None,
                 trace_writer: Any = None,
                 score_callback: Callable[[float | int | None, SourceEvidence], None] | None = None,
                 indicator_callback: Callable[[Any, SourceEvidence], None] | None = None,
                 text_callback: Callable[[Any, SourceEvidence], None] | None = None,
                 lifecycle_callback: Callable[[Any, SourceEvidence, bytes], None] | None = None,
                 tesseract_comparator: Callable[[bytes], Any] | None = None):
        self.debug_writer = debug_writer
        self.trace_writer = trace_writer
        self.score_callback = score_callback
        self.indicator_callback = indicator_callback
        self.text_callback = text_callback
        self.lifecycle_callback = lifecycle_callback
        self.tesseract_comparator = tesseract_comparator
        self._comparison_pool = ThreadPoolExecutor(max_workers=1,
            thread_name_prefix="gcastarter-tesseract-comparison")
        self._comparison_future: Future | None = None
        self._comparison_item: tuple[str, str, dict[str, Any]] | None = None
        self._comparison_metrics: dict[str, Any] = {}
        self._comparison_counts: dict[str, dict[str, int]] = {}
        self.root = Path(root) if root is not None else Path(__file__).resolve().parents[2]
        self.processor_factory = processor_factory or (lambda: _PPOCRProcess(self.root))
        self._queue: queue.Queue[Any] = queue.Queue(maxsize=1)
        self._closed = False
        self._lock = threading.Lock()
        self._thread = threading.Thread(target=self._run, name="gcastarter-ppocr-shadow",
                                        daemon=True)
        self._thread.start()

    def submit(self, observation: Any, *, run_id: str, game_id: str,
               objective_indicators=()) -> bool:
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
        with self._lock:
            if self._closed:
                return False
            try:
                self._queue.put_nowait(metadata)
            except queue.Full:
                try:
                    self._queue.get_nowait()
                    self._queue.task_done()
                except queue.Empty:
                    pass
                self._queue.put_nowait(metadata)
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
        source = ScreenshotEvidence(bytes(job.get("screenshot_bytes") or b""),
            str(job.get("source_observation_id") or "") or None,
            str(job.get("screenshot_path") or "") or None,
            float(job["game_timestamp_s"]) if job.get("game_timestamp_s") is not None else None)
        capability_input = OCRToolInput(source=source,
            regions=tuple(result.get("regions", ()) or ()),
            capabilities=(result.get("capabilities", {})
                if isinstance(result.get("capabilities"), Mapping) else {}))
        tool_results = {"GetTextRegions": asdict(GetTextRegions(capability_input)),
            "ReadInstructions": asdict(ReadInstructions(capability_input)),
            "GetScore": asdict(GetScore(capability_input)),
            "GetHealth": asdict(GetHealth(capability_input)),
            "StartRestart": asdict(StartRestart(capability_input))}
        payload["tool_results"] = tool_results
        payload["screenshot_ref"] = "screenshots/" + re.sub(
            r"[^A-Za-z0-9_.-]", "_", str(job["source_observation_id"])) + "." + str(
                job.get("screenshot_extension", "jpg"))
        if self.score_callback is not None:
            try:
                score = GetScore(capability_input)
                self.score_callback(score.measurements.get("value"), score.source)
            except Exception:
                pass
        if self.indicator_callback is not None:
            try:
                self.indicator_callback(GetHealth(capability_input), source)
            except Exception:
                pass
        if self.text_callback is not None:
            try:
                self.text_callback(GetTextRegions(capability_input), source)
            except Exception:
                pass
        if self.lifecycle_callback is not None:
            try:
                self.lifecycle_callback(StartRestart(capability_input), source,
                    bytes(job.get("screenshot_bytes") or b""))
            except Exception:
                pass
        if self.debug_writer is not None:
            self.debug_writer.submit_event("gcastarter.ppocrv5", payload,
                elapsed_s=job.get("game_timestamp_s"), episode_id=job.get("episode_id"),
                observation_id=job.get("source_observation_id"),
                screenshot_bytes=job.get("screenshot_bytes"),
                screenshot_extension=job.get("screenshot_extension", "jpg"))
        if self.trace_writer is not None:
            self.trace_writer.emit("gcastarter.ppocrv5", {**payload,
                "state": payload.get("status")}, elapsed_s=job.get("game_timestamp_s"),
                correlations={"observation_id": job.get("source_observation_id")})

    def _run(self) -> None:
        processor = None
        processor_error = None
        retry_initialization_at = 0.0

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
                now = time.monotonic()
                if processor is not None and subprocess_exited(processor):
                    close_processor(processor)
                    processor = None
                    processor_error = "PP-OCRv5 subprocess exited"
                    retry_initialization_at = now + max(0.0,
                        float(PPOCR_INITIALIZATION_RETRY_INTERVAL_S))
                if processor is None and now >= retry_initialization_at:
                    try:
                        processor = self.processor_factory()
                        processor_error = None
                    except Exception as exc:
                        processor_error = f"{type(exc).__name__}: {exc}"
                        retry_initialization_at = now + max(0.0,
                            float(PPOCR_INITIALIZATION_RETRY_INTERVAL_S))
                started_utc = _utc_now()
                started_mono = time.monotonic()
                started_cpu = time.thread_time()
                child_cpu_started = _child_cpu_seconds(processor)
                if processor_error:
                    result = {"status": "error", "error": processor_error,
                        "inference_started_at_utc": started_utc,
                        "inference_completed_at_utc": _utc_now(),
                        "latency_ms": {"detection": None, "recognition": None,
                            "extraction": None, "total": (time.monotonic()-started_mono)*1000}}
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
                            "inference_started_at_utc": started_utc,
                            "inference_completed_at_utc": _utc_now(),
                            "worker_total_ms": round((time.monotonic()-started_mono)*1000, 3)}
                    except Exception as exc:
                        error = f"{type(exc).__name__}: {exc}"
                        if getattr(processor, "process", None) is not None:
                            close_processor(processor)
                            processor = None
                            processor_error = error
                            retry_initialization_at = time.monotonic() + max(0.0,
                                float(PPOCR_INITIALIZATION_RETRY_INTERVAL_S))
                        result = {"status": "error", "error": error,
                            "inference_started_at_utc": started_utc,
                            "inference_completed_at_utc": _utc_now(),
                            "latency_ms": {"detection": None, "recognition": None,
                                "extraction": None,
                                "total": round((time.monotonic()-started_mono)*1000, 3)}}
                try:
                    self._emit(job, result)
                except Exception as exc:
                    self._report_publication_error(job, exc)
                self._collect_comparison(wait=False)
                if (self.tesseract_comparator is not None and
                        result.get("status") == "complete"):
                    episode_id = str(job.get("episode_id") or "episode")
                    source_id = str(job.get("source_observation_id") or "")
                    self._comparison_metrics.setdefault(episode_id, OCRComparisonMetrics())
                    counts = self._comparison_counts.setdefault(episode_id, {
                        "eligible_observations": 0, "submitted_observations": 0,
                        "skipped_busy": 0, "comparison_errors": 0})
                    counts["eligible_observations"] += 1
                    if self._comparison_future is not None:
                        counts["skipped_busy"] += 1
                    else:
                        try:
                            comparator = self.tesseract_comparator
                            def compare(image=bytes(job.get("screenshot_bytes") or b"")):
                                start = time.perf_counter()
                                value = comparator(image)
                                return value, (time.perf_counter() - start) * 1000.0
                            self._comparison_future = self._comparison_pool.submit(compare)
                            self._comparison_item = (episode_id, source_id, dict(result))
                            counts["submitted_observations"] += 1
                        except Exception as exc:
                            counts["comparison_errors"] += 1
                            self._comparison_future = None
                            self._comparison_item = None
                            self._report_comparison_error(episode_id, source_id, exc)
                if self.trace_writer is not None and self.debug_writer is not None:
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
        self._comparison_pool.shutdown(wait=True, cancel_futures=False)

    def flush(self) -> None:
        """Wait until all submitted observations have been processed."""
        self._queue.join()
        self._collect_comparison(wait=True)
        self._emit_comparison_summaries()

    def _report_comparison_error(self, episode_id: str, observation_id: str,
                                 error: Exception) -> None:
        payload = {"status": "comparison_error",
            "source_observation_id": observation_id,
            "error": f"{type(error).__name__}: {error}"[:240]}
        try:
            if self.debug_writer is not None:
                self.debug_writer.submit_event("gcastarter.ocr_comparison", payload,
                    episode_id=episode_id, observation_id=observation_id or None)
        except Exception:
            pass
        try:
            if self.trace_writer is not None:
                self.trace_writer.emit("gcastarter.ocr_comparison", payload,
                    correlations={"episode_id": episode_id,
                        "observation_id": observation_id or None}, critical=False)
        except Exception:
            pass

    def _collect_comparison(self, *, wait: bool) -> None:
        future, item = self._comparison_future, self._comparison_item
        if future is None or item is None or (not wait and not future.done()):
            return
        self._comparison_future = None
        self._comparison_item = None
        try:
            recognition, tess_latency = future.result()
            if isinstance(recognition, Mapping):
                tess_text = str(recognition.get("text") or "")
                tess_state = str(recognition.get("state") or "unknown")
            else:
                tess_text = str(getattr(recognition, "text", "") or "")
                tess_state = str(getattr(recognition, "state", "unknown") or "unknown")
            result = item[2]
            capabilities = result.get("capabilities") or {}
            ppocr = capabilities.get("StartRestart") or {}
            if not isinstance(ppocr, Mapping):
                ppocr = {}
            pp_text = " ".join(str(region.get("text") or "")
                for region in result.get("regions", ()) if isinstance(region, Mapping))
            pp_state = str(ppocr.get("state") or "unknown")
            from agents._gcastarter.start_restart import (
                LifecycleRecognition, StartRestart)
            combined = StartRestart._combine_lifecycle_evidence(
                LifecycleRecognition(tess_state, tess_text),
                LifecycleRecognition(pp_state, pp_text))
            pp_latency_data = result.get("latency_ms") or {}
            pp_latency = (pp_latency_data.get("total")
                if isinstance(pp_latency_data, Mapping) else None)
            metrics = self._comparison_metrics.setdefault(item[0], OCRComparisonMetrics())
            metrics.last_observation_id = item[1]
            metrics.record(tesseract_text=tess_text, ppocr_text=pp_text,
                tesseract_latency_ms=tess_latency, ppocr_latency_ms=pp_latency,
                tesseract_state=tess_state, ppocr_state=pp_state,
                combined_state=combined.state,
                ppocr_region_count=sum(isinstance(region, Mapping)
                    for region in result.get("regions", ())))
            payload = {"status": "paired", "source_observation_id": item[1]}
            if self.debug_writer is not None:
                self.debug_writer.submit_event("gcastarter.ocr_comparison", payload,
                    episode_id=item[0], observation_id=item[1] or None)
            if self.trace_writer is not None:
                self.trace_writer.emit("gcastarter.ocr_comparison", payload,
                    correlations={"episode_id": item[0],
                        "observation_id": item[1] or None}, critical=False)
        except Exception as exc:
            # Preserve the source ID so a failed pair can be diagnosed without
            # retaining either OCR transcript or affecting gameplay.
            counts = self._comparison_counts.get(item[0])
            if counts is not None:
                counts["comparison_errors"] += 1
            self._report_comparison_error(item[0], item[1], exc)

    def _emit_comparison_summaries(self) -> None:
        summaries, self._comparison_metrics = self._comparison_metrics, {}
        counts, self._comparison_counts = self._comparison_counts, {}
        for episode_id, metrics in summaries.items():
            payload = metrics.summary()
            payload["comparison_attempts"] = dict(counts.get(episode_id, {}))
            try:
                if self.debug_writer is not None:
                    self.debug_writer.submit_event("gcastarter.ocr_comparison_summary",
                        payload, episode_id=episode_id)
            except Exception as exc:
                self._report_comparison_error(episode_id,
                    str(getattr(metrics, "last_observation_id", "")), exc)
            try:
                if self.trace_writer is not None:
                    self.trace_writer.emit("gcastarter.ocr_comparison_summary", payload,
                        correlations={"episode_id": episode_id}, critical=False)
            except Exception as exc:
                self._report_comparison_error(episode_id,
                    str(getattr(metrics, "last_observation_id", "")), exc)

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
            raise FileNotFoundError(f"PP-OCRv5 Python environment not found: {python}")
        env = os.environ.copy()
        env["PYTHONPATH"] = os.pathsep.join(filter(None,
            [str(self.root), env.get("PYTHONPATH", "")]))
        self.process = subprocess.Popen([str(python), str(worker)], cwd=self.root,
            env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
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

