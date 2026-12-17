"""Optional score-driven strategy selection for GCA Starter.

The controller uses visible screenshot score deltas as sparse extrinsic rewards.
Inference is requested asynchronously and never blocks action selection.
"""

from __future__ import annotations

import asyncio
from collections import deque
from copy import deepcopy
from dataclasses import dataclass
import json
import math
import random
import re
import time
import uuid
from typing import Any, Mapping

import requests

from agents._gcastarter.qwen_adapter import image_url as _image_url, normalize_endpoint as _normalize_endpoint


STRATEGIES = ("cpu", "vlm", "hybrid", "repetition")

SCORE_SYSTEM_PROMPT = """You are a game score reader.

Identify the game's actual score using the screenshot,
game rules and scoring objective.

A score measures progress toward the game's scoring objective.
Distinguish the score from health, energy, ammunition,
inventory, timers and other game statistics.

Read the exact displayed score and its associated label.
Return null when the actual score cannot be identified."""

SCORE_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "score": {"anyOf": [{"type": "number"}, {"type": "null"}]},
        "confidence": {"type": "number", "minimum": 0, "maximum": 1},
        "visible_text": {"type": "string"},
    },
    "required": ["score", "confidence", "visible_text"],
    "additionalProperties": False,
}

SCORE_USER_PROMPT = """Game: {game_name}

Game rules:
{game_rules}

Identify and read the current game score from this screenshot.

Return JSON:
{{"score": number|null, "confidence": number, "visible_text": string}}"""


@dataclass(frozen=True)
class ScoreReading:
    captured_at: float
    score: float | None
    confidence: float
    visible_text: str | None = None
    request_id: str | None = None
    observation_id: str | None = None


