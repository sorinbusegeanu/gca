"""Notebook-derived generic explorer with asynchronous GameScaling proposals."""

from __future__ import annotations

import asyncio
import hashlib
import io
import json
import math
import os
import random
import re
import tempfile
import time
import uuid
from collections import deque
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Mapping

import numpy as np
from PIL import Image

from harnesses.actions import ActionPlan
from harnesses.base import Decision
from agents.gamescaling import GameScalingProposalClient, gamescaling_action_to_gca
from agents._gcastarter.adaptive_strategy import (AdaptiveStrategyController,
    VisibleScoreReader)
from agents._gcastarter.strategic_scripts import (ScriptLibrary, ScriptPriorityQueue,
    action_to_script, cpu_arm_script_id,
    cpu_arm_to_script, expire_position_specific_findings, format_execution_history,
    limit_findings_words, script_step_to_action,
    select_strategic_script_catalogue, strategic_response_schema)
from agents._gcastarter.strategic_images import prepare_strategic_screenshot


STRATEGIC_INTERVAL_S = 10.0
STRATEGIC_SCREENSHOT_INTERVAL_S = 0.6
STRATEGIC_CONTEXT_WINDOW_S = 10.0


def _verified_script_step_outcome(observation: Any, previous: Mapping[str, Any]) -> str:
    """Verify a script step from physical dispatch edges and native completion."""
    outcome = getattr(observation, "action_outcome", None)
    if outcome is None and isinstance(getattr(observation, "previous_result", None), Mapping):
        outcome = observation.previous_result.get("action_outcome")
    if outcome is None:
        return "unverified"
    invocation_id = str(previous.get("script_execution_id") or "")
    step_index = previous.get("step_index")
    dispatches = [dict(row) for row in getattr(outcome, "input_events", ())
        if isinstance(row, Mapping) and str(row.get("script_execution_id") or "") == invocation_id
        and row.get("script_step_index") == step_index]
    native_events = [dict(row) for row in getattr(outcome, "execution_events", ())
        if isinstance(row, Mapping) and str(row.get("script_execution_id") or "") == invocation_id
        and row.get("script_step_index") == step_index]
    states = [str(row.get("state") or "").lower() for row in native_events]
    if "interrupted" in states or "cancelled" in states:
        return "interrupted"
    if "failed" in states or "error" in states:
        return "failed"
    completed = next((row for row in reversed(native_events) if row.get("state") == "completed"), None)
    if completed is None:
        return "partial" if dispatches else "unverified"
    if not dispatches:
        return "complete" if previous.get("idle_step") is True else "unverified"
    expected = previous.get("step") if isinstance(previous.get("step"), Mapping) else {}
    expected_keys = {str(key) for key in expected.get("keys", ())}
    expected_buttons = {str(button) for button in expected.get("mouse_buttons", ())}
    expected_wheel = int(expected.get("wheel") or 0)
    states = [row for row in dispatches if row.get("event") == "input_state"]
    state_match = any(set(row.get("held_keys", ())) == expected_keys and
        set(row.get("held_buttons", ())) == expected_buttons and
        int(row.get("wheel", 0) or 0) == expected_wheel for row in states)
    downs = {str(row.get("key")) for row in dispatches if row.get("event") == "keydown"}
    clicks = {str(row.get("button")) for row in dispatches if row.get("event") == "mousedown"}
    wheel = sum(int(row.get("delta_y", 0) or 0) for row in dispatches
                if row.get("event") == "wheel")
    if (not (state_match or (expected_keys.issubset(downs) and
            expected_buttons.issubset(clicks))) or
            expected_wheel and abs(wheel) != abs(expected_wheel)):
        return "partial"
    start, end = completed.get("started_at_monotonic_s"), completed.get("terminated_at_monotonic_s")
    expected_ms = previous.get("dispatched_ms")
    if all(isinstance(value, (int, float)) for value in (start, end, expected_ms)):
        actual_ms = (float(end) - float(start)) * 1000
        frame_ms = float(completed.get("frame_duration_ms", 50.0))
        if abs(actual_ms - float(expected_ms)) > max(frame_ms, float(expected_ms) * 0.1):
            return "partial"
    return "complete"


ARROWS = ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"]
WASD = ["a", "d", "w", "s"]
OPENERS = ["click_center", "click_lower_center", "Space", "Enter",
           "click_blobs", "Space+click", "r", "any"]


def _gray(jpeg: bytes, size: tuple[int, int] = (96, 60)) -> np.ndarray:
    with Image.open(io.BytesIO(jpeg)) as image:
        image.draft("L", (size[0] * 4, size[1] * 4))
        return np.asarray(image.convert("L").resize(size, Image.Resampling.BILINEAR),
                          dtype=np.float32)


class VisualTitleMatcher:
    """Match a remembered lifecycle screen despite changes in a few image regions."""

    TILE_WIDTH = 8
    TILE_HEIGHT = 6
    TILE_MAE_LIMIT = 10.0
    MATCH_FRACTION = 0.80

    def __init__(self, reference: np.ndarray):
        self.reference = np.asarray(reference, dtype=np.float32).copy()

    def similarity(self, image: np.ndarray) -> float:
        candidate = np.asarray(image, dtype=np.float32)
        if candidate.shape != self.reference.shape or candidate.ndim != 2:
            return 0.0
        height, width = candidate.shape
        matching, total = 0, 0
        for top in range(0, height, self.TILE_HEIGHT):
            for left in range(0, width, self.TILE_WIDTH):
                ref = self.reference[top:top + self.TILE_HEIGHT,
                                     left:left + self.TILE_WIDTH]
                cur = candidate[top:top + self.TILE_HEIGHT,
                                 left:left + self.TILE_WIDTH]
                if ref.size and float(np.abs(ref - cur).mean()) <= self.TILE_MAE_LIMIT:
                    matching += 1
                total += 1
        return matching / total if total else 0.0

    def matches(self, image: np.ndarray) -> bool:
        return self.similarity(image) >= self.MATCH_FRACTION


def _parse_brief(text: str) -> dict[str, Any]:
    low = text.lower()
    keys: list[str] = []
    if "wasd" in low:
        keys.extend(WASD)
    if "arrow" in low:
        keys.extend(ARROWS)
    for name, key in (("space", "Space"), ("enter", "Enter"), ("shift", "Shift"),
                      ("escape", "Escape"), ("tab", "Tab")):
        if re.search(rf"\b{name}\b", low):
            keys.append(key)
    for match in re.finditer(r"(?<![A-Za-z'’])([A-Z0-9])(?![A-Za-z'’])", text):
        char = match.group(1)
        if char == "I":
            continue
        if char == "A" and not re.search(
                r"(?:press|hold|key|keys|use)\s+A\b|[,/]\s*A\b|\bA\s*[,/]|"
                r"\bA\s+(?:and|or)\s+[A-Z]\b|\b(?:and|or)\s+A\s+[a-z]*\b(?=.*\bD\b)", text):
            continue
        keys.append(char.lower())
    for match in re.finditer(r"\b([1-9])\s*[-–]\s*([1-9])\b", text):
        keys.extend(str(value) for value in range(int(match.group(1)), int(match.group(2)) + 1))
    mouse = bool(re.search(r"mouse|click|cursor|drag|aim|pointer|hover|tap", low))
    lifecycle_keys: list[str] = []
    start_keys: list[str] = []
    restart_keys: list[str] = []
    for clause in re.split(r"[;.!?\n]+", text):
        if not re.search(r"\b(start|restart|continue|title screen|after (?:dying|death))\b",
                         clause, flags=re.IGNORECASE):
            continue
        is_start = bool(re.search(r"\b(start|continue|title screen)\b", clause,
                                  flags=re.IGNORECASE))
        is_restart = bool(re.search(r"\b(restart|after (?:dying|death))\b", clause,
                                    flags=re.IGNORECASE))
        for key in keys:
            aliases = {"Space": r"\bspace\b", "Enter": r"\benter\b",
                "Escape": r"\b(?:escape|esc)\b", "Tab": r"\btab\b"}
            pattern = aliases.get(key, rf"(?<![A-Za-z0-9]){re.escape(key)}(?![A-Za-z0-9])")
            if re.search(pattern, clause, flags=re.IGNORECASE) and key not in lifecycle_keys:
                lifecycle_keys.append(key)
            if re.search(pattern, clause, flags=re.IGNORECASE):
                if is_start and key not in start_keys:
                    start_keys.append(key)
                if is_restart and key not in restart_keys:
                    restart_keys.append(key)
    return {"keys": list(dict.fromkeys(keys)), "mouse": mouse,
            "lifecycle_keys": lifecycle_keys,
            "start_keys": start_keys, "restart_keys": restart_keys,
            "fire": bool(re.search(
                r"hold (?:down )?the (?:left )?mouse|hold the left|continuously|fire", low))}


def blobs(gray: np.ndarray, limit: int = 6) -> list[tuple[float, float]]:
    """Find compact high-contrast screen regions that may be menu buttons."""
    from scipy import ndimage

    local = ndimage.uniform_filter(gray, 3)
    background = ndimage.uniform_filter(gray, 15)
    mask = np.abs(local - background) > 28
    mask = ndimage.binary_closing(mask, np.ones((3, 3)))
    labels, _ = ndimage.label(mask)
    candidates = []
    height, width = gray.shape
    for index, box in enumerate(ndimage.find_objects(labels), 1):
        if box is None:
            continue
        ys, xs = box
        box_height, box_width = ys.stop - ys.start, xs.stop - xs.start
        area = int((labels[box] == index).sum())
        if (3 <= box_height <= height * 0.35 and 6 <= box_width <= width * 0.6 and
                area >= 0.4 * box_height * box_width):
            candidates.append((area, ((xs.start + xs.stop) / 2 / width,
                                      (ys.start + ys.stop) / 2 / height)))
    candidates.sort(reverse=True)
    return [point for _, point in candidates[:limit]]


