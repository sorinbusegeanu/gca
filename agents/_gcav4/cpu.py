"""Native CPU UCB exploration for GCA V4."""
from __future__ import annotations

import math
import random
import re
from collections import deque
from dataclasses import dataclass
from typing import Any, Mapping

import numpy as np
from PIL import Image

from agents._gcav4.visuals import grayscale_thumbnail as _gray


ARROWS = ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"]
WASD = ["a", "d", "w", "s"]
DEFAULT_MOVEMENT_DIRECTIONS = {"ArrowLeft": "left", "ArrowRight": "right",
    "ArrowUp": "up", "ArrowDown": "down", "a": "left", "d": "right",
    "w": "up", "s": "down"}
OPPOSING_DIRECTIONS = {frozenset(("left", "right")), frozenset(("up", "down"))}


def movement_bindings(keys, notes, strategic=()):
    """Resolve public movement descriptions before strategic and default hints."""
    allowed = {key.casefold(): key for key in keys}
    excluded = _non_movement_control_keys(notes)
    rows = {}
    for direction in ("left", "right", "up", "down"):
        token = r"['\"]?([a-z0-9]+)"
        patterns = (rf"\b(?:move|go|steer)\s+{direction}\s+(?:with|using|by)\s+{token}",
            rf"\b{token}\s+(?:key\s+)?(?:moves?|goes?)\s+{direction}\b",
            rf"\b{direction}\s*[:=]\s*{token}")
        for pattern in patterns:
            for match in re.finditer(pattern, notes, re.I):
                key = allowed.get(match[1].casefold())
                if key is not None and key not in excluded:
                    rows[key] = direction
    public_directions = set(rows.values())
    for row in strategic:
        key, direction = row.get("key"), row.get("direction")
        if key in keys and key not in excluded and direction in {
                "left", "right", "up", "down"} and direction not in public_directions:
            rows.setdefault(key, direction)
    bound_directions = set(rows.values())
    for key, direction in DEFAULT_MOVEMENT_DIRECTIONS.items():
        if key in keys and key not in excluded and direction not in bound_directions:
            rows.setdefault(key, direction)
    return [{"key": key, "direction": direction} for key, direction in rows.items()]


def _non_movement_control_keys(text: str) -> set[str]:
    """Return keys explicitly assigned to non-movement controls by game notes."""
    excluded: set[str] = set()
    for sentence in re.split(r"[.!?\n]+", str(text or "").casefold()):
        if re.search(r"\b(?:scroll|pan)\b", sentence) and not re.search(
                r"\b(?:move|steer)\s+(?:the\s+)?(?:player|character|ship)\b", sentence):
            if re.search(r"\barrow\s+keys?\b", sentence):
                excluded.update(ARROWS)
            if re.search(r"\b(?:wasd|w\s*[,/]\s*a\s*[,/]\s*s\s*[,/]\s*d)\b", sentence):
                excluded.update(WASD)
        assignment = re.search(
            r"\b(?:press|hold|use)\s+(.{1,60}?)\s+(?:to|for)\s+"
            r"(?:build|dig|scroll|pan|attack|shoot|fire|interact|jump|pause|"
            r"open|close|select|rotate|zoom)\b", sentence)
        if assignment:
            key_list = assignment.group(1)
            if re.search(r"\barrow\s+keys?\b", key_list):
                excluded.update(ARROWS)
            if re.search(r"\bwasd\b", key_list):
                excluded.update(WASD)
            for key in re.findall(r"\b[a-z0-9]\b", key_list):
                excluded.add(key.upper() if key.isdigit() else key)
    return excluded


def _movement_mouse_buttons(text: str) -> set[str]:
    """Return mouse buttons explicitly described as moving an object/player."""
    notes = str(text or "").casefold()
    buttons = set()
    for button in ("left", "right", "middle"):
        if re.search(rf"\b{button}[ -](?:mouse[ -])?click\b[^.!?;\n]{{0,80}}"
                r"\b(?:to\s+move|moves?|movement)\b", notes):
            buttons.add(button)
        elif re.search(rf"\bmove\b[^.!?;\n]{{0,80}}\b{button}[ -](?:mouse[ -])?click\b",
                notes):
            buttons.add(button)
    return buttons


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
    if re.search(r"\b(?:right[ -](?:mouse(?: button)?|click)|rmb|secondary mouse button)\b", low):
        mouse_buttons.append("right")
    elif re.search(r"\b(?:left[ -]click)\b", low):
        mouse_buttons.append("left")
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


@dataclass
class ActionCandidate:
    proposed_arm: tuple
    final_action: dict
    action_signature: tuple
    learning_identity: tuple
    behaviour_score: float
    behaviour_confidence: float
    associated_targets: tuple
    navigation_context: dict
    feasible: bool
    step: dict
    kinds: tuple


def normalize_scores(scores):
    if not scores:
        return {}
    low, high = min(scores.values()), max(scores.values())
    return {key: (value - low) / (high - low) if high > low else 0.0
        for key, value in scores.items()}


def select_scored_action(scores, behaviour, weight):
    if weight <= 0 or not behaviour:
        return max(scores, key=scores.get)
    ucb = normalize_scores(scores)
    guidance = normalize_scores({key: behaviour.get(key, 0.0) for key in scores})
    return max(scores, key=lambda key: (ucb[key] + weight * guidance[key], scores[key]))


