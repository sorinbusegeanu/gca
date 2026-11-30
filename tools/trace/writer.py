"""Bounded, incrementally persisted benchmark event traces."""
from __future__ import annotations

import asyncio
import json
import os
import queue
import threading
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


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


class TraceWriter:
    """Episode trace writer with bounded asynchronous batching and critical fallback."""

    def __init__(self, episode_dir: Path, *, run_id: str, game_id: str,
                 episode_id: str, capacity: int = 4096, batch_size: int = 64):
        self.episode_dir = Path(episode_dir)
        self.episode_dir.mkdir(parents=True, exist_ok=True)
        self.path = self.episode_dir / "trace.jsonl"
        self.run_id, self.game_id, self.episode_id = run_id, game_id, episode_id
        self.started = time.monotonic()
        self.capacity, self.batch_size = max(64, capacity), max(1, batch_size)
        self._queue: queue.Queue[dict[str, Any] | None] = queue.Queue(self.capacity)
        self._closed = False
        self._write_lock = threading.Lock()
        self._thread = threading.Thread(target=self._worker, name="gca-trace-writer", daemon=True)
        self._thread.start()
        self._counts = {"events": 0, "dropped": 0, "saturation": 0, "write_errors": 0}
        self._overhead_s = 0.0

    def emit(self, event_type: str, payload: dict[str, Any] | None = None, *,
             elapsed_s: float | None = None, correlations: dict[str, Any] | None = None,
             critical: bool = False) -> dict[str, Any]:
        before = time.perf_counter()
        now = time.monotonic()
        event = {
            "schema_version": 1, "sequence": self._counts["events"] + self._counts["dropped"] + 1,
            "event_id": uuid.uuid4().hex, "event_type": str(event_type),
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "timestamp_monotonic": now, "elapsed_gameplay_s": elapsed_s if elapsed_s is not None else max(0.0, now - self.started),
            "run_id": self.run_id, "game_id": self.game_id, "episode_id": self.episode_id,
            "correlations": correlations or {}, "payload": payload or {},
        }
        if not self._closed:
            try:
                if critical:
                    self._queue.put(event, timeout=0.01)
                else:
                    self._queue.put_nowait(event)
                self._counts["events"] += 1
            except queue.Full:
                self._counts["saturation"] += 1
                if critical:
                    # Keep dispatch on the gameplay cadence. The event retains its
                    # sequence and monotonic time if this rare synchronous fallback
                    # reaches disk before earlier queued batches.
                    self._write([event])
                    self._counts["events"] += 1
                else:
                    self._counts["dropped"] += 1
        self._overhead_s += time.perf_counter() - before
        return event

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
        path = self.episode_dir / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with self._write_lock, path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(payload, ensure_ascii=False, default=str, allow_nan=False) + "\n")
            stream.flush()

    def _write(self, events: list[dict[str, Any]]) -> None:
        try:
            with self._write_lock, self.path.open("a", encoding="utf-8") as stream:
                for event in events:
                    stream.write(json.dumps(event, ensure_ascii=False, default=str, allow_nan=False) + "\n")
                stream.flush()
        except Exception:
            self._counts["write_errors"] += 1

    def _worker(self) -> None:
        while True:
            item = self._queue.get()
            if item is None:
                self._queue.task_done()
                return
            batch = [item]
            while len(batch) < self.batch_size:
                try:
                    nxt = self._queue.get_nowait()
                except queue.Empty:
                    break
                if nxt is None:
                    self._queue.task_done()
                    self._write(batch)
                    for _ in batch:
                        self._queue.task_done()
                    return
                batch.append(nxt)
            self._write(batch)
            for _ in batch:
                self._queue.task_done()

    def flush(self, timeout_s: float = 10.0) -> None:
        deadline = time.monotonic() + timeout_s
        while self._queue.unfinished_tasks and time.monotonic() < deadline:
            time.sleep(0.005)

    def close(self) -> dict[str, Any]:
        if not self._closed:
            self.flush()
            self._closed = True
            try:
                self._queue.put(None, timeout=1.0)
            except queue.Full:
                self._counts["write_errors"] += 1
            self._thread.join(timeout=2.0)
        metrics = {**self._counts, "queue_capacity": self.capacity,
                   "instrumentation_overhead_s": self._overhead_s,
                   "trace_bytes": self.path.stat().st_size if self.path.exists() else 0,
                   "writer_terminated": not self._thread.is_alive()}
        return metrics

    def __enter__(self) -> "TraceWriter":
        return self

    def __exit__(self, *_: Any) -> None:
        self.close()
