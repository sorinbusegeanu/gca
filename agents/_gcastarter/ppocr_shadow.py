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
import uuid
from typing import Any, Callable, Mapping
from dataclasses import asdict
from types import SimpleNamespace

from agents._gcastarter.observation_tools import (
    GetHealth, GetScore, GetTextRegions, OCRToolInput, ReadInstructions,
    ScreenshotEvidence, SourceEvidence, StartRestart,
)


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
                 lifecycle_callback: Callable[[Any, SourceEvidence, bytes], None] | None = None):
        self.debug_writer = debug_writer
        self.trace_writer = trace_writer
        self.score_callback = score_callback
        self.indicator_callback = indicator_callback
        self.text_callback = text_callback
        self.lifecycle_callback = lifecycle_callback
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
        while True:
            job = self._queue.get()
            try:
                if job is None:
                    close = getattr(processor, "close", None)
                    if callable(close):
                        close()
                    return
                if processor is None and processor_error is None:
                    try:
                        processor = self.processor_factory()
                    except Exception as exc:
                        processor_error = f"{type(exc).__name__}: {exc}"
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
                        result = {"status": "error", "error": f"{type(exc).__name__}: {exc}",
                            "inference_started_at_utc": started_utc,
                            "inference_completed_at_utc": _utc_now(),
                            "latency_ms": {"detection": None, "recognition": None,
                                "extraction": None,
                                "total": round((time.monotonic()-started_mono)*1000, 3)}}
                self._emit(job, result)
                if self.trace_writer is not None and self.debug_writer is not None:
                    duration = max(1e-9, time.monotonic() - started_mono)
                    child_cpu_finished = _child_cpu_seconds(processor)
                    if child_cpu_started is not None and child_cpu_finished is not None:
                        cpu_pct = max(0.0, (child_cpu_finished - child_cpu_started) /
                            duration * 100.0)
                        process_role = ("ppocr_standalone_server" if getattr(
                            processor, "is_standalone_server", False) else
                            "ppocr_worker_process")
                    else:
                        cpu_pct = max(0.0, (time.thread_time() - started_cpu) /
                            duration * 100.0)
                        process_role = "ppocr_worker_thread"
                    self.trace_writer.emit("gcastarter.performance", {
                        "metric_id": "P12",
                        "value": cpu_pct, "process_role": process_role},
                        elapsed_s=job.get("game_timestamp_s"),
                        correlations={"observation_id": job.get("source_observation_id")},
                        critical=False)
            finally:
                self._queue.task_done()

    def close(self) -> None:
        with self._lock:
            if self._closed:
                return
            self._closed = True
            self._queue.join()
            self._queue.put(None)
        self._thread.join()


class _PPOCRProcess:
    """Use a running standalone OCR server, or launch the isolated worker locally."""

    def __init__(self, root: Path, *, standalone_timeout_s: float | None = None):
        self.root = Path(root)
        self.using_standalone_server = False
        self._standalone = None
        mode = os.environ.get("GCA_PPOCR_STANDALONE", "auto").strip().casefold()
        if mode not in {"auto", "on", "off", "1", "0", "true", "false"}:
            raise ValueError("GCA_PPOCR_STANDALONE must be auto, on or off")
        if mode in {"on", "1", "true"}:
            require_server = True
        elif mode in {"off", "0", "false"}:
            require_server = False
        else:
            require_server = False
        server_pid = (_standalone_server_pid(self.root)
            if mode not in {"off", "0", "false"} else None)
        if server_pid is not None:
            timeout_s = (float(standalone_timeout_s) if standalone_timeout_s is not None else
                float(os.environ.get("GCA_PPOCR_SERVER_TIMEOUT_S", "120")))
            self._standalone = _PPOCRStandaloneServer(self.root, server_pid,
                timeout_s=timeout_s)
            self.process = SimpleNamespace(pid=server_pid)
            self.using_standalone_server = True
            self.is_standalone_server = True
            return
        if require_server:
            raise RuntimeError("standalone PP-OCR server is not running; launch tools/start_ppocr.sh")
        self.is_standalone_server = False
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
        ready_line = self.process.stdout.readline() if self.process.stdout else ""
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

    def __call__(self, image: bytes, *, objective_indicators=()) -> Mapping[str, Any]:
        import json
        import base64
        if self._standalone is not None:
            return self._standalone(image, objective_indicators=objective_indicators)
        if self.process.poll() is not None or self.process.stdin is None or self.process.stdout is None:
            raise RuntimeError("PP-OCRv5 worker exited")
        self.process.stdin.write(json.dumps({"image_b64": base64.b64encode(image).decode("ascii"),
            "objective_indicators": list(objective_indicators)}) + "\n")
        self.process.stdin.flush()
        line = self.process.stdout.readline()
        if not line:
            raise RuntimeError("PP-OCRv5 worker returned no result")
        result = json.loads(line)
        if result.get("error"):
            raise RuntimeError(str(result["error"]))
        return result

    def close(self) -> None:
        if self._standalone is not None:
            return
        if self.process.poll() is None:
            self.process.terminate()
            try:
                self.process.wait(timeout=2)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait()


