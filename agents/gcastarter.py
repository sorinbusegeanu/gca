"""Notebook-derived generic explorer with asynchronous GameScaling proposals."""

from __future__ import annotations

import asyncio
import io
import math
import random
import re
import time
from collections import deque
from types import SimpleNamespace
from typing import Any, Mapping

import numpy as np
from PIL import Image

from harnesses.actions import ActionPlan
from harnesses.base import Decision
from agents.gamescaling import GameScalingProposalClient, gamescaling_action_to_gca


ARROWS = ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"]
WASD = ["a", "d", "w", "s"]


def _gray(jpeg: bytes, size: tuple[int, int] = (96, 60)) -> np.ndarray:
    with Image.open(io.BytesIO(jpeg)) as image:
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
        if char != "I":
            keys.append(char.lower())
    for match in re.finditer(r"\b([1-9])\s*[-–]\s*([1-9])\b", text):
        keys.extend(str(value) for value in range(int(match.group(1)), int(match.group(2)) + 1))
    mouse = bool(re.search(r"mouse|click|cursor|drag|aim|pointer|hover|tap", low))
    return {"keys": list(dict.fromkeys(keys)), "mouse": mouse,
            "fire": bool(re.search(r"fire|shoot|attack|hold.*mouse", low))}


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
        for index, first in enumerate(movement):
            for second in movement[index + 1:]:
                if {first, second} not in ({"ArrowLeft", "ArrowRight"},
                    {"ArrowUp", "ArrowDown"}, {"a", "d"}, {"w", "s"}):
                    arms.append(("keys", (first, second)))
        if self.brief["mouse"]:
            arms.extend(("click", (x / 8, y / 5)) for x in range(1, 8) for y in range(1, 5))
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
            return {"action": "set_keys", "keys": list(arm[1]), "duration": 0.2}
        x, y = self._point(info, *arm[1])
        return {"action": "click", "x": x, "y": y, "button": "left"}

    def step(self, observation) -> dict[str, Any]:
        info = observation.info
        if observation.elapsed_s < self.last_elapsed:
            self.reset_game(info)
        self.last_elapsed = observation.elapsed_s
        self.t += 1
        gray = _gray(observation.image)
        difference = (0.0 if self.previous is None else
                      float(np.abs(gray - self.previous).mean()))
        self.previous = gray
        signature = (gray[::10, ::10] // 32).astype(np.uint8).tobytes()
        novel = signature not in self.seen
        if len(self.seen) < 4000:
            self.seen.add(signature)
        self.static_run = self.static_run + 1 if self.t <= 2 or difference < 0.15 else 0
        if self.arm is not None:
            row = self.stats.setdefault(self.arm, [0.0, 0.0])
            reward = -0.3 if self.static_run >= 3 else min(difference / 6.0, 1.0) + (0.35 if novel else 0.0)
            row[0] = row[0] * 0.92 + reward
            row[1] = row[1] * 0.92 + 1.0
        if self.t == 1 or (self.static_run >= 3 and self.static_run % 3 == 0):
            self.last_kind = "opener"
            self.opener_index += 1
            opener = ("click_center", "Space", "Enter", "r", "any")[(self.opener_index - 1) % 5]
            if opener == "click_center":
                x, y = self._point(info, 0.5, 0.5)
                return {"action": "click", "x": x, "y": y, "button": "left"}
            if opener == "any":
                opener = self.rng.choice(self.brief["keys"] or ["Space", "Enter", "ArrowRight"])
            return {"action": "press_key", "key": opener, "duration": 0.12}
        if self.static_run >= 3:
            self.last_kind = "skip"
            return {"action": "wait", "duration": 0.2, "release_inputs": True}
        self.arm_age += 1
        if self.arm is None or self.arm_age >= 4 or self.rng.random() < 0.08:
            self.arm = self._choose()
            self.arm_age = 0
            self.last_kind = "arm"
            return self._action(info, self.arm)
        self.last_kind = "skip"
        return {"action": "wait", "duration": 0.2, "release_inputs": True}


class GcaStarterPolicy:
    """Notebook-style CPU actions with fresh asynchronous GameScaling overrides."""

    controller_id = "gamescaling"
    cpu_lifecycle_enabled = True

    def __init__(self, config: Mapping[str, Any] | None = None):
        config = dict(config or {})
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
            reasoning=bool(config.get("gamescaling_reasoning", True)))
        self.explorer = NotebookExplorer(seed=int(config.get("seed", 7)))
        self._task: asyncio.Task | None = None
        self._proposal: tuple[Any, float, float, str | None, str | None] | None = None
        self._context = None
        self._allowed_keys: set[str] = set()
        self._allow_mouse = True
        self._last_trace: dict[str, Any] = {}
        self._metrics: dict[str, Any] = {}
        self._trace_writer = None

    @property
    def trace_writer(self):
        return self._trace_writer

    @trace_writer.setter
    def trace_writer(self, writer):
        self._trace_writer = writer
        self.client.trace_writer = writer

    @property
    def metrics(self):
        result = dict(self.client.metrics)
        result.update(self._metrics)
        return result

    @property
    def last_trace(self):
        return {**dict(self.client.last_trace or {}), **self._last_trace}

    async def activate(self, context) -> None:
        self._context = context
        await self.client.activate(context)
        self.explorer.reset_game(None)
        player = getattr(getattr(context.game, "player", None), "controls", None)
        self._allowed_keys = {str(key) for key in (getattr(player, "allowed_keys", ()) or ())}
        self._allow_mouse = bool(getattr(player, "allow_clicks", True))
        self._proposal = None
        self._task = None

    async def finish_episode(self) -> None:
        self._proposal = None

    async def close(self) -> None:
        if self._task and not self._task.done():
            self._task.cancel()
        await self.client.close()

    def _ground_model_action(self, action: Mapping[str, Any]) -> bool:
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

    def _request_finished(self, task: asyncio.Task, observation) -> None:
        if self._task is not task:
            return
        self._task = None
        try:
            result = task.result()
            self._proposal = (result, time.monotonic(),
                float(getattr(observation, "captured_at_monotonic_s", None) or time.monotonic()),
                getattr(observation, "episode_id", None),
                getattr(observation, "scene_id", None))
        except asyncio.CancelledError:
            pass
        except Exception as exc:
            self._metrics["gcastarter_inference_errors"] = int(
                self._metrics.get("gcastarter_inference_errors", 0)) + 1
            self._last_trace = {"gcastarter_inference_error": f"{type(exc).__name__}: {exc}"[:240]}

    def _submit(self, observation) -> None:
        if self._task is None:
            self._task = asyncio.create_task(self.client.decide(observation))
            self._task.add_done_callback(lambda task: self._request_finished(task, observation))

    @staticmethod
    def _proposal_fresh(meta: tuple[Any, float, float, str | None, str | None],
                        observation, now: float | None = None) -> bool:
        _proposal, completed, source_capture, episode_id, scene_id = meta
        current = time.monotonic() if now is None else float(now)
        captured_now = getattr(observation, "captured_at_monotonic_s", None)
        captured_now = float(captured_now) if isinstance(captured_now, (int, float)) else current
        return bool(0 <= current - completed <= 1.5 and
            0 <= captured_now - source_capture <= 1.5 and
            episode_id == observation.episode_id and scene_id == observation.scene_id)

    @staticmethod
    def _cpu_action(action: Mapping[str, Any]) -> dict[str, Any]:
        return dict(action)

    async def decide(self, observation, **_kwargs):
        image = observation.image_bytes
        if image is None and observation.screenshot_path:
            image = observation.screenshot_path.read_bytes()
        info = dict(observation.public_info or {})
        cpu_observation = SimpleNamespace(image=bytes(image), elapsed_s=float(observation.t),
            info=info, last_action=observation.previous_result or {})
        cpu_action = self._cpu_action(self.explorer.step(cpu_observation))
        self._submit(observation)
        chosen = cpu_action
        source = "gcastarter_cpu"
        meta = self._proposal
        if meta is not None:
            proposal = meta[0]
            if self._proposal_fresh(meta, observation):
                candidates = list(getattr(getattr(proposal, "decision", None), "plan", None).actions or ())
                if len(candidates) == 1 and self._ground_model_action(candidates[0]):
                    chosen, source = dict(candidates[0]), "gamescaling"
                    self._proposal = None
        self._last_trace = {"gcastarter_selected_source": source}
        if self._trace_writer is not None:
            self._trace_writer.emit("gamescaling.arbitration", {
                "selected": source == "gamescaling", "candidate_source": source,
                "reason": "fresh_model_proposal" if source == "gamescaling" else "notebook_cpu_explorer",
                "observation_id": observation.observation_id}, elapsed_s=observation.t,
                correlations={"observation_id": observation.observation_id}, critical=False)
        return SimpleNamespace(controller_id=source,
            decision=Decision(plan=ActionPlan(actions=[chosen]), note=source))


def make_gcastarter_policy(config: dict[str, Any]):
    return GcaStarterPolicy(config)

