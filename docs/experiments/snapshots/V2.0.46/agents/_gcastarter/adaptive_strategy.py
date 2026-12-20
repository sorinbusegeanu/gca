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
from pathlib import Path
from typing import Any, Mapping

import requests

from agents.gamescaling import _image_url, _normalize_endpoint


STRATEGIES = ("cpu", "vlm", "hybrid", "repetition")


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
                 timeout_s: float = 8.0, prompt_variant: str = "B"):
        self.url = _normalize_endpoint(endpoint)
        self.model = str(model)
        self.api_key = api_key
        self.timeout_s = float(timeout_s)
        self.prompt_variant = str(prompt_variant).upper()
        config_path = (Path(__file__).resolve().parent / "prompt_profiles"
                       / f"agent57_{self.prompt_variant}.json")
        self.prompt_config = json.loads(config_path.read_text(encoding="utf-8"))
        schema_path = config_path.parent / self.prompt_config["schema_file"]
        self.response_schema = json.loads(schema_path.read_text(encoding="utf-8"))
        self.game_name = "the game"
        self.game_rules = ""
        self.debug_writer = None

    def set_game_context(self, game_name: str, game_rules: str) -> None:
        self.game_name = str(game_name or "the game")
        self.game_rules = str(game_rules or "")

    @staticmethod
    def _parse_response(text: str) -> tuple[float | None, float, str] | None:
        text = str(text or "").strip()
        match = re.search(r"\{.*\}", text, flags=re.DOTALL)
        if match is None:
            return None
        try:
            value = json.loads(match.group(0))
            score, confidence = value.get("score"), float(value.get("confidence", 0))
            visible_text = str(value.get("visible_text") or "").strip()
        except (json.JSONDecodeError, AttributeError, TypeError, ValueError):
            return None
        if (score is not None and (not isinstance(score, (int, float)) or isinstance(score, bool) or
                not math.isfinite(float(score)))):
            return None
        if (not math.isfinite(confidence) or not 0.0 <= confidence <= 1.0 or confidence < 0.7):
            return None
        if score is None:
            return None, confidence, visible_text
        if not visible_text:
            return None
        visible_values = re.findall(r"-?\d[\d,]*(?:\.\d+)?", visible_text)
        if not any(float(number.replace(",", "")) == float(score)
                   for number in visible_values):
            return None
        return float(score), confidence, visible_text

    def _read(self, image_bytes: bytes, captured_at: float, observation_id: str | None = None,
              episode_id: str | None = None) -> ScoreReading:
        request_id = uuid.uuid4().hex
        system_prompt = str(self.prompt_config["system_prompt"])
        user_prompt = str(self.prompt_config["user_prompt_template"])
        user_prompt = user_prompt.replace("{game_name}", self.game_name).replace(
            "{game_rules}", self.game_rules)
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        request_body = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": [
                    {"type": "text", "text": user_prompt},
                    {"type": "image_url", "image_url": {"url": _image_url(image_bytes)}},
                ]},
            ],
            "temperature": 0,
            "max_tokens": int(self.prompt_config.get("max_tokens", 128)),
            "chat_template_kwargs": {"enable_thinking": False},
            "response_format": {"type": "json_schema", "json_schema": {
                "name": "gcastarter_agent57_score", "strict": True,
                "schema": self.response_schema}},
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
                "status": "valid" if parsed is not None else "invalid",
                "raw_text": text, "parsed": parsed is not None,
                "validation": parsed is not None})
            self.debug_writer.submit_event("score.extracted", {
                "score": reading.score, "confidence": reading.confidence,
                "visible_text": reading.visible_text, "captured_at": reading.captured_at,
                "status": "valid" if parsed is not None else "missing"},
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

    def __init__(self, *, score_reader: VisibleScoreReader | None, seed: int = 7,
                 selection_window_s: float | None = None,
                 reward_history_s: float | None = None,
                 score_interval_s: float | None = None):
        self.score_reader = score_reader
        self.window_s = self.WINDOW_S if selection_window_s is None else float(selection_window_s)
        self.reward_history_s = (self.REWARD_WINDOW_S if reward_history_s is None
                                 else float(reward_history_s))
        self.score_interval_s = (self.SCORE_INTERVAL_S if score_interval_s is None
                                 else float(score_interval_s))
        if self.window_s <= 0 or self.reward_history_s <= 0 or self.score_interval_s <= 0:
            raise ValueError("Agent57 timing parameters must be positive")
        self.seed = int(seed)
        self.rng = random.Random(self.seed)
        self.trace_writer = None
        self.debug_writer = None
        self._debug_episode_id: str | None = None
        self._debug_observation_id: str | None = None
        self._debug_request_id: str | None = None
        self._debug_elapsed_s = 0.0
        self._last_replay_context: dict[str, Any] = {}
        self.reset(0.0)

    def _emit(self, event_type: str, payload: Mapping[str, Any], elapsed_s: float) -> None:
        writer = self.trace_writer
        if writer is not None:
            writer.emit(event_type, dict(payload), elapsed_s=elapsed_s, critical=False)

    def set_debug_context(self, *, episode_id: str | None = None,
                          observation_id: str | None = None,
                          request_id: str | None = None,
                          elapsed_s: float | None = None) -> None:
        self._debug_episode_id = episode_id
        self._debug_observation_id = observation_id
        self._debug_request_id = request_id
        if elapsed_s is not None:
            self._debug_elapsed_s = float(elapsed_s)

    def _emit_debug(self, event_type: str, payload: Mapping[str, Any], elapsed_s: float, *,
                    episode_id: str | None = None, observation_id: str | None = None,
                    request_id: str | None = None, action_id: str | None = None) -> None:
        if self.debug_writer is not None:
            self.debug_writer.submit_event(event_type, dict(payload), elapsed_s=elapsed_s,
                episode_id=episode_id or self._debug_episode_id,
                observation_id=observation_id or self._debug_observation_id,
                request_id=request_id or self._debug_request_id, action_id=action_id)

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
        self._last_replay_context = {}

    def _prune(self, now: float) -> None:
        cutoff = float(now) - self.reward_history_s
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
        previous_strategy = self.current_strategy
        if self.debug_writer is None:
            strategy = max(STRATEGIES, key=lambda name: (
                self._ucb(name, now), self.rng.random()))
            ucb_values = accumulated = counts_before = means = bonuses = None
        else:
            ucb_values = {name: self._ucb(name, now) for name in STRATEGIES}
            accumulated = {name: sum(reward for _at, reward in self.reward_history[name])
                           for name in STRATEGIES}
            counts_before = {name: len(self.selection_history[name]) for name in STRATEGIES}
            means = {name: accumulated[name] / counts_before[name] if counts_before[name]
                     else 0.0 for name in STRATEGIES}
            bonuses = {name: (None if math.isinf(ucb_values[name]) else
                        ucb_values[name] - means[name]) for name in STRATEGIES}
            strategy = max(STRATEGIES, key=lambda name: (ucb_values[name], self.rng.random()))
        self.current_strategy = strategy
        self._next_choice_at = now + self.window_s
        self.selection_history[strategy].append(now)
        self._active_interval = {"strategy": strategy, "start": now,
            "end": None, "actions": []}
        self._emit("gcastarter.adaptive_strategy", {"state": "selected",
            "strategy": strategy, "window_s": self.window_s}, now)
        if self.debug_writer is not None:
            self._emit_debug("agent57.strategy_selected", {
                "previous_strategy": previous_strategy, "new_strategy": strategy,
                "selection_count_per_strategy": {name: len(self.selection_history[name])
                                                  for name in STRATEGIES},
                "accumulated_reward_per_strategy": accumulated,
                "mean_reward_per_strategy": means,
                "ucb_exploration_bonus_per_strategy": bonuses,
                "ucb_value_per_strategy": {name: ("infinity" if math.isinf(value) else value)
                                           for name, value in ucb_values.items()},
                "window_s": self.window_s}, now)
        return strategy

    def record_action(self, now: float, action: Mapping[str, Any] | None,
                      strategy: str | None = None, *,
                      action_id: str | None = None) -> bool:
        if action is None:
            return False
        if str(action.get("action", "")) in {"skip", "wait"}:
            return False
        intervals = list(self.intervals)
        if self._active_interval is not None:
            intervals.append(self._active_interval)
        for interval in reversed(intervals):
            if (float(interval["start"]) <= float(now) and
                    (interval.get("end") is None or float(now) < float(interval["end"])) and
                    (strategy is None or interval["strategy"] == strategy)):
                interval["actions"].append((float(now), deepcopy(dict(action))))
                if self.debug_writer is not None:
                    interval.setdefault("action_refs", []).append({"action_id": action_id,
                        "at": float(now)})
                return True
        return False

    def record_reward(self, strategy: str, reward: float, *, at: float,
                      attribution: Mapping[str, Any] | None = None) -> None:
        debug_enabled = self.debug_writer is not None
        attribution = dict(attribution or {}) if debug_enabled else {}
        current = attribution.get("current_score_reading") if debug_enabled else {}
        current = current if isinstance(current, Mapping) else {}
        overlap_rows = attribution.get("overlapping_strategy_intervals") or ()
        action_id = next((item for row in overlap_rows if isinstance(row, Mapping)
            for item in row.get("action_ids", ()) if item), None) if debug_enabled else None
        if strategy not in self.reward_history or not math.isfinite(float(reward)):
            if debug_enabled:
                self._emit_debug("agent57.reward_recorded", {"strategy": strategy,
                    "reward": reward, "recorded": False,
                    "skipped_reason": "unknown_strategy_or_nonfinite_reward",
                    "attribution": attribution}, float(at),
                    observation_id=current.get("observation_id"),
                    request_id=current.get("request_id"), action_id=action_id)
            return
        self.reward_history[strategy].append((float(at), float(reward)))
        if debug_enabled:
            self._emit_debug("agent57.reward_recorded", {"strategy": strategy,
                "reward": float(reward), "recorded": True, "attribution": attribution},
                float(at), observation_id=current.get("observation_id"),
                request_id=current.get("request_id"), action_id=action_id)

    @staticmethod
    def _score_debug_value(reading: ScoreReading | None) -> dict[str, Any] | None:
        if reading is None:
            return None
        return {"score": reading.score, "confidence": reading.confidence,
            "captured_at": reading.captured_at, "visible_text": reading.visible_text,
            "request_id": reading.request_id, "observation_id": reading.observation_id}

    def record_score(self, captured_at: float, score: float | None,
                     confidence: float, *, request_id: str | None = None,
                     observation_id: str | None = None,
                     visible_text: str | None = None) -> None:
        captured_at = float(captured_at)
        debug_enabled = self.debug_writer is not None
        if (score is None or isinstance(score, bool) or
                not math.isfinite(float(score)) or not math.isfinite(float(confidence)) or
                not 0.7 <= float(confidence) <= 1.0):
            if debug_enabled:
                self._emit_debug("agent57.reward_attribution", {
                    "previous_score_reading": self._score_debug_value(self.previous_score),
                    "current_score_reading": {"score": score, "confidence": confidence,
                        "captured_at": captured_at, "request_id": request_id,
                        "observation_id": observation_id, "visible_text": visible_text},
                    "score_delta": None, "overlapping_strategy_intervals": [],
                    "reward_by_strategy": {}, "skipped_reason": "score_missing_or_unreliable"},
                    captured_at, observation_id=observation_id, request_id=request_id)
            return
        current = ScoreReading(captured_at, float(score), float(confidence), visible_text,
            request_id=request_id, observation_id=observation_id)
        previous = self.previous_score
        self.previous_score = current
        if previous is None:
            if debug_enabled:
                self._emit_debug("agent57.reward_attribution", {
                    "previous_score_reading": None,
                    "current_score_reading": self._score_debug_value(current),
                    "score_delta": None, "overlapping_strategy_intervals": [],
                    "reward_by_strategy": {}, "skipped_reason": "no_previous_score_baseline"},
                    captured_at, observation_id=observation_id, request_id=request_id)
            return
        if captured_at <= previous.captured_at:
            if debug_enabled:
                self._emit_debug("agent57.reward_attribution", {
                    "previous_score_reading": self._score_debug_value(previous),
                    "current_score_reading": self._score_debug_value(current),
                    "score_delta": None, "overlapping_strategy_intervals": [],
                    "reward_by_strategy": {}, "skipped_reason": "score_capture_not_newer"},
                    captured_at, observation_id=observation_id, request_id=request_id)
            return
        reward = current.score - previous.score  # type: ignore[operator]
        spans = list(self.intervals)
        if self._active_interval is not None:
            spans.append({**self._active_interval, "end": captured_at})
        overlaps: list[tuple[dict[str, Any], float, list[dict[str, Any]]]] = []
        overlap_debug: list[dict[str, Any]] = []
        for interval in spans:
            start = max(previous.captured_at, float(interval["start"]))
            interval_end = interval.get("end")
            end = min(captured_at, captured_at if interval_end is None else float(interval_end))
            if end > start:
                actions = [action for action_at, action in interval["actions"]
                           if previous.captured_at <= action_at <= current.captured_at]
                if debug_enabled:
                    action_ids = [ref.get("action_id") for ref in interval.get("action_refs", ())
                        if previous.captured_at <= float(ref.get("at", -1)) <= current.captured_at]
                    overlap_debug.append({"strategy": interval["strategy"],
                        "start": float(interval["start"]), "end": end,
                        "overlap_duration_s": end - start, "actions": actions,
                        "action_ids": action_ids})
                if actions:
                    overlaps.append((interval, end - start, actions))
        total = sum(duration for _, duration, _ in overlaps)
        if total <= 0:
            if debug_enabled:
                self._emit_debug("agent57.reward_attribution", {
                    "previous_score_reading": self._score_debug_value(previous),
                    "current_score_reading": self._score_debug_value(current),
                    "score_delta": reward, "overlapping_strategy_intervals": overlap_debug,
                    "reward_by_strategy": {}, "skipped_reason": "no_overlapping_confirmed_actions"},
                    captured_at, observation_id=observation_id, request_id=request_id)
            return
        reward_by_strategy: dict[str, float] = {}
        positive_sequences = []
        for interval, duration, actions in overlaps:
            attributed = reward * duration / total
            strategy = interval["strategy"]
            if debug_enabled:
                reward_by_strategy[strategy] = reward_by_strategy.get(strategy, 0.0) + attributed
                attribution = {"previous_score_reading": self._score_debug_value(previous),
                    "current_score_reading": self._score_debug_value(current),
                    "score_delta": reward, "overlapping_strategy_intervals": overlap_debug,
                    "reward_by_strategy": {strategy: attributed}, "skipped_reason": None}
                self.record_reward(strategy, attributed, at=captured_at, attribution=attribution)
            else:
                self.record_reward(strategy, attributed, at=captured_at)
            if attributed > 0:
                sequence = {"reward": attributed, "actions": actions, "at": captured_at}
                action_ids = [ref.get("action_id") for ref in interval.get("action_refs", ())
                    if previous.captured_at <= float(ref.get("at", -1)) <= current.captured_at]
                if self.debug_writer is not None:
                    sequence.update(sequence_id=uuid.uuid4().hex, action_ids=action_ids,
                                    strategy=strategy)
                self.positive_sequences.append(sequence)
                self._replay_sequence_index = len(self.positive_sequences) - 1
                self._replay_action_index = 0
                if debug_enabled:
                    positive_sequences.append(sequence)
        if debug_enabled:
            self._emit_debug("agent57.reward_attribution", {
                "previous_score_reading": self._score_debug_value(previous),
                "current_score_reading": self._score_debug_value(current),
                "score_delta": reward, "overlapping_strategy_intervals": overlap_debug,
                "reward_by_strategy": reward_by_strategy, "skipped_reason": None},
                captured_at, observation_id=observation_id, request_id=request_id)
        for sequence in positive_sequences:
            action_ids = sequence.get("action_ids", [])
            self._emit_debug("agent57.sequence_registered", {
                "sequence_id": sequence.get("sequence_id"), "strategy": sequence.get("strategy"),
                "stored_action_sequence": sequence["actions"], "action_ids": action_ids,
                "associated_reward": sequence["reward"],
                "retained_sequence_count": len(self.positive_sequences)}, captured_at,
                observation_id=observation_id, request_id=request_id,
                action_id=action_ids[0] if action_ids else None)

    def replay_action(self) -> dict[str, Any] | None:
        if not self.positive_sequences:
            self._last_replay_context = {"available": False,
                "reason": "no_positive_reward_sequences"}
            self._emit_debug("agent57.replay_action", {"available": False,
                "reason": self._last_replay_context["reason"], "retained_sequence_count": 0},
                self._debug_elapsed_s)
            return None
        sequences = list(self.positive_sequences)
        self._replay_sequence_index %= len(sequences)
        sequence_index = self._replay_sequence_index
        sequence = sequences[sequence_index]
        actions = sequence["actions"]
        if not actions:
            self._last_replay_context = {"available": False, "reason": "selected_sequence_empty"}
            self._emit_debug("agent57.replay_action", {"available": False,
                "reason": self._last_replay_context["reason"],
                "retained_sequence_count": len(sequences)}, self._debug_elapsed_s)
            return None
        action_index = self._replay_action_index % len(actions)
        action = deepcopy(actions[action_index])
        action_ids = sequence.get("action_ids", ())
        source_action_id = action_ids[action_index] if action_index < len(action_ids) else None
        self._last_replay_context = {"available": True,
            "sequence_id": sequence.get("sequence_id"), "source_action_id": source_action_id,
            "strategy": sequence.get("strategy"), "sequence_index": sequence_index,
            "action_index": action_index, "associated_reward": sequence["reward"]}
        self._emit_debug("agent57.replay_action", {"available": True, "reason": None,
            **self._last_replay_context, "retained_sequence_count": len(sequences),
            "selected_action": action, "source_action_id": source_action_id},
            self._debug_elapsed_s, action_id=source_action_id)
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
        self._next_score_at = captured_at + self.score_interval_s
        self._emit("gcastarter.score_observation", {"state": "started",
            "observation_id": getattr(observation, "observation_id", None)}, captured_at)
        try:
            score_read = self.score_reader.read(image_bytes, captured_at,
                getattr(observation, "observation_id", None),
                getattr(observation, "episode_id", None))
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
                self.record_score(reading.captured_at, reading.score, reading.confidence,
                    request_id=reading.request_id, observation_id=reading.observation_id,
                    visible_text=reading.visible_text)

    async def close(self) -> None:
        tasks = list(self._score_tasks)
        self._score_tasks.clear()
        for task in tasks:
            if not task.done():
                task.cancel()
        if tasks:
            await asyncio.gather(*tasks, return_exceptions=True)
