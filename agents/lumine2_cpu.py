"""CPU lifecycle and recovery assistance for the standalone Lumine 2 policy."""

from __future__ import annotations

import asyncio
import io
import time
import re
import math
import hashlib
import uuid
from types import SimpleNamespace
from typing import Any, Mapping

from PIL import Image

from harnesses.base import Decision
from harnesses.cpu import AdaptiveExplorer, ExplorerConfig
from harnesses.cpu.tracking import AutonomousObjectTracker
from harnesses.cpu.spatial_controller import SpatialController
from harnesses.lifecycle import VisualLifecycleManager
from harnesses.cpu.spatial import (ResourceLedger, SpatialUpdateWorker, SpatialWorldModel,
                                   RouteProgressTracker,
                                   merge_current_semantic_entities,
                                   capability_evidence as spatial_capability_evidence)
from harnesses.actions import normalize_key

from agents.lumine2 import Lumine2Policy, make_lumine2_policy


_RECOVERY_INEFFECTIVE_ACTION_LIMIT = 3
_RECOVERY_INACTIVITY_LIMIT_S = 10.0
_SUPPORTED_CPU_ACTIONS = frozenset({
    "press_key", "press_keys", "set_keys", "click", "click_hold", "drag",
    "mouse_move", "scroll", "wait",
})
_GAMEPLAY_CONTROL_VERBS = frozenset({
    "move", "dig", "build", "attack", "fire", "shoot", "jump", "steer",
    "turn", "boost", "select", "confirm", "use", "interact", "navigate",
    "collect", "gather", "open", "activate", "avoid",
})
_LUMINE_ASYNC_PROPOSAL_MAX_AGE_S = 1.5
_SPATIAL_RESULT_MAX_AGE_S = .6


def _sign(value) -> int:
    try:
        number = float(value or 0)
        return 1 if number > 0 else -1 if number < 0 else 0
    except (TypeError, ValueError):
        return 0


