"""Screenshot-led lifecycle and visible rejection recognition.

OCR is an optional, background enhancement. The control loop consumes cached
text only; missing OCR never delays browser input.
"""
from __future__ import annotations

import asyncio
import re
import shutil
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from PIL import Image


_START = re.compile(r"\b(title|press .{1,18} to start|click .{1,18} to start|start game|new game)\b", re.I)
_FAIL = re.compile(r"\b(game over|you died|dead|try again|failed|failure|restart)\b", re.I)
_SUCCESS = re.compile(r"\b(level complete|level completed|you win|victory|mission complete|success)\b", re.I)
_OVERLAY = re.compile(r"\b(pause|paused|resume|continue|settings|confirm|cancel|dialog)\b", re.I)
_REJECTION = re.compile(r"\b(can't|cannot|invalid|not allowed|can't use|cannot use|blocked|no space|can't dig|cannot dig|failed interaction)\b", re.I)
_PRESS_KEY = re.compile(r"\bpress\s+(space(?:bar)?|enter|return|escape|esc|[a-z])\b", re.I)


@dataclass(frozen=True, slots=True)
class LifecycleDecision:
    state: str
    action: dict[str, Any] | None = None
    transition: str | None = None
    recovery_failed: bool = False
    confidence: float = 0.0
    evidence: tuple[str, ...] = ()


def _ocr_image(path: Path, executable: str) -> str:
    """Return OCR text through a local Tesseract executable, if configured."""
    import subprocess
    result = subprocess.run([executable, str(path), "stdout", "--psm", "6"],
                            capture_output=True, text=True, timeout=1.0, check=False)
    return result.stdout[:4000] if result.returncode == 0 else ""


class VisualLifecycleManager:
    """Bounded lifecycle state machine; no evaluator state or input authority."""

    MAX_ATTEMPTS = 3

    def __init__(self, *, enabled: bool = True, ocr_executable: str | None = None):
        self.enabled = enabled
        self.ocr_executable = ocr_executable or shutil.which("tesseract")
        self.state = "unknown"
        self._task: asyncio.Task | None = None
        self._last_ocr_schedule = 0.0
        self._text = ""
        self._initial_hash: str | None = None
        self._last_hash: str | None = None
        self._start_key: str | None = None
        self._restart_keys: tuple[str, ...] = ()
        self._attempts = 0
        self._awaiting_transition = False
        self._last_action_at: float | None = None
        self._last_action: dict[str, Any] | None = None
        self._last_rejection: tuple[str, float] | None = None
        self._last_t: float | None = None
        self.metrics = {"states": {}, "state_seconds": {}, "transitions": 0, "start_attempts": 0,
                        "restart_attempts": 0, "successful_transitions": 0,
                        "recovery_failures": 0, "recovery_latency_s": []}

    def reset(self) -> None:
        if self._task and not self._task.done():
            self._task.cancel()
        self._task = None
        self._last_ocr_schedule = 0.0
        self._text = ""
        self.state = "unknown"
        self._initial_hash = self._last_hash = None
        self._start_key = None
        self._restart_keys = ()
        self._attempts = 0
        self._awaiting_transition = False
        self._last_action_at = None
        self._last_action = None
        self._last_rejection = None
        self._last_t = None
        self.metrics = {"states": {}, "state_seconds": {}, "transitions": 0,
                        "start_attempts": 0, "restart_attempts": 0,
                        "successful_transitions": 0, "recovery_failures": 0,
                        "recovery_latency_s": []}

    @staticmethod
    def classify_text(text: str) -> str | None:
        if _SUCCESS.search(text):
            return "success"
        if _FAIL.search(text):
            return "failure"
        if _START.search(text):
            return "title"
        if _OVERLAY.search(text):
            return "overlay"
        return None

    @staticmethod
    def _canonical(key: str) -> str:
        value = key.casefold()
        return {"spacebar": "Space", "space": "Space", "esc": "Escape",
                "return": "Enter"}.get(value, key)

    def observe(self, observation, *, features=None, public_instructions: str = "",
                allowed_keys=(), lifecycle_keys=()) -> LifecycleDecision:
        if not self.enabled:
            return LifecycleDecision(self.state)
        if self._task is not None and self._task.done():
            try:
                self._text = self._task.result()
            except Exception:
                self._text = ""
            self._task = None
        path = observation.screenshot_path
        now = time.monotonic()
        if self.ocr_executable and path and self._task is None and now - self._last_ocr_schedule >= 0.5:
            # OCR work runs off-thread and is consumed on a later observation.
            self._task = asyncio.create_task(asyncio.to_thread(_ocr_image, Path(path), self.ocr_executable))
            self._last_ocr_schedule = now
        digest = getattr(features, "perceptual_hash", None)
        if self._initial_hash is None:
            self._initial_hash = digest
        previous_hash = self._last_hash
        self._last_hash = digest
        controls = {self._canonical(str(key)) for key in allowed_keys}
        lifecycle = {self._canonical(str(key)) for key in lifecycle_keys}
        instructions = str(public_instructions)
        self._start_key = next((self._canonical(match.group(1)) for match in [_PRESS_KEY.search(instructions)]
                                if match and self._canonical(match.group(1)) in controls | lifecycle), None)
        self._restart_keys = tuple(key for key in ("r", "Space", "Enter", "Escape")
                                   if key in controls | lifecycle)
        text_state = self.classify_text(self._text)
        state = text_state
        evidence: list[str] = []
        if text_state:
            evidence.append("ocr:" + text_state)
        if state is None and self._initial_hash and digest == self._initial_hash:
            if self._attempts == 0 and self._start_key and re.search(r"\b(start|begin|press)\b", instructions, re.I):
                state = "title"
                evidence.append("initial frame plus public start instructions")
            elif self._awaiting_transition:
                state = "title"
                evidence.append("start screen unchanged after lifecycle input")
        if state is None:
            if features is not None and getattr(features, "scene_change", False):
                state = "active"
                evidence.append("visual scene transition")
            elif self.state == "active" or (features is not None and not getattr(features, "static", False)):
                state = "active"
                evidence.append("non-static gameplay frame")
            else:
                state = self.state if self.state != "unknown" else "unknown"
        transition = f"{self.state}->{state}" if state != self.state else None
        if transition:
            self.metrics["transitions"] += 1
        if self._last_t is not None:
            spent = max(0.0, float(observation.t) - self._last_t)
            times = self.metrics["state_seconds"]
            times[self.state] = times.get(self.state, 0.0) + spent
        self._last_t = float(observation.t)
        self.state = state
        self.metrics["states"][state] = self.metrics["states"].get(state, 0) + 1
        if state == "active" and self._awaiting_transition:
            self.metrics["successful_transitions"] += 1
            if self._last_action_at is not None:
                self.metrics["recovery_latency_s"].append(max(0.0, observation.t - self._last_action_at))
            self._awaiting_transition = False
            self._attempts = 0
        action = None
        failed = False
        if state in {"title", "failure", "overlay"}:
            if self._awaiting_transition:
                # A new screenshot with unchanged title/failure is a failed attempt.
                if digest is None or digest == previous_hash or text_state == state:
                    if self._attempts >= self.MAX_ATTEMPTS:
                        failed = True
                        self.metrics["recovery_failures"] += 1
                        self._awaiting_transition = False
                    else:
                        self._awaiting_transition = False
            keys = ([self._start_key] if state == "title" else list(self._restart_keys)
                    if state == "failure" else ["Enter", "Space", "Escape"])
            key = next((candidate for candidate in keys if candidate and candidate in controls | lifecycle), None)
            if state in {"title", "failure", "overlay"} and key is None and not self._awaiting_transition and not failed:
                failed = True
                self.metrics["recovery_failures"] += 1
            if key and not failed and (not self._awaiting_transition):
                action = {"action": "press_key", "key": key, "duration": 0.05}
                self._attempts += 1
                self._awaiting_transition = True
                self._last_action_at = observation.t
                self._last_action = action
                self.metrics["start_attempts" if state == "title" else "restart_attempts"] += 1
        if state == "success":
            self._awaiting_transition = False
            continuation = next((self._canonical(match.group(1)) for match in [_PRESS_KEY.search(self._text)]
                                 if match and self._canonical(match.group(1)) in controls | lifecycle), None)
            if continuation and re.search(r"\b(continue|next level|next game|restart)\b", self._text, re.I):
                action = {"action": "press_key", "key": continuation, "duration": 0.05}
                self.metrics["restart_attempts"] += 1
                self._last_action_at = observation.t
        return LifecycleDecision(state, action, transition, failed,
                                 0.95 if text_state else 0.65 if action else 0.35,
                                 tuple(evidence))


