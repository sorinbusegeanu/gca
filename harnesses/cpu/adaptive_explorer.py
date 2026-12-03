"""Seeded UCB action exploration driven exclusively by public visual observations."""

from __future__ import annotations

import itertools
import hashlib
import json
import math
import re
import time
import uuid
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Callable

from harnesses.actions import ActionContract, ActionPlan, normalize_key
from harnesses.base import Decision, HarnessContext, HarnessObservation
from harnesses.runtime import AssessmentSignal, ControllerProposal, StrategicGuidance

from .visual import VisualPerformanceAssessor
from .tracking import SurvivalAssessor, VisualTrack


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

    def __init__(self, config: ExplorerConfig | None = None):
        self.config = config or ExplorerConfig()
        self.assessor = VisualPerformanceAssessor(stagnation_window=self.config.stagnation_window)
        self.action_contract = ActionContract(max_actions=1, duration_policy="optional")
        self.rng = __import__("random").Random(self.config.seed)
        self.candidates: list[dict[str, Any]] = []
        self.stats: dict[tuple[str, str], list[float]] = {}
        self.exploration_reward_sums: dict[tuple[str, str], float] = {}
        self.controllability_reward_sums: dict[tuple[str, str], float] = {}
        self.exploration_reward_counts: dict[tuple[str, str], int] = {}
        self.controllability_reward_counts: dict[tuple[str, str], int] = {}
        self._counted_trial_ids: set[str] = set()
        self.objective_reward_stats: dict[tuple[str, str], list[float]] = {}
        self._candidate_contexts: dict[str, str] = {}
        self.last_reward_updates: list[dict[str, Any]] = []
        self.duration_levels: dict[str, int] = {}
        self._pending: tuple[str, str, float] | None = None
        self._deferred_pending: dict[str, tuple[str, str, float]] = {}
        self._last_observation: HarnessObservation | None = None
        self._last_features = None
        self._last_signal: AssessmentSignal | None = None
        self.objective_categories: tuple[str, ...] = ()
        self._base_candidates: list[dict[str, Any]] = []
        self._semantic_context: tuple[str, ...] = ()
        self._allowed_keys: set[str] = set()
        self._continuous_keys: set[str] = set()
        self._allow_mouse = False
        self.survival_assessor = SurvivalAssessor()
        self.last_survival_signal = None
        self.public_brief = ""
        self.viewport = (1280, 720)
        self._decision_index = 0
        self.recovery_count = 0
        self._active_trial_action: int | None = None
        self._active_trial_candidate_id: str | None = None
        self._active_trial_remaining = 0
        self._active_trial_id: str | None = None
        self._active_trial_context_key: str | None = None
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
        self._tactical_candidate_id: str | None = None
        self._tactical_preference_weight: float = 0.0
        self._sequence_preferences: dict[str, float] = {}
        self._behavior_candidate_id: str | None = None
        self._behavior_state: dict[str, Any] = {}
        self._objective_reward_event_ids: set[str] = set()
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
        self.stats.clear()
        self.exploration_reward_sums.clear()
        self.controllability_reward_sums.clear()
        self.exploration_reward_counts.clear()
        self.controllability_reward_counts.clear()
        self._counted_trial_ids.clear()
        self.objective_reward_stats.clear()
        self._candidate_contexts.clear()
        self.duration_levels.clear()
        self._pending = None
        self._deferred_pending.clear()
        self._last_observation = None
        self._last_features = None
        self._last_signal = None
        self._decision_index = 0
        self.recovery_count = 0
        self._active_trial_action = None
        self._active_trial_candidate_id = None
        self._active_trial_remaining = 0
        self._active_trial_id = None
        self._active_trial_context_key = None
        self._guidance = None
        self._action_penalties.clear()
        self._mechanics_preferences.clear()
        self._tactical_candidate_id = None
        self._tactical_preference_weight = 0.0
        self._behavior_candidate_id = None
        self._behavior_state.clear()
        self._objective_reward_event_ids.clear()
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
        self.viewport = (int(getattr(definition, "width", 1280)),
                         int(getattr(definition, "height", 720)))
        self.objective_categories = self.parse_objectives(self.public_brief)
        self._allowed_keys = {normalize_key(key) for key in (getattr(controls, "allowed_keys", ()) or ())}
        self._continuous_keys = {normalize_key(key) for key, kind in
            (getattr(controls, "input_semantics", {}) or {}).items() if kind == "continuous"}
        self._allow_mouse = bool(getattr(controls, "allow_clicks", True))
        self._base_candidates = self.build_action_space(controls, " ".join((definition.game_rules, notes)),
                                                  max_actions=self.config.max_actions,
                                                  max_keys_per_action=self.config.max_keys_per_action)
        self.candidates = list(self._base_candidates)
        self.assessor.reset()

    def update_visual_candidates(self, entities: list[dict[str, Any]], *,
                                 player_position: tuple[float, float] | None = None,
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
                                 reusable_behavior: dict[str, Any] | None = None,
                                 screenshot_path: str | None = None,
                                 visual_frame: Any | None = None) -> None:
        """Refresh bounded action candidates from already recognized entities.

        Input positions are source-viewport pixels. Entity descriptions and
        recognition remain outside the learner; evaluator state is not accepted.
        """
        prioritized: list[tuple[int, float, dict[str, Any]]] = []
        roles = set()
        threat_tracks = []
        width, height = self.viewport
        for entity in entities:
            role = str(entity.get("semantic_role", "entity"))
            entity_type = str(entity.get("entity_type", role))
            track_id = str(entity.get("track_id", entity_type))
            center = entity.get("centroid")
            if not isinstance(center, (list, tuple)) or len(center) != 2:
                continue
            x, y = float(center[0]), float(center[1])
            confidence = float(entity.get("confidence", .5))
            missed = int(entity.get("missed_observations", 0))
            observed_at = float(entity.get("timestamp_s", timestamp_s or time.monotonic()))
            if (not (0 <= x < width and 0 <= y < height) or confidence < .35 or
                    missed > 0 or float(timestamp_s or observed_at) - observed_at > .6):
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
            if role in {"target", "resource", "interactable"} and self._allow_mouse:
                predicted_x, predicted_y = x, y
                velocity = entity.get("velocity", (0.0, 0.0))
                if len(velocity) == 2 and distance > 1:
                    lead_s = min(.6, distance / max(1.0, math.hypot(*velocity)))
                    predicted_x = min(width - 1, max(0.0, x + float(velocity[0]) * lead_s))
                    predicted_y = min(height - 1, max(0.0, y + float(velocity[1]) * lead_s))
                prioritized.append((rank, distance, {"_candidate_key": f"click:{stable}", "action": "click",
                    "x": predicted_x / width, "y": predicted_y / height, "coordinate_space": "normalized"}))
            if player_position is not None and role in {"target", "resource", "threat"}:
                dx, dy = x - player_position[0], y - player_position[1]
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
                        candidate = {"_candidate_key": f"{('avoid' if role == 'threat' else 'approach')}:{stable}",
                            "action": action, "keys": [key]} if continuous else {
                            "_candidate_key": f"approach:{stable}", "action": action, "key": key}
                        prioritized.append((rank, distance, candidate))
        if objective_region and player_position:
            x, y, width, height = objective_region
            target = (x + width / 2, y + height / 2)
            prioritized.append((0, 0.0, {"_candidate_key": "objective-region", "action": "click",
                "x": target[0], "y": target[1], "coordinate_space": "normalized"}))
            roles.add("objective-region")
        self._behavior_candidate_id = None
        if reusable_behavior and generate_candidates:
            from .behaviors import reusable_behavior_step
            behavior_identity = (reusable_behavior.get("behavior_type"),
                                 reusable_behavior.get("target_entity_type"),
                                 reusable_behavior.get("target_region"))
            if self._behavior_state.get("identity") != behavior_identity:
                self._behavior_state.clear()
                self._behavior_state["identity"] = behavior_identity
            key_aliases = {"up": ("ArrowUp", "w"), "down": ("ArrowDown", "s"),
                           "left": ("ArrowLeft", "a"), "right": ("ArrowRight", "d")}
            controls = {}
            for direction, aliases in key_aliases.items():
                configured = reusable_behavior.get("controls", {}).get(direction)
                key = configured if configured in self._allowed_keys else next(
                    (item for item in aliases if item in self._allowed_keys), None)
                if key:
                    controls[direction] = key
            params = dict(reusable_behavior.get("parameters", {}))
            if reusable_behavior.get("behavior_type") == "follow_path" and (screenshot_path or visual_frame is not None):
                from .perception import OBSERVATION_IMAGE_CACHE
                params["image"] = OBSERVATION_IMAGE_CACHE.load(
                    visual_frame if visual_frame is not None else screenshot_path)
            behavior_for_step = {**reusable_behavior, "parameters": params}
            action = reusable_behavior_step(behavior_for_step, entities=entities,
                player=player_position, controls=controls, allowed_keys=self._allowed_keys,
                allow_mouse=self._allow_mouse, viewport=self.viewport, state=self._behavior_state)
            if action is not None:
                target_identity = reusable_behavior.get("target_entity_type") or "region"
                behavior_key = f"behavior:{reusable_behavior['behavior_type']}:{target_identity}"
                action = {**action, "_candidate_key": behavior_key}
                prioritized.append((-1, 0.0, action))
        prioritized.sort(key=lambda item: (item[0], item[1], item[2]["_candidate_key"]))
        dynamic = [item[2] for item in prioritized[:max(0, min(max_dynamic, self.config.max_actions))]]
        if generate_candidates:
            self.candidates = [*self._base_candidates[:max(0, self.config.max_actions - len(dynamic))], *dynamic]
        else:
            self.candidates = list(self._base_candidates)
        behavior_action_id = next((self._action_id(index, action)
            for index, action in enumerate(self.candidates)
            if str(action.get("_candidate_key", "")).startswith("behavior:")), None)
        self._behavior_candidate_id = behavior_action_id
        self.last_survival_signal = self.survival_assessor.observe(
            episode_id=self._episode_id or "episode", timestamp_s=float(timestamp_s or time.monotonic()),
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
                if isinstance(value, (int, float)) and math.isfinite(float(value)):
                    label = "low" if value < .34 else "mid" if value < .67 else "high"
                elif isinstance(value, bool):
                    label = "on" if value else "off"
                else:
                    label = re.sub(r"[^a-zA-Z0-9_-]", "", str(value))[:12]
                state_features.append(f"indicator-{key[:16]}-{label}")
            self._semantic_context = tuple(sorted((*self._semantic_context, *state_features)))[:8]

    async def decide(
        self, observation: HarnessObservation,
        *, before_select: Callable[[AssessmentSignal, str], None] | None = None,
        select_action: bool = True,
    ) -> ControllerProposal:
        started = time.monotonic()
        self.last_reward_updates = []
        signal = await self.assessor.assess(self._last_observation, observation)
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
        if features and features.scene_change:
            self._scene_generation += 1
        self.scene_id = f"{observation.episode_id or self._episode_id or 'episode'}:{self._scene_generation}"
        if before_select is not None:
            before_select(signal, self.scene_id)
        if "scene_change" in signal.evidence and self._guidance and self._guidance.scene_dependent:
            self.set_guidance(None)
        if features and features.scene_change:
            self.stats.clear()
            self.exploration_reward_sums.clear()
            self.controllability_reward_sums.clear()
            self.exploration_reward_counts.clear()
            self.controllability_reward_counts.clear()
            self.objective_reward_stats.clear()
            self.duration_levels.clear()
            self._pending = None
            self._active_trial_action = None
            self._active_trial_candidate_id = None
            self._active_trial_remaining = 0
            self._active_trial_id = None
            self._active_trial_context_key = None
        has_outcome = outcome is not None and bool(outcome.input_events or outcome.execution_events)
        pending_items = [(None, self._pending), *self._deferred_pending.items()]
        for deferred_id, pending in pending_items:
            if pending is None or features is None or not (
                not self.config.require_verified_execution or has_outcome):
                continue
            action_id, context_key, before = pending
            # A proposal is not evidence that the browser received input. Learn only
            # when an executor record for this exact candidate/controller confirms a
            # dispatched input in the interval (or a persistent held input).
            matching = [event for event in (outcome.execution_events if outcome else ())
                        if event.get("candidate_id") == action_id
                        and (deferred_id is None or event.get("execution_id") == deferred_id)
                        and (deferred_id is not None or event.get("execution_id") not in self._deferred_pending)
                        and event.get("controller_id") in {self.controller_id,
                            "hybrid-cpu-explorer-async-vlm-v3"}
                        and event.get("state") in {"running", "completed"}
                        and not event.get("error")]
            execution_ids = {str(event.get("execution_id")) for event in matching}
            dispatched = bool(outcome and any(str(event.get("execution_id")) in execution_ids
                             for event in outcome.input_events))
            held = any(event.get("held_keys") or event.get("held_buttons")
                       for event in matching)
            if not self.config.require_verified_execution or ((dispatched or held) and matching):
            # Reward observable action-associated change relative to recent visual baseline.
                change = max(0.0, features.difference - before * 0.5)
                novelty = features.novelty
                controllability = min(1.0, change / 0.08)
                reward = (self.config.exploration_reward_weight * novelty +
                    self.config.controllability_reward_weight * controllability
                    if self.config.objective_reward_enabled else
                    0.55 * min(1.0, change / 0.25) + 0.25 * novelty + 0.20 * controllability)
                if signal.stagnated:
                    reward *= 0.25
                component_scale = 0.25 if signal.stagnated else 1.0
                trial_ids = {str(event.get("trial_id") or event.get("candidate_trial_id") or
                                 event.get("execution_id")) for event in matching}
                new_trials = trial_ids - self._counted_trial_ids
                self._counted_trial_ids.update(new_trials)
                for stat_context in self._context_chain(context_key):
                    values = self.stats.setdefault((stat_context, action_id), [0.0, 0.0])
                    values[0] += reward
                    values[1] += len(new_trials)
                    key = (stat_context, action_id)
                    self.exploration_reward_sums[key] = self.exploration_reward_sums.get(key, 0.0) + novelty * component_scale
                    self.controllability_reward_sums[key] = self.controllability_reward_sums.get(key, 0.0) + controllability * component_scale
                    self.exploration_reward_counts[key] = self.exploration_reward_counts.get(key, 0) + 1
                    self.controllability_reward_counts[key] = self.controllability_reward_counts.get(key, 0) + 1
                self.last_reward_updates.append({
                    "candidate_id": action_id, "context_key": context_key,
                    "reward": reward, "stagnated": bool(signal.stagnated),
                    "execution_verified": bool((dispatched or held) and matching),
                    "reward_scope": "internal visual novelty and controllability; not evaluator score",
                })
                self._update_duration_level(action_id, reward, bool(signal.stagnated))
                if deferred_id is not None:
                    self._deferred_pending.pop(deferred_id, None)
        # Never carry an unverified reward forward to an unrelated subsequent action.
        if has_outcome or not self.config.require_verified_execution:
            self._pending = None
        context_key = self._context_key(features)
        if features and features.scene_change:
            context_key = f"{context_key}:scene-change"
        recovering = bool(signal.stagnated)
        if recovering:
            self.recovery_count += 1
            self._active_trial_action = None
            self._active_trial_candidate_id = None
            self._active_trial_remaining = 0
        if not select_action:
            # Preserve visual assessment, scene detection and verified outcome
            # attribution while another exclusive controller owns action selection.
            self._last_observation = observation
            self._last_features = features
            self._last_signal = signal
            self._decision_index += 1
            return ControllerProposal(
                controller_id=self.controller_id,
                decision=Decision(plan=ActionPlan.empty(), note="assessment only; another controller owns input"),
                episode_id=observation.episode_id, observation_id=observation.observation_id,
                source_observation_monotonic_s=observation.captured_at_monotonic_s,
                created_at_monotonic_s=max(time.monotonic(), started),
                valid_until_monotonic_s=max(time.monotonic(), started) + 1.0,
                max_observation_age_s=1.0,
            )
        return self._select_from_assessment(
            observation, signal, features, context_key, recovering, started,
            count_decision=True)

    def apply_objective_reward(self, *, event_id: str, candidate_id: str | None,
                               context_key: str | None, reward: float,
                               confidence: float, source_observation_id: str,
                               measurement_confidence: float | None = None,
                               indicator_confidence: float | None = None,
                               objective_relevance: float | None = None,
                               attribution_confidence: float | None = None,
                               trial_ids: tuple[str, ...] = (),
                               physical_dispatch_ids: tuple[str, ...] = ()) -> bool:
        """Add objective evidence independently of actual UCB action trials."""
        dimensions = (
            self.config.min_measurement_confidence if measurement_confidence is None else measurement_confidence,
            self.config.min_indicator_confidence if indicator_confidence is None else indicator_confidence,
            self.config.min_objective_relevance if objective_relevance is None else objective_relevance,
            self.config.min_attribution_confidence if attribution_confidence is None else attribution_confidence,
        )
        minimums = (self.config.min_measurement_confidence, self.config.min_indicator_confidence,
                    self.config.min_objective_relevance, self.config.min_attribution_confidence)
        if (not self.config.objective_reward_enabled or not candidate_id or not context_key or
                not trial_ids or not physical_dispatch_ids or
                any(not math.isfinite(value) or value < minimum
                    for value, minimum in zip(dimensions, minimums)) or
                not math.isfinite(reward) or reward == 0 or
                event_id in self._objective_reward_event_ids):
            return False
        # The candidate may have disappeared after dispatch; provenance, not the
        # current candidate list, determines whether delayed evidence is eligible.
        context = context_key
        weight = math.prod(max(0.0, min(1.0, value)) for value in dimensions)
        for stat_context in self._context_chain(context):
            key = (stat_context, candidate_id)
            values = self.objective_reward_stats.setdefault(key, [0.0, 0.0, 0.0])
            values[0] += weight * max(-1.0, min(1.0, reward))
            values[1] += weight
            values[2] += 1.0
        self._objective_reward_event_ids.add(event_id)
        if len(self._objective_reward_event_ids) > 4096:
            self._objective_reward_event_ids = set(list(self._objective_reward_event_ids)[-2048:])
        record = {"event_id": event_id, "candidate_id": candidate_id,
            "context_key": context, "reward": reward,
            "weighted_component": self.config.objective_reward_weight * weight * reward,
            "confidence": confidence, "source_observation_id": source_observation_id,
            "measurement_confidence": dimensions[0], "indicator_confidence": dimensions[1],
            "objective_relevance": dimensions[2], "attribution_confidence": dimensions[3],
            "applied_once": True}
        self.objective_reward_updates.append(record)
        self.last_reward_updates.append({**record, "reward_scope": "objective progress from attributed physical execution"})
        return True

    def context_for_candidate(self, candidate_id: str | None) -> str | None:
        return self._candidate_contexts.get(candidate_id or "")

    def select_from_assessment(self, observation: HarnessObservation) -> ControllerProposal:
        """Select CPU fallback using the already-computed current visual assessment."""
        if self._last_signal is None:
            raise RuntimeError("no assessed observation is available for CPU fallback")
        features = self._last_features
        context_key = self._context_key(features)
        if features and features.scene_change:
            context_key = f"{context_key}:scene-change"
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
        if active_index is not None and self._active_trial_remaining > 0 and not recovering:
            action_index = active_index
            self._active_trial_action = active_index
            self._active_trial_remaining -= 1
            rationale = "continuing the current closed-loop action trial"
            self.last_guidance_effect = {"action_selection_changed": False,
                                         "trial_duration_changed": False}
        else:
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
            action_index, rationale = self._select(context_key, force_explore=recovering)
            guided_rng_after = self.rng.getstate()
            guidance_active = self._guidance is not None
            baseline_index = action_index
            if guidance_active:
                candidate_contexts_before = dict(self._candidate_contexts)
                self._guidance = None
                self.rng.setstate(guided_rng_state)
                baseline_index, _ = self._select(context_key, force_explore=recovering)
                self._guidance = guided_value
                self._candidate_contexts = candidate_contexts_before
                # Restored below from the saved object; this assignment keeps the
                # counterfactual from consuming the live controller's randomness.
                self.rng.setstate(guided_rng_after)
            self._active_trial_action = action_index
            self._active_trial_candidate_id = self._action_id(action_index, self.candidates[action_index])
            self._active_trial_id = uuid.uuid4().hex
            self._active_trial_context_key = context_key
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
            duration_index = self.duration_levels.get(
                self._action_id(action_index, self.candidates[action_index]), 0
            )
            self.last_trial_horizon_s = self.config.durations_s[duration_index]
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
            self.last_guidance_effect = {
                "candidate_scores_modified": bool(guidance_active and any(
                    self._action_id(index, candidate) in
                    (set(guided_value.preferred_actions) | set(guided_value.ineffective_actions))
                    for index, candidate in enumerate(self.candidates))),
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
        action = dict(self.candidates[action_index])
        action.pop("_candidate_key", None)
        if action.get("action") in {"click", "click_hold", "mouse_move"}:
            action["coordinate_space"] = "pixels"
            action["x"] = float(action["x"]) * self.viewport[0]
            action["y"] = float(action["y"]) * self.viewport[1]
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
        )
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
            self._active_trial_action = None
            self._active_trial_candidate_id = None
            self._active_trial_remaining = 0
            self._active_trial_id = None
            self._active_trial_context_key = None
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
                self._active_trial_action = None
                self._active_trial_candidate_id = None
                self._active_trial_remaining = 0
                self._active_trial_id = None
                self._active_trial_context_key = None

    def set_mechanics_preferences(self, preferences: dict[str, float]) -> None:
        self._mechanics_preferences = {str(key): min(.5, max(0.0, float(value)))
            for key, value in preferences.items()
            if math.isfinite(float(value)) and float(value) > 0}

    def set_tactical_recommendation(self, candidate_id: str | None,
                                    weight: float = .35) -> None:
        """Expose one fresh tactical candidate as a bounded selector preference."""
        self._tactical_candidate_id = str(candidate_id) if candidate_id else None
        self._tactical_preference_weight = min(.5, max(0.0, float(weight))) if candidate_id else 0.0

    def set_sequence_preferences(self, preferences: dict[str, float]) -> None:
        self._sequence_preferences = {str(key): max(-.35, min(.35, float(value)))
            for key, value in preferences.items()
            if math.isfinite(float(value)) and float(value) != 0}

    def action_candidates(self) -> tuple[dict[str, Any], ...]:
        return tuple({"id": self._action_id(index, action), "action": {
                         key: value for key, value in action.items() if key != "_candidate_key"}}
                     for index, action in enumerate(self.candidates))

    def defer_pending_outcome(self, execution_id: str, candidate_id: str) -> None:
        """Retain a dispatched candidate whose effects postdate the captured frame."""
        if self._pending is not None and self._pending[0] == candidate_id:
            self._deferred_pending.setdefault(execution_id, self._pending)
            self._pending = None

    def discard_pending_outcome(self) -> None:
        """Do not learn from the CPU proposal when arbitration executed another action."""
        self._pending = None

    def _select(self, context: str, *, force_explore: bool) -> tuple[int, str]:
        counts = [self._trial_stat(context, self._action_id(index, action))[1]
                  for index, action in enumerate(self.candidates)]
        survival = self.last_survival_signal
        if survival is not None and (survival.health_loss or survival.threat_closing):
            threats = [(index, action) for index, action in enumerate(self.candidates)
                if str(action.get("_candidate_key", "")).startswith("avoid:") and
                self._action_penalties.get(self._action_id(index, action), 0.0) < .75]
            if threats:
                index, action = threats[0]
                candidate_id = self._action_id(index, action)
                self._candidate_contexts[candidate_id] = context
                return index, "survival response: fresh threat or health deterioration"
        if self._behavior_candidate_id:
            for index, action in enumerate(self.candidates):
                candidate_id = self._action_id(index, action)
                if candidate_id == self._behavior_candidate_id and self._action_penalties.get(candidate_id, 0) < .75:
                    self._candidate_contexts[candidate_id] = context
                    return index, "active reusable behavior"
        mechanics_choices = [(self._mechanics_preferences.get(
            self._action_id(index, action), 0.0), index)
            for index, action in enumerate(self.candidates)
            if self._action_penalties.get(self._action_id(index, action), 0.0) < .75 and
            not (self._guidance and self._action_id(index, action) in self._guidance.ineffective_actions)]
        mechanics_choices = [(weight, index) for weight, index in mechanics_choices if weight > 0]
        if mechanics_choices and not force_explore:
            weight, index = max(mechanics_choices)
            candidate_id = self._action_id(index, self.candidates[index])
            self._candidate_contexts[candidate_id] = context
            return index, f"bounded mechanics experiment preference={weight:.3f}"
        if force_explore:
            eligible = [index for index in range(len(self.candidates))
                        if self._action_penalties.get(
                            self._action_id(index, self.candidates[index]), 0.0) < 0.75]
            if eligible:
                unseen = [index for index in eligible if counts[index] == 0]
                eligible = unseen or eligible
            else:
                # If every alternative is temporarily rejected, select the least
                # penalized candidate so the explorer remains live.
                minimum_penalty = min((self._action_penalties.get(
                    self._action_id(index, self.candidates[index]), 0.0)
                    for index in range(len(self.candidates))), default=0.0)
                eligible = [index for index in range(len(self.candidates))
                            if self._action_penalties.get(
                                self._action_id(index, self.candidates[index]), 0.0) == minimum_penalty]
            if self._guidance:
                preferred = [index for index in eligible
                             if self._action_id(index, self.candidates[index])
                             in self._guidance.preferred_actions]
                if preferred:
                    eligible = preferred
            mechanics_eligible = [(self._mechanics_preferences.get(
                self._action_id(index, self.candidates[index]), 0.0), index)
                for index in eligible]
            mechanics_eligible = [(weight, index) for weight, index in mechanics_eligible if weight > 0]
            if mechanics_eligible:
                weight, index = max(mechanics_eligible)
                candidate_id = self._action_id(index, self.candidates[index])
                self._candidate_contexts[candidate_id] = context
                return index, f"stagnation recovery with mechanics preference={weight:.3f}"
            tactical = next((index for index in eligible if
                self._action_id(index, self.candidates[index]) == self._tactical_candidate_id), None)
            if tactical is not None:
                candidate_id = self._action_id(tactical, self.candidates[tactical])
                self._candidate_contexts[candidate_id] = context
                return tactical, "stagnation recovery with fresh tactical recommendation"
            index = self.rng.choice(eligible)
            self._candidate_contexts[self._action_id(index, self.candidates[index])] = context
            return index, "stagnation recovery: sampled an alternative action"
        total = max(1.0, sum(counts))
        scores = []
        for index, action in enumerate(self.candidates):
            action_id = self._action_id(index, action)
            reward, count = self._trial_stat(context, action_id)
            stat_context = self._stat_context(context, action_id)
            key = (stat_context, action_id)
            if self.config.objective_reward_enabled and count > 0:
                objective_context = next((ctx for ctx in self._context_chain(context)
                    if (ctx, action_id) in self.objective_reward_stats), stat_context)
                explore_context = next((ctx for ctx in self._context_chain(context)
                    if (ctx, action_id) in self.exploration_reward_counts), stat_context)
                control_context = next((ctx for ctx in self._context_chain(context)
                    if (ctx, action_id) in self.controllability_reward_counts), stat_context)
                objective_key, explore_key, control_key = (
                    (objective_context, action_id), (explore_context, action_id),
                    (control_context, action_id))
                objective_sum, objective_weight, _ = self.objective_reward_stats.get(objective_key, [0.0, 0.0, 0.0])
                objective_mean = objective_sum / objective_weight if objective_weight > 0 else 0.0
                explore_count = self.exploration_reward_counts.get(explore_key, 0)
                control_count = self.controllability_reward_counts.get(control_key, 0)
                components = []
                if objective_weight > 0:
                    components.append((self.config.objective_reward_weight, objective_mean))
                if explore_count:
                    components.append((self.config.exploration_reward_weight,
                        self.exploration_reward_sums.get(explore_key, 0.0) / explore_count))
                if control_count:
                    components.append((self.config.controllability_reward_weight,
                        self.controllability_reward_sums.get(control_key, 0.0) / control_count))
                available_weight = sum(weight for weight, _ in components)
                exploitation = (sum(weight * value for weight, value in components) / available_weight
                                if available_weight else reward / count)
            else:
                exploitation = reward / count if count > 0 else 0.0
            score = (
                1.0 + self.config.exploration_c * math.sqrt(math.log(total + 1.0))
                if count == 0 and self._guidance else
                max(.25, 1.0 + self._sequence_preferences.get(action_id, 0.0))
                if count == 0 and self._sequence_preferences else
                math.inf if count == 0 else
                exploitation + self.config.exploration_c * math.sqrt(math.log(total + 1.0) / count)
            )
            if self._guidance:
                if action_id in self._guidance.preferred_actions:
                    score += 0.5
                if action_id in self._guidance.ineffective_actions:
                    score -= 0.5
            mechanics_preference = self._mechanics_preferences.get(action_id, 0.0)
            # An explicit active mechanics experiment must be able to select an
            # untried candidate; ordinary UCB assigns all untried actions +inf.
            if mechanics_preference > 0 and count == 0:
                score = 1_000_000.0 + mechanics_preference
            else:
                score += mechanics_preference
            score += self._sequence_preferences.get(action_id, 0.0)
            if action_id == self._tactical_candidate_id:
                score += self._tactical_preference_weight
            score -= self._action_penalties.get(action_id, 0.0)
            scores.append(score)
        maximum = max(scores)
        best = [index for index, score in enumerate(scores) if score == maximum]
        tactical_best = [index for index in best if
            self._action_id(index, self.candidates[index]) == self._tactical_candidate_id]
        index = tactical_best[0] if tactical_best else self.rng.choice(best)
        self._candidate_contexts[self._action_id(index, self.candidates[index])] = context
        rationale = "exploration" if math.isinf(maximum) else f"UCB={maximum:.4f} ({'explore' if counts[index] < math.sqrt(total) else 'exploit'})"
        if self._guidance and self._action_id(index, self.candidates[index]) in self._guidance.preferred_actions:
            rationale += "; VLM-preferred"
        if self._action_id(index, self.candidates[index]) == self._tactical_candidate_id:
            rationale += "; tactical-VLM"
        if self._action_id(index, self.candidates[index]) in self._mechanics_preferences:
            rationale += "; confirmed-mechanics"
        return index, rationale

    def _update_duration_level(self, action_id: str, reward: float, stagnated: bool) -> None:
        level = self.duration_levels.get(action_id, 0)
        if stagnated or reward < 0.12:
            level = max(0, level - 1)
        elif reward >= 0.5:
            level = min(len(self.config.durations_s) - 1, level + 1)
        self.duration_levels[action_id] = level

    @staticmethod
    def _action_id(index: int, action: dict[str, Any]) -> str:
        if action.get("_candidate_key"):
            return f"action:semantic:{action['_candidate_key']}"
        canonical = json.dumps({key: value for key, value in action.items()
                                if key not in {"coordinate_space", "_candidate_key"}}, sort_keys=True, separators=(",", ":"),
                                ensure_ascii=True)
        digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]
        return f"action:{digest}"

    def _context_chain(self, context: str) -> tuple[str, ...]:
        parts = context.split(":roles=", 1)
        base = parts[0]
        semantic = parts[1].split(",") if len(parts) > 1 and parts[1] else []
        values = [context]
        for count in range(len(semantic)-1, 0, -1):
            values.append(base + ":roles=" + ",".join(semantic[:count]))
        values.append(base)
        pieces = base.split(":")
        while len(pieces) > 2:
            pieces.pop()
            values.append(":".join(pieces))
        if "initial" not in values:
            values.append("initial")
        return tuple(dict.fromkeys(values))

    def _stat_context(self, context: str, action_id: str) -> str:
        return next((key for key in self._context_chain(context)
                     if (key, action_id) in self.stats or
                     (key, action_id) in self.objective_reward_stats), context)

    def _trial_stat(self, context: str, action_id: str) -> list[float]:
        for key in self._context_chain(context):
            value = self.stats.get((key, action_id))
            if value is not None:
                return value
        return [0.0, 0.0]

    def _context_key(self, features: Any) -> str:
        if features is None:
            base = "initial"
        else:
            motion = "moving" if features.difference > 0.03 else "quiet"
            novelty = "novel" if features.novelty > 0.2 else "familiar"
            motion_x = float(getattr(features, "motion_x", 0.0))
            motion_y = float(getattr(features, "motion_y", 0.0))
            horizontal = "right" if motion_x > 0 else "left" if motion_x < 0 else "stillx"
            vertical = "down" if motion_y > 0 else "up" if motion_y < 0 else "stilly"
            base = f"{motion}:{novelty}:{horizontal}:{vertical}"
        if self._semantic_context:
            return base + ":roles=" + ",".join(self._semantic_context)
        return base

    async def interrupt(self, reason: str) -> None:
        self._pending = None

    async def close(self) -> None:
        self._pending = None
        self.assessor.close()


__all__ = ["AdaptiveExplorer", "ExplorerConfig"]