class NotebookExplorer:
    """Visual responsiveness and novelty explorer ported from gga-starter.ipynb."""

    def __init__(self, seed: int = 7):
        self.seed = seed
        self.reset_game(None)

    def reset_game(self, info: Mapping[str, Any] | None) -> None:
        self.t = 0
        self.last_elapsed = float("inf")
        self.previous = None
        self.seen: set[bytes] = set()
        self.static_run = 0
        self.opener_index = 0
        self.arm: tuple[Any, ...] | None = None
        self.arm_age = 0
        self.stats: dict[tuple[Any, ...], list[float]] = {}
        self.restarts = 0
        self.recent_diffs = deque(maxlen=12)
        self.diff = 0.0
        self.change_fraction = 0.0
        self.rng = random.Random(self.seed)
        self.brief = _parse_brief(" ".join((str((info or {}).get("controls") or ""),
                                             str((info or {}).get("description") or ""))))
        self.arms = self._build_arms()
        self.last_kind = "skip"

    def _build_arms(self) -> list[tuple[Any, ...]]:
        keys = self.brief["keys"] or [*ARROWS, "Space"]
        arms: list[tuple[Any, ...]] = [("idle",)]
        arms.extend(("keys", (key,)) for key in keys)
        movement = [key for key in keys if key in ARROWS or key in WASD]
        for first in movement:
            for second in movement:
                if first >= second:
                    continue
                if {first, second} not in ({"ArrowLeft", "ArrowRight"},
                    {"ArrowUp", "ArrowDown"}, {"a", "d"}, {"w", "s"}):
                    arms.append(("keys", (first, second)))
        if "Space" in keys:
            arms.extend(("keys", (key, "Space")) for key in movement[:4])
        if self.brief["mouse"]:
            arms.extend(("click", (x / 8, y)) for x in range(1, 8)
                        for y in (0.2, 0.4, 0.6, 0.625, 0.8))
            if self.brief["fire"]:
                for x in (0.2, 0.5, 0.8):
                    for y in (0.25, 0.5, 0.75):
                        arms.append(("fire", (x, y)))
                        arms.extend(("firekey", (x, y, key)) for key in movement[:4])
        return arms

    @staticmethod
    def _point(info: Mapping[str, Any], fx: float, fy: float) -> tuple[int, int]:
        width, height = int(info.get("width", 1600)), int(info.get("height", 1000))
        return (min(width - 1, max(0, int(fx * width))),
                min(height - 1, max(0, int(fy * height))))

    def _choose(self) -> tuple[Any, ...]:
        total = sum(row[1] for row in self.stats.values()) + 1.0
        best, best_score = self.arms[0], float("-inf")
        for arm in self.arms:
            reward, count = self.stats.get(arm, (0.0, 0.0))
            score = (reward / count if count else 1.0) + 0.9 * math.sqrt(
                math.log(total + 1) / (count + 0.5)) + self.rng.random() * 0.02
            if score > best_score:
                best, best_score = arm, score
        return best

    def _action(self, info: Mapping[str, Any], arm: tuple[Any, ...]) -> dict[str, Any]:
        if arm[0] == "script":
            return {"action": "script_ref", "script_id": str(arm[1])}
        if arm[0] == "idle":
            return {"action": "wait", "duration": 0.2, "release_inputs": True}
        if arm[0] == "keys":
            return self._held_chunk(list(arm[1]))
        x, y = self._point(info, *arm[1][:2])
        if arm[0] == "click":
            return {"action": "click", "x": x, "y": y, "button": "left"}
        keys = [arm[1][2]] if arm[0] == "firekey" else []
        return self._held_chunk(keys, ["left"], x, y)

    @staticmethod
    def _held_chunk(keys: list[str], buttons: list[str] | None = None,
                    x: int = 0, y: int = 0) -> dict[str, Any]:
        """Represent a notebook-held state over GameScaling's six native slices."""
        held_buttons = list(buttons or [])
        steps = [{"keys": list(keys), "buttons": held_buttons, "wheel": 0,
                  "duration_ms": 33, **({"x": x, "y": y} if held_buttons else {})}
                 for _ in range(6)]
        return {"action": "gamescaling_chunk", "steps": steps,
            **({"mouse_endpoint": (x, y)} if held_buttons else {}),
            "release_at_end": False,
            "gamescaling_native": True}

    def _opener(self, info: Mapping[str, Any], gray: np.ndarray) -> dict[str, Any]:
        if self.brief["lifecycle_keys"]:
            key = self.brief["lifecycle_keys"][
                self.opener_index % len(self.brief["lifecycle_keys"])]
            self.opener_index += 1
            return {"action": "press_key", "key": key, "duration": 0.12}
        name = OPENERS[self.opener_index % len(OPENERS)]
        index = self.opener_index
        self.opener_index += 1
        if name == "click_center":
            x, y = self._point(info, 0.5, 0.5)
            return {"action": "click", "x": x, "y": y, "button": "left"}
        if name == "click_lower_center":
            x, y = self._point(info, 0.5, 0.625)
            return {"action": "click", "x": x, "y": y, "button": "left"}
        if name == "click_blobs":
            points = blobs(gray) or [(0.5, 0.6), (0.5, 0.4)]
            fx, fy = points[(index // len(OPENERS)) % len(points)]
            x, y = self._point(info, fx, fy)
            return {"action": "click", "x": x, "y": y, "button": "left"}
        if name == "Space+click":
            x, y = self._point(info, 0.5, 0.55)
            steps = [{"keys": ["Space"], "buttons": ["left"], "x": x, "y": y,
                      "wheel": 0, "duration_ms": 33} for _ in range(4)]
            steps.extend({"keys": [], "buttons": [], "x": x, "y": y,
                          "wheel": 0, "duration_ms": 33} for _ in range(2))
            return {"action": "gamescaling_chunk", "steps": steps,
                    "mouse_endpoint": (x, y), "release_at_end": False,
                    "gamescaling_native": True}
        if name == "any":
            name = self.rng.choice(self.brief["keys"] or ["Space", "Enter", "ArrowRight"])
        return {"action": "press_key", "key": name, "duration": 0.12}

    def step(self, observation, *, reward_eligible: bool = True) -> dict[str, Any]:
        info = observation.info
        if observation.elapsed_s < self.last_elapsed or (
                observation.elapsed_s == self.last_elapsed and not observation.last_action):
            self.reset_game(info)
        self.last_elapsed = observation.elapsed_s
        dropped = (observation.last_action or {}).get("dropped", [])
        if any(item.get("code") in ("reload", "relaunch") for item in dropped) and self.restarts < 3:
            self.restarts += 1
            self.static_run, self.opener_index = 0, 0
        self.t += 1
        gray = _gray(observation.image)
        difference = (0.0 if self.previous is None else
                      float(np.abs(gray - self.previous).mean()))
        self.change_fraction = (0.0 if self.previous is None else
            float((np.abs(gray - self.previous) > 12.0).mean()))
        self.previous = gray
        self.diff = difference
        self.recent_diffs.append(difference)
        signature = (gray[::10, ::10] // 32).astype(np.uint8).tobytes()
        novel = signature not in self.seen
        if len(self.seen) < 4000:
            self.seen.add(signature)
        # Small moving backgrounds can keep mean pixel difference above the old
        # near-zero threshold on an unchanged lifecycle screen. Treat sparse
        # pixel changes as environmental animation so opener recovery continues.
        if self.t <= 2 or self.change_fraction < 0.02:
            self.static_run += 1
        else:
            self.static_run = 0
        if self.t == 1 or self.static_run >= 3:
            if reward_eligible:
                self._credit(-0.3 if self.arm is not None and self.static_run >= 3 else 0.0)
            self.arm = None
            if self.t == 1 or (self.static_run >= 3 and self.static_run % 3 == 0):
                self.last_kind = "opener"
                return self._opener(info, gray)
            self.last_kind = "skip"
            return {"action": "skip"}
        reward = min(difference / 6.0, 1.0) + (0.35 if novel else 0.0)
        if reward_eligible:
            self._credit(reward)
        self.arm_age += 1
        if self.arm is None or self.arm_age >= 4 or self.rng.random() < 0.08:
            self.arm = self._choose()
            self.arm_age = 0
            self.last_kind = "arm"
            return self._action(info, self.arm)
        self.last_kind = "skip"
        return {"action": "skip"}

    def _credit(self, reward: float) -> None:
        if self.arm is None:
            return
        row = self.stats.setdefault(self.arm, [0.0, 0.0])
        row[0] = row[0] * 0.92 + reward
        row[1] = row[1] * 0.92 + 1.0


class StarterReasoningMemory:
    """Bounded, episode-local reasoning context shared with later model requests."""

    MAX_ENTRIES = 5
    MAX_TOKENS = 512
    _HEADER = "Previous reasoning:\n"

    def __init__(self, *, tokenizer: Any | None = None, model: str = "gamescaling"):
        self.entries: list[tuple[float, str]] = []
        self.tokenizer = tokenizer if tokenizer is not None else self._load_tokenizer(model)
        self._last_reasoning: str | None = None

    @staticmethod
    def _load_tokenizer(model: str):
        override = os.environ.get("GCASTARTER_TOKENIZER")
        if override:
            candidate = Path(override).expanduser()
            if candidate.is_dir():
                candidate = candidate / "tokenizer.json"
            if not candidate.is_file():
                raise RuntimeError(f"GCASTARTER_TOKENIZER does not point to a tokenizer.json: {candidate}")
            from tokenizers import Tokenizer
            return Tokenizer.from_file(str(candidate))

        if str(model).lower() in {"gpt-6-luna", "codex", "codex_app_server"}:
            import tiktoken
            return tiktoken.get_encoding("o200k_base")

        model_id = ("Qwen/Qwen3.5-0.8B" if str(model).lower() == "gamescaling"
                    else str(model))
        direct = Path(model_id).expanduser()
        candidates = [direct / "tokenizer.json"] if direct.is_dir() else []
        cache_roots = []
        for env_name in ("HF_HUB_CACHE", "HUGGINGFACE_HUB_CACHE"):
            if os.environ.get(env_name):
                cache_roots.append(Path(os.environ[env_name]).expanduser())
        cache_roots.append(Path.home() / ".cache" / "huggingface" / "hub")
        repo_dirname = "models--" + model_id.replace("/", "--")
        for cache_root in dict.fromkeys(cache_roots):
            repo_dir = cache_root / repo_dirname
            ref = repo_dir / "refs" / "main"
            if ref.is_file():
                candidates.append(repo_dir / "snapshots" / ref.read_text().strip() / "tokenizer.json")
            candidates.extend(sorted((repo_dir / "snapshots").glob("*/tokenizer.json"), reverse=True))
        path = next((candidate for candidate in candidates if candidate.is_file()), None)
        if path is None:
            raise RuntimeError(
                f"No local tokenizer found for GCA Starter model {model_id!r}; "
                "set GCASTARTER_TOKENIZER to its tokenizer.json path")
        from tokenizers import Tokenizer
        return Tokenizer.from_file(str(path))

    def _encode(self, text: str) -> list[int]:
        encode = self.tokenizer.encode
        try:
            encoded = encode(text, add_special_tokens=False)
        except TypeError:
            encoded = encode(text)
        return list(encoded.ids if hasattr(encoded, "ids") else encoded)

    def _decode(self, token_ids: list[int]) -> str:
        try:
            return self.tokenizer.decode(token_ids, skip_special_tokens=True)
        except TypeError:
            return self.tokenizer.decode(token_ids)

    def _token_count(self, text: str) -> int:
        return len(self._encode(text))

    def clear(self) -> None:
        self.entries.clear()
        self._last_reasoning = None

    @classmethod
    def _render_entries(cls, entries: list[tuple[float, str]]) -> str:
        if not entries:
            return ""
        rows = [f"[{elapsed:.2f}s] {text}" for elapsed, text in entries]
        return cls._HEADER + "\n".join(rows)

    def render(self) -> str:
        return self._render_entries(self.entries)

    def add(self, elapsed_s: float, reasoning: str | None) -> bool:
        text = str(reasoning or "").strip()
        if not text or self._last_reasoning == text:
            return False
        self._last_reasoning = text
        self.entries.append((float(elapsed_s), text))
        while len(self.entries) > self.MAX_ENTRIES:
            self.entries.pop(0)
        while self.entries and self._token_count(self.render()) > self.MAX_TOKENS:
            if len(self.entries) > 1:
                self.entries.pop(0)
                continue
            elapsed, text = self.entries[0]
            token_ids = self._encode(text)
            low, high = 0, len(token_ids)
            while low < high:
                middle = (low + high + 1) // 2
                clipped = self._decode(token_ids[:middle]).rstrip()
                candidate = self._render_entries([(elapsed, clipped)])
                if self._token_count(candidate) <= self.MAX_TOKENS:
                    low = middle
                else:
                    high = middle - 1
            clipped = self._decode(token_ids[:low]).rstrip()
            if clipped and self._token_count(self._render_entries([(elapsed, clipped)])) <= self.MAX_TOKENS:
                self.entries[0] = (elapsed, clipped)
            else:
                self.entries.clear()
        return bool(self.entries)


class GcaStarterPolicy:
    """Notebook-style CPU actions with fresh asynchronous model overrides."""

    cpu_lifecycle_enabled = False

    def __init__(self, config: Mapping[str, Any] | None = None):
        config = dict(config or {})
        self.backend = str(config.get("gcastarter_backend", "gamescaling"))
        self.cpu_only = self.backend == "cpu"
        self.script_v2 = str(config.get("gcastarter_architecture", "v1")) == "script_v2"
        self.strategic_prompt_variant = str(
            config.get("gcastarter_strategic_prompt_variant", "v1")).lower()
        if self.strategic_prompt_variant not in {"v1", "v2"}:
            raise ValueError("GCA Starter strategic prompt variant must be v1 or v2")
        if self.script_v2 and self.backend not in {"codex_app_server", "gamescaling", "cpu"}:
            raise ValueError("GCA Starter V2 supports Codex app-server or OpenAI-compatible strategic inference")
        self._strategic_interval_s = float(config.get(
            "gcastarter_llm_frequency_s", STRATEGIC_INTERVAL_S))
        if not np.isfinite(self._strategic_interval_s) or self._strategic_interval_s <= 0:
            raise ValueError("GCA Starter LLM frequency must be a positive number of seconds")
        self._strategic_initial_wait_s = float(config.get(
            "gcastarter_initial_wait_s", STRATEGIC_INTERVAL_S))
        if not np.isfinite(self._strategic_initial_wait_s) or self._strategic_initial_wait_s < 0:
            raise ValueError("GCA Starter initial LLM wait must be a non-negative number of seconds")
        self._strategic_max_scripts = int(config.get("gcastarter_max_scripts", 30))
        self._strategic_max_words = int(config.get("gcastarter_max_words", 50))
        self._strategic_screenshot_frequency_s = float(config.get(
            "gcastarter_screenshot_frequency_s", STRATEGIC_SCREENSHOT_INTERVAL_S))
        if self._strategic_max_scripts < 0 or self._strategic_max_words < 0:
            raise ValueError("GCA Starter strategic output limits must be non-negative")
        if (not np.isfinite(self._strategic_screenshot_frequency_s) or
                self._strategic_screenshot_frequency_s <= 0):
            raise ValueError("GCA Starter screenshot frequency must be a positive number of seconds")
        self.strategic_model_id = ("cpu-only" if self.cpu_only else str(
            config.get("gamescaling_model") or
            ("gpt-6-luna" if self.backend == "codex_app_server" else "gamescaling")))
        if self.cpu_only:
            self.client = None
        elif self.backend == "codex_app_server":
            from agents.codex_app_server import CodexAppServerClient
            self.client = CodexAppServerClient(model="gpt-6-luna",
                effort=str(config.get("gcastarter_codex_effort", "medium")),
                timeout_s=float(config.get("gcastarter_codex_timeout_s", 120.0)))
        else:
            self.client = GameScalingProposalClient(
            base_url=str(config.get("gamescaling_api_url") or config.get("model_endpoint") or
                __import__("os").environ.get("GAMESCALING_API_URL") or
                __import__("os").environ.get("MODEL_API_URL") or
                __import__("os").environ.get("MODEL_BASE_URL") or "http://127.0.0.1:8000/v1"),
            model=str(config.get("gamescaling_model") or "gamescaling"),
            api_key=config.get("gamescaling_api_key") or
                __import__("os").environ.get("GAMESCALING_API_KEY") or
                __import__("os").environ.get("MODEL_API_KEY"),
            max_tokens=int(config.get("gamescaling_max_tokens", 512)),
            timeout_s=float(config.get("gamescaling_timeout_s", 30.0)),
            history_len=int(config.get("gamescaling_history_len", 5)),
            reasoning=bool(config.get("gamescaling_reasoning", True)),
            json_action_prompt_variant=config.get("gcastarter_json_action_prompt_variant"),
            reasoning_effort=config.get("gamescaling_reasoning_effort"))
        self.controller_id = self.backend
        self.explorer = NotebookExplorer(seed=int(config.get("gcastarter_explorer_seed", 7)))
        self._task: asyncio.Task | None = None
        self._proposal: tuple[Any, float, str | None] | None = None
        self._request_generation = 0
        self._mute_until = -1.0
        self._context = None
        self._allowed_keys: set[str] = set()
        self._allow_mouse = True
        self._viewport = (1280, 720)
        self._last_trace: dict[str, Any] = {}
        self._metrics: dict[str, Any] = {}
        self._trace_writer = None
        self.debug_dump_enabled = bool(config.get("gcastarter_debug", False))
        self.debug_dump_writer = None
        tokenizer_model = ("gpt-6-luna" if self.cpu_only or self.script_v2 or
                           self.backend == "codex_app_server"
                           else self.client.model)
        self.reasoning_memory = StarterReasoningMemory(model=tokenizer_model)
        self.use_agent57 = bool(config.get("use_agent57", False)) and not self.cpu_only
        self.adaptive_strategy = None
        self._adaptive_pending_action = None
        self._last_action_source: str | None = None
        self._script_library: ScriptLibrary | None = None
        self._script_queue = ScriptPriorityQueue()
        self._lifecycle_scripts: dict[str, list[str]] = {"start": [], "restart": []}
        self._lifecycle_script_ids: set[str] = set()
        self._title_matcher: VisualTitleMatcher | None = None
        self._gameplay_confirmed = False
        self._last_successful_restart_script_id: str | None = None
        self._lifecycle_recovery: dict[str, Any] | None = None
        self._lifecycle_attempted_by_kind: dict[str, set[str]] = {"start": set(), "restart": set()}
        self._lifecycle_blocked_until_non_title = False
        self._lifecycle_retry_cooldown_s = max(0.1, float(
            config.get("gcastarter_lifecycle_retry_cooldown_s", 2.0)))
        self._lifecycle_retry_after = 0.0
        self._lifecycle_recovery_timeout_s = max(0.1, float(
            config.get("gcastarter_lifecycle_recovery_timeout_s", 10.0)))
        self._lifecycle_recommendations: dict[str, list[str]] = {
            "start": [], "restart": []}
        self._lifecycle_last_gray: np.ndarray | None = None
        self._strategic_task: asyncio.Task | None = None
        self._strategic_completed: tuple[Any, ...] | None = None
        self._strategic_request_id: str | None = None
        self._strategic_request_started_at: float | None = None
        self._next_strategic_at = float(getattr(
            self, "_strategic_initial_wait_s", STRATEGIC_INTERVAL_S))
        self._strategic_screenshots: deque[tuple[float, str, Path]] = deque(maxlen=32)
        self._strategic_history: deque[dict[str, Any]] = deque(maxlen=200)
        self._previous_recommended_script_ids: list[str] = []
        self._newly_registered_script_ids: list[str] = []
        self._previous_script: dict[str, Any] | None = None
        self._active_script: dict[str, Any] | None = None
        self._active_script_step = 0
        self._active_script_source = "gcastarter_cpu_script"
        self._active_script_request_id: str | None = None
        self._active_script_execution_id: str | None = None
        self._queued_batch_request_id: str | None = None
        self._script_origin_request_ids: dict[str, str] = {}
        if self.use_agent57:
            score_endpoint = str(config.get("gamescaling_api_url") or
                config.get("model_endpoint") or os.environ.get("GAMESCALING_API_URL") or
                os.environ.get("MODEL_API_URL") or os.environ.get("MODEL_BASE_URL") or
                "http://127.0.0.1:8000/v1")
            score_model = config.get("gcastarter_score_model")
            if not score_model:
                score_model = ("gamescaling" if self.backend == "codex_app_server" else
                    config.get("gamescaling_model") or "gamescaling")
            score_reader = VisibleScoreReader(endpoint=score_endpoint,
                model=str(score_model),
                api_key=config.get("gamescaling_api_key") or
                    os.environ.get("GAMESCALING_API_KEY") or os.environ.get("MODEL_API_KEY"),
                timeout_s=float(config.get("gcastarter_score_timeout_s", 8.0)),
                prompt_variant=str(config.get("gcastarter_score_prompt_variant", "B")))
            self.adaptive_strategy = AdaptiveStrategyController(score_reader=score_reader,
                seed=int(config.get("gcastarter_explorer_seed", 7)),
                selection_window_s=config.get("gcastarter_agent57_window_s"),
                reward_history_s=config.get("gcastarter_agent57_reward_history_s"),
                score_interval_s=config.get("gcastarter_agent57_score_interval_s"))

    @property
    def trace_writer(self):
        return self._trace_writer

    @trace_writer.setter
    def trace_writer(self, writer):
        self._trace_writer = writer
        if self.client is not None:
            self.client.trace_writer = writer
        if getattr(self, "adaptive_strategy", None) is not None:
            self.adaptive_strategy.trace_writer = writer

    @property
    def metrics(self):
        result = dict(self.client.metrics) if self.client is not None else {"model_calls": 0}
        result.update(self._metrics)
        return result

    @property
    def last_trace(self):
        client_trace = dict(self.client.last_trace or {}) if self.client is not None else {}
        return {**client_trace, **self._last_trace}

    async def activate(self, context) -> None:
        debugging = getattr(self, "debug_dump_writer", None) is not None
        pending = self._invalidate_episode_requests()
        if pending is not None and debugging:
            await asyncio.gather(pending, return_exceptions=True)
        if getattr(self, "adaptive_strategy", None) is not None:
            self.adaptive_strategy.reset(0.0)
        self.reasoning_memory.clear()
        self._mute_until = -1.0
        self._last_action_source = None
        if self.client is not None and hasattr(self.client, "reasoning_memory"):
            self.client.reasoning_memory = ""
        self._context = context
        game = getattr(context, "game", None)
        game_name = str(getattr(game, "game_name", None) or getattr(game, "game_id", None) or
                        getattr(game, "title", None) or "the game")
        game_rules = str(getattr(game, "game_rules", None) or
                         getattr(game, "description", "") or "")
        if getattr(self, "adaptive_strategy", None) is not None:
            score_reader = getattr(self.adaptive_strategy, "score_reader", None)
            if score_reader is not None:
                score_reader.set_game_context(game_name, game_rules)
        if getattr(self, "debug_dump_enabled", False):
            from agents._gcastarter.debug_dump import AsyncDebugDumpWriter
            if self.debug_dump_writer is not None:
                self.debug_dump_writer.close()
            root = Path(os.environ.get("GCA_GGA_TRACE_ROOT", "."))
            run_id = os.environ.get("GCA_GGA_RUN_ID", "episode")
            game = getattr(context, "game", None)
            game_id = str(getattr(game, "game_id", None) or
                          getattr(game, "game_name", None) or "game")
            episode_id = str(getattr(context, "episode_id", None) or f"{run_id}:{game_id}")
            self.debug_dump_writer = AsyncDebugDumpWriter(
                root / "gcastarter_debug" / f"{run_id}_{game_id}", episode_id=episode_id)
            if self.client is not None:
                self.client.debug_writer = self.debug_dump_writer
            if getattr(self, "adaptive_strategy", None) is not None:
                self.adaptive_strategy.debug_writer = self.debug_dump_writer
                self.adaptive_strategy.score_reader.debug_writer = self.debug_dump_writer
            if getattr(self, "_trace_writer", None) is not None and not getattr(self, "script_v2", False):
                self._trace_writer.emit("gcastarter.debug_evidence", {
                    "state": "started", "episode_id": episode_id}, critical=False)
            if self.backend == "codex_app_server" and self.client is not None:
                self.client.backend.debug_writer = self.debug_dump_writer
        elif getattr(self, "adaptive_strategy", None) is not None:
            self.adaptive_strategy.debug_writer = None
            score_reader = getattr(self.adaptive_strategy, "score_reader", None)
            if score_reader is not None:
                score_reader.debug_writer = None
        if self.client is not None:
            if getattr(self, "script_v2", False):
                await self.client.activate(context, system_prompt=self._strategic_system_prompt())
            else:
                await self.client.activate(context)
        game = getattr(context, "game", None)
        player_context = getattr(getattr(game, "player", None), "context", None)
        explorer_info = {"controls": str(getattr(player_context, "control_notes", "") or ""),
            "description": str(getattr(game, "game_rules", None) or
                                getattr(game, "description", "") or ""),
            "width": int(getattr(game, "width", 1280) or 1280),
            "height": int(getattr(game, "height", 720) or 720)}
        self.explorer.reset_game(explorer_info)
        player = getattr(getattr(context.game, "player", None), "controls", None)
        self._allowed_keys = {str(key) for key in (
            *(getattr(player, "allowed_keys", ()) or ()),
            *(getattr(player, "lifecycle_keys", ()) or ()),
        )}
        self._allow_mouse = bool(getattr(player, "allow_clicks", True))
        self._proposal = None
        self._task = None
        self._adaptive_pending_action = None
        self._script_queue = ScriptPriorityQueue()
        self._lifecycle_scripts = {"start": [], "restart": []}
        self._lifecycle_script_ids = set()
        self._title_matcher = None
        self._gameplay_confirmed = False
        self._last_successful_restart_script_id = None
        self._lifecycle_recovery = None
        self._lifecycle_attempted_by_kind = {"start": set(), "restart": set()}
        self._lifecycle_blocked_until_non_title = False
        self._lifecycle_retry_after = 0.0
        self._lifecycle_recommendations = {"start": [], "restart": []}
        self._lifecycle_last_gray = None
        self._strategic_task = None
        self._strategic_completed = None
        self._next_strategic_at = float(getattr(
            self, "_strategic_initial_wait_s", STRATEGIC_INTERVAL_S))
        self._strategic_screenshots = deque(maxlen=32)
        self._strategic_capture_counter = 0
        self._strategic_history = deque(maxlen=200)
        self._previous_recommended_script_ids = []
        self._newly_registered_script_ids = []
        self._previous_script = None
        self._active_script = None
        self._active_script_step = 0
        self._active_script_source = "gcastarter_cpu_script"
        self._active_script_request_id = None
        self._active_script_execution_id = None
        self._queued_batch_request_id = None
        self._script_origin_request_ids = {}
        self._active_step_remaining_ms = 0
        self._strategic_submission: dict[str, Any] | None = None
        self._strategic_context_generation = 0
        self._gameplay_title_invalidated = False
        self._strategic_scene_id = None
        self._previous_script = None
        if getattr(self, "script_v2", False):
            controls = getattr(getattr(context.game, "player", None), "controls", None)
            allowed = set(self._allowed_keys)
            allowed.update(str(key) for key in (getattr(controls, "lifecycle_keys", ()) or ()))
            self._script_library = ScriptLibrary(allowed_keys=allowed,
                allow_mouse=self._allow_mouse)
            self._load_standard_script_library()
            old_arms = list(self.explorer.arms)
            script_arms = []
            for arm in old_arms:
                try:
                    script = self._script_library.register_cpu_script(cpu_arm_to_script(arm))
                except ValueError:
                    continue
                script_arms.append(("script", script["script_id"]))
            declared_start = list(getattr(controls, "start_keys", ()) or
                                  self.explorer.brief.get("start_keys", ()))
            declared_restart = list(getattr(controls, "restart_keys", ()) or
                                    self.explorer.brief.get("restart_keys", ()))
            instructions = " ".join((str(getattr(player_context, "control_notes", "") or ""),
                str(getattr(game, "game_rules", None) or getattr(game, "description", "") or "")))
            any_key_starts = bool(re.search(
                r"\bany\s+(?:keyboard\s+)?key\b.{0,40}\b(start|begin|play)\b|"
                r"\b(start|begin|play)\b.{0,40}\bany\s+(?:keyboard\s+)?key\b",
                instructions, flags=re.IGNORECASE))
            self._register_v2_lifecycle_scripts(allowed, declared_start,
                                                 declared_restart,
                                                 any_key_starts=any_key_starts)
            standard_gameplay = [("script", script_id)
                for script_id in self._script_library.scripts
                if script_id not in self._lifecycle_script_ids]
            self.explorer.arms = self._v2_exploration_arms(list(dict.fromkeys(
                [*script_arms, *standard_gameplay])))
            self._v2_script_arms = set(self.explorer.arms)
            self.explorer.last_elapsed = -1.0
            if getattr(self, "_strategic_temp", None) is not None:
                self._strategic_temp.cleanup()
            self._strategic_temp = tempfile.TemporaryDirectory(prefix="gcastarter-v2-")
        else:
            self._script_library = None

    async def finish_episode(self) -> None:
        debugging = getattr(self, "debug_dump_writer", None) is not None
        pending = self._invalidate_episode_requests()
        if pending is not None and debugging:
            await asyncio.gather(pending, return_exceptions=True)
        self._proposal = None
        if getattr(self, "adaptive_strategy", None) is not None:
            await self.adaptive_strategy.close()
        if getattr(self, "debug_dump_writer", None) is not None:
            writer, self.debug_dump_writer = self.debug_dump_writer, None
            try:
                writer.close()
            except Exception as exc:
                if getattr(self, "_trace_writer", None) is not None and not getattr(self, "script_v2", False):
                    self._trace_writer.emit("gcastarter.debug_evidence", {
                        "state": "failed", "error": f"{type(exc).__name__}: {exc}"[:240]},
                        critical=True)
                raise
            if getattr(self, "_trace_writer", None) is not None and not getattr(self, "script_v2", False):
                self._trace_writer.emit("gcastarter.debug_evidence", {
                    "state": "completed", **writer.summary}, critical=False)
            if self.client is not None:
                self.client.debug_writer = None
            if getattr(self, "adaptive_strategy", None) is not None:
                self.adaptive_strategy.debug_writer = None
                score_reader = getattr(self.adaptive_strategy, "score_reader", None)
                if score_reader is not None:
                    score_reader.debug_writer = None

    def _invalidate_episode_requests(self) -> asyncio.Task | None:
        self._request_generation += 1
        if self.client is not None:
            self.client.invalidate_pending()
        task, self._task = self._task, None
        if task is not None and not task.done():
            task.cancel()
        strategic, self._strategic_task = getattr(self, "_strategic_task", None), None
        if strategic is not None and not strategic.done():
            strategic.cancel()
        self._strategic_completed = None
        self._strategic_submission = None
        return task

    async def close(self) -> None:
        await self.finish_episode()
        if self.client is not None:
            await self.client.close()

    def _ground_model_action(self, action: Mapping[str, Any]) -> bool:
        if getattr(self, "backend", "gamescaling") == "codex_app_server":
            from harnesses.actions import ActionContractError, validate_competition_actions
            try:
                validate_competition_actions([action], allowed_keys=self._allowed_keys,
                    allow_clicks=self._allow_mouse, viewport=self._viewport, max_actions=1)
                return True
            except (ActionContractError, TypeError, ValueError):
                return False
        if action.get("action") != "gamescaling_chunk":
            return False
        steps = action.get("steps")
        if not isinstance(steps, list) or len(steps) != 6:
            return False
        for step in steps:
            if not isinstance(step, Mapping):
                return False
            keys = {str(key) for key in step.get("keys", ()) or ()}
            if self._allowed_keys and not keys <= self._allowed_keys:
                return False
            if step.get("buttons") and not self._allow_mouse:
                return False
            if step.get("wheel") and not self._allow_mouse:
                return False
        return True

    def _request_finished(self, task: asyncio.Task, observation, generation: int) -> None:
        if self._task is not task or generation != self._request_generation:
            return
        self._task = None
        try:
            result = task.result()
            decision = getattr(result, "decision", result)
            plan = getattr(decision, "plan", None)
            candidates = list(getattr(plan, "actions", ()) or ())
            provider = getattr(decision, "provider_metadata", None)
            if self.backend == "codex_app_server":
                response_valid = (len(candidates) <= 1 and
                    (not candidates or self._ground_model_action(candidates[0])))
            else:
                response_valid = (isinstance(provider, Mapping) and
                    provider.get("gamescaling_parsed") is True and len(candidates) <= 1 and
                    (not candidates or self._ground_model_action(candidates[0])))
            if response_valid and isinstance(self.reasoning_memory, StarterReasoningMemory):
                self.reasoning_memory.add(observation.t, getattr(decision, "thinking", None))
            self._proposal = (result, float(observation.t), observation.episode_id)
        except asyncio.CancelledError:
            pass
        except Exception as exc:
            self._metrics["gcastarter_inference_errors"] = int(
                self._metrics.get("gcastarter_inference_errors", 0)) + 1
            self._last_trace = {"gcastarter_inference_error": f"{type(exc).__name__}: {exc}"[:240]}

    def _submit(self, observation) -> None:
        if getattr(self, "cpu_only", False) or self.client is None:
            return
        if self._task is None:
            generation = self._request_generation
            memory = self.reasoning_memory.render()
            self._task = asyncio.create_task(self.client.decide(
                observation, reasoning_memory=memory))
            self._task.add_done_callback(lambda task: self._request_finished(
                task, observation, generation))

    @staticmethod
    def _proposal_fresh(meta: tuple[Any, float, str | None], observation) -> bool:
        _proposal, source_elapsed, episode_id = meta
        age = float(observation.t) - source_elapsed
        return bool(0.0 <= age <= 4.0 and episode_id == observation.episode_id)

    @staticmethod
    def _cpu_action(action: Mapping[str, Any]) -> dict[str, Any]:
        return dict(action)

    def _previous_cpu_action_confirmed(self, observation) -> bool:
        """Whether the preceding visual interval followed an executed explorer action."""
        if getattr(self, "_last_action_source", None) not in {
                "gcastarter_cpu", "gcastarter_opener",
                "gcastarter_repetition_cpu_fallback", "gcastarter_cpu_script",
                "gcastarter_opener_script", "gcastarter_strategic_script"}:
            return False
        result = getattr(observation, "previous_result", None)
        return self._action_succeeded(observation)

    def _reset_v2_explorer(self, info: Mapping[str, Any], elapsed_s: float) -> None:
        self.explorer.reset_game(info)
        arms = []
        for cpu_arm in list(self.explorer.arms):
            try:
                script = self._script_library.register_cpu_script(cpu_arm_to_script(cpu_arm))
            except ValueError:
                continue
            arms.append(("script", script["script_id"]))
        standard_gameplay = [("script", script_id)
            for script_id in (self._script_library.scripts if self._script_library else ())
            if script_id not in getattr(self, "_lifecycle_script_ids", set())]
        self.explorer.arms = self._v2_exploration_arms(list(dict.fromkeys(
            [*arms, *standard_gameplay])))
        # NotebookExplorer normally resets once on its first screenshot.
        # V2 has already rebuilt the script arms from that screenshot's controls.
        self.explorer.last_elapsed = float(elapsed_s) - 0.001

    def _register_v2_lifecycle_scripts(self, allowed: set[str],
                                      start_keys: list[str],
                                      restart_keys: list[str], *,
                                      any_key_starts: bool = False) -> None:
        """Build an isolated, control-grounded set of lifecycle scripts."""
        self._lifecycle_scripts = getattr(self, "_lifecycle_scripts", {
            "start": [], "restart": []})
        self._lifecycle_script_ids = set(getattr(self, "_lifecycle_script_ids", set()))
        if self._script_library is None:
            return

        # Existing documented lifecycle inputs lead. Common controls remain
        # fallbacks only when the public control set supports them.
        start_fallbacks = ([key for key in sorted(allowed)
                            if key not in {"Space", "Enter"}]
                           if any_key_starts else [])
        start_order = list(dict.fromkeys([*start_keys, "Space", "Enter", *start_fallbacks]))
        restart_order = list(dict.fromkeys([*restart_keys, "r", "Space", "Enter"]))
        key_names = {"Space": "space", "Enter": "enter", "r": "r"}

        for role, keys in (("start", start_order), ("restart", restart_order)):
            for key in keys:
                if key not in allowed:
                    continue
                token = key_names.get(key, re.sub(r"[^A-Za-z0-9]+", "-", key).strip("-").lower())
                script_id = f"{role}-{token}"
                script = {"script_id": script_id, "steps": [{
                    "keys": [key], "mouse_buttons": [], "mouse_position": None,
                    "wheel": 0, "duration_ms": 100}]}
                self._script_library.register_cpu_script(script)
                self._lifecycle_scripts[role].append(script_id)
                self._lifecycle_script_ids.add(script_id)

        if self._allow_mouse:
            for role in ("start", "restart"):
                for suffix, point in (("click-center", [0.5, 0.5]),
                                      ("click-lower-center", [0.5, 0.625])):
                    script_id = f"{role}-{suffix}"
                    self._script_library.register_cpu_script({"script_id": script_id,
                        "steps": [{"keys": [], "mouse_buttons": ["left"],
                            "mouse_position": point, "wheel": 0, "duration_ms": 50}]})
                    self._lifecycle_scripts[role].append(script_id)
                    self._lifecycle_script_ids.add(script_id)

        # Keep explicitly documented controls and common keys first, while
        # retaining every compatible standard JSON lifecycle candidate.
        for role, ordered_keys in (("start", start_order), ("restart", restart_order)):
            tokens = [key_names.get(key, re.sub(r"[^A-Za-z0-9]+", "-", key).strip("-").lower())
                      for key in ordered_keys]
            preferred = [f"{role}-{token}" for token in tokens]
            existing = self._lifecycle_scripts[role]
            self._lifecycle_scripts[role] = list(dict.fromkeys([
                *(script_id for script_id in preferred if script_id in self._script_library.scripts),
                *existing]))

    def _load_standard_script_library(self) -> None:
        """Load all control-compatible standard scripts from the shared JSON library."""
        if self._script_library is None:
            return
        path = Path(__file__).parent / "_gcastarter" / "script_library.json"
        entries = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(entries, list):
            raise ValueError(f"standard GCA Starter script library must be an array: {path}")
        for entry in entries:
            try:
                script = self._script_library.register_cpu_script(entry)
            except (TypeError, ValueError):
                continue
            role = script["script_id"].split("-", 1)[0]
            if role in {"start", "restart"}:
                self._lifecycle_scripts[role].append(script["script_id"])
                self._lifecycle_script_ids.add(script["script_id"])

    def _v2_exploration_arms(self, arms: list[tuple[Any, ...]]) -> list[tuple[Any, ...]]:
        """Exclude lifecycle-only scripts from adaptive gameplay exploration."""
        lifecycle_ids = set(getattr(self, "_lifecycle_script_ids", set()))
        return [arm for arm in arms if not (
            isinstance(arm, tuple) and len(arm) > 1 and arm[0] == "script" and
            str(arm[1]) in lifecycle_ids)]

    @staticmethod
    def _lifecycle_release_chunk() -> dict[str, Any]:
        return {"action": "gamescaling_chunk", "steps": [
            {"keys": [], "buttons": [], "wheel": 0, "duration_ms": 33}
            for _ in range(6)], "release_at_end": False, "gamescaling_native": True}

    def _suspend_active_script(self) -> dict[str, Any] | None:
        if self._active_script is None or self._active_script_source == "gcastarter_lifecycle_script":
            return None
        return {"script": self._active_script, "step": self._active_script_step,
            "remaining_ms": self._active_step_remaining_ms,
            "source": self._active_script_source,
            "request_id": self._active_script_request_id}

    def _restore_suspended_script(self, recovery: Mapping[str, Any]) -> None:
        suspended = recovery.get("suspended_script")
        self._active_script = suspended.get("script") if isinstance(suspended, Mapping) else None
        self._active_script_step = int(suspended.get("step", 0)) if isinstance(suspended, Mapping) else 0
        self._active_step_remaining_ms = int(suspended.get("remaining_ms", 0)) if isinstance(suspended, Mapping) else 0
        self._active_script_source = str(suspended.get("source", "gcastarter_cpu_script")) if isinstance(suspended, Mapping) else "gcastarter_cpu_script"
        self._active_script_request_id = suspended.get("request_id") if isinstance(suspended, Mapping) else None

    def _invalidate_stale_gameplay_recommendations(self) -> None:
        self._strategic_context_generation = int(
            getattr(self, "_strategic_context_generation", 0)) + 1
        queue = getattr(self, "_script_queue", None)
        if queue is not None:
            queue.replace([])
        self._previous_recommended_script_ids = []
        self._previous_strategic_findings = expire_position_specific_findings(
            getattr(self, "_previous_strategic_findings", ""),
            int(getattr(self, "_strategic_max_words", 50)))

    def _lifecycle_decision(self, observation, gray: np.ndarray,
                            previous: Mapping[str, Any] | None,
                            previous_succeeded: bool) -> tuple[bool, dict[str, Any] | None]:
        """Preempt gameplay while the remembered title screen is active."""
        if self._title_matcher is None:
            # The first official-runtime screenshot is the episode's initial
            # title/start screen. It is retained as the visual restart target.
            self._title_matcher = VisualTitleMatcher(gray)
        title_match = self._title_matcher.matches(gray)
        now = float(observation.t)
        recovery = getattr(self, "_lifecycle_recovery", None)
        attempted_by_kind = getattr(self, "_lifecycle_attempted_by_kind", None)
        if not isinstance(attempted_by_kind, dict):
            attempted_by_kind = {"start": set(), "restart": set()}
            self._lifecycle_attempted_by_kind = attempted_by_kind
        if recovery is not None:
            attempted_by_kind.setdefault(str(recovery.get("kind", "start")), set()).update(
                str(item) for item in recovery.get("attempted", ()) if item)

        if not title_match:
            self._lifecycle_blocked_until_non_title = False
            self._lifecycle_retry_after = 0.0
            self._gameplay_title_invalidated = False
            if recovery is not None:
                recovery["away_observations"] = int(recovery.get("away_observations", 0)) + 1
        elif recovery is not None:
            recovery["away_observations"] = 0
            recovery["action_correlated_change"] = False

        if (title_match and getattr(self, "_gameplay_confirmed", False) and
                not getattr(self, "_gameplay_title_invalidated", False)):
            # A recognized return to the title/restart context invalidates queued
            # gameplay recommendations and any in-flight response from the old scene.
            self._gameplay_title_invalidated = True
            self._invalidate_stale_gameplay_recommendations()

        if self._lifecycle_blocked_until_non_title and title_match:
            if now < self._lifecycle_retry_after:
                return False, None
            self._lifecycle_blocked_until_non_title = False
            self._lifecycle_retry_after = 0.0

        if recovery is not None and now - float(recovery.get(
                "recovery_started_at", recovery["cycle_started_at"])) >= self._lifecycle_recovery_timeout_s:
            attempted = attempted_by_kind.setdefault(str(recovery.get("kind", "start")), set())
            attempted.update(str(item) for item in recovery.get("attempted", ()) if item)
            if recovery.get("candidate"):
                attempted.add(str(recovery["candidate"]))
            self._restore_suspended_script(recovery)
            self._lifecycle_recovery = None
            self._lifecycle_blocked_until_non_title = True
            self._lifecycle_retry_after = now + self._lifecycle_retry_cooldown_s
            return False, None

        if recovery is not None and previous is not None and previous.get("source") == "gcastarter_lifecycle_script":
            if previous_succeeded:
                recovery["confirmed_action_at"] = now

        if recovery is not None and not title_match:
            # GGA can return `skip` while an already-dispatched native
            # sequence continues. Correlate the title-screen transition with
            # the lifecycle command we issued; gameplay may be visually
            # static after the initial transition, so ongoing pixel changes
            # are not required.
            issued_at = recovery.get("last_action_issued_at")
            if issued_at is not None and 0.0 <= now - float(issued_at) <= 4.0:
                recovery["action_correlated_change"] = True
            if (recovery["away_observations"] >= 2 and
                    recovery["action_correlated_change"]):
                if recovery.get("kind") == "restart":
                    successful_id = (recovery.get("last_candidate") or
                                     recovery.get("candidate"))
                    if successful_id in self._script_library.scripts:
                        self._last_successful_restart_script_id = successful_id
                        lifecycle_scripts = getattr(self, "_lifecycle_scripts", None)
                        if isinstance(lifecycle_scripts, dict):
                            restart_ids = lifecycle_scripts.setdefault("restart", [])
                            if successful_id not in restart_ids:
                                restart_ids.append(successful_id)
                self._gameplay_confirmed = True
                self._lifecycle_attempted_by_kind = {"start": set(), "restart": set()}
                self._lifecycle_recovery = None
                self._active_script = None
                self._active_script_step = 0
                self._active_script_execution_id = None
                self._active_step_remaining_ms = 0
                self._restore_suspended_script(recovery)
                return False, None
            self._active_script = None
            self._active_script_step = 0
            self._active_script_execution_id = None
            self._active_step_remaining_ms = 0
            self.explorer.arm = None
            return True, self._lifecycle_release_chunk()

        if not title_match:
            if float(self.explorer.diff) >= 1.0:
                self._gameplay_confirmed = True
            return False, None

        kind = "restart" if self._gameplay_confirmed else "start"
        if recovery is None or recovery.get("kind") != kind:
            release_pending = (self._active_script is not None or
                (previous is not None and previous.get("source") !=
                 "gcastarter_lifecycle_script"))
            recovery = {"kind": kind,
                "attempted": list(attempted_by_kind.setdefault(kind, set())), "candidate": None,
                "cycle_started_at": now, "recovery_started_at": now,
                "release_pending": release_pending,
                "away_observations": 0, "active_change_observations": 0,
                "action_correlated_change": False, "confirmed_action_at": None,
                "suspended_script": self._suspend_active_script()}
            self._lifecycle_recovery = recovery
            self._active_script = None
            self._active_script_step = 0
            self._active_script_execution_id = None
            self._active_step_remaining_ms = 0
        self.explorer.arm = None

        # A previous lifecycle candidate only counts as attempted after its
        # script has completed or failed; long scripts continue across calls.
        if (previous is not None and previous.get("source") == "gcastarter_lifecycle_script" and
                self._active_script is None and previous.get("script_id") == recovery.get("candidate")):
            if recovery["candidate"] not in recovery["attempted"]:
                recovery["attempted"].append(recovery["candidate"])
            attempted_by_kind.setdefault(kind, set()).add(recovery["candidate"])
            recovery["candidate"] = None
            recovery["release_pending"] = True

        recommended = list(getattr(self, "_lifecycle_recommendations", {}).get(kind, ()))
        candidates = list(dict.fromkeys([
            *recommended, *getattr(self, "_lifecycle_scripts", {}).get(kind, ())]))
        successful_restart_id = getattr(self, "_last_successful_restart_script_id", None)
        if kind == "restart" and successful_restart_id in candidates:
            successful = successful_restart_id
            candidates = [successful, *(item for item in candidates if item != successful)]
        if self._active_script is not None and self._active_script_source == "gcastarter_lifecycle_script":
            selected_id = self._active_script["script_id"]
        else:
            selected_id = next((script_id for script_id in candidates
                                if script_id not in recovery["attempted"]), None)
            if selected_id is None:
                if now - float(recovery["cycle_started_at"]) < 2.0:
                    return True, self._lifecycle_release_chunk()
                recovery["cycle_started_at"] = now
                recovery["attempted"] = []
                attempted_by_kind[kind].clear()
                selected_id = next((item for item in recommended if item in candidates), None)
                selected_id = selected_id or next(iter(candidates), None)
            if selected_id is None or self._script_library is None:
                return True, self._lifecycle_release_chunk()
            self._active_script = self._script_library.scripts[selected_id]
            self._active_script_step = 0
            self._active_script_execution_id = uuid.uuid4().hex
            self._active_step_remaining_ms = int(self._active_script["steps"][0]["duration_ms"])
            self._active_script_source = "gcastarter_lifecycle_script"
            self._active_script_request_id = getattr(self, "_script_origin_request_ids", {}).get(selected_id)
            recovery["candidate"] = selected_id
            recovery["last_candidate"] = selected_id

        script_id = self._active_script["script_id"]
        step = self._active_script["steps"][self._active_script_step]
        final_chunk = (self._active_step_remaining_ms <= 198 and
                       self._active_script_step == len(self._active_script["steps"]) - 1)
        action, dispatched_ms = self._script_action_chunk(self._active_script,
            self._active_script_step, self._active_step_remaining_ms,
            final_chunk=final_chunk)
        if recovery.get("release_pending"):
            release = {"keys": [], "buttons": [], "wheel": 0, "duration_ms": 33}
            action["steps"] = [release, *action.get("steps", [])]
            recovery["release_pending"] = False
        self._previous_script = {"t": now, "script_id": script_id,
            "step_index": self._active_script_step, "dispatched_ms": dispatched_ms,
            "step": dict(step), "idle_step": not (step.get("keys") or
                step.get("mouse_buttons") or step.get("wheel") or
                step.get("mouse_position") is not None),
            "source": "gcastarter_lifecycle_script",
            "request_id": self._active_script_request_id,
            "script_execution_id": self._active_script_execution_id}
        recovery["last_action_issued_at"] = now
        return True, action

    async def decide(self, observation, **_kwargs):
        if getattr(self, "script_v2", False):
            return await self._decide_script_v2(observation)
        if getattr(self, "adaptive_strategy", None) is not None:
            return await self._decide_adaptive(observation)
        return await self._decide_standard(observation)

    def _strategic_system_prompt(self) -> str:
        profile = self._strategic_prompt_profile()
        return str(profile["system_prompt"]).format(
            max_scripts=int(getattr(self, "_strategic_max_scripts", 30)),
            max_words=int(getattr(self, "_strategic_max_words", 50)))

    def _strategic_prompt_profile(self) -> dict[str, Any]:
        path = (Path(__file__).parent / "_gcastarter" / "prompt_profiles" /
            f"strategic_scripts_v2_{self.strategic_prompt_variant}.json")
        return json.loads(path.read_text(encoding="utf-8"))

    def _record_strategic_screenshot(self, observation) -> None:
        elapsed = float(observation.t)
        screenshot_frequency = float(getattr(self, "_strategic_screenshot_frequency_s",
            STRATEGIC_SCREENSHOT_INTERVAL_S))
        if (self._strategic_screenshots and
                elapsed - self._strategic_screenshots[-1][0] + 1e-9 < screenshot_frequency):
            return
        path = getattr(observation, "screenshot_path", None)
        if path is not None and Path(path).is_file():
            screenshot = Path(path)
        else:
            image = getattr(observation, "image_bytes", None)
            if not isinstance(image, (bytes, bytearray)):
                return
            sample_index = getattr(observation, "observation_index", None)
            if sample_index is None:
                sample_index = int(getattr(self, "_strategic_capture_counter", 0))
                self._strategic_capture_counter = sample_index + 1
            screenshot = Path(self._strategic_temp.name) / (
                f"observation-{sample_index}.jpg")
            screenshot.write_bytes(bytes(image))
        self._strategic_screenshots.append((elapsed,
            str(getattr(observation, "observation_id", "")), screenshot))

    def _strategic_prompt(self, now: float) -> tuple[str, list[Path], list[dict[str, Any]]]:
        context = self._context
        game = getattr(context, "game", None)
        player = getattr(game, "player", None)
        controls_obj = getattr(player, "controls", None)
        game_name = str(getattr(game, "game_name", None) or getattr(game, "game_id", None) or
                        getattr(game, "title", None) or "the game")
        game_rules = str(getattr(game, "game_rules", None) or getattr(game, "description", "") or "")
        controls = str(getattr(getattr(player, "context", None), "control_notes", "") or "")
        screenshots = sorted(
            ((t, oid, path) for t, oid, path in self._strategic_screenshots
             if t >= now - STRATEGIC_CONTEXT_WINDOW_S - 0.01),
            key=lambda item: item[0])[-10:]
        history = [dict(row) for row in self._strategic_history
                   if float(row.get("t", -1)) >= now - STRATEGIC_CONTEXT_WINDOW_S - 0.01]
        library = (self._script_library.scripts if self._script_library is not None else {})
        recently_executed = []
        recent_seen = set()
        for row in reversed(history):
            script_id = str(row.get("script_id") or "")
            if script_id and script_id not in recent_seen:
                recently_executed.append(script_id)
                recent_seen.add(script_id)
        lifecycle_groups = (getattr(self, "_lifecycle_scripts", {}).get("start", ()),
                            getattr(self, "_lifecycle_scripts", {}).get("restart", ()))
        lifecycle_ids = [script_id for index in range(max(map(len, lifecycle_groups), default=0))
            for group in lifecycle_groups if index < len(group)
            for script_id in (group[index],)]
        catalogue = select_strategic_script_catalogue(library,
            lifecycle_ids=lifecycle_ids,
            recently_executed_ids=recently_executed,
            recommended_ids=getattr(self, "_previous_recommended_script_ids", ()),
            newly_registered_ids=getattr(self, "_newly_registered_script_ids", ()),
            limit=30)
        findings = limit_findings_words(
            str(getattr(self, "_previous_strategic_findings", "") or ""),
            min(50, int(getattr(self, "_strategic_max_words", 50))))
        profile = self._strategic_prompt_profile()
        prompt = str(profile["user_prompt"]).format(
            game_name=game_name, game_rules=game_rules, controls=controls,
            screenshot_index=" ".join(f"{t:g}:{oid}" for t, oid, _ in screenshots),
            execution_history=format_execution_history(history),
            script_library="\n".join(f"{script['script_id']}: {script['description']}"
                                     for script in catalogue),
            previous_findings=findings or "None yet",
            llm_frequency_s=float(getattr(self, "_strategic_interval_s", STRATEGIC_INTERVAL_S)),
            screenshot_frequency_s=float(getattr(self, "_strategic_screenshot_frequency_s",
                STRATEGIC_SCREENSHOT_INTERVAL_S)),
            max_scripts=int(getattr(self, "_strategic_max_scripts", 30)),
            max_words=int(getattr(self, "_strategic_max_words", 50)))
        return prompt, [path for _, _, path in screenshots], [
            {"t": t, "observation_id": oid} for t, oid, _ in screenshots]

    def _submit_strategic_request(self, observation) -> bool:
        if self._strategic_task is not None or self._script_library is None:
            return False
        prompt, images, image_index = self._strategic_prompt(float(observation.t))
        if not images:
            self._metrics["gcastarter_strategic_skipped_no_screenshots"] = int(
                self._metrics.get("gcastarter_strategic_skipped_no_screenshots", 0)) + 1
            return False
        llm_images = [prepare_strategic_screenshot(path, self._strategic_temp.name)
                      for path in images]
        request_id = uuid.uuid4().hex
        self._strategic_request_id = request_id
        self._strategic_request_started_at = time.monotonic()
        self._strategic_submission = {"request_id": request_id, "prompt": prompt,
            "system_prompt": self._strategic_system_prompt(),
            "strategic_prompt_variant": self.strategic_prompt_variant,
            "reasoning_effort": (getattr(self.client, "effort", "medium")
                if getattr(self, "backend", None) == "codex_app_server" else
                getattr(self.client, "reasoning_effort", None)),
            "images": images, "image_index": image_index, "observation": observation,
            "source_observation_id": getattr(observation, "observation_id", None),
            "context_generation": int(getattr(self, "_strategic_context_generation", 0)),
            "request_started_monotonic": self._strategic_request_started_at}
        writer = getattr(self, "_trace_writer", None)
        if writer is not None:
            writer.emit("model.request.created", {"request_id": request_id,
                "request_type": "strategic_scripts", "model": self.strategic_model_id,
                "strategic_prompt_variant": self.strategic_prompt_variant,
                "reasoning_effort": self._strategic_submission["reasoning_effort"],
                "source_observation_id":
                    getattr(observation, "observation_id", None),
                "screenshot_observation_ids": [item["observation_id"] for item in image_index]},
                elapsed_s=observation.t, correlations={"request_id": request_id,
                    "observation_id": getattr(observation, "observation_id", None)},
                critical=False)
        self._metrics["gcastarter_strategic_requests"] = int(
            self._metrics.get("gcastarter_strategic_requests", 0)) + 1
        self._strategic_task = asyncio.create_task(self.client.run_structured(
            prompt=prompt, image_paths=llm_images, schema=strategic_response_schema(
                max_scripts=int(getattr(self, "_strategic_max_scripts", 30)),
                max_words=int(getattr(self, "_strategic_max_words", 50)))))
        task = self._strategic_task
        task.add_done_callback(lambda completed: self._strategic_request_finished(
            completed, request_id, float(observation.t)))
        return True

    def _schedule_strategic_request(self, observation) -> None:
        """Submit an overdue request and advance only after a real submission.

        If inference crosses one or more cadence boundaries, the next request
        starts as soon as the prior response is harvested. The next deadline is
        then placed on the first future cadence boundary to avoid request gaps
        and catch-up bursts.
        """
        if (getattr(self, "cpu_only", False) or
                hasattr(self, "client") and self.client is None):
            return
        now = float(observation.t)
        if now < self._next_strategic_at:
            return
        if not self._submit_strategic_request(observation):
            return
        while self._next_strategic_at <= now:
            self._next_strategic_at += self._strategic_interval_s

    def _strategic_request_finished(self, task: asyncio.Task, request_id: str,
                                    source_elapsed: float) -> None:
        if self._strategic_task is not task or request_id != self._strategic_request_id:
            return
        self._strategic_task = None
        try:
            payload, latency = task.result()
            self._strategic_completed = (request_id, payload, float(latency), None,
                                         source_elapsed, time.monotonic())
        except asyncio.CancelledError:
            self._strategic_completed = (request_id, None, 0.0, "cancelled", source_elapsed,
                                         time.monotonic())
        except Exception as exc:
            self._strategic_completed = (request_id, None, 0.0,
                f"{type(exc).__name__}: {exc}"[:240], source_elapsed, time.monotonic())

    def _harvest_strategic_response(self, observation) -> None:
        completed, self._strategic_completed = self._strategic_completed, None
        if completed is None:
            return
        request_id, result, latency, error, source_elapsed, response_arrived = completed
        submission = self._strategic_submission or {}
        self._strategic_submission = None
        writer = getattr(self, "_trace_writer", None)
        if error:
            self._metrics["gcastarter_strategic_errors"] = int(
                self._metrics.get("gcastarter_strategic_errors", 0)) + 1
            if writer is not None:
                writer.emit("model.response", {"request_id": request_id,
                    "request_type": "strategic_scripts", "model": self.strategic_model_id,
                    "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                    "reasoning_effort": submission.get("reasoning_effort"),
                    "status": "failed",
                    "error": error, "latency_s": latency}, elapsed_s=observation.t,
                    correlations={"request_id": request_id,
                        "observation_id": submission.get("source_observation_id")}, critical=False)
            if getattr(self, "debug_dump_writer", None) is not None:
                self.debug_dump_writer.submit({
                    "system_prompt": submission.get("system_prompt"),
                    "prompt": submission.get("prompt"),
                    "images": [{"type": "localImage", "path": str(path)}
                               for path in submission.get("images", [])]}, None,
                    metadata={"episode_id": observation.episode_id,
                        "observation_id": submission.get("source_observation_id"),
                        "request_id": request_id, "request_type": "strategic_scripts",
                        "model": self.strategic_model_id,
                        "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                        "reasoning_effort": submission.get("reasoning_effort"),
                        "status": "failed", "error": error,
                        "request_elapsed_s": latency,
                        "request_started_monotonic": submission.get("request_started_monotonic"),
                        "response_arrived_monotonic": response_arrived,
                        "response_elapsed_s": observation.t,
                        "screenshot_observation_ids": [item["observation_id"]
                            for item in submission.get("image_index", [])]})
            return
        if submission.get("context_generation", 0) != int(
                getattr(self, "_strategic_context_generation", 0)):
            self._metrics["gcastarter_strategic_invalidated_responses"] = int(
                self._metrics.get("gcastarter_strategic_invalidated_responses", 0)) + 1
            if writer is not None:
                writer.emit("model.response", {"request_id": request_id,
                    "request_type": "strategic_scripts", "model": self.strategic_model_id,
                    "status": "invalidated", "reason": "gameplay lifecycle context changed",
                    "latency_s": latency}, elapsed_s=observation.t,
                    correlations={"request_id": request_id,
                        "observation_id": submission.get("source_observation_id")}, critical=False)
            return
        try:
            parsed = dict(result["parsed"]) if isinstance(result, Mapping) and isinstance(
                result.get("parsed"), Mapping) else result["parsed"]
            if isinstance(parsed, dict) and isinstance(parsed.get("findings"), str):
                parsed["findings"] = limit_findings_words(parsed["findings"],
                    int(getattr(self, "_strategic_max_words", 50)))
            validation = self._script_library.validate_response(parsed,
                max_new_scripts=int(getattr(self, "_strategic_max_scripts", 30)),
                max_findings_words=int(getattr(self, "_strategic_max_words", 50)))
            lifecycle_ids = set(getattr(self, "_lifecycle_script_ids", set()))
            lifecycle_ids.update(validation.lifecycle_recommendations["start"])
            lifecycle_ids.update(validation.lifecycle_recommendations["restart"])
            queue_ids = [script_id for script_id in validation.recommended_script_ids
                         if script_id not in lifecycle_ids]
            queue_ids.extend(item["script_id"] for item in validation.registered_scripts
                             if item["script_id"] not in lifecycle_ids)
            origin_request_ids = getattr(self, "_script_origin_request_ids", None)
            if not isinstance(origin_request_ids, dict):
                origin_request_ids = {}
                self._script_origin_request_ids = origin_request_ids
            for script in validation.registered_scripts:
                origin_request_ids[script["script_id"]] = request_id
                arm = ("script", script["script_id"])
                if script["script_id"] not in lifecycle_ids and arm not in self.explorer.arms:
                    self.explorer.arms.append(arm)
            self._script_queue.replace(queue_ids)
            self._lifecycle_recommendations = {
                kind: [script_id for script_id in validation.lifecycle_recommendations[kind]
                       if script_id in self._script_library.scripts]
                for kind in ("start", "restart")}
            for kind in ("start", "restart"):
                for script_id in self._lifecycle_recommendations[kind]:
                    origin_request_ids[script_id] = request_id
            self._queued_batch_request_id = request_id
            self._previous_recommended_script_ids = list(validation.recommended_script_ids)
            self._newly_registered_script_ids = [item["script_id"]
                for item in validation.registered_scripts]
            self._previous_strategic_findings = limit_findings_words(validation.findings,
                int(getattr(self, "_strategic_max_words", 50)))
            self._metrics["gcastarter_strategic_registered_scripts"] = int(
                self._metrics.get("gcastarter_strategic_registered_scripts", 0)) + len(
                    validation.registered_scripts)
            event = {"request_id": request_id, "request_type": "strategic_scripts",
                "model": self.strategic_model_id,
                "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                "reasoning_effort": submission.get("reasoning_effort"),
                "status": "valid", "latency_s": latency,
                "source_observation_id": submission.get("source_observation_id"),
                "proposed_script_count": len(result.get("parsed", {}).get("new_scripts", [])),
                "recommended_script_ids": validation.recommended_script_ids,
                "registered_script_ids": [item["script_id"] for item in validation.registered_scripts],
                "lifecycle_recommendations": validation.lifecycle_recommendations,
                "rejected_lifecycle_recommendations": {
                    kind: [script_id for script_id in result.get("parsed", {}).get(
                        "lifecycle_recommendations", {}).get(kind, [])
                        if script_id not in self._script_library.scripts]
                    for kind in ("start", "restart")},
                "registered_scripts": validation.registered_scripts,
                "rejected_scripts": validation.rejected_scripts,
                "rejected_recommendations": validation.rejected_recommendations,
                "replaced_queue": True, "queue": list(self._script_queue),
                "findings": validation.findings}
            if writer is not None:
                writer.emit("model.response", event, elapsed_s=observation.t,
                    correlations={"request_id": request_id,
                        "observation_id": submission.get("source_observation_id")}, critical=False)
                writer.emit("gcastarter.strategic_scripts", event, elapsed_s=observation.t,
                    correlations={"request_id": request_id,
                        "observation_id": submission.get("source_observation_id")}, critical=False)
            if getattr(self, "debug_dump_writer", None) is not None:
                self.debug_dump_writer.submit({
                    "system_prompt": submission.get("system_prompt"),
                    "prompt": submission.get("prompt"),
                    "images": [{"type": "localImage", "path": str(path)}
                               for path in submission.get("images", [])]},
                    {"raw_text": result.get("text"), "parsed": result.get("parsed"),
                     "validation": event}, metadata={"episode_id": observation.episode_id,
                        "observation_id": submission.get("source_observation_id"),
                        "request_id": request_id, "request_type": "strategic_scripts",
                        "model": self.strategic_model_id,
                        "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                        "reasoning_effort": submission.get("reasoning_effort"),
                        "status": "valid",
                        "response_elapsed_s": observation.t, "request_elapsed_s": latency,
                        "request_started_monotonic": submission.get("request_started_monotonic"),
                        "response_arrived_monotonic": response_arrived,
                        "screenshot_observation_ids": [item["observation_id"]
                            for item in submission.get("image_index", [])]})
        except Exception as exc:
            self._metrics["gcastarter_strategic_validation_errors"] = int(
                self._metrics.get("gcastarter_strategic_validation_errors", 0)) + 1
            if writer is not None:
                writer.emit("model.response", {"request_id": request_id,
                    "request_type": "strategic_scripts", "model": self.strategic_model_id,
                    "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                    "reasoning_effort": submission.get("reasoning_effort"),
                    "status": "invalid",
                    "error": f"{type(exc).__name__}: {exc}"[:240], "latency_s": latency},
                    elapsed_s=observation.t, correlations={"request_id": request_id,
                        "observation_id": submission.get("source_observation_id")}, critical=False)
            if getattr(self, "debug_dump_writer", None) is not None:
                self.debug_dump_writer.submit({
                    "system_prompt": submission.get("system_prompt"),
                    "prompt": submission.get("prompt"),
                    "images": [{"type": "localImage", "path": str(path)}
                               for path in submission.get("images", [])]},
                    {"raw_text": result.get("text"), "parsed": result.get("parsed"),
                     "validation_error": f"{type(exc).__name__}: {exc}"[:240]},
                    metadata={"episode_id": observation.episode_id,
                        "observation_id": submission.get("source_observation_id"),
                        "request_id": request_id, "request_type": "strategic_scripts",
                        "model": self.strategic_model_id,
                        "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                        "status": "invalid",
                        "response_elapsed_s": observation.t, "request_elapsed_s": latency,
                        "request_started_monotonic": submission.get("request_started_monotonic"),
                        "response_arrived_monotonic": response_arrived,
                        "screenshot_observation_ids": [item["observation_id"]
                            for item in submission.get("image_index", [])]})

    def _script_action_chunk(self, script: Mapping[str, Any], step_index: int,
                             remaining_ms: int, *, final_chunk: bool) -> tuple[dict[str, Any], int]:
        step = script["steps"][step_index]
        if int(step["wheel"]):
            action = script_step_to_action(step, viewport=self._viewport)
            return action, int(step["duration_ms"])
        duration = min(int(remaining_ms), 198)
        slices, rest = [], duration
        position = step.get("mouse_position")
        point = None if position is None else (
            min(self._viewport[0] - 1, max(0, round(float(position[0]) * self._viewport[0]))),
            min(self._viewport[1] - 1, max(0, round(float(position[1]) * self._viewport[1]))))
        while rest > 0:
            part = min(33, rest)
            item = {"keys": list(step["keys"]), "buttons": list(step["mouse_buttons"]),
                "wheel": 0, "duration_ms": part}
            if point is not None:
                item.update(x=point[0], y=point[1])
            slices.append(item)
            rest -= part
        if final_chunk:
            slices.append({"keys": [], "buttons": [], "wheel": 0, "duration_ms": 0})
        action = {"action": "gamescaling_chunk", "steps": slices,
            "release_at_end": False, "gamescaling_native": True}
        if point is not None:
            action["mouse_endpoint"] = point
        return action, duration

    @staticmethod
    def _action_succeeded(observation) -> bool:
        result = getattr(observation, "previous_result", None)
        if not isinstance(result, Mapping) or result.get("errors") or result.get("error"):
            return False
        if result.get("actions"):
            return True
        # The official GGA runtime returns its accepted tool result directly
        # (`ok`/`tool`); the internal `actions` list is not present there.
        return bool(result.get("ok") is True and
                    str(result.get("tool") or "").casefold() not in {"", "skip", "wait"} and
                    not result.get("notice"))

    @staticmethod
    def _action_continues_native_sequence(observation) -> bool:
        """True when GGA's skip means a native sequence is still executing."""
        result = getattr(observation, "previous_result", None)
        return (isinstance(result, Mapping) and not result.get("errors") and
                not result.get("error") and result.get("ok") is True and
                str(result.get("tool") or "").casefold() == "skip")

    async def _decide_script_v2(self, observation):
        if getattr(self, "debug_dump_writer", None) is not None:
            self.debug_dump_writer.capture_observation(observation)
        info = dict(observation.public_info or {})
        self._viewport = (int(info.get("width", 1280)), int(info.get("height", 720)))
        self._record_strategic_screenshot(observation)
        image = observation.image_bytes
        if image is None and observation.screenshot_path:
            image = observation.screenshot_path.read_bytes()
        gray = _gray(bytes(image))
        cpu_observation = SimpleNamespace(image=bytes(image), elapsed_s=float(observation.t),
            info=info, last_action=observation.previous_result or {})
        episode_restarted = (float(observation.t) < float(self.explorer.last_elapsed) or
                float(observation.t) == float(self.explorer.last_elapsed) and
                not observation.previous_result)
        if episode_restarted:
            self._reset_v2_explorer(info, float(observation.t))
            self._title_matcher = None
            self._gameplay_confirmed = False
            self._lifecycle_recovery = None
            self._lifecycle_attempted_by_kind = {"start": set(), "restart": set()}
            self._lifecycle_last_gray = None
            self._gameplay_title_invalidated = False
            self._strategic_context_generation = int(
                getattr(self, "_strategic_context_generation", 0)) + 1
        scene_id = getattr(observation, "scene_id", None)
        previous_scene_id = getattr(self, "_strategic_scene_id", None)
        if (not episode_restarted and previous_scene_id is not None and scene_id is not None and
                str(previous_scene_id) != str(scene_id)):
            self._invalidate_stale_gameplay_recommendations()
            self._gameplay_title_invalidated = True
        self._strategic_scene_id = scene_id
        cpu_action = self._cpu_action(self.explorer.step(cpu_observation,
            reward_eligible=self._previous_cpu_action_confirmed(observation)))
        succeeded = self._action_succeeded(observation)
        previous, self._previous_script = self._previous_script, None
        if previous is not None:
            physical = _verified_script_step_outcome(observation, previous)
            record = {"t": previous["t"], "script_id": previous["script_id"],
                "step_index": previous["step_index"], "accepted": succeeded,
                "physical_execution_status": physical,
                "physical_execution_verified": physical == "complete",
                "visual_response": round(float(self.explorer.diff), 4),
                "source": previous["source"]}
            self._strategic_history.append(record)
            if previous.get("request_id"):
                record["request_id"] = previous["request_id"]
        if self._active_script is not None and previous is not None:
            if succeeded:
                self._active_step_remaining_ms = max(0,
                    self._active_step_remaining_ms - int(previous["dispatched_ms"]))
                if self._active_step_remaining_ms == 0:
                    self._active_script_step += 1
                    if self._active_script_step >= len(self._active_script["steps"]):
                        self._active_script = None
                        self._active_script_step = 0
                        self._active_script_execution_id = None
                    else:
                        self._active_step_remaining_ms = int(
                            self._active_script["steps"][self._active_script_step]["duration_ms"])
            elif not self._action_continues_native_sequence(observation):
                self._active_script = None
                self._active_script_step = 0
                self._active_script_execution_id = None
        self._harvest_strategic_response(observation)
        now = float(observation.t)
        self._schedule_strategic_request(observation)

        lifecycle_handled, chosen = self._lifecycle_decision(
            observation, gray, previous, succeeded)
        if lifecycle_handled:
            source = ("gcastarter_lifecycle_script" if self._previous_script is not None
                      else "gcastarter_lifecycle_wait")
            request_id = None
        else:
            source = self._active_script_source if self._active_script is not None else "gcastarter_cpu_script"
            request_id = self._active_script_request_id if self._active_script is not None else None
            if self._active_script is None:
                next_id = self._script_queue.pop_next()
                if next_id is not None and self._script_library is not None:
                    self._active_script = self._script_library.scripts[next_id]
                    self._active_script_step = 0
                    self._active_script_execution_id = uuid.uuid4().hex
                    self._active_step_remaining_ms = int(self._active_script["steps"][0]["duration_ms"])
                    source = "gcastarter_strategic_script"
                    request_id = self._queued_batch_request_id
                    self._active_script_source = source
                    self._active_script_request_id = request_id
                elif cpu_action and cpu_action.get("action") == "script_ref":
                    self._active_script = self._script_library.scripts.get(str(cpu_action["script_id"]))
                    self._active_script_step = 0
                    self._active_script_execution_id = uuid.uuid4().hex
                    self._active_step_remaining_ms = int(self._active_script["steps"][0]["duration_ms"])
                    source = "gcastarter_cpu_script"
                    self._active_script_source = source
                    self._active_script_request_id = None
                elif cpu_action and self.explorer.last_kind != "opener":
                    script_id = f"cpu-opener-{uuid.uuid4().hex[:12]}"
                    script = action_to_script(cpu_action, script_id=script_id,
                                              viewport=self._viewport)
                    if script is not None:
                        self._active_script = self._script_library.register_cpu_script(script)
                        self._active_script_step = 0
                        self._active_script_execution_id = uuid.uuid4().hex
                        self._active_step_remaining_ms = int(self._active_script["steps"][0]["duration_ms"])
                        source = ("gcastarter_opener_script" if self.explorer.last_kind == "opener"
                                  else "gcastarter_cpu_script")
                        self._active_script_source = source
                        self._active_script_request_id = None
            if self._active_script is not None:
                source = self._active_script_source
                request_id = self._active_script_request_id
                script_id = self._active_script["script_id"]
                arm = ("script", script_id)
                if arm not in self.explorer.arms and script_id not in self._lifecycle_script_ids:
                    self.explorer.arms.append(arm)
                self.explorer.arm = arm
                self.explorer.arm_age = 0
                final_chunk = (self._active_step_remaining_ms <= 198 and
                               self._active_script_step == len(self._active_script["steps"]) - 1)
                chosen, dispatched_ms = self._script_action_chunk(self._active_script,
                    self._active_script_step, self._active_step_remaining_ms,
                    final_chunk=final_chunk)
                self._previous_script = {"t": now, "script_id": script_id,
                    "step_index": self._active_script_step, "dispatched_ms": dispatched_ms,
                    "step": dict(self._active_script["steps"][self._active_script_step]),
                    "idle_step": not (self._active_script["steps"][self._active_script_step].get("keys") or
                        self._active_script["steps"][self._active_script_step].get("mouse_buttons") or
                        self._active_script["steps"][self._active_script_step].get("wheel") or
                        self._active_script["steps"][self._active_script_step].get("mouse_position") is not None),
                    "source": source, "request_id": request_id,
                    "script_execution_id": self._active_script_execution_id}
            else:
                self.explorer.arm = None
                chosen = None
            action_id = self._debug_selected_action(observation, chosen, source,
                "strategic_priority_queue" if source == "gcastarter_strategic_script"
                else "notebook_script_explorer", request_id=request_id)
        if lifecycle_handled:
            action_id = self._debug_selected_action(observation, chosen, source,
                "visual_title_screen_lifecycle_recovery")
        self._last_action_source = source if chosen is not None else None
        self._last_trace = {"gcastarter_selected_source": source,
            "gcastarter_script_queue_depth": len(list(self._script_queue)),
            "gcastarter_lifecycle_state": (
                self._lifecycle_recovery.get("kind") if self._lifecycle_recovery else "active"),
            "gcastarter_lifecycle_owner": "cpu" if lifecycle_handled else "adaptive"}
        if getattr(self, "_trace_writer", None) is not None:
            script_steps = (self._active_script.get("steps", [])
                            if self._active_script is not None else [])
            identity_steps = [{**step, "keys": sorted(step.get("keys", [])),
                "mouse_buttons": sorted(step.get("mouse_buttons", []))}
                for step in script_steps]
            self._trace_writer.emit("gcastarter.script_arbitration", {
                "selected_source": source if chosen is not None else "none",
                "script_id": self._previous_script.get("script_id") if self._previous_script else None,
                "script_identity": (hashlib.sha256(json.dumps(
                    identity_steps, sort_keys=True,
                    separators=(",", ":")).encode("utf-8")).hexdigest()
                    if self._active_script is not None else None),
                "step_index": (self._previous_script.get("step_index")
                    if self._previous_script else None),
                "dispatched_ms": (self._previous_script.get("dispatched_ms")
                    if self._previous_script else None),
                "request_id": (self._previous_script.get("request_id")
                    if self._previous_script else None),
                "script_execution_id": (self._previous_script.get("script_execution_id")
                    if self._previous_script else None),
                "queue_depth": len(list(self._script_queue)),
                "lifecycle_state": (self._lifecycle_recovery.get("kind")
                    if self._lifecycle_recovery else "active"),
                "lifecycle_owner": "cpu" if lifecycle_handled else "adaptive",
                "viewport_width": self._viewport[0], "viewport_height": self._viewport[1],
                "observation_id": observation.observation_id}, elapsed_s=now,
                correlations={"observation_id": observation.observation_id,
                    **({"request_id": self._previous_script["request_id"]}
                       if self._previous_script and self._previous_script.get("request_id") else {})},
                critical=False)
        self._lifecycle_last_gray = gray.copy()
        return SimpleNamespace(controller_id="gcastarter_cpu",
            decision=Decision(plan=ActionPlan(actions=[chosen] if chosen is not None else []),
                note=source, provider_metadata={
                    **({"gcastarter_debug_action_id": action_id} if action_id else {}),
                    **({"script_id": self._previous_script["script_id"],
                        "script_execution_id": self._previous_script["script_execution_id"],
                        "script_step_index": self._previous_script["step_index"],
                        "script_request_id": self._previous_script.get("request_id")}
                       if self._previous_script else {})}))

    async def _decide_standard(self, observation):
        if getattr(self, "debug_dump_writer", None) is not None:
            self.debug_dump_writer.capture_observation(observation)
        info = dict(observation.public_info or {})
        self._viewport = (int(info.get("width", 1280)), int(info.get("height", 720)))
        image = observation.image_bytes
        if image is None and observation.screenshot_path:
            image = observation.screenshot_path.read_bytes()
        cpu_observation = SimpleNamespace(image=bytes(image), elapsed_s=float(observation.t),
            info=info, last_action=observation.previous_result or {})
        cpu_action = self._cpu_action(self.explorer.step(cpu_observation,
            reward_eligible=self._previous_cpu_action_confirmed(observation)))
        if cpu_action.get("action") == "skip":
            cpu_action = None
        self._submit(observation)
        chosen = cpu_action
        source = "gcastarter_cpu"
        model_rejection = "no_model_proposal"
        meta = self._proposal
        model_request_id = (getattr(meta[0], "request_id", None) if meta is not None else None)
        if meta is not None:
            proposal = meta[0]
            if self._proposal_fresh(meta, observation):
                plan = getattr(getattr(proposal, "decision", None), "plan", None)
                candidates = list(getattr(plan, "actions", ()) or ())
                if len(candidates) == 1 and self._ground_model_action(candidates[0]):
                    chosen = dict(candidates[0])
                    source = "codex_app_server" if getattr(self, "backend", "gamescaling") == "codex_app_server" else "gamescaling"
                    self._mute_until = float(observation.t) + 1.2
                    model_rejection = None
                elif not candidates:
                    model_rejection = "response_without_executable_action"
                elif len(candidates) != 1:
                    model_rejection = "multiple_actions"
                else:
                    model_rejection = "input_validation_failed"
            else:
                model_rejection = "stale_or_wrong_episode"
            self._proposal = None
        model_sources = {"gamescaling", "codex_app_server"}
        if (source not in model_sources and float(observation.t) < self._mute_until and
                self.explorer.last_kind != "opener"):
            chosen = None
        self._last_trace = {"gcastarter_selected_source": source}
        if getattr(self, "_trace_writer", None) is not None:
            self._trace_writer.emit("gamescaling.arbitration", {
                "selected": source in model_sources, "candidate_source": source,
                "reason": "fresh_model_proposal" if source in model_sources else "notebook_cpu_explorer",
                "observation_id": observation.observation_id}, elapsed_s=observation.t,
                correlations={"observation_id": observation.observation_id}, critical=False)
        action_id = self._debug_selected_action(observation, chosen, source,
            "fresh_model_proposal" if source in {"gamescaling", "codex_app_server"}
            else "notebook_cpu_explorer")
        if getattr(self, "debug_dump_writer", None) is not None:
            self.debug_dump_writer.submit_event("action.arbitration", {
                "selected_source": source, "selected_action_id": action_id,
                "selected_action": chosen, "cpu_proposal": cpu_action,
                "model_rejection_reason": model_rejection,
                "model_request_id": model_request_id,
                "cpu_suppressed": chosen is None and cpu_action is not None},
                elapsed_s=observation.t, episode_id=observation.episode_id,
                observation_id=observation.observation_id, action_id=action_id)
        self._last_action_source = source if chosen is not None else None
        return SimpleNamespace(controller_id=source,
            decision=Decision(plan=ActionPlan(actions=[chosen] if chosen is not None else []), note=source,
                provider_metadata={"gcastarter_debug_action_id": action_id} if action_id else {}))

    def _debug_selected_action(self, observation, action, source: str, reason: str, *,
                               request_id: str | None = None,
                               strategy: str | None = None) -> str | None:
        writer = getattr(self, "debug_dump_writer", None)
        if writer is None:
            return None
        action_id = __import__("uuid").uuid4().hex if action is not None else None
        replay_context = (getattr(getattr(self, "adaptive_strategy", None),
            "_last_replay_context", {}) or {}) if source == "gcastarter_repetition" else {}
        writer.submit_event("action.proposed", {"source": source, "strategy": strategy,
            "source_replay_action_id": replay_context.get("source_action_id"),
            "source_replay_sequence_id": replay_context.get("sequence_id"), "action": action,
            "accepted": action is not None, "rejection_reason": None if action is not None else reason,
            "reason": reason}, elapsed_s=observation.t, episode_id=observation.episode_id,
            observation_id=observation.observation_id, request_id=request_id, action_id=action_id)
        return action_id

    def _adaptive_confirm_previous_action(self, observation) -> None:
        pending, self._adaptive_pending_action = self._adaptive_pending_action, None
        result = getattr(observation, "previous_result", None)
        if pending is None:
            return
        if isinstance(pending, Mapping):
            at, strategy, action = pending.get("at"), pending.get("strategy"), pending.get("action")
            source, action_id, request_id = (pending.get("source"), pending.get("action_id"),
                pending.get("request_id"))
        else:
            at, strategy, action = pending
            source = action_id = request_id = None
        has_action_list = isinstance(result, Mapping) and bool(result.get("actions"))
        native_tool_succeeded = (isinstance(result, Mapping) and result.get("ok") is True and
            str(result.get("tool", "")).casefold() not in {"", "skip", "wait"} and
            not result.get("error"))
        confirmed = (isinstance(result, Mapping) and not result.get("errors") and
                     (has_action_list or result.get("actual_input") is True or
                      native_tool_succeeded))
        reason = (None if confirmed else "execution_errors" if isinstance(result, Mapping) and
            (result.get("errors") or result.get("error") or result.get("ok") is False)
            else "no_actions_reported" if isinstance(result, Mapping) else
            "missing_execution_result")
        registered = False
        if confirmed:
            try:
                registered = bool(self.adaptive_strategy.record_action(
                    at, action, strategy, action_id=action_id))
            except TypeError:
                registered = bool(self.adaptive_strategy.record_action(at, action, strategy))
        writer = getattr(self, "debug_dump_writer", None)
        if writer is not None:
            writer.submit_event("agent57.action_confirmation", {
                "selected_action": action, "source": source, "strategy": strategy,
                "execution_result": result, "confirmed": confirmed,
                "rejection_reason": reason, "agent57_action_registered": registered},
                elapsed_s=float(getattr(observation, "t", at or 0.0)),
                episode_id=getattr(observation, "episode_id", None),
                observation_id=getattr(observation, "observation_id", None),
                request_id=request_id, action_id=action_id)

    def _fresh_model_action(self, observation) -> tuple[dict[str, Any] | None, str | None]:
        meta = self._proposal
        if meta is None:
            self._last_model_rejection_reason = "no_model_proposal"
            return None, None
        if not self._proposal_fresh(meta, observation):
            self._last_model_rejection_reason = "stale_or_wrong_episode"
            self._proposal = None
            return None, None
        proposal = meta[0]
        plan = getattr(getattr(proposal, "decision", None), "plan", None)
        candidates = list(getattr(plan, "actions", ()) or ())
        if not candidates:
            self._last_model_rejection_reason = "response_without_executable_action"
            return None, None
        if len(candidates) != 1:
            self._last_model_rejection_reason = "multiple_actions"
            return None, None
        if not self._ground_model_action(candidates[0]):
            self._last_model_rejection_reason = "input_validation_failed"
            return None, None
        self._last_model_rejection_reason = None
        backend = getattr(self, "backend", "gamescaling")
        return dict(candidates[0]), ("codex_app_server" if backend == "codex_app_server"
                                     else "gamescaling")

    async def _decide_adaptive(self, observation):
        controller = self.adaptive_strategy
        if getattr(self, "debug_dump_writer", None) is not None:
            self.debug_dump_writer.capture_observation(observation)
        info = dict(observation.public_info or {})
        self._viewport = (int(info.get("width", 1280)), int(info.get("height", 720)))
        image = observation.image_bytes
        if image is None and observation.screenshot_path:
            image = observation.screenshot_path.read_bytes()
        self._adaptive_confirm_previous_action(observation)
        set_debug_context = getattr(controller, "set_debug_context", None)
        if callable(set_debug_context):
            set_debug_context(episode_id=observation.episode_id,
                observation_id=observation.observation_id, elapsed_s=float(observation.t))
        cpu_observation = SimpleNamespace(image=bytes(image), elapsed_s=float(observation.t),
            info=info, last_action=observation.previous_result or {})
        cpu_action = self._cpu_action(self.explorer.step(cpu_observation,
            reward_eligible=self._previous_cpu_action_confirmed(observation)))
        if cpu_action.get("action") == "skip":
            cpu_action = None
        self._submit(observation)
        controller.maybe_request_score(observation, bytes(image))
        strategy = controller.select_strategy(float(observation.t))
        model_request_id = (getattr(self._proposal[0], "request_id", None)
                            if self._proposal is not None else None)
        model_plan = (getattr(getattr(self._proposal[0], "decision", None), "plan", None)
                      if self._proposal is not None else None)
        model_proposal = list(getattr(model_plan, "actions", ()) or ())
        model_action, model_source = self._fresh_model_action(observation)
        chosen: dict[str, Any] | None
        source: str
        if strategy == "cpu":
            chosen, source = cpu_action, "gcastarter_cpu"
            if float(observation.t) < self._mute_until and self.explorer.last_kind != "opener":
                chosen = None
        elif strategy == "vlm":
            if model_action is not None:
                chosen, source = model_action, model_source or "gamescaling"
                self._mute_until = float(observation.t) + 1.2
                self._proposal = None
            elif self.explorer.last_kind == "opener":
                chosen, source = cpu_action, "gcastarter_opener"
            else:
                chosen, source = None, "gcastarter_vlm_wait"
        elif strategy == "hybrid":
            chosen, source = cpu_action, "gcastarter_cpu"
            if model_action is not None:
                chosen, source = model_action, model_source or "gamescaling"
                self._mute_until = float(observation.t) + 1.2
                self._proposal = None
            elif (float(observation.t) < self._mute_until and
                    self.explorer.last_kind != "opener"):
                chosen = None
        else:  # repetition
            chosen = controller.replay_action()
            source = "gcastarter_repetition" if chosen is not None else "gcastarter_repetition_cold"
            if chosen is None:
                chosen, source = cpu_action, "gcastarter_repetition_cpu_fallback"
                if (float(observation.t) < self._mute_until and
                        self.explorer.last_kind != "opener"):
                    chosen = None
        if chosen is not None:
            if getattr(self, "debug_dump_writer", None) is not None:
                action_id = self._debug_selected_action(observation, chosen, source,
                    f"agent57:{strategy}", request_id=model_request_id if source in {
                        "gamescaling", "codex_app_server"} else None, strategy=strategy)
                self._adaptive_pending_action = {"at": float(observation.t),
                    "strategy": strategy, "action": chosen, "source": source,
                    "action_id": action_id,
                    "request_id": model_request_id if source in {
                        "gamescaling", "codex_app_server"} else None}
            else:
                action_id = None
                self._adaptive_pending_action = (float(observation.t), strategy, chosen)
        else:
            action_id = None
            self._adaptive_pending_action = None
        self._last_trace = {"gcastarter_selected_source": source,
            "gcastarter_adaptive_strategy": strategy}
        if getattr(self, "_trace_writer", None) is not None:
            self._trace_writer.emit("gamescaling.arbitration", {
                "selected": source in {"gamescaling", "codex_app_server"},
                "candidate_source": source, "adaptive_strategy": strategy,
                "reason": "agent57_strategy_selection",
                "observation_id": observation.observation_id}, elapsed_s=observation.t,
                correlations={"observation_id": observation.observation_id}, critical=False)
        if getattr(self, "debug_dump_writer", None) is not None:
            self.debug_dump_writer.submit_event("action.arbitration", {
                "strategy": strategy, "selected_source": source,
                "selected_action_id": action_id, "selected_action": chosen,
                "cpu_proposal": cpu_action, "model_proposal": model_proposal,
                "model_rejection_reason": self._last_model_rejection_reason,
                "model_request_id": model_request_id,
                "proposal_executed": source in {"gamescaling", "codex_app_server"}},
                elapsed_s=observation.t, episode_id=observation.episode_id,
                observation_id=observation.observation_id, request_id=model_request_id,
                action_id=action_id)
        self._last_action_source = source if chosen is not None else None
        return SimpleNamespace(controller_id=source,
            decision=Decision(plan=ActionPlan(actions=[chosen] if chosen is not None else []), note=source,
                provider_metadata={"gcastarter_debug_action_id": action_id} if action_id else {}))


def make_gcastarter_policy(config: dict[str, Any]):
    return GcaStarterPolicy(config)