class RejectionFeedback:
    """Correlates explicit visible rejection text to recently dispatched actions."""

    def __init__(self, *, enabled: bool = True, suppression_s: float = 30.0):
        self.enabled = enabled
        self.suppression_s = suppression_s
        self._last_action: dict[str, Any] | None = None
        self._last_scene: str | None = None
        self._target_counts: dict[tuple[str, str], int] = {}
        self._expires: dict[tuple[str, str], float] = {}
        self.events: list[dict[str, Any]] = []

    def observe(self, text: str, action: dict[str, Any] | None, *, scene_id: str,
                now: float, confirmed_dispatch: bool) -> dict[str, Any] | None:
        if not self.enabled or not _REJECTION.search(text or "") or not confirmed_dispatch or not action:
            self._last_action = action
            self._last_scene = scene_id
            return None
        candidate_id = str(action.get("candidate_id") or action.get("id") or action.get("action", "unknown"))
        region = str(action.get("target_region") or action.get("target") or
                     (f"{int(action['x'])//80}:{int(action['y'])//80}" if "x" in action and "y" in action else "global"))
        key = (scene_id, region)
        count = self._target_counts.get(key, 0) + 1
        self._target_counts[key] = count
        self._expires[key] = now + self.suppression_s
        event = {"candidate_id": candidate_id, "target_region": region,
                 "scene_id": scene_id, "count": count, "text": text[:240],
                 "confirmed": True}
        self.events.append(event)
        return event

    def penalties(self, *, scene_id: str, now: float,
                  candidates: tuple[dict[str, Any], ...] = ()) -> dict[str, float]:
        if not self.enabled:
            return {}
        result = {}
        for event in self.events:
            key = (event["scene_id"], event["target_region"])
            if event["scene_id"] == scene_id and self._expires.get(key, 0) > now:
                result[event["candidate_id"]] = min(2.0, 0.8 * event["count"])
                for candidate in candidates:
                    action = candidate.get("action", {})
                    region = (f"{int(action['x'])//80}:{int(action['y'])//80}"
                              if "x" in action and "y" in action else "global")
                    if region == event["target_region"]:
                        result[str(candidate.get("id"))] = min(2.0, 0.8 * event["count"])
        return result

    def scene_changed(self, scene_id: str) -> None:
        if scene_id != self._last_scene:
            self._expires = {key: expiry for key, expiry in self._expires.items()
                             if key[0] == scene_id}
            self._last_scene = scene_id

