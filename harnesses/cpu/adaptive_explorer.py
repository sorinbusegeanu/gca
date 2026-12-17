"""Seeded UCB action exploration driven exclusively by public visual observations."""

from __future__ import annotations

import asyncio
import itertools
import copy
import hashlib
import json
import math
import re
import time
import uuid
import logging
import threading
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Callable

from harnesses.actions import ActionContract, ActionPlan, normalize_key
from harnesses.base import Decision, HarnessContext, HarnessObservation
from harnesses.runtime import AssessmentSignal, ControllerProposal, StrategicGuidance
from harnesses.learning import GameKnowledgeStore

from .visual import VisualPerformanceAssessor
from .tracking import SEMANTIC_ROLES, SurvivalAssessor, VisualTrack


DYNAMIC_CANDIDATE_PREFIXES = (
    "click:", "approach:", "avoid:", "navigate:", "spatial-plan:")
LOGGER = logging.getLogger(__name__)


_OBJECTIVES = {
    "survival": ("survive", "survival", "avoid", "last as long", "health"),
    "collection": ("collect", "gather", "pick up", "coin", "item"),
    "navigation": ("reach", "navigate", "escape", "move to", "destination"),
    "combat": ("shoot", "attack", "enemy", "defeat", "destroy", "fight"),
    "puzzle": ("solve", "match", "puzzle", "sequence", "combine"),
}
_KEY_ALIASES = {
    "left": "ArrowLeft", "right": "ArrowRight", "up": "ArrowUp", "down": "ArrowDown",
    "spacebar": "Space", "space": "Space", "enter": "Enter", "return": "Enter",
    "esc": "Escape", "escape": "Escape",
}


@dataclass(frozen=True, slots=True)
class ExplorerConfig:
    seed: int = 67
    exploration_c: float = 0.8
    max_actions: int = 32
    max_keys_per_action: int = 2
    durations_s: tuple[float, ...] = (0.2, 0.4, 0.8)
    history_size: int = 8
    stagnation_window: int = 6
    require_verified_execution: bool = False
    objective_reward_enabled: bool = False
    objective_reward_weight: float = .35
    exploration_reward_weight: float = .40
    controllability_reward_weight: float = .25
    min_measurement_confidence: float = .45
    min_indicator_confidence: float = .50
    min_objective_relevance: float = .50
    min_attribution_confidence: float = .70

    def __post_init__(self) -> None:
        if self.exploration_c < 0 or self.max_actions < 1 or self.max_keys_per_action < 1:
            raise ValueError("exploration_c must be non-negative and action limits positive")
        if not self.durations_s or any(duration <= 0 for duration in self.durations_s):
            raise ValueError("durations_s must contain positive action-trial horizons")
        if self.history_size < 2 or self.stagnation_window < 1:
            raise ValueError("visual history must be >=2 and stagnation_window positive")
        weights = (self.objective_reward_weight, self.exploration_reward_weight,
                   self.controllability_reward_weight)
        if any(not math.isfinite(value) or value < 0 or value > 1 for value in weights) or not math.isclose(sum(weights), 1.0):
            raise ValueError("objective, exploration, and controllability reward weights must be in [0,1] and sum to 1")


