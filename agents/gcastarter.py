"""Notebook-derived generic explorer with asynchronous GameScaling proposals."""

from __future__ import annotations

import asyncio
import io
import math
import os
import random
import re
import time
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


ARROWS = ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"]
WASD = ["a", "d", "w", "s"]
OPENERS = ["click_center", "Space", "Enter", "click_blobs", "Space+click", "r", "any"]


def _gray(jpeg: bytes, size: tuple[int, int] = (96, 60)) -> np.ndarray:
    with Image.open(io.BytesIO(jpeg)) as image:
        image.draft("L", (size[0] * 4, size[1] * 4))
        return np.asarray(image.convert("L").resize(size, Image.Resampling.BILINEAR),
                          dtype=np.float32)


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
    return {"keys": list(dict.fromkeys(keys)), "mouse": mouse,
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
            arms.extend(("click", (x / 8, y / 5)) for x in range(1, 8) for y in range(1, 5))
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
        name = OPENERS[self.opener_index % len(OPENERS)]
        index = self.opener_index
        self.opener_index += 1
        if name == "click_center":
            x, y = self._point(info, 0.5, 0.5)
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
        self.previous = gray
        self.diff = difference
        self.recent_diffs.append(difference)
        signature = (gray[::10, ::10] // 32).astype(np.uint8).tobytes()
        novel = signature not in self.seen
        if len(self.seen) < 4000:
            self.seen.add(signature)
        if self.t <= 2 or difference < 0.15:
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
        if self.backend == "codex_app_server":
            from agents.codex_app_server import CodexAppServerClient
            self.client = CodexAppServerClient(model="gpt-6-luna", effort="medium",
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
            json_action_prompt_variant=config.get("gcastarter_json_action_prompt_variant"))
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
        tokenizer_model = ("gpt-6-luna" if self.backend == "codex_app_server"
                           else self.client.model)
        self.reasoning_memory = StarterReasoningMemory(model=tokenizer_model)
        self.use_agent57 = bool(config.get("use_agent57", False))
        self.adaptive_strategy = None
        self._adaptive_pending_action = None
        self._last_action_source: str | None = None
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
        self.client.trace_writer = writer
        if getattr(self, "adaptive_strategy", None) is not None:
            self.adaptive_strategy.trace_writer = writer

    @property
    def metrics(self):
        result = dict(self.client.metrics)
        result.update(self._metrics)
        return result

    @property
    def last_trace(self):
        return {**dict(self.client.last_trace or {}), **self._last_trace}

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
        if hasattr(self.client, "reasoning_memory"):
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
            self.client.debug_writer = self.debug_dump_writer
            if getattr(self, "adaptive_strategy", None) is not None:
                self.adaptive_strategy.debug_writer = self.debug_dump_writer
                self.adaptive_strategy.score_reader.debug_writer = self.debug_dump_writer
            if getattr(self, "_trace_writer", None) is not None:
                self._trace_writer.emit("gcastarter.debug_evidence", {
                    "state": "started", "episode_id": episode_id}, critical=False)
            if self.backend == "codex_app_server":
                self.client.backend.debug_writer = self.debug_dump_writer
        elif getattr(self, "adaptive_strategy", None) is not None:
            self.adaptive_strategy.debug_writer = None
            score_reader = getattr(self.adaptive_strategy, "score_reader", None)
            if score_reader is not None:
                score_reader.debug_writer = None
        await self.client.activate(context)
        self.explorer.reset_game(None)
        player = getattr(getattr(context.game, "player", None), "controls", None)
        self._allowed_keys = {str(key) for key in (
            *(getattr(player, "allowed_keys", ()) or ()),
            *(getattr(player, "lifecycle_keys", ()) or ()),
        )}
        self._allow_mouse = bool(getattr(player, "allow_clicks", True))
        self._proposal = None
        self._task = None
        self._adaptive_pending_action = None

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
                if getattr(self, "_trace_writer", None) is not None:
                    self._trace_writer.emit("gcastarter.debug_evidence", {
                        "state": "failed", "error": f"{type(exc).__name__}: {exc}"[:240]},
                        critical=True)
                raise
            if getattr(self, "_trace_writer", None) is not None:
                self._trace_writer.emit("gcastarter.debug_evidence", {
                    "state": "completed", **writer.summary}, critical=False)
            self.client.debug_writer = None
            if getattr(self, "adaptive_strategy", None) is not None:
                self.adaptive_strategy.debug_writer = None
                score_reader = getattr(self.adaptive_strategy, "score_reader", None)
                if score_reader is not None:
                    score_reader.debug_writer = None

    def _invalidate_episode_requests(self) -> asyncio.Task | None:
        self._request_generation += 1
        self.client.invalidate_pending()
        task, self._task = self._task, None
        if task is not None and not task.done():
            task.cancel()
        return task

    async def close(self) -> None:
        await self.finish_episode()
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
                "gcastarter_repetition_cpu_fallback"}:
            return False
        result = getattr(observation, "previous_result", None)
        return (isinstance(result, Mapping) and bool(result.get("actions")) and
                not result.get("errors"))

    async def decide(self, observation, **_kwargs):
        if getattr(self, "adaptive_strategy", None) is not None:
            return await self._decide_adaptive(observation)
        return await self._decide_standard(observation)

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

