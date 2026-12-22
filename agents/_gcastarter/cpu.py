"""CPU exploration primitives for GCA Starter V2."""
from __future__ import annotations

import math
import random
import re
from collections import deque
from typing import Any, Mapping

import numpy as np

from agents._gcastarter.visuals import grayscale_thumbnail as _gray


ARROWS = ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"]
WASD = ["a", "d", "w", "s"]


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


class NotebookExplorer:
    """Visual responsiveness and novelty explorer ported from gga-starter.ipynb."""

    def __init__(self, seed: int = 7):
        self.seed = seed
        self.reset_game(None)

    def reset_game(self, info: Mapping[str, Any] | None, *,
                   allowed_keys: set[str] | None = None,
                   allow_mouse: bool | None = None) -> None:
        self.last_elapsed = float("inf")
        self.previous = None
        self.previous_observation_id = None
        self.last_cumulative_score: float | None = None
        self.seen: set[bytes] = set()
        self.arm: tuple[Any, ...] | None = None
        self.arm_age = 0
        self.stats: dict[tuple[Any, ...], list[float]] = {}
        self.recent_diffs = deque(maxlen=12)
        self.diff = 0.0
        self.change_fraction = 0.0
        self.decay = 1.0
        self.novelty_weight = 0.35
        self.reselection_probability = 0.08
        self._selection_info: Mapping[str, Any] = {}
        self.rng = random.Random(self.seed)
        self._use_default_keys = allowed_keys is None
        self.brief = _parse_brief(" ".join((str((info or {}).get("controls") or ""),
                                             str((info or {}).get("description") or ""))))
        if allowed_keys is not None:
            self.brief["keys"] = sorted({str(key) for key in allowed_keys})
        if allow_mouse is not None:
            self.brief["mouse"] = bool(allow_mouse)
        self.arms = self._build_arms()
        self.last_kind = "skip"

    def reset_score_baseline(self) -> None:
        """Use the next valid OCR score as a fresh game-score baseline."""
        self.last_cumulative_score = None

    def _score_reward(self, readings, reward_eligible: bool) -> None:
        """Apply each score delta only to the arm correlated with its source frame."""
        for reading in readings:
            if isinstance(reading, Mapping):
                cumulative_score = reading.get("value")
                target_arm = reading.get("arm")
                execution_id = reading.get("execution_id")
                if not execution_id:
                    target_arm = None
            else:
                cumulative_score = reading
                target_arm = self.arm if reward_eligible else None
            if cumulative_score is None:
                continue
            try:
                score = float(cumulative_score)
            except (TypeError, ValueError, OverflowError):
                continue
            if not math.isfinite(score):
                continue
            previous = self.last_cumulative_score
            self.last_cumulative_score = score
            if previous is not None and score >= previous:
                if target_arm is not None and target_arm in self.arms:
                    self._credit_arm(target_arm, score - previous)

    @staticmethod
    def _elapsed_decay(elapsed_s: float) -> float:
        return math.exp(-max(0.0, float(elapsed_s)) / 30.0)

    def _build_arms(self) -> list[tuple[Any, ...]]:
        keys = self.brief["keys"] or ([*ARROWS, "Space"] if self._use_default_keys else [])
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

    def _choose(self, recommended_arms=()) -> tuple[Any, ...]:
        recommended = set(recommended_arms or ())
        total = sum(row[1] for row in self.stats.values()) + 1.0
        best, best_score = self.arms[0], float("-inf")
        for arm in self.arms:
            reward, count = self.stats.get(arm, (0.0, 0.0))
            score = (reward / count if count else 1.0) + 0.9 * math.sqrt(
                math.log(total + 1) / (count + 0.5)) + self.rng.random() * 0.02
            if arm in recommended:
                # Strategic advice is a decaying exploration prior. It can
                # improve an arm's chance without overriding learned outcomes.
                score += 0.25 / (count + 1.0)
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

    def observe(self, observation, *, reward_eligible: bool = True,
                cumulative_score: float | int | None = None,
                score_readings: tuple[float | int | None, ...] | None = None) -> None:
        """Update visual feedback and learning without advancing action selection."""
        info = observation.info
        if observation.elapsed_s < self.last_elapsed or (
                observation.elapsed_s == self.last_elapsed and not observation.last_action):
            self.reset_game(info)
        self.last_elapsed = observation.elapsed_s
        self.decay = self._elapsed_decay(observation.elapsed_s)
        self.novelty_weight = 0.35 * self.decay
        self.reselection_probability = 0.08 * self.decay
        self._selection_info = info
        gray = _gray(observation.image)
        if self.previous is None:
            difference = 0.0
            self.change_fraction = 0.0
        else:
            from agents._gcastarter.observation_tools import (
                DetectVisualChange, VisualChangeInput)
            measured = DetectVisualChange(VisualChangeInput(previous=self.previous,
                current=gray, previous_observation_id=self.previous_observation_id,
                observation_id=getattr(observation, "observation_id", None),
                timestamp_s=float(observation.elapsed_s)))
            difference = float(measured.measurements["mean_absolute_pixel_change"])
            self.change_fraction = float(measured.measurements["changed_fraction"])
        self.previous = gray
        self.previous_observation_id = getattr(observation, "observation_id", None)
        self.diff = difference
        self.recent_diffs.append(difference)
        signature = (gray[::10, ::10] // 32).astype(np.uint8).tobytes()
        novel = signature not in self.seen
        if len(self.seen) < 4000:
            self.seen.add(signature)
        readings = (cumulative_score,) if score_readings is None else tuple(score_readings)
        self._score_reward(readings, reward_eligible)
        reward = (min(difference / 6.0, 1.0) +
            (self.novelty_weight if novel else 0.0))
        if reward_eligible:
            self._credit(reward)

    def select_action(self, *, recommended_arms=()) -> dict[str, Any]:
        """Advance exploration and return one new CPU proposal."""
        if (self.arm is None or self.arm_age >= 4 or
                self.rng.random() < self.reselection_probability):
            self.arm = self._choose(recommended_arms)
            self.arm_age = 0
        else:
            self.arm_age += 1
        self.last_kind = "arm"
        return self._action(self._selection_info, self.arm)

    def step(self, observation, *, reward_eligible: bool = True) -> dict[str, Any]:
        """Compatibility API for callers that observe and select each tick."""
        self.observe(observation, reward_eligible=reward_eligible)
        return self.select_action()

    def _credit(self, reward: float) -> None:
        if self.arm is None:
            return
        self._credit_arm(self.arm, reward)

    def _credit_arm(self, arm: tuple[Any, ...], reward: float) -> None:
        row = self.stats.setdefault(arm, [0.0, 0.0])
        row[0] = row[0] * 0.92 + reward
        row[1] = row[1] * 0.92 + 1.0