class AdaptiveExplorer:
    """GameplayController implementation. No evaluator state enters this class."""

    controller_id = "cpu-adaptive-explorer-v2"
    collision_risk_threshold = .45

    def __init__(self, config: ExplorerConfig | None = None, *,
                 knowledge_store: GameKnowledgeStore | None = None):
        self.config = config or ExplorerConfig()
        self.knowledge_store = knowledge_store or GameKnowledgeStore()
        self._knowledge_game_id: str | None = None
        self._provisional_action_memory: list[dict[str, Any]] = []
        self._memory_revalidation_tasks: dict[asyncio.Task, dict[str, Any]] = {}
        self._memory_write_tasks: set[asyncio.Task] = set()
        self._memory_revalidating_ids: set[str] = set()
        self._memory_applied_ids: set[str] = set()
        self._memory_rejected_ids: set[str] = set()
        self._last_memory_write_s: dict[str, float] = {}
        self._memory_write_lock = threading.Lock()
        self.assessor = VisualPerformanceAssessor(stagnation_window=self.config.stagnation_window)
        self.action_contract = ActionContract(max_actions=1, duration_policy="optional")
        self.rng = __import__("random").Random(self.config.seed)
        self.candidates: list[dict[str, Any]] = []
        self._tactical_candidates: dict[str, dict[str, Any]] = {}
        self._current_scene_id: str | None = None
        self._current_objective_id: str | None = None
        self._dynamic_scene: dict[str, Any] | None = None
        self.stats: dict[tuple[str, str], list[float]] = {}
        self.exploration_reward_sums: dict[tuple[str, str], float] = {}
        self.controllability_reward_sums: dict[tuple[str, str], float] = {}
        self.exploration_reward_counts: dict[tuple[str, str], int] = {}
        self.controllability_reward_counts: dict[tuple[str, str], int] = {}
        self._counted_trial_ids: set[str] = set()
        self._physically_dispatched_candidate_ids: set[str] = set()
        self._dispatch_confirmed_trial_ids: set[str] = set()
        self._primitive_coverage_cursor = 0
        self._trial_component_values: dict[str, dict[str, Any]] = {}
        self.objective_reward_stats: dict[tuple[str, str], list[float]] = {}
        self.objective_outcome_counts: dict[str, dict[str, int]] = {
            name: {} for name in ("positive", "negative", "neutral", "unknown")}
        self._objective_outcome_ids: set[str] = set()
        self.unverified_objective_outcomes: list[dict[str, Any]] = []
        self.objective_evidence_state = "unknown"
        self.last_selection_scores: list[dict[str, Any]] = []
        self.last_decision_stages_s: dict[str, float] = {}
        self._candidate_contexts: dict[str, str] = {}
        self._candidate_semantic_ids: dict[str, str] = {}
        self.last_reward_updates: list[dict[str, Any]] = []
        self.duration_levels: dict[str, int] = {}
        self.context_duration_levels: dict[tuple[str, str], int] = {}
        self._pending: tuple[str, str, float] | None = None
        self._deferred_pending: dict[str, tuple[str, str, float]] = {}
        self._external_candidate_trials: dict[tuple[str, str], str] = {}
        self._external_candidate_ids: set[str] = set()
        self._last_observation: HarnessObservation | None = None
        self._last_features = None
        self._last_signal: AssessmentSignal | None = None
        self.objective_categories: tuple[str, ...] = ()
        self._base_candidates: list[dict[str, Any]] = []
        self._semantic_context: tuple[str, ...] = ()
        self._context_dimensions: dict[str, str] = {"objective": "unknown",
            "lifecycle": "unknown", "player": "unknown", "target": "unknown",
            "threat": "unknown", "strategy": "unknown", "execution": "unknown",
            "outcome": "unknown"}
        self._last_outcome_label = "unknown"
        self._last_outcome_at_s = 0.0
        self._knowledge_events: list[dict[str, Any]] = []
        self._pending_learning_events: list[dict[str, Any]] = []
        self._scene_candidate_hash: str | None = None
        self._scene_candidate_count = 0
        self._allowed_keys: set[str] = set()
        self._continuous_keys: set[str] = set()
        self._discrete_keys: set[str] = set()
        self._allow_mouse = False
        self.survival_assessor = SurvivalAssessor()
        self.last_survival_signal = None
        self.public_brief = ""
        self.viewport = (1280, 720)
        self._decision_index = 0
        self.recovery_count = 0
        self._active_trial_action: int | None = None
        self.last_selected_action_index: int | None = None
        self.last_selected_candidate_id: str | None = None
        self.last_selected_trial_id: str | None = None
        self._active_trial_candidate_id: str | None = None
        self._active_trial_remaining = 0
        self._active_trial_id: str | None = None
        self._active_trial_context_key: str | None = None
        self._active_trial_started_at_s: float | None = None
        self._active_trial_execution_started_at_s: float | None = None
        self._active_trial_window_trial_id: str | None = None
        self._active_trial_window_started_at_s: float | None = None
        self._active_trial_max_duration_s = 0.2
        self._active_trial_last_rerank_at_s: float | None = None
        self._active_trial_expected_effect = "produce observable objective progress"
        self._active_trial_context_dimensions: dict[str, str] = {}
        self._trial_interruption_reason: str | None = None
        self._release_before_next_action = False
        self._last_selected_candidate_id: str | None = None
        self._last_selected_at_s = 0.0
        self._avoid_candidate_once: str | None = None
        self.last_trial_event: dict[str, Any] = {}
        self.last_trial_horizon_s = 0.2
        self._guidance: StrategicGuidance | None = None
        self._guidance_signature: tuple[Any, ...] | None = None
        self._episode_id: str | None = None
        self._scene_generation = 0
        self.scene_id = "episode:0"
        self.last_guidance_effect: dict[str, Any] = {}
        self.last_penalty_effect: dict[str, Any] = {}
        self._action_penalties: dict[str, float] = {}
        self._mechanics_preferences: dict[str, float] = {}
        self._effect_preferences: dict[str, float] = {}
        self._tactical_candidate_id: str | None = None
        self._tactical_preference_weight: float = 0.0
        self._tactical_authority = "advisory"
        self._tactical_behavior: dict[str, str | None] = {}
        self._sequence_preferences: dict[str, float] = {}
        self._behavior_candidate_id: str | None = None
        self._behavior_state: dict[str, Any] = {}
        self._behavior_states: dict[str, dict[str, Any]] = {}
        self._behavior_plan_state: dict[str, Any] = {}
        self._behavior_candidate_ids: set[str] = set()
        self._strategic_behavior_candidate_id: str | None = None
        self._strategic_behavior_state: dict[str, Any] | None = None
        self._objective_reward_event_ids: set[str] = set()
        self._recent_objective_by_candidate: dict[str, dict[str, Any]] = {}
        self.objective_reward_updates: list[dict[str, Any]] = []

    @staticmethod
    def parse_objectives(text: str) -> tuple[str, ...]:
        normalized = text.lower()
        return tuple(key for key, cues in _OBJECTIVES.items() if any(cue in normalized for cue in cues))

    @staticmethod
    def build_action_space(controls: Any, text: str, *, max_actions: int = 32,
                           max_keys_per_action: int = 2) -> list[dict[str, Any]]:
        allowed = set(getattr(controls, "allowed_keys", set()) or set())
        # Multi-character names are case-insensitive; single-letter keys must be
        # uppercase and look like a control (quoted, after an input verb, or listed).
        tokens = re.findall(r"(?<![A-Za-z0-9])(?:Arrow(?:Left|Right|Up|Down)|Space(?:bar)?|Enter|Return|Escape|Esc|Shift|Control|Ctrl|Alt)(?![A-Za-z0-9])", text, re.I)
        parsed = {_KEY_ALIASES.get(token.lower(), normalize_key(token) or token) for token in tokens}
        for match in re.finditer(r"(?<![A-Za-z0-9])([A-Z])(?![A-Za-z0-9])", text):
            start, end = match.span(1)
            left, right = text[max(0, start - 18):start].lower(), text[end:end + 18].lower()
            adjacent_listing = (start > 0 and text[start - 1] in "'/,+") or (end < len(text) and text[end] in "'/,+")
            input_verb = re.search(r"(?:press|hold|use|key|keys)\s*$", left) is not None
            if adjacent_listing or input_verb:
                parsed.add(_KEY_ALIASES.get(match.group(1).lower(), match.group(1).lower()))
        for match in re.finditer(r"(?<![A-Za-z0-9])([A-Z])\s*(?:/|,|and|or)\s*([A-Z])(?![A-Za-z0-9])", text):
            parsed.update((match.group(1).lower(), match.group(2).lower()))
        if re.search(r"\barrows?\b", text, re.I):
            parsed.update({"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"})
        if re.search(r"\bWASD\b", text):
            parsed.update({"w", "a", "s", "d"})
        parsed = {_KEY_ALIASES.get(key.lower(), key) for key in parsed}
        keys = sorted((allowed & parsed) if allowed else parsed)
        lifecycle = {_KEY_ALIASES.get(str(key).lower(), normalize_key(str(key)) or str(key))
                     for key in (getattr(controls, "lifecycle_keys", set()) or set())}
        keys = [key for key in keys if key not in lifecycle]
        semantics = getattr(controls, "input_semantics", {}) or {}
        discrete = {_KEY_ALIASES.get(str(key).lower(), normalize_key(str(key)) or str(key))
                    for key, kind in semantics.items() if kind == "discrete"}
        continuous = {_KEY_ALIASES.get(str(key).lower(), normalize_key(str(key)) or str(key))
                      for key, kind in semantics.items() if kind == "continuous"}
        ambiguous = {_KEY_ALIASES.get(str(key).lower(), normalize_key(str(key)) or str(key))
                     for key, kind in semantics.items() if kind == "ambiguous"}
        wants_right_click = bool(re.search(r"right[- ]click|right mouse button", text, re.I))
        # Include a central upper-menu target as well as broad screen coverage.
        # Several games place their primary start control above the screen center.
        mouse_enabled = bool(getattr(controls, "allow_clicks", True))
        mouse_slots = (15 + int(wants_right_click)) if mouse_enabled else 0
        actions: list[dict[str, Any]] = []
        for key in keys:
            if key in discrete:
                actions.append({"action": "press_key", "key": key, "duration": 0.05})
            elif key in continuous:
                actions.append({"action": "set_keys", "keys": [key], "duration": 0.2})
            else:
                # Ambiguous and undocumented documented controls are tested with
                # discrete pulses first; a separate hold candidate remains available.
                actions.append({"action": "press_key", "key": key, "duration": 0.05})
                if key in ambiguous or key not in discrete | continuous:
                    actions.append({"action": "set_keys", "keys": [key], "duration": 0.2})
        if max_keys_per_action >= 2:
            combo_budget = max(0, max_actions - len(actions) - mouse_slots)
            holdable = [key for key in keys if key not in discrete]
            actions.extend({"action": "set_keys", "keys": [a, b], "duration": 0.2}
                           for a, b in itertools.islice(itertools.combinations(holdable, 2), combo_budget))
        if mouse_enabled:
            mouse_points = ((0.5, 0.5), (0.5, 0.375), (0.5, 0.625), (0.5, 0.7), (0.5, 0.85))
            actions.extend({"action": "click", "x": x, "y": y, "coordinate_space": "normalized", "button": "left"}
                           for x, y in mouse_points)
            actions.extend({"action": "click_hold", "x": x, "y": y, "coordinate_space": "normalized", "button": "left", "duration": 0.2}
                           for x, y in mouse_points)
            if wants_right_click:
                actions.append({"action": "click", "x": 0.5, "y": 0.5, "coordinate_space": "normalized", "button": "right"})
            actions.extend({"action": "mouse_move", "x": x, "y": y, "coordinate_space": "normalized"}
                           for x, y in ((0.5, 0.5), (0.25, 0.5), (0.75, 0.5), (0.5, 0.25), (0.5, 0.75)))
        if not actions:
            actions.append({"action": "wait", "duration": 0.2})
        return actions[:max(1, max_actions)]

    async def activate(self, context: HarnessContext) -> None:
        await self._flush_memory_tasks()
        self._memory_revalidation_tasks.clear()
        self._memory_revalidating_ids.clear()
        self._memory_applied_ids.clear()
        self._memory_rejected_ids.clear()
        self.stats.clear()
        self.exploration_reward_sums.clear()
        self.controllability_reward_sums.clear()
        self.exploration_reward_counts.clear()
        self.controllability_reward_counts.clear()
        self._counted_trial_ids.clear()
        self._physically_dispatched_candidate_ids.clear()
        self._dispatch_confirmed_trial_ids.clear()
        self._primitive_coverage_cursor = 0
        self._trial_component_values.clear()
        self.objective_reward_stats.clear()
        for counts in self.objective_outcome_counts.values():
            counts.clear()
        self._objective_outcome_ids.clear()
        self.unverified_objective_outcomes.clear()
        self.objective_evidence_state = "unknown"
        self.last_selection_scores.clear()
        self._candidate_contexts.clear()
        self._candidate_semantic_ids.clear()
        self.duration_levels.clear()
        self.context_duration_levels.clear()
        self._pending = None
        self._deferred_pending.clear()
        self._external_candidate_trials.clear()
        self._external_candidate_ids.clear()
        self._last_observation = None
        self._last_features = None
        self._last_signal = None
        self._decision_index = 0
        self.recovery_count = 0
        self._active_trial_action = None
        self.last_selected_action_index = None
        self.last_selected_candidate_id = None
        self.last_selected_trial_id = None
        self._active_trial_candidate_id = None
        self._active_trial_remaining = 0
        self._active_trial_id = None
        self._active_trial_context_key = None
        self._active_trial_started_at_s = None
        self._active_trial_execution_started_at_s = None
        self._active_trial_window_trial_id = None
        self._active_trial_window_started_at_s = None
        self._active_trial_context_dimensions.clear()
        self._trial_interruption_reason = None
        self._release_before_next_action = False
        self._last_selected_candidate_id = None
        self._last_selected_at_s = 0.0
        self._avoid_candidate_once = None
        self._knowledge_events.clear()
        self._pending_learning_events.clear()
        self._scene_candidate_hash = None
        self._scene_candidate_count = 0
        self._guidance = None
        self._action_penalties.clear()
        self._mechanics_preferences.clear()
        self._tactical_candidate_id = None
        self._tactical_preference_weight = 0.0
        self._tactical_authority = "advisory"
        self._tactical_behavior.clear()
        self._behavior_candidate_id = None
        self._behavior_state.clear()
        self._behavior_states.clear()
        self._behavior_plan_state.clear()
        self._behavior_candidate_ids.clear()
        self._strategic_behavior_candidate_id = None
        self._strategic_behavior_state = None
        self._objective_reward_event_ids.clear()
        self._recent_objective_by_candidate.clear()
        self.objective_reward_updates.clear()
        self._guidance_signature = None
        self._episode_id = None
        self._semantic_context = ()
        self.survival_assessor.reset()
        self.last_survival_signal = None
        self._scene_generation = 0
        self.scene_id = "episode:0"
        self.last_guidance_effect = {}
        seed = self.config.seed if context.seed is None else context.seed
        self.rng.seed(seed)
        definition = context.game
        brief = " ".join((str(getattr(definition, "game_rules", "")),
                           str(getattr(context.task, "task_prompt", ""))))
        controls = definition.player.controls
        notes = definition.player.context.control_notes
        self.public_brief = " ".join((brief, notes))
        self._episode_id = str(context.game_id)
        self._knowledge_game_id = str(context.game_id)
        try:
            self._provisional_action_memory = await asyncio.to_thread(
                self.knowledge_store.load_candidates, self._knowledge_game_id)
        except (OSError, ValueError) as exc:
            self._provisional_action_memory = []
            LOGGER.warning("Ignoring unavailable or invalid gameplay memory for %s: %s",
                self._knowledge_game_id, exc)
        self.viewport = (int(getattr(definition, "width", 1280)),
                         int(getattr(definition, "height", 720)))
        self.objective_categories = self.parse_objectives(self.public_brief)
        self._allowed_keys = {normalize_key(key) for key in (getattr(controls, "allowed_keys", ()) or ())}
        semantics = getattr(controls, "input_semantics", {}) or {}
        self._continuous_keys = {normalize_key(key) for key, kind in semantics.items()
            if kind == "continuous" and normalize_key(key)}
        self._discrete_keys = {normalize_key(key) for key, kind in semantics.items()
            if kind == "discrete" and normalize_key(key)}
        self._allow_mouse = bool(getattr(controls, "allow_clicks", True))
        self._base_candidates = self.build_action_space(controls, " ".join((definition.game_rules, notes)),
                                                  max_actions=self.config.max_actions,
                                                  max_keys_per_action=self.config.max_keys_per_action)
        self.candidates = list(self._base_candidates)
        self._tactical_candidates.clear()
        self.assessor.reset()

    async def _flush_memory_tasks(self) -> None:
        tasks = [*self._memory_write_tasks, *self._memory_revalidation_tasks]
        if tasks:
            await asyncio.gather(*tasks, return_exceptions=True)

    def _persist_confirmed_action_effect(self, update: dict[str, Any], observation) -> None:
        if (not update.get("execution_verified") or not self._knowledge_game_id or
                not getattr(observation, "observation_id", None)):
            return
        candidate_id = str(update.get("candidate_id") or "")
        semantic_id = str(self._candidate_semantic_ids.get(candidate_id) or candidate_id)
        context = str(update.get("context_key") or "")
        if not semantic_id or not context:
            return
        memory_key = f"{semantic_id}|{context}"
        now = time.monotonic()
        if now - self._last_memory_write_s.get(memory_key, float("-inf")) < 5.0:
            return
        self._last_memory_write_s[memory_key] = now
        reward = max(-1.0, min(1.0, float(update.get("reward", 0.0))))
        content = {"semantic_action_id": semantic_id, "context_key": context,
            "mean_reward": reward, "sample_count": 1,
            "controls": sorted(self._allowed_keys)}
        game_id = self._knowledge_game_id
        observation_id = str(observation.observation_id)
        evidence = [f"confirmed physical action {candidate_id} followed by observed visual change at {observation_id}"]

        def write():
            with self._memory_write_lock:
                return self.knowledge_store.remember(game_id, "action_effectiveness",
                    content, confidence=.7,
                    provenance={"source":"confirmed_cpu_action_effect",
                        "observation_id":observation_id,
                        "confidence_method":"confirmed_dispatch_and_visual_outcome"},
                    evidence=evidence)

        task = asyncio.create_task(asyncio.to_thread(write))
        self._memory_write_tasks.add(task)
        task.add_done_callback(self._memory_write_completed)

    def record_verified_route_progress(self, outcome: dict[str, Any], observation) -> None:
        """Learn and persist only physically verified route-step consequences."""
        state = str(outcome.get("state") or "")
        action = outcome.get("action")
        observation_id = getattr(observation, "observation_id", None)
        if (not outcome.get("verified") or state not in {"reached", "blocked", "deviated"} or
                not isinstance(action, dict) or not observation_id or not self._knowledge_game_id):
            return
        try:
            semantic_id = self._semantic_action_id(action)
        except (TypeError, ValueError):
            return
        context = self._context_key(getattr(self.assessor, "last_features", None))
        reward = .35 if state == "reached" else -.25
        key = (context, semantic_id)
        values = self.stats.setdefault(key, [0.0, 0.0])
        values[0] += reward
        values[1] += 1.0
        category = "successful_strategies" if state == "reached" else "corrective_adaptations"
        memory_key = f"route:{category}:{semantic_id}|{context}"
        now = time.monotonic()
        if now - self._last_memory_write_s.get(memory_key, float("-inf")) < 3.0:
            return
        self._last_memory_write_s[memory_key] = now
        content = {"semantic_action_id":semantic_id, "context_key":context,
            "mean_reward":reward, "sample_count":1, "controls":sorted(self._allowed_keys),
            "target_role":str(outcome.get("target_role") or "unknown"),
            "direction":str(outcome.get("direction") or "unknown")}
        game_id = self._knowledge_game_id
        current_observation_id = str(observation_id)
        evidence = [f"confirmed route action {state} from {outcome.get('source_observation_id')} "
            f"to {outcome.get('result_observation_id')} at {current_observation_id}"]

        def write():
            with self._memory_write_lock:
                return self.knowledge_store.remember(game_id, category, content,
                    confidence=.7, provenance={"source":"verified_route_execution",
                        "observation_id":current_observation_id,
                        "confidence_method":"confirmed_dispatch_and_fresh_player_position"},
                    evidence=evidence)

        task = asyncio.create_task(asyncio.to_thread(write))
        self._memory_write_tasks.add(task)
        task.add_done_callback(self._memory_write_completed)
        if state == "reached":
            mechanic_key = f"mechanic:movement:{semantic_id}|{context}"
            if now - self._last_memory_write_s.get(mechanic_key, float("-inf")) >= 3.0:
                self._last_memory_write_s[mechanic_key] = now
                mechanic = {"semantic_action_id":semantic_id, "context_key":context,
                    "mechanic":"confirmed_route_direction_displaces_player_toward_target",
                    "direction":str(outcome.get("direction") or "unknown"),
                    "target_role":str(outcome.get("target_role") or "unknown"),
                    "mean_reward":.08, "sample_count":1,
                    "controls":sorted(self._allowed_keys)}
                def write_mechanic():
                    with self._memory_write_lock:
                        return self.knowledge_store.remember(game_id, "confirmed_mechanics",
                            mechanic, confidence=.7,
                            provenance={"source":"verified_route_execution",
                                "observation_id":current_observation_id,
                                "confidence_method":"confirmed_dispatch_and_fresh_player_position"},
                            evidence=evidence)
                mechanic_task = asyncio.create_task(asyncio.to_thread(write_mechanic))
                self._memory_write_tasks.add(mechanic_task)
                mechanic_task.add_done_callback(self._memory_write_completed)

    def persist_confirmed_resource_costs(self, changes: list[dict[str, Any]], observation) -> None:
        """Persist attributed directional resource costs for later revalidation."""
        if not self._knowledge_game_id or not getattr(observation, "observation_id", None):
            return
        aliases = {"left": ("ArrowLeft", "a"), "right": ("ArrowRight", "d"),
            "up": ("ArrowUp", "w"), "down": ("ArrowDown", "s")}
        now = time.monotonic()
        for change in changes:
            if not isinstance(change, dict) or change.get("direction") not in aliases:
                continue
            try:
                delta = float(change.get("delta"))
            except (TypeError, ValueError, OverflowError):
                continue
            if delta >= 0 or not change.get("action_id"):
                continue
            direction = str(change["direction"])
            key = next((name for name in aliases[direction] if name in self._allowed_keys), None)
            if key is None:
                continue
            action = {"action":"press_key", "key":key}
            semantic_id = self._semantic_action_id(action)
            context = self._context_key(getattr(self.assessor, "last_features", None))
            resource_id = str(change.get("resource_id") or "")[:64]
            if not resource_id:
                continue
            memory_key = f"resource:{semantic_id}:{resource_id}|{context}"
            if now - self._last_memory_write_s.get(memory_key, float("-inf")) < 3.0:
                continue
            self._last_memory_write_s[memory_key] = now
            content = {"semantic_action_id":semantic_id, "context_key":context,
                "direction":direction, "resource_id":resource_id,
                "mean_cost":-delta, "sample_count":1,
                "controls":sorted(self._allowed_keys)}
            game_id = self._knowledge_game_id
            observation_id = str(observation.observation_id)
            evidence = [f"resource {resource_id} decreased by {-delta:g} after confirmed "
                f"{direction} input at {observation_id}"]

            def write(content=content, game_id=game_id, observation_id=observation_id,
                      evidence=evidence):
                with self._memory_write_lock:
                    return self.knowledge_store.remember(game_id, "behavior_parameters",
                        content, confidence=.7,
                        provenance={"source":"confirmed_visual_resource_cost",
                            "observation_id":observation_id,
                            "confidence_method":"timestamped_visual_delta_and_confirmed_input"},
                        evidence=evidence)

            task = asyncio.create_task(asyncio.to_thread(write))
            self._memory_write_tasks.add(task)
            task.add_done_callback(self._memory_write_completed)

    def _memory_write_completed(self, task: asyncio.Task) -> None:
        self._memory_write_tasks.discard(task)
        try:
            row = task.result()
        except Exception as exc:
            LOGGER.warning("Could not persist confirmed gameplay memory: %s", exc)
            event = {"event_id":uuid.uuid4().hex, "kind":"persistent_action_effect_save_failed",
                "state":"failed", "error_type":type(exc).__name__,
                "evaluator_data_used":False}
            self._knowledge_events.append(event)
            self._pending_learning_events.append(event)
            del self._knowledge_events[:-128]
            del self._pending_learning_events[:-128]
            return
        event = {"event_id":uuid.uuid4().hex, "kind":"persistent_gameplay_knowledge_saved",
            "state":"saved", "knowledge_id":row.get("knowledge_id"),
            "category":row.get("category"),
            "game_id":self._knowledge_game_id,
            "semantic_action_id":row.get("content", {}).get("semantic_action_id"),
            "context_key":row.get("content", {}).get("context_key"),
            "source_observation_id":row.get("provenance", {}).get("observation_id"),
            "confidence":row.get("confidence"), "evaluator_data_used":False}
        self._knowledge_events.append(event)
        self._pending_learning_events.append(event)
        del self._knowledge_events[:-128]
        del self._pending_learning_events[:-128]

    def drain_learning_events(self) -> list[dict[str, Any]]:
        events = self._pending_learning_events
        self._pending_learning_events = []
        return [dict(event) for event in events]

    def _refresh_persistent_action_memory(self, observation, context: str) -> None:
        """Revalidate matching action priors asynchronously against current play."""
        game_id = self._knowledge_game_id
        observation_id = getattr(observation, "observation_id", None)
        has_visual = any(getattr(observation, field, None) is not None
            for field in ("visual_frame", "image_bytes", "screenshot_path"))
        if not game_id or not observation_id or not has_visual:
            return
        current_controls = sorted(self._allowed_keys)
        current_contexts = set(self._context_chain(context))
        current_semantics = set()
        for action in self.candidates:
            if isinstance(action, dict):
                try:
                    current_semantics.add(self._semantic_action_id(action))
                except (TypeError, ValueError):
                    continue
        # Harvest disk validation completed during prior decisions. Apply only
        # while the same action semantics, controls and context remain current.
        for task, meta in tuple(self._memory_revalidation_tasks.items()):
            if not task.done():
                continue
            self._memory_revalidation_tasks.pop(task, None)
            self._memory_revalidating_ids.discard(str(meta.get("knowledge_id") or ""))
            try:
                validated = task.result()
            except (OSError, ValueError, KeyError) as exc:
                LOGGER.warning("Could not revalidate gameplay memory: %s", exc)
                self._memory_rejected_ids.add(str(meta.get("knowledge_id") or ""))
                continue
            content = validated.get("content", {})
            semantic_id = str(content.get("semantic_action_id") or "")
            source_context = str(content.get("context_key") or "")
            if (semantic_id not in current_semantics or source_context not in current_contexts or
                    list(content.get("controls", ())) != current_controls):
                self._memory_rejected_ids.add(str(validated.get("knowledge_id") or ""))
                continue
            category = validated.get("category")
            try:
                mean = (0.0 if category == "behavior_parameters" else
                    max(-1.0, min(1.0, float(content["mean_reward"]))))
                count = max(1.0, min(32.0, float(content.get("sample_count", 1))))
            except (KeyError, TypeError, ValueError):
                continue
            if category == "behavior_parameters":
                resource_id = str(content.get("resource_id") or "")
                direction = str(content.get("direction") or "")
                mean_cost = content.get("mean_cost")
                if (resource_id and direction in {"left", "right", "up", "down"} and
                        isinstance(mean_cost, (int, float)) and math.isfinite(float(mean_cost)) and
                        float(mean_cost) >= 0):
                    event = {"event_id":uuid.uuid4().hex,
                        "kind":"persistent_resource_cost_revalidated", "state":"revalidated",
                        "knowledge_id":validated.get("knowledge_id"),
                        "resource_id":resource_id, "direction":direction,
                        "mean_cost":float(mean_cost),
                        "sample_count":content.get("sample_count", 1),
                        "observation_id":observation_id, "evaluator_data_used":False}
                else:
                    self._memory_rejected_ids.add(str(validated.get("knowledge_id")))
                    continue
            elif category == "confirmed_mechanics":
                matched_actions = []
                for index, action in enumerate(self.candidates):
                    if not isinstance(action, dict):
                        continue
                    try:
                        if self._semantic_action_id(action) == semantic_id:
                            matched_actions.append(self._action_id(index, action))
                    except (TypeError, ValueError):
                        continue
                if not matched_actions or not str(content.get("mechanic") or ""):
                    self._memory_rejected_ids.add(str(validated.get("knowledge_id")))
                    continue
                for action_id in matched_actions:
                    self._mechanics_preferences[action_id] = max(
                        self._mechanics_preferences.get(action_id, 0.0), min(.2, max(0.0, mean)))
                event = {"event_id":uuid.uuid4().hex,
                    "kind":"persistent_mechanic_revalidated", "state":"revalidated",
                    "knowledge_id":validated.get("knowledge_id"),
                    "semantic_action_id":semantic_id,
                    "mechanic":str(content.get("mechanic"))[:120],
                    "observation_id":observation_id, "evaluator_data_used":False}
            else:
                self.stats[(source_context, semantic_id)] = [mean * count, count]
                event = {"event_id":uuid.uuid4().hex,
                    "kind":"persistent_action_effect_revalidated", "state":"revalidated",
                    "knowledge_id":validated.get("knowledge_id"),
                    "semantic_action_id":semantic_id, "context_key":source_context,
                    "observation_id":observation_id, "evaluator_data_used":False}
            self._memory_applied_ids.add(str(validated.get("knowledge_id")))
            self._knowledge_events.append(event)
            self._pending_learning_events.append(event)
            del self._knowledge_events[:-128]
            del self._pending_learning_events[:-128]
        pending_ids = (set(self._memory_revalidating_ids) | self._memory_applied_ids |
            self._memory_rejected_ids)
        for row in sorted(self._provisional_action_memory,
                          key=lambda item: float(item.get("created_at", 0.0)), reverse=True):
            knowledge_id = str(row.get("knowledge_id") or "")
            content = row.get("content", {})
            semantic_id = str(content.get("semantic_action_id") or "")
            source_context = str(content.get("context_key") or "")
            if (row.get("category") not in {"action_effectiveness", "confirmed_mechanics", "successful_strategies",
                    "corrective_adaptations", "behavior_parameters"} or not knowledge_id or
                    knowledge_id in pending_ids or semantic_id not in current_semantics or
                    source_context not in current_contexts or
                    list(content.get("controls", ())) != current_controls):
                continue
            self._memory_revalidating_ids.add(knowledge_id)
            pending_ids.add(knowledge_id)
            task = asyncio.create_task(asyncio.to_thread(
                self.knowledge_store.revalidate, game_id, knowledge_id,
                {"observation_id":str(observation_id),
                 "evidence":["current screenshot, supported controls and action semantics match the stored context"]}))
            self._memory_revalidation_tasks[task] = {"knowledge_id":knowledge_id}

    def behavior_prerequisite_gaps(self, entities: list[dict[str, Any]]) -> list[str]:
        """Describe perception/spatial prerequisites missing from current tracks."""
        fresh = []
        for row in entities:
            if not isinstance(row, dict) or row.get("missed_observations", 0) != 0:
                continue
            try:
                confidence = float(row.get("confidence", 0.0))
                position = row.get("centroid")
                if (confidence < .45 or not isinstance(position, (tuple, list)) or
                        len(position) != 2 or not all(math.isfinite(float(v)) for v in position)):
                    continue
            except (TypeError, ValueError):
                continue
            fresh.append(row)
        roles = {str(row.get("semantic_role", "")).casefold() for row in fresh}
        gaps = []
        if not roles.intersection({"player", "avatar"}):
            gaps.append("player_localization")
        if not roles.intersection({"target", "resource", "objective", "interactable", "threat", "enemy", "hazard"}):
            gaps.append("actionable_entity_definition")
        if any(role in roles for role in {"target", "resource", "objective", "interactable"}):
            if not any(isinstance(row.get("velocity"), (tuple, list)) and
                       len(row["velocity"]) == 2 and
                       all(math.isfinite(float(value)) for value in row["velocity"])
                       for row in fresh if str(row.get("semantic_role", "")).casefold() in
                       {"target", "resource", "objective", "interactable"}):
                gaps.append("target_motion_estimate")
        return gaps

    def update_visual_candidates(self, entities: list[dict[str, Any]], *,
                                 player_position: tuple[float, float] | None = None,
                                 player_velocity: tuple[float, float] | None = None,
                                 objective_region: tuple[float, float, float, float] | None = None,
                                 max_dynamic: int = 8,
                                 lifecycle_state: str = "active",
                                 health_value: float | None = None,
                                 health_indicator_id: str | None = None,
                                 health_indicator_revision: int | None = None,
                                 objective_id: str | None = None,
                                 indicator_states: dict[str, Any] | None = None,
                                 timestamp_s: float | None = None,
                                 generate_candidates: bool = True,
                                 semantic_learning: bool = True,
                                 gameplay_context: dict[str, Any] | None = None,
                                 reusable_behavior: dict[str, Any] | None = None,
                                 scene_id: str | None = None,
                                 episode_id: str | None = None,
                                 screenshot_path: str | None = None,
                                 visual_frame: Any | None = None,
                                 navigation_direction: str | None = None,
                                 spatial_control: bool = False,
                                 behavior_plan: list[dict[str, Any]] | None = None) -> None:
        """Refresh bounded action candidates from already recognized entities.

        Input positions are source-viewport pixels. Entity descriptions and
        recognition remain outside the learner; evaluator state is not accepted.
        """
        prioritized: list[tuple[int, float, dict[str, Any]]] = []
        candidate_rejections: list[dict[str, str]] = []
        supplied_context = gameplay_context if isinstance(gameplay_context, dict) else {}
        current_scene = supplied_context.get("scene_id", scene_id)
        self._current_scene_id = str(current_scene) if current_scene is not None else None
        candidate_episode_id = (str(episode_id) if episode_id is not None else self._episode_id)
        self._current_objective_id = str(objective_id) if objective_id is not None else None
        roles = set()
        threat_tracks = []
        width, height = self.viewport
        # Revalidate the player from the same entity snapshot used to create
        # relative candidates. Never trust a stale caller-supplied position if
        # the snapshot contains no eligible player track.
        player_tracks = []
        validated_entities = []
        decision_capture = timestamp_s
        input_track_ids = [str(item.get("track_id")) for item in entities
            if isinstance(item, dict) and item.get("track_id") is not None]
        for entity in entities:
            if not isinstance(entity, dict):
                candidate_rejections.append({"track_id": "", "reason": "malformed_track_row"})
                continue
            role = str(entity.get("semantic_role", "")).casefold()
            track_id_for_rejection = str(entity.get("track_id", ""))
            try:
                raw_confidence = entity.get("confidence", .5 if role not in {"player", "avatar"} else None)
                if isinstance(raw_confidence, bool) or raw_confidence is None:
                    continue
                confidence = float(raw_confidence)
                raw_missed = entity.get("missed_observations", 0)
                if isinstance(raw_missed, bool) or not isinstance(raw_missed, int):
                    continue
                missed = raw_missed
                center = entity.get("centroid")
                raw_capture = entity.get("captured_at_monotonic_s", entity.get("timestamp_s"))
                if raw_capture is None and role not in {"player", "avatar"}:
                    raw_capture = decision_capture
                if raw_capture is None:
                    continue
                captured = float(raw_capture)
                comparison_time = float(decision_capture if decision_capture is not None else captured)
                x, y = float(center[0]), float(center[1])
            except (TypeError, ValueError, IndexError):
                candidate_rejections.append({"track_id": track_id_for_rejection,
                    "reason": "malformed_confidence_timestamp_or_centroid"})
                continue
            if (not math.isfinite(confidence) or not 0.0 <= confidence <= 1.0 or
                    missed < 0 or not math.isfinite(captured) or
                    not math.isfinite(comparison_time) or comparison_time < captured - .001 or
                    comparison_time - captured > .6 or not math.isfinite(x) or
                    not math.isfinite(y) or not (0 <= x < width and 0 <= y < height) or
                    (entity.get("scene_id") is not None and
                     str(entity.get("scene_id")) != self._current_scene_id) or
                    (entity.get("episode_id") is not None and candidate_episode_id is not None and
                     str(entity.get("episode_id")) != candidate_episode_id)):
                reasons = []
                if not math.isfinite(confidence) or not 0 <= confidence <= 1: reasons.append("invalid_confidence")
                if missed < 0: reasons.append("invalid_missed_observations")
                if not math.isfinite(captured) or comparison_time < captured - .001: reasons.append("invalid_or_future_timestamp")
                elif comparison_time - captured > .6: reasons.append("stale_timestamp")
                if not math.isfinite(x) or not math.isfinite(y) or not (0 <= x < width and 0 <= y < height): reasons.append("invalid_centroid")
                if entity.get("scene_id") is not None and str(entity.get("scene_id")) != self._current_scene_id: reasons.append("scene_mismatch")
                if entity.get("episode_id") is not None and candidate_episode_id is not None and str(entity.get("episode_id")) != candidate_episode_id: reasons.append("episode_mismatch")
                candidate_rejections.append({"track_id": track_id_for_rejection,
                    "reason": "+".join(reasons) or "ineligible_entity"})
                continue
            if missed != 0:
                candidate_rejections.append({"track_id": track_id_for_rejection,
                    "reason": "missed_observation"})
                continue
            clean_entity = dict(entity)
            clean_entity["confidence"] = confidence
            clean_entity["captured_at_monotonic_s"] = captured
            clean_entity["centroid"] = (x, y)
            velocity = entity.get("velocity")
            try:
                if velocity is not None:
                    parsed_velocity = tuple(float(value) for value in velocity)
                    if len(parsed_velocity) != 2 or not all(math.isfinite(value) for value in parsed_velocity):
                        parsed_velocity = None
                else:
                    parsed_velocity = None
            except (TypeError, ValueError):
                parsed_velocity = None
            if parsed_velocity is None and role not in {"player", "avatar"}:
                parsed_velocity = (0.0, 0.0)
            clean_entity["velocity"] = parsed_velocity
            validated_entities.append(clean_entity)
            if role in {"player", "avatar"} and confidence >= .55:
                player_tracks.append((confidence, captured, clean_entity))
        entities = validated_entities
        if player_tracks:
            selected_player = max(player_tracks, key=lambda row: (row[0], row[1]))[2]
            player_position = tuple(float(value) for value in selected_player["centroid"])
            velocity = selected_player.get("velocity")
            try:
                player_velocity = tuple(float(value) for value in velocity)
                if (len(player_velocity) != 2 or
                        not all(math.isfinite(value) for value in player_velocity)):
                    player_velocity = None
            except (TypeError, ValueError):
                player_velocity = None
        else:
            player_position = None
            player_velocity = None
        try:
            if (player_position is not None and
                    (len(player_position) != 2 or
                     not all(math.isfinite(float(value)) for value in player_position) or
                     not (0 <= float(player_position[0]) < width and
                          0 <= float(player_position[1]) < height))):
                player_position = None
                player_velocity = None
            elif player_position is not None:
                player_position = (float(player_position[0]), float(player_position[1]))
                if (player_velocity is None or len(player_velocity) != 2 or
                        not all(math.isfinite(float(value)) for value in player_velocity)):
                    player_velocity = None
                else:
                    player_velocity = tuple(float(value) for value in player_velocity)
        except (TypeError, ValueError):
            player_position = None
            player_velocity = None
        # Keep only the current validated visual snapshot for the shared scorer.
        # Both CPU and external (GameScaling) proposals are checked against it.
        self._dynamic_scene = {
            "timestamp_s": float(decision_capture) if decision_capture is not None else None,
            "player": tuple(player_position) if player_position is not None else None,
            "player_velocity": tuple(player_velocity) if player_velocity is not None else None,
            # Unknown moving tracks are included conservatively: collision is a
            # geometric consequence and does not require guessing enemy intent.
            "threats": tuple((tuple(map(float, row["centroid"])),
                tuple(map(float, row.get("velocity") or (0.0, 0.0))))
                for row in entities if str(row.get("semantic_role", "")).casefold()
                    not in {"player", "avatar"} and
                    float(row.get("confidence", 0.0)) >= .6 and
                    row.get("velocity") is not None and
                    math.hypot(*map(float, row["velocity"])) >= 5.0),
        }
        for entity in entities:
            raw_role = str(entity.get("semantic_role", "entity")).casefold()
            role = {"avatar": "player", "enemy": "threat", "hazard": "threat",
                    "wall": "obstacle", "blocker": "obstacle"}.get(raw_role, raw_role)
            if role not in SEMANTIC_ROLES:
                role = "environment"
            entity_type = str(entity.get("entity_type", role))
            track_id = str(entity.get("track_id", entity_type))
            center = entity.get("centroid")
            if not isinstance(center, (list, tuple)) or len(center) != 2:
                continue
            try:
                x, y = float(center[0]), float(center[1])
                confidence = float(entity.get("confidence", .5))
                missed = int(entity.get("missed_observations", 0))
                observed_at = float(entity.get("captured_at_monotonic_s",
                    entity.get("timestamp_s", timestamp_s or time.monotonic())))
                decision_capture = float(timestamp_s or observed_at)
            except (TypeError, ValueError):
                continue
            if (role == "player" and confidence < .55) or (
                    entity.get("scene_id") is not None and
                    str(entity.get("scene_id")) != self._current_scene_id) or (
                    entity.get("episode_id") is not None and candidate_episode_id is not None and
                    str(entity.get("episode_id")) != candidate_episode_id):
                continue
            if (not (0 <= x < width and 0 <= y < height) or confidence < .35 or
                    not math.isfinite(x) or not math.isfinite(y) or
                    not math.isfinite(confidence) or not math.isfinite(observed_at) or
                    not math.isfinite(decision_capture) or missed > 0 or
                    decision_capture < observed_at - .001 or decision_capture - observed_at > .6):
                continue
            roles.add(role)
            if role == "threat":
                threat_tracks.append(VisualTrack(track_id, entity_type, role,
                    tuple(entity.get("bbox", (round(x), round(y), round(x) + 1, round(y) + 1))),
                    (x, y), tuple(entity.get("velocity", (0.0, 0.0))),
                    float(entity.get("confidence", .5)), str(entity.get("observation_id", "")),
                    float(timestamp_s or time.monotonic())))
            stable = f"{role}:{entity_type}:{track_id}"
            survival_priority = bool(self.last_survival_signal and
                (self.last_survival_signal.health_loss or self.last_survival_signal.threat_closing))
            rank = (0 if role == "threat" and survival_priority else
                    1 if role == "threat" else
                    0 if role in {"objective", "resource", "interactable"} else
                    1 if role == "target" else 2)
            distance = math.dist(player_position, (x, y)) if player_position else 0.0
            if player_position is not None:
                dx, dy = x-player_position[0], y-player_position[1]
                quadrant = ("right" if dx > 0 else "left") + ("down" if dy > 0 else "up")
                roles.add(f"{role}-{quadrant}")
                roles.add(f"{role}-range-{min(3, int(distance // 100))}")
            collision_time = None
            if role == "threat" and player_position is not None:
                try:
                    from .spatial import estimate_time_to_collision
                    collision_time = estimate_time_to_collision(
                        player_position, player_velocity or (0.0, 0.0), (x, y),
                        entity.get("velocity") or (0.0, 0.0), radius=max(12.0, min(width, height) * .025))
                except (TypeError, ValueError):
                    collision_time = None
                if collision_time is not None and collision_time <= 1.0:
                    rank = -2
                    stable = f"urgent-threat:{stable}"
            if role in {"target", "resource", "interactable"} and self._allow_mouse:
                predicted_x, predicted_y = x, y
                velocity = entity.get("velocity") or (0.0, 0.0)
                if len(velocity) == 2 and distance > 1:
                    lead_s = min(.6, distance / max(1.0, math.hypot(*velocity)))
                    predicted_x = min(width - 1, max(0.0, x + float(velocity[0]) * lead_s))
                    predicted_y = min(height - 1, max(0.0, y + float(velocity[1]) * lead_s))
                prioritized.append((rank, distance, {"_candidate_key": f"click:{stable}",
                    "_entity_track_id": track_id, "_entity_type": entity_type,
                    "_entity_semantic_role": role, "action": "click",
                    "x": predicted_x / width, "y": predicted_y / height, "coordinate_space": "normalized"}))
            if player_position is not None and role in {"target", "resource", "threat"}:
                steering_target = (x, y)
                velocity = entity.get("velocity") or (0.0, 0.0)
                if role == "target" and player_velocity and len(velocity) == 2:
                    from .spatial import estimate_interception
                    own_speed = math.hypot(float(player_velocity[0]), float(player_velocity[1]))
                    intercept = estimate_interception(player_position, (x, y),
                        (float(velocity[0]), float(velocity[1])), max(own_speed, 1.0))
                    if intercept is not None:
                        steering_target = intercept
                elif role == "threat" and len(velocity) == 2:
                    # Steer away from the threat's predicted near-term position,
                    # while TTC controls urgency and the action-effect learner
                    # continues to assess the actual dispatched movement.
                    horizon = min(.5, collision_time if collision_time is not None else .5)
                    steering_target = (x + float(velocity[0]) * horizon,
                                       y + float(velocity[1]) * horizon)
                dx, dy = steering_target[0] - player_position[0], steering_target[1] - player_position[1]
                toward = role != "threat"
                if not toward:
                    dx, dy = -dx, -dy
                candidates = []
                if abs(dx) > 2:
                    candidates.append(("right" if dx > 0 else "left", abs(dx)))
                if abs(dy) > 2:
                    candidates.append(("down" if dy > 0 else "up", abs(dy)))
                if candidates:
                    direction = max(candidates, key=lambda item: item[1])[0]
                    aliases = {"left": ("ArrowLeft", "a"), "right": ("ArrowRight", "d"),
                               "up": ("ArrowUp", "w"), "down": ("ArrowDown", "s")}[direction]
                    key = next((candidate for candidate in aliases if candidate in self._allowed_keys), None)
                    if key:
                        continuous = key in self._continuous_keys
                        action = ("set_keys" if continuous else "press_key")
                        prefix = "avoid" if role == "threat" else "approach"
                        candidate = {"_candidate_key": f"{prefix}:{stable}",
                            "_entity_track_id": track_id, "_entity_type": entity_type,
                            "_entity_semantic_role": role,
                            "action": action, "keys": [key]} if continuous else {
                            "_candidate_key": f"{prefix}:{stable}",
                            "_entity_track_id": track_id, "_entity_type": entity_type,
                            "_entity_semantic_role": role, "action": action, "key": key}
                        prioritized.append((rank, distance, candidate))
        if spatial_control and player_position is not None and generate_candidates:
            from .spatial import MotionParameters, plan_short_horizon
            direction_aliases = {"left": ("ArrowLeft", "a"), "right": ("ArrowRight", "d"),
                                 "up": ("ArrowUp", "w"), "down": ("ArrowDown", "s")}
            controls = {direction: next((key for key in aliases if key in self._allowed_keys), None)
                        for direction, aliases in direction_aliases.items()}
            controls = {direction: key for direction, key in controls.items() if key}
            threats = [(tuple(map(float, row["centroid"])),
                        tuple(map(float, row.get("velocity", (0.0, 0.0)))))
                        for row in validated_entities
                        if str(row.get("semantic_role", "")).casefold() in {"threat", "enemy", "hazard"}]
            goals = [row for row in validated_entities
                     if str(row.get("semantic_role", "")).casefold() in
                        {"objective", "resource", "target", "interactable"}]
            target = (tuple(map(float, min(goals,
                key=lambda row: math.dist(player_position, row["centroid"]))["centroid"]))
                if goals else None)
            player_row = next((row for row in validated_entities
                if str(row.get("semantic_role", "")).casefold() == "player"), {})
            measured_velocity = tuple(map(float, player_velocity or (0.0, 0.0)))
            speed = math.hypot(*measured_velocity)
            model = MotionParameters(
                max_speed_px_s=max(40.0, min(500.0, speed or 100.0)),
                acceleration_px_s2=max(80.0, min(1200.0,
                    math.hypot(*map(float, player_row.get("acceleration", (0.0, 0.0)))) or 300.0)),
                inertia_s=max(.05, min(1.0, float(player_row.get("estimated_inertia_s", .25)))),
                response_delay_s=max(0.0, min(.4, float(player_row.get("input_response_delay_s", 0.0) or 0.0))))
            plan = plan_short_horizon(player_position, measured_velocity, target, threats,
                controls=controls, model=model,
                collision_radius_px=max(12.0, min(width, height) * .025),
                bounds=(0.0, 0.0, float(width - 1), float(height - 1))) if controls else None
            if plan and (target is not None or threats):
                action = dict(plan["action"])
                if action.get("action") == "press_key" and action.get("key") in self._continuous_keys:
                    action = {"action": "set_keys", "keys": [action["key"]]}
                action.update({"_candidate_key": f"spatial-plan:{plan['direction']}",
                    "_entity_semantic_role": "spatial_control",
                    "_predicted_progress_px": plan["predicted_progress_px"],
                    "_minimum_threat_distance_px": plan["minimum_threat_distance_px"],
                    "_evaluated_sequences": plan["evaluated_sequences"]})
                priority = -3 if threats else 0
                prioritized.append((priority, 0.0, action))
        if objective_region and player_position:
            x, y, width, height = objective_region
            target = (x + width / 2, y + height / 2)
            prioritized.append((0, 0.0, {"_candidate_key": "objective-region", "action": "click",
                "x": target[0], "y": target[1], "coordinate_space": "normalized"}))
            roles.add("objective-region")
        if navigation_direction in {"left", "right", "up", "down"} and generate_candidates:
            aliases = {"left": ("ArrowLeft", "a"), "right": ("ArrowRight", "d"),
                       "up": ("ArrowUp", "w"), "down": ("ArrowDown", "s")}
            key = next((candidate for candidate in aliases[navigation_direction]
                        if candidate in self._allowed_keys), None)
            if key:
                continuous = key in self._continuous_keys
                action = {"_candidate_key": f"navigate:{navigation_direction}",
                    "_entity_semantic_role": "navigation",
                    "_navigation_route": True,
                    "action": "set_keys" if continuous else "press_key"}
                action["keys" if continuous else "key"] = [key] if continuous else key
                prioritized.append((-1, 0.0, action))
        self._behavior_candidate_id = None
        self._behavior_candidate_ids = set()
        self._strategic_behavior_candidate_id = None
        self._strategic_behavior_state = None
        if isinstance(behavior_plan, list) and behavior_plan:
            from .behaviors import select_behavior_plan_step
            selected_step = select_behavior_plan_step(
                behavior_plan, entities=entities,
                lifecycle_state=supplied_context.get("lifecycle_state"),
                indicator_states=indicator_states,
                completed_steps=supplied_context.get("completed_behavior_steps", ()),
                plan_state=self._behavior_plan_state)
            if selected_step is not None:
                reusable_behavior = {**selected_step["behavior"],
                    "_plan_step_id": selected_step["id"],
                    "_plan_priority": selected_step["priority"]}
        if generate_candidates:
            from .behaviors import reusable_behavior_step
            key_aliases = {"up": ("ArrowUp", "w"), "down": ("ArrowDown", "s"),
                           "left": ("ArrowLeft", "a"), "right": ("ArrowRight", "d")}
            controls = {direction: next((key for key in aliases if key in self._allowed_keys), None)
                for direction, aliases in key_aliases.items()}
            controls = {direction: key for direction, key in controls.items() if key}
            objective_text = str(supplied_context.get("objective") or "advance gameplay")
            objective_key = self._current_objective_id or "primary"
            definitions: list[tuple[dict[str, Any], str | None, int, float]] = []

            def add_behavior(kind: str, entity_type: str | None, target_track: str | None,
                             region: tuple[float, float, float, float] | None,
                             params: dict[str, Any] | None, rank: int, distance: float = 0.0,
                             *, source: str = "cpu_opportunity") -> None:
                definition = {"behavior_type": kind, "objective": objective_text[:160],
                    "target_entity_type": entity_type, "target_region": list(region) if region else None,
                    "controls": controls, "parameters": dict(params or {}),
                    "completion_condition": {}, "failure_condition": {},
                    "_target_track_id": target_track, "_source": source}
                if kind == "maintain_position" and region is None and not entity_type:
                    return
                if kind in {"follow_target", "intercept_target", "avoid_threat"} and not entity_type:
                    return
                definitions.append((definition, target_track, rank, distance))

            # Instantiate only from current, validated visual opportunities.
            # Strategic proposals are additive and use the same step executor.
            if player_position is not None:
                for entity in entities:
                    role = str(entity.get("semantic_role", "")).casefold()
                    entity_type = str(entity.get("entity_type") or role)
                    track_id = str(entity.get("track_id") or "") or None
                    distance = math.dist(player_position, entity["centroid"])
                    if role in {"target", "resource", "objective", "interactable"}:
                        add_behavior("follow_target", entity_type, track_id, None,
                            {"duration_s": .2}, 1, distance)
                        velocity = entity.get("velocity") or (0.0, 0.0)
                        if math.hypot(float(velocity[0]), float(velocity[1])) >= 4.0:
                            add_behavior("intercept_target", entity_type, track_id, None,
                                {"duration_s": .2, "lookahead_s": .35}, 1, distance)
                    elif role in {"threat", "enemy", "hazard"}:
                        add_behavior("avoid_threat", entity_type, track_id, None,
                            {"duration_s": .2}, -4 if distance < min(width, height) * .3 else -2, distance)
                if objective_region is not None:
                    try:
                        region = tuple(float(value) for value in objective_region)
                        if len(region) == 4:
                            add_behavior("maintain_position", None, None, region,
                                {"duration_s": .2, "tolerance_px": 12}, 1)
                    except (TypeError, ValueError):
                        pass

            productive = supplied_context.get("productive_interactions", ())
            productive_rows = [dict(row) for row in productive[:3]
                if isinstance(row, dict)] if isinstance(productive, (list, tuple)) else []
            # Existing causal/objective learning is the authoritative source for
            # CPU-generated repeat interactions; never repeat an untested key.
            for index, candidate in enumerate(self._base_candidates):
                key = self._action_id(index, candidate)
                learned = self._effect_preferences.get(key, 0.0) >= .1
                if not learned:
                    learned = any(float(values[1]) >= 2 and float(values[0]) > 0
                        for (ctx, action_id), values in self.objective_reward_stats.items()
                        if action_id == key)
                if learned:
                    productive_rows.append({name: value for name, value in candidate.items()
                        if not name.startswith("_")})
            for interaction in productive_rows[:3]:
                add_behavior("repeat_interaction", None, None, None,
                    {"interaction": interaction}, 0)

            raw_path = supplied_context.get("navigation_path")
            try:
                cell_size = max(1, float(supplied_context.get("navigation_cell_size_px", 32)))
                path_points = [(min(width - 1, (float(cell[0]) + .5) * cell_size),
                                min(height - 1, (float(cell[1]) + .5) * cell_size))
                    for cell in raw_path[:128]] if isinstance(raw_path, (list, tuple)) else []
            except (TypeError, ValueError, IndexError):
                path_points = []
            if player_position is not None and len(path_points) >= 2:
                add_behavior("follow_path", None, None, None,
                    {"_path_points": path_points, "duration_s": .2, "lookahead_px": 48}, 0)

            if isinstance(reusable_behavior, dict):
                proposal_objective_id = reusable_behavior.get("objective_id")
                if (proposal_objective_id and self._current_objective_id and
                        str(proposal_objective_id) != self._current_objective_id):
                    candidate_rejections.append({"track_id": "strategic_behavior",
                        "reason": "proposal_objective_stale"})
                    reusable_behavior = None
            if isinstance(reusable_behavior, dict):
                reusable_behavior = {**reusable_behavior,
                    "objective": objective_text[:160],
                    "objective_id": self._current_objective_id or
                        reusable_behavior.get("objective_id")}
                requested_target_track = reusable_behavior.get("_target_track_id")
                matching_targets = [row for row in entities
                    if row.get("entity_type") == reusable_behavior.get("target_entity_type") and
                    row.get("semantic_role") in {"target", "resource", "objective", "interactable", "threat"}]
                if requested_target_track is not None:
                    matching_targets = [row for row in matching_targets
                        if str(row.get("track_id")) == str(requested_target_track)]
                elif reusable_behavior.get("target_region") is not None:
                    region = reusable_behavior["target_region"]
                    center = ((float(region[0]) + float(region[2]) / 2) * width,
                              (float(region[1]) + float(region[3]) / 2) * height)
                    matching_targets.sort(key=lambda row: math.dist(center, row["centroid"]))
                    if (len(matching_targets) > 1 and
                            math.isclose(math.dist(center, matching_targets[0]["centroid"]),
                                math.dist(center, matching_targets[1]["centroid"]), abs_tol=1.0)):
                        matching_targets = []
                elif len(matching_targets) > 1:
                    matching_targets = []
                target_track = (str(matching_targets[0].get("track_id"))
                    if matching_targets else None)
                if reusable_behavior.get("target_entity_type") and target_track is None:
                    candidate_rejections.append({"track_id": "strategic_behavior",
                        "reason": "proposal_target_ambiguous_or_unavailable"})
                if not reusable_behavior.get("target_entity_type") or target_track is not None:
                    is_plan = reusable_behavior.get("_plan_step_id") is not None
                    definition_priority = float(reusable_behavior.get("_plan_priority", 1.0))
                    definitions.append(({**reusable_behavior,
                        "_source": "strategic_plan" if is_plan else "strategic_proposal"},
                        target_track, -definition_priority if is_plan else -1, 0.0))

            for definition, target_track, rank, distance in definitions:
                kind = str(definition["behavior_type"])
                entity_type = definition.get("target_entity_type") or "region"
                stable_target = target_track or (
                    "region:" + ":".join(str(round(float(value), 3)) for value in definition["target_region"])
                    if definition.get("target_region") else "general")
                behavior_key = f"behavior:{kind}:{entity_type}:{objective_key}:{stable_target}"
                state = self._behavior_states.setdefault(behavior_key, {})
                if len(self._behavior_states) > 64:
                    oldest = next((key for key in self._behavior_states if key != behavior_key), None)
                    if oldest is not None:
                        self._behavior_states.pop(oldest, None)
                params = dict(definition.get("parameters", {}))
                if kind == "follow_path" and (screenshot_path or visual_frame is not None):
                    from .perception import OBSERVATION_IMAGE_CACHE
                    params["image"] = OBSERVATION_IMAGE_CACHE.load(
                        visual_frame if visual_frame is not None else screenshot_path)
                behavior_for_step = {**definition, "parameters": params}
                action = reusable_behavior_step(behavior_for_step, entities=entities,
                    player=player_position, player_velocity=player_velocity or (0.0, 0.0),
                    controls=controls, allowed_keys=self._allowed_keys,
                    allow_mouse=self._allow_mouse, viewport=self.viewport, state=state,
                    discrete_keys=self._discrete_keys)
                if action is None:
                    continue
                action = {**action, "_candidate_key": behavior_key,
                    "_behavior_type": kind, "_behavior_objective": definition.get("objective"),
                    "_behavior_target_track_id": target_track,
                    "_behavior_objective_id": objective_key,
                    "_behavior_expected_effect": ("complete " + str(definition.get("objective", "objective")))[:160],
                    "_behavior_source": definition.get("_source", "strategic_proposal"),
                    "_behavior_plan_step_id": definition.get("_plan_step_id"),
                    "_behavior_plan_priority": definition.get("_plan_priority")}
                self._behavior_candidate_ids.add(behavior_key)
                if definition.get("_source") in {"strategic_proposal", "strategic_plan"}:
                    self._strategic_behavior_candidate_id = behavior_key
                    self._strategic_behavior_state = state
                self._behavior_state = state
                if target_track:
                    action.update({"_entity_track_id": target_track,
                        "_entity_type": entity_type,
                        "_entity_semantic_role": next((str(row.get("semantic_role")) for row in entities
                            if str(row.get("track_id")) == target_track), None)})
                prioritized.append((rank, distance, action))
        prioritized.sort(key=lambda item: (item[0], item[1], item[2]["_candidate_key"]))
        max_actions = max(0, self.config.max_actions)
        base_candidates = self._base_candidates[:max_actions]
        behavior_rows = [item for item in prioritized
            if str(item[2].get("_candidate_key", "")).startswith("behavior:")]
        behavior_rows.sort(key=lambda item: (item[0], item[1], item[2]["_candidate_key"]))
        representative_behaviors = []
        represented_types = set()
        for item in behavior_rows:
            behavior_type = str(item[2].get("_behavior_type", ""))
            if behavior_type and behavior_type not in represented_types:
                representative_behaviors.append(item)
                represented_types.add(behavior_type)
        dynamic_limit = max(0, min(max(max_dynamic, len(representative_behaviors)), max_actions))
        selected_behavior_keys = {item[2]["_candidate_key"] for item in representative_behaviors}
        remaining_rows = [item for item in prioritized
            if item[2].get("_candidate_key") not in selected_behavior_keys]
        dynamic_rows = [*representative_behaviors,
            *remaining_rows[:max(0, dynamic_limit - len(representative_behaviors))]]
        dynamic = [item[2] for item in dynamic_rows] if generate_candidates else []

        # The primitive action space is intentionally full at activation. Reserve
        # room for grounded entity actions by dropping lower-priority key
        # combinations first, while retaining primitive controls and representative
        # mouse interactions. Without this step dynamic_capacity is always zero for
        # games whose base action space reaches max_actions.
        if dynamic:
            dynamic_capacity = min(len(dynamic), max_actions)
            base_limit = max_actions - dynamic_capacity

            def base_priority(item: dict[str, Any]) -> tuple[int, int]:
                action = str(item.get("action", ""))
                keys = item.get("keys")
                if action == "press_key" or (action == "set_keys" and isinstance(keys, (list, tuple))
                                              and len(keys) <= 1):
                    return (0, base_candidates.index(item))
                if action in {"click", "click_hold", "mouse_move"}:
                    center = (float(item.get("x", -1)) == .5 and
                              float(item.get("y", -1)) == .5)
                    return (1 if center else 2, base_candidates.index(item))
                if action == "wait":
                    return (0, base_candidates.index(item))
                if action == "set_keys" and isinstance(keys, (list, tuple)) and len(keys) > 1:
                    return (3, base_candidates.index(item))
                return (2, base_candidates.index(item))

            selected_base = sorted(base_candidates, key=base_priority)[:base_limit]
            selected_ids = {id(item) for item in selected_base}
            base = [item for item in base_candidates if id(item) in selected_ids]
            dynamic = dynamic[:max(0, max_actions - len(base))]
        else:
            base = base_candidates
        if generate_candidates:
            self.candidates = [*base, *dynamic]
        else:
            self.candidates = list(base)
        existing_keys = {str(item.get("_candidate_key", "")) for item in self.candidates}
        entities_by_id = {str(entity.get("track_id")): entity for entity in entities
            if float(entity.get("confidence", 0.0)) >= .55 and int(entity.get("missed_observations", 0)) == 0 and
            float(timestamp_s or entity.get("timestamp_s", time.monotonic())) -
                float(entity.get("timestamp_s", timestamp_s or time.monotonic())) <= .6}
        for key, candidate in list(self._tactical_candidates.items()):
            if (float(timestamp_s or time.monotonic()) >= float(candidate.get("_tactical_expires_at", float("inf"))) or
                    (candidate.get("_tactical_scene_id") is not None and
                     candidate.get("_tactical_scene_id") != self._current_scene_id) or
                    (candidate.get("_tactical_objective_id") is not None and
                     candidate.get("_tactical_objective_id") != self._current_objective_id)):
                self._tactical_candidates.pop(key, None)
                self.candidates = [row for row in self.candidates
                    if str(row.get("_candidate_key", "")) != key]
                continue
            required_entity = candidate.get("_tactical_entity_id")
            mode = candidate.get("_tactical_entity_mode")
            if mode in {"approach", "avoid"} and player_position is None:
                self._tactical_candidates.pop(key, None)
                self.candidates = [row for row in self.candidates
                    if str(row.get("_candidate_key", "")) != key]
                continue
            if required_entity and str(required_entity) not in entities_by_id:
                self._tactical_candidates.pop(key, None)
                continue
            if required_entity:
                track = entities_by_id[str(required_entity)]
                if mode == "interact" and track.get("centroid"):
                    candidate = {**candidate,
                        "x": float(track["centroid"][0]) / max(1, width),
                        "y": float(track["centroid"][1]) / max(1, height),
                        "coordinate_space": "normalized"}
                    self._tactical_candidates[key] = candidate
                elif mode in {"approach", "avoid"} and player_position is not None:
                    refreshed = next((item for item in dynamic
                        if item.get("_candidate_key", "").endswith(":" + str(required_entity)) and
                        item.get("_candidate_key", "").startswith(
                            "avoid:" if mode == "avoid" else "approach:")), None)
                    if refreshed is not None:
                        retained_metadata = {name: candidate[name] for name in (
                            "_tactical_expires_at", "_tactical_scene_id",
                            "_tactical_objective_id", "_tactical_entity_id",
                            "_tactical_entity_mode") if name in candidate}
                        candidate = {**refreshed, **retained_metadata, "_candidate_key": key,
                            "_tactical_entity_id": str(required_entity), "_tactical_entity_mode": mode}
                        self._tactical_candidates[key] = candidate
            if key not in existing_keys:
                if len(self.candidates) >= self.config.max_actions:
                    removable = next((index for index in range(len(self.candidates)-1, -1, -1)
                        if str(self.candidates[index].get("_candidate_key", "")).startswith(
                            (*DYNAMIC_CANDIDATE_PREFIXES, "behavior:"))), None)
                    if removable is None:
                        # Tactical proposals are registered before this fresh
                        # candidate rebuild. Preserve their bounded execution
                        # slot even when primitive controls fill the whole pool,
                        # matching register_tactical_candidate's fallback.
                        removable = next((index for index in range(len(self.candidates)-1, -1, -1)
                            if not str(self.candidates[index].get("_candidate_key", ""))
                                .startswith("tactical:")), None)
                    if removable is not None:
                        evicted = self.candidates.pop(removable)
                        self._tactical_candidates.pop(str(evicted.get("_candidate_key", "")), None)
                if len(self.candidates) < self.config.max_actions:
                    self.candidates.append(dict(candidate))
                    existing_keys.add(key)
                else:
                    self._tactical_candidates.pop(key, None)
        behavior_action_ids = {self._action_id(index, action)
            for index, action in enumerate(self.candidates)
            if str(action.get("_candidate_key", "")).startswith("behavior:")}
        self._behavior_candidate_ids = behavior_action_ids
        self._behavior_candidate_id = next(iter(sorted(behavior_action_ids)), None)
        if self._strategic_behavior_candidate_id:
            self._strategic_behavior_candidate_id = next((self._action_id(index, action)
                for index, action in enumerate(self.candidates)
                if str(action.get("_candidate_key", "")) == self._strategic_behavior_candidate_id), None)
        self.last_survival_signal = self.survival_assessor.observe(
            episode_id=candidate_episode_id or "episode", timestamp_s=float(timestamp_s or time.monotonic()),
            lifecycle_state=lifecycle_state, health_value=health_value,
            health_indicator_id=health_indicator_id,
            health_indicator_revision=health_indicator_revision,
            player_position=player_position, threats=threat_tracks)
        if self.last_survival_signal.health_loss:
            roles.add("health-loss")
        if self.last_survival_signal.threat_closing:
            roles.add("threat-closing")
        self._semantic_context = tuple(sorted(roles))[:4] if semantic_learning else ()
        if semantic_learning and objective_id:
            self._semantic_context = tuple(sorted((*self._semantic_context,
                "objective-" + re.sub(r"[^a-zA-Z0-9_-]", "", objective_id)[:24])))[:6]
        if semantic_learning and indicator_states:
            state_features = []
            for key, value in sorted(indicator_states.items())[:4]:
                label = self._indicator_context_level(value)
                state_features.append(f"indicator-{key[:16]}-{label}")
            self._semantic_context = tuple(sorted((*self._semantic_context, *state_features)))[:8]
        supplied = gameplay_context if isinstance(gameplay_context, dict) else {}
        dimensions = {
            "objective": objective_id or supplied.get("objective") or "unknown",
            "lifecycle": lifecycle_state or "unknown",
            "player": self._position_bucket(player_position, width, height),
            "movement": self._movement_bucket(player_velocity),
            "target": self._role_bucket(entities, player_position, {"target", "resource", "objective", "interactable"}),
            "threat": self._role_bucket(entities, player_position, {"threat", "enemy", "hazard"}),
            "obstacle": self._role_bucket(entities, player_position, {"obstacle", "wall", "blocker"}),
            "strategy": supplied.get("strategy") or "unknown",
            "execution": supplied.get("execution") or "unknown",
            "execution_mechanism": supplied.get("execution_mechanism") or "unknown",
            "outcome": (self._last_outcome_label if time.monotonic() - self._last_outcome_at_s <= 3.0
                        else "unknown"),
            "controls": supplied.get("controls") or ",".join(sorted(self._allowed_keys)[:8]) or "unknown",
        }
        if health_value is not None:
            dimensions["health"] = "low" if health_value <= .3 else "mid" if health_value <= .7 else "high"
        if indicator_states:
            dimensions["indicators"] = ",".join(sorted(
                f"{str(key)[:12]}={self._indicator_context_level(value)}"
                for key, value in list(indicator_states.items())[:3]))
        if supplied.get("mechanics"):
            dimensions["mechanics"] = ",".join(sorted(str(value)[:24]
                for value in supplied["mechanics"][:3]))
        self._context_dimensions = {str(key): self._context_value(value)
            for key, value in dimensions.items() if key in {
                "objective", "lifecycle", "player", "target", "threat", "strategy",
                "movement", "obstacle", "execution", "execution_mechanism", "outcome",
                "controls", "health", "indicators", "mechanics"}}
        self._context_dimensions["navigation"] = ("available" if navigation_direction else "unavailable")
        generated_dynamic = [row for row in self.candidates
            if str(row.get("_candidate_key", "")).startswith(DYNAMIC_CANDIDATE_PREFIXES)]
        self.last_visual_candidate_diagnostics = {
            "episode_id": candidate_episode_id,
            "input_track_ids": input_track_ids[:32],
            "accepted_track_ids": [str(row.get("track_id")) for row in validated_entities[:32]],
            "rejections": candidate_rejections[:32],
            "generated": [{"track_id": row.get("_entity_track_id"),
                "candidate_key": row.get("_candidate_key"),
                "entity_type": row.get("_entity_type"),
                "semantic_role": row.get("_entity_semantic_role")}
                for row in generated_dynamic[:32]],
        }

    async def decide(
        self, observation: HarnessObservation,
        *, before_select: Callable[[AssessmentSignal, str], None] | None = None,
        before_action_selection: Callable[[AssessmentSignal, str], None] | None = None,
        select_action: bool = True,
    ) -> ControllerProposal:
        started = time.monotonic()
        self.last_reward_updates = []
        stage_started = time.monotonic()
        signal = await self.assessor.assess(self._last_observation, observation)
        assessor_completed = time.monotonic()
        stages = {"visual_assessment": assessor_completed - stage_started}
        features = self.assessor.last_features
        if not signal.new_evidence:
            features = None
        source_time = signal.measured_at_monotonic_s
        outcome = observation.action_outcome
        if outcome is not None and signal.new_evidence and source_time > 0:
            def before_source(event: dict[str, Any]) -> bool:
                timestamp = next((event.get(key) for key in (
                    "input_dispatch_monotonic_s", "dispatch_monotonic_s", "dispatched_at_monotonic_s",
                    "started_at_monotonic_s", "observed_at_monotonic_s")
                    if isinstance(event.get(key), (int, float))), None)
                return timestamp is None or float(timestamp) <= source_time
            outcome = replace(outcome,
                input_events=tuple(event for event in outcome.input_events if before_source(event)),
                execution_events=tuple(event for event in outcome.execution_events if before_source(event)))
        meaningful_scene_change = self._meaningful_scene_transition(features)
        if meaningful_scene_change:
            self._scene_generation += 1
        self.scene_id = f"{observation.episode_id or self._episode_id or 'episode'}:{self._scene_generation}"
        if before_select is not None:
            stage_started = time.monotonic()
            before_select(signal, self.scene_id)
            stages["context_and_guidance"] = time.monotonic() - stage_started
        if meaningful_scene_change and self._guidance and self._guidance.scene_dependent:
            self.set_guidance(None)
        has_outcome = outcome is not None and bool(outcome.input_events or outcome.execution_events)
        pending_items = [(None, self._pending), *self._deferred_pending.items()]
        for deferred_id, pending in pending_items:
            if pending is None or features is None or not (
                not self.config.require_verified_execution or has_outcome):
                continue
            action_id, context_key, before = pending
            semantic_id = self._candidate_semantic_ids.get(action_id)
            learning_ids = tuple(dict.fromkeys((action_id, semantic_id or action_id)))
            # A proposal is not evidence that the browser received input. Learn only
            # when an executor record for this exact candidate/controller confirms a
            # dispatched input in the interval (or a persistent held input).
            matching = [event for event in (outcome.execution_events if outcome else ())
                        if event.get("candidate_id") == action_id
                        and (deferred_id is None or event.get("execution_id") == deferred_id)
                        and (deferred_id is not None or event.get("execution_id") not in self._deferred_pending)
                        and (event.get("controller_id") in {self.controller_id,
                                "hybrid-cpu-explorer-async-vlm-v3"} or
                            (action_id in self._external_candidate_ids and
                                event.get("controller_id") in {"lumine2", "gamescaling"}))
                        and event.get("state") in {"running", "completed"}
                        and not event.get("error")]
            execution_ids = {str(event.get("execution_id")) for event in matching}
            dispatched = bool(outcome and any(str(event.get("execution_id")) in execution_ids
                             for event in outcome.input_events))
            held = any(event.get("held_keys") or event.get("held_buttons")
                       for event in matching)
            if not self.config.require_verified_execution or ((dispatched or held) and matching):
                # Novelty is exploration evidence only. Predictable action effects
                # come from repeated, causally attributed relationships, not from
                # aggregate pixel difference.
                novelty = features.novelty
                controllability = min(1.0, max(0.0,
                    self._effect_preferences.get(action_id, 0.0) * 4.0))
                reward = (self.config.exploration_reward_weight * novelty +
                    self.config.controllability_reward_weight * controllability
                    if self.config.objective_reward_enabled else
                    0.25 * novelty + 0.20 * controllability)
                if signal.stagnated:
                    reward *= 0.25
                component_scale = 0.25 if signal.stagnated else 1.0
                trial_ids = {str(event.get("trial_id") or event.get("candidate_trial_id") or
                                 event.get("execution_id")) for event in matching}
                for trial_id in trial_ids:
                    if not trial_id:
                        continue
                    prior = self._trial_component_values.get(trial_id)
                    if prior is None:
                        prior = {"n": 0, "reward": 0.0, "novelty": 0.0,
                                 "control": 0.0, "context": context_key,
                                 "candidate": action_id}
                        self._trial_component_values[trial_id] = prior
                    n = int(prior["n"])
                    old_means = tuple(float(prior[name]) / n if n else 0.0
                                      for name in ("reward", "novelty", "control"))
                    prior["n"] = n + 1
                    prior["reward"] = float(prior["reward"]) + reward
                    prior["novelty"] = float(prior["novelty"]) + novelty * component_scale
                    prior["control"] = float(prior["control"]) + controllability * component_scale
                    new_n = int(prior["n"])
                    new_means = tuple(float(prior[name]) / new_n
                                      for name in ("reward", "novelty", "control"))
                    trial_key = f"{trial_id}:{action_id}"
                    first_sample = trial_key not in self._counted_trial_ids
                    self._counted_trial_ids.add(trial_key)
                    for stat_context in self._context_chain(context_key):
                        for learning_id in learning_ids:
                            values = self.stats.setdefault((stat_context, learning_id), [0.0, 0.0])
                            values[0] += new_means[0] - old_means[0]
                            if first_sample:
                                values[1] += 1
                            key = (stat_context, learning_id)
                            self.exploration_reward_sums[key] = self.exploration_reward_sums.get(key, 0.0) + new_means[1] - old_means[1]
                            self.controllability_reward_sums[key] = self.controllability_reward_sums.get(key, 0.0) + new_means[2] - old_means[2]
                            if first_sample:
                                self.exploration_reward_counts[key] = self.exploration_reward_counts.get(key, 0) + 1
                                self.controllability_reward_counts[key] = self.controllability_reward_counts.get(key, 0) + 1
                self.last_reward_updates.append({
                    "candidate_id": action_id, "context_key": context_key,
                    "reward": reward, "stagnated": bool(signal.stagnated),
                    "execution_verified": bool((dispatched or held) and matching),
                    "reward_scope": "internal visual novelty and controllability; not evaluator score",
                })
                self._persist_confirmed_action_effect(self.last_reward_updates[-1], observation)
                self._update_duration_level(action_id, reward, bool(signal.stagnated), context_key)
                if deferred_id is not None:
                    self._deferred_pending.pop(deferred_id, None)
        # Never carry an unverified reward forward to an unrelated subsequent action.
        if has_outcome or not self.config.require_verified_execution:
            self._pending = None
        context_key = self._context_key(features)
        if meaningful_scene_change:
            self._end_active_trial("confirmed_scene_transition")
            self._pending = None
            self._deferred_pending.clear()
            self._recent_objective_by_candidate.clear()
            self._last_outcome_label = "unknown"
            self._last_outcome_at_s = 0.0
            self._knowledge_events.append({"event_id": uuid.uuid4().hex,
                "kind": "scene_transition", "scene_id": self.scene_id,
                "learning_preserved": True, "reason": "persistent visual scene evidence"})
            del self._knowledge_events[:-128]
        recent_effect = self._recent_action_effectiveness(self._active_trial_candidate_id,
            self._active_trial_context_key, context_key, time.monotonic(), self._active_trial_id)
        recent_progress = bool(recent_effect and recent_effect.get("classification") == "positive")
        recovering = bool(signal.stagnated and not recent_progress)
        # Trial expiry, stagnation recovery and input release are decided
        # together in _select_from_assessment(). Ending the trial here used to
        # turn every 200 ms stagnant frame into a release/restart cycle before
        # the minimum useful observation window could elapse.
        if not select_action:
            # Preserve visual assessment, scene detection and verified outcome
            # attribution while another exclusive controller owns action selection.
            self._last_observation = observation
            self._last_features = features
            self._last_signal = signal
            self._decision_index += 1
            # The hybrid arbiter owns cleanup when another controller takes the
            # action slot; do not defer a CPU release request into that program's
            # later decisions.
            self._release_before_next_action = False
            return ControllerProposal(
                controller_id=self.controller_id,
                decision=Decision(plan=ActionPlan.empty(), note="assessment only; another controller owns input"),
                episode_id=observation.episode_id, observation_id=observation.observation_id,
                source_observation_monotonic_s=observation.captured_at_monotonic_s,
                created_at_monotonic_s=max(time.monotonic(), started),
                valid_until_monotonic_s=max(time.monotonic(), started) + 1.0,
                max_observation_age_s=1.0,
            )
        if before_action_selection is not None:
            stage_started = time.monotonic()
            before_action_selection(signal, self.scene_id)
            stages["candidate_refresh"] = time.monotonic() - stage_started
        self._refresh_persistent_action_memory(observation, context_key)
        stage_started = time.monotonic()
        proposal = self._select_from_assessment(
            observation, signal, features, context_key, recovering, started,
            count_decision=True)
        stages["action_selection"] = time.monotonic() - stage_started
        stages["total"] = time.monotonic() - started
        self.last_decision_stages_s = stages
        return proposal

    def apply_objective_reward(self, *, event_id: str, candidate_id: str | None,
                               context_key: str | None, reward: float,
                               confidence: float, source_observation_id: str,
                               measurement_confidence: float | None = None,
                               indicator_confidence: float | None = None,
                               objective_relevance: float | None = None,
                               attribution_confidence: float | None = None,
                               trial_ids: tuple[str, ...] = (),
                               physical_dispatch_ids: tuple[str, ...] = (),
                               context_keys: tuple[str, ...] = ()) -> bool:
        """Add objective evidence independently of actual UCB action trials."""
        dimensions = (
            self.config.min_measurement_confidence if measurement_confidence is None else measurement_confidence,
            self.config.min_indicator_confidence if indicator_confidence is None else indicator_confidence,
            self.config.min_objective_relevance if objective_relevance is None else objective_relevance,
            self.config.min_attribution_confidence if attribution_confidence is None else attribution_confidence,
        )
        minimums = (self.config.min_measurement_confidence, self.config.min_indicator_confidence,
                    self.config.min_objective_relevance, self.config.min_attribution_confidence)
        contexts = tuple(dict.fromkeys(str(value) for value in context_keys if str(value)))
        if not contexts and context_key:
            contexts = (context_key,)
        if (not self.config.objective_reward_enabled or not candidate_id or not contexts or
                not trial_ids or not physical_dispatch_ids or
                any(not math.isfinite(value) or value < minimum
                    for value, minimum in zip(dimensions, minimums)) or
                not math.isfinite(reward) or reward == 0 or
                event_id in self._objective_reward_event_ids):
            return False
        # The candidate may have disappeared after dispatch; provenance, not the
        # current candidate list, determines whether delayed evidence is eligible.
        context = context_key or contexts[-1]
        semantic_id = self._candidate_semantic_ids.get(candidate_id, candidate_id)
        learning_ids = tuple(dict.fromkeys((candidate_id, semantic_id)))
        previous_mean, previous_count = self._objective_stat(context, semantic_id)
        if not previous_count and semantic_id != candidate_id:
            previous_mean, previous_count = self._objective_stat(context, candidate_id)
        weight = math.prod(max(0.0, min(1.0, value)) for value in dimensions)
        per_context_weight = weight / len(contexts)
        context_updates: dict[str, float] = {}
        for source_context in contexts:
            for stat_context in self._context_chain(source_context):
                context_updates[stat_context] = context_updates.get(stat_context, 0.0) + per_context_weight
        for stat_context, context_weight in context_updates.items():
            for learning_id in learning_ids:
                key = (stat_context, learning_id)
                values = self.objective_reward_stats.setdefault(key, [0.0, 0.0, 0.0])
                values[0] += context_weight * max(-1.0, min(1.0, reward))
                values[1] += context_weight
                values[2] += context_weight / max(weight, 1e-12)
        self._objective_reward_event_ids.add(event_id)
        if len(self._objective_reward_event_ids) > 4096:
            self._objective_reward_event_ids = set(list(self._objective_reward_event_ids)[-2048:])
        record = {"event_id": event_id, "candidate_id": candidate_id,
            "context_key": context, "reward": reward,
            "context_keys": list(contexts),
            "weighted_component": self.config.objective_reward_weight * weight * reward,
            "confidence": confidence, "source_observation_id": source_observation_id,
            "measurement_confidence": dimensions[0], "indicator_confidence": dimensions[1],
            "objective_relevance": dimensions[2], "attribution_confidence": dimensions[3],
            "applied_once": True}
        self.objective_reward_updates.append(record)
        self._last_outcome_label = "positive" if reward > 0 else "negative"
        self._last_outcome_at_s = time.monotonic()
        if previous_count > 0 and previous_mean * reward < 0:
            self._knowledge_events.append({"event_id": uuid.uuid4().hex,
                "kind": "context_knowledge_invalidated", "candidate_id": candidate_id,
                "context_key": context, "previous_estimate": previous_mean,
                "contradicting_reward": float(reward), "reward_event_id": event_id,
                "source_observation_id": source_observation_id,
                "reason": "contradictory attributed objective evidence"})
            del self._knowledge_events[:-128]
        classification = "positive" if reward > 0 else "negative" if reward < 0 else "neutral"
        self._recent_objective_by_candidate[candidate_id] = {
            "at": time.monotonic(), "reward": float(reward),
            "classification": classification, "context_key": context,
            "trial_ids": tuple(trial_ids)}
        self._update_duration_level(candidate_id, float(reward), reward < 0, context)
        self.last_reward_updates.append({**record, "reward_scope": "objective progress from attributed physical execution"})
        return True

    def context_for_candidate(self, candidate_id: str | None) -> str | None:
        return self._candidate_contexts.get(candidate_id or "")

    def _recent_action_effectiveness(self, candidate_id: str | None,
                                     trial_context: str | None,
                                     current_context: str, now: float,
                                     trial_id: str | None) -> dict[str, Any] | None:
        """Return fresh attributed outcome evidence for this action and context only."""
        if not candidate_id or not trial_context or not trial_id:
            return None
        evidence = self._recent_objective_by_candidate.get(candidate_id)
        if not isinstance(evidence, dict) or now - float(evidence.get("at", 0.0)) > 3.0:
            return None
        if trial_id not in set(evidence.get("trial_ids", ())):
            return None
        source_context = str(evidence.get("context_key") or "unknown")
        if (source_context not in self._context_chain(trial_context) or
                source_context not in self._context_chain(current_context)):
            return None
        return evidence

    def select_from_assessment(self, observation: HarnessObservation) -> ControllerProposal:
        """Select CPU fallback using the already-computed current visual assessment."""
        if self._last_signal is None:
            raise RuntimeError("no assessed observation is available for CPU fallback")
        features = self._last_features
        context_key = self._context_key(features)
        return self._select_from_assessment(
            observation, self._last_signal, features, context_key,
            bool(self._last_signal.stagnated), time.monotonic(), count_decision=False)

    def _select_from_assessment(
        self, observation: HarnessObservation, signal: AssessmentSignal,
        features: Any, context_key: str, recovering: bool, started: float,
        *, count_decision: bool,
    ) -> ControllerProposal:
        active_index = next((index for index, candidate in enumerate(self.candidates)
            if self._active_trial_candidate_id is not None and
            self._action_id(index, candidate) == self._active_trial_candidate_id), None)
        now = time.monotonic()
        previous_trial_candidate_id = self._active_trial_candidate_id
        active_effect = self._recent_action_effectiveness(self._active_trial_candidate_id,
            self._active_trial_context_key, context_key, now, self._active_trial_id)
        trial_started = self._active_trial_started_at_s
        # Trial selection can precede the action's 200 ms execution boundary.
        # The useful-effect clock starts on confirmed physical dispatch.
        window_started = self._active_trial_window_started_at_s or self._active_trial_execution_started_at_s
        elapsed = max(0.0, now - window_started) if window_started else 0.0
        # A single static/repeated screenshot is not enough to declare a trial
        # ineffective. In particular, the 200 ms observation cadence otherwise
        # ended every trial on every frame, releasing the input before it could
        # produce an observable result.
        recovering = bool(recovering and active_index is not None and elapsed >= 0.8)
        interrupt_reason = self._trial_interruption_reason
        if interrupt_reason == "fresh_tactical_recommendation" and active_index is not None:
            tactical_index_for_compare = next((index for index, candidate in enumerate(self.candidates)
                if self._tactical_candidate_id and
                self._action_id(index, candidate) == self._tactical_candidate_id), None)
            if tactical_index_for_compare is None or self._candidate_rejection_penalty(
                    self._tactical_candidate_id or "", context_key) >= .75:
                interrupt_reason = None
            else:
                total = max(1.0, sum(self._trial_stat(context_key,
                    self._action_id(index, candidate))[1]
                    for index, candidate in enumerate(self.candidates)))
                if self._tactical_preference_weight < .25:
                    current_score = self._score_candidate(active_index, context_key,
                        total_trials=total, force_explore=False)["final_score"]
                    tactical_score = self._score_candidate(tactical_index_for_compare, context_key,
                        total_trials=total, force_explore=False)["final_score"]
                    if tactical_score - current_score < .05:
                        interrupt_reason = None
        if active_index is None and self._active_trial_candidate_id is not None:
            interrupt_reason = "candidate_unavailable"
        elif recovering:
            interrupt_reason = "sustained_stagnation"
        elif self._action_penalties.get(self._active_trial_candidate_id or "", 0.0) >= .75:
            interrupt_reason = "confirmed_rejection"
        elif active_effect and active_effect.get("classification") == "negative":
            interrupt_reason = "objective_regression"
        elif (self._active_trial_candidate_id and
              self._active_trial_candidate_id.startswith("action:semantic:approach:") and
              "near" in self._context_dimensions.get("target", "") and
              "near" not in self._active_trial_context_dimensions.get("target", "")):
            interrupt_reason = "expected_effect_achieved"
        elif (self._active_trial_candidate_id and
              self._active_trial_candidate_id.startswith("action:semantic:avoid:") and
              "far" in self._context_dimensions.get("threat", "") and
              "far" not in self._active_trial_context_dimensions.get("threat", "")):
            interrupt_reason = "expected_effect_achieved"
        elif (self._active_trial_execution_started_at_s is None and trial_started is not None and
              now - trial_started >= 1.0):
            interrupt_reason = "dispatch_not_confirmed"
        elif (elapsed >= self._active_trial_max_duration_s and
              not (active_index is not None and
                   self.candidates[active_index].get("action") == "set_keys" and
                   not recovering)):
            interrupt_reason = "maximum_duration"
        elif any("health-loss" == item or "threat-closing" == item for item in self._semantic_context) and \
                self._active_trial_candidate_id and self._active_trial_candidate_id.startswith("action:semantic:approach:"):
            interrupt_reason = "emerging_threat"
        elif self._guidance and self._guidance.objective_id and \
                self._context_dimensions.get("objective") not in {"unknown", self._guidance.objective_id}:
            interrupt_reason = "objective_guidance_changed"
        elif (active_index is not None and self.candidates[active_index].get("action") == "set_keys" and
              elapsed >= .8 and not (active_effect and
                  active_effect.get("classification") == "positive") and
              (self._active_trial_last_rerank_at_s is None or
               now - self._active_trial_last_rerank_at_s >= .8)):
            # Only fresh attributed feedback for this action/context permits
            # indefinite continuation. Neutral and absent feedback are reevaluated.
            interrupt_reason = ("neutral_effectiveness_rerank" if active_effect and
                active_effect.get("classification") == "neutral" else "unknown_effectiveness_rerank")
        elif (active_index is not None and elapsed >= .8 and
              not str(self.candidates[active_index].get("_candidate_key", "")).startswith("behavior:") and
              not (active_effect and active_effect.get("classification") == "positive") and
              any(str(candidate.get("_candidate_key", "")).startswith("behavior:") and
                  self._action_id(index, candidate) not in self._physically_dispatched_candidate_ids and
                  self._candidate_rejection_penalty(
                      self._action_id(index, candidate), context_key) < .75
                  for index, candidate in enumerate(self.candidates))):
            # New closed-loop behavior opportunities should get an actual trial
            # once the current primitive has had enough time to show its effect.
            # Keep known productive trials intact and preserve the initial
            # 800 ms observation window for unproven actions.
            interrupt_reason = "new_applicable_behavior_candidate"
        if active_index is not None and not interrupt_reason:
            action_index = active_index
            self._active_trial_action = active_index
            self.last_selected_action_index = active_index
            self.last_selected_candidate_id = self._active_trial_candidate_id
            self.last_selected_trial_id = self._active_trial_id
            self._active_trial_remaining = max(0, self._active_trial_remaining - 1)
            if (self.candidates[active_index].get("action") == "set_keys" and
                    elapsed >= self._active_trial_max_duration_s):
                # Continue a productive persistent input across evidence
                # windows while retaining its trial and physical-dispatch IDs.
                # Stagnation, regression, rejection and threats still interrupt
                # it above.
                self._active_trial_window_started_at_s = now
                self._active_trial_max_duration_s = .8
                self._active_trial_remaining = 3
                self._active_trial_last_rerank_at_s = now
            rationale = "continuing the current closed-loop action trial"
            self.last_guidance_effect = {"action_selection_changed": False,
                                         "trial_duration_changed": False}
        else:
            if self._active_trial_candidate_id is not None:
                if interrupt_reason == "sustained_stagnation":
                    self.recovery_count += 1
                    self._avoid_candidate_once = self._active_trial_candidate_id
                self._end_active_trial(interrupt_reason or "reconsidered", replacement=None)
            if self._active_trial_candidate_id is not None and active_index is None:
                # The tracked target disappeared or became inapplicable. End the
                # old trial identity before selecting from the refreshed candidates.
                self._active_trial_candidate_id = None
                self._active_trial_action = None
                self._active_trial_remaining = 0
                self._active_trial_id = None
                self._active_trial_context_key = None
            guided_rng_state = self.rng.getstate()
            guided_value = self._guidance
            tactical_index = next((index for index, candidate in enumerate(self.candidates)
                if self._tactical_candidate_id and
                self._action_id(index, candidate) == self._tactical_candidate_id), None)
            if (tactical_index is not None and tactical_index != active_index and
                    self._tactical_preference_weight >= .25 and
                    self._action_penalties.get(self._tactical_candidate_id or "", 0.0) < .75):
                action_index, rationale = tactical_index, "interrupting for fresh applicable tactical recommendation"
            else:
                action_index, rationale = self._select(context_key, force_explore=recovering)
            guided_rng_after = self.rng.getstate()
            guided_scores = copy.deepcopy(self.last_selection_scores)
            guidance_active = self._guidance is not None
            baseline_index = action_index
            guidance_score_modified = False
            if guidance_active:
                candidate_contexts_before = dict(self._candidate_contexts)
                self._guidance = None
                self.rng.setstate(guided_rng_state)
                baseline_index, _ = self._select(context_key, force_explore=recovering)
                baseline_scores = {row["candidate_id"]: row["final_score"]
                                   for row in self.last_selection_scores}
                guided_score_map = {row["candidate_id"]: row["final_score"]
                                    for row in guided_scores}
                guidance_score_modified = any(
                    row.get("eligible") and row["candidate_id"] in baseline_scores and
                    abs(float(row["final_score"]) - float(baseline_scores[row["candidate_id"]])) > 1e-12
                    for row in guided_scores)
                self._guidance = guided_value
                self._candidate_contexts = candidate_contexts_before
                self.last_selection_scores = guided_scores
                # Restored below from the saved object; this assignment keeps the
                # counterfactual from consuming the live controller's randomness.
                self.rng.setstate(guided_rng_after)
            self._active_trial_action = action_index
            self._active_trial_candidate_id = self._action_id(action_index, self.candidates[action_index])
            if self._active_trial_candidate_id == self._avoid_candidate_once:
                # No alternative was eligible (for example, all were rejected).
                # Retain the least-bad action and allow another evidence window.
                self._avoid_candidate_once = None
            self._active_trial_id = uuid.uuid4().hex
            self.last_selected_action_index = action_index
            self.last_selected_candidate_id = self._active_trial_candidate_id
            self.last_selected_trial_id = self._active_trial_id
            self._active_trial_context_key = context_key
            self._active_trial_context_dimensions = dict(self._context_dimensions)
            self._active_trial_started_at_s = time.monotonic()
            self._active_trial_execution_started_at_s = None
            self._active_trial_window_trial_id = None
            self._active_trial_window_started_at_s = None
            self._active_trial_last_rerank_at_s = self._active_trial_started_at_s
            self._last_selected_candidate_id = self._active_trial_candidate_id
            self._last_selected_at_s = self._active_trial_started_at_s
            self.last_penalty_effect = {"selection_changed": False,
                "selected_action_id": self._action_id(action_index, self.candidates[action_index]),
                "counterfactual_action_id": None,
                "penalized_candidates": sorted(self._action_penalties)}
            if self._action_penalties:
                live_penalties = self._action_penalties
                live_state = self.rng.getstate()
                self._action_penalties = {}
                self.rng.setstate(guided_rng_state)
                penalty_baseline_index, _ = self._select(context_key, force_explore=recovering)
                self.rng.setstate(live_state)
                self._action_penalties = live_penalties
                baseline_id = self._action_id(penalty_baseline_index, self.candidates[penalty_baseline_index])
                selected_id = self._action_id(action_index, self.candidates[action_index])
                self.last_penalty_effect = {
                    "selection_changed": baseline_id != selected_id,
                    "selected_action_id": selected_id,
                    "counterfactual_action_id": baseline_id,
                    "penalized_candidates": sorted(live_penalties),
                }
            elif not self._action_penalties:
                self.last_penalty_effect = {"selection_changed": False,
                    "selected_action_id": self._action_id(action_index, self.candidates[action_index]),
                    "counterfactual_action_id": self._action_id(action_index, self.candidates[action_index]),
                    "penalized_candidates": []}
            selected_id = self._action_id(action_index, self.candidates[action_index])
            duration_index = self._duration_level(context_key, selected_id)
            causal_preference = self._effect_preferences.get(
                self._action_id(action_index, self.candidates[action_index]), 0.0)
            if causal_preference >= .15:
                duration_index = min(len(self.config.durations_s) - 1, duration_index + 1)
            elif causal_preference <= -.15:
                duration_index = max(0, duration_index - 1)
            self.last_trial_horizon_s = self.config.durations_s[duration_index]
            if self.candidates[action_index].get("action") == "set_keys":
                # Directional controls are persistent inputs, not pulses. A
                # 200 ms horizon made every frame boundary look like an expired
                # action and caused the runner to release/repress the same keys.
                self.last_trial_horizon_s = max(.8, self.last_trial_horizon_s)
            base_duration = self.last_trial_horizon_s
            preferred = bool(self._guidance and
                             self._action_id(action_index, self.candidates[action_index])
                             in self._guidance.preferred_actions)
            if preferred:
                requested = self._guidance.recommended_trial_duration_s
                if requested is not None:
                    self.last_trial_horizon_s = min(
                        self.config.durations_s,
                        key=lambda item: (abs(item - requested), item),
                    )
            if self.candidates[action_index].get("action") == "set_keys":
                # Guidance may shorten the nominal recommendation, but it must
                # not turn a persistent directional input back into a 200 ms
                # pulse. Reassess it at decisions while retaining its ownership.
                self.last_trial_horizon_s = max(.8, self.last_trial_horizon_s)
            self.last_guidance_effect = {
                "candidate_scores_modified": guidance_score_modified,
                "action_selection_changed": bool(guidance_active and baseline_index != action_index),
                "counterfactual_action_id": self._action_id(
                    baseline_index, self.candidates[baseline_index]
                ),
                "selected_action_id": self._action_id(action_index, self.candidates[action_index]),
                "preferred_action": preferred,
                "requested_trial_duration_s": (
                    self._guidance.recommended_trial_duration_s
                    if preferred and self._guidance else None
                ),
                "base_trial_duration_s": base_duration,
                "selected_trial_duration_s": self.last_trial_horizon_s,
                "trial_duration_changed": self.last_trial_horizon_s != base_duration,
            }
            self._active_trial_remaining = max(0, round(self.last_trial_horizon_s / 0.2) - 1)
            self._active_trial_max_duration_s = self.last_trial_horizon_s
            self._active_trial_expected_effect = self._expected_effect(self.candidates[action_index])
            if (previous_trial_candidate_id == self._active_trial_candidate_id and
                    self.candidates[action_index].get("action") == "set_keys"):
                # A trial boundary does not imply an input ownership boundary.
                # Keep the already-held directional input when the same control
                # remains the best action; the runner can then recognize this as
                # a continuation and avoid cancel/release/repress churn.
                self._release_before_next_action = False
            if self.last_trial_event.get("event") in {"ended", "completed"}:
                self.last_trial_event["replacement_candidate_id"] = selected_id
                for event in reversed(self._knowledge_events):
                    if event.get("event_id") == self.last_trial_event.get("event_id"):
                        event["replacement_candidate_id"] = selected_id
                        break
            self.last_trial_event = {"event": "started", "trial_id": self._active_trial_id,
                "candidate_id": selected_id, "context_key": context_key,
                "planned_duration_s": self.last_trial_horizon_s,
                "expected_effect": self._active_trial_expected_effect,
                "minimum_duration_s": min(.2, self.last_trial_horizon_s),
                "maximum_duration_s": self.last_trial_horizon_s,
                "completion_conditions": ["objective progress confirmed", "expected effect achieved"],
                "interruption_conditions": ["negative progress", "rejection", "target loss",
                    "threat", "stagnation", "fresh better tactical action", "objective change",
                    "maximum duration"]}
            self._knowledge_events.append({"event_id": uuid.uuid4().hex,
                "kind": "action_trial_started", **self.last_trial_event})
            del self._knowledge_events[:-128]
        action = dict(self.candidates[action_index])
        action.pop("_candidate_key", None)
        if action.get("action") in {"click", "click_hold", "mouse_move"}:
            if action.get("coordinate_space", "normalized") == "normalized":
                action["x"] = min(self.viewport[0] - 1,
                    max(0.0, float(action["x"]) * self.viewport[0]))
                action["y"] = min(self.viewport[1] - 1,
                    max(0.0, float(action["y"]) * self.viewport[1]))
            action["coordinate_space"] = "pixels"
        if action.get("action") == "set_keys":
            action.pop("duration", None)
        # Candidate identity is derived from its canonical action before viewport
        # coordinates are expanded for execution.
        action_id = self._action_id(action_index, self.candidates[action_index])
        trial_context = self._active_trial_context_key or context_key
        self._pending = (action_id, trial_context, features.difference if features else 0.0)
        duration = max(0.2, observation.remaining_s or 0.2)
        decision = Decision(
            plan=ActionPlan([action]),
            thinking=rationale,
            note=(f"UCB {rationale}; visual change={signal.visual_change}; "
                  f"stagnated={signal.stagnated}; recovery={recovering}"),
            counts_as_step=True,
        )
        now = time.monotonic()
        proposal = ControllerProposal(
            controller_id=self.controller_id,
            decision=decision,
            episode_id=observation.episode_id,
            observation_id=observation.observation_id,
            source_observation_monotonic_s=observation.captured_at_monotonic_s,
            created_at_monotonic_s=max(now, started),
            valid_until_monotonic_s=max(now, started) + 1.0,
            priority=0,
            max_observation_age_s=1.0,
            candidate_id=action_id,
            candidate_trial_id=self._active_trial_id,
            candidate_context_key=trial_context,
            candidate_scene_id=self.scene_id,
            release_inputs=self._release_before_next_action,
        )
        self._release_before_next_action = False
        self._last_observation = observation
        self._last_features = features
        self._last_signal = signal
        if count_decision:
            self._decision_index += 1
        return proposal

    def set_guidance(self, guidance: StrategicGuidance | None) -> None:
        """Apply fresh model guidance; reset an incompatible in-flight action trial."""
        signature = None if guidance is None else (
            tuple(guidance.preferred_actions), tuple(guidance.ineffective_actions),
            guidance.recommended_trial_duration_s,
            guidance.objective_id or guidance.immediate_objective,
        )
        if signature != self._guidance_signature:
            self._end_active_trial("strategic_guidance_changed")
        self._guidance = guidance
        self._guidance_signature = signature

    def set_action_penalties(self, penalties: dict[str, float]) -> None:
        """Set bounded, episode-local evidence penalties by stable candidate ID."""
        self._action_penalties = {
            str(key): min(2.0, max(0.0, float(value)))
            for key, value in penalties.items()
            if math.isfinite(float(value)) and float(value) > 0
        }
        active_id = self._active_trial_candidate_id
        if active_id is not None:
            if self._action_penalties.get(active_id, 0.0) >= 0.75:
                self._end_active_trial("confirmed_rejection")

    def set_mechanics_preferences(self, preferences: dict[str, float]) -> None:
        self._mechanics_preferences = {str(key): min(.5, max(0.0, float(value)))
            for key, value in preferences.items()
            if math.isfinite(float(value)) and float(value) > 0}

    def set_tactical_recommendation(self, candidate_id: str | None,
                                    weight: float = .35,
                                    authority: str = "advisory", *,
                                    behavior: str | None = None,
                                    target_id: str | None = None,
                                    expected_effect: str | None = None) -> None:
        """Expose one fresh tactical candidate as a bounded selector preference."""
        self._tactical_candidate_id = str(candidate_id) if candidate_id else None
        self._tactical_preference_weight = min(.5, max(0.0, float(weight))) if candidate_id else 0.0
        self._tactical_authority = authority if authority in {"advisory", "preferred", "intervention"} else "advisory"
        self._tactical_behavior = ({
            "behavior": behavior.strip()[:96] if isinstance(behavior, str) and behavior.strip() else None,
            "target_id": target_id.strip()[:64] if isinstance(target_id, str) and target_id.strip() else None,
            "expected_effect": expected_effect.strip()[:120]
                if isinstance(expected_effect, str) and expected_effect.strip() else None,
        } if candidate_id else {})
        if (candidate_id and self._active_trial_candidate_id is not None and
                self._active_trial_candidate_id != candidate_id and
                (self._tactical_authority == "intervention" or self._tactical_preference_weight >= .25)):
            # Compare against current CPU ownership, not the prior tactical
            # recommendation. Repeated advice can still be new evidence for an
            # in-flight CPU trial that is pursuing a different candidate.
            self._trial_interruption_reason = "fresh_tactical_recommendation"

    def register_tactical_candidate(self, candidate: dict[str, Any], *,
                                    semantic_key: str,
                                    target_entity_id: str | None = None,
                                    target_entity_mode: str | None = None,
                                    expires_at_s: float | None = None,
                                    scene_id: str | None = None,
                                    objective_id: str | None = None) -> str | None:
        """Register a validated, episode-local tactical action in the shared CPU pool."""
        key = "tactical:" + str(semantic_key)[:120]
        item = {**candidate, "_candidate_key": key,
                **({"_tactical_entity_id": str(target_entity_id)} if target_entity_id else {}),
                **({"_tactical_entity_mode": target_entity_mode} if target_entity_mode else {}),
                **({"_tactical_expires_at": float(expires_at_s)} if expires_at_s is not None else {}),
                **({"_tactical_scene_id": str(scene_id)} if scene_id is not None else {}),
                **({"_tactical_objective_id": str(objective_id)} if objective_id is not None else {})}
        existing = next((index for index, row in enumerate(self.candidates)
                         if str(row.get("_candidate_key", "")) == key), None)
        if existing is not None:
            self.candidates[existing] = item
            self._tactical_candidates[key] = item
            return self._action_id(existing, item)
        if len(self.candidates) >= self.config.max_actions:
            removable = next((index for index in range(len(self.candidates)-1, -1, -1)
                if str(self.candidates[index].get("_candidate_key", "")).startswith("tactical:")), None)
            if removable is None:
                removable = next((index for index in range(len(self.candidates)-1, -1, -1)
                    if str(self.candidates[index].get("_candidate_key", "")).startswith(
                            (*DYNAMIC_CANDIDATE_PREFIXES, "behavior:"))), None)
            if removable is None:
                # A validated tactical action is fresh, tied to the current
                # observation and expires quickly. Preserve its dispatch path
                # when a full CPU pool contains only base actions by replacing
                # the final (lowest-priority generated) slot in place. Keeping
                # the index stable avoids shifting the remaining candidate IDs.
                removable = len(self.candidates) - 1
            evicted = self.candidates.pop(removable)
            evicted_key = evicted.get("_candidate_key")
            if evicted_key and str(evicted_key).startswith("tactical:"):
                self._tactical_candidates.pop(str(evicted_key), None)
        self.candidates.append(item)
        self._tactical_candidates[key] = item
        self.last_candidate_registration_error = None
        return self._action_id(len(self.candidates) - 1, item)

    def invalidate_visual_candidates(self, entity_types: set[str]) -> None:
        """Remove tactical actions whose visual definition was replaced."""
        for key, row in list(self._tactical_candidates.items()):
            if (row.get("_tactical_entity_id") is not None or
                    any(entity_type in key for entity_type in entity_types)):
                self._tactical_candidates.pop(key, None)
        self.candidates = [row for row in self.candidates
            if not (row.get("_tactical_entity_id") is not None or
                    any(entity_type in str(row.get("_candidate_key", "")) for entity_type in entity_types))]

    def set_effect_preferences(self, preferences: dict[str, float]) -> None:
        """Apply bounded preferences from repeatedly confirmed causal effects."""
        self._effect_preferences = {str(key): max(-.25, min(.25, float(value)))
            for key, value in preferences.items()
            if math.isfinite(float(value)) and float(value) != 0}

    def set_sequence_preferences(self, preferences: dict[str, float]) -> None:
        self._sequence_preferences = {str(key): max(-.35, min(.35, float(value)))
            for key, value in preferences.items()
            if math.isfinite(float(value)) and float(value) != 0}

    def action_candidates(self) -> tuple[dict[str, Any], ...]:
        internal_keys = {"_candidate_key", "_tactical_entity_id", "_tactical_entity_mode",
                         "_entity_track_id", "_entity_type", "_entity_semantic_role",
                         "_navigation_route"}
        return tuple({"id": self._action_id(index, action), "action": {
                         key: value for key, value in action.items()
                         if key not in internal_keys}}
                     for index, action in enumerate(self.candidates))

    def defer_pending_outcome(self, execution_id: str, candidate_id: str) -> None:
        """Retain a dispatched candidate whose effects postdate the captured frame."""
        if self._pending is not None and self._pending[0] == candidate_id:
            self._deferred_pending.setdefault(execution_id, self._pending)
            self._pending = None

    def confirm_physical_dispatch(self, candidate_id: str, trial_id: str | None,
                                  dispatched_at_monotonic_s: float, *,
                                  continuing_held_input: bool = False) -> bool:
        """Start the action-effect window only after confirmed physical control."""
        external_context = self._external_candidate_trials.get(
            (str(candidate_id or ""), str(trial_id or "")))
        if (external_context is not None and math.isfinite(dispatched_at_monotonic_s)):
            self._physically_dispatched_candidate_ids.add(str(candidate_id))
            self._external_candidate_trials.pop((str(candidate_id), str(trial_id)), None)
            return True
        if (not candidate_id or trial_id != self._active_trial_id or
                candidate_id != self._active_trial_candidate_id or
                not math.isfinite(dispatched_at_monotonic_s)):
            return False
        if trial_id not in self._dispatch_confirmed_trial_ids:
            self._dispatch_confirmed_trial_ids.add(trial_id or "")
            self._physically_dispatched_candidate_ids.add(candidate_id)
        new_held_trial = bool(continuing_held_input and
                              self._active_trial_window_trial_id != trial_id)
        if self._active_trial_execution_started_at_s is None or new_held_trial:
            self._active_trial_execution_started_at_s = dispatched_at_monotonic_s
            self._active_trial_window_started_at_s = dispatched_at_monotonic_s
            self._active_trial_last_rerank_at_s = dispatched_at_monotonic_s
            self._active_trial_window_trial_id = trial_id
        return True

    def score_external_candidate(self, candidate: dict[str, Any], context: str) -> dict[str, Any]:
        """Score another native proposal with the explorer's current UCB/effect model."""
        item = dict(candidate)
        index = len(self.candidates)
        self.candidates.append(item)
        try:
            total_trials = max(1.0, sum(self._trial_stat(context,
                self._action_id(position, action))[1]
                for position, action in enumerate(self.candidates)))
            score = self._score_candidate(index, context, total_trials=total_trials,
                force_explore=False,
                least_penalized_fallback=self._candidate_rejection_penalty(
                    self._action_id(index, item), context) >= .75)
            score["eligible"] = (score["rejection_penalty"] < .75 and
                score.get("predicted_collision_penalty", 0.0) < self.collision_risk_threshold)
            self._candidate_contexts[score["candidate_id"]] = context
            return score
        finally:
            self.candidates.pop()

    def _predicted_collision_risk(self, action: dict[str, Any]) -> tuple[float, float | None]:
        """Return a bounded risk penalty using fresh player and threat tracks."""
        scene = getattr(self, "_dynamic_scene", None)
        if not isinstance(scene, dict) or scene.get("player") is None or not scene.get("threats"):
            return 0.0, None
        try:
            captured = float(scene["timestamp_s"])
            now = time.monotonic()
            if not math.isfinite(captured) or now - captured > .6:
                return 0.0, None
            player = tuple(map(float, scene["player"]))
            threats = tuple(scene["threats"])
            width, height = self.viewport
            radius = max(12.0, min(width, height) * .025)
            vectors = {"ArrowLeft":(-1,0), "a":(-1,0), "A":(-1,0),
                "ArrowRight":(1,0), "d":(1,0), "D":(1,0),
                "ArrowUp":(0,-1), "w":(0,-1), "W":(0,-1),
                "ArrowDown":(0,1), "s":(0,1), "S":(0,1)}
            def movement_vector(keys: Any) -> tuple[float, float]:
                vector = [0.0, 0.0]
                for key in keys:
                    direction = vectors.get(str(key))
                    if direction:
                        vector[0] += direction[0]
                        vector[1] += direction[1]
                norm = math.hypot(*vector)
                return ((vector[0] / norm, vector[1] / norm)
                        if norm else (0.0, 0.0))

            raw_steps = action.get("steps")
            segments: list[tuple[float, tuple[float, float]]] = []
            if isinstance(raw_steps, (list, tuple)) and raw_steps:
                for step in raw_steps:
                    if not isinstance(step, dict):
                        continue
                    keys = list(step.get("keys", ()) or ())
                    if isinstance(step.get("key"), str):
                        keys.append(step["key"])
                    try:
                        duration = float(step.get("duration_ms", 0.0)) / 1000.0
                        if duration <= 0:
                            duration = float(step.get("duration_s", 0.0))
                    except (TypeError, ValueError):
                        duration = 0.0
                    if duration > 0:
                        segments.append((duration, movement_vector(keys)))
            else:
                keys = list(action.get("keys", ()) or ())
                if isinstance(action.get("key"), str):
                    keys.append(action["key"])
                try:
                    duration = float(action.get("duration_s", .45))
                    if action.get("duration_ms") is not None:
                        duration = float(action["duration_ms"]) / 1000.0
                except (TypeError, ValueError):
                    duration = .45
                segments.append((duration, movement_vector(keys)))
            horizon = min(1.0, max(.2, sum(duration for duration, _ in segments)))
            segments = [(min(duration, horizon), vector)
                        for duration, vector in segments]
            if not segments or not any(vector != (0.0, 0.0) for _, vector in segments):
                return 0.0, None
            measured_speed = math.hypot(*map(float, scene.get("player_velocity") or (0.0, 0.0)))
            speed = max(40.0, min(500.0, measured_speed or 100.0))
            closest = float("inf")
            def player_at(t: float) -> tuple[float, float]:
                x, y, elapsed = player[0], player[1], 0.0
                for duration, vector in segments:
                    active = min(duration, max(0.0, t - elapsed))
                    x += vector[0] * speed * active
                    y += vector[1] * speed * active
                    elapsed += duration
                    if elapsed >= t:
                        break
                return x, y
            tick = .05
            while tick < horizon + .001:
                t = min(horizon, tick)
                px, py = player_at(t)
                for position, velocity in threats:
                    tx = position[0] + velocity[0] * t
                    ty = position[1] + velocity[1] * t
                    closest = min(closest, math.hypot(px - tx, py - ty))
                tick += .05
            if closest >= radius * 2:
                return 0.0, closest
            penalty = min(.6, max(0.0, (radius * 2 - closest) / (radius * 2) * .6))
            return penalty, closest
        except (TypeError, ValueError, IndexError, OverflowError):
            return 0.0, None

    def register_external_selection(self, candidate_id: str, trial_id: str,
                                    context: str, before: float = 0.0) -> None:
        """Route verified external-agent execution through normal effect learning."""
        candidate_id, trial_id = str(candidate_id), str(trial_id)
        self._external_candidate_ids.add(candidate_id)
        self._external_candidate_trials[(candidate_id, trial_id)] = str(context)
        if len(self._external_candidate_ids) > 128:
            retained = set(list(self._external_candidate_ids)[-96:])
            self._external_candidate_ids.intersection_update(retained)
            self._external_candidate_trials = {
                key: value for key, value in self._external_candidate_trials.items()
                if key[0] in retained}
        self._candidate_contexts[candidate_id] = str(context)
        self._pending = (candidate_id, str(context), float(before))

    def discard_pending_outcome(self) -> None:
        """Do not learn from the CPU proposal when arbitration executed another action."""
        self._pending = None

    def record_objective_outcome(self, event_id: str, classification: str,
                                 *, context_key: str = "unknown",
                                 candidate_id: str | None = None,
                                 trial_ids: tuple[str, ...] = (),
                                 learning_eligible: bool = False,
                                 attribution_confidence: float = 0.0) -> bool:
        """Count objective evidence, including neutral and explicitly unknown outcomes."""
        if not event_id or event_id in self._objective_outcome_ids:
            return False
        label = {"beneficial": "positive", "detrimental": "negative",
                 "neutral": "neutral", "uncertain": "unknown"}.get(classification)
        if label is None:
            return False
        self._objective_outcome_ids.add(event_id)
        event_time = time.monotonic()
        counts = self.objective_outcome_counts[label]
        counts[context_key] = counts.get(context_key, 0) + 1
        try:
            attribution_confidence = float(attribution_confidence)
        except (TypeError, ValueError):
            attribution_confidence = 0.0
        verified = bool(learning_eligible and candidate_id and trial_ids and
            label != "unknown" and math.isfinite(attribution_confidence) and
            attribution_confidence >= self.config.min_attribution_confidence)
        if verified:
            self._last_outcome_label = label
            self._last_outcome_at_s = event_time
            self._recent_objective_by_candidate[candidate_id] = {
                "at": event_time, "reward": 0.0,
                "classification": label, "context_key": context_key,
                "trial_ids": tuple(trial_ids)}
        elif candidate_id or trial_ids:
            self.unverified_objective_outcomes.append({
                "event_id": event_id, "candidate_id": candidate_id,
                "trial_ids": tuple(trial_ids), "classification": label,
                "context_key": context_key,
                "attribution_confidence": attribution_confidence,
                "reason": ("not_learning_eligible" if not learning_eligible else
                    "uncertain_outcome" if label == "unknown" else
                    "missing_candidate_or_trial" if not candidate_id or not trial_ids else
                    "insufficient_attribution_confidence"),
            })
            del self.unverified_objective_outcomes[:-256]
        self.objective_evidence_state = "known" if label != "unknown" else (
            "unknown" if self.objective_evidence_state == "unknown" else self.objective_evidence_state)
        return True

    def _candidate_rejection_penalty(self, action_id: str, context: str) -> float:
        """Resolve exact candidate penalties first, then compatible action-level penalties."""
        direct = self._action_penalties.get(action_id)
        if direct is not None:
            return direct
        # Target/context-scoped rejection IDs may include stable semantic suffixes.
        prefix = action_id + "|"
        return max((value for key, value in self._action_penalties.items()
                    if key.startswith(prefix) and (context in key or "|any" in key)), default=0.0)

    def _score_candidate(self, index: int, context: str, *, total_trials: float,
                         force_explore: bool, least_penalized_fallback: bool = False) -> dict[str, Any]:
        action = self.candidates[index]
        action_id = self._action_id(index, action)
        semantic_id = self._semantic_action_id(action)
        self._candidate_semantic_ids[action_id] = semantic_id
        _, count = self._trial_stat(context, semantic_id)
        if not count and semantic_id != action_id:
            _, count = self._trial_stat(context, action_id)
        objective_mean, objective_count = self._objective_stat(context, semantic_id)
        if not objective_count and semantic_id != action_id:
            objective_mean, objective_count = self._objective_stat(context, action_id)
        stat_id = semantic_id if count or objective_count else action_id
        explore_key = next(((ctx, stat_id) for ctx in self._context_chain(context)
                            if self.exploration_reward_counts.get((ctx, stat_id), 0)), None)
        control_key = next(((ctx, stat_id) for ctx in self._context_chain(context)
                            if self.controllability_reward_counts.get((ctx, stat_id), 0)), None)
        explore_n = self.exploration_reward_counts.get(explore_key, 0) if explore_key else 0
        control_n = self.controllability_reward_counts.get(control_key, 0) if control_key else 0
        explore_mean = (self.exploration_reward_sums.get(explore_key, 0.0) / explore_n
                        if explore_key and explore_n else 0.0)
        control_mean = (self.controllability_reward_sums.get(control_key, 0.0) / control_n
                        if control_key and control_n else 0.0)
        # Objective exploitation has its own scale and evidence count. Its estimate
        # is available even when a dynamic candidate has no visual CPU trial.
        objective_exploitation = ((2.0 * objective_mean) if objective_mean >= 0 else
            (-.35 - 2.0 * abs(objective_mean))) if objective_count else 0.0
        regression = objective_count > 0 and objective_mean < 0
        exploration_bonus = min(.05 if regression else .40, self.config.exploration_c * math.sqrt(
            math.log1p(max(1.0, total_trials)) / (1.0 + count)))
        # These signals are bounded. They cannot overwhelm a confirmed regression.
        exploration_component = 0.0 if regression else min(.10, max(0.0, self.config.exploration_reward_weight * explore_mean))
        controllability_component = 0.0 if regression else min(.10, max(-.10,
            self.config.controllability_reward_weight * control_mean))
        guidance = self._guidance
        strategic = (0.20 if guidance and action_id in guidance.preferred_actions else
                     -.20 if guidance and action_id in guidance.ineffective_actions else 0.0)
        tactical = min(.20, max(0.0, self._tactical_preference_weight)) if action_id == self._tactical_candidate_id else 0.0
        mechanics = min(.20, max(0.0, self._mechanics_preferences.get(action_id, 0.0)))
        causal_effect = min(.25, max(-.25, self._effect_preferences.get(semantic_id,
            self._effect_preferences.get(action_id, 0.0))))
        behavior = .25 if (action_id == self._behavior_candidate_id or
            str(action.get("_candidate_key", "")).startswith("behavior:")) else 0.0
        plan_priority = (max(0.0, min(.2,
            float(action.get("_behavior_plan_priority", 0.0)) * .002))
            if action.get("_behavior_plan_step_id") is not None else 0.0)
        survival = self.last_survival_signal
        survival_component = (.35 if survival and (survival.health_loss or survival.threat_closing)
            and str(action.get("_candidate_key", "")).startswith("avoid:") else 0.0)
        sequence = min(.15, max(-.15, self._sequence_preferences.get(action_id, 0.0)))
        rejection = self._candidate_rejection_penalty(action_id, context)
        collision_penalty, predicted_clearance = self._predicted_collision_risk(action)
        switching_cost = (.035 if self._last_selected_candidate_id and
            action_id != self._last_selected_candidate_id and
            time.monotonic() - self._last_selected_at_s <= 1.0 else 0.0)
        # Keep the overall score finite and cap all non-objective preferences.
        preference = max(-.10 if regression else -.25,
                         min(.10 if regression else .50,
                             strategic + tactical + mechanics + behavior + plan_priority + survival_component + sequence + causal_effect))
        final = (objective_exploitation + exploration_bonus + exploration_component +
                 controllability_component + preference - rejection - switching_cost -
                 collision_penalty)
        return {"index": index, "candidate_id": action_id,
            "semantic_candidate_id": semantic_id,
            "objective_state": "known" if objective_count else "unknown",
            "objective_trials": objective_count,
            "objective_exploitation": objective_exploitation,
            "exploration_bonus": exploration_bonus,
            "exploration": exploration_component,
            "controllability": controllability_component,
            "strategic_preference": strategic, "tactical_preference": tactical,
            "behavior_plan_priority": plan_priority,
            "mechanics_preference": mechanics, "causal_effect_preference": causal_effect,
            "rejection_penalty": rejection, "switching_cost": switching_cost,
            "predicted_collision_penalty": collision_penalty,
            "predicted_minimum_clearance_px": predicted_clearance,
            "final_score": final, "least_penalized_fallback": least_penalized_fallback,
            "trial_count": count, "rationale": ("least penalized applicable candidate"
                if least_penalized_fallback else "finite objective UCB")}

    def _objective_stat(self, context: str, action_id: str) -> tuple[float, float]:
        for key in self._context_chain(context):
            values = self.objective_reward_stats.get((key, action_id))
            if values and values[1] > 0:
                confidence = self._context_confidence(context, key)
                return (values[0] / values[1]) * confidence, values[2] * confidence
        return 0.0, 0.0

    def _select(self, context: str, *, force_explore: bool) -> tuple[int, str]:
        if not self.candidates:
            raise ValueError("cannot select from an empty candidate set")
        total_trials = max(1.0, sum(self._trial_stat(context,
            self._action_id(index, action))[1] for index, action in enumerate(self.candidates)))
        penalties = [self._candidate_rejection_penalty(self._action_id(index, action), context)
                     for index, action in enumerate(self.candidates)]
        risks = [self._predicted_collision_risk(action)[0] for action in self.candidates]
        eligible = [index for index, penalty in enumerate(penalties)
            if penalty < .75 and risks[index] < self.collision_risk_threshold]
        fallback = not eligible
        if fallback:
            nonrejected = [index for index, penalty in enumerate(penalties) if penalty < .75]
            pool = nonrejected or list(range(len(self.candidates)))
            least_risk = min(risks[index] for index in pool)
            safest = [index for index in pool if math.isclose(risks[index], least_risk)]
            least_penalty = min(penalties[index] for index in safest)
            eligible = [index for index in safest if penalties[index] == least_penalty]
        avoid_index = next((index for index, action in enumerate(self.candidates)
            if self._action_id(index, action) == self._avoid_candidate_once), None)
        if avoid_index in eligible and len(eligible) > 1:
            eligible.remove(avoid_index)
        scores = [self._score_candidate(index, context, total_trials=total_trials,
            force_explore=force_explore, least_penalized_fallback=fallback)
            for index in eligible]
        # Forced exploration favors untried candidates only within a small bounded
        # bonus, after rejection eligibility has been applied.
        if force_explore:
            untried = [item for item in scores if item["trial_count"] == 0]
            if untried:
                for item in scores:
                    if item["trial_count"] == 0:
                        item["final_score"] += .12
                        item["exploration_bonus"] = min(.52, item["exploration_bonus"] + .12)
        score_by_id = {item["candidate_id"]: item for item in scores}
        for index, action in enumerate(self.candidates):
            action_id = self._action_id(index, action)
            if action_id not in score_by_id:
                record = self._score_candidate(index, context, total_trials=total_trials,
                    force_explore=force_explore, least_penalized_fallback=fallback)
                record["eligible"] = False
                score_by_id[action_id] = record
        for item in scores:
            item["eligible"] = (item["rejection_penalty"] < .75 and
                item.get("predicted_collision_penalty", 0.0) < self.collision_risk_threshold)
        self.last_selection_scores = sorted((dict(item) for item in score_by_id.values()),
            key=lambda item: (item["final_score"], item["candidate_id"]), reverse=True)
        # A validated strategic behavior proposal is an explicit mechanism
        # choice. Keep it eligible for continued execution after its initial
        # physical-coverage trial, while still respecting current-context
        # rejection penalties and candidate freshness from this observation.
        if self._context_dimensions.get("execution_mechanism") == "behavior":
            strategic_behavior = next((index for index in eligible
                if self._action_id(index, self.candidates[index]) ==
                    self._strategic_behavior_candidate_id), None)
            if strategic_behavior is not None:
                candidate_id = self._action_id(strategic_behavior,
                    self.candidates[strategic_behavior])
                self._candidate_contexts[candidate_id] = context
                for row in self.last_selection_scores:
                    if row["candidate_id"] == candidate_id:
                        row["rationale"] = "strategic behavior proposal: applicable and executable"
                        break
                return strategic_behavior, "strategic behavior proposal: applicable and executable"
        # Preserve an applicable behavior after its objective outcomes establish
        # productivity. This gate follows rejection filtering, so a learned
        # behavior cannot bypass current-context penalties.
        productive_behaviors = [index for index in eligible
            if str(self.candidates[index].get("_candidate_key", "")).startswith("behavior:") and
            (lambda stat: stat[1] >= 2 and stat[0] > 0)(self._objective_stat(
                context, self._action_id(index, self.candidates[index])))]
        if productive_behaviors:
            selected_index = max(productive_behaviors, key=lambda index:
                (score_by_id[self._action_id(index, self.candidates[index])]["final_score"], -index))
            candidate_id = self._action_id(selected_index, self.candidates[selected_index])
            self._candidate_contexts[candidate_id] = context
            for row in self.last_selection_scores:
                if row["candidate_id"] == candidate_id:
                    row["rationale"] = "productive behavior: objective progress confirmed"
                    break
            return selected_index, "productive behavior: objective progress confirmed"
        # A current route is a closed-loop controller output, not a one-time
        # entity-discovery trial. Keep it in control while its grounded action
        # remains eligible; observed rejection/effect penalties still remove it
        # from `eligible` and return control to exploration.
        navigation_routes = [index for index in eligible
            if self.candidates[index].get("_navigation_route") is True]
        if navigation_routes:
            selected_index = max(navigation_routes, key=lambda index:
                (score_by_id[self._action_id(index, self.candidates[index])]["final_score"], -index))
            candidate_id = self._action_id(selected_index, self.candidates[selected_index])
            self._candidate_contexts[candidate_id] = context
            for row in self.last_selection_scores:
                if row["candidate_id"] == candidate_id:
                    row["rationale"] = "current spatial route: fresh first step remains eligible"
                    break
            return selected_index, "current spatial route: fresh first step remains eligible"
        # Grounded entity actions are a separate capability from primitive
        # coverage. Give each eligible entity-derived action one physical trial
        # before primitive coverage can consume the remainder of a short episode.
        # Physical-dispatch confirmation, rather than proposal, clears this
        # first-trial priority.
        entity_candidates = [index for index in eligible
            if (str(self.candidates[index].get("_candidate_key", "")).startswith(
                DYNAMIC_CANDIDATE_PREFIXES) or
                str(self.candidates[index].get("_candidate_key", "")).startswith("behavior:")) and
            self._action_id(index, self.candidates[index]) not in
                self._physically_dispatched_candidate_ids]
        if entity_candidates:
            selected_index = max(entity_candidates, key=lambda index:
                (score_by_id[self._action_id(index, self.candidates[index])]["final_score"], -index))
            candidate_id = self._action_id(selected_index, self.candidates[selected_index])
            self._candidate_contexts[candidate_id] = context
            for row in self.last_selection_scores:
                if row["candidate_id"] == candidate_id:
                    row["rationale"] = "entity-candidate coverage: awaiting confirmed physical trial"
                    break
            return selected_index, "entity-candidate coverage: awaiting confirmed physical execution"
        # Give every applicable primitive candidate one real physical execution
        # before score exploitation can repeatedly favor an earlier action.
        # Proposals that never reach the executor do not count as coverage.
        base_ids = {self._action_id(index, action)
                    for index, action in enumerate(self._base_candidates)}
        untested = [index for index in eligible
            if self._action_id(index, self.candidates[index]) in base_ids and
            self._action_id(index, self.candidates[index]) not in
                self._physically_dispatched_candidate_ids]
        if untested:
            start = self._primitive_coverage_cursor % max(1, len(self.candidates))
            ordered = sorted(untested, key=lambda index: ((index - start) % len(self.candidates), index))
            index = ordered[0]
            self._primitive_coverage_cursor = index
            candidate_id = self._action_id(index, self.candidates[index])
            for row in self.last_selection_scores:
                if row["candidate_id"] == candidate_id:
                    row["rationale"] = "primitive coverage: awaiting confirmed physical trial"
                    break
            self._candidate_contexts[candidate_id] = context
            coverage_reason = "primitive coverage: awaiting confirmed physical execution"
            if self._guidance and candidate_id in self._guidance.preferred_actions:
                coverage_reason += "; VLM-preferred candidate"
            return index, coverage_reason
        maximum = max(item["final_score"] for item in scores)
        best = [item for item in scores if math.isclose(item["final_score"], maximum, abs_tol=1e-12)]
        tactical = [item for item in best if item["candidate_id"] == self._tactical_candidate_id]
        selected = tactical[0] if tactical else self.rng.choice(best)
        index = int(selected["index"])
        action_id = selected["candidate_id"]
        if action_id != self._avoid_candidate_once:
            self._avoid_candidate_once = None
        self._candidate_contexts[action_id] = context
        source_context = self._stat_context(context, action_id)
        if source_context != context:
            chain = self._context_chain(context)
            distance = chain.index(source_context) if source_context in chain else len(chain)
            self._knowledge_events.append({"event_id": uuid.uuid4().hex,
                "kind": "context_knowledge_reused", "candidate_id": action_id,
                "requested_context": context, "source_context": source_context,
                "similarity_confidence": max(.25, 1.0 - .12 * distance),
                "fallback_level": distance})
            del self._knowledge_events[:-128]
        detail = (f"objective={selected['objective_exploitation']:.3f},"
            f"exploration={selected['exploration_bonus'] + selected['exploration']:.3f},"
            f"control={selected['controllability']:.3f},"
            f"guidance={selected['strategic_preference']:.3f},"
            f"tactical={selected['tactical_preference']:.3f},"
            f"mechanics={selected['mechanics_preference']:.3f},"
            f"causal={selected['causal_effect_preference']:.3f},"
            f"rejection={selected['rejection_penalty']:.3f},"
            f"score={selected['final_score']:.3f}")
        why = selected["rationale"] + ("; " + detail)
        if force_explore:
            why = "stagnation recovery: " + why
        if selected["strategic_preference"] > 0:
            why += "; VLM-preferred"
        if selected["mechanics_preference"] > 0:
            why += "; mechanics experiment preference"
        if selected["tactical_preference"] > 0:
            why += "; tactical-VLM"
        if fallback:
            why += "; all candidates were penalized"
        if force_explore:
            why += "; bounded stagnation exploration"
        return index, why

    def _update_duration_level(self, action_id: str, reward: float, stagnated: bool,
                               context: str | None = None) -> None:
        level = self.duration_levels.get(action_id, 0)
        if stagnated or reward < 0.12:
            level = max(0, level - 1)
        elif reward >= 0.5:
            level = min(len(self.config.durations_s) - 1, level + 1)
        self.duration_levels[action_id] = level
        if context:
            key = (context, action_id)
            contextual = self.context_duration_levels.get(key, 0)
            if stagnated or reward < 0.12:
                contextual = max(0, contextual - 1)
            elif reward >= .5:
                contextual = min(len(self.config.durations_s) - 1, contextual + 1)
            self.context_duration_levels[key] = contextual

    def _duration_level(self, context: str, action_id: str) -> int:
        return next((self.context_duration_levels[(key, action_id)]
            for key in self._context_chain(context)
            if (key, action_id) in self.context_duration_levels),
            self.duration_levels.get(action_id, 0))

    @staticmethod
    def _context_value(value: Any) -> str:
        if value is None or value == "":
            return "unknown"
        normalized = re.sub(r"[^a-zA-Z0-9_-]+", "_", str(value).strip().casefold()).strip("_")
        return normalized[:32] or "unknown"

    @staticmethod
    def _indicator_context_level(indicator: Any) -> str:
        """Bucket typed indicator evidence using its declared range and unit."""
        if isinstance(indicator, dict):
            value = indicator.get("value")
            value_type = indicator.get("value_type")
            low, high = indicator.get("expected_min"), indicator.get("expected_max")
            unit = str(indicator.get("unit") or "").strip().casefold()
        else:
            value, value_type, low, high, unit = indicator, None, None, None, ""
        if value is None:
            return "unknown"
        if value_type == "boolean" or isinstance(value, bool):
            return "on" if bool(value) else "off"
        if isinstance(value, (int, float)) and math.isfinite(float(value)):
            if not (isinstance(low, (int, float)) and isinstance(high, (int, float)) and
                    math.isfinite(float(low)) and math.isfinite(float(high)) and float(high) > float(low)):
                if unit in {"%", "percent", "percentage"}:
                    low, high = 0.0, 100.0
                elif unit in {"fraction", "ratio", "normalized"}:
                    low, high = 0.0, 1.0
                else:
                    return "unknown_range"
            ratio = min(1.0, max(0.0, (float(value) - float(low)) / (float(high) - float(low))))
            return "low" if ratio < .34 else "mid" if ratio < .67 else "high"
        return AdaptiveExplorer._context_value(value)

    def _position_bucket(self, position: tuple[float, float] | None,
                         width: float, height: float) -> str:
        if not position:
            return "unknown"
        x, y = position
        col = min(3, max(0, int(4 * x / max(1.0, width))))
        row = min(2, max(0, int(3 * y / max(1.0, height))))
        return f"cell_{col}_{row}"

    @staticmethod
    def _movement_bucket(velocity: tuple[float, float] | None) -> str:
        if not velocity:
            return "unknown"
        x, y = velocity
        if abs(x) < 2 and abs(y) < 2:
            return "stationary"
        return ("right" if x > 2 else "left" if x < -2 else "stillx") + "_" + \
               ("down" if y > 2 else "up" if y < -2 else "stilly")

    @staticmethod
    def _role_bucket(entities: list[dict[str, Any]],
                     player: tuple[float, float] | None,
                     roles: set[str]) -> str:
        matches = [row for row in entities if str(row.get("semantic_role", "")).casefold() in roles]
        if not matches:
            return "unknown"
        if player is None:
            return AdaptiveExplorer._context_value(matches[0].get("entity_type", "unknown"))
        def rank(row: dict[str, Any]) -> tuple[float, str]:
            center = row.get("centroid", player)
            return (math.dist(player, center) if isinstance(center, (tuple, list)) else float("inf"),
                    str(row.get("entity_type", "unknown")))
        distance, entity_type = rank(min(matches, key=rank))
        center = min(matches, key=rank).get("centroid", player)
        dx, dy = center[0] - player[0], center[1] - player[1]
        direction = ("right" if dx > 30 else "left" if dx < -30 else "center") + "_" + \
                    ("down" if dy > 30 else "up" if dy < -30 else "level")
        distance_band = "near" if distance < 90 else "mid" if distance < 240 else "far"
        return f"{AdaptiveExplorer._context_value(entity_type)}_{direction}_{distance_band}"

    @staticmethod
    def _expected_effect(candidate: dict[str, Any]) -> str:
        key = str(candidate.get("_candidate_key", ""))
        if key.startswith("avoid:"):
            return "increase distance from the tracked threat"
        if key.startswith("approach:"):
            return "reduce distance to the tracked target"
        if key.startswith("click:"):
            return "interact with the tracked target or resource"
        if key.startswith("behavior:"):
            return key.removeprefix("behavior:").replace("_", " ")
        action = candidate.get("action")
        if action in {"lumine_chunk", "gamescaling_chunk"}:
            steps = [step for step in candidate.get("steps", ()) if isinstance(step, dict)]
            keys = list(dict.fromkeys(str(key) for step in steps
                for key in (step.get("keys", ()) or ())))
            buttons = list(dict.fromkeys(str(button) for step in steps
                for button in (step.get("buttons", ()) or ())))
            wheel = sum(int(step.get("wheel", 0) or 0) for step in steps)
            effects = [f"apply {key} control" for key in keys]
            effects.extend(f"activate with {button} mouse button" for button in buttons)
            if any(int(step.get("dx", 0) or 0) or int(step.get("dy", 0) or 0)
                   for step in steps):
                effects.append("move pointer along the ordered six-slice path")
            if wheel:
                effects.append(f"scroll {'up' if wheel > 0 else 'down'}")
            return "; ".join(effects) if effects else "wait without changing inputs"
        return {"press_key": f"produce the documented effect of {candidate.get('key', 'the key')}",
                "set_keys": "produce displacement or another documented control effect",
                "click": "activate the selected screen region"}.get(str(action), "advance the active objective")

    @staticmethod
    def _behavior_metadata(candidate: dict[str, Any]) -> dict[str, Any]:
        """Describe a candidate's intent and target without adding game rules."""
        key = str(candidate.get("_candidate_key", ""))
        if key.startswith("avoid:"):
            intent = "evade tracked threat"
        elif key.startswith("approach:"):
            intent = "approach tracked target"
        elif key.startswith("click:"):
            intent = "interact with tracked target"
        elif key.startswith("navigate:"):
            intent = f"navigate {key.removeprefix('navigate:')}"
        elif key.startswith("spatial-plan:"):
            intent = "follow spatial navigation plan"
        elif key.startswith("behavior:"):
            intent = key.removeprefix("behavior:").replace("_", " ")
        else:
            action = str(candidate.get("action", ""))
            intent = {"press_key": "test a discrete control",
                      "set_keys": "apply directional control",
                      "click": "activate a visual target"}.get(action, "advance objective")
        target = (candidate.get("_behavior_target_track_id") or
                  candidate.get("_entity_track_id") or candidate.get("_entity_type") or
                  candidate.get("_tactical_entity_id"))
        return {"behavior": intent,
                "behavior_type": candidate.get("_behavior_type"),
                "behavior_objective": candidate.get("_behavior_objective"),
                "target_id": str(target) if target else None,
                "expected_effect": (candidate.get("_behavior_expected_effect") or
                    AdaptiveExplorer._expected_effect(candidate))}

    def _end_active_trial(self, reason: str, replacement: str | None = None) -> None:
        if self._active_trial_candidate_id is None:
            self._trial_interruption_reason = None
            return
        ended = time.monotonic()
        execution_started = self._active_trial_execution_started_at_s
        duration = max(0.0, ended - execution_started) if execution_started else 0.0
        window_duration = max(0.0, ended - (self._active_trial_window_started_at_s or
            execution_started)) if (self._active_trial_window_started_at_s or execution_started) else 0.0
        normal_completion = reason in {"maximum_duration", "expected_effect_achieved"}
        self.last_trial_event = {"event": "completed" if normal_completion else "ended",
            "trial_id": self._active_trial_id,
            "event_id": uuid.uuid4().hex,
            "candidate_id": self._active_trial_candidate_id,
            "context_key": self._active_trial_context_key,
            "planned_duration_s": self._active_trial_max_duration_s,
            "actual_duration_s": duration,
            "last_evidence_window_duration_s": window_duration,
            "expected_effect": self._active_trial_expected_effect,
            "observed_effect": ("stagnation" if reason == "sustained_stagnation" else
                "threat" if reason == "emerging_threat" else reason),
            "termination_reason": reason,
            "completion_reason": reason if normal_completion else None,
            "interruption_reason": None if normal_completion else reason,
            "dispatch_confirmed": execution_started is not None,
            "replacement_candidate_id": replacement}
        self._knowledge_events.append({"kind": "trial_completed" if normal_completion else "trial_interrupted",
                                       **self.last_trial_event})
        self._release_before_next_action = True
        del self._knowledge_events[:-128]
        self._active_trial_action = None
        self._active_trial_candidate_id = None
        self._active_trial_remaining = 0
        self._active_trial_id = None
        self._active_trial_context_key = None
        self._active_trial_started_at_s = None
        self._active_trial_execution_started_at_s = None
        self._active_trial_window_trial_id = None
        self._active_trial_window_started_at_s = None
        self._active_trial_context_dimensions.clear()
        self._trial_interruption_reason = None

    def _meaningful_scene_transition(self, features: Any) -> bool:
        if features is None:
            return False
        digest = str(getattr(features, "perceptual_hash", ""))
        if features.scene_change:
            # A near-total high-contrast replacement (for example, a menu/game
            # transition) is strong enough to invalidate scene-bound work at once.
            # Smaller scene-change signals remain provisional until a second frame
            # confirms the replacement, filtering camera motion and animation.
            if (getattr(features, "changed_fraction", 0.0) >= .90 and
                    getattr(features, "difference", 0.0) >= .85):
                self._scene_candidate_hash = None
                self._scene_candidate_count = 0
                return True
            if self._scene_candidate_hash and self.assessor.extractor._hash_distance(
                    digest, self._scene_candidate_hash) <= .12:
                self._scene_candidate_count += 1
            else:
                self._scene_candidate_hash = digest
                self._scene_candidate_count = 1
        elif self._scene_candidate_hash:
            if self.assessor.extractor._hash_distance(digest, self._scene_candidate_hash) <= .12:
                self._scene_candidate_count += 1
            else:
                self._scene_candidate_hash = None
                self._scene_candidate_count = 0
        if self._scene_candidate_count >= 2:
            self._scene_candidate_hash = None
            self._scene_candidate_count = 0
            return True
        return False

    @staticmethod
    def _action_id(index: int, action: dict[str, Any]) -> str:
        candidate_key = str(action.get("_candidate_key") or "")
        if candidate_key.startswith("click:"):
            return f"action:semantic:{candidate_key}"
        if candidate_key.startswith(("approach:", "avoid:", "behavior:",
                                     "spatial-plan:", "navigate:", "tactical:")):
            return f"action:{candidate_key}"
        # Candidate identity describes the executable program, not just its
        # label. Keep native sequence order, per-slice duration, movement,
        # pointer, button and wheel parameters so physically different trials
        # cannot inherit one another's evidence by accident.
        canonical = json.dumps(action, sort_keys=True, separators=(",", ":"),
                               ensure_ascii=True, allow_nan=False)
        digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]
        return f"action:{digest}"

    def _semantic_action_id(self, action: dict[str, Any]) -> str:
        """Identify the observable control intent shared by equivalent native actions."""
        states: list[tuple[tuple[str, ...], tuple[str, ...]]] = []
        mouse_directions: list[tuple[int, int]] = []
        absolute_destinations: list[tuple[int, int]] = []
        wheel = 0
        kind = str(action.get("action") or "").casefold()
        observation = self._last_observation
        held = getattr(observation, "held_state", None) or {}
        pointer = held.get("pointer") if isinstance(held, dict) else None
        pointer_xy = (tuple(float(value) for value in pointer[:2])
                      if isinstance(pointer, (list, tuple)) and len(pointer) >= 2 else None)
        if kind in {"lumine_chunk", "gamescaling_chunk"}:
            for step in action.get("steps", ()) or ():
                if not isinstance(step, dict):
                    continue
                raw_keys = step.get("keys", ()) or ()
                raw_buttons = step.get("buttons", ()) or ()
                keys = [raw_keys] if isinstance(raw_keys, str) else list(raw_keys)
                buttons = [raw_buttons] if isinstance(raw_buttons, str) else list(raw_buttons)
                state = (tuple(sorted(normalize_key(str(key)) for key in keys)),
                         tuple(sorted(str(button).casefold() for button in buttons)))
                if not states or states[-1] != state:
                    states.append(state)
                dx, dy = int(step.get("dx", 0) or 0), int(step.get("dy", 0) or 0)
                if dx or dy:
                    mouse_directions.append(((dx > 0) - (dx < 0), (dy > 0) - (dy < 0)))
                    if isinstance(step.get("x"), (int, float)) and isinstance(
                            step.get("y"), (int, float)):
                        pointer_xy = (float(step["x"]), float(step["y"]))
                elif isinstance(step.get("x"), (int, float)) and isinstance(
                        step.get("y"), (int, float)):
                    destination = (float(step["x"]), float(step["y"]))
                    if pointer_xy is not None and destination != pointer_xy:
                        mx, my = destination[0] - pointer_xy[0], destination[1] - pointer_xy[1]
                        mouse_directions.append(((mx > 0) - (mx < 0), (my > 0) - (my < 0)))
                    elif pointer_xy is None:
                        absolute_destinations.append((round(destination[0] / 64),
                                                      round(destination[1] / 64)))
                    pointer_xy = destination
                wheel += int(step.get("wheel", 0) or 0)
        else:
            raw_keys = ([action.get("key")] if kind in {"press_key", "key_down"} else
                        action.get("keys", ()) or ())
            if isinstance(raw_keys, str):
                raw_keys = [raw_keys]
            raw_buttons = action.get("buttons", ()) or ()
            if kind in {"click", "click_hold", "drag", "right_click"}:
                raw_buttons = [action.get("button") or
                    ("right" if kind == "right_click" else "left")]
            elif isinstance(raw_buttons, str):
                raw_buttons = [raw_buttons]
            state = (tuple(sorted(normalize_key(str(key)) for key in raw_keys if key)),
                     tuple(sorted(str(button).casefold() for button in raw_buttons if button)))
            states.append(state)
            dx, dy = int(action.get("dx", 0) or 0), int(action.get("dy", 0) or 0)
            if dx or dy:
                mouse_directions.append(((dx > 0) - (dx < 0), (dy > 0) - (dy < 0)))
            elif kind in {"mouse_move", "move"}:
                x, y = action.get("x"), action.get("y")
                if isinstance(x, (int, float)) and isinstance(y, (int, float)):
                    if action.get("coordinate_space") == "normalized":
                        public_info = getattr(observation, "public_info", None) or {}
                        width, height = public_info.get("width", 1280), \
                            public_info.get("height", 720)
                        x, y = float(x) * float(width), float(y) * float(height)
                    destination = (float(x), float(y))
                    if pointer_xy is not None:
                        mx, my = destination[0] - pointer_xy[0], destination[1] - pointer_xy[1]
                        if mx or my:
                            mouse_directions.append(((mx > 0) - (mx < 0),
                                                     (my > 0) - (my < 0)))
                    else:
                        absolute_destinations.append((round(destination[0] / 64),
                                                      round(destination[1] / 64)))
            wheel = int(action.get("wheel", action.get("delta_y", action.get("dy_scroll", 0))) or 0)
            if kind == "scroll":
                wheel = int(action.get("delta_y", action.get("dy", 0)) or 0)
        if not states:
            states = [((), ())]
        semantic = {"states": states,
            "mouse_directions": mouse_directions,
            "absolute_destinations": absolute_destinations,
            "wheel_direction": (wheel > 0) - (wheel < 0)}
        if (states == [((), ())] and not mouse_directions and
                not absolute_destinations and wheel == 0):
            # Unknown/native test actions have no extracted control effect;
            # keep their distinct operation names from sharing one prior.
            semantic["unmodeled_action"] = kind
        encoded = json.dumps(semantic, sort_keys=True, separators=(",", ":"),
                             ensure_ascii=True)
        return "effect:" + hashlib.sha256(encoded.encode("utf-8")).hexdigest()[:16]

    def _context_chain(self, context: str) -> tuple[str, ...]:
        dimensions = dict(part.split("=", 1) for part in context.split("|")[1:]
                          if "=" in part) if context.startswith("ctx|") else {}
        if not dimensions:
            # Read historical context keys so existing episode statistics remain
            # usable by replayed traces and in-process upgrades.
            parts = context.split(":roles=", 1)
            base = parts[0]
            semantic = parts[1].split(",") if len(parts) > 1 and parts[1] else []
            values = [context]
            for count in range(len(semantic) - 1, 0, -1):
                values.append(base + ":roles=" + ",".join(semantic[:count]))
            values.append(base)
            pieces = base.split(":")
            while len(pieces) > 2:
                pieces.pop()
                values.append(":".join(pieces))
            values.append("initial")
            return tuple(dict.fromkeys(values))
        def make(keys: tuple[str, ...]) -> str:
            return "ctx|" + "|".join(f"{key}={dimensions[key]}" for key in keys)
        groups = (
            ("objective", "lifecycle", "target", "threat", "obstacle", "movement", "player", "strategy", "execution", "outcome", "health", "indicators", "mechanics", "controls"),
            ("objective", "lifecycle", "target", "threat", "strategy", "execution"),
            ("objective", "lifecycle", "target", "threat", "obstacle"),
            ("objective", "lifecycle"), ("objective",),
        )
        values = [context]
        for group in groups:
            keys = tuple(key for key in group if key in dimensions)
            if keys:
                values.append(make(keys))
        values.append("ctx|general=all")
        values.append("initial")
        return tuple(dict.fromkeys(values))

    def _stat_context(self, context: str, action_id: str) -> str:
        return next((key for key in self._context_chain(context)
                     if (key, action_id) in self.stats or
                     (key, action_id) in self.objective_reward_stats), context)

    def _context_confidence(self, context: str, source_context: str) -> float:
        chain = self._context_chain(context)
        try:
            distance = chain.index(source_context)
        except ValueError:
            return .25
        return (1.0, .85, .70, .55, .40, .25)[min(distance, 5)]

    def _trial_stat(self, context: str, action_id: str) -> list[float]:
        for key in self._context_chain(context):
            value = self.stats.get((key, action_id))
            if value is not None:
                confidence = self._context_confidence(context, key)
                return [float(value[0]) * confidence, float(value[1]) * confidence]
        return [0.0, 0.0]

    def _context_key(self, features: Any) -> str:
        ordered = ("objective", "lifecycle", "target", "threat", "obstacle", "movement", "player", "strategy",
                   "execution", "outcome", "health", "indicators", "mechanics", "controls")
        values = {key: self._context_value(self._context_dimensions.get(key, "unknown"))
                  for key in ordered}
        if self._semantic_context:
            values["roles"] = ",".join(sorted(self._semantic_context)[:6]) or "unknown"
        return "ctx|" + "|".join(f"{key}={values[key]}" for key in (*ordered, *(('roles',) if 'roles' in values else ())))

    async def interrupt(self, reason: str) -> None:
        self._pending = None

    async def close(self) -> None:
        self._pending = None
        self.assessor.close()
        await self._flush_memory_tasks()


__all__ = ["AdaptiveExplorer", "ExplorerConfig"]