class VisibleScoreReader:
    """Read an explicitly visible numeric game score from one screenshot."""

    def __init__(self, *, endpoint: str, model: str, api_key: str | None = None,
                 timeout_s: float = 8.0):
        self.url = _normalize_endpoint(endpoint)
        self.model = str(model)
        self.api_key = api_key
        self.timeout_s = float(timeout_s)
        self.debug_writer = None
        self.game_name = "the game"
        self.game_rules = ""

    def set_game_context(self, context: Any) -> None:
        game = getattr(context, "game", None)
        self.game_name = str(getattr(game, "game_name", None) or
            getattr(game, "game_id", None) or "the game")
        self.game_rules = str(getattr(game, "description", "") or "")

    @staticmethod
    def _parse_response(text: str) -> tuple[float, float, str] | None:
        text = str(text or "").strip()
        try:
            value = json.loads(text)
            score = value["score"]
            confidence = float(value["confidence"])
            visible_text = value["visible_text"]
        except (json.JSONDecodeError, AttributeError, KeyError, TypeError, ValueError):
            return None
        if (not isinstance(visible_text, str) or not math.isfinite(confidence) or
                not 0.0 <= confidence <= 1.0):
            return None
        visible_text = visible_text.strip()
        if score is None:
            return None, confidence, visible_text
        if (not isinstance(score, (int, float)) or isinstance(score, bool) or
                not math.isfinite(float(score)) or confidence < 0.7 or not visible_text):
            return None
        visible_values = re.findall(r"-?\d[\d,]*(?:\.\d+)?", visible_text)
        if not any(float(number.replace(",", "")) == float(score)
                   for number in visible_values):
            return None
        return float(score), confidence, visible_text

    def _read(self, image_bytes: bytes, captured_at: float, observation_id: str | None = None,
              episode_id: str | None = None) -> ScoreReading:
        request_id = uuid.uuid4().hex
        prompt = SCORE_USER_PROMPT.format(game_name=self.game_name,
            game_rules=self.game_rules)
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        request_body = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": SCORE_SYSTEM_PROMPT},
                {"role": "user", "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": _image_url(image_bytes)}},
                ]},
            ],
            "temperature": 0,
            "max_tokens": 80,
            "chat_template_kwargs": {"enable_thinking": False},
            "response_format": {"type": "json_schema", "json_schema": {
                "name": "visible_game_score", "strict": True, "schema": SCORE_SCHEMA}},
        }
        request_started = time.monotonic()
        try:
            response = requests.post(self.url, headers=headers, timeout=self.timeout_s,
                                     json=request_body)
            response.raise_for_status()
            body = response.json()
        except Exception as exc:
            if self.debug_writer is not None:
                self.debug_writer.submit(request_body, None, metadata={
                    "episode_id": episode_id, "observation_id": observation_id,
                    "request_id": request_id, "elapsed_s": captured_at,
                    "request_started_monotonic": request_started,
                    "response_arrived_monotonic": time.monotonic(),
                    "response_elapsed_s": captured_at + time.monotonic() - request_started,
                    "request_type": "score_extraction", "model": self.model,
                    "status": "failed", "error": f"{type(exc).__name__}: {exc}"[:300]})
            raise
        text = body["choices"][0]["message"]["content"]
        parsed = self._parse_response(text)
        reading = ScoreReading(float(captured_at), *(parsed or (None, 0.0, None)),
            request_id=request_id, observation_id=observation_id)
        if self.debug_writer is not None:
            elapsed = time.monotonic() - request_started
            self.debug_writer.submit(request_body, body, metadata={
                "episode_id": episode_id, "observation_id": observation_id,
                "request_id": request_id, "elapsed_s": captured_at,
                "request_started_monotonic": request_started,
                "response_arrived_monotonic": time.monotonic(),
                "response_elapsed_s": captured_at + elapsed,
                "request_type": "score_extraction", "model": self.model,
                "status": ("valid" if parsed is not None and parsed[0] is not None else
                    "abstained" if parsed is not None else "invalid"),
                "raw_text": text, "parsed": parsed is not None,
                "validation": parsed is not None})
            self.debug_writer.submit_event("score.extracted", {
                "score": reading.score, "confidence": reading.confidence,
                "visible_text": reading.visible_text, "captured_at": reading.captured_at,
                "status": "valid" if reading.score is not None else "missing"},
                elapsed_s=captured_at, episode_id=episode_id,
                observation_id=observation_id, request_id=request_id)
        return reading

    async def read(self, image_bytes: bytes, captured_at: float,
                   observation_id: str | None = None,
                   episode_id: str | None = None) -> ScoreReading:
        if self.debug_writer is None:
            return await asyncio.to_thread(self._read, bytes(image_bytes), float(captured_at),
                observation_id, episode_id)
        pending = asyncio.create_task(asyncio.to_thread(
            self._read, bytes(image_bytes), float(captured_at), observation_id, episode_id))
        try:
            return await asyncio.shield(pending)
        except asyncio.CancelledError:
            try:
                await pending
            except Exception:
                pass
            raise