class Lumine2CPUPolicy:
    """Keep Lumine as gameplay policy and delegate evidenced recovery to CPU."""

    controller_id = "lumine2-cpu"

    def __init__(self, *, lumine: Lumine2Policy, explorer: AdaptiveExplorer,
                 lifecycle: VisualLifecycleManager, standalone: bool = False):
        self.controller_id = "lumine2" if standalone else "lumine2-cpu"
        self.cpu_lifecycle_enabled = True
        self._standalone_mode = bool(standalone)
        self.lumine = lumine
        self.explorer = explorer
        self.lifecycle = lifecycle
        self._metrics: dict[str, Any] = {
            "cpu_visual_assessments": 0, "cpu_recovery_takeovers": 0,
            "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0,
            "cpu_inactivity_recoveries": 0,
            "owner_transitions": [],
        }
        self._owner = "cpu-lifecycle"
        self._active_game = None
        self._lifecycle_keys: set[str] = set()
        self._allow_mouse = False
        self._recovery_started_s: float | None = None
        self._recovery_cooldown_until_s = 0.0
        self._cached_observation_id: str | None = None
        self._cached_proposal = None
        self._cached_candidate = None
        self._cached_candidate_observation_id = None
        self._cached_candidate_lifecycle_state = None
        self._ineffective_action_signature: tuple | None = None
        self._ineffective_action_count = 0
        self._unproductive_since_s: float | None = None
        self._intentional_wait_observation_id: str | None = None
        self._visual_target_tracker = AutonomousObjectTracker(max_objects=24)
        self._visual_tracker_episode_id: str | None = None
        self._visual_track_quality: dict[str, dict[str, Any]] = {}
        self.spatial_world_model = SpatialWorldModel(
            minimum_identity_observations=3, camera_static_masking=True,
            reconstruct_visual_grid=True, smooth_motion=True)
        self.spatial_worker = SpatialUpdateWorker(self.spatial_world_model)
        self.resource_ledger = ResourceLedger()
        self.route_progress = RouteProgressTracker()
        self._spatial_input_history: list[dict[str, Any]] = []
        self.spatial_controller = SpatialController(self.explorer, self.route_progress)
        self.spatial_controller.input_history = self._spatial_input_history
        self._spatial_direction_effects = self.spatial_controller.direction_effects
        self._spatial_timing_effects = self.spatial_controller.timing_effects
        self._spatial_context_direction_effects = self.spatial_controller.context_direction_effects
        self._spatial_context_timing_effects = self.spatial_controller.context_timing_effects
        self._spatial_consumed_measurements = self.spatial_controller.consumed_measurements
        self._spatial_generation = 0
        self._spatial_result = None
        self._spatial_context_key: tuple[str | None, str | None] | None = None
        self._spatial_last_snapshot = None
        self._spatial_lifecycle_state: str | None = None
        self._allowed_keys: set[str] = set()
        self._lifecycle_keys: set[str] = set()
        self._allow_mouse = False
        self._trace_writer = None
        self._lumine_task: asyncio.Task | None = None
        self._lumine_task_meta: dict[str, Any] | None = None
        self._latest_observation = None
        self._decision_in_progress = False
        self._lumine_last_submitted_observation_id: str | None = None
        self._cached_lumine_proposals: list[tuple[Any, dict[str, Any]]] = []
        self._gameplay_attempt_counter = 0
        self._gameplay_attempt_id: str | None = None
        self._gameplay_attempt_episode_id: str | None = None
        self._decision_lifecycle: dict[str, Any] = {"state": "unknown"}
        self._last_selected_source = "cpu"
        self._last_selected_action = None
        self._last_arbitration_outcomes: list[dict[str, Any]] = []
        self._last_harvested_lumine_outcomes: list[dict[str, Any]] = []
        self._pending_lumine_outcomes: list[dict[str, Any]] = []

    @property
    def metrics(self) -> dict[str, Any]:
        return {**dict(getattr(self.lumine, "metrics", {}) or {}), **self._metrics}

    @property
    def cpu_owner_active(self) -> bool:
        return self._owner.startswith("cpu")

    @property
    def trace_writer(self):
        return self._trace_writer

    @trace_writer.setter
    def trace_writer(self, writer):
        self._trace_writer = writer
        self.lumine.trace_writer = writer

    @property
    def last_trace(self):
        return {**dict(getattr(self.lumine, "last_trace", {}) or {}),
                "lumine_cpu_owner": self._owner,
                "lifecycle": dict(self._decision_lifecycle),
                "execution_lifecycle_owner": self._owner,
                "selected_execution_mode": ("lumine2" if self._last_selected_source == "lumine2"
                    else "cpu"),
                "selected_candidate_id": getattr(self, "_last_selected_candidate_id", None),
                "arbitration_outcomes": [dict(row) for row in self._last_arbitration_outcomes],
                **({"selected_action": self._last_selected_action}
                   if self._last_selected_action is not None else {})}

    @property
    def agent_id(self) -> str:
        return self.controller_id

    async def activate(self, context) -> None:
        await self.lumine.activate(context)
        await self.explorer.activate(context)
        self.lifecycle.reset()
        controls = context.game.player.controls
        self._lifecycle_keys = set(getattr(controls, "lifecycle_keys", ()) or ())
        self._allowed_keys = set(getattr(controls, "allowed_keys", ()) or ())
        self._allow_mouse = bool(getattr(controls, "allow_clicks", True))
        self._active_game = getattr(context, "game", None)
        self._owner = "cpu-lifecycle"
        self._recovery_started_s = None
        self._recovery_cooldown_until_s = 0.0
        self._cached_observation_id = None
        self._cached_proposal = None
        self._cached_candidate = None
        self._cached_candidate_observation_id = None
        self._cached_candidate_lifecycle_state = None
        self._ineffective_action_signature = None
        self._ineffective_action_count = 0
        self._unproductive_since_s = None
        self._visual_target_tracker.reset(episode_id=None)
        self._visual_tracker_episode_id = None
        self._visual_track_quality.clear()
        self.spatial_worker.reset(episode_id=None)
        self.resource_ledger.reset()
        self.route_progress.reset()
        self.spatial_controller.reset()
        self._spatial_generation = 0
        self._spatial_result = None
        self._spatial_context_key = None
        self._spatial_last_snapshot = None
        self._spatial_lifecycle_state = None
        self._spatial_direction_effects.clear()
        self._spatial_timing_effects.clear()
        self._spatial_context_direction_effects.clear()
        self._spatial_context_timing_effects.clear()
        self._spatial_consumed_measurements.clear()
        self._lumine_task = None
        self._lumine_task_meta = None
        self._latest_observation = None
        self._decision_in_progress = False
        self._lumine_last_submitted_observation_id = None
        self._cached_lumine_proposals.clear()
        self._pending_lumine_outcomes.clear()
        self._gameplay_attempt_counter = 0
        self._gameplay_attempt_id = None
        self._gameplay_attempt_episode_id = None
        self._decision_lifecycle = {"state": "unknown"}
        self._last_selected_source = "cpu"
        self._last_selected_action = None
        self._last_arbitration_outcomes = []
        self._last_selected_candidate_id = None

    async def finish_episode(self) -> None:
        # Drain an in-flight request before resetting Lumine's server context.
        # Cancelling asyncio.to_thread leaves the HTTP request running and can
        # race the reset against server-side execution-history reconciliation.
        if self._lumine_task is not None:
            await asyncio.gather(self._lumine_task, return_exceptions=True)
            if self._latest_observation is not None:
                self._harvest_lumine_request(self._latest_observation, now=time.monotonic())
            self._lumine_task = None
            self._lumine_task_meta = None
        for outcome in self._pending_lumine_outcomes:
            self._record_arbitration(self._latest_observation, outcome)
        self._pending_lumine_outcomes.clear()
        await self.lumine.finish_episode()
        finish = getattr(self.explorer, "finish_episode", None)
        if callable(finish):
            await finish()
        self.lifecycle.reset()
        self.spatial_worker.reset(episode_id=None)
        self.resource_ledger.reset()
        self.route_progress.reset()
        self.spatial_controller.reset()
        self._spatial_generation = 0
        self._spatial_result = None
        self._spatial_context_key = None
        self._spatial_last_snapshot = None
        self._spatial_lifecycle_state = None
        self._spatial_direction_effects.clear()
        self._spatial_timing_effects.clear()
        self._spatial_context_direction_effects.clear()
        self._spatial_context_timing_effects.clear()
        self._spatial_consumed_measurements.clear()
        self._cached_observation_id = None
        self._cached_proposal = None
        self._cached_candidate = None
        self._cached_candidate_observation_id = None
        self._cached_candidate_lifecycle_state = None
        self._recovery_started_s = None
        self._ineffective_action_signature = None
        self._ineffective_action_count = 0
        self._unproductive_since_s = None
        self._visual_target_tracker.reset(episode_id=None)
        self._visual_tracker_episode_id = None
        self._visual_track_quality.clear()
        self._lumine_last_submitted_observation_id = None
        self._cached_lumine_proposals.clear()
        self._pending_lumine_outcomes.clear()
        self._gameplay_attempt_counter = 0
        self._gameplay_attempt_id = None
        self._gameplay_attempt_episode_id = None
        self._decision_lifecycle = {"state": "unknown"}
        self._last_selected_source = "cpu"
        self._last_selected_action = None
        self._last_arbitration_outcomes = []
        self._last_selected_candidate_id = None

    async def close(self) -> None:
        if self._lumine_task is not None:
            await asyncio.gather(self._lumine_task, return_exceptions=True)
            self._lumine_task = None
            self._lumine_task_meta = None
        await self.lumine.close()
        await asyncio.to_thread(self.spatial_worker.close)
        close = getattr(self.explorer, "close", None)
        if callable(close):
            await close()

    def _emit(self, kind: str, payload: dict[str, Any], observation) -> None:
        writer = self.trace_writer
        if writer is not None:
            observation_id = getattr(observation, "observation_id", None)
            writer.emit(kind, payload,
                elapsed_s=getattr(observation, "t", None),
                correlations={"observation_id": observation_id} if observation_id else {},
                critical=kind in {"lumine_cpu.owner_transition", "lumine_cpu.recovery"})

    def _set_owner(self, owner: str, observation, reason: str) -> bool:
        previous = self._owner
        if previous == owner:
            return False
        self._owner = owner
        transition = {"from": previous, "to": owner, "reason": reason,
                      "observation_id": getattr(observation, "observation_id", None)}
        self.metrics["owner_transitions"].append(transition)
        del self.metrics["owner_transitions"][:-64]
        self._emit("lumine_cpu.owner_transition", transition, observation)
        return True

    @staticmethod
    def _proposal(controller_id: str, actions: list[dict[str, Any]], note: str,
                  *, release_inputs: bool = False, source=None):
        return SimpleNamespace(
            controller_id=controller_id,
            decision=Decision(plan=SimpleNamespace(actions=actions), note=note),
            release_inputs=release_inputs,
            candidate_id=getattr(source, "candidate_id", None),
            candidate_trial_id=getattr(source, "candidate_trial_id", None),
            candidate_context_key=getattr(source, "candidate_context_key", None),
        )

    @staticmethod
    def _controller_matches(event: dict[str, Any], family: str | None) -> bool:
        controller = str(event.get("controller_id") or "")
        if family == "lumine":
            return controller == "lumine2"
        if family == "cpu":
            return controller.startswith("lumine2-cpu") or controller.startswith("cpu")
        return controller == "lumine2" or controller.startswith("lumine2-cpu") or controller.startswith("cpu")

    def _confirmed_input_events(self, observation, signal=None, *, controller_family=None):
        outcome = getattr(observation, "action_outcome", None)
        events = tuple(getattr(outcome, "input_events", ()) or ())
        measured_at = getattr(signal, "measured_at_monotonic_s", None)
        episode_id = getattr(observation, "episode_id", None)
        scene_id = getattr(observation, "scene_id", None)
        confirmed = []
        for event in events:
            if not isinstance(event, dict) or not self._controller_matches(event, controller_family):
                continue
            if event.get("source_episode_id") not in (None, episode_id):
                continue
            if event.get("source_scene_id") not in (None, scene_id):
                continue
            dispatch_at = next((event.get(key) for key in (
                "input_dispatch_monotonic_s", "dispatch_monotonic_s",
                "dispatched_at_monotonic_s")
                if isinstance(event.get(key), (int, float))), None)
            if (dispatch_at is not None and isinstance(measured_at, (int, float)) and
                    float(dispatch_at) > float(measured_at)):
                continue
            confirmed.append(event)
        return confirmed

    def _update_gameplay_attempt(self, lifecycle_state: str, episode_id) -> str | None:
        """Advance an attempt ID at each positively observed active-play entry."""
        if lifecycle_state == "active":
            if (self._gameplay_attempt_id is None or
                    self._gameplay_attempt_episode_id != episode_id or
                    self._spatial_lifecycle_state != "active"):
                self._gameplay_attempt_counter += 1
                self._gameplay_attempt_episode_id = episode_id
                self._gameplay_attempt_id = f"{episode_id}:{self._gameplay_attempt_counter}"
        elif self._lumine_task_meta is not None:
            self._lumine_task_meta["invalidated"] = True
            self._lumine_task_meta["invalidation_reason"] = "lifecycle_transition"
        return self._gameplay_attempt_id

    def _objective_progress(self, observation, *, controller_family=None) -> bool:
        """Accept only fresh, positive objective evidence tied to this dispatched action."""
        events = self._confirmed_input_events(observation, controller_family=controller_family)
        if not events:
            return False
        observation_id = getattr(observation, "observation_id", None)
        for update in getattr(self.explorer, "last_reward_updates", ()) or ():
            if (not isinstance(update, dict) or
                    update.get("reward_scope") != "objective progress from attributed physical execution" or
                    update.get("source_observation_id") != observation_id):
                continue
            try:
                if math.isfinite(float(update.get("reward", 0))) and float(update["reward"]) > 0:
                    return True
            except (TypeError, ValueError):
                continue
        return False

    def _visual_progress(self, signal, observation=None, *, controller_family=None) -> bool:
        """Count objective or explicitly attributed action effects, never raw animation."""
        if signal is None or observation is None or not getattr(signal, "new_evidence", False):
            return False
        events = self._confirmed_input_events(observation, signal,
                                               controller_family=controller_family)
        if not events:
            return False
        if self._objective_progress(observation, controller_family=controller_family):
            return True
        for event in getattr(getattr(observation, "action_outcome", None),
                             "execution_events", ()) or ():
            if not isinstance(event, dict) or not event.get("actual_input"):
                continue
            if not self._controller_matches(event, controller_family):
                continue
            source_ids = {item.get("source_observation_id") or item.get("pre_action_observation_id")
                          for item in events}
            if event.get("pre_action_observation_id") not in (None, *source_ids):
                continue
            effect = event.get("effect_assessment", event.get("action_effect"))
            if effect in {"positive", "changed", "objective_progress"}:
                return True
            if event.get("objective_progress") is True:
                return True
        # Difference and changed-pixel thresholds detect animation as readily
        # as gameplay. Without an attributed outcome they are not progress.
        return False

    @staticmethod
    def _semantic_action_signature(actions, observation=None) -> tuple | None:
        """Capture reusable control intent while tolerating small geometry changes."""
        def key_set(action):
            kind = str(action.get("action") or "").casefold()
            if kind == "press_key":
                raw = (action.get("key"),)
            else:
                raw = action.get("keys", ())
                raw = (raw,) if isinstance(raw, str) else tuple(raw or ())
            normalized = []
            for key in raw:
                try:
                    normalized.append(normalize_key(str(key)).casefold())
                except (TypeError, ValueError):
                    normalized.append(str(key).casefold())
            return tuple(sorted(set(item for item in normalized if item)))

        public = getattr(observation, "public_info", {}) or {}
        width, height = max(1, int(public.get("width", 1280))), max(1, int(public.get("height", 720)))
        def target(action, xkey="x", ykey="y"):
            identity = (action.get("_entity_track_id") or action.get("_entity_tactical_id") or
                        action.get("target_id") or action.get("_entity_semantic_role"))
            if identity is not None:
                return ("entity", str(identity).casefold())
            x, y = action.get(xkey), action.get(ykey)
            try:
                if action.get("coordinate_space") == "normalized":
                    x, y = float(x) * width, float(y) * height
                return ("grid", int(float(x) / width * 8), int(float(y) / height * 8))
            except (TypeError, ValueError):
                return None
        intents = []
        for action in actions or ():
            if not isinstance(action, dict):
                continue
            kind = str(action.get("action") or "").casefold()
            if kind in {"wait", "noop", "skip", ""}:
                continue
            if kind in {"press_key", "press_keys", "set_keys", "key_down", "hold_keys"}:
                keys = key_set(action)
                if keys:
                    intents.append(("keys", keys))
            elif kind in {"click", "click_hold", "right_click", "drag"}:
                button = str(action.get("button") or
                              ("right" if kind == "right_click" else "left")).casefold()
                intent = "drag" if kind in {"drag", "click_hold"} else "click"
                intents.append(("pointer", intent, button, target(action)))
            elif kind in {"mouse_move", "move"}:
                intents.append(("mouse_move", _sign(action.get("dx", 0)), _sign(action.get("dy", 0))))
            elif kind in {"scroll", "wheel"}:
                intents.append(("scroll", _sign(action.get("dy", action.get("wheel", 0)))))
            elif kind == "lumine_chunk":
                step_intents = []
                for step in action.get("steps", ()):
                    if not isinstance(step, dict):
                        continue
                    keys = key_set({"action": "set_keys", "keys": step.get("keys", ())})
                    buttons = tuple(sorted(str(button).casefold() for button in
                                           step.get("buttons", ()) if button))
                    dx, dy = _sign(step.get("dx", 0)), _sign(step.get("dy", 0))
                    wheel = _sign(step.get("wheel", 0))
                    if keys or buttons or dx or dy or wheel:
                        step_intents.append((keys, buttons,
                            dx, dy, wheel))
                if step_intents:
                    intents.append(("slices", tuple(step_intents)))
                pointer_target = target(action, "x", "y")
                if pointer_target:
                    intents.append(("target", pointer_target))
        return tuple(intents) if intents else None

    def _repeated_ineffective_lumine_action(self, observation, signal,
                                            *, meaningful_progress=False) -> bool:
        outcome = getattr(observation, "action_outcome", None)
        events = self._confirmed_input_events(observation, signal, controller_family="lumine")
        signature = self._semantic_action_signature(getattr(outcome, "actions", ()) or (), observation)
        if self._intentional_lumine_wait(observation):
            self._ineffective_action_signature = None
            self._ineffective_action_count = 0
            return False
        if meaningful_progress:
            self._ineffective_action_signature = None
            self._ineffective_action_count = 0
            return False
        if not (events and signature and signal is not None and
                getattr(signal, "new_evidence", False)):
            if not signature:
                self._ineffective_action_signature = None
                self._ineffective_action_count = 0
            return False
        if signature == self._ineffective_action_signature:
            self._ineffective_action_count += 1
        else:
            self._ineffective_action_signature = signature
            self._ineffective_action_count = 1
        return self._ineffective_action_count >= _RECOVERY_INEFFECTIVE_ACTION_LIMIT

    @staticmethod
    def _has_current_visual_evidence(observation) -> bool:
        frame = getattr(observation, "visual_frame", None)
        if frame is not None:
            frame_episode = getattr(frame, "episode_id", None)
            if frame_episode not in (None, getattr(observation, "episode_id", None)):
                return False
            return True
        return bool(getattr(observation, "image_bytes", None) or
                    getattr(observation, "screenshot_path", None))

    @staticmethod
    def _control_clauses(public: dict[str, Any]) -> tuple[str, ...]:
        text = "\n".join((str(public.get("controls") or ""),
                          str(public.get("description") or ""))).casefold()
        return tuple(clause.strip() for clause in re.split(r"[.;\n]+", text) if clause.strip())

    def _key_control_relevant(self, key: str, clauses: tuple[str, ...]) -> bool:
        try:
            canonical = normalize_key(key)
        except (TypeError, ValueError):
            return False
        allowed = {normalize_key(item) for item in self._allowed_keys
                   if isinstance(item, str)}
        if allowed and canonical not in allowed:
            return False
        if normalize_key(canonical) in {normalize_key(item) for item in self._lifecycle_keys}:
            return False
        aliases = {
            "ArrowLeft": ("arrowleft", "arrow left", "left"),
            "ArrowRight": ("arrowright", "arrow right", "right"),
            "ArrowUp": ("arrowup", "arrow up", "up"),
            "ArrowDown": ("arrowdown", "arrow down", "down"),
            "Space": ("space", "spacebar"),
            "Enter": ("enter", "return"),
        }
        names = aliases.get(canonical, (canonical.casefold(),))
        if len(canonical) == 1 and canonical.casefold() in "wasd":
            names = (*names, "wasd")
        for clause in clauses:
            has_key = any(re.search(rf"\b{re.escape(name)}\b", clause) for name in names)
            if has_key and any(re.search(rf"\b{verb}\w*\b", clause)
                               for verb in _GAMEPLAY_CONTROL_VERBS):
                return True
            # Many public instructions specify a control family ("use the
            # arrow keys to move") instead of enumerating each direction.
            # Each allowed arrow remains grounded by that family-level clause.
            if (canonical in {"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"} and
                    re.search(r"\barrow\s+keys?\b", clause) and
                    any(re.search(rf"\b{verb}\w*\b", clause)
                        for verb in _GAMEPLAY_CONTROL_VERBS)):
                return True
        return False

    def _has_current_visual_target(self, action: dict[str, Any], observation) -> bool:
        def matches(target):
            if not isinstance(target, dict) or target.get("visible") is not True:
                return False
            if target.get("observation_id") != getattr(observation, "observation_id", None):
                return False
            try:
                x, y = float(action.get("x")), float(action.get("y"))
                tx, ty = float(target.get("x")), float(target.get("y"))
                radius = float(target.get("radius", target.get("size", 24)) or 24)
                if action.get("coordinate_space") == "normalized":
                    public = getattr(observation, "public_info", {}) or {}
                    x *= float(public.get("width", 1280)); y *= float(public.get("height", 720))
                return math.hypot(x - tx, y - ty) <= max(12.0, radius)
            except (TypeError, ValueError):
                return False
        track_id = action.get("_entity_track_id") or action.get("_tactical_entity_id")
        targets = (getattr(observation, "visual_results", {}) or {}).get("targets", ())
        if not track_id:
            return any(not (target.get("track_id") or target.get("entity_id") or
                            target.get("_entity_track_id")) and matches(target)
                       for target in targets if isinstance(target, dict))
        if any(isinstance(target, dict) and
                str(target.get("track_id") or target.get("entity_id") or
                    target.get("_entity_track_id") or "") == str(track_id) and
                target.get("source") == "cpu_visual_motion" and
                target.get("episode_id") == getattr(observation, "episode_id", None) and
                matches(target) for target in targets):
            return True
        diagnostics = getattr(self.explorer, "last_visual_candidate_diagnostics", {}) or {}
        if (diagnostics.get("episode_id") != getattr(observation, "episode_id", None) or
                diagnostics.get("source_observation_id") != getattr(observation, "observation_id", None) or
                str(track_id) not in {str(value) for value in diagnostics.get("accepted_track_ids", ())}):
            return False
        candidate_found = any(isinstance(candidate, dict) and str(candidate.get("_entity_track_id") or
                   candidate.get("_tactical_entity_id") or "") == str(track_id)
                   for candidate in getattr(self.explorer, "candidates", ()) or ())
        target_found = any(str(target.get("track_id") or target.get("entity_id") or
                               target.get("_entity_track_id") or "") == str(track_id) and matches(target)
                           for target in targets if isinstance(target, dict))
        return candidate_found and target_found

    def _candidate_grounded(self, action: dict[str, Any], observation) -> bool:
        """Validate native controls and their current gameplay target before takeover."""
        if (not isinstance(action, dict) or not self._has_current_visual_evidence(observation) or
                str(action.get("action") or "").casefold() not in _SUPPORTED_CPU_ACTIONS):
            return False
        public = getattr(observation, "public_info", None) or {}
        clauses = self._control_clauses(public)
        controls = " ".join(clauses)
        kind = str(action.get("action", "")).casefold()
        if kind == "wait":
            return False
        if kind in {"click", "click_hold", "drag", "right_click"}:
            if not self._allow_mouse:
                return False
            button = str(action.get("button", "left")).casefold()
            button_terms = ("right-click", "right click", "right mouse") if button == "right" else (
                "click", "left mouse", "left-click", "left click")
            has_mechanic = any(term in controls for term in button_terms)
            if not has_mechanic or not self._has_current_visual_target(action, observation):
                return False
            coordinate_fields = (("x1", "y1", "x2", "y2") if kind == "drag" else ("x", "y"))
            if not all(isinstance(action.get(name), (int, float)) and
                       math.isfinite(float(action[name])) for name in coordinate_fields):
                return False
            width = int(public.get("width") or getattr(self._active_game, "width", 1280))
            height = int(public.get("height") or getattr(self._active_game, "height", 720))
            if action.get("coordinate_space") == "normalized":
                if any(not 0 <= float(action[name]) <= 1 for name in coordinate_fields):
                    return False
            elif any(not 0 <= float(action[name]) < bound for name, bound in
                     zip(coordinate_fields, (width, height) * (len(coordinate_fields) // 2))):
                return False
            role = str(action.get("_entity_semantic_role") or "").casefold()
            relevant_terms = ("interact", "dig", "build", "collect", "gather", "select",
                              "open", "use", "activate", "attack", "fire", "shoot")
            if role and role not in {"target", "resource", "objective", "interactable", "threat"}:
                return False
            return any(term in controls for term in relevant_terms)
        if kind in {"press_key", "set_keys", "press_keys"}:
            raw = (action.get("key"),) if kind == "press_key" else action.get("keys", ())
            keys = (raw,) if isinstance(raw, str) else tuple(raw or ())
            if not keys or len(keys) > 2:
                return False
            if not all(self._key_control_relevant(str(key), clauses) for key in keys):
                return False
            track_id = action.get("_entity_track_id")
            if track_id and not self._has_current_visual_target(action, observation):
                return False
            return True
        if kind in {"mouse_move", "scroll"}:
            return False
        return False

    def _highest_ranked_grounded_candidate(self, observation, selected):
        """Choose the first grounded item in the explorer's ranked pool."""
        candidates = list(getattr(self.explorer, "candidates", ()) or ())
        ranked = list(getattr(self.explorer, "last_selection_scores", ()) or ())
        if not candidates or not ranked:
            actions = list(getattr(getattr(getattr(selected, "decision", None),
                "plan", None), "actions", ()) or ())
            return selected if actions and all(self._candidate_grounded(a, observation)
                                               for a in actions) else None
        # `select_from_assessment` applies primitive physical-coverage rotation
        # and trial bookkeeping. Preserve its chosen candidate and metadata
        # whenever that choice is eligible and grounded; re-sorting by score
        # here would repeatedly choose the same lexical tie and erase the trial
        # ID needed to confirm dispatch and learn its effect.
        selected_id = str(getattr(selected, "candidate_id", "") or "")
        selected_row = next((row for row in ranked if isinstance(row, dict) and
                             str(row.get("candidate_id", "")) == selected_id), None)
        selected_actions = list(getattr(getattr(getattr(selected, "decision", None),
            "plan", None), "actions", ()) or ())
        selected_action = next((item for index, item in enumerate(candidates)
            if callable(getattr(self.explorer, "_action_id", None)) and
            str(self.explorer._action_id(index, item)) == selected_id), None)
        if (selected_row is not None and selected_row.get("eligible", True) and
                isinstance(selected_action, dict) and selected_actions and
                all(self._candidate_grounded(action, observation) for action in selected_actions)):
            return selected
        grounded_rows = []
        for row in ranked:
            if not isinstance(row, dict):
                continue
            candidate_id = str(row.get("candidate_id", ""))
            action_id = getattr(self.explorer, "_action_id", None)
            candidate = next((item for index, item in enumerate(candidates)
                if callable(action_id) and str(action_id(index, item)) == candidate_id), None)
            try:
                collision_risk = float(row.get("predicted_collision_penalty", 0.0) or 0.0)
            except (TypeError, ValueError, OverflowError):
                collision_risk = float("inf")
            if (not isinstance(candidate, dict) or not self._candidate_grounded(candidate, observation) or
                    not math.isfinite(collision_risk) or collision_risk >= float(getattr(
                        self.explorer, "collision_risk_threshold", .45))):
                continue
            grounded_rows.append((row, candidate_id, candidate))
        eligible_rows = [item for item in grounded_rows if item[0].get("eligible", True)]
        if not eligible_rows and grounded_rows:
            # V8.1b's exploration fallback chooses among the least rejected
            # alternatives so temporary score penalties cannot stop gameplay.
            minimum_penalty = min(float(item[0].get("rejection_penalty", 0.0) or 0.0)
                                  for item in grounded_rows)
            eligible_rows = [item for item in grounded_rows if math.isclose(
                float(item[0].get("rejection_penalty", 0.0) or 0.0), minimum_penalty)]
            eligible_rows.sort(key=lambda item: float(item[0].get("final_score", 0.0) or 0.0),
                               reverse=True)
        for row, candidate_id, candidate in eligible_rows:
            source_decision = getattr(selected, "decision", None)
            decision = Decision(
                plan=SimpleNamespace(actions=[dict(candidate)]),
                note=("V8.1b grounded exploration fallback" if not row.get("eligible", True)
                    else getattr(source_decision, "note", "CPU grounded candidate")),
                usage=getattr(source_decision, "usage", None),
                provider_metadata=getattr(source_decision, "provider_metadata", None),
                inference_latency_s=getattr(source_decision, "inference_latency_s", None),
            )
            same_candidate = candidate_id == getattr(selected, "candidate_id", None)
            return SimpleNamespace(
                controller_id=getattr(selected, "controller_id", "cpu-adaptive-explorer-v2"),
                decision=decision,
                episode_id=getattr(selected, "episode_id", getattr(observation, "episode_id", None)),
                observation_id=getattr(selected, "observation_id", getattr(observation, "observation_id", None)),
                source_observation_monotonic_s=getattr(selected, "source_observation_monotonic_s", None),
                created_at_monotonic_s=getattr(selected, "created_at_monotonic_s", 0.0),
                valid_until_monotonic_s=getattr(selected, "valid_until_monotonic_s", float("inf")),
                priority=getattr(selected, "priority", 0),
                max_observation_age_s=getattr(selected, "max_observation_age_s", 1.0),
                candidate_id=candidate_id,
                candidate_eligible=bool(row.get("eligible", True)),
                candidate_rejection_penalty=float(row.get("rejection_penalty", 0.0) or 0.0),
                candidate_trial_id=(getattr(selected, "candidate_trial_id", None) if same_candidate else None),
                candidate_context_key=(getattr(selected, "candidate_context_key", None) if same_candidate else None),
                candidate_scene_id=getattr(selected, "candidate_scene_id", None),
                release_inputs=(getattr(selected, "release_inputs", False) if same_candidate else False),
            )
        return None

    def _refresh_exploration_candidates(self, observation, *,
                                        select_after_refresh: bool = True,
                                        refresh_pool: bool = True):
        """Rebuild and reassess candidates from the current spatial snapshot."""
        self._spatial_result_is_fresh(observation)
        update = getattr(self.explorer, "update_visual_candidates", None)
        select = getattr(self.explorer, "select_from_assessment", None)
        if (refresh_pool and not callable(update)) or (
                select_after_refresh and not callable(select)):
            return None
        result = self._spatial_result
        snapshot = getattr(result, "snapshot", None)
        captured = getattr(observation, "captured_at_monotonic_s", None)
        captured = (float(captured) if isinstance(captured, (int, float)) and
                    math.isfinite(float(captured)) else time.monotonic())
        entities: list[dict[str, Any]] = []
        player_position = player_velocity = None
        spatial_control = False
        if snapshot is not None:
            age = captured - float(getattr(snapshot, "timestamp_s", captured))
            player_id = getattr(snapshot, "player_track_id", None)
            player_entity = (getattr(snapshot, "entities", {}) or {}).get(player_id)
            player_quality = self._visual_track_quality.get(str(player_id), {})
            player_age = captured - float(getattr(player_entity, "source_timestamp_s", captured)) \
                if player_entity is not None else float("inf")
            player_source_matches = (player_entity is not None and
                getattr(player_entity, "source_observation_id", None) ==
                    getattr(snapshot, "observation_id", None))
            if (getattr(snapshot, "episode_id", None) == getattr(observation, "episode_id", None)
                    and getattr(snapshot, "scene_id", None) == getattr(observation, "scene_id", None)
                    and -.001 <= age <= _SPATIAL_RESULT_MAX_AGE_S):
                for entity in (getattr(snapshot, "entities", {}) or {}).values():
                    position = getattr(entity, "viewport_position", None)
                    if position is None:
                        continue
                    quality = self._visual_track_quality.get(str(entity.track_id), {})
                    quality_matches = (quality.get("episode_id") == getattr(observation,
                        "episode_id", None) and quality.get("scene_id") == getattr(
                        observation, "scene_id", None))
                    entities.append({
                        "track_id": str(getattr(entity, "track_id", "")),
                        "semantic_role": str(getattr(entity, "semantic_role", "unknown")),
                        "centroid": position,
                        "velocity": getattr(entity, "velocity", None),
                        "confidence": getattr(entity, "confidence", 0.0),
                        "captured_at_monotonic_s": getattr(entity,
                            "source_timestamp_s", getattr(snapshot, "timestamp_s", captured)),
                        "timestamp_s": getattr(entity, "source_timestamp_s",
                            getattr(snapshot, "timestamp_s", captured)),
                        "source_observation_id": getattr(entity, "source_observation_id", None),
                        "episode_id": getattr(snapshot, "episode_id", None),
                        "scene_id": getattr(snapshot, "scene_id", None),
                        "tracking_confidence": (quality.get("tracking_confidence")
                            if quality_matches else getattr(entity, "confidence", 0.0)),
                        "tracking_freshness_s": (quality.get("tracking_freshness_s")
                            if quality_matches else getattr(entity, "freshness_s", age)),
                        "freshness_s": (quality.get("tracking_freshness_s")
                            if quality_matches else getattr(entity, "freshness_s", age)),
                        "missed_observations": (quality.get("missed_observations", 0)
                            if quality_matches else getattr(entity, "missed_observations", 0)),
                    })
                player = next((row for row in entities if row["track_id"] == str(player_id)), None)
                if (player is not None and player_source_matches and
                        getattr(snapshot, "observation_id", None) ==
                            getattr(player_entity, "source_observation_id", None) and
                        float(getattr(snapshot, "player_identity_confidence", 0.0) or 0.0) >= .6 and
                        float(getattr(player_entity, "confidence", 0.0) or 0.0) >= .5 and
                        math.isfinite(player_age) and 0 <= player_age <= _SPATIAL_RESULT_MAX_AGE_S and
                        float(player_quality.get("tracking_freshness_s", player_age)) <=
                            _SPATIAL_RESULT_MAX_AGE_S):
                    player_position = tuple(player["centroid"])
                    player_velocity = player.get("velocity")
                    spatial_control = True
        public = getattr(observation, "public_info", {}) or {}
        controls = self._control_clauses(public)
        if refresh_pool:
            update(entities, player_position=player_position, player_velocity=player_velocity,
                lifecycle_state="active", timestamp_s=captured, generate_candidates=True,
                semantic_learning=True, gameplay_context={"controls": controls,
                    "scene_id": getattr(observation, "scene_id", None)},
                scene_id=getattr(observation, "scene_id", None),
                episode_id=getattr(observation, "episode_id", None),
                screenshot_path=getattr(observation, "screenshot_path", None),
                visual_frame=getattr(observation, "visual_frame", None),
                navigation_direction=getattr(result, "navigation", {}).get("direction")
                    if isinstance(getattr(result, "navigation", None), dict) else None,
                spatial_control=spatial_control)
        if not select_after_refresh:
            self._emit("lumine_cpu.exploration_pool_refresh", {
                "observation_id": getattr(observation, "observation_id", None),
                "entity_count": len(entities),
                "candidate_count": len(getattr(self.explorer, "candidates", ()) or ()),
                "selected_candidate_id": None,
                "grounded": False,
                "selection_deferred": True,
            }, observation)
            return None
        selected = select(observation)
        grounded = self._highest_ranked_grounded_candidate(observation, selected)
        self._emit("lumine_cpu.exploration_pool_refresh", {
            "observation_id": getattr(observation, "observation_id", None),
            "entity_count": len(entities),
            "candidate_count": len(getattr(self.explorer, "candidates", ()) or ()),
            "selected_candidate_id": getattr(grounded, "candidate_id", None),
            "grounded": grounded is not None,
        }, observation)
        return grounded

    def _invalidate_spatial_result(self, reason: str, observation=None) -> None:
        result = self._spatial_result
        if result is not None:
            snapshot = getattr(result, "snapshot", None)
            self._emit("spatial.navigation_invalidated", {
                "reason":reason,
                "source_observation_id":getattr(snapshot, "observation_id", None),
                "source_episode_id":getattr(snapshot, "episode_id", None),
                "source_scene_id":getattr(snapshot, "scene_id", None)}, observation)
        self._spatial_result = None
        self._spatial_last_snapshot = None
        self.spatial_controller.reset()
        self.route_progress.reset()

    def _spatial_result_is_fresh(self, observation) -> bool:
        result = self._spatial_result
        snapshot = getattr(result, "snapshot", None) if result is not None else None
        if snapshot is None:
            return False
        episode_id = getattr(observation, "episode_id", None)
        scene_id = getattr(observation, "scene_id", None)
        context_key = (str(episode_id) if episode_id is not None else None,
            str(scene_id) if scene_id is not None else None)
        captured = getattr(observation, "captured_at_monotonic_s", None)
        now = (float(captured) if isinstance(captured, (int, float)) and
            not isinstance(captured, bool) and math.isfinite(float(captured)) else time.monotonic())
        source_timestamp = getattr(snapshot, "timestamp_s", float("nan"))
        age = now - float(source_timestamp) if isinstance(source_timestamp, (int, float)) else float("nan")
        prior_context = self._spatial_context_key
        if prior_context is not None and context_key != prior_context:
            self._invalidate_spatial_result("episode_or_scene_changed", observation)
            self._spatial_context_key = context_key
            return False
        self._spatial_context_key = context_key
        source_observation_id = getattr(snapshot, "observation_id", None)
        valid_source = isinstance(source_observation_id, str) and bool(source_observation_id)
        if (getattr(snapshot, "episode_id", None) != episode_id or
                getattr(snapshot, "scene_id", None) != scene_id or not valid_source or
                not math.isfinite(age) or age < -.001 or age > _SPATIAL_RESULT_MAX_AGE_S):
            self._invalidate_spatial_result("stale_or_context_changed", observation)
            return False
        return True

    def _lumine_proposal_grounded(self, proposal, observation) -> bool:
        """Revalidate delayed native Lumine slices against current controls/targets."""
        self._spatial_result_is_fresh(observation)
        plan = getattr(getattr(proposal, "decision", None), "plan", None)
        actions = list(getattr(plan, "actions", ()) or ())
        if len(actions) != 1 or not isinstance(actions[0], dict):
            return False
        chunk = actions[0]
        steps = chunk.get("steps")
        if (chunk.get("action") != "lumine_chunk" or not isinstance(steps, list) or
                len(steps) != 6):
            return False
        public = getattr(observation, "public_info", {}) or {}
        clauses = self._control_clauses(public)
        controls = " ".join(clauses)
        width, height = int(public.get("width") or 1280), int(public.get("height") or 720)
        targets = (getattr(observation, "visual_results", {}) or {}).get("targets", ())

        def target_matches(target, x, y) -> bool:
            if (not isinstance(target, dict) or target.get("visible") is not True or
                    target.get("observation_id") != getattr(observation, "observation_id", None) or
                    target.get("episode_id") not in (None, getattr(observation, "episode_id", None))):
                return False
            try:
                tx, ty = float(target["x"]), float(target["y"])
                radius = max(12.0, float(target.get("radius", target.get("size", 24)) or 24))
                if math.hypot(x - tx, y - ty) > radius:
                    return False
                spatial_snapshot = getattr(self._spatial_result, "snapshot", None)
                current_capture = getattr(observation, "captured_at_monotonic_s", None)
                track_id = str(target.get("track_id") or target.get("entity_id") or "")
                if spatial_snapshot is not None and track_id and isinstance(
                        current_capture, (int, float)):
                    spatial_age = float(current_capture) - float(getattr(
                        spatial_snapshot, "timestamp_s", current_capture))
                    if (getattr(spatial_snapshot, "episode_id", None) ==
                            getattr(observation, "episode_id", None) and
                            getattr(spatial_snapshot, "scene_id", None) ==
                            getattr(observation, "scene_id", None) and
                            -.001 <= spatial_age <= .6):
                        spatial_entity = next((entity for entity in
                            (getattr(spatial_snapshot, "entities", {}) or {}).values()
                            if str(getattr(entity, "track_id", "")) == track_id), None)
                        position = getattr(spatial_entity, "viewport_position", None)
                        if position is not None:
                            speed = float(getattr(spatial_entity,
                                "estimated_speed_px_s", 0.0) or 0.0)
                            spatial_tolerance = max(32.0, radius) + max(0.0, speed) * spatial_age
                            if math.hypot(x - float(position[0]), y - float(position[1])) > spatial_tolerance:
                                return False
                return True
            except (KeyError, TypeError, ValueError, OverflowError):
                return False

        physical_input = False
        for step in steps:
            if not isinstance(step, dict):
                return False
            keys = step.get("keys", ())
            buttons = step.get("buttons", ())
            try:
                wheel = int(step.get("wheel", 0) or 0)
            except (TypeError, ValueError, OverflowError):
                return False
            if not isinstance(keys, (list, tuple)) or not isinstance(buttons, (list, tuple)):
                return False
            if not all(self._key_control_relevant(str(key), clauses) for key in keys):
                return False
            if wheel and not any(term in controls for term in ("scroll", "wheel")):
                return False
            if keys or buttons or wheel:
                physical_input = True
            if buttons:
                if not self._allow_mouse or not isinstance(step.get("x"), (int, float)) or not isinstance(
                        step.get("y"), (int, float)):
                    return False
                x, y = float(step["x"]), float(step["y"])
                if not (0 <= x < width and 0 <= y < height):
                    return False
                button_names = {str(button).casefold() for button in buttons}
                if not button_names:
                    return False
                for button in button_names:
                    if button == "left":
                        relevant = any(term in controls for term in (
                            "click", "left mouse", "left-click", "left click",
                            "fire", "shoot", "attack"))
                    elif button == "right":
                        relevant = any(term in controls for term in (
                            "right-click", "right click", "right mouse"))
                    elif button == "middle":
                        relevant = any(term in controls for term in (
                            "middle-click", "middle click", "middle mouse"))
                    else:
                        relevant = False
                    if not relevant:
                        return False
                target_match = any(target_matches(target, x, y) for target in targets)
                if not target_match:
                    return False
        return physical_input

    def _build_lifecycle_decision(self, observation, features):
        game = self._active_game
        public = observation.public_info or {}
        controls_text = str(public.get("controls") or "")
        description = str(public.get("description") or "")
        controls = set(getattr(self.explorer, "_allowed_keys", ()) or ())
        lifecycle_keys = set(self._lifecycle_keys)
        return self.lifecycle.observe(
            observation, features=features,
            public_instructions="\n".join((description, controls_text)),
            allowed_keys=controls, lifecycle_keys=lifecycle_keys,
            allow_mouse=self._allow_mouse,
            viewport=(int(public.get("width") or getattr(game, "width", 1280)),
                      int(public.get("height") or getattr(game, "height", 720))),
            scene_id=getattr(observation, "scene_id", None),
        )

    def _update_visual_mouse_targets(self, observation):
        """Track coarse visible objects for spatial identity and optional mouse aim."""
        public = getattr(observation, "public_info", {}) or {}
        controls = " ".join((str(public.get("controls") or ""),
                              str(public.get("description") or ""))).casefold()
        aim_and_fire = (self._allow_mouse and "aim" in controls and
            re.search(r"\b(fire|shoot|attack)\w*\b", controls) and
            re.search(r"\b(hold|continuous|continuously)\b", controls))
        frame = getattr(observation, "visual_frame", None)
        episode_id = str(getattr(observation, "episode_id", "") or "")
        if episode_id != self._visual_tracker_episode_id:
            self._visual_target_tracker.reset(episode_id=episode_id)
            self._visual_tracker_episode_id = episode_id
            self._visual_track_quality.clear()
        if frame is None:
            return None, []
        image_factory = getattr(frame, "rgb_image", None)
        if not callable(image_factory):
            return None, []
        try:
            image = image_factory()
            timestamp = float(getattr(frame, "captured_at_monotonic_s",
                                      getattr(observation, "t", 0.0)))
            scene_id = getattr(observation, "scene_id", None)
            tracks = self._visual_target_tracker.update(image,
                observation_id=str(getattr(observation, "observation_id", "")),
                episode_id=episode_id, scene_id=str(scene_id) if scene_id is not None else None,
                timestamp_s=timestamp)
        except (OSError, ValueError, TypeError, RuntimeError):
            self._visual_track_quality.clear()
            return None, []
        self._visual_track_quality = {}
        spatial_entities = []
        for track in tracks:
            centroid = tuple(track.centroid)
            appearance = tuple(getattr(track, "mean_rgb", (0.0, 0.0, 0.0)))
            last_timestamp = float(getattr(track, "last_timestamp_s", timestamp))
            freshness_s = max(0.0, timestamp - last_timestamp)
            missed = int(getattr(track, "missed_observations", 0) or 0)
            quality = {"tracking_confidence":float(track.confidence),
                "tracking_freshness_s":freshness_s, "missed_observations":missed,
                "source_observation_id":str(getattr(track, "last_observation_id", "")),
                "episode_id":episode_id, "scene_id":scene_id,
                "captured_at_monotonic_s":timestamp}
            self._visual_track_quality[str(track.track_id)] = quality
            spatial_entities.append({
                "track_id": str(track.track_id), "entity_type": "provisional_visual_object",
                "semantic_role": "unknown", "centroid": centroid,
                "bbox": tuple(getattr(track, "bbox", (*centroid, *centroid))),
                "velocity": tuple(track.velocity),
                "confidence": float(track.confidence),
                "tracking_confidence":float(track.confidence),
                "tracking_freshness_s":freshness_s, "freshness_s":freshness_s,
                "missed_observations":missed,
                "tracking_uncertainty_px": max(1.0, (1.0 - float(track.confidence)) * 32.0),
                "area": int(getattr(track, "area", 0)), "mean_rgb": appearance,
                "appearance_signature": appearance,
                "source_observation_id": quality["source_observation_id"] or
                    str(getattr(observation, "observation_id", "")),
                "captured_at_monotonic_s": last_timestamp,
                "detector_revision": "autonomous_object_tracker_v1"})
        targets = []
        if aim_and_fire:
            for track in tracks:
                speed = math.hypot(*track.velocity)
                if track.missed_observations or track.confidence < .4 or speed < 8.0:
                    continue
                x, y = track.centroid
                targets.append({"visible": True,
                    "observation_id": str(getattr(observation, "observation_id", "")),
                    "episode_id": getattr(observation, "episode_id", None),
                    "track_id": track.track_id, "x": float(x), "y": float(y),
                    "radius": max(12.0, math.sqrt(track.area / math.pi) * 2),
                    "velocity": tuple(track.velocity), "source": "cpu_visual_motion"})
        visual_results = getattr(observation, "visual_results", None)
        if isinstance(visual_results, dict):
            visual_results["targets"] = targets
            visual_results["spatial_entities"] = spatial_entities
        return image, spatial_entities

    @staticmethod
    def _spatial_direction(action: Any) -> tuple[int, int] | None:
        return SpatialController.direction(action)

    @staticmethod
    def _spatial_action_duration_ms(action: Any) -> int | None:
        return SpatialController.duration_ms(action)

    @staticmethod
    def _spatial_local_context(snapshot) -> str | None:
        return SpatialController._local_context(snapshot)

    def _spatial_effect_value(self, direction_name: str, timing_key: str | None,
                              snapshot=None) -> float:
        return self.spatial_controller.effect_value(direction_name, timing_key,
            snapshot or self._spatial_last_snapshot)

    @classmethod
    def _spatial_timing_key(cls, direction: tuple[int, int], action: Any) -> str | None:
        return SpatialController._timing_key(direction, action)

    @staticmethod
    def _spatial_image(observation):
        frame = getattr(observation, "visual_frame", None)
        factory = getattr(frame, "rgb_image", None)
        if callable(factory):
            return factory()
        image_bytes = getattr(observation, "image_bytes", None)
        if image_bytes:
            with Image.open(io.BytesIO(image_bytes)) as image:
                return image.convert("RGB")
        path = getattr(observation, "screenshot_path", None)
        if path:
            with Image.open(path) as image:
                return image.convert("RGB")
        return None

    def _apply_spatial_effect(self, snapshot) -> dict[str, Any] | None:
        """Compatibility entry point for shared confirmed-movement learning."""
        self.spatial_controller.input_history = self._spatial_input_history
        self.spatial_controller.last_snapshot = self._spatial_last_snapshot
        result = self.spatial_controller.learn_movement(snapshot)
        self._spatial_last_snapshot = self.spatial_controller.last_snapshot
        return result

    def _start_route_progress_for_winner(self, observation, action, candidate_id) -> bool:
        if not self._spatial_result_is_fresh(observation):
            return False
        result = self._spatial_result
        snapshot = getattr(result, "snapshot", None)
        navigation = getattr(result, "navigation", None)
        if (snapshot is None or not isinstance(navigation, dict) or
                navigation.get("source_observation_id") !=
                    getattr(observation, "observation_id", None)):
            return False
        started = self.spatial_controller.start_route_action(navigation, snapshot,
            observation, action, candidate_id,
            cell_size_px=float(getattr(result, "grid", {}).get("cell_size_px", 32)))
        self._emit("lumine_cpu.navigation_arbitration", {
            "state":"final_winner_route_selected" if started else "final_winner_not_route_action",
            "source_observation_id":getattr(observation, "observation_id", None),
            "navigation_target_role":navigation.get("target_role"),
            "navigation_direction":navigation.get("direction"),
            "selected_candidate_id":candidate_id,
            "selected_action":dict(action), "route_action_selected":bool(started),
            "route_step_tracking_started":bool(started),
            "execution_confirmation_required":True}, observation)
        return started

    def _update_spatial_state(self, observation, image, entities) -> None:
        episode_id = getattr(observation, "episode_id", None)
        observation_id = getattr(observation, "observation_id", None)
        scene_id = getattr(observation, "scene_id", None)
        context_key = (str(episode_id) if episode_id is not None else None,
            str(scene_id) if scene_id is not None else None)
        if self._spatial_context_key is not None and context_key != self._spatial_context_key:
            self._invalidate_spatial_result("episode_or_scene_changed", observation)
        self._spatial_context_key = context_key
        self._spatial_result_is_fresh(observation)
        if not image or not episode_id or not observation_id:
            return
        outcome = getattr(observation, "action_outcome", None)
        input_events = self._confirmed_input_events(observation)
        for event in input_events:
            event_id = (event.get("event_id"), event.get("execution_id"),
                        event.get("action_index"), event.get("input_dispatch_monotonic_s"))
            if not any((row.get("event_id"), row.get("execution_id"), row.get("action_index"),
                        row.get("input_dispatch_monotonic_s")) == event_id
                       for row in self._spatial_input_history):
                self._spatial_input_history.append(dict(event))
        del self._spatial_input_history[:-64]
        captured = getattr(observation, "captured_at_monotonic_s", None)
        timestamp = float(captured) if isinstance(captured, (int, float)) else time.monotonic()
        entities = merge_current_semantic_entities(entities,
            getattr(observation, "visual_results", None),
            observation_id=str(observation_id), episode_id=str(episode_id),
            scene_id=str(scene_id) if scene_id is not None else None,
            timestamp_s=timestamp)
        confirmed_action_id = next((str(event.get("execution_id") or event.get("event_id"))
            for event in reversed(input_events) if event.get("execution_id") or
            event.get("event_id")), None)
        confirmed_action_time_s = next((event.get("input_dispatch_monotonic_s")
            for event in reversed(input_events)
            if event.get("execution_id") or event.get("event_id")), None)
        confirmed_action = next((event.get("action") for event in reversed(input_events)
            if (event.get("execution_id") or event.get("event_id")) and
            isinstance(event.get("action"), dict)), None)
        resource_result = self.resource_ledger.observe_visual_results(
            getattr(observation, "visual_results", None),
            observation_id=str(observation_id), timestamp_s=timestamp,
            confirmed_action_id=confirmed_action_id,
            confirmed_action_time_s=confirmed_action_time_s,
            confirmed_action=confirmed_action)
        persist_costs = getattr(self.explorer, "persist_confirmed_resource_costs", None)
        if callable(persist_costs):
            persist_costs(resource_result["changes"], observation)
        resource_budgets = self.resource_ledger.available_budgets(timestamp)
        resource_sources = self.resource_ledger.source_observation_ids()
        directional_resource_use = self.resource_ledger.directional_costs()
        result, generation = self.spatial_worker.submit(image,
            observation_id=str(observation_id), episode_id=str(episode_id),
            scene_id=str(scene_id) if scene_id is not None else None,
            timestamp_s=timestamp, entities=entities,
            input_events=self._spatial_input_history,
            held_state=getattr(observation, "held_state", None) or {},
            elapsed_gameplay_s=float(getattr(observation, "t", 0.0)),
            resource_budgets=resource_budgets,
            directional_resource_use=directional_resource_use)
        if result is None or generation == self._spatial_generation:
            return
        snapshot = result.snapshot
        age = timestamp - snapshot.timestamp_s
        if (snapshot.episode_id != episode_id or snapshot.scene_id != scene_id or
                age < -.001 or age > .6 or snapshot.timestamp_s > timestamp + .001):
            return
        self._spatial_generation = generation
        self._spatial_result = result
        self.spatial_controller.input_history = self._spatial_input_history
        route_outcome, effect = self.spatial_controller.observe(snapshot,
            timestamp_s=timestamp, input_events=input_events, observation=observation)
        self._spatial_last_snapshot = self.spatial_controller.last_snapshot
        if route_outcome is not None:
            self._emit("spatial.route_progress", route_outcome, observation)
        writer = self.trace_writer
        if writer is not None:
            payload = {
                "camera_displacement": snapshot.camera_motion,
                "camera_confidence": snapshot.camera_confidence,
                "camera_following": snapshot.camera_following,
                "camera_follow_confidence": snapshot.camera_follow_confidence,
                "entity_count": len(snapshot.entities),
                "provisional_entity_count": len(entities),
                "motion_profile_count": sum(row.estimated_speed_px_s > 0
                    for row in snapshot.entities.values()),
                "visual_grid_reconstructed": bool(result.grid.get("geometry_confidence", 0) >= .35),
                "player_track_id": snapshot.player_track_id,
                "player_identity_confidence": snapshot.player_identity_confidence,
                "player_identity_provenance": snapshot.player_identity_provenance,
                "identity_diagnostics": snapshot.identity_diagnostics,
                **spatial_capability_evidence(snapshot,
                    navigation_suggestion=result.navigation,
                    movement_cost_samples=result.movement_cost_samples),
                "navigation_grid": result.grid,
                "movement_costs": dict(self.spatial_world_model.movement_costs),
                "movement_effect": effect,
                "resource_reading_count": resource_result["accepted"],
                "resource_rejected_count": resource_result["rejected"],
                "resource_change_count": len(resource_result["changes"]),
                "resource_budgets": resource_budgets,
                "directional_resource_costs": directional_resource_use,
                "resource_budget_source_observation_id": (next(iter(set(resource_sources.values())))
                    if resource_sources and len(set(resource_sources.values())) == 1 else None),
                "resource_budget_source_observation_ids": resource_sources,
                "processing_ms": snapshot.processing_ms,
                "source_observation_id": snapshot.observation_id,
                "source_capture_monotonic_s": snapshot.timestamp_s,
                "evaluator_data_used": False,
            }
            writer.emit("spatial.world_state", payload,
                elapsed_s=result.elapsed_gameplay_s,
                correlations={"observation_id": snapshot.observation_id,
                    "episode_id": snapshot.episode_id}, critical=False)

    def _rank_visual_mouse_candidate(self, observation) -> None:
        """Offer a target-grounded continuous-fire action to recovery selection."""
        public = getattr(observation, "public_info", {}) or {}
        controls = " ".join((str(public.get("controls") or ""),
                              str(public.get("description") or ""))).casefold()
        if not (self._allow_mouse and "aim" in controls and
                re.search(r"\b(fire|shoot|attack)\w*\b", controls) and
                re.search(r"\b(hold|continuous|continuously)\b", controls)):
            return
        targets = (getattr(observation, "visual_results", {}) or {}).get("targets", ())
        eligible = [target for target in targets if isinstance(target, dict) and
            target.get("source") == "cpu_visual_motion" and target.get("visible") is True and
            target.get("observation_id") == getattr(observation, "observation_id", None)]
        if not eligible:
            return
        # Favor a clear, well tracked moving object; coordinates always come from
        # this observation and are revalidated by _candidate_grounded.
        target = max(eligible, key=lambda row: float(row.get("radius", 0)))
        action = {"_candidate_key": f"click:cpu-visual-target:{target['track_id']}",
            "_entity_track_id": str(target["track_id"]),
            "_entity_type": "moving_visual_object", "_entity_semantic_role": "threat",
            "action": "click_hold", "x": float(target["x"]), "y": float(target["y"]),
            "coordinate_space": "pixels", "button": "left", "duration": .2}
        candidates = getattr(self.explorer, "candidates", None)
        if not isinstance(candidates, list):
            return
        candidates[:] = [candidate for candidate in candidates
            if not str(candidate.get("_candidate_key", "")).startswith("click:cpu-visual-target:")]
        candidates.append(action)
        ranked = getattr(self.explorer, "last_selection_scores", None)
        action_id = getattr(self.explorer, "_action_id", None)
        if callable(action_id):
            ranked_rows = list(ranked or ())
            candidate_id = str(action_id(len(candidates) - 1, action))
            ranked_rows = [row for row in ranked_rows if isinstance(row, dict) and
                str(row.get("candidate_id", "")) != candidate_id]
            ranked_rows.insert(0, {"candidate_id": candidate_id, "eligible": True,
                "score": float("inf"), "source": "current_visual_target"})
            self.explorer.last_selection_scores = ranked_rows
        diagnostics = getattr(self.explorer, "last_visual_candidate_diagnostics", None)
        if isinstance(diagnostics, dict):
            diagnostics["episode_id"] = getattr(observation, "episode_id", None)
            diagnostics["source_observation_id"] = getattr(observation, "observation_id", None)
            accepted = set(map(str, diagnostics.get("accepted_track_ids", ())))
            accepted.add(str(target["track_id"]))
            diagnostics["accepted_track_ids"] = sorted(accepted)

    def _intentional_lumine_wait(self, observation) -> bool:
        if self._owner != "lumine2":
            return False
        actions = getattr(getattr(observation, "action_outcome", None), "actions", ()) or ()
        trace = getattr(self.lumine, "last_trace", {}) or {}
        thought_observation_id = trace.get("lumine_observation_id")
        events = self._confirmed_input_events(observation, controller_family="lumine")
        source_ids = {event.get("source_observation_id") or event.get("pre_action_observation_id")
                      for event in events}
        execution_events = [event for event in getattr(
            getattr(observation, "action_outcome", None), "execution_events", ()) or ()
            if isinstance(event, dict) and self._controller_matches(event, "lumine")]
        source_ids.update(event.get("pre_action_observation_id") for event in execution_events)
        if not thought_observation_id or thought_observation_id not in source_ids:
            return False
        def has_physical_state(action):
            if not isinstance(action, dict):
                return False
            if (action.get("key") or action.get("keys") or action.get("button") or
                    action.get("buttons") or _sign(action.get("dx")) or
                    _sign(action.get("dy")) or _sign(action.get("wheel"))):
                return True
            return any(isinstance(step, dict) and (
                step.get("keys") or step.get("buttons") or _sign(step.get("dx")) or
                _sign(step.get("dy")) or _sign(step.get("wheel")))
                for step in action.get("steps", ()) or ())
        for event in events:
            physical = event.get("action") if isinstance(event.get("action"), dict) else event
            if has_physical_state(physical):
                return False
        if any(event.get("held_keys") or event.get("held_buttons") for event in execution_events):
            return False
        def is_wait(action):
            if not isinstance(action, dict):
                return False
            kind = str(action.get("action", "")).casefold()
            if kind == "wait":
                return True
            if kind != "lumine_chunk":
                return False
            return not has_physical_state(action)
        thought = str(trace.get("lumine_thought", ""))
        declares_wait = bool(re.search(
            r"\b(wait for|let it finish|hold position|stay still|intentional wait)\b",
            thought.casefold()))
        associated = any(event.get("pre_action_observation_id") == thought_observation_id
                         for event in execution_events)
        return declares_wait and associated and bool(actions) and all(is_wait(action) for action in actions)

    async def _monitor(self, observation):
        observation_id = getattr(observation, "observation_id", None)
        public = getattr(observation, "public_info", {}) or {}
        if observation_id is not None and observation_id == self._cached_observation_id:
            return self._cached_proposal

        try:
            spatial_image, spatial_entities = self._update_visual_mouse_targets(observation)
            if spatial_image is None:
                spatial_image = self._spatial_image(observation)
            await self.explorer.decide(observation, select_action=False)
            drain_learning = getattr(self.explorer, "drain_learning_events", None)
            if callable(drain_learning):
                for event in drain_learning():
                    if event.get("kind") == "persistent_resource_cost_revalidated":
                        self.resource_ledger.restore_directional_cost(
                            event.get("direction"), event.get("resource_id"),
                            mean=event.get("mean_cost"), samples=event.get("sample_count", 1))
                    self._emit("learning.persistent_memory", event, observation)
            diagnostics = getattr(self.explorer, "last_visual_candidate_diagnostics", None)
            if isinstance(diagnostics, dict):
                diagnostics["source_observation_id"] = observation_id
            signal = getattr(self.explorer, "_last_signal", None)
            features = getattr(getattr(self.explorer, "assessor", None), "last_features", None)
            self.metrics["cpu_visual_assessments"] += int(bool(
                signal is not None and getattr(signal, "new_evidence", False)))
            lifecycle = self._build_lifecycle_decision(observation, features)
            episode_id = getattr(observation, "episode_id", None)
            gameplay_attempt_id = self._update_gameplay_attempt(str(lifecycle.state), episode_id)
            self._decision_lifecycle = {"state": str(lifecycle.state),
                "transition": (str(lifecycle.transition) if lifecycle.transition else None),
                "observation_id": observation_id,
                "gameplay_attempt_id": gameplay_attempt_id}
            if lifecycle.state == "active":
                self._update_spatial_state(observation, spatial_image, spatial_entities)
            elif self._spatial_lifecycle_state == "active":
                # Do not let title, pause or terminal imagery bridge two
                # separate gameplay stretches in the input-correlation model.
                await asyncio.to_thread(self.spatial_worker.reset, episode_id=None)
                self.spatial_controller.reset()
                self._spatial_generation = 0
                self._spatial_result = None
                self._spatial_last_snapshot = None
                self.route_progress.reset()
            self._spatial_lifecycle_state = str(lifecycle.state)
        except Exception as exc:
            self._emit("lumine_cpu.assessment", {
                "state": "error", "profile": "lumine2-cpu",
                "observation_id": observation_id,
                "source_observation_id": observation_id,
                "error_type": type(exc).__name__, "error": str(exc),
            }, observation)
            raise
        if getattr(lifecycle, "source_recognition", None):
            self._emit("lifecycle.source_recognition", {
                **dict(lifecycle.source_recognition), "state": lifecycle.state,
                "observation_id": observation_id,
            }, observation)
        if getattr(lifecycle, "transition", None):
            self._emit("lifecycle.transition", {
                "transition": str(lifecycle.transition), "state": lifecycle.state,
                "observation_id": observation_id,
            }, observation)
        proposal = None
        candidate_grounded = False
        visual_mouse_target_count = sum(1 for target in
            (getattr(observation, "visual_results", {}) or {}).get("targets", ())
            if isinstance(target, dict) and target.get("source") == "cpu_visual_motion")
        visual_mouse_candidate_grounded = False
        visual_mouse_candidate_count = 0
        visual_mouse_grounding_checks: dict[str, bool] = {}

        if lifecycle.state != "active":
            self._cached_candidate = None
            self._cached_candidate_observation_id = None
            self._cached_candidate_lifecycle_state = None
            self._cached_proposal = None
            self._cached_observation_id = None
            for _proposal, meta in self._cached_lumine_proposals:
                self._record_arbitration(observation, {
                    "proposal_id": meta.get("proposal_id"),
                    "proposal_observation_id": meta.get("observation_id"),
                    "selected": False, "selected_source": "cpu-lifecycle",
                    "reason": "lifecycle_invalidated",
                    "gameplay_attempt_id": meta.get("gameplay_attempt_id"),
                    "current_gameplay_attempt_id": self._gameplay_attempt_id})
            self._cached_lumine_proposals.clear()
            if self._recovery_started_s is not None:
                self._recovery_started_s = None
                self._recovery_cooldown_until_s = (float(getattr(observation, "t", 0.0)) +
                    VisualLifecycleManager.OWNERSHIP_LIMIT_S)
        if lifecycle.state != "active":
            self._unproductive_since_s = None
            self._ineffective_action_signature = None
            self._ineffective_action_count = 0
            changed = self._set_owner("cpu-lifecycle", observation,
                                      f"lifecycle_{lifecycle.state}")
            actions = [dict(lifecycle.action)] if lifecycle.action else []
            if changed:
                self.metrics["cpu_lifecycle_takeovers"] += 1
            if not actions:
                actions = [{"action": "wait", "duration": 0.2,
                            "release_inputs": bool(changed)}]
            proposal = self._proposal("lumine2-cpu-lifecycle", actions,
                "; ".join(lifecycle.evidence) or f"lifecycle state: {lifecycle.state}",
                release_inputs=changed or lifecycle.action is not None)
        elif lifecycle.state == "active":
            # Refresh screenshot-grounded spatial candidates before selecting
            # this observation's CPU action, so navigation affects the policy.
            self._refresh_exploration_candidates(observation,
                select_after_refresh=False)
            self._rank_visual_mouse_candidate(observation)
            visual_candidates = [candidate for candidate in getattr(self.explorer,
                "candidates", ()) or () if str(candidate.get("_candidate_key", "")).startswith(
                    "click:cpu-visual-target:")]
            visual_mouse_candidate_count = len(visual_candidates)
            if visual_candidates:
                candidate = visual_candidates[0]
                clauses = self._control_clauses(public)
                controls = " ".join(clauses)
                track_id = str(candidate.get("_entity_track_id") or "")
                diagnostics = getattr(self.explorer, "last_visual_candidate_diagnostics", {}) or {}
                target_rows = (getattr(observation, "visual_results", {}) or {}).get("targets", ())
                matching_target = next((row for row in target_rows if isinstance(row, dict) and
                    str(row.get("track_id") or row.get("entity_id") or
                        row.get("_entity_track_id") or "") == track_id), None)
                target_match = False
                if matching_target is not None:
                    try:
                        target_match = (matching_target.get("visible") is True and
                            matching_target.get("observation_id") == observation_id and
                            math.hypot(float(candidate.get("x")) - float(matching_target.get("x")),
                                float(candidate.get("y")) - float(matching_target.get("y"))) <=
                                max(12.0, float(matching_target.get("radius", 24) or 24)))
                    except (TypeError, ValueError):
                        target_match = False
                pool_match = any(isinstance(row, dict) and
                    str(row.get("_entity_track_id") or row.get("_tactical_entity_id") or "") == track_id
                    for row in getattr(self.explorer, "candidates", ()) or ())
                visual_mouse_grounding_checks = {
                    "visual_evidence": self._has_current_visual_evidence(observation),
                    "current_target": self._has_current_visual_target(candidate, observation),
                    "target_coordinate_match": target_match,
                    "candidate_pool_match": pool_match,
                    "episode_metadata_current": diagnostics.get("episode_id") ==
                        getattr(observation, "episode_id", None),
                    "observation_metadata_current": diagnostics.get("source_observation_id") ==
                        observation_id,
                    "track_metadata_accepted": track_id in {str(value) for value in
                        diagnostics.get("accepted_track_ids", ())},
                    "left_mouse_mechanic": any(term in controls for term in
                        ("click", "left mouse", "left-click", "left click")),
                    "fire_relevance": any(term in controls for term in
                        ("interact", "dig", "build", "collect", "gather", "select",
                         "open", "use", "activate", "attack", "fire", "shoot")),
                    "mouse_permitted": self._allow_mouse,
                    "supported_action": str(candidate.get("action", "")).casefold()
                        in _SUPPORTED_CPU_ACTIONS,
                }
                visual_mouse_candidate_grounded = self._candidate_grounded(candidate, observation)
            select_candidate = getattr(self.explorer, "select_from_assessment", None)
            cpu_candidate = select_candidate(observation) if callable(select_candidate) else None
            grounded_candidate = self._highest_ranked_grounded_candidate(
                observation, cpu_candidate)
            if grounded_candidate is None:
                grounded_candidate = self._refresh_exploration_candidates(observation,
                    refresh_pool=False)
            cpu_candidate = grounded_candidate
            cpu_candidate = self._highest_ranked_grounded_candidate(observation, cpu_candidate)
            self._cached_candidate = cpu_candidate
            self._cached_candidate_observation_id = observation_id
            self._cached_candidate_lifecycle_state = lifecycle.state
            now = float(getattr(observation, "t", 0.0))
            lumine_progress = self._visual_progress(signal, observation, controller_family="lumine")
            cpu_progress = self._visual_progress(signal, observation, controller_family="cpu")
            progress = lumine_progress or cpu_progress
            repeated_ineffective = self._repeated_ineffective_lumine_action(
                observation, signal, meaningful_progress=lumine_progress)
            if progress or self._unproductive_since_s is None:
                self._unproductive_since_s = now
            intentional_wait = self._intentional_lumine_wait(observation)
            if intentional_wait:
                self._unproductive_since_s = now
            candidate_actions = [dict(action) for action in getattr(getattr(
                getattr(cpu_candidate, "decision", None), "plan", None), "actions", ())]
            candidate_grounded = bool(candidate_actions)
            navigation = getattr(self._spatial_result, "navigation", None)
            if isinstance(navigation, dict):
                selected_action = candidate_actions[0] if candidate_actions else {}
                selected_keys = selected_action.get("keys", ())
                if selected_action.get("key"):
                    selected_keys = (*selected_keys, selected_action["key"])
                aliases = {"arrowleft": "left", "a": "left",
                    "arrowright": "right", "d": "right",
                    "arrowup": "up", "w": "up",
                    "arrowdown": "down", "s": "down"}
                selected_directions = {aliases[str(key).casefold().rsplit(".", 1)[-1]]
                    for key in selected_keys if str(key).casefold().rsplit(".", 1)[-1] in aliases}
                route_direction = navigation.get("direction")
                route_candidate_match = route_direction in selected_directions
                self._emit("lumine_cpu.navigation_arbitration", {
                    "state": "candidate_match" if route_candidate_match else "unmatched",
                    "source_observation_id": observation_id,
                    "navigation_target_role": navigation.get("target_role"),
                    "navigation_direction": route_direction,
                    "navigation_path_cells": len(navigation.get("path", ())),
                    "selected_candidate_id": getattr(cpu_candidate, "candidate_id", None),
                    "selected_directions": sorted(selected_directions),
                    "route_candidate_match": route_candidate_match,
                    "route_action_selected": False,
                    "route_step_tracking_started": False,
                    "route_tracking_deferred_until_final_winner": True,
                }, observation)
            self._last_selected_source = "cpu"
            self._last_selected_action = candidate_actions[0] if candidate_actions else None
            self._last_selected_candidate_id = getattr(cpu_candidate, "candidate_id", None)
            # CPU remains the active-game selector on every observation.
            # Failure and progress evidence update candidate scores; no
            # watchdog transfers active gameplay ownership to Lumine.
            self._set_owner("cpu-selection", observation, "continuous_active_selection")

        if proposal is not None:
            payload = {
                "state": "recovery_action_selected" if getattr(
                    getattr(getattr(proposal, "decision", None), "plan", None),
                    "actions", ()) else "cpu_owns_lifecycle",
                "owner": proposal.controller_id,
                "observation_id": observation_id,
                "source_observation_id": observation_id,
                "profile": "lumine2-cpu",
                "lifecycle_state": lifecycle.state,
                "execution_lifecycle_owner": self._owner,
                "stagnated": bool(getattr(signal, "stagnated", False)),
                "new_evidence": bool(getattr(signal, "new_evidence", False)),
                "takeover_requires_failed_lumine_action": lifecycle.state == "active",
                "lumine_failure_observations": self._ineffective_action_count,
                "recovery_trigger": recovery_reason if lifecycle.state == "active" and
                    recovery_trigger else None,
                "unproductive_duration_s": inactivity_s if lifecycle.state == "active" else None,
                "cpu_action_grounded": candidate_grounded,
                "current_visual_target_count": visual_mouse_target_count,
                "visual_mouse_candidate_grounded": visual_mouse_candidate_grounded,
                "visual_mouse_candidate_count": visual_mouse_candidate_count,
                "visual_mouse_grounding_checks": visual_mouse_grounding_checks,
                "evidence": list(lifecycle.evidence)[:8],
            }
            self._emit("lumine_cpu.assessment", payload, observation)
            self._emit("cpu.visual_assessment", {**payload, "state": "assessed"}, observation)
        else:
            payload = {
                "state": "assessed", "owner": self._owner,
                "observation_id": observation_id,
                "source_observation_id": observation_id,
                "profile": "lumine2-cpu",
                "lifecycle_state": lifecycle.state,
                "execution_lifecycle_owner": self._owner,
                "stagnated": bool(getattr(signal, "stagnated", False)),
                "new_evidence": bool(getattr(signal, "new_evidence", False)),
                "current_visual_target_count": visual_mouse_target_count,
                "visual_mouse_candidate_grounded": visual_mouse_candidate_grounded,
                "visual_mouse_candidate_count": visual_mouse_candidate_count,
                "visual_mouse_grounding_checks": visual_mouse_grounding_checks,
            }
            self._emit("lumine_cpu.assessment", payload, observation)
            self._emit("cpu.visual_assessment", payload, observation)
        self._cached_observation_id = observation_id
        self._cached_proposal = proposal
        return proposal

    def _cpu_recovery_proposal(self, observation, *, reason: str, release_inputs: bool,
                               selected=None):
        selected = selected or self._candidate_for_observation(observation)
        if selected is None:
            select_candidate = getattr(self.explorer, "select_from_assessment", None)
            selected = select_candidate(observation) if callable(select_candidate) else None
        actions = [dict(action) for action in getattr(
            getattr(getattr(selected, "decision", None), "plan", None), "actions", ())]
        if not actions or not all(self._candidate_grounded(action, observation) for action in actions):
            return None
        self._emit("lumine_cpu.recovery", {
            "state": "selected", "reason": reason,
            "actions": actions, "observation_id": observation.observation_id,
            "controls_source": "public_game_controls",
        }, observation)
        return self._proposal("lumine2-cpu-recovery", actions, reason,
                              release_inputs=release_inputs, source=selected)

    def _candidate_for_observation(self, observation):
        if (self._cached_candidate_observation_id != getattr(observation, "observation_id", None) or
                self._cached_candidate_lifecycle_state != "active"):
            return None
        return self._cached_candidate

    def _end_recovery(self, now: float, observation, reason: str) -> None:
        if self._recovery_started_s is None:
            return
        self._recovery_started_s = None
        self._recovery_cooldown_until_s = now + VisualLifecycleManager.OWNERSHIP_LIMIT_S
        self._metrics["cpu_recovery_returns"] += 1
        self._set_owner("lumine2", observation, reason)

    async def decide_cpu_while_lumine_pending(self, observation):
        """Assess this fresh frame while the sequential Lumine HTTP call is pending."""
        return await self.decide(observation, submit_lumine=False)

    @staticmethod
    def _remaining_gameplay_s(observation) -> float | None:
        public = getattr(observation, "public_info", {}) or {}
        for name in ("remaining_time_s", "time_remaining_s", "remaining_seconds"):
            try:
                value = float(public.get(name))
                if math.isfinite(value):
                    return max(0.0, value)
            except (TypeError, ValueError, AttributeError):
                pass
        return None

    def _cache_lumine_proposal(self, proposal, meta: dict[str, Any], observation) -> None:
        while len(self._cached_lumine_proposals) >= 8:
            _evicted, evicted_meta = self._cached_lumine_proposals.pop(0)
            self._record_arbitration(observation, {
                "candidate_source":"lumine2", "request_id":evicted_meta.get("request_id"),
                "proposal_id":evicted_meta.get("proposal_id"),
                "proposal_observation_id":evicted_meta.get("observation_id"),
                "proposal_source_capture_s":evicted_meta.get(
                    "source_screenshot_capture_monotonic_s"),
                "selected":False, "selected_source":None,
                "reason":"proposal_cache_eviction"})
        self._cached_lumine_proposals.append((proposal, meta))

    def _lumine_response_is_fresh(self, meta: Mapping[str, Any], observation,
                                   completed_s: float) -> tuple[bool, str | None, float | None]:
        source_capture = meta.get("source_screenshot_capture_monotonic_s")
        current_capture = getattr(observation, "captured_at_monotonic_s", None)
        now = time.monotonic()
        valid_source = (isinstance(source_capture, (int, float)) and
            not isinstance(source_capture, bool) and math.isfinite(float(source_capture)))
        valid_current = (isinstance(current_capture, (int, float)) and
            not isinstance(current_capture, bool) and math.isfinite(float(current_capture)))
        source_age = (now - float(source_capture) if valid_source else None)
        observation_age = (float(current_capture) - float(source_capture)
            if valid_source and valid_current else None)
        remaining = self._remaining_gameplay_s(observation)
        deadline = meta.get("proposal_deadline_monotonic_s")
        if not valid_source or not valid_current or observation_age is None:
            return False, "capture_timestamp_unavailable", observation_age
        if observation_age < 0 or source_age is None or source_age < 0:
            return False, "proposal_timestamp_out_of_order", observation_age
        if observation_age > _LUMINE_ASYNC_PROPOSAL_MAX_AGE_S or \
                source_age > _LUMINE_ASYNC_PROPOSAL_MAX_AGE_S:
            return False, "expired", observation_age
        if isinstance(deadline, (int, float)) and completed_s > float(deadline):
            return False, "inference_deadline_expired", observation_age
        if remaining is not None and remaining <= 0:
            return False, "gameplay_deadline_expired", observation_age
        if (meta.get("episode_id") != getattr(observation, "episode_id", None) or
                meta.get("scene_id") != getattr(observation, "scene_id", None)):
            return False, "episode_or_scene_mismatch", observation_age
        if meta.get("gameplay_attempt_id") != self._gameplay_attempt_id:
            return False, "gameplay_attempt_mismatch", observation_age
        return True, None, observation_age

    def _harvest_lumine_request(self, observation, *, now: float) -> None:
        self._last_harvested_lumine_outcomes = []
        task = self._lumine_task
        if task is None or not task.done():
            return
        meta = dict(self._lumine_task_meta or {})
        self._lumine_task = None
        self._lumine_task_meta = None
        completed_s = float(meta.get("completed_monotonic_s", now))
        try:
            proposal = task.result()
        except Exception as exc:
            outcome = {"candidate_source":"lumine2", "request_id":meta.get("request_id"),
                "proposal_id":meta.get("proposal_id"),
                "proposal_observation_id":meta.get("observation_id"),
                "proposal_source_capture_s":meta.get("source_screenshot_capture_monotonic_s"),
                "selected":False, "reason":"inference_failed",
                "detail":f"{type(exc).__name__}: {exc}"[:300]}
            self._last_harvested_lumine_outcomes.append(outcome)
            self._pending_lumine_outcomes.append(outcome)
            return
        # Keep a proposal identity even when its returned response is rejected
        # as stale or for a lifecycle/context mismatch.
        meta.setdefault("proposal_id", uuid.uuid4().hex)
        meta["inference_completed_monotonic_s"] = completed_s
        valid, reason, age_s = self._lumine_response_is_fresh(meta, observation, completed_s)
        if (not valid or meta.get("invalidated") or
                self._decision_lifecycle.get("state") != "active"):
            reason = (meta.get("invalidation_reason") if meta.get("invalidated") else
                "lifecycle_inactive" if self._decision_lifecycle.get("state") != "active" else reason)
            outcome = {"candidate_source":"lumine2", "request_id":meta.get("request_id"),
                "proposal_id":meta.get("proposal_id"),
                "proposal_observation_id":meta.get("observation_id"),
                "proposal_source_capture_s":meta.get("source_screenshot_capture_monotonic_s"),
                "inference_completed_monotonic_s":completed_s,
                "proposal_age_s":age_s, "selected":False,
                "selected_source":None, "reason":reason or "stale_response"}
            self._last_harvested_lumine_outcomes.append(outcome)
            self._pending_lumine_outcomes.append(outcome)
            return
        actions = list(getattr(getattr(getattr(proposal, "decision", None),
            "plan", None), "actions", ()) or ())
        if not actions:
            decision = getattr(proposal, "decision", None)
            provider_meta = getattr(decision, "provider_metadata", {}) or {}
            outcome = {"candidate_source":"lumine2", "request_id":meta.get("request_id"),
                "proposal_id":meta["proposal_id"],
                "proposal_observation_id":meta.get("observation_id"),
                "proposal_source_capture_s":meta.get("source_screenshot_capture_monotonic_s"),
                "inference_completed_monotonic_s":completed_s,
                "selected":False, "reason":"empty_action" if provider_meta.get(
                    "lumine_valid_empty_action") else "malformed_empty_proposal"}
            self._last_harvested_lumine_outcomes.append(outcome)
            self._pending_lumine_outcomes.append(outcome)
            return
        try:
            proposal.request_id = meta.get("request_id")
            proposal.proposal_id = meta["proposal_id"]
        except Exception:
            pass
        self._cache_lumine_proposal(proposal, meta, observation)

    def _submit_lumine_if_due(self, observation, *, submit_lumine: bool, now: float) -> None:
        """Submit the newest live observation independently of action ownership."""
        observation_id = getattr(observation, "observation_id", None)
        if (not submit_lumine or self._lumine_task is not None or
                observation_id is None or
                observation_id == self._lumine_last_submitted_observation_id):
            return
        capture = getattr(observation, "captured_at_monotonic_s", None)
        if not isinstance(capture, (int, float)) or isinstance(capture, bool) or \
                not math.isfinite(float(capture)):
            capture = float(now)
        capture = float(capture)
        remaining = self._remaining_gameplay_s(observation)
        age = float(now) - capture
        deadline = capture + _LUMINE_ASYNC_PROPOSAL_MAX_AGE_S
        if remaining is not None:
            if remaining <= 0:
                self._record_arbitration(observation, {
                    "candidate_source":"lumine2", "selected":False,
                    "reason":"gameplay_deadline_expired",
                    "proposal_observation_id":observation_id,
                    "proposal_source_capture_s":capture})
                return
            deadline = min(deadline, float(now) + remaining)
        if age < 0 or age > _LUMINE_ASYNC_PROPOSAL_MAX_AGE_S or deadline <= float(now):
            self._record_arbitration(observation, {
                "candidate_source":"lumine2", "selected":False,
                "reason":"proposal_deadline_expired" if age >= 0 else
                    "proposal_timestamp_out_of_order",
                "proposal_observation_id":observation_id,
                "proposal_source_capture_s":capture, "proposal_age_s":age,
                "proposal_deadline_monotonic_s":deadline})
            return
        configured_timeout = float(getattr(getattr(self.lumine, "client", None),
            "timeout", getattr(self.lumine, "timeout", 60.0)) or 60.0)
        timeout_s = min(configured_timeout, max(.001, deadline - float(now)))
        self._lumine_last_submitted_observation_id = observation_id
        self._lumine_task_meta = {
            "request_id":uuid.uuid4().hex,
            "observation_id": observation_id,
            "episode_id": getattr(observation, "episode_id", None),
            "scene_id": getattr(observation, "scene_id", None),
            "gameplay_attempt_id": self._gameplay_attempt_id,
            "inference_started_monotonic_s": float(now),
            "started_monotonic_s": float(now),
            "source_screenshot_capture_monotonic_s": capture,
            "proposal_deadline_monotonic_s":deadline,
            "effective_timeout_s":timeout_s,
        }
        decide_with_deadline = getattr(self.lumine, "decide_with_deadline", None)
        if callable(decide_with_deadline):
            request = decide_with_deadline(observation, timeout_s=timeout_s,
                request_id=self._lumine_task_meta["request_id"])
        else:
            request = self.lumine.decide(observation)
        self._lumine_task = asyncio.create_task(request)
        task = self._lumine_task
        request_id = self._lumine_task_meta["request_id"]
        def completed(_task):
            if self._lumine_task is task and self._lumine_task_meta is not None and \
                    self._lumine_task_meta.get("request_id") == request_id:
                self._lumine_task_meta["completed_monotonic_s"] = time.monotonic()
            try:
                task.get_loop().call_soon(lambda: asyncio.create_task(
                    self._continue_lumine_inference(task)))
            except RuntimeError:
                pass
        task.add_done_callback(completed)

    async def _continue_lumine_inference(self, completed_task: asyncio.Task) -> None:
        """Harvest and queue from the newest frame as soon as HTTP work ends."""
        await asyncio.sleep(0)
        if (self._lumine_task is not completed_task or self._decision_in_progress or
                not completed_task.done()):
            return
        latest = self._latest_observation
        if latest is None:
            return
        now = time.monotonic()
        self._harvest_lumine_request(latest, now=now)
        self._submit_lumine_if_due(latest, submit_lumine=True, now=time.monotonic())

    async def decide(self, observation, *, submit_lumine: bool = True):
        self._latest_observation = observation
        self._last_arbitration_outcomes = []
        self._decision_in_progress = True
        try:
            cpu_proposal = await self._monitor(observation)
        finally:
            self._decision_in_progress = False
        self._last_selected_source = "cpu"
        self._last_selected_action = None
        self._last_selected_candidate_id = None
        now = time.monotonic()
        self._harvest_lumine_request(observation, now=now)
        self._submit_lumine_if_due(observation, submit_lumine=submit_lumine, now=now)
        if cpu_proposal is not None:
            for outcome in self._pending_lumine_outcomes:
                self._record_arbitration(observation, outcome)
            self._pending_lumine_outcomes.clear()
            lifecycle_actions = getattr(getattr(getattr(cpu_proposal, "decision", None),
                "plan", None), "actions", ()) or ()
            self._last_selected_action = lifecycle_actions[0] if lifecycle_actions else None
            self._last_selected_candidate_id = getattr(cpu_proposal, "candidate_id", None)
            if (self._decision_lifecycle.get("state") == "active" and
                    self._last_selected_source == "cpu" and lifecycle_actions):
                self._start_route_progress_for_winner(observation, lifecycle_actions[0],
                    self._last_selected_candidate_id)
            return cpu_proposal
        observation_id = getattr(observation, "observation_id", None)
        episode_id = getattr(observation, "episode_id", None)
        scene_id = getattr(observation, "scene_id", None)
        cpu_candidate = self._candidate_for_observation(observation)
        cpu_actions = [dict(action) for action in getattr(
            getattr(getattr(cpu_candidate, "decision", None), "plan", None), "actions", ())]
        cpu_actions_grounded = (bool(cpu_actions) and all(
            self._candidate_grounded(action, observation) for action in cpu_actions) and
            self._candidate_collision_safe(cpu_candidate))
        if not cpu_actions_grounded:
            refreshed = self._refresh_exploration_candidates(observation)
            refreshed_actions = [dict(action) for action in getattr(getattr(getattr(
                refreshed, "decision", None), "plan", None), "actions", ())]
            if (refreshed_actions and all(self._candidate_grounded(action, observation)
                                         for action in refreshed_actions) and
                    self._candidate_collision_safe(refreshed)):
                cpu_candidate, cpu_actions, cpu_actions_grounded = (
                    refreshed, refreshed_actions, True)
                self._cached_candidate = refreshed
                self._cached_candidate_observation_id = observation_id
                self._cached_candidate_lifecycle_state = "active"
        cpu_score = self._cpu_candidate_evidence(cpu_candidate)
        ranked_lumine: list[tuple[float, Any, dict[str, Any], dict[str, Any]]] = []
        retained: list[tuple[Any, dict[str, Any]]] = []
        rejected_lumine: list[dict[str, Any]] = []
        rejected_lumine.extend(self._pending_lumine_outcomes)
        self._pending_lumine_outcomes.clear()
        for proposal, meta in self._cached_lumine_proposals:
            source_capture = meta.get("source_screenshot_capture_monotonic_s")
            current_capture = getattr(observation, "captured_at_monotonic_s", None)
            capture_times_valid = (isinstance(source_capture, (int, float)) and
                not isinstance(source_capture, bool) and math.isfinite(float(source_capture)) and
                isinstance(current_capture, (int, float)) and
                not isinstance(current_capture, bool) and math.isfinite(float(current_capture)))
            age_s = (float(current_capture) - float(source_capture)
                     if capture_times_valid else None)
            deadline = meta.get("proposal_deadline_monotonic_s")
            completed_s = meta.get("inference_completed_monotonic_s")
            deadline_valid = (isinstance(deadline, (int, float)) and
                isinstance(completed_s, (int, float)) and
                float(completed_s) <= float(deadline) and time.monotonic() <= float(deadline))
            remaining = self._remaining_gameplay_s(observation)
            fresh = (age_s is not None and 0.0 <= age_s <= _LUMINE_ASYNC_PROPOSAL_MAX_AGE_S and
                deadline_valid and (remaining is None or remaining > 0) and
                meta.get("episode_id") == episode_id and meta.get("scene_id") == scene_id and
                meta.get("gameplay_attempt_id") == self._gameplay_attempt_id and
                bool(getattr(getattr(proposal, "decision", None), "plan", None)))
            if not fresh:
                invalid_reason = ("gameplay_attempt_mismatch" if
                    meta.get("gameplay_attempt_id") != self._gameplay_attempt_id else
                    "episode_or_scene_mismatch" if meta.get("episode_id") != episode_id or
                        meta.get("scene_id") != scene_id else
                    "proposal_timestamp_out_of_order" if age_s is not None and age_s < 0 else
                    "gameplay_deadline_expired" if remaining is not None and remaining <= 0 else
                    "inference_deadline_expired" if not deadline_valid else
                    "expired" if age_s is not None else "capture_timestamp_unavailable")
                rejected_lumine.append({
                    "candidate_source": "lumine2",
                    "proposal_id": meta.get("proposal_id"),
                    "proposal_observation_id": meta.get("observation_id"),
                    "selected": False, "selected_source": None,
                    "reason": invalid_reason,
                    "observation_id": observation_id, "proposal_age_s": age_s})
                continue
            if not self._lumine_proposal_grounded(proposal, observation):
                rejected_lumine.append({
                    "candidate_source": "lumine2",
                    "proposal_id": meta.get("proposal_id"),
                    "proposal_observation_id": meta.get("observation_id"),
                    "selected": "cpu", "reason": "grounding_failure",
                    "observation_id": observation_id, "proposal_age_s": age_s})
                continue
            score_candidate = self._score_lumine_for_execution(proposal, observation)
            try:
                score = float(score_candidate.get("final_score", 0.0) or 0.0)
                if not math.isfinite(score):
                    score_candidate["execution_eligible"] = False
                    score = 0.0
            except (TypeError, ValueError, OverflowError):
                score_candidate["execution_eligible"] = False
                score = 0.0
            score_candidate["final_score"] = score
            score_candidate.setdefault("candidate_id",
                f"lumine:{meta.get('proposal_id') or uuid.uuid4().hex}")
            score_candidate["hard_eligible"] = bool(score_candidate.get("execution_eligible"))
            ranked_lumine.append((score, proposal, meta, score_candidate))
            if score_candidate["hard_eligible"]:
                retained.append((proposal, meta))
        self._cached_lumine_proposals = retained

        hard_eligible_lumine = [row for row in ranked_lumine
            if row[3].get("hard_eligible", False)]
        # Learned rejection and CPU score remain useful evidence, but a fresh
        # grounded Lumine proposal is executed directly at this boundary.
        selected_lumine = max(hard_eligible_lumine, key=lambda row: (
            float(row[2].get("source_screenshot_capture_monotonic_s", float("-inf"))),
            float(row[2].get("started_monotonic_s", 0.0))), default=None)
        choose_lumine = selected_lumine is not None
        selected_proposal_id = (selected_lumine[2].get("proposal_id")
            if selected_lumine is not None and choose_lumine else None)
        winner_source = ("lumine2" if choose_lumine else
            "cpu" if cpu_actions_grounded else "idle")
        if winner_source == "lumine2" and selected_lumine is not None:
            winner_actions = list(getattr(getattr(getattr(selected_lumine[1], "decision", None),
                "plan", None), "actions", ()) or ())
            winner_action = winner_actions[0] if winner_actions else None
            winner_candidate_id = selected_lumine[3].get("candidate_id")
        elif winner_source == "cpu":
            winner_action = cpu_actions[0] if cpu_actions else None
            winner_candidate_id = getattr(cpu_candidate, "candidate_id", None)
        else:
            winner_action = {"action":"wait", "duration":.2}
            winner_candidate_id = None
        for outcome in rejected_lumine:
            self._record_arbitration(observation, {**outcome,
                "selected":False, "selected_source":winner_source,
                "winner_candidate_id":winner_candidate_id, "winner_action":winner_action})
        for score, _proposal, meta, score_row in ranked_lumine:
            selected = meta.get("proposal_id") == selected_proposal_id
            selected_capture = (float(selected_lumine[2].get(
                "source_screenshot_capture_monotonic_s", float("-inf")))
                if selected_lumine is not None else float("-inf"))
            proposal_capture = float(meta.get(
                "source_screenshot_capture_monotonic_s", float("-inf")))
            superseded_reason = ("superseded_by_newer_source_screenshot"
                if proposal_capture < selected_capture else
                "superseded_by_later_proposal_same_source_screenshot")
            reason = (score_row.get("execution_ineligibility_reason")
                if not score_row.get("hard_eligible", True) else
                "selected_direct_fresh_proposal" if selected else
                superseded_reason)
            self._record_arbitration(observation, {
                "candidate_source": "lumine2", "proposal_id": meta.get("proposal_id"),
                "proposal_observation_id": meta.get("observation_id"),
                "candidate_id": score_row.get("candidate_id"),
                "candidate_action": list(getattr(getattr(getattr(_proposal, "decision", None),
                    "plan", None), "actions", ()) or ())[0],
                "selected": selected, "selected_source": winner_source,
                "winner_candidate_id":winner_candidate_id, "winner_action":winner_action,
                "reason": reason,
                "eligible": bool(score_row.get("eligible", True)), "grounded": True,
                "hard_eligible": bool(score_row.get("hard_eligible", False)),
                **({"score_error": score_row["score_error"]}
                    if score_row.get("score_error") else {}),
                "observation_id": observation_id, "proposal_age_s": max(0.0,
                    float(getattr(observation, "captured_at_monotonic_s", now) or now) -
                    float(meta.get("source_screenshot_capture_monotonic_s", now))),
                "proposal_source_capture_s": meta.get(
                    "source_screenshot_capture_monotonic_s"),
                "cpu_candidate_score": cpu_score, "lumine_candidate_score": score,
                "predicted_collision_penalty": score_row.get("predicted_collision_penalty", 0.0),
                "predicted_minimum_clearance_px": score_row.get("predicted_minimum_clearance_px"),
                "rejection_penalty": score_row.get("rejection_penalty")})
        if selected_lumine is not None and choose_lumine:
            score, proposal, meta, score_row = selected_lumine
            candidate_id = str(score_row.get("candidate_id") or
                f"lumine:{meta.get('proposal_id') or uuid.uuid4().hex}")
            trial_id = uuid.uuid4().hex
            context = self._explorer_context()
            register = getattr(self.explorer, "register_external_selection", None)
            if callable(register):
                discard = getattr(self.explorer, "discard_pending_outcome", None)
                if callable(discard):
                    discard()
                register(candidate_id, trial_id, context,
                    float(getattr(getattr(self.explorer, "_last_features", None), "difference", 0.0) or 0.0))
            updated = SimpleNamespace(
                controller_id=getattr(proposal, "controller_id", "lumine2"),
                decision=getattr(proposal, "decision", None), candidate_id=candidate_id,
                candidate_trial_id=trial_id, candidate_context_key=context,
                candidate_scene_id=scene_id,
                episode_id=getattr(proposal, "episode_id", episode_id),
                observation_id=observation_id,
                source_observation_monotonic_s=getattr(observation,
                    "captured_at_monotonic_s", None),
                created_at_monotonic_s=now,
                valid_until_monotonic_s=now + 1.0,
                priority=getattr(proposal, "priority", 0),
                max_observation_age_s=getattr(proposal, "max_observation_age_s", 1.0),
                release_inputs=getattr(proposal, "release_inputs", False),
                request_id=meta.get("request_id"),
                proposal_id=meta.get("proposal_id"),
                source_observation_id=meta.get("observation_id"),
                source_screenshot_capture_monotonic_s=meta.get(
                    "source_screenshot_capture_monotonic_s"),
                inference_started_monotonic_s=meta.get("inference_started_monotonic_s"),
                inference_completed_monotonic_s=meta.get("inference_completed_monotonic_s"),
                arbitration_observation_id=observation_id,
                arbitration_monotonic_s=now,
                lumine_proposal_source_observation_id=meta.get("observation_id"))
            # All eligible proposals were considered at this boundary; consume
            # the winner and discard older valid proposals.
            self._cached_lumine_proposals.clear()
            self._last_selected_source = "lumine2"
            self._last_selected_action = list(getattr(getattr(updated.decision, "plan", None),
                "actions", ()) or ())[0]
            self._last_selected_candidate_id = candidate_id
            self._record_cpu_candidate_outcomes(observation, selected_source="lumine2",
                selected_candidate_id=candidate_id, candidate=cpu_candidate)
            return updated

        if cpu_actions_grounded:
            if cpu_actions:
                self._start_route_progress_for_winner(observation, cpu_actions[0],
                    getattr(cpu_candidate, "candidate_id", None))
            self._record_cpu_candidate_outcomes(observation, selected_source="cpu",
                selected_candidate_id=getattr(cpu_candidate, "candidate_id", None),
                candidate=cpu_candidate)
            self._set_owner("cpu-selection", observation, "continuous_cpu_gameplay")
            self._emit("lumine_cpu.arbitration", {
                "selected": "cpu", "reason": "continuous_cpu_proposal",
                "observation_id": observation_id,
                "cpu_candidate_available": True,
                "lumine_request_pending": self._lumine_task is not None}, observation)
            return self._arbitration_proposal(observation, cpu_candidate, cpu_actions,
                "continuous_cpu_proposal")

        # Keep a physical idle decision while the grounded candidate pool is
        # temporarily empty; the next screenshot will be assessed again.
        self._record_cpu_candidate_outcomes(observation, selected_source="idle",
            selected_candidate_id=None, candidate=cpu_candidate)
        self._set_owner("cpu-selection", observation, "continuous_cpu_idle")
        self._last_selected_action = {"action": "wait", "duration": 0.2}
        return self._proposal("lumine2-cpu-idle", [{"action": "wait", "duration": 0.2}],
                              "no_grounded_cpu_candidate")

    def _cpu_candidate_evidence(self, candidate) -> float:
        """Return the selected CPU candidate's existing exploration score."""
        candidate_id = str(getattr(candidate, "candidate_id", "") or "")
        row = next((item for item in getattr(self.explorer, "last_selection_scores", ()) or ()
                    if isinstance(item, dict) and item.get("candidate_id") == candidate_id), {})
        try:
            score = float(row.get("final_score", 0.0))
            if not math.isfinite(score):
                score = 0.0
        except (TypeError, ValueError):
            score = 0.0
        return score if candidate is not None else float("-inf")

    def _candidate_collision_safe(self, candidate) -> bool:
        candidate_id = str(getattr(candidate, "candidate_id", "") or "")
        row = next((item for item in getattr(self.explorer, "last_selection_scores", ()) or ()
            if isinstance(item, dict) and item.get("candidate_id") == candidate_id), {})
        try:
            risk = float(row.get("predicted_collision_penalty", 0.0) or 0.0)
        except (TypeError, ValueError, OverflowError):
            return False
        return math.isfinite(risk) and risk < float(getattr(
            self.explorer, "collision_risk_threshold", .45))

    def _record_cpu_candidate_outcomes(self, observation, *, selected_source: str,
                                       selected_candidate_id: str | None, candidate=None) -> None:
        candidates = list(getattr(self.explorer, "candidates", ()) or ())
        ranked = list(getattr(self.explorer, "last_selection_scores", ()) or ())
        action_id = getattr(self.explorer, "_action_id", None)
        seen: set[str] = set()
        for row in ranked:
            if not isinstance(row, dict):
                continue
            candidate_id = str(row.get("candidate_id", ""))
            if not candidate_id or candidate_id in seen:
                continue
            seen.add(candidate_id)
            candidate = next((item for index, item in enumerate(candidates)
                if callable(action_id) and str(action_id(index, item)) == candidate_id), None)
            grounded = isinstance(candidate, dict) and self._candidate_grounded(candidate, observation)
            selected = selected_source == "cpu" and candidate_id == selected_candidate_id
            reason = ("selected" if selected and row.get("eligible", True) else
                "selected_eligibility_fallback" if selected else
                "grounding_failure" if not grounded else
                "eligibility_fallback_rejection" if not row.get("eligible", True) else
                "ranking_rejection")
            self._record_arbitration(observation, {
                "candidate_source": "cpu", "candidate_id": candidate_id,
                "candidate_action": candidate, "selected": selected,
                "selected_source": selected_source,
                "reason": reason, "eligible": bool(row.get("eligible", True)),
                "grounded": grounded, "candidate_score": row.get("final_score"),
                "rejection_penalty": row.get("rejection_penalty"),
                "predicted_collision_penalty": row.get("predicted_collision_penalty", 0.0),
                "predicted_minimum_clearance_px": row.get("predicted_minimum_clearance_px"),
                "observation_id": getattr(observation, "observation_id", None),
            })
        selected_actions = list(getattr(getattr(getattr(
            candidate, "decision", None),
            "plan", None), "actions", ()) or ())
        if (selected_source == "cpu" and selected_candidate_id and
                str(selected_candidate_id) not in seen and
                selected_actions):
            action = selected_actions[0]
            self._record_arbitration(observation, {
                "candidate_source": "cpu", "candidate_id": str(selected_candidate_id),
                "candidate_action": action, "selected": True, "selected_source": "cpu",
                "reason": "selected",
                "eligible": True, "grounded": self._candidate_grounded(action, observation),
                "observation_id": getattr(observation, "observation_id", None),
            })

    def _lumine_score_candidate(self, proposal, observation) -> dict[str, Any] | None:
        actions = list(getattr(getattr(getattr(proposal, "decision", None),
            "plan", None), "actions", ()) or ())
        if len(actions) != 1 or not isinstance(actions[0], dict):
            return None
        # Keep the native program intact so scoring and effect attribution see
        # ordered input states, durations, pointer path and combined controls.
        candidate = dict(actions[0])
        steps = candidate.get("steps") or ()
        buttons = [button for step in steps if isinstance(step, dict)
                   for button in (step.get("buttons", ()) or ())]
        points = [(float(step["x"]), float(step["y"])) for step in steps if isinstance(step, dict)
                  and isinstance(step.get("x"), (int, float)) and
                  isinstance(step.get("y"), (int, float))]
        target_key = ""
        if buttons and points:
            targets = (getattr(observation, "visual_results", {}) or {}).get("targets", ())
            x, y = points[-1]
            target = min((row for row in targets if isinstance(row, dict) and
                row.get("visible") is True and row.get("observation_id") ==
                    getattr(observation, "observation_id", None)),
                key=lambda row: math.hypot(x-float(row.get("x", x)), y-float(row.get("y", y))),
                default={})
            target_key = str(target.get("track_id") or target.get("entity_id") or "")
        if target_key:
            candidate["_entity_track_id"] = target_key
        scorer = getattr(self.explorer, "score_external_candidate", None)
        if not callable(scorer):
            return None
        features = getattr(self.explorer, "_last_features", None)
        context = self._explorer_context(features)
        row = scorer(candidate, context)
        direction = self._spatial_direction(candidate)
        if direction is not None:
            name = {(1, 0): "right", (-1, 0): "left",
                (0, 1): "down", (0, -1): "up"}[direction]
            timing_key = self._spatial_timing_key(direction, candidate)
            effect = self._spatial_effect_value(name, timing_key)
            direction_effect = self._spatial_direction_effects.get(name, 0.0)
            timing_effect = (self._spatial_timing_effects.get(timing_key, 0.0)
                if timing_key is not None else 0.0)
            if effect:
                row["causal_effect_preference"] = max(-.25, min(.25,
                    float(row.get("causal_effect_preference", 0.0)) + effect))
                row["final_score"] = float(row.get("final_score", 0.0)) + effect
                row["spatial_action_effect"] = effect
                row["spatial_action_timing_effect"] = timing_effect
        row["candidate_action"] = candidate
        row["context_key"] = context
        row["target_grounding_key"] = target_key
        return row

    def _score_lumine_for_execution(self, proposal, observation) -> dict[str, Any]:
        """Require valid ranking and independently verified collision risk."""
        actions = list(getattr(getattr(getattr(proposal, "decision", None),
            "plan", None), "actions", ()) or ())
        candidate_id = f"lumine:{uuid.uuid4().hex}"
        if len(actions) != 1 or not isinstance(actions[0], dict):
            return {"candidate_id":candidate_id, "final_score":0.0,
                "execution_eligible":False,
                "execution_ineligibility_reason":"invalid_candidate_shape"}
        try:
            score_row = self._lumine_score_candidate(proposal, observation)
        except Exception as exc:
            return {"candidate_id":candidate_id, "final_score":0.0,
                "score_error":f"{type(exc).__name__}: {exc}"[:240],
                "execution_eligible":False,
                "execution_ineligibility_reason":"candidate_scoring_failed"}
        if not isinstance(score_row, dict):
            return {"candidate_id":candidate_id, "final_score":0.0,
                "execution_eligible":False,
                "execution_ineligibility_reason":"candidate_scoring_unavailable"}
        row = dict(score_row)
        try:
            score = float(row["final_score"])
            if not math.isfinite(score):
                raise ValueError("non-finite score")
        except (KeyError, TypeError, ValueError, OverflowError) as exc:
            return {**row, "candidate_id":row.get("candidate_id", candidate_id),
                "final_score":0.0, "score_error":str(exc)[:240],
                "execution_eligible":False,
                "execution_ineligibility_reason":"candidate_score_invalid"}
        risk = row.get("predicted_collision_penalty")
        clearance = row.get("predicted_minimum_clearance_px")
        risk_validated = risk is not None
        if not risk_validated:
            estimator = getattr(self.explorer, "_predicted_collision_risk", None)
            if callable(estimator):
                try:
                    estimate = estimator(actions[0])
                    if isinstance(estimate, (tuple, list)) and estimate:
                        risk = estimate[0]
                        clearance = estimate[1] if len(estimate) > 1 else clearance
                    else:
                        risk = estimate
                    risk_validated = True
                except Exception as exc:
                    row["collision_risk_error"] = f"{type(exc).__name__}: {exc}"[:240]
        try:
            risk = float(risk)
            risk_validated = risk_validated and math.isfinite(risk)
        except (TypeError, ValueError, OverflowError):
            risk = float("inf")
            risk_validated = False
        threshold = float(getattr(self.explorer, "collision_risk_threshold", .45))
        eligible = bool(risk_validated and risk < threshold)
        row.update({"candidate_id":row.get("candidate_id", candidate_id),
            "final_score":score, "predicted_collision_penalty":risk,
            "predicted_minimum_clearance_px":clearance,
            "collision_risk_validated":risk_validated,
            "execution_eligible":eligible,
            "execution_ineligibility_reason":(None if eligible else
                "collision_risk_unavailable" if not risk_validated else
                "predicted_collision_risk")})
        return row

    def _explorer_context(self, features=None) -> str:
        builder = getattr(self.explorer, "_context_key", None)
        if features is None:
            features = getattr(self.explorer, "_last_features", None)
        return str(builder(features) if callable(builder) else "context|active")

    def _record_arbitration(self, observation, outcome: dict[str, Any]) -> None:
        arbitration_observation_id = getattr(observation, "observation_id", None)
        record = {**outcome, "observation_id": arbitration_observation_id,
            "arbitration_observation_id":arbitration_observation_id,
            "arbitration_monotonic_s":time.monotonic()}
        self._last_arbitration_outcomes.append(record)
        # Explorer pools are bounded at 32 actions and at most eight Lumine
        # proposals are retained, so keep a full arbitration boundary here.
        del self._last_arbitration_outcomes[:-48]
        self._emit("lumine_cpu.arbitration", record, observation)

    def _arbitration_proposal(self, observation, candidate, actions, reason, detail=None):
        self._last_selected_source = "cpu"
        self._last_selected_action = actions[0] if actions else None
        self._last_selected_candidate_id = getattr(candidate, "candidate_id", None)
        self._set_owner("cpu-selection", observation, reason)
        self._emit("lumine_cpu.arbitration", {
            "selected": "cpu", "reason": reason, "detail": detail,
            "cpu_candidate_available": bool(actions), "lumine_candidate_available": False,
            "cpu_candidate_actions": actions[:8],
            "candidate_id": getattr(candidate, "candidate_id", None),
            "observation_id": getattr(observation, "observation_id", None)}, observation)
        return self._proposal("lumine2-cpu-arbitration", actions, reason, source=candidate)


def make_lumine2_cpu_policy(config: dict, *, standalone: bool = False) -> Lumine2CPUPolicy:
    # The shared factory keeps endpoint/model/session settings identical across modes.
    lumine = make_lumine2_policy(config)
    seed = int(config.get("seed", 67))
    return Lumine2CPUPolicy(lumine=lumine,
        explorer=AdaptiveExplorer(ExplorerConfig(seed=seed)),
        lifecycle=VisualLifecycleManager(enabled=True), standalone=standalone)


__all__ = ["Lumine2CPUPolicy", "make_lumine2_cpu_policy"]