class V4UCBExplorer:
    """Learn native action rewards while exploring novel visual states."""

    def __init__(self, seed: int = 7, *, score_reward_scale: float = 100.0,
                 reward_settle_s: float = 2.0, learn_actions: bool = True):
        self.seed = seed
        self.learn_actions = learn_actions
        self.score_reward_scale = max(1.0, float(score_reward_scale))
        self.reward_settle_s = max(0.0, float(reward_settle_s))
        self.reset_game(None)

    def reset_game(self, info: Mapping[str, Any] | None, *,
                   allowed_keys: set[str] | None = None,
                   allow_mouse: bool | None = None,
                   discrete_movement: bool = False,
                   episode_id: str | None = None, mouse_buttons=None,
                   input_semantics=None) -> None:
        # The first observation is not an episode reset: activation may already
        # have installed a restricted control pool.
        self.last_elapsed = float("-inf")
        self.last_episode_id = str(episode_id) if episode_id is not None else None
        self.previous = None
        self.previous_observation_id = None
        self.last_cumulative_score: float | None = None
        self.last_score_source_timestamp: float | None = None
        self._processed_score_measurements: dict[tuple[str, Any], None] = {}
        self._suspect_score_value: float | None = None
        self._suspect_score_count = 0
        self._suspect_score_values: list[dict[str, Any]] = []
        if not hasattr(self, "_score_debug_events"):
            self._score_debug_events = []
        self.seen: set[bytes] = set()
        self.seen_order = deque()
        self.arm: tuple[Any, ...] | None = None
        self.arm_age = 0
        self._failure_excluded_arms: set[tuple[Any, ...]] = set()
        self._failure_context_by_arm: dict[tuple[Any, ...], Any] = {}
        self._failure_time_by_arm: dict[tuple[Any, ...], float] = {}
        self._action_signatures: dict[tuple[Any, ...], Any] = {}
        self._selection_context_id: Any = None
        self.failure_evidence = deque(maxlen=128)
        self.stats: dict[tuple[Any, ...], list[float]] = {}
        # stats[arm] is [decayed reward total, execution attempt count]. Reward
        # observations do not change the exploration count.
        self._execution_attempt_ids: set[str] = set()
        self.execution_counts: dict[tuple[Any, ...], float] = {}
        self._execution_reward_components: dict[str, dict[str, Any]] = {}
        self._pending_reward_finalizations: set[str] = set()
        self._finalized_execution_ids: set[str] = set()
        self._direct_credit_sequence = 0
        self.reward_update_counts: dict[tuple[Any, ...], int] = {}
        self.visual_stats: dict[tuple[Any, ...], list[float]] = {}
        self.visual_update_counts: dict[tuple[Any, ...], int] = {}
        self._reward_contributions: dict[tuple[Any, ...], dict[str, dict[str, Any]]] = {}
        self._visual_contributions: dict[tuple[Any, ...], dict[str, dict[str, Any]]] = {}
        self._latest_reward_contribution_key: dict[tuple[Any, ...], tuple[float, str]] = {}
        self._latest_visual_contribution_key: dict[tuple[Any, ...], tuple[float, str]] = {}
        self.indicator_reward_scales: dict[str, float] = {}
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
        self._discrete_movement = bool(discrete_movement)
        self._declared_keys = None if allowed_keys is None else frozenset(allowed_keys)
        self._declared_discrete_movement = bool(discrete_movement)
        self._input_semantics = dict(input_semantics or {})
        self._movement_bindings_authoritative = True
        self._non_movement_keys = _non_movement_control_keys(
            str((info or {}).get("controls") or "") + " " +
            str((info or {}).get("description") or ""))
        viewport = (int((info or {}).get("width", 1600)),
                    int((info or {}).get("height", 1000)))
        self.brief = _parse_brief(" ".join((str((info or {}).get("controls") or ""),
                                             str((info or {}).get("description") or ""))),
                                  viewport=viewport)
        if allowed_keys is not None:
            self.brief["keys"] = sorted({str(key) for key in allowed_keys})
        if allow_mouse is not None:
            self.brief["mouse"] = bool(allow_mouse)
        self._declared_mouse_buttons = (frozenset(mouse_buttons) if mouse_buttons is not None
            else frozenset(("left", "middle", "right")) if allow_mouse else
            frozenset(self.brief.get("mouse_buttons", ())))
        self._declared_fire = self.brief["fire"]
        self._control_notes = " ".join(str((info or {}).get(field) or "")
            for field in ("controls", "description"))
        self.install_control_bindings({}, self.brief["keys"], self._declared_mouse_buttons)
        self.last_kind = "skip"

    def install_control_bindings(self, controls, allowed_keys, mouse_buttons):
        """Interpret strategic hints within the declared gameplay control pool."""
        keys = self._declared_keys if self._declared_keys is not None else set(allowed_keys)
        buttons = self._declared_mouse_buttons
        self.brief["keys"] = sorted(keys)
        self.brief["movement_bindings"] = movement_bindings(
            keys, self._control_notes, controls.get("movement", ()))
        declared_movement = {self._input_semantics.get(row["key"])
            for row in self.brief["movement_bindings"]}
        self._discrete_movement = (self._declared_discrete_movement or
            "discrete" in declared_movement or
            ("continuous" not in declared_movement and controls.get("motion") == "discrete"))
        self.brief["mouse_buttons"] = sorted(buttons)
        self.brief["cursor_aim"] = bool(buttons) and controls.get("aim") == "cursor"
        self.brief["mouse"] = bool(buttons)
        self.brief["fire"] = self._declared_fire or bool(
            controls.get("shoot", {}).get("key") in keys or
            controls.get("shoot", {}).get("mouse_button") in buttons)
        self.arms = self._build_arms()

    def restrict_active_keys(self, allowed_keys, *, discrete_movement: bool) -> None:
        """Rebuild the selectable action pool from the current safe controls."""
        accepted = {str(key) for key in allowed_keys}
        self.brief["keys"] = sorted(accepted)
        current = {row["key"]: row["direction"] for row in
            self.brief.get("movement_bindings", ())}
        self.brief["movement_bindings"] = [{"key": key,
            "direction": current.get(key) if self._movement_bindings_authoritative else
                current.get(key, DEFAULT_MOVEMENT_DIRECTIONS.get(key))}
            for key in sorted(accepted) if (current.get(key) is not None or
                not self._movement_bindings_authoritative and key not in self._non_movement_keys and
                DEFAULT_MOVEMENT_DIRECTIONS.get(key) is not None)]
        self._discrete_movement = bool(discrete_movement)
        self.arms = self._build_arms()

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
        self._processed_score_measurements.clear()
        self._score_debug_events.append({"event_type": "gcav4.score_baseline_reset",
            "reason": str(reason), "previous_score": previous,
            "source_observation_id": source_observation_id,
            "source_timestamp_s": source_timestamp_s})

    def set_context(self, context_id: Any) -> None:
        """Set the gameplay context used to scope direct failure exclusions."""
        self._selection_context_id = context_id

    def set_action_signatures(self, signatures: Mapping[tuple[Any, ...], Any]) -> None:
        """Provide executable semantics for native action candidates."""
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

    def record_execution_attempt(self, execution_id: str,
                                 arm: tuple[Any, ...], *, context_id: Any = None,
                                 execution=None) -> bool:
        """Count one native action execution once for UCB exploration."""
        execution_id = str(execution_id or "")
        if (not execution_id or (execution is None and arm not in self.arms) or
                (execution is not None and not execution.get("dispatch_confirmed")) or
                execution_id in self._execution_attempt_ids):
            return False
        self._execution_attempt_ids.add(execution_id)
        if arm is None:
            return True
        self.execution_counts[arm] = self.execution_counts.get(arm, 0.0) + 1.0
        self._execution_reward_components.setdefault(execution_id, {
            "arm": arm, "components": {}, "component_evidence": {},
            "available_components": set(), "applied": False, "terminal": False,
            "resolves_failure": False,
            "created_at_s": self.last_elapsed if math.isfinite(self.last_elapsed) else 0.0,
            "context_id": (self._selection_context_id if context_id is None else context_id),
            "execution_count": self.execution_counts[arm],
        })
        record = self._execution_reward_components[execution_id]
        if execution is not None:
            record.update({key: execution.get(key) for key in ("execution_id", "proposed_arm",
                "action_signature", "actual_action_signature", "learning_identity",
                "source_observation_id", "target_ids", "started_at_s")})
        if context_id is not None and record.get("context_id") is None:
            record["context_id"] = context_id
        return True

    def add_observed_controls(self, text: str, *, viewport: tuple[int, int],
                              allowed_keys: set[str], allow_mouse: bool) -> list[tuple[Any, ...]]:
        """Add game-discovered control semantics without resetting learned arms."""
        parsed = _parse_brief(str(text or ""), viewport=viewport)
        allowed = {str(key).casefold(): str(key) for key in allowed_keys}
        discovered_keys = [allowed[key.casefold()] for key in parsed["keys"]
            if key.casefold() in allowed]
        before = set(self.arms)
        validated_existing = [allowed[key.casefold()] for key in self.brief.get("keys", ())
            if key.casefold() in allowed]
        self.brief["keys"] = list(dict.fromkeys([*validated_existing, *discovered_keys]))
        prior_directions = {row.get("key"): row.get("direction") for row in
            self.brief.get("movement_bindings", ()) if isinstance(row, Mapping)}
        accepted_movements = []
        for key in self.brief["keys"]:
            direction = prior_directions.get(key)
            if direction is None and not self._movement_bindings_authoritative:
                if key not in self._non_movement_keys:
                    direction = DEFAULT_MOVEMENT_DIRECTIONS.get(key)
            if direction in {"left", "right", "up", "down"}:
                accepted_movements.append({"key": key, "direction": direction})
        self.brief["movement_bindings"] = accepted_movements
        if allow_mouse:
            self.brief["mouse_buttons"] = list(dict.fromkeys([
                *self.brief.get("mouse_buttons", ()), *parsed["mouse_buttons"]]))
            self.brief["mouse_targets"] = list(dict.fromkeys([
                *self.brief.get("mouse_targets", ()), *parsed["mouse_targets"]]))
            self.brief["cursor_aim"] = bool(self.brief.get("cursor_aim"))
            self.brief["mouse"] = bool(self.brief.get("mouse") or parsed["mouse"])
            self.brief["fire"] = bool(self.brief.get("fire") or parsed["fire"])
        else:
            self.brief["mouse_buttons"] = []
            self.brief["mouse_targets"] = []
            self.brief["cursor_aim"] = False
            self.brief["mouse"] = False
            self.brief["fire"] = False
        new_arms = self._build_arms()
        if allow_mouse and parsed["fire"] and parsed["mouse_targets"]:
            buttons = parsed["mouse_buttons"] or ["left"]
            movement = [row["key"] for row in self.brief["movement_bindings"]]
            for target in parsed["mouse_targets"]:
                for button in buttons:
                    new_arms.append(("fire", target) if button == "left" else
                        ("fire", target, button))
                    for key in movement:
                        new_arms.append(("firekey", (*target, key)) if button == "left" else
                            ("firekey", (*target, key), button))
        self.arms = list(dict.fromkeys(new_arms))
        return [arm for arm in self.arms if arm not in before]

    def take_score_debug_events(self) -> tuple[dict[str, Any], ...]:
        events, self._score_debug_events = tuple(self._score_debug_events), []
        return events

    def _score_reward(self, readings, reward_eligible: bool, *,
                      reward_weight: float | None = None) -> None:
        """Store source-correlated score evidence against one verified invocation."""
        for reading in readings:
            if isinstance(reading, Mapping) and "verified_score_delta" in reading:
                history = reading.get("verified_executions", ())
                if reward_eligible and len(history) == 1:
                    execution = history[0]
                    execution_id, identity = execution["execution_id"], execution["arm"]
                    if self._register_verified_execution(execution_id, identity, execution):
                        delta = reading["verified_score_delta"]
                        value = max(-1.0, min(1.0, delta / self.score_reward_scale))
                        self._credit_execution_reward(execution_id, identity, value,
                            component="score", evidence_id=reading["source_observation_id"])
                continue
            if isinstance(reading, Mapping):
                cumulative_score = reading.get("value")
                source_timestamp = reading.get("source_timestamp_s")
                execution_history = reading.get("verified_executions", ()) or ()
                if source_timestamp is not None:
                    try:
                        source_timestamp = float(source_timestamp)
                    except (TypeError, ValueError, OverflowError):
                        source_timestamp = None
                    if source_timestamp is not None and not math.isfinite(source_timestamp):
                        source_timestamp = None
                target_arm = None
            else:
                cumulative_score = reading
                source_timestamp = None
                execution_history = ()
                target_arm = None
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
            identities = []
            if isinstance(reading, Mapping):
                observation_id = str(reading.get("source_observation_id") or "")
                if observation_id:
                    identities.append(("observation", observation_id))
            if source_timestamp is not None:
                identities.append(("timestamp", source_timestamp))
            if any(identity in self._processed_score_measurements
                    for identity in identities):
                if isinstance(reading, dict):
                    reading["attribution_status"] = "duplicate_reading"
                    reading["candidate_execution_ids"] = ()
                self._record_score_calculation(reading, previous=self.last_cumulative_score,
                    current=score, applied=0.0, target_arm=None,
                    status="duplicate_reading", candidate_ids=())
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
            for identity in identities:
                self._processed_score_measurements[identity] = None
            while len(self._processed_score_measurements) > 1024:
                self._processed_score_measurements.pop(
                    next(iter(self._processed_score_measurements)))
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
            if previous is not None and isinstance(reading, Mapping):
                if previous_timestamp is not None and source_timestamp is not None:
                    for execution in execution_history:
                        if not isinstance(execution, Mapping):
                            continue
                        execution_id = str(execution.get("execution_id") or "")
                        arm = execution.get("arm")
                        started = execution.get("started_at_s")
                        completed = execution.get("completed_at_s")
                        if (not execution_id or not isinstance(arm, tuple) or
                                not isinstance(started, (int, float)) or
                                not isinstance(completed, (int, float)) or
                                execution.get("physical_execution_status", "completed") !=
                                    "completed" or float(started) > source_timestamp or
                                float(completed) <= previous_timestamp or
                                float(completed) > source_timestamp):
                            continue
                        if not self._register_verified_execution(execution_id, arm, execution):
                            continue
                        candidates[execution_id] = execution
                candidate_ids = tuple(sorted(candidates))
                arms = {candidates[execution_id]["arm"] for execution_id in candidate_ids}
                rejection = ("ambiguous_multiple_executions" if len(candidate_ids) > 1 else
                    "no_execution_overlaps_measurement_interval" if not candidate_ids else None)
                if len(candidate_ids) == 1 and len(arms) == 1:
                    execution_id = candidate_ids[0]
                    target_arm = next(iter(arms))
                    delta = score - previous
                    component = max(-1.0, min(1.0,
                        delta / self.score_reward_scale))
                    evidence_id = str(reading.get("source_observation_id") or
                        f"score:{source_timestamp:.9f}")
                    self._credit_execution_reward(execution_id, target_arm, component,
                        component="score", available=True, evidence_id=evidence_id)
                    self._execution_reward_components[execution_id][
                        "attribution_candidates"] = list(candidate_ids)
                    status = "credited" if delta > 0 else "measured_zero"
                    applied = component
                    allocations.append({"execution_id": execution_id,
                        "arm": target_arm, "reward": component})
                elif len(candidate_ids) > 1:
                    status = "ambiguous_unattributed"
                elif score > previous:
                    status = "no_verified_execution"
                else:
                    status = "no_verified_execution" if source_timestamp is not None else "unmeasurable"
                if isinstance(reading, dict):
                    reading["candidate_execution_ids"] = candidate_ids
                    reading["reward_allocations"] = allocations
                    reading["attribution_status"] = status
                    reading["attribution_rejection_reason"] = rejection
            elif previous is not None and not isinstance(reading, Mapping):
                status = "unmeasurable"
            self._record_score_calculation(reading, previous=previous, current=score,
                applied=applied, target_arm=target_arm if target_arm else None,
                status=status, candidate_ids=candidate_ids, allocations=allocations)

    @staticmethod
    def _normalize_progress(delta: float, scale: float) -> float:
        return max(-1.0, min(1.0, float(delta) / max(1.0, abs(float(scale)))))

    @staticmethod
    def _redistributed_reward_weights(available: Mapping[str, bool]) -> dict[str, float]:
        # Kept under the historical name for compatibility. Missing evidence
        # contributes zero; it never increases another component's weight.
        return {"score": 0.50, "objective": 0.35, "visual": 0.15}

    @classmethod
    def _objective_progress(cls, previous, current, semantics, normalization_scale=None):
        if (not isinstance(semantics, Mapping) or
                not isinstance(previous, (int, float)) or
                not isinstance(current, (int, float))):
            return None
        previous, current = float(previous), float(current)
        scale = normalization_scale
        if not isinstance(scale, (int, float)) or not math.isfinite(float(scale)):
            scale = max(abs(previous), abs(current), 1.0)
        scale = max(1.0, abs(float(scale)))
        direction = str(semantics.get("direction") or "")
        delta = current - previous
        if direction == "increase":
            return cls._normalize_progress(delta, scale)
        if direction == "decrease":
            return cls._normalize_progress(-delta, scale)
        target = semantics.get("target_range")
        target_valid = (isinstance(target, (list, tuple)) and len(target) == 2 and
            all(isinstance(value, (int, float)) and math.isfinite(float(value))
                for value in target))
        if direction == "maintain" and not target_valid:
            return -cls._normalize_progress(abs(delta), scale)
        if direction not in {"maintain", "target_range"}:
            return None
        if not target_valid:
            return None
        low, high = sorted((float(target[0]), float(target[1])))
        before = max(low - previous, 0.0, previous - high)
        after = max(low - current, 0.0, current - high)
        return cls._normalize_progress(before - after, scale)

    def _register_verified_execution(self, execution_id, arm, execution) -> bool:
        """Validate and retain a completed native execution, including retired arms."""
        execution_id = str(execution_id or "")
        if (not execution_id or not isinstance(arm, tuple) or
                execution.get("physical_execution_status", "completed") != "completed"):
            return False
        record = self._execution_reward_components.get(execution_id)
        if record is not None:
            if record.get("arm") != arm:
                return False
            completed_at = execution.get("completed_at_s")
            if isinstance(completed_at, (int, float)) and math.isfinite(float(completed_at)):
                record.update(terminal=True, status="completed",
                    completed_at_s=float(completed_at))
                if not record.get("finalized"):
                    self._pending_reward_finalizations.add(execution_id)
            return True
        has_interval = (isinstance(execution.get("started_at_s"), (int, float)) and
            isinstance(execution.get("completed_at_s"), (int, float)) and
            math.isfinite(float(execution["started_at_s"])) and
            math.isfinite(float(execution["completed_at_s"])) and
            float(execution["started_at_s"]) <= float(execution["completed_at_s"]))
        if arm not in self.arms and not has_interval:
            return False
        self._execution_reward_components[execution_id] = {
            "arm": arm, "components": {}, "component_evidence": {},
            "available_components": set(), "applied": False,
            "resolves_failure": False,
            "terminal": True, "status": "completed",
            "completed_at_s": float(execution.get("completed_at_s", 0.0)),
            "execution_count": self.execution_counts.get(arm, 0.0)}
        self._pending_reward_finalizations.add(execution_id)
        return True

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
            value = self._objective_progress(previous, current, semantics,
                item.get("normalization_scale"))
            if value is None:
                continue
            direction = str(semantics.get("direction") or "")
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
                execution_id = str(execution.get("execution_id") or "")
                arm = execution.get("arm")
                if not isinstance(arm, tuple):
                    continue
                if not self._register_verified_execution(execution_id, arm, execution):
                    continue
                if execution_id:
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

    def _indicator_execution_rewards(self, changes):
        """Return normalized objective evidence keyed by verified invocation ID."""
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
            value = self._objective_progress(previous, current, semantics,
                item.get("normalization_scale"))
            if value is None:
                continue
            direction = str(semantics.get("direction") or "")
            execution_arms = {}
            for execution in item.get("executions", ()) or ():
                if not isinstance(execution, Mapping) or execution.get(
                        "physical_execution_status") != "completed":
                    continue
                execution_id = str(execution.get("execution_id") or "")
                arm = execution.get("arm")
                if (execution_id and isinstance(arm, tuple) and
                        self._register_verified_execution(execution_id, arm, execution)):
                    execution_arms[execution_id] = arm
            if len(execution_arms) != 1:
                continue
            execution_id, arm = next(iter(execution_arms.items()))
            parsed.append({"value": value, "kind": str(item.get("indicator_kind") or "resource"),
                "direction": direction, "execution_id": execution_id, "arm": arm,
                "evidence_id": str(item.get("source_observation_id") or
                    f"{item.get('indicator_name', 'indicator')}:{item.get('measurement_interval')}"),
                "indicator_name": str(item.get("indicator_name") or "indicator")})
        output = {}
        for row in parsed:
            if row["kind"] == "score":
                continue
            value = row["value"]
            record = output.setdefault(row["execution_id"], {
                "arm": row["arm"], "values": [], "evidence_ids": [],
                "indicator_names": [], "resolves_failure": False})
            record["values"].append(max(-1.0, min(1.0, value)))
            record["evidence_ids"].append(row["evidence_id"])
            record.setdefault("samples", []).append((row["indicator_name"],
                row["evidence_id"], value, bool(value > 0 and row["direction"] != "maintain")))
            record["indicator_names"].append(row["indicator_name"])
            record["resolves_failure"] |= bool(value > 0 and row["direction"] != "maintain")
        for execution_id, record in output.items():
            record["reward"] = max(-1.0, min(1.0,
                sum(record["values"]) / max(1, len(record["values"]))))
            record["evidence_ids"] = tuple(sorted(set(record["evidence_ids"])))
        return output

    def _credit_objective_evidence(self, execution_id, result):
        changed = False
        for indicator, source, value, resolves_failure in result["samples"]:
            changed |= self._credit_execution_reward(execution_id, result["arm"], value,
                component="objective", evidence_id=f"{source}:{indicator}",
                resolves_failure=resolves_failure)
        return changed

    def _indicator_rewards(self, changes) -> dict[tuple[Any, ...], tuple[float, bool]]:
        """Compatibility view that groups invocation evidence by script arm."""
        grouped = {}
        for record in self._indicator_execution_rewards(changes).values():
            arm = record["arm"]
            value, resolves = grouped.get(arm, (0.0, False))
            grouped[arm] = (max(-1.0, min(1.0, value + record["reward"])),
                resolves or record["resolves_failure"])
        return grouped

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
        self._score_debug_events.append({"event_type": "gcav4.score_reward_calculated",
            "previous_score": previous, "current_score": current,
            "applied_reward": float(applied),
            "rewarded_script_id": (str(target_arm[1]) if target_arm and
                len(target_arm) > 1 and target_arm[0] == "script" else None),
            "rewarded_native_action_arm": target_arm,
            "source_observation_id": (reading.get("source_observation_id")
                if isinstance(reading, Mapping) else None),
            "source_timestamp_s": (reading.get("source_timestamp_s")
                if isinstance(reading, Mapping) else None),
            "attribution_status": status,
            "candidate_execution_ids": list(candidate_ids),
            "rewarded_execution_id": (allocations[0].get("execution_id")
                if len(allocations) == 1 else None),
            "measurement_available": current is not None,
            "attribution_rejection_reason": ("ambiguous_multiple_executions"
                if status == "ambiguous_unattributed" else
                "no_execution_overlaps_measurement_interval"
                if status == "no_verified_execution" else None),
            "reward_allocations": [dict(row) for row in allocations]})

    @staticmethod
    def _elapsed_decay(elapsed_s: float) -> float:
        return math.exp(-max(0.0, float(elapsed_s)) / 30.0)

    def _build_arms(self) -> list[tuple[Any, ...]]:
        keys = self.brief["keys"] or ([*ARROWS, "Space"] if self._use_default_keys else [])
        arms: list[tuple[Any, ...]] = [("idle",)]
        arms.extend(("keys", (key,)) for key in keys)
        movement_bindings = [row for row in self.brief.get("movement_bindings", ())
            if row.get("key") in keys and row.get("direction") in {
                "left", "right", "up", "down"}]
        if not movement_bindings and not self._movement_bindings_authoritative:
            movement_bindings = [{"key": key,
                "direction": DEFAULT_MOVEMENT_DIRECTIONS[key]} for key in keys
                if key in DEFAULT_MOVEMENT_DIRECTIONS and key not in self._non_movement_keys]
        movement = [row["key"] for row in movement_bindings]
        if not self._discrete_movement:
            for first_index, first in enumerate(movement_bindings):
                for second in movement_bindings[first_index + 1:]:
                    directions = {first["direction"], second["direction"]}
                    if len(directions) == 1 or frozenset(directions) in OPPOSING_DIRECTIONS:
                        continue
                    arms.append(("keys", tuple(sorted((first["key"], second["key"])))))
        if "Space" in keys and not self._discrete_movement:
            arms.extend(("keys", (key, "Space")) for key in movement)
        if self.brief["mouse"]:
            buttons = self.brief.get("mouse_buttons", ())
            targets = self.brief.get("mouse_targets", ())
            if buttons:
                arms.extend(("click", target) if button == "left" else
                    ("click", target, button) for target in targets for button in buttons)
                arms.extend(("click", (x / 8, y)) if button == "left" else
                    ("click", (x / 8, y), button) for x in range(1, 8)
                    for y in (0.2, 0.4, 0.6, 0.625, 0.8) for button in buttons)
            if self.brief.get("cursor_aim"):
                aim_targets = targets or tuple((x, y) for x in (0.2, 0.5, 0.8)
                    for y in (0.25, 0.5, 0.75))
                arms.extend(("aim", target) for target in aim_targets)
            if self.brief["fire"] and buttons:
                for x in (0.2, 0.5, 0.8):
                    for y in (0.25, 0.5, 0.75):
                        for button in buttons:
                            arms.append(("fire", (x, y)) if button == "left" else
                                ("fire", (x, y), button))
                            arms.extend(("firekey", (x, y, key)) if button == "left" else
                                ("firekey", (x, y, key), button)
                                for key in movement if not self._discrete_movement)
        return list(dict.fromkeys(arms))

    @staticmethod
    def _point(info: Mapping[str, Any], fx: float, fy: float) -> tuple[int, int]:
        width, height = int(info.get("width", 1600)), int(info.get("height", 1000))
        return (min(width - 1, max(0, int(fx * width))),
                min(height - 1, max(0, int(fy * height))))

    @staticmethod
    def _learning_levels(identity):
        if (not isinstance(identity, tuple) or len(identity) != 2 or
                not isinstance(identity[0], tuple) or len(identity[0]) != 6 or
                not isinstance(identity[1], tuple) or len(identity[1]) != 2):
            return (identity,)
        signature, context = identity
        associations = context[1]
        native = ((*signature[:3], ("semantic_target",), *signature[4:])
            if isinstance(signature[3], str) else signature)
        levels = [("general", native)]
        behaviours = tuple(sorted({kind for kind, _ in associations}))
        if behaviours:
            levels.append(("behaviour", native, behaviours))
        levels.append(identity)
        return tuple(levels)

    def _ucb_value(self, identity, total, *, learned_rewards=True):
        count = self.execution_counts.get(identity, 0.0)
        mean = None
        for level in self._learning_levels(identity):
            reward, updates = self.stats.get(level, (0.0, 0.0))
            if updates:
                mean = reward / updates if mean is None else (reward + 2.0 * mean) / (updates + 2.0)
        if mean is None:
            mean = 1.0
        visual, visual_updates = self.visual_stats.get(identity, (0.0, 0.0))
        visual_mean = visual / visual_updates if visual_updates else 0.0
        exploration = .9 * math.sqrt(math.log(total + 2) / (count + .5))
        if not learned_rewards:
            return exploration
        return mean + exploration + .15 * visual_mean / (
            self.visual_update_counts.get(identity, 0) + 1)

    def select_gameplay_candidate(self, candidates, guidance_weight, reliability, *,
                                  fallback, score_override=None, ablation=None, use_ucb=True):
        unique = {}
        for order, candidate in enumerate(candidates):
            if (not candidate.feasible or use_ucb and ablation not in {"E01", "E02"} and
                    candidate.learning_identity in self._failure_excluded_arms):
                continue
            previous = unique.get(candidate.action_signature)
            if previous is None or (candidate.behaviour_score, candidate.behaviour_confidence) > (
                    previous[1].behaviour_score, previous[1].behaviour_confidence):
                unique[candidate.action_signature] = order, candidate
        pool = [candidate for _, candidate in sorted(unique.values(), key=lambda row: row[0])]
        pool = pool or [fallback]
        total = max(len(self._execution_attempt_ids), sum(self.execution_counts.values()))
        scores = {index: (score_override[candidate.proposed_arm] if score_override and
            candidate.proposed_arm in score_override else
            0.0 if not use_ucb or ablation == "E01" else
            self._ucb_value(candidate.learning_identity, total, learned_rewards=ablation != "E02"))
            for index, candidate in enumerate(pool)}
        behaviour = {index: candidate.behaviour_score for index, candidate in enumerate(pool)}
        weight = (guidance_weight * max(candidate.behaviour_confidence for candidate in pool) *
            max(.2, min(1.0, reliability)) if any(candidate.kinds for candidate in pool) else 0.0)
        if not use_ucb and (weight == 0 or len(set(behaviour.values())) == 1):
            exploration = [index for index, candidate in enumerate(pool)
                if candidate.proposed_arm != ("idle",)]
            selected = exploration[int(total) % len(exploration)] if exploration else 0
        else:
            selected = select_scored_action(scores, behaviour, weight)
        return pool[selected], pool, scores, behaviour, weight

    def _choose(self, *, candidates=None) -> tuple[Any, ...]:
        pool = self.arms if candidates is None else candidates
        total = max(len(self._execution_attempt_ids), sum(self.execution_counts.values()))
        scores = {arm: self._ucb_value(arm, total) for arm in pool}
        if not scores:
            raise ValueError("CPU exploration has no eligible action candidates")
        chosen = select_scored_action(scores, {}, 0.0)
        count = self.execution_counts.get(chosen, 0.0)
        self._last_selection_details = {"selection_value": scores[chosen],
            "selected_action": list(chosen), "execution_count": count}
        return chosen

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
        if arm[0] == "idle":
            return {"action": "wait", "duration": 0.2, "release_inputs": True}
        if arm[0] == "keys":
            return {"action": "press_keys", "keys": list(arm[1]), "duration": 0.2}
        x, y = self._point(info, *arm[1][:2])
        if arm[0] == "aim":
            return {"action": "mouse_move", "x": x, "y": y, "duration": 0.08}
        button = str(arm[2]) if len(arm) > 2 else "left"
        if arm[0] == "click":
            return {"action": "click", "x": x, "y": y, "button": button, "duration": 0.08}
        keys = [arm[1][2]] if arm[0] == "firekey" else []
        return {"action": "press_keys", "keys": keys, "buttons": [button],
                "x": x, "y": y, "duration": 0.2}

    def penalize_action(self, arm: tuple[Any, ...], *, message: str,
                        target_coordinates: tuple[float, float] | None = None,
                        penalty: float = -1.0, context_id: Any = None,
                        action_signature: Any = None,
                        execution_id: str | None = None) -> bool:
        """Record direct OCR failure evidence against one confirmed executed arm."""
        known = self._execution_reward_components.get(str(execution_id or ""))
        if known and known.get("learning_identity") is not None:
            arm = known["learning_identity"]
        if (arm not in self.arms and
                (not isinstance(known, Mapping) or known.get("arm") != arm)) or not str(message).strip():
            return False
        try:
            penalty_value = -abs(float(penalty))
        except (TypeError, ValueError, OverflowError):
            return False
        if not math.isfinite(penalty_value) or penalty_value == 0:
            return False
        if execution_id:
            self._credit_execution_reward(str(execution_id), arm, penalty_value,
                component="failure", available=True,
                evidence_id=f"failure:{message.strip()}", resolves_failure=False)
        else:
            self._credit_arm(arm, penalty_value, resolves_failure=False)
        self._failure_excluded_arms.add(arm)
        self._failure_context_by_arm[arm] = context_id
        failure_at = (float(self.last_elapsed) if math.isfinite(self.last_elapsed) else 0.0)
        self._failure_time_by_arm[arm] = failure_at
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
            "failed_at_s": failure_at,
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
                indicator_changes=(), execution_id: str | None = None,
                execution_arm: tuple[Any, ...] | None = None) -> None:
        """Update visual feedback and learning without advancing action selection."""
        info = observation.info
        episode_id = getattr(observation, "episode_id", None)
        if episode_id is None and isinstance(info, Mapping):
            episode_id = info.get("episode_id")
        episode_id = str(episode_id) if episode_id is not None else None
        observation_id = getattr(observation, "observation_id", None)
        duplicate_observation = (observation_id is not None and
            observation_id == self.previous_observation_id)
        episode_changed = (episode_id is not None and self.last_episode_id is not None and
            episode_id != self.last_episode_id)
        if episode_changed or (observation.elapsed_s < self.last_elapsed and
                not duplicate_observation):
            self.reset_game(info, episode_id=episode_id, allowed_keys=self._declared_keys,
                mouse_buttons=self._declared_mouse_buttons,
                discrete_movement=self._declared_discrete_movement,
                input_semantics=self._input_semantics)
        elif episode_id is not None:
            self.last_episode_id = episode_id
        self.last_elapsed = observation.elapsed_s
        self.decay = self._elapsed_decay(observation.elapsed_s)
        self.novelty_weight = 0.35 * self.decay
        self.reselection_probability = 0.08 * self.decay
        self._selection_info = info
        frame = getattr(observation, "decoded_frame", None)
        gray = (_gray(observation.image) if frame is None else np.asarray(
            frame.gray.resize((96, 60), Image.Resampling.BILINEAR), dtype=np.float32))
        if self.previous is None:
            difference = 0.0
            self.change_fraction = 0.0
        else:
            from agents._gcav4.observation_tools import (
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
        if novel:
            if len(self.seen) >= 4000:
                oldest = self.seen_order.popleft()
                self.seen.discard(oldest)
            self.seen.add(signature)
            self.seen_order.append(signature)
        readings = (cumulative_score,) if score_readings is None else tuple(score_readings)
        if action_had_input is None:
            action_had_input = self.arm != ("idle",)
        objective_rewards = self._indicator_execution_rewards(indicator_changes)
        visual_value = min(1.0, max(0.0, self.diff / 6.0) +
            (self.novelty_weight if novel else 0.0))
        if execution_id and (execution_arm in self.arms or
                str(execution_id) in self._execution_reward_components):
            record = self._execution_reward_components.setdefault(str(execution_id), {
                "arm": execution_arm, "components": {}, "component_evidence": {},
                "available_components": set(), "applied": False, "terminal": False,
                "execution_count": self.execution_counts.get(execution_arm, 0.0)})
            if reward_eligible and action_had_input:
                self._credit_execution_reward(str(execution_id), record["arm"],
                    visual_value, component="visual", available=True,
                    evidence_id=str(getattr(observation, "observation_id", "") or
                        f"visual:{observation.elapsed_s}"), resolves_failure=False)
        for candidate_id, result in objective_rewards.items():
            changed = self._credit_objective_evidence(candidate_id, result)
            if not changed:
                continue
            self._score_debug_events.append({"event_type":
                "gcav4.objective_reward_calculated",
                "state": "measured_zero" if result["reward"] == 0.0 else "completed",
                "native_action_arm": result["arm"], "execution_id": candidate_id,
                "objective_component": float(result["reward"]),
                "objective_weight": 0.35,
                "applied_reward": float(result["reward"] * 0.35),
                "source_observation_ids": list(result["evidence_ids"]),
                "credited_native_arms": [result["arm"]],
                "attribution_candidates": [candidate_id],
                "learning_eligible": True})
        rewarded_ids = set(objective_rewards)
        for item in indicator_changes or ():
            if not isinstance(item, Mapping):
                continue
            executions = [row for row in item.get("executions", ()) or ()
                if isinstance(row, Mapping) and row.get("execution_id") and
                    row.get("physical_execution_status") == "completed"]
            candidates = sorted({str(row["execution_id"]) for row in executions})
            if len(candidates) <= 1 or rewarded_ids.intersection(candidates):
                continue
            self._score_debug_events.append({"event_type":
                "gcav4.objective_reward_calculated",
                "state": "ambiguous_unattributed", "script_id": None,
                "execution_id": None, "objective_component": None,
                "applied_reward": 0.0, "measurement_available": True,
                "attribution_candidates": candidates,
                "attribution_rejection_reasons": ["ambiguous_multiple_executions"],
                "learning_eligible": False})
        self._score_reward(readings, reward_eligible)
        self.finalize_execution_rewards(now_s=float(observation.elapsed_s))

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
                        isinstance(item.get("arm"), tuple) and
                        isinstance(item.get("started_at_s"), (int, float)) and
                        isinstance(item.get("completed_at_s"), (int, float)) and
                        self._register_verified_execution(str(item.get("execution_id") or ""),
                            item.get("arm"), item) and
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

    def select_action(self, *, excluded_arms=()) -> dict[str, Any]:
        """Select and return one native action from the UCB policy."""
        excluded = set(excluded_arms or ())
        candidates = [arm for arm in self.arms if arm not in excluded]
        if not candidates:
            candidates = [("idle",)]
        self.arm = self._choose(candidates=candidates)
        self.arm_age = 0
        self.last_kind = "arm"
        self._last_selection_details = {"mechanism": "ucb_native_action",
            "selected_arm": self.arm, **getattr(self, "_last_ucb_details", {})}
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
        if not self.learn_actions:
            return
        if getattr(self, "_reward_batch", None) is not None:
            previous_reward, previous_resolution = self._reward_batch.get(arm, (0.0, False))
            self._reward_batch[arm] = (previous_reward + float(reward),
                previous_resolution or bool(resolves_failure and reward > 0))
            return
        self._apply_arm_credit(arm, reward, resolves_failure=resolves_failure)

    def _apply_arm_credit(self, arm: tuple[Any, ...], reward: float, *,
                          resolves_failure: bool = True) -> None:
        if reward > 0 and resolves_failure:
            self._resolve_failure_exclusion(arm,
                successful_at_s=(self.last_elapsed if math.isfinite(self.last_elapsed) else 0.0),
                context_id=self._selection_context_id)
        self._direct_credit_sequence += 1
        sequence = self._direct_credit_sequence
        at = self.last_elapsed if math.isfinite(self.last_elapsed) else 0.0
        direct_id = f"direct:{at:020.9f}:{sequence:012d}"
        ledger = self._reward_contributions.setdefault(arm, {})
        ledger[direct_id] = {"execution_id": direct_id, "completed_at_s": at,
            "reward": float(reward), "resolves_failure": bool(resolves_failure and reward > 0)}
        key = (at, direct_id)
        if key >= self._latest_reward_contribution_key.get(arm, (float("-inf"), "")):
            self._latest_reward_contribution_key[arm] = key
        row = self.stats.setdefault(arm, [0.0, 0.0])
        row[0] = row[0] * 0.92 + reward
        row[1] = row[1] * 0.92 + 1.0
        self.reward_update_counts[arm] = self.reward_update_counts.get(arm, 0) + 1

    def _resolve_failure_exclusion(self, arm: tuple[Any, ...], *,
                                   successful_at_s: float,
                                   context_id: Any) -> bool:
        failure_at = self._failure_time_by_arm.get(arm)
        failure_context = self._failure_context_by_arm.get(arm)
        if (failure_at is None or not math.isfinite(float(successful_at_s)) or
                float(successful_at_s) <= float(failure_at) or
                context_id != failure_context):
            return False
        self._failure_excluded_arms.discard(arm)
        self._failure_context_by_arm.pop(arm, None)
        self._failure_time_by_arm.pop(arm, None)
        signature = self._action_signatures.get(arm)
        for failure in self.failure_evidence:
            if (failure.get("arm") == arm or
                    signature is not None and failure.get("action_signature") == signature):
                failed_at = failure.get("failed_at_s")
                if (failure.get("context_id") == context_id and
                        isinstance(failed_at, (int, float)) and
                        float(failed_at) < float(successful_at_s)):
                    failure["resolved_by_objective_progress"] = True
        return True

    def _credit_execution_reward(self, execution_id: str, arm: tuple[Any, ...],
                                 reward: float, *, component: str,
                                 available: bool = True, evidence_id: str | None = None,
                                 resolves_failure: bool = True) -> bool:
        """Aggregate measured evidence by invocation without observation-count bias."""
        execution_id = str(execution_id or "")
        component = str(component)
        known = self._execution_reward_components.get(execution_id)
        if (not execution_id or (arm not in self.arms and
                (not isinstance(known, Mapping) or known.get("arm") != arm)) or component not in {
                "score", "objective", "visual", "failure", "behaviour_progress"}):
            return False
        if not available and not isinstance(known, Mapping):
            return False
        record = self._execution_reward_components.setdefault(execution_id,
            {"arm": arm, "components": {}, "component_evidence": {},
             "available_components": set(), "applied": False, "terminal": False,
             "resolves_failure": False,
             "execution_count": self.execution_counts.get(arm, 0.0)})
        if record["arm"] != arm:
            return False
        evidence_key = str(evidence_id or f"{component}:default")
        all_evidence = record.setdefault("component_evidence", {})
        evidence = all_evidence.setdefault(component, {})
        resolution_evidence = record.setdefault("objective_resolution_evidence", {})
        value = float(reward)
        prior_exists = evidence_key in evidence
        prior_value = evidence.get(evidence_key)
        prior_available = component in record.setdefault("available_components", set())
        resolution_value = bool(component == "objective" and resolves_failure and value > 0)
        prior_resolution = resolution_evidence.get(evidence_key)
        if available:
            changed = (not prior_exists or float(prior_value) != value or
                not prior_available or (component == "objective" and
                    prior_resolution != resolution_value))
            if not changed:
                return False
            # Evidence identifiers refer to a source observation. A later
            # authoritative reading for that observation replaces its value.
            evidence[evidence_key] = value
            record["available_components"].add(component)
            if component == "objective":
                resolution_evidence[evidence_key] = resolution_value
        else:
            if not prior_exists:
                return False
            evidence.pop(evidence_key, None)
            if not evidence:
                all_evidence.pop(component, None)
                record["available_components"].discard(component)
            if component == "objective":
                resolution_evidence.pop(evidence_key, None)
            changed = True
        record["resolves_failure"] = any(resolution_evidence.values())
        self._refresh_execution_components(record)
        if record.get("finalized"):
            self._reconcile_finalized_execution(execution_id, record)
            self._append_execution_reward_event(execution_id, record,
                update_reason="late_component")
        return changed

    @staticmethod
    def _refresh_execution_components(record: dict[str, Any]) -> None:
        evidence = record.get("component_evidence", {})
        components = record.setdefault("components", {})
        for name in tuple(components):
            if not evidence.get(name):
                components.pop(name, None)
        for name, samples in evidence.items():
            values = list(samples.values())
            if not values:
                continue
            if name == "visual":
                components[name] = max(values)
            elif name == "score":
                components[name] = max(-1.0, min(1.0, sum(values)))
            elif name == "failure":
                components[name] = min(values)
            else:
                components[name] = max(-1.0, min(1.0,
                    sum(values) / len(values)))

    def mark_execution_terminal(self, execution_id: str, arm: tuple[Any, ...], *,
                                completed_at_s: float, status: str = "completed") -> bool:
        execution_id = str(execution_id or "")
        known = self._execution_reward_components.get(execution_id)
        if (not execution_id or status != "completed" or
                (arm not in self.arms and
                    (not isinstance(known, Mapping) or known.get("arm") != arm))):
            return False
        record = self._execution_reward_components.setdefault(execution_id,
            {"arm": arm, "components": {}, "component_evidence": {},
             "available_components": set(), "applied": False,
             "execution_count": self.execution_counts.get(arm, 0.0)})
        if record["arm"] != arm:
            return False
        record["terminal"] = True
        record["status"] = str(status)
        record["completed_at_s"] = float(completed_at_s)
        if not record.get("finalized"):
            self._pending_reward_finalizations.add(execution_id)
        return True

    def _rebuild_arm_stats(self, arm: tuple[Any, ...]) -> None:
        ledger = self._reward_contributions.get(arm, {})
        total = updates = 0.0
        ordered_ledger = sorted(ledger.values(), key=lambda item: (
            float(item.get("completed_at_s", 0.0)), item["execution_id"]))
        for row in ordered_ledger:
            total = total * 0.92 + float(row["reward"])
            updates = updates * 0.92 + 1.0
        if ledger:
            self.stats[arm] = [total, updates]
            self.reward_update_counts[arm] = len(ledger)
            latest = ordered_ledger[-1]
            self._latest_reward_contribution_key[arm] = (
                float(latest.get("completed_at_s", 0.0)),
                str(latest.get("execution_id", "")))
        else:
            self.stats.pop(arm, None)
            self.reward_update_counts.pop(arm, None)
            self._latest_reward_contribution_key.pop(arm, None)
        visual = self._visual_contributions.get(arm, {})
        visual_total = visual_updates = 0.0
        ordered_visual = sorted(visual.values(), key=lambda item: (
            float(item.get("completed_at_s", 0.0)), item["execution_id"]))
        for row in ordered_visual:
            visual_total = visual_total * 0.92 + float(row["reward"])
            visual_updates = visual_updates * 0.92 + 1.0
        if visual:
            self.visual_stats[arm] = [visual_total, visual_updates]
            self.visual_update_counts[arm] = len(visual)
            latest_visual = ordered_visual[-1]
            self._latest_visual_contribution_key[arm] = (
                float(latest_visual.get("completed_at_s", 0.0)),
                str(latest_visual.get("execution_id", "")))
        else:
            self.visual_stats.pop(arm, None)
            self.visual_update_counts.pop(arm, None)
            self._latest_visual_contribution_key.pop(arm, None)

    def _reconcile_finalized_execution(self, execution_id: str,
                                       record: dict[str, Any]) -> None:
        arm = record["arm"]
        available = set(record.get("available_components", ()))
        components = record.get("components", {})
        score = float(components.get("score", 0.0))
        objective = float(components.get("objective", 0.0))
        failure = float(components.get("failure", 0.0))
        visual = float(components.get("visual", 0.0))
        effective_objective = min(objective, failure) if "failure" in available else objective
        behaviour = float(components.get("behaviour_progress", 0.0))
        learned_available = bool(available & {"score", "objective", "failure", "behaviour_progress"})
        learned_reward = max(-1.0, min(1.0,
            0.50 * score + 0.35 * effective_objective + 0.20 * behaviour))
        combined_reward = max(-1.0, min(1.0, learned_reward + 0.15 * visual))
        record.update({"learned_reward": learned_reward,
            "combined_reward": combined_reward, "learned_available": learned_available})
        if not self.learn_actions:
            return
        for level in self._learning_levels(arm):
            self._reconcile_learning_level(execution_id, record, level, available,
                learned_available, learned_reward, effective_objective, visual)

    def _reconcile_learning_level(self, execution_id, record, arm, available,
                                  learned_available, learned_reward, effective_objective, visual):
        contributions = self._reward_contributions.setdefault(arm, {})
        completed_at = float(record.get("completed_at_s", 0.0))
        rebuild = False
        if learned_available:
            previous = contributions.get(execution_id)
            contribution = {"execution_id": execution_id,
                "completed_at_s": completed_at, "reward": learned_reward,
                "resolves_failure": bool(record.get("resolves_failure") and
                    effective_objective > 0)}
            contributions[execution_id] = contribution
            record["applied"] = True
            if previous is not None:
                rebuild = (float(previous.get("completed_at_s", 0.0)) != completed_at or
                    float(previous.get("reward", 0.0)) != learned_reward)
                key = (completed_at, execution_id)
                if key >= self._latest_reward_contribution_key.get(
                        arm, (float("-inf"), "")):
                    self._latest_reward_contribution_key[arm] = key
            else:
                latest = self._latest_reward_contribution_key.get(
                    arm, (float("-inf"), ""))
                if (completed_at, execution_id) >= latest:
                    total, updates = self.stats.get(arm, (0.0, 0.0))
                    self.stats[arm] = [total * .92 + learned_reward, updates * .92 + 1.0]
                    self.reward_update_counts[arm] = self.reward_update_counts.get(arm, 0) + 1
                    self._latest_reward_contribution_key[arm] = (completed_at, execution_id)
                else:
                    rebuild = True
        else:
            rebuild = contributions.pop(execution_id, None) is not None
            record["applied"] = False
        visuals = self._visual_contributions.setdefault(arm, {})
        if "visual" in available:
            previous_visual = visuals.get(execution_id)
            visuals[execution_id] = {"execution_id": execution_id,
                "completed_at_s": completed_at, "reward": visual}
            if previous_visual is None:
                latest_visual = self._latest_visual_contribution_key.get(
                    arm, (float("-inf"), ""))
                if (completed_at, execution_id) >= latest_visual:
                    total, updates = self.visual_stats.get(arm, (0.0, 0.0))
                    self.visual_stats[arm] = [total * .92 + visual, updates * .92 + 1.0]
                    self.visual_update_counts[arm] = self.visual_update_counts.get(arm, 0) + 1
                    self._latest_visual_contribution_key[arm] = (completed_at, execution_id)
                else:
                    rebuild = True
            elif (float(previous_visual.get("completed_at_s", 0.0)) != completed_at or
                    float(previous_visual.get("reward", 0.0)) != visual):
                rebuild = True
        else:
            rebuild = visuals.pop(execution_id, None) is not None or rebuild
        if rebuild:
            self._rebuild_arm_stats(arm)
        if arm == record["arm"] and record.get("resolves_failure") and effective_objective > 0:
            self._resolve_failure_exclusion(arm, successful_at_s=completed_at,
                context_id=record.get("context_id"))

    def finalize_execution_rewards(self, *, now_s: float, force: bool = False) -> tuple[dict[str, Any], ...]:
        finalized = []
        pending = sorted(self._pending_reward_finalizations, key=lambda execution_id: (
            float(self._execution_reward_components.get(execution_id, {}).get(
                "completed_at_s", 0.0)), execution_id))
        for execution_id in pending:
            record = self._execution_reward_components.get(execution_id)
            if (record is None or not record.get("terminal") or record.get("finalized") or
                    not force and float(now_s) < float(record.get("completed_at_s", 0.0)) +
                        self.reward_settle_s):
                continue
            record["finalized"] = True
            self._refresh_execution_components(record)
            self._reconcile_finalized_execution(execution_id, record)
            self._pending_reward_finalizations.discard(execution_id)
            self._finalized_execution_ids.add(execution_id)
            finalized.append(self._append_execution_reward_event(execution_id, record,
                update_reason="finalized"))
        return tuple(row for row in finalized if row is not None)

    def _append_execution_reward_event(self, execution_id: str,
            record: Mapping[str, Any], *, update_reason: str) -> dict[str, Any]:
        arm = record.get("arm")
        event = {"event_type": "gcav4.cpu_reward_update",
            "script_id": (str(arm[1]) if isinstance(arm, tuple) and len(arm) > 1 and
                arm[0] == "script" else None),
            "native_action_arm": arm,
            "execution_id": str(execution_id),
            "action_signature": record.get("action_signature"),
            "learning_identity": record.get("learning_identity"),
            "source_observation_id": record.get("source_observation_id"),
            "components": {name: record.get("components", {}).get(name)
                for name in ("score", "objective", "failure", "visual", "behaviour_progress")},
            "measurement_availability": {name: name in record.get(
                "available_components", ()) for name in ("score", "objective",
                    "failure", "visual", "behaviour_progress")},
            "combined_reward": record.get("combined_reward"),
            "learned_reward": record.get("learned_reward"),
            "learned_mean_reward": self._mean_reward(arm),
            "execution_count": self.execution_counts.get(arm, 0.0),
            "reward_update_count": self.reward_update_counts.get(arm, 0),
            "visual_update_count": self.visual_update_counts.get(arm, 0),
            "attribution_candidates": list(record.get("attribution_candidates", ())),
            "attribution_rejection_reasons": list(record.get(
                "attribution_rejection_reasons", ())),
            "update_reason": update_reason,
            "learning_updated": self.learn_actions and bool(record.get("learned_available")),
            "learning_levels": self._learning_levels(arm) if self.learn_actions else (),
            "visual_learning_updated": self.learn_actions and "visual" in record.get(
                "available_components", ())}
        self._score_debug_events.append(event)
        return event

    def _mean_reward(self, arm: tuple[Any, ...]) -> float:
        total, count = self.stats.get(arm, (0.0, 0.0))
        return float(total) / float(count) if count else 1.0

