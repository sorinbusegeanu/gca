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
OPENERS = ["click_center", "click_lower_center", "Space", "Enter",
            "click_blobs", "Space+click", "r", "any"]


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
        self._selection_mode = "arm"
        self._selection_info: Mapping[str, Any] = {}
        self._selection_gray: np.ndarray | None = None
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

    def observe(self, observation, *, reward_eligible: bool = True) -> None:
        """Update visual feedback and learning without advancing action selection."""
        info = observation.info
        if observation.elapsed_s < self.last_elapsed or (
                observation.elapsed_s == self.last_elapsed and not observation.last_action):
            self.reset_game(info)
        self.last_elapsed = observation.elapsed_s
        self._selection_info = info
        dropped = (observation.last_action or {}).get("dropped", [])
        if any(item.get("code") in ("reload", "relaunch") for item in dropped) and self.restarts < 3:
            self.restarts += 1
            self.static_run, self.opener_index = 0, 0
        self.t += 1
        gray = _gray(observation.image)
        self._selection_gray = gray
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
                self._selection_mode = "opener"
            else:
                self._selection_mode = "skip"
            return
        reward = min(difference / 6.0, 1.0) + (0.35 if novel else 0.0)
        if reward_eligible:
            self._credit(reward)

        self._selection_mode = "arm"

    def select_action(self, *, recommended_arms=()) -> dict[str, Any]:
        """Advance exploration and return one new CPU proposal."""
        if self._selection_mode == "opener":
            self.last_kind = "opener"
            return self._opener(self._selection_info, self._selection_gray)
        if self._selection_mode == "skip":
            self.last_kind = "skip"
            return {"action": "skip"}
        self.arm_age += 1
        if self.arm is None or self.arm_age >= 4 or self.rng.random() < 0.08:
            self.arm = self._choose(recommended_arms)
            self.arm_age = 0
            self.last_kind = "arm"
            return self._action(self._selection_info, self.arm)
        self.last_kind = "skip"
        return {"action": "skip"}

    def step(self, observation, *, reward_eligible: bool = True) -> dict[str, Any]:
        """Compatibility API for callers that observe and select each tick."""
        self.observe(observation, reward_eligible=reward_eligible)
        return self.select_action()

    def _credit(self, reward: float) -> None:
        if self.arm is None:
            return
        row = self.stats.setdefault(self.arm, [0.0, 0.0])
        row[0] = row[0] * 0.92 + reward
        row[1] = row[1] * 0.92 + 1.0

