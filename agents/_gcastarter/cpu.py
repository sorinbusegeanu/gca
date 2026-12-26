"""CPU exploration primitives for GCA Starter."""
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


def _parse_brief(text: str, *, viewport: tuple[int, int] | None = None) -> dict[str, Any]:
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
    mouse_buttons = []
    if re.search(r"\b(?:right[ -]mouse(?: button)?|rmb|secondary mouse button)\b", low):
        mouse_buttons.append("right")
    if re.search(r"\b(?:middle[ -]mouse(?: button)?|mmb|middle button)\b", low):
        mouse_buttons.append("middle")
    if re.search(r"\b(?:left[ -]mouse(?: button)?|lmb|primary mouse button)\b", low):
        mouse_buttons.append("left")
    if mouse and not mouse_buttons:
        mouse_buttons.append("left")
    mouse_targets: list[tuple[float, float]] = []
    coordinate_pattern = re.compile(
        r"\b(?:click|tap|aim|point|move|target|fire|shoot|attack)(?:\s+the\s+cursor)?\s+"
        r"(?:at|to|toward|towards)\s*[(\[]?\s*"
        r"([0-9]+(?:\.[0-9]+)?)\s*[,; ]\s*"
        r"([0-9]+(?:\.[0-9]+)?)\s*[)\]]?", re.I)
    for match in coordinate_pattern.finditer(text):
        x, y = (float(match.group(1)), float(match.group(2)))
        if x <= 1.0 and y <= 1.0:
            point = (x, y)
        elif viewport and viewport[0] > 0 and viewport[1] > 0 and \
                0 <= x < viewport[0] and 0 <= y < viewport[1]:
            point = (x / viewport[0], y / viewport[1])
        else:
            continue
        if point not in mouse_targets:
            mouse_targets.append(point)
    if mouse_targets:
        mouse = True
    return {"keys": list(dict.fromkeys(keys)), "mouse": mouse,
            "mouse_buttons": mouse_buttons, "mouse_targets": mouse_targets,
            "fire": bool(re.search(
            r"hold (?:down )?the (?:(?:left|right) )?mouse|hold the (?:left|right)|"
            r"continuously|fire", low))}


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
        self.last_score_source_timestamp: float | None = None
        self._suspect_score_value: float | None = None
        self._suspect_score_count = 0
        self._suspect_score_values: list[dict[str, Any]] = []
        if not hasattr(self, "_score_debug_events"):
            self._score_debug_events = []
        self.seen: set[bytes] = set()
        self.arm: tuple[Any, ...] | None = None
        self.arm_age = 0
        self._failure_excluded_arms: set[tuple[Any, ...]] = set()
        self._failure_context_by_arm: dict[tuple[Any, ...], Any] = {}
        self._action_signatures: dict[tuple[Any, ...], Any] = {}
        self._selection_context_id: Any = None
        self.failure_evidence = deque(maxlen=128)
        self._strategic_recommendation_attempted: set[tuple[Any, ...]] = set()
        self.stats: dict[tuple[Any, ...], list[float]] = {}
        # stats[arm] is [decayed reward total, execution attempt count]. Reward
        # observations do not change the exploration count.
        self._execution_attempt_ids: set[str] = set()
        self.execution_counts: dict[tuple[Any, ...], float] = {}
        self._execution_reward_components: dict[str, dict[str, Any]] = {}
        self.recent_diffs = deque(maxlen=12)
        self.diff = 0.0
        self.change_fraction = 0.0
        self.decay = 1.0
        self.novelty_weight = 0.35
        self.reselection_probability = 0.08
        self._selection_info: Mapping[str, Any] = {}
        self._last_selection_details: dict[str, Any] = {}
        self.rng = random.Random(self.seed)
        self._use_default_keys = allowed_keys is None
        viewport = (int((info or {}).get("width", 1600)),
                    int((info or {}).get("height", 1000)))
        self.brief = _parse_brief(" ".join((str((info or {}).get("controls") or ""),
                                             str((info or {}).get("description") or ""))),
                                  viewport=viewport)
        if allowed_keys is not None:
            self.brief["keys"] = sorted({str(key) for key in allowed_keys})
        if allow_mouse is not None:
            self.brief["mouse"] = bool(allow_mouse)
        self.arms = self._build_arms()
        self.last_kind = "skip"

    def reset_score_baseline(self, *, reason: str = "unspecified",
                             source_observation_id: str | None = None,
                             source_timestamp_s: float | None = None,
                             previous_score: float | None = None) -> None:
        """Use the next valid OCR score as a fresh game-score baseline."""
        previous = self.last_cumulative_score if previous_score is None else previous_score
        self.last_cumulative_score = None
        self.last_score_source_timestamp = None
        self._suspect_score_value = None
        self._suspect_score_count = 0
        self._suspect_score_values = []
        self._score_debug_events.append({"event_type": "gcastarter.score_baseline_reset",
            "reason": str(reason), "previous_score": previous,
            "source_observation_id": source_observation_id,
            "source_timestamp_s": source_timestamp_s})

    def set_context(self, context_id: Any) -> None:
        """Set the gameplay context used to scope direct failure exclusions."""
        self._selection_context_id = context_id

    def set_action_signatures(self, signatures: Mapping[tuple[Any, ...], Any]) -> None:
        """Provide current executable semantics for script candidates."""
        self._action_signatures = {arm: signature for arm, signature in signatures.items()
            if isinstance(arm, tuple) and signature is not None}

    @staticmethod
    def _semantic_action_signatures(signature: Any) -> set[Any]:
        """Return per-step input identities, ignoring duration and other steps."""
        def canonical(step: Any) -> Any | None:
            if not isinstance(step, (tuple, list)):
                return None
            if len(step) == 5 and step[0] == "action":
                return ("action", tuple(sorted(step[1] or ())), tuple(sorted(step[2] or ())),
                    tuple(step[3]) if isinstance(step[3], (tuple, list)) else None,
                    int(step[4] or 0))
            if len(step) < 4:
                return None
            keys, buttons, position, wheel = step[:4]
            if not isinstance(keys, (tuple, list)) or not isinstance(buttons, (tuple, list)):
                return None
            if not all(isinstance(item, str) for item in (*keys, *buttons)):
                return None
            if position is not None and not (isinstance(position, (tuple, list)) and
                    len(position) == 2 and all(isinstance(value, (int, float))
                        for value in position)):
                return None
            try:
                return ("action", tuple(sorted(keys)), tuple(sorted(buttons)),
                    tuple(float(value) for value in position) if position is not None else None,
                    int(wheel or 0))
            except (TypeError, ValueError, OverflowError):
                return None

        if isinstance(signature, (tuple, list)):
            single = canonical(signature)
            if single is not None:
                return {single}
            values = {item for step in signature
                if (item := canonical(step)) is not None}
            if values:
                return values
        try:
            hash(signature)
        except TypeError:
            return set()
        return {signature} if signature is not None else set()

    def reset_recommendation_attempts(self) -> None:
        """Give recommendations from a new response batch a fresh opportunity."""
        self._strategic_recommendation_attempted.clear()

    def record_execution_attempt(self, execution_id: str,
                                 arm: tuple[Any, ...]) -> bool:
        """Count a high-level script invocation once for UCB exploration."""
        execution_id = str(execution_id or "")
        if not execution_id or arm not in self.arms or execution_id in self._execution_attempt_ids:
            return False
        self._execution_attempt_ids.add(execution_id)
        self.execution_counts[arm] = self.execution_counts.get(arm, 0.0) + 1.0
        return True

    def add_observed_controls(self, text: str, *, viewport: tuple[int, int],
                              allowed_keys: set[str], allow_mouse: bool) -> list[tuple[Any, ...]]:
        """Add game-discovered control semantics without resetting learned arms."""
        parsed = _parse_brief(str(text or ""), viewport=viewport)
        allowed = {str(key).casefold(): str(key) for key in allowed_keys}
        discovered_keys = [allowed[key.casefold()] for key in parsed["keys"]
            if key.casefold() in allowed]
        before = set(self.arms)
        self.brief["keys"] = list(dict.fromkeys([*self.brief.get("keys", ()), *discovered_keys]))
        if allow_mouse and parsed["mouse"]:
            self.brief["mouse"] = True
            self.brief["mouse_buttons"] = list(dict.fromkeys([
                *self.brief.get("mouse_buttons", ()), *parsed["mouse_buttons"]]))
            self.brief["mouse_targets"] = list(dict.fromkeys([
                *self.brief.get("mouse_targets", ()), *parsed["mouse_targets"]]))
            self.brief["fire"] = bool(self.brief.get("fire") or parsed["fire"])
        new_arms = self._build_arms()
        if allow_mouse and parsed["fire"] and parsed["mouse_targets"]:
            buttons = parsed["mouse_buttons"] or ["left"]
            movement = [key for key in self.brief["keys"] if key in ARROWS or key in WASD]
            for target in parsed["mouse_targets"]:
                for button in buttons:
                    new_arms.append(("fire", target) if button == "left" else
                        ("fire", target, button))
                    for key in movement:
                        new_arms.append(("firekey", (*target, key)) if button == "left" else
                            ("firekey", (*target, key), button))
        self.arms = list(dict.fromkeys([*self.arms, *new_arms]))
        return [arm for arm in self.arms if arm not in before]

    def take_score_debug_events(self) -> tuple[dict[str, Any], ...]:
        events, self._score_debug_events = tuple(self._score_debug_events), []
        return events

    def _score_reward(self, readings, reward_eligible: bool, *,
                      reward_weight: float | None = None) -> None:
        """Credit score deltas only when one verified invocation overlaps the interval."""
        for reading in readings:
            if isinstance(reading, Mapping):
                cumulative_score = reading.get("value")
                source_timestamp = reading.get("source_timestamp_s")
                execution_history = reading.get("verified_executions", ()) or ()
                if source_timestamp is not None:
                    try:
                        source_timestamp = float(source_timestamp)
                    except (TypeError, ValueError, OverflowError):
                        source_timestamp = None
                target_arm = None
            else:
                cumulative_score = reading
                source_timestamp = None
                execution_history = ()
                target_arm = self.arm if reward_eligible else None
            if cumulative_score is None:
                if isinstance(reading, dict):
                    reading["attribution_status"] = "missing_reading"
                self._record_score_calculation(reading, previous=self.last_cumulative_score,
                    current=None, applied=0.0, target_arm=None,
                    status="missing_reading", candidate_ids=())
                continue
            try:
                score = float(cumulative_score)
            except (TypeError, ValueError, OverflowError):
                if isinstance(reading, dict):
                    reading["attribution_status"] = "unreliable_reading"
                self._record_score_calculation(reading, previous=self.last_cumulative_score,
                    current=None, applied=0.0, target_arm=None,
                    status="unreliable_reading", candidate_ids=())
                continue
            if not math.isfinite(score):
                if isinstance(reading, dict):
                    reading["attribution_status"] = "unreliable_reading"
                self._record_score_calculation(reading, previous=self.last_cumulative_score,
                    current=None, applied=0.0, target_arm=None,
                    status="unreliable_reading", candidate_ids=())
                continue
            previous_timestamp = self.last_score_source_timestamp
            if (source_timestamp is not None and previous_timestamp is not None and
                    source_timestamp < previous_timestamp):
                # Asynchronous OCR can complete out of order. Older readings do
                # not move the baseline or alter the attribution interval.
                if isinstance(reading, dict):
                    reading["attribution_status"] = "stale_reading"
                    reading["candidate_execution_ids"] = ()
                self._record_score_calculation(reading, previous=self.last_cumulative_score,
                    current=score, applied=0.0, target_arm=None,
                    status="stale_reading", candidate_ids=())
                continue
            previous = self.last_cumulative_score
            if (previous is not None and isinstance(reading, Mapping) and
                    reading.get("baseline_correction_confirmed") is True):
                self.last_cumulative_score = score
                self.last_score_source_timestamp = source_timestamp
                self._suspect_score_value = None
                self._suspect_score_count = 0
                self._suspect_score_values = []
                if isinstance(reading, dict):
                    reading["candidate_execution_ids"] = ()
                    reading["attribution_status"] = "score_baseline_corrected"
                self._record_score_calculation(reading, previous=previous,
                    current=score, applied=0.0, target_arm=None,
                    status="score_baseline_corrected", candidate_ids=())
                continue
            # A single implausible OCR jump in either direction cannot move the
            # cumulative baseline. Three consistent observations establish
            # a corrected baseline without manufacturing reward.
            anomalous = (previous is not None and
                (score < previous or score - previous > max(100.0, abs(previous) * 10.0)))
            if anomalous:
                trajectory = self._suspect_score_values
                observation_id = (str(reading.get("source_observation_id") or "")
                    if isinstance(reading, Mapping) else "")
                if source_timestamp is not None and not observation_id:
                    observation_id = f"timestamp:{source_timestamp:.9f}"
                if source_timestamp is None or not observation_id:
                    # An anomaly without a distinct source observation and
                    # timestamp cannot confirm a replacement baseline.
                    self._suspect_score_value = score
                    self._suspect_score_count = len(trajectory)
                    pending_status = ("score_decrease_ignored" if score < previous else
                        "score_anomaly_pending_confirmation")
                    if isinstance(reading, dict):
                        reading["candidate_execution_ids"] = ()
                        reading["attribution_status"] = pending_status
                    self._record_score_calculation(reading, previous=previous,
                        current=score, applied=0.0, target_arm=None,
                        status=pending_status, candidate_ids=())
                    continue
                if any(row.get("observation_id") == observation_id for row in trajectory):
                    self._suspect_score_value = score
                    self._suspect_score_count = len(trajectory)
                    if isinstance(reading, dict):
                        reading["candidate_execution_ids"] = ()
                        reading["attribution_status"] = "score_anomaly_duplicate_observation"
                    self._record_score_calculation(reading, previous=previous,
                        current=score, applied=0.0, target_arm=None,
                        status="score_anomaly_duplicate_observation", candidate_ids=())
                    continue
                if trajectory and source_timestamp <= float(trajectory[-1]["timestamp_s"]):
                    self._suspect_score_value = score
                    self._suspect_score_count = len(trajectory)
                    if isinstance(reading, dict):
                        reading["candidate_execution_ids"] = ()
                        reading["attribution_status"] = "stale_reading"
                    self._record_score_calculation(reading, previous=previous,
                        current=score, applied=0.0, target_arm=None,
                        status="stale_reading", candidate_ids=())
                    continue
                if trajectory:
                    prior_delta = float(trajectory[-1]["value"]) - float(
                        trajectory[-2]["value"]) if len(trajectory) > 1 else None
                    delta = score - float(trajectory[-1]["value"])
                    consistent = prior_delta is None
                    if prior_delta is not None:
                        same_direction = ((delta > 0 and prior_delta > 0) or
                            (delta < 0 and prior_delta < 0) or
                            (abs(delta) <= .01 and abs(prior_delta) <= .01))
                        magnitude_tolerance = max(1.0, abs(prior_delta) * .25)
                        consistent = same_direction and abs(abs(delta) -
                            abs(prior_delta)) <= magnitude_tolerance
                    if not consistent:
                        trajectory.clear()
                trajectory.append({"value": score, "timestamp_s": source_timestamp,
                    "observation_id": observation_id})
                self._suspect_score_value = score
                self._suspect_score_count = len(trajectory)
                if self._suspect_score_count < 3:
                    pending_status = ("score_decrease_ignored" if score < previous else
                        "score_anomaly_pending_confirmation")
                    if isinstance(reading, dict):
                        reading["candidate_execution_ids"] = ()
                        reading["attribution_status"] = pending_status
                    self._record_score_calculation(reading, previous=previous,
                        current=score, applied=0.0, target_arm=None,
                        status=pending_status, candidate_ids=())
                    continue
                self.last_cumulative_score = score
                self.last_score_source_timestamp = source_timestamp
                self._suspect_score_value = None
                self._suspect_score_count = 0
                self._suspect_score_values = []
                if isinstance(reading, dict):
                    reading["candidate_execution_ids"] = ()
                    reading["attribution_status"] = "score_baseline_corrected"
                self._record_score_calculation(reading, previous=previous,
                    current=score, applied=0.0, target_arm=None,
                    status="score_baseline_corrected", candidate_ids=())
                continue
            self._suspect_score_value = None
            self._suspect_score_count = 0
            self._suspect_score_values = []
            candidates = {}
            candidate_ids = ()
            allocations = []
            status = "baseline_initialized" if previous is None else "no_score_change"
            applied = 0.0
            self.last_cumulative_score = score
            self.last_score_source_timestamp = source_timestamp
            if previous is not None and score > previous:
                if isinstance(reading, dict):
                    if previous_timestamp is not None and source_timestamp is not None:
                        for execution in execution_history:
                            if not isinstance(execution, Mapping):
                                continue
                            execution_id = str(execution.get("execution_id") or "")
                            started = execution.get("started_at_s")
                            completed = execution.get("completed_at_s")
                            # Attribute against the score measurement interval.
                            # A verified invocation may finish after its screenshot.
                            if (not execution_id or not isinstance(started, (int, float)) or
                                    not isinstance(completed, (int, float)) or
                                    float(started) > source_timestamp or
                                    float(completed) <= previous_timestamp):
                                continue
                            candidates[execution_id] = execution
                    candidate_ids = tuple(sorted(candidates))
                    reading["candidate_execution_ids"] = candidate_ids
                    candidate_arms = list(dict.fromkeys(
                        item.get("arm") for item in candidates.values()
                        if isinstance(item.get("arm"), tuple) and item.get("arm")))
                    if len(candidate_arms) == 1:
                        delta = score - previous
                        component = (delta if reward_weight is None else
                            self._normalize_progress(delta,
                                max(abs(previous), abs(score), 1.0)) * float(reward_weight))
                        share = component / len(candidate_arms)
                        if abs(share) > 1e-12:
                            for arm in candidate_arms:
                                self._credit_arm(arm, share)
                                allocations.append({"arm": list(arm), "reward": share})
                        target_arm = candidate_arms[0]
                        status = "credited"
                    elif len(candidate_arms) > 1:
                        # Temporal overlap does not establish which script
                        # caused the score gain; leave the gain unattributed.
                        status = "ambiguous_unattributed"
                    else:
                        status = "no_verified_execution"
                    reading["reward_allocations"] = allocations
                    reading["attribution_status"] = status
                elif target_arm is None:
                    status = "not_reward_eligible"
                else:
                    status = "credited" if target_arm in self.arms else "unknown_arm"
                if (target_arm is not None and target_arm in self.arms and
                        not allocations):
                    delta = score - previous
                    applied = (delta if reward_weight is None else
                        self._normalize_progress(delta,
                            max(abs(previous), abs(score), 1.0)) * float(reward_weight))
                    if abs(applied) > 1e-12:
                        self._credit_arm(target_arm, applied)
                elif allocations:
                    applied = sum(float(row["reward"]) for row in allocations)
            elif previous is not None and isinstance(reading, dict):
                reading["candidate_execution_ids"] = ()
                reading["reward_allocations"] = []
                reading["attribution_status"] = status
            self._record_score_calculation(reading, previous=previous, current=score,
                applied=applied, target_arm=target_arm if applied else None,
                status=status, candidate_ids=candidate_ids, allocations=allocations)

    @staticmethod
    def _normalize_progress(delta: float, scale: float) -> float:
        return max(-1.0, min(1.0, float(delta) / max(1.0, abs(float(scale)))))

    @staticmethod
    def _redistributed_reward_weights(available: Mapping[str, bool]) -> dict[str, float]:
        # Kept under the historical name for compatibility. Missing evidence
        # contributes zero; it never increases another component's weight.
        return {"score": 0.50, "objective": 0.35, "visual": 0.15}

    def _indicator_reward(self, changes) -> tuple[float, set[tuple[Any, ...]], bool]:
        """Return objective progress, its owners, and whether it resolves failures."""
        rows = []
        all_arms: set[tuple[Any, ...]] = set()
        for item in changes or ():
            if not isinstance(item, Mapping):
                continue
            progress_attribution = item.get("progress_attribution")
            if (progress_attribution is not None and
                    progress_attribution != "action-associated"):
                continue
            previous, current = item.get("previous_value"), item.get("current_value")
            semantics = item.get("reward_semantics")
            if (not isinstance(previous, (int, float)) or
                    not isinstance(current, (int, float)) or
                    not isinstance(semantics, Mapping)):
                continue
            direction = str(semantics.get("direction") or "")
            delta = float(current) - float(previous)
            scale = max(abs(float(previous)), abs(float(current)), 1.0)
            if direction == "increase":
                value = self._normalize_progress(delta, scale)
            elif direction == "decrease":
                value = self._normalize_progress(-delta, scale)
            elif direction == "maintain":
                target = semantics.get("target_range")
                if (isinstance(target, (list, tuple)) and len(target) == 2 and
                        all(isinstance(x, (int, float)) for x in target)):
                    low, high = sorted((float(target[0]), float(target[1])))
                    before_distance = max(low - float(previous), 0.0, float(previous) - high)
                    after_distance = max(low - float(current), 0.0, float(current) - high)
                    value = self._normalize_progress(before_distance - after_distance, scale)
                    if before_distance == 0 and after_distance == 0:
                        value = 1.0
                else:
                    value = (1.0 if delta == 0 else
                        self._normalize_progress(delta, scale))
            elif direction == "target_range":
                target = semantics.get("target_range")
                if (not isinstance(target, (list, tuple)) or len(target) != 2 or
                        not all(isinstance(x, (int, float)) for x in target)):
                    continue
                low, high = sorted((float(target[0]), float(target[1])))
                before_distance = max(low - float(previous), 0.0, float(previous) - high)
                after_distance = max(low - float(current), 0.0, float(current) - high)
                value = self._normalize_progress(before_distance - after_distance, scale)
            else:
                continue
            kind = str(item.get("indicator_kind") or "resource")
            group = str(semantics.get("group") or "")
            interval = item.get("measurement_interval")
            if kind == "score":
                # Score is its own 0.50 reward component, but can validate
                # grouped resource consumption as useful objective progress.
                execution_ids = {str(execution.get("execution_id") or "")
                    for execution in item.get("executions", ()) or ()
                    if isinstance(execution, Mapping) and execution.get("execution_id")}
                rows.append({"value": value, "kind": kind, "direction": direction,
                    "group": group, "arms": set(), "contributes": False,
                    "execution_ids": execution_ids, "interval": interval})
                continue
            execution_arms: dict[str, tuple[Any, ...]] = {}
            for execution in item.get("executions", ()) or ():
                if (not isinstance(execution, Mapping) or
                        execution.get("physical_execution_status") != "completed"):
                    continue
                script_id = execution.get("script_id")
                arm = ("script", str(script_id)) if script_id else None
                execution_id = str(execution.get("execution_id") or "")
                if execution_id and arm is not None and arm in self.arms:
                    execution_arms[execution_id] = arm
            if len(set(execution_arms.values())) != 1:
                continue
            arms = set(execution_arms.values())
            rows.append({"value": value, "kind": kind, "direction": direction,
                "group": group, "arms": arms, "contributes": True,
                "execution_ids": set(execution_arms), "interval": interval})
            all_arms.update(arms)
        contributing_rows = [row for row in rows if row.get("contributes") and
            (row["value"] != 0.0 or row["direction"] == "maintain")]
        all_arms = set().union(*(row["arms"] for row in contributing_rows))
        if not contributing_rows or len(all_arms) != 1:
            return 0.0, set(), False
        # A grouped resource decrease is productive only when another member of
        # that objective group improves in the same measured interval.
        for row in rows:
            if (row["kind"] != "resource" or row["direction"] != "decrease" or
                    not row["group"] or row["value"] <= 0):
                continue
            companion_progress = any(other is not row and
                other["group"] == row["group"] and other["value"] > 0 and
                other["direction"] != "maintain" and
                bool(row.get("execution_ids", set()) & other.get("execution_ids", set())) and
                self._intervals_overlap(row.get("interval"), other.get("interval"))
                for other in rows)
            if not companion_progress:
                row["value"] = -row["value"]
        value = sum(row["value"] for row in contributing_rows) / len(contributing_rows)
        normalized = max(-1.0, min(1.0, value))
        resolves_failure = (normalized > 0 and any(
            row["value"] > 0 and row["direction"] != "maintain"
            for row in contributing_rows))
        return normalized, all_arms, resolves_failure

    def _indicator_rewards(self, changes) -> dict[tuple[Any, ...], tuple[float, bool]]:
        """Calculate each script's objective outcome without cross-script dilution."""
        parsed = []
        for item in changes or ():
            if not isinstance(item, Mapping):
                continue
            semantics = item.get("reward_semantics")
            previous, current = item.get("previous_value"), item.get("current_value")
            if (not isinstance(semantics, Mapping) or
                    not isinstance(previous, (int, float)) or
                    not isinstance(current, (int, float))):
                continue
            if item.get("progress_attribution") not in (None, "action-associated"):
                continue
            direction = str(semantics.get("direction") or "")
            scale = max(abs(float(previous)), abs(float(current)), 1.0)
            delta = float(current) - float(previous)
            if direction == "increase":
                value = self._normalize_progress(delta, scale)
            elif direction == "decrease":
                value = self._normalize_progress(-delta, scale)
            elif direction == "maintain":
                target = semantics.get("target_range")
                if isinstance(target, (tuple, list)) and len(target) == 2 and all(
                        isinstance(x, (int, float)) for x in target):
                    low, high = sorted(map(float, target))
                    before = max(low - float(previous), 0.0, float(previous) - high)
                    after = max(low - float(current), 0.0, float(current) - high)
                    value = (1.0 if before == 0 and after == 0 else
                        self._normalize_progress(before - after, scale))
                else:
                    value = (1.0 if delta == 0 else
                        self._normalize_progress(delta, scale))
            elif direction == "target_range":
                target = semantics.get("target_range")
                if not isinstance(target, (tuple, list)) or len(target) != 2 or not all(
                        isinstance(x, (int, float)) for x in target):
                    continue
                low, high = sorted(map(float, target))
                before = max(low - float(previous), 0.0, float(previous) - high)
                after = max(low - float(current), 0.0, float(current) - high)
                value = self._normalize_progress(before - after, scale)
            else:
                continue
            execution_arms = {}
            for execution in item.get("executions", ()) or ():
                if not isinstance(execution, Mapping) or execution.get(
                        "physical_execution_status") != "completed":
                    continue
                execution_id = str(execution.get("execution_id") or "")
                script_id = str(execution.get("script_id") or "")
                arm = ("script", script_id)
                if execution_id and arm in self.arms:
                    execution_arms[execution_id] = arm
            if len(set(execution_arms.values())) != 1:
                continue
            parsed.append({"value": value, "kind": str(item.get("indicator_kind") or "resource"),
                "direction": direction, "group": str(semantics.get("group") or ""),
                "interval": item.get("measurement_interval"),
                "execution_arms": execution_arms})
        output = {}
        for row in parsed:
            if row["kind"] == "score":
                continue
            arm = next(iter(row["execution_arms"].values()))
            value = row["value"]
            if (row["kind"] == "resource" and row["direction"] == "decrease" and
                    row["group"] and value > 0):
                productive = any(other is not row and other["group"] == row["group"] and
                    other["value"] > 0 and other["direction"] != "maintain" and
                    bool(set(row["execution_arms"]) & set(other["execution_arms"])) and
                    self._intervals_overlap(row["interval"], other["interval"])
                    for other in parsed)
                if not productive:
                    value = -value
            prior_value, prior_resolves = output.get(arm, (0.0, False))
            output[arm] = (prior_value + value,
                prior_resolves or (value > 0 and row["direction"] != "maintain"))
        return {arm: (max(-1.0, min(1.0, value)), resolves)
            for arm, (value, resolves) in output.items()}

    @staticmethod
    def _intervals_overlap(left, right) -> bool:
        if not isinstance(left, (tuple, list)) or not isinstance(right, (tuple, list)) or len(left) != 2 or len(right) != 2:
            # A missing interval is acceptable only when both changes share an
            # execution ID; callers then have no contrary timing evidence.
            return left is None and right is None
        return max(float(left[0]), float(right[0])) <= min(float(left[1]), float(right[1]))

    def _credit_weighted_component(self, value: float, arms: set[tuple[Any, ...]],
                                   weight: float, *,
                                   resolves_failure: bool = True) -> None:
        if not arms or not weight or abs(float(value)) < 1e-12:
            return
        share = max(-1.0, min(1.0, float(value))) * float(weight) / len(arms)
        for arm in arms:
            self._credit_arm(arm, share, resolves_failure=resolves_failure)

    def _record_score_calculation(self, reading, *, previous, current, applied,
                                  target_arm, status, candidate_ids, allocations=()) -> None:
        self._score_debug_events.append({"event_type": "gcastarter.score_reward_calculated",
            "previous_score": previous, "current_score": current,
            "applied_reward": float(applied),
            "rewarded_script_id": (str(target_arm[1]) if target_arm and
                len(target_arm) > 1 and target_arm[0] == "script" else None),
            "source_observation_id": (reading.get("source_observation_id")
                if isinstance(reading, Mapping) else None),
            "source_timestamp_s": (reading.get("source_timestamp_s")
                if isinstance(reading, Mapping) else None),
            "attribution_status": status,
            "candidate_execution_ids": list(candidate_ids),
            "reward_allocations": [dict(row) for row in allocations]})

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
            buttons = self.brief.get("mouse_buttons") or ["left"]
            arms.extend(("click", target) if button == "left" else
                ("click", target, button) for target in self.brief.get("mouse_targets", ())
                for button in buttons)
            arms.extend(("click", (x / 8, y)) if button == "left" else
                ("click", (x / 8, y), button) for x in range(1, 8)
                for y in (0.2, 0.4, 0.6, 0.625, 0.8) for button in buttons)
            if self.brief["fire"]:
                for x in (0.2, 0.5, 0.8):
                    for y in (0.25, 0.5, 0.75):
                        for button in buttons:
                            arms.append(("fire", (x, y)) if button == "left" else
                                ("fire", (x, y), button))
                            arms.extend(("firekey", (x, y, key)) if button == "left" else
                                ("firekey", (x, y, key), button)
                                for key in movement[:4])
        return arms

    @staticmethod
    def _point(info: Mapping[str, Any], fx: float, fy: float) -> tuple[int, int]:
        width, height = int(info.get("width", 1600)), int(info.get("height", 1000))
        return (min(width - 1, max(0, int(fx * width))),
                min(height - 1, max(0, int(fy * height))))

    def _choose(self, recommended_arms=(), *, candidates=None) -> tuple[Any, ...]:
        recommended = set(recommended_arms or ())
        candidate_pool = self.arms if candidates is None else list(candidates)
        total = sum(getattr(self, "execution_counts", {}).values()) + 1.0
        if not candidate_pool:
            raise ValueError("CPU exploration has no eligible action candidates")
        best, best_score = candidate_pool[0], float("-inf")
        for arm in candidate_pool:
            reward, reward_updates = self.stats.get(arm, (0.0, 0.0))
            count = getattr(self, "execution_counts", {}).get(arm, 0.0)
            score = (reward / reward_updates if reward_updates else 1.0) + 0.9 * math.sqrt(
                math.log(total + 1) / (count + 0.5)) + self.rng.random() * 0.02
            if arm in recommended:
                # Strategic advice is a decaying exploration prior. It can
                # improve an arm's chance without overriding learned outcomes.
                score += 0.25 / (count + 1.0)
            if score > best_score:
                best, best_score = arm, score
        return best

    def _is_idle_arm(self, arm: tuple[Any, ...]) -> bool:
        if arm == ("idle",):
            return True
        signature = getattr(self, "_action_signatures", {}).get(arm)
        if not isinstance(signature, (tuple, list)) or not signature:
            return False
        if len(signature) == 5 and signature[0] == "action":
            return not (signature[1] or signature[2] or signature[3] is not None or
                signature[4])
        for step in signature:
            if not isinstance(step, (tuple, list)) or len(step) < 4:
                return False
            keys, buttons, position, wheel = step[:4]
            if keys or buttons or position is not None or wheel:
                return False
        return True

    def _action(self, info: Mapping[str, Any], arm: tuple[Any, ...]) -> dict[str, Any]:
        if arm[0] == "script":
            return {"action": "script_ref", "script_id": str(arm[1])}
        if arm[0] == "idle":
            return {"action": "wait", "duration": 0.2, "release_inputs": True}
        if arm[0] == "keys":
            return self._held_chunk(list(arm[1]))
        x, y = self._point(info, *arm[1][:2])
        button = str(arm[2]) if len(arm) > 2 else "left"
        if arm[0] == "click":
            return {"action": "click", "x": x, "y": y, "button": button}
        keys = [arm[1][2]] if arm[0] == "firekey" else []
        return self._held_chunk(keys, [button], x, y)

    def penalize_action(self, arm: tuple[Any, ...], *, message: str,
                        target_coordinates: tuple[float, float] | None = None,
                        penalty: float = -1.0, context_id: Any = None,
                        action_signature: Any = None) -> bool:
        """Record direct OCR failure evidence against one confirmed executed arm."""
        if arm not in self.arms or not str(message).strip():
            return False
        try:
            penalty_value = -abs(float(penalty))
        except (TypeError, ValueError, OverflowError):
            return False
        if not math.isfinite(penalty_value) or penalty_value == 0:
            return False
        self._credit_arm(arm, penalty_value)
        self._failure_excluded_arms.add(arm)
        self._failure_context_by_arm[arm] = context_id
        if self.arm == arm:
            # The selected arm may otherwise be continued for several more
            # decisions before UCB is consulted again, despite direct failure
            # evidence for its just-completed action.
            self.arm = None
            self.arm_age = 0
        failures = getattr(self, "failure_evidence", None)
        if failures is None:
            failures = self.failure_evidence = deque(maxlen=128)
        failures.append({"arm": arm, "message": str(message).strip(),
            "target_coordinates": target_coordinates, "action_signature": action_signature,
            "context_id": context_id, "penalty": penalty_value,
            "resolved_by_objective_progress": False})
        return True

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
                score_readings: tuple[float | int | None, ...] | None = None,
                action_had_input: bool | None = None,
                indicator_changes=()) -> None:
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
        self._reward_batch = {}
        if action_had_input is None:
            action_had_input = self.arm != ("idle",)
        objective_rewards = self._indicator_rewards(indicator_changes)
        score_available = self._has_attributable_score(readings, reward_eligible)
        visual_value = min(1.0, max(0.0, self.diff / 6.0) +
            (self.novelty_weight if novel else 0.0))
        visual_available = bool(reward_eligible and action_had_input and
            self.arm in self.arms and visual_value > 0.0)
        objective_available = any(value != 0.0 for value, _resolves in
            objective_rewards.values())
        weights = self._redistributed_reward_weights({"score": score_available,
            "objective": objective_available, "visual": visual_available})
        self._score_reward(readings, reward_eligible,
            reward_weight=weights.get("score", 0.0))
        if objective_rewards:
            objective_weight = weights.get("objective", 0.0)
            for objective_arm, (objective_value, resolves_failure) in objective_rewards.items():
                self._credit_weighted_component(objective_value, {objective_arm},
                    objective_weight, resolves_failure=resolves_failure)
                if objective_weight:
                    self._score_debug_events.append({
                        "event_type": "gcastarter.objective_reward_calculated",
                        "state": "completed",
                        "objective_component": float(objective_value),
                        "objective_weight": float(objective_weight),
                        "applied_reward": float(objective_value * objective_weight),
                        "credited_script_ids": [str(objective_arm[1])],
                        "learning_eligible": True})
        if visual_available:
            self._credit_weighted_component(visual_value, {self.arm},
                weights.get("visual", 0.0), resolves_failure=False)
        batch, self._reward_batch = self._reward_batch, None
        for arm, (reward, resolves_failure) in batch.items():
            self._apply_arm_credit(arm, reward, resolves_failure=resolves_failure)

    def _has_attributable_score(self, readings, reward_eligible: bool) -> bool:
        if self.last_cumulative_score is None:
            return False
        for reading in readings:
            if isinstance(reading, Mapping):
                value = reading.get("value")
                candidates = reading.get("verified_executions", ()) or ()
                source_time = reading.get("source_timestamp_s")
                previous_time = self.last_score_source_timestamp
                try:
                    score = float(value)
                except (TypeError, ValueError, OverflowError):
                    continue
                if (not math.isfinite(score) or score <= self.last_cumulative_score or
                        not isinstance(source_time, (int, float)) or
                        not isinstance(previous_time, (int, float))):
                    continue
                candidate_arms = {item.get("arm") for item in candidates
                    if isinstance(item, Mapping) and
                        item.get("physical_execution_status", "completed") == "completed" and
                        isinstance(item.get("arm"), tuple) and item.get("arm") in self.arms and
                        isinstance(item.get("started_at_s"), (int, float)) and
                        isinstance(item.get("completed_at_s"), (int, float)) and
                        float(item["started_at_s"]) <= float(source_time) and
                        float(item["completed_at_s"]) > float(previous_time)}
                if len(candidate_arms) == 1:
                    return True
            elif reading is not None and reward_eligible:
                try:
                    if math.isfinite(float(reading)) and float(reading) > self.last_cumulative_score:
                        return True
                except (TypeError, ValueError, OverflowError):
                    continue
        return False

    def select_action(self, *, recommended_arms=(), excluded_arms=(),
                      priority_arms=()) -> dict[str, Any]:
        """Advance exploration and return one new CPU proposal."""
        externally_excluded = set(excluded_arms or ())
        context_exclusions = {arm for arm in self._failure_excluded_arms
            if self._failure_context_by_arm.get(arm) == self._selection_context_id}
        failed_signatures = {semantic for row in self.failure_evidence
            if row.get("context_id") == self._selection_context_id and
            row.get("action_signature") is not None and
            not row.get("resolved_by_objective_progress")
            for semantic in self._semantic_action_signatures(row.get("action_signature"))}
        excluded = externally_excluded | context_exclusions
        priority = set(priority_arms or ()) - excluded
        candidates = [arm for arm in self.arms if arm not in excluded and
            not (self._semantic_action_signatures(self._action_signatures.get(arm)) &
                failed_signatures)]
        applicable_priority = [arm for arm in candidates if arm in priority and
            not self._is_idle_arm(arm)]
        recommendations = set(recommended_arms or ()) - excluded
        explicitly_waiting = (not applicable_priority and bool(recommendations) and
            all(self._is_idle_arm(arm) for arm in recommendations))
        if not explicitly_waiting:
            non_idle = [arm for arm in candidates if not self._is_idle_arm(arm)]
            if non_idle:
                candidates = non_idle
        if not candidates:
            # Do not immediately repeat a directly failed action. If every
            # supported arm is excluded, use a neutral wait until context or
            # objective evidence makes an action eligible again.
            idle = ("idle",)
            if idle in self.arms:
                candidates = [idle]
            else:
                self.arm = ("idle",)
                self.arm_age = 0
                self.last_kind = "arm"
                return self._action(self._selection_info, self.arm)
        if not candidates:
            raise ValueError("CPU exploration has no eligible action candidates")
        applicable_priority = [arm for arm in candidates if arm in priority and
            not self._is_idle_arm(arm)]
        if applicable_priority:
            self.arm = self._choose(candidates=applicable_priority)
            self.arm_age = 0
            self._last_selection_details = {
                "mechanism": "ucb_new_script_first_attempt",
                "strategic_recommendation_influence": False,
                "recommended_candidate_count": len(recommendations),
                "selected_arm": self.arm,
            }
            self.last_kind = "arm"
            return self._action(self._selection_info, self.arm)
        untried_recommendations = [arm for arm in candidates
            if arm in recommendations and arm not in self._strategic_recommendation_attempted]
        if untried_recommendations:
            # Each fresh strategic recommendation gets one CPU execution
            # opportunity. Later decisions return to the normal UCB policy.
            self.arm = self._choose(untried_recommendations,
                candidates=untried_recommendations)
            self._strategic_recommendation_attempted.add(self.arm)
            self.arm_age = 0
            selection_mechanism = "ucb_untried_recommendation"
            recommendation_influence = True
        elif (self.arm is None or self.arm not in candidates or self.arm_age >= 4 or
                self.rng.random() < self.reselection_probability):
            recommendation_candidates = [arm for arm in candidates if arm in recommendations]
            self.arm = self._choose(recommendations, candidates=candidates)
            self.arm_age = 0
            selection_mechanism = "ucb_with_recommendation_bonus" if recommendation_candidates else "ucb"
            recommendation_influence = self.arm in recommendations
        else:
            self.arm_age += 1
            selection_mechanism = "retain_current_cpu_arm"
            recommendation_influence = False
        self._last_selection_details = {
            "mechanism": selection_mechanism,
            "strategic_recommendation_influence": bool(recommendation_influence),
            "recommended_candidate_count": len(recommendations),
            "selected_arm": self.arm,
        }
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

    def _credit_arm(self, arm: tuple[Any, ...], reward: float, *,
                    resolves_failure: bool = True) -> None:
        if getattr(self, "_reward_batch", None) is not None:
            previous_reward, previous_resolution = self._reward_batch.get(arm, (0.0, False))
            self._reward_batch[arm] = (previous_reward + float(reward),
                previous_resolution or bool(resolves_failure and reward > 0))
            return
        self._apply_arm_credit(arm, reward, resolves_failure=resolves_failure)

    def _apply_arm_credit(self, arm: tuple[Any, ...], reward: float, *,
                          resolves_failure: bool = True) -> None:
        if reward > 0 and resolves_failure:
            self._failure_excluded_arms.discard(arm)
            self._failure_context_by_arm.pop(arm, None)
            signature = self._action_signatures.get(arm)
            for failure in self.failure_evidence:
                if (failure.get("arm") == arm or
                        signature is not None and failure.get("action_signature") == signature):
                    failure["resolved_by_objective_progress"] = True
        row = self.stats.setdefault(arm, [0.0, 0.0])
        row[0] = row[0] * 0.92 + reward
        row[1] = row[1] * 0.92 + 1.0

    def _credit_execution_reward(self, execution_id: str, arm: tuple[Any, ...],
                                 reward: float, *, component: str,
                                 resolves_failure: bool = True) -> bool:
        """Aggregate component evidence and update arm statistics once per invocation."""
        execution_id = str(execution_id or "")
        if not execution_id or arm not in self.arms:
            return False
        record = self._execution_reward_components.setdefault(execution_id,
            {"arm": arm, "components": {}, "applied": False})
        if record["arm"] != arm or record["applied"]:
            return False
        record["components"][str(component)] = float(reward)
        if not record.get("complete"):
            return True
        combined = (0.50 * record["components"].get("score", 0.0) +
            0.35 * record["components"].get("objective", 0.0) +
            0.15 * record["components"].get("visual", 0.0))
        self._credit_arm(arm, combined, resolves_failure=resolves_failure)
        record["applied"] = True
        return True