class AdaptiveStrategyController:
    """Sliding-window UCB controller and delayed score reward attribution."""

    WINDOW_S = 5.0
    SCORE_INTERVAL_S = 1.5
    REWARD_WINDOW_S = 60.0
    MAX_REPLAY_SEQUENCES = 12
    MAX_CONCURRENT_SCORE_READS = 6

    def __init__(self, *, score_reader: VisibleScoreReader | None, seed: int = 7):
        self.score_reader = score_reader
        self.window_s = self.WINDOW_S
        self.seed = int(seed)
        self.rng = random.Random(self.seed)
        self.trace_writer = None
        self.reset(0.0)

    def _emit(self, event_type: str, payload: Mapping[str, Any], elapsed_s: float) -> None:
        writer = self.trace_writer
        if writer is not None:
            writer.emit(event_type, dict(payload), elapsed_s=elapsed_s, critical=False)

    def reset(self, start_t: float = 0.0) -> None:
        for task in getattr(self, "_score_tasks", {}):
            if not task.done():
                task.cancel()
        self.rng.seed(self.seed)
        self.current_strategy: str | None = None
        self._next_choice_at = float(start_t)
        self._next_score_at = float(start_t)
        self._score_tasks: dict[asyncio.Task, float] = {}
        self._score_schedule: deque[float] = deque()
        self._score_results: dict[float, ScoreReading | None] = {}
        self.previous_score: ScoreReading | None = None
        self.reward_history: dict[str, deque[tuple[float, float]]] = {
            strategy: deque() for strategy in STRATEGIES}
        self.selection_history: dict[str, deque[float]] = {
            strategy: deque() for strategy in STRATEGIES}
        self.intervals: deque[dict[str, Any]] = deque(maxlen=256)
        self._active_interval: dict[str, Any] | None = None
        self.positive_sequences: deque[dict[str, Any]] = deque(
            maxlen=self.MAX_REPLAY_SEQUENCES)
        self._replay_sequence_index = 0
        self._replay_action_index = 0

    def _prune(self, now: float) -> None:
        cutoff = float(now) - self.REWARD_WINDOW_S
        for history in (*self.reward_history.values(), *self.selection_history.values()):
            while history:
                timestamp = history[0][0] if isinstance(history[0], tuple) else history[0]
                if timestamp >= cutoff:
                    break
                history.popleft()

    def _ucb(self, strategy: str, now: float) -> float:
        self._prune(now)
        counts = {key: len(value) for key, value in self.selection_history.items()}
        if counts[strategy] == 0:
            return float("inf")
        total = max(1, sum(counts.values()))
        rewards = [reward for _at, reward in self.reward_history[strategy]]
        mean = sum(rewards) / counts[strategy] if rewards else 0.0
        return mean + 1.4 * math.sqrt(math.log(total + 1.0) / counts[strategy])

    def select_strategy(self, now: float) -> str:
        now = float(now)
        if self.current_strategy is not None and now < self._next_choice_at:
            return self.current_strategy
        if self._active_interval is not None:
            self._active_interval["end"] = now
            self.intervals.append(self._active_interval)
        strategy = max(STRATEGIES, key=lambda name: (
            self._ucb(name, now), self.rng.random()))
        self.current_strategy = strategy
        self._next_choice_at = now + self.window_s
        self.selection_history[strategy].append(now)
        self._active_interval = {"strategy": strategy, "start": now,
            "end": None, "actions": []}
        self._emit("gcastarter.adaptive_strategy", {"state": "selected",
            "strategy": strategy, "window_s": self.window_s}, now)
        return strategy

    def record_action(self, now: float, action: Mapping[str, Any] | None,
                      strategy: str | None = None) -> None:
        if action is None:
            return
        if str(action.get("action", "")) in {"skip", "wait"}:
            return
        intervals = list(self.intervals)
        if self._active_interval is not None:
            intervals.append(self._active_interval)
        for interval in reversed(intervals):
            if (float(interval["start"]) <= float(now) and
                    (interval.get("end") is None or float(now) < float(interval["end"])) and
                    (strategy is None or interval["strategy"] == strategy)):
                interval["actions"].append((float(now), deepcopy(dict(action))))
                return

    def record_reward(self, strategy: str, reward: float, *, at: float) -> None:
        if strategy not in self.reward_history or not math.isfinite(float(reward)):
            return
        self.reward_history[strategy].append((float(at), float(reward)))

    def record_score(self, captured_at: float, score: float | None,
                     confidence: float) -> None:
        captured_at = float(captured_at)
        if (score is None or isinstance(score, bool) or
                not math.isfinite(float(score)) or not math.isfinite(float(confidence)) or
                not 0.7 <= float(confidence) <= 1.0):
            return
        current = ScoreReading(captured_at, float(score), float(confidence))
        previous = self.previous_score
        self.previous_score = current
        if previous is None or captured_at <= previous.captured_at:
            return
        reward = current.score - previous.score  # type: ignore[operator]
        spans = list(self.intervals)
        if self._active_interval is not None:
            spans.append({**self._active_interval, "end": captured_at})
        overlaps: list[tuple[dict[str, Any], float, list[dict[str, Any]]]] = []
        for interval in spans:
            start = max(previous.captured_at, float(interval["start"]))
            interval_end = interval.get("end")
            end = min(captured_at, captured_at if interval_end is None else float(interval_end))
            if end > start:
                actions = [action for action_at, action in interval["actions"]
                           if previous.captured_at <= action_at <= current.captured_at]
                if actions:
                    overlaps.append((interval, end - start, actions))
        total = sum(duration for _, duration, _ in overlaps)
        if total <= 0:
            return
        for interval, duration, actions in overlaps:
            attributed = reward * duration / total
            self.record_reward(interval["strategy"], attributed, at=captured_at)
            if attributed > 0:
                self.positive_sequences.append({"reward": attributed,
                    "actions": actions, "at": captured_at})
                self._replay_sequence_index = len(self.positive_sequences) - 1
                self._replay_action_index = 0

    def replay_action(self) -> dict[str, Any] | None:
        if not self.positive_sequences:
            return None
        sequences = list(self.positive_sequences)
        self._replay_sequence_index %= len(sequences)
        actions = sequences[self._replay_sequence_index]["actions"]
        if not actions:
            return None
        action = deepcopy(actions[self._replay_action_index % len(actions)])
        self._replay_action_index += 1
        if self._replay_action_index >= len(actions):
            self._replay_action_index = 0
            self._replay_sequence_index = (self._replay_sequence_index + 1) % len(sequences)
        return action

    def maybe_request_score(self, observation, image_bytes: bytes) -> None:
        if (self.score_reader is None or
                len(self._score_tasks) >= self.MAX_CONCURRENT_SCORE_READS):
            return
        captured_at = float(observation.t)
        if captured_at < self._next_score_at:
            return
        self._next_score_at = captured_at + self.SCORE_INTERVAL_S
        self._emit("gcastarter.score_observation", {"state": "started",
            "observation_id": getattr(observation, "observation_id", None)}, captured_at)
        try:
            score_read = self.score_reader.read(image_bytes, captured_at,
                getattr(observation, "observation_id", None), getattr(observation, "episode_id", None))
        except TypeError:
            score_read = self.score_reader.read(image_bytes, captured_at)
        task = asyncio.create_task(score_read)
        self._score_tasks[task] = captured_at
        self._score_schedule.append(captured_at)

        def complete(finished: asyncio.Task) -> None:
            task_capture_time = self._score_tasks.pop(finished, None)
            if task_capture_time is None:
                return
            try:
                reading = finished.result()
            except asyncio.CancelledError:
                return
            except Exception as exc:
                self._emit("gcastarter.score_observation", {"state": "failed",
                    "error_type": type(exc).__name__}, task_capture_time)
                self._score_results[task_capture_time] = None
                self._flush_score_readings()
                return
            self._emit("gcastarter.score_observation", {"state": (
                "completed" if reading.score is not None else "missing"),
                "score": reading.score, "confidence": reading.confidence,
                "evidence_verified": reading.visible_text is not None,
                "visible_text": reading.visible_text,
                "request_id": reading.request_id,
                "observation_id": reading.observation_id,
                "capture_t": reading.captured_at}, task_capture_time)
            self._score_results[task_capture_time] = reading
            self._flush_score_readings()

        task.add_done_callback(complete)

    def _flush_score_readings(self) -> None:
        while self._score_schedule and self._score_schedule[0] in self._score_results:
            captured_at = self._score_schedule.popleft()
            reading = self._score_results.pop(captured_at)
            if reading is not None:
                self.record_score(reading.captured_at, reading.score, reading.confidence)

    async def close(self) -> None:
        tasks = list(self._score_tasks)
        self._score_tasks.clear()
        for task in tasks:
            if not task.done():
                task.cancel()
        if tasks:
            await asyncio.gather(*tasks, return_exceptions=True)