def _standalone_server_pid(root: Path) -> int | None:
    state = Path(root) / ".cache/ppocr-standalone"
    pid_path, requests_path = state / "server.pid", state / "requests.jsonl"
    try:
        pid = int(pid_path.read_text(encoding="ascii").strip())
        if pid <= 0 or not requests_path.is_fifo():
            return None
        os.kill(pid, 0)
        return pid
    except (OSError, ValueError):
        return None


class _PPOCRStandaloneServer:
    """Client for tools/start_ppocr.sh's request FIFO and correlated JSON log."""

    def __init__(self, root: Path, pid: int, *, timeout_s: float):
        self.state = Path(root) / ".cache/ppocr-standalone"
        self.requests_path = self.state / "requests.jsonl"
        self.log_path = self.state / "server.jsonl"
        self.lock_path = self.state / "client.lock"
        self.pid = int(pid)
        self.timeout_s = float(timeout_s)
        if self.timeout_s <= 0:
            raise ValueError("standalone PP-OCR request timeout must be positive")
        self._lock = threading.Lock()
        self._wait_until_ready()

    def _wait_until_ready(self) -> None:
        deadline = time.monotonic() + self.timeout_s
        while time.monotonic() < deadline:
            try:
                with self.log_path.open("r", encoding="utf-8") as stream:
                    line = stream.readline()
                status = json.loads(line) if line else None
            except (OSError, json.JSONDecodeError):
                status = None
            if isinstance(status, Mapping) and status.get("ready") is True:
                return
            if isinstance(status, Mapping) and status.get("ready") is False:
                raise RuntimeError(str(status.get("error") or
                    "standalone PP-OCR server initialization failed"))
            try:
                os.kill(self.pid, 0)
            except OSError as exc:
                raise RuntimeError("standalone PP-OCR server exited during initialization") from exc
            time.sleep(.05)
        raise TimeoutError(f"standalone PP-OCR server did not become ready in {self.timeout_s:g}s")

    def __call__(self, image: bytes, *, objective_indicators=()) -> Mapping[str, Any]:
        import base64
        import fcntl
        import json

        request_id = uuid.uuid4().hex
        request = {"request_id": request_id,
            "image_b64": base64.b64encode(image).decode("ascii"),
            "objective_indicators": list(objective_indicators)}
        with self._lock, self.lock_path.open("a", encoding="ascii") as lock_stream:
            fcntl.flock(lock_stream.fileno(), fcntl.LOCK_EX)
            log_offset = self.log_path.stat().st_size
            with self.requests_path.open("w", encoding="utf-8") as stream:
                stream.write(json.dumps(request, ensure_ascii=False, separators=(",", ":")) + "\n")
                stream.flush()
            deadline = time.monotonic() + self.timeout_s
            while time.monotonic() < deadline:
                try:
                    with self.log_path.open("r", encoding="utf-8") as stream:
                        stream.seek(log_offset)
                        line = stream.readline()
                except OSError as exc:
                    raise RuntimeError(f"cannot read standalone PP-OCR response log: {exc}") from exc
                if line:
                    log_offset += len(line.encode("utf-8"))
                    try:
                        response = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    if isinstance(response, Mapping) and response.get("request_id") == request_id:
                        if response.get("error"):
                            raise RuntimeError(str(response["error"]))
                        return response
                    continue
                try:
                    os.kill(self.pid, 0)
                except OSError as exc:
                    raise RuntimeError("standalone PP-OCR server exited while processing a request") from exc
                time.sleep(.01)
            raise TimeoutError(f"standalone PP-OCR request timed out after {self.timeout_s:g}s")

