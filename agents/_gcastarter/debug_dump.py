"""Nonblocking raw prompt and response dumps for GCA Starter."""

from __future__ import annotations

import json
from pathlib import Path
import queue
import threading
from typing import Any


class AsyncDebugDumpWriter:
    """Serialize and persist inference payloads on a dedicated worker thread."""

    _STOP = object()

    def __init__(self, directory: Path):
        self.directory = Path(directory)
        self._queue: queue.Queue[Any] = queue.Queue()
        self._errors: list[BaseException] = []
        self._closed = False
        self._sequence = 0
        self._lock = threading.Lock()
        self._thread = threading.Thread(target=self._run, name="gcastarter-debug-dump",
                                        daemon=True)
        self._thread.start()

    def submit(self, prompt: Any, answer: Any) -> None:
        with self._lock:
            if self._closed:
                return
            self._sequence += 1
            sequence = self._sequence
            self._queue.put_nowait((sequence, prompt, answer))

    def _run(self) -> None:
        while True:
            item = self._queue.get()
            try:
                if item is self._STOP:
                    return
                sequence, prompt, answer = item
                self.directory.mkdir(parents=True, exist_ok=True)
                for label, value in (("prompt", prompt), ("answer", answer)):
                    target = self.directory / f"{label}_{sequence:06d}.json"
                    target.write_text(json.dumps(value, ensure_ascii=False,
                        separators=(",", ":"), default=str), encoding="utf-8")
            except BaseException as exc:
                self._errors.append(exc)
            finally:
                self._queue.task_done()

    def close(self) -> None:
        with self._lock:
            if self._closed:
                return
            self._closed = True
            self._queue.put(self._STOP)
        self._queue.join()
        self._thread.join()
        if self._errors:
            raise RuntimeError(f"GCA Starter debug dump failed: {self._errors[0]}") from self._errors[0]
