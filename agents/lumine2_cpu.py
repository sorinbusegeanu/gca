"""CPU lifecycle and recovery assistance for the standalone Lumine 2 policy."""

from __future__ import annotations

import asyncio
import time
import re
import math
import hashlib
import uuid
from types import SimpleNamespace
from typing import Any

from harnesses.base import Decision
from harnesses.cpu import AdaptiveExplorer, ExplorerConfig
from harnesses.cpu.tracking import AutonomousObjectTracker
from harnesses.lifecycle import VisualLifecycleManager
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
        self._allowed_keys: set[str] = set()
        self._lifecycle_keys: set[str] = set()
        self._allow_mouse = False
        self._trace_writer = None
        self._lumine_task: asyncio.Task | None = None
        self._lumine_task_meta: dict[str, Any] | None = None
        self._lumine_last_submitted_observation_id: str | None = None
        self._cached_lumine_proposals: list[tuple[Any, dict[str, Any]]] = []
        self._decision_lifecycle: dict[str, Any] = {"state": "unknown"}
        self._last_selected_source = "cpu"
        self._last_selected_action = None
        self._last_arbitration_outcomes: list[dict[str, Any]] = []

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
        self._lumine_task = None
        self._lumine_task_meta = None
        self._lumine_last_submitted_observation_id = None
        self._cached_lumine_proposals.clear()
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
            self._lumine_task = None
            self._lumine_task_meta = None
        await self.lumine.finish_episode()
        finish = getattr(self.explorer, "finish_episode", None)
        if callable(finish):
            await finish()
        self.lifecycle.reset()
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
        self._lumine_last_submitted_observation_id = None
        self._cached_lumine_proposals.clear()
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
        grounded_rows = []
        for row in ranked:
            if not isinstance(row, dict):
                continue
            candidate_id = str(row.get("candidate_id", ""))
            candidate = next((item for index, item in enumerate(candidates)
                if str(self.explorer._action_id(index, item)) == candidate_id), None)
            if not isinstance(candidate, dict) or not self._candidate_grounded(candidate, observation):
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
                candidate_trial_id=(getattr(selected, "candidate_trial_id", None) if same_candidate else None),
                candidate_context_key=(getattr(selected, "candidate_context_key", None) if same_candidate else None),
                candidate_scene_id=getattr(selected, "candidate_scene_id", None),
                release_inputs=(getattr(selected, "release_inputs", False) if same_candidate else False),
            )
        return None

    def _lumine_proposal_grounded(self, proposal, observation) -> bool:
        """Revalidate delayed native Lumine slices against current controls/targets."""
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
                return math.hypot(x - tx, y - ty) <= radius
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

    def _update_visual_mouse_targets(self, observation) -> None:
        """Track current moving objects for explicitly described mouse-aim controls."""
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
        if not aim_and_fire or frame is None:
            return
        image_factory = getattr(frame, "rgb_image", None)
        if not callable(image_factory):
            return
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
            return
        targets = []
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
            self._update_visual_mouse_targets(observation)
            await self.explorer.decide(observation, select_action=False)
            diagnostics = getattr(self.explorer, "last_visual_candidate_diagnostics", None)
            if isinstance(diagnostics, dict):
                diagnostics["source_observation_id"] = observation_id
            signal = getattr(self.explorer, "_last_signal", None)
            features = getattr(getattr(self.explorer, "assessor", None), "last_features", None)
            self.metrics["cpu_visual_assessments"] += int(bool(
                signal is not None and getattr(signal, "new_evidence", False)))
            lifecycle = self._build_lifecycle_decision(observation, features)
            self._decision_lifecycle = {"state": str(lifecycle.state),
                "transition": (str(lifecycle.transition) if lifecycle.transition else None),
                "observation_id": observation_id}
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
                    "selected": "cpu", "reason": "lifecycle_invalidated"})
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

    async def decide(self, observation, *, submit_lumine: bool = True):
        cpu_proposal = await self._monitor(observation)
        self._last_selected_source = "cpu"
        self._last_selected_action = None
        self._last_selected_candidate_id = None
        self._last_arbitration_outcomes = []
        if cpu_proposal is not None:
            lifecycle_actions = getattr(getattr(getattr(cpu_proposal, "decision", None),
                "plan", None), "actions", ()) or ()
            self._last_selected_action = lifecycle_actions[0] if lifecycle_actions else None
            self._last_selected_candidate_id = getattr(cpu_proposal, "candidate_id", None)
            return cpu_proposal
        cpu_candidate = self._candidate_for_observation(observation)
        cpu_actions = [dict(action) for action in getattr(
            getattr(getattr(cpu_candidate, "decision", None), "plan", None), "actions", ())]
        cpu_actions_grounded = bool(cpu_actions) and all(
            self._candidate_grounded(action, observation) for action in cpu_actions)
        observation_id = getattr(observation, "observation_id", None)
        episode_id = getattr(observation, "episode_id", None)
        scene_id = getattr(observation, "scene_id", None)
        now = time.monotonic()

        # Completed model actions join the same scored pool as CPU candidates.
        # Keep losing proposals for later boundaries while their screenshot and
        # target grounding remain current.
        response_meta = self._lumine_task_meta
        if self._lumine_task is not None and self._lumine_task.done():
            task = self._lumine_task
            self._lumine_task = None
            self._lumine_task_meta = None
            try:
                lumine_proposal = task.result()
            except Exception as exc:
                self._record_arbitration(observation, {
                    "selected": "cpu", "reason": "inference_failed",
                    "detail": f"{type(exc).__name__}: {exc}"[:300],
                    "observation_id": observation_id})
            else:
                response_meta = dict(response_meta or {})
                response_meta["completed_monotonic_s"] = now
                response_meta["proposal_id"] = str(response_meta.get("observation_id") or uuid.uuid4().hex)
                actions = list(getattr(getattr(getattr(lumine_proposal, "decision", None),
                    "plan", None), "actions", ()) or ())
                valid_empty = bool((getattr(getattr(lumine_proposal, "decision", None),
                    "provider_metadata", {}) or {}).get("lumine_valid_empty_action"))
                if not actions:
                    self._record_arbitration(observation, {
                        "proposal_id": response_meta["proposal_id"],
                        "proposal_observation_id": response_meta.get("observation_id"),
                        "selected": "cpu", "reason": "empty_action" if valid_empty else
                            "malformed_empty_proposal", "valid_empty_action": valid_empty})
                else:
                    self._cached_lumine_proposals.append((lumine_proposal, response_meta))
                    self._cached_lumine_proposals = self._cached_lumine_proposals[-8:]

        cpu_score = self._cpu_candidate_evidence(cpu_candidate)
        ranked_lumine: list[tuple[float, Any, dict[str, Any], dict[str, Any]]] = []
        retained: list[tuple[Any, dict[str, Any]]] = []
        for proposal, meta in self._cached_lumine_proposals:
            age_s = max(0.0, now - float(meta.get("completed_monotonic_s", now)))
            fresh = (age_s <= _LUMINE_ASYNC_PROPOSAL_MAX_AGE_S and
                meta.get("episode_id") == episode_id and meta.get("scene_id") == scene_id and
                bool(getattr(getattr(proposal, "decision", None), "plan", None)))
            if not fresh:
                self._record_arbitration(observation, {
                    "proposal_id": meta.get("proposal_id"),
                    "proposal_observation_id": meta.get("observation_id"),
                    "selected": "cpu", "reason": "expired",
                    "observation_id": observation_id, "proposal_age_s": age_s})
                continue
            if not self._lumine_proposal_grounded(proposal, observation):
                self._record_arbitration(observation, {
                    "proposal_id": meta.get("proposal_id"),
                    "proposal_observation_id": meta.get("observation_id"),
                    "selected": "cpu", "reason": "grounding_failure",
                    "observation_id": observation_id, "proposal_age_s": age_s})
                continue
            score_candidate = self._lumine_score_candidate(proposal, observation)
            if score_candidate is None:
                self._record_arbitration(observation, {
                    "proposal_id": meta.get("proposal_id"),
                    "proposal_observation_id": meta.get("observation_id"),
                    "selected": "cpu", "reason": "unsupported_candidate",
                    "observation_id": observation_id, "proposal_age_s": age_s})
                continue
            score = score_candidate["final_score"]
            if not score_candidate.get("eligible", True):
                self._record_arbitration(observation, {
                    "proposal_id": meta.get("proposal_id"),
                    "proposal_observation_id": meta.get("observation_id"),
                    "selected": "cpu", "reason": "ranking_rejection",
                    "observation_id": observation_id, "proposal_age_s": age_s,
                    "lumine_candidate_score": score,
                    "rejection_penalty": score_candidate.get("rejection_penalty")})
                retained.append((proposal, meta))
                continue
            ranked_lumine.append((score, proposal, meta, score_candidate))
            retained.append((proposal, meta))
        self._cached_lumine_proposals = retained

        selected_lumine = max(ranked_lumine, key=lambda row: row[0], default=None)
        if selected_lumine is not None and (
                not cpu_actions_grounded or selected_lumine[0] > cpu_score):
            score, proposal, meta, score_row = selected_lumine
            candidate_id = str(score_row["candidate_id"])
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
                lumine_proposal_source_observation_id=meta.get("observation_id"))
            self._cached_lumine_proposals = [row for row in self._cached_lumine_proposals
                if row[1].get("proposal_id") != meta.get("proposal_id")]
            self._last_selected_source = "lumine2"
            self._last_selected_action = list(getattr(getattr(updated.decision, "plan", None),
                "actions", ()) or ())[0]
            self._last_selected_candidate_id = candidate_id
            self._record_arbitration(observation, {
                "proposal_id": meta.get("proposal_id"),
                "proposal_observation_id": meta.get("observation_id"),
                "selected": "lumine2", "reason": "highest_comparable_score",
                "observation_id": observation_id, "proposal_age_s": max(0.0,
                    now - float(meta.get("completed_monotonic_s", now))),
                "cpu_candidate_score": cpu_score, "lumine_candidate_score": score,
                "candidate_id": candidate_id})
            return updated
        selected_proposal_id = (selected_lumine[2].get("proposal_id")
                                if selected_lumine is not None and
                                (not cpu_actions_grounded or selected_lumine[0] > cpu_score)
                                else None)
        for score, _proposal, meta, score_row in ranked_lumine:
            if meta.get("proposal_id") == selected_proposal_id:
                continue
            self._record_arbitration(observation, {
                "proposal_id": meta.get("proposal_id"),
                "proposal_observation_id": meta.get("observation_id"),
                "selected": "cpu", "reason": "ranking_rejection",
                "observation_id": observation_id,
                "proposal_age_s": max(0.0, now - float(meta.get("completed_monotonic_s", now))),
                "cpu_candidate_score": cpu_score, "lumine_candidate_score": score,
                "candidate_id": score_row.get("candidate_id")})

        # Serialize requests and submit each screenshot index at most once.
        # The observation carries the adapter's unacknowledged physical action
        # history snapshot, so Lumine history remains independent of proposals.
        if (submit_lumine and self._lumine_task is None and cpu_proposal is None and
                observation_id is not None and
                observation_id != self._lumine_last_submitted_observation_id):
            self._lumine_last_submitted_observation_id = observation_id
            self._lumine_task_meta = {
                "observation_id": observation_id, "episode_id": episode_id,
                "scene_id": scene_id, "started_monotonic_s": now,
            }
            self._lumine_task = asyncio.create_task(self.lumine.decide(observation))

        if cpu_actions_grounded:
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

    def _lumine_score_candidate(self, proposal, observation) -> dict[str, Any] | None:
        actions = list(getattr(getattr(getattr(proposal, "decision", None),
            "plan", None), "actions", ()) or ())
        if len(actions) != 1 or not isinstance(actions[0], dict):
            return None
        steps = actions[0].get("steps") or ()
        keys = sorted({str(key).casefold() for step in steps if isinstance(step, dict)
                       for key in step.get("keys", ()) or ()})
        buttons = sorted({str(button).casefold() for step in steps if isinstance(step, dict)
                          for button in step.get("buttons", ()) or ()})
        wheels = [int(step.get("wheel", 0) or 0) for step in steps if isinstance(step, dict)]
        points = [(float(step["x"]), float(step["y"])) for step in steps if isinstance(step, dict)
                  and isinstance(step.get("x"), (int, float)) and
                  isinstance(step.get("y"), (int, float))]
        dx = sum(_sign(step.get("dx")) for step in steps if isinstance(step, dict))
        dy = sum(_sign(step.get("dy")) for step in steps if isinstance(step, dict))
        if len(points) > 1:
            dx += _sign(points[-1][0] - points[0][0])
            dy += _sign(points[-1][1] - points[0][1])
        if keys:
            candidate = {"action": "press_keys", "keys": keys}
        elif buttons:
            candidate = {"action": "click_hold", "button": buttons[0],
                "x": points[-1][0] if points else 0.0,
                "y": points[-1][1] if points else 0.0, "coordinate_space": "pixels"}
        elif any(wheels):
            candidate = {"action": "scroll", "delta_y": sum(wheels)}
        else:
            candidate = {"action": "mouse_move", "dx": _sign(dx), "dy": _sign(dy)}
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
        semantic = "|".join((",".join(keys), ",".join(buttons),
                             f"{_sign(dx)}:{_sign(dy)}", str(_sign(sum(wheels))), target_key))
        digest = hashlib.sha256(semantic.encode("utf-8")).hexdigest()[:16]
        candidate["_candidate_key"] = f"lumine-native:{digest}"
        scorer = getattr(self.explorer, "score_external_candidate", None)
        if not callable(scorer):
            return None
        features = getattr(self.explorer, "_last_features", None)
        context = self._explorer_context(features)
        row = scorer(candidate, context)
        row["candidate_action"] = candidate
        row["context_key"] = context
        row["target_grounding_key"] = target_key
        return row

    def _explorer_context(self, features=None) -> str:
        builder = getattr(self.explorer, "_context_key", None)
        if features is None:
            features = getattr(self.explorer, "_last_features", None)
        return str(builder(features) if callable(builder) else "context|active")

    def _record_arbitration(self, observation, outcome: dict[str, Any]) -> None:
        record = {**outcome, "observation_id": getattr(observation, "observation_id", None)}
        self._last_arbitration_outcomes.append(record)
        del self._last_arbitration_outcomes[:-16]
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
