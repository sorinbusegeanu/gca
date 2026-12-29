"""Asynchronous, correlated evidence writer for GCA V4 debug runs."""

from __future__ import annotations

import base64
import hashlib
import json
from pathlib import Path
import queue
import re
import threading
import time
import uuid
from typing import Any, Mapping


_DATA_IMAGE = re.compile(r"^data:image/([a-zA-Z0-9.+-]+);base64,(.*)$", re.DOTALL)


class AsyncDebugDumpWriter:
    """Persist prompt/response evidence, events and deduplicated screenshots off-thread."""

    _STOP = object()

    def __init__(self, directory: Path, *, episode_id: str | None = None):
        self.directory = Path(directory)
        self.episode_id = str(episode_id or self.directory.name)
        self._origin = time.monotonic()
        self._queue: queue.Queue[Any] = queue.Queue()
        self._errors: list[BaseException] = []
        self._closed = False
        self._sequence = 0
        self._dump_sequence = 0
        self._inference_requests: dict[str, tuple[int, int, dict[str, Any]]] = {}
        self._submitted_events = 0
        self._inference_calls = 0
        self._screenshot_count = 0
        self._lock = threading.Lock()
        self._seen_observations: set[str] = set()
        self._screenshot_by_hash: dict[str, str] = {}
        self._screenshot_by_observation: dict[str, str] = {}
        self._screenshot_by_index: dict[tuple[str, int], str] = {}
        self._last_processing_duration_s = 0.0
        self._thread = threading.Thread(target=self._run, name="gcav4-debug-dump",
                                        daemon=True)
        self._thread.start()

    def submit(self, prompt: Any, answer: Any, *, metadata: Mapping[str, Any] | None = None) -> None:
        """Queue complete inference evidence; ``answer=None`` represents a failed request."""
        request_id = self.start_request(prompt, metadata=metadata)
        self.update_request(request_id, answer, metadata=metadata)

    def start_request(self, prompt: Any, *, metadata: Mapping[str, Any] | None = None) -> str:
        """Persist prompt and request history as soon as an inference is dispatched."""
        with self._lock:
            if self._closed:
                return str((metadata or {}).get("request_id") or "")
            if (metadata or {}).get("episode_id"):
                self.episode_id = str((metadata or {})["episode_id"])
            request_id = str((metadata or {}).get("request_id") or uuid.uuid4().hex)
            self._sequence += 1
            self._submitted_events += 1
            self._inference_calls += 1
            self._dump_sequence += 1
            dump_sequence = self._dump_sequence
            request_sequence = self._sequence
            details = dict(metadata or {})
            details["request_id"] = request_id
            self._inference_requests[request_id] = (dump_sequence, request_sequence, details)
            self._queue.put_nowait(("request_start", dump_sequence, request_sequence,
                prompt, details))
            return request_id

    def update_request(self, request_id: str, answer: Any, *,
                       metadata: Mapping[str, Any] | None = None) -> None:
        """Append the terminal state for a previously persisted request."""
        with self._lock:
            if self._closed:
                return
            request = self._inference_requests.get(str(request_id))
            if request is None:
                return
            dump_sequence, _request_sequence, original = request
            self._sequence += 1
            self._submitted_events += 1
            details = {**original, **dict(metadata or {}), "request_id": str(request_id)}
            self._queue.put_nowait(("request_update", dump_sequence, self._sequence,
                answer, details))

    def submit_event(self, event_type: str, payload: Mapping[str, Any], *,
                     elapsed_s: float | None = None, episode_id: str | None = None,
                     observation_id: str | None = None, request_id: str | None = None,
                     action_id: str | None = None, screenshot_bytes: bytes | None = None,
                     screenshot_extension: str = "jpg") -> None:
        with self._lock:
            if self._closed:
                return
            if episode_id:
                self.episode_id = str(episode_id)
            self._sequence += 1
            self._submitted_events += 1
            envelope = {"schema_version": 1, "sequence": self._sequence,
                "event_id": uuid.uuid4().hex, "event_type": str(event_type),
                "episode_id": str(episode_id or self.episode_id),
                "elapsed_s": (max(0.0, float(elapsed_s)) if elapsed_s is not None
                              else max(0.0, time.monotonic() - self._origin)),
                "timestamp_monotonic": time.monotonic(),
                "observation_id": observation_id, "request_id": request_id,
                "action_id": action_id, "payload": dict(payload)}
            if screenshot_bytes is not None and observation_id:
                safe_observation_id = re.sub(r"[^A-Za-z0-9_.-]", "_", observation_id)
                if observation_id not in self._seen_observations:
                    self._seen_observations.add(observation_id)
                    self._screenshot_count += 1
                    envelope["_screenshot"] = (bytes(screenshot_bytes),
                                                str(screenshot_extension or "jpg"))
                envelope["screenshot_ref"] = f"screenshots/{safe_observation_id}.{screenshot_extension}"
            self._queue.put_nowait(("event", envelope))

    def capture_observation(self, observation: Any, *,
                            image_bytes: bytes | bytearray | None = None) -> None:
        image = (image_bytes if isinstance(image_bytes, (bytes, bytearray)) else
            getattr(observation, "image_bytes", None))
        observation_id = getattr(observation, "observation_id", None)
        if not isinstance(image, (bytes, bytearray)) or not observation_id:
            return
        self.submit_event("observation.captured", {
            "captured_at_monotonic": getattr(observation, "captured_at_monotonic_s", None),
            "observation_index": getattr(observation, "observation_index", None)},
            elapsed_s=getattr(observation, "t", None),
            episode_id=getattr(observation, "episode_id", None),
            observation_id=str(observation_id), screenshot_bytes=bytes(image))

    def _write_json(self, path: Path, value: Any) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value, ensure_ascii=False, separators=(",", ":"),
                                   default=str), encoding="utf-8")

    def _normalize_images(self, value: Any, screenshot_refs: list[str],
                          observation_ids: list[Any], image_index: list[int]) -> Any:
        if isinstance(value, Mapping):
            if value.get("type") == "localImage" or "localImage" in value:
                ref = value.get("path") or value.get("localImage")
                screenshot_refs.append(str(ref))
                observation_id = (observation_ids[image_index[0]]
                    if image_index[0] < len(observation_ids) else None)
                image_index[0] += 1
                return {"type": "image_ref", "observation_id": observation_id,
                        "source_path": Path(str(ref)).name}
            return {key: self._normalize_images(item, screenshot_refs, observation_ids, image_index)
                    for key, item in value.items()}
        if isinstance(value, list):
            return [self._normalize_images(item, screenshot_refs, observation_ids, image_index)
                    for item in value]
        if isinstance(value, str):
            match = _DATA_IMAGE.match(value)
            if match:
                try:
                    raw = base64.b64decode(match.group(2), validate=False)
                except (ValueError, TypeError):
                    raw = b""
                digest = hashlib.sha256(raw).hexdigest()
                ext = match.group(1).split("+")[0].replace("jpeg", "jpg")
                rel = self._screenshot_by_hash.get(digest)
                observation_id = (observation_ids[image_index[0]]
                    if image_index[0] < len(observation_ids) else None)
                image_index[0] += 1
                if observation_id is not None:
                    known_rel = self._screenshot_by_observation.get(str(observation_id))
                    same_observation_image = False
                    if known_rel:
                        known_path = self.directory / known_rel
                        same_observation_image = (known_path.exists() and
                            hashlib.sha256(known_path.read_bytes()).hexdigest() == digest)
                    rel = (known_rel if same_observation_image else
                        f"screenshots/assets/{digest}.{ext}")
                    if raw and known_rel is None:
                        target = self.directory / rel
                        if not target.exists():
                            target.parent.mkdir(parents=True, exist_ok=True)
                            target.write_bytes(raw)
                        self._screenshot_by_observation[str(observation_id)] = rel
                        self._screenshot_by_hash[digest] = rel
                    elif raw and not same_observation_image:
                        target = self.directory / rel
                        if not target.exists():
                            target.parent.mkdir(parents=True, exist_ok=True)
                            target.write_bytes(raw)
                        self._screenshot_by_hash[digest] = rel
                elif rel is None:
                    rel = f"screenshots/assets/{digest}.{ext}"
                if raw and digest not in self._screenshot_by_hash and observation_id is None:
                    target = self.directory / rel
                    if not target.exists():
                        target.parent.mkdir(parents=True, exist_ok=True)
                        target.write_bytes(raw)
                screenshot_refs.append(rel)
                return {"type": "image_ref", "observation_id": observation_id,
                        "asset": rel, "sha256": digest}
        return value

    def _write_event(self, event: dict[str, Any]) -> None:
        screenshot = event.pop("_screenshot", None)
        if screenshot is not None:
            raw, extension = screenshot
            target = self.directory / str(event["screenshot_ref"])
            target.parent.mkdir(parents=True, exist_ok=True)
            if not target.exists():
                target.write_bytes(raw)
            self._screenshot_by_hash[hashlib.sha256(raw).hexdigest()] = str(event["screenshot_ref"])
            observation_id = event.get("observation_id")
            if observation_id:
                self._screenshot_by_observation[str(observation_id)] = str(event["screenshot_ref"])
                index = event.get("payload", {}).get("observation_index")
                if isinstance(index, int):
                    episode_id = str(event.get("episode_id"))
                    self._screenshot_by_index[(episode_id, index)] = str(event["screenshot_ref"])
                    self._screenshot_by_observation[f"{episode_id}:{index}"] = str(event["screenshot_ref"])
        path = self.directory / "events.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(event, ensure_ascii=False, separators=(",", ":"),
                                   default=str) + "\n")

    def _write_inference(self, dump_sequence: int, request_sequence: int,
                         response_sequence: int, prompt: Any, answer: Any,
                         metadata: dict[str, Any]) -> None:
        refs: list[str] = []
        observation_ids = list(metadata.get("screenshot_observation_ids") or ())
        if not observation_ids and metadata.get("observation_id"):
            observation_ids = [metadata["observation_id"]]
        image_index = [0]
        prompt = self._normalize_images(prompt, refs, observation_ids, image_index)
        answer = self._normalize_images(answer, refs, observation_ids, image_index)
        prompt_path = f"prompt_{dump_sequence:06d}.json"
        answer_path = None if answer is None else f"answer_{dump_sequence:06d}.json"
        self._write_json(self.directory / prompt_path, prompt)
        if answer_path:
            self._write_json(self.directory / answer_path, answer)
        common = {"request_type": metadata.get("request_type", "gameplay"),
            "model": metadata.get("model"), "prompt_ref": prompt_path,
            "response_ref": answer_path, "screenshot_refs": list(dict.fromkeys(refs)),
            "attached_image_count": metadata.get("attached_image_count"),
            "prompt_text_tokens": metadata.get("prompt_text_tokens"),
            "request_summary": metadata.get("request_summary"),
            "request_started_monotonic": metadata.get("request_started_monotonic"),
            "response_arrived_monotonic": metadata.get("response_arrived_monotonic"),
            "status": metadata.get("status"), "raw_text": metadata.get("raw_text"),
            "parsed": metadata.get("parsed"), "validation": metadata.get("validation"),
            "error": metadata.get("error")}
        ids = {key: metadata.get(key) for key in
               ("episode_id", "observation_id", "request_id", "action_id")}
        self._write_event({"schema_version": 1, "sequence": request_sequence,
            "event_id": uuid.uuid4().hex, "event_type": "vlm.request",
            "episode_id": str(ids["episode_id"] or self.episode_id),
            "elapsed_s": metadata.get("elapsed_s"), "timestamp_monotonic":
                common["request_started_monotonic"], **{k: v for k, v in ids.items() if v},
            "payload": common})
        if answer is not None or common["status"]:
            self._write_event({"schema_version": 1, "sequence": response_sequence,
                "event_id": uuid.uuid4().hex, "event_type": "vlm.response",
                "episode_id": str(ids["episode_id"] or self.episode_id),
                "elapsed_s": metadata.get("response_elapsed_s", metadata.get("elapsed_s")),
                "timestamp_monotonic": common["response_arrived_monotonic"],
                **{k: v for k, v in ids.items() if v}, "payload": common})

    def _run(self) -> None:
        while True:
            item = self._queue.get()
            started = time.monotonic()
            try:
                if item is self._STOP:
                    self._write_json(self.directory / "manifest.json", {
                        "schema_version": 1, "episode_id": self.episode_id,
                        **self.summary})
                    return
                if item[0] == "event":
                    self._write_event(item[1])
                elif item[0] == "request_start":
                    _, dump_sequence, request_sequence, prompt, metadata = item
                    self._write_request_start(dump_sequence, request_sequence, prompt, metadata)
                elif item[0] == "request_update":
                    _, dump_sequence, response_sequence, answer, metadata = item
                    self._write_request_update(dump_sequence, response_sequence, answer, metadata)
                else:
                    _, dump_sequence, request_sequence, response_sequence, prompt, answer, metadata = item
                    self._write_inference(dump_sequence, request_sequence, response_sequence,
                                          prompt, answer, metadata)
            except BaseException as exc:
                self._errors.append(exc)
            finally:
                self._last_processing_duration_s = time.monotonic() - started
                self._queue.task_done()

    def performance_stats(self) -> dict[str, float | int]:
        """Return cheap async writer health counters for debug telemetry."""
        return {"queue_backlog": self._queue.qsize(),
            "processing_duration_s": float(self._last_processing_duration_s)}

    def close(self) -> None:
        with self._lock:
            if self._closed:
                return
            self._closed = True
            self._queue.put(self._STOP)
        self._queue.join()
        self._thread.join()
        if self._errors:
            raise RuntimeError(f"GCA V4 debug dump failed: {self._errors[0]}") from self._errors[0]

    def _write_request_start(self, dump_sequence: int, request_sequence: int,
                             prompt: Any, metadata: dict[str, Any]) -> None:
        refs: list[str] = []
        observation_ids = list(metadata.get("screenshot_observation_ids") or ())
        if not observation_ids and metadata.get("observation_id"):
            observation_ids = [metadata["observation_id"]]
        prompt = self._normalize_images(prompt, refs, observation_ids, [0])
        prompt_ref = f"prompt_{dump_sequence:06d}.json"
        self._write_json(self.directory / prompt_ref, prompt)
        self._write_event({"schema_version": 1, "sequence": request_sequence,
            "event_id": uuid.uuid4().hex, "event_type": "vlm.request",
            "episode_id": str(metadata.get("episode_id") or self.episode_id),
            "elapsed_s": metadata.get("elapsed_s"),
            "timestamp_monotonic": metadata.get("request_started_monotonic"),
            "request_id": metadata.get("request_id"),
            "payload": {"request_type": metadata.get("request_type", "gameplay"),
                "model": metadata.get("model"), "prompt_ref": prompt_ref,
                "response_ref": None, "screenshot_refs": list(dict.fromkeys(refs)),
                "attached_image_count": metadata.get("attached_image_count"),
                "prompt_text_tokens": metadata.get("prompt_text_tokens"),
                "request_started_monotonic": metadata.get("request_started_monotonic"),
                "status": "dispatched"}})

    def _write_request_update(self, dump_sequence: int, response_sequence: int,
                              answer: Any, metadata: dict[str, Any]) -> None:
        refs: list[str] = []
        observation_ids = list(metadata.get("screenshot_observation_ids") or ())
        answer = self._normalize_images(answer, refs, observation_ids, [0])
        response_ref = f"answer_{dump_sequence:06d}.json"
        if answer is not None:
            self._write_json(self.directory / response_ref, answer)
        self._write_event({"schema_version": 1, "sequence": response_sequence,
            "event_id": uuid.uuid4().hex, "event_type": "vlm.response",
            "episode_id": str(metadata.get("episode_id") or self.episode_id),
            "elapsed_s": metadata.get("response_elapsed_s", metadata.get("elapsed_s")),
            "timestamp_monotonic": metadata.get("response_arrived_monotonic"),
            "request_id": metadata.get("request_id"),
            "payload": {"request_type": metadata.get("request_type", "gameplay"),
                "model": metadata.get("model"), "response_ref":
                    response_ref if answer is not None else None,
                "status": metadata.get("status"), "raw_text": metadata.get("raw_text"),
                "parsed": metadata.get("parsed"), "validation": metadata.get("validation"),
                "finish_reason": metadata.get("finish_reason"),
                "usage": metadata.get("usage"), "latency_s": metadata.get("latency_s"),
                "response_arrived_monotonic": metadata.get("response_arrived_monotonic"),
                "error": metadata.get("error")}})

    @property
    def summary(self) -> dict[str, int]:
        return {"event_count": self._submitted_events,
            "inference_calls": self._inference_calls,
            "screenshot_count": self._screenshot_count}
