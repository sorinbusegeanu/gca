"""CPU lifecycle and recovery assistance for the standalone Lumine 2 policy."""

from __future__ import annotations

import time
import re
from types import SimpleNamespace
from typing import Any

from harnesses.base import Decision
from harnesses.cpu import AdaptiveExplorer, ExplorerConfig
from harnesses.lifecycle import VisualLifecycleManager

from agents.lumine2 import Lumine2Policy, make_lumine2_policy


class Lumine2CPUPolicy:
    """Keep Lumine as gameplay policy and delegate evidenced recovery to CPU."""

    controller_id = "lumine2-cpu"

    def __init__(self, *, lumine: Lumine2Policy, explorer: AdaptiveExplorer,
                 lifecycle: VisualLifecycleManager):
        self.lumine = lumine
        self.explorer = explorer
        self.lifecycle = lifecycle
        self._metrics: dict[str, Any] = {
            "cpu_visual_assessments": 0, "cpu_recovery_takeovers": 0,
            "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0,
            "owner_transitions": [],
        }
        self._owner = "cpu"
        self._active_game = None
        self._lifecycle_keys: set[str] = set()
        self._allow_mouse = False
        self._recovery_started_s: float | None = None
        self._recovery_cooldown_until_s = 0.0
        self._cached_observation_id: str | None = None
        self._cached_proposal = None
        self._cached_candidate = None
        self._ineffective_action_signature: str | None = None
        self._ineffective_action_count = 0
        self._trace_writer = None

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
                "lumine_cpu_owner": self._owner}

    @property
    def agent_id(self) -> str:
        return self.controller_id

    async def activate(self, context) -> None:
        await self.lumine.activate(context)
        await self.explorer.activate(context)
        self.lifecycle.reset()
        controls = context.game.player.controls
        self._lifecycle_keys = set(getattr(controls, "lifecycle_keys", ()) or ())
        self._allow_mouse = bool(getattr(controls, "allow_clicks", True))
        self._active_game = getattr(context, "game", None)
        self._owner = "cpu"
        self._recovery_started_s = None
        self._recovery_cooldown_until_s = 0.0
        self._cached_observation_id = None
        self._cached_proposal = None
        self._cached_candidate = None
        self._ineffective_action_signature = None
        self._ineffective_action_count = 0

    async def finish_episode(self) -> None:
        await self.lumine.finish_episode()
        finish = getattr(self.explorer, "finish_episode", None)
        if callable(finish):
            await finish()
        self.lifecycle.reset()
        self._cached_observation_id = None
        self._cached_proposal = None
        self._cached_candidate = None
        self._recovery_started_s = None

    async def close(self) -> None:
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

    def _visual_progress(self, signal) -> bool:
        if signal is None or not getattr(signal, "new_evidence", False):
            return False
        assessor = getattr(self.explorer, "assessor", None)
        features = getattr(assessor, "last_features", None)
        threshold = float(getattr(getattr(assessor, "extractor", None),
                                  "difference_threshold", .012))
        return bool(features is not None and not getattr(signal, "stagnated", False) and
                    float(getattr(features, "difference", 0.0)) > threshold)

    def _repeated_ineffective_lumine_action(self, observation, signal) -> bool:
        outcome = getattr(observation, "action_outcome", None)
        events = tuple(getattr(outcome, "input_events", ()) or ())
        lumine_dispatched = any(event.get("controller_id") == "lumine2" for event in events)
        if self._visual_progress(signal):
            self._ineffective_action_signature = None
            self._ineffective_action_count = 0
        if not (lumine_dispatched and signal is not None and
                getattr(signal, "new_evidence", False) and getattr(signal, "stagnated", False)):
            return False
        actions = tuple(getattr(outcome, "actions", ()) or ())
        if not actions or all(isinstance(action, dict) and action.get("action") in
                              {"wait", "noop", "skip"} for action in actions):
            return False
        signature = repr(actions) if actions else repr(tuple(
            (event.get("event"), event.get("key"), event.get("button")) for event in events))
        if signature == self._ineffective_action_signature:
            self._ineffective_action_count += 1
        else:
            self._ineffective_action_signature = signature
            self._ineffective_action_count = 1
        return self._ineffective_action_count >= 3

    @staticmethod
    def _has_current_visual_evidence(observation) -> bool:
        return bool(getattr(observation, "visual_frame", None) is not None or
                    getattr(observation, "image_bytes", None) or
                    getattr(observation, "screenshot_path", None))

    def _candidate_grounded(self, action: dict[str, Any], observation) -> bool:
        """Require a current visual target and a public mechanic for CPU takeover."""
        if not isinstance(action, dict) or not self._has_current_visual_evidence(observation):
            return False
        public = getattr(observation, "public_info", None) or {}
        controls = " ".join((str(public.get("controls") or ""),
                             str(public.get("description") or ""))).casefold()
        kind = str(action.get("action", "")).casefold()
        if kind in {"click", "click_hold", "drag", "right_click"}:
            button = str(action.get("button", "left")).casefold()
            button_terms = ("right-click", "right click", "right mouse") if button == "right" else (
                "click", "left mouse", "left-click", "left click")
            has_mechanic = any(term in controls for term in button_terms)
            return has_mechanic and all(key in action for key in ("x", "y"))
        if kind in {"press_key", "set_keys", "press_keys"}:
            keys = action.get("keys", ()) if kind != "press_key" else (action.get("key"),)
            keys = tuple(str(key).casefold() for key in keys if key)
            if not keys:
                return False
            aliases = {"arrowup": ("up", "arrowup", "arrow up"),
                "arrowdown": ("down", "arrowdown", "arrow down"),
                "arrowleft": ("left", "arrowleft", "arrow left"),
                "arrowright": ("right", "arrowright", "arrow right"),
                "space": ("space", "spacebar"), "enter": ("enter", "return")}
            gameplay_terms = ("move", "dig", "build", "attack", "fire", "shoot", "start",
                "restart", "jump", "steer", "turn", "boost", "select", "confirm", "use")
            clauses = re.split(r"[.;\n]", controls)
            for key in keys:
                names = aliases.get(key, (key,))
                if not any(any(re.search(rf"\b{re.escape(name)}\b", clause)
                               for name in names) and
                           any(term in clause for term in gameplay_terms)
                           for clause in clauses):
                    return False
            return True
        return False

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

    async def _monitor(self, observation):
        observation_id = getattr(observation, "observation_id", None)
        if observation_id is not None and observation_id == self._cached_observation_id:
            return self._cached_proposal

        try:
            await self.explorer.decide(observation, select_action=False)
            signal = getattr(self.explorer, "_last_signal", None)
            features = getattr(getattr(self.explorer, "assessor", None), "last_features", None)
            self.metrics["cpu_visual_assessments"] += int(bool(
                signal is not None and getattr(signal, "new_evidence", False)))
            lifecycle = self._build_lifecycle_decision(observation, features)
        except Exception as exc:
            self._emit("lumine_cpu.assessment", {
                "state": "error", "profile": "lumine2-cpu",
                "observation_id": observation_id,
                "source_observation_id": observation_id,
                "error_type": type(exc).__name__, "error": str(exc),
            }, observation)
            raise
        repeated_ineffective = self._repeated_ineffective_lumine_action(observation, signal)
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

        if lifecycle.state != "active" and lifecycle.control_required:
            changed = self._set_owner("cpu-lifecycle", observation,
                                      f"lifecycle_{lifecycle.state}")
            actions = [dict(lifecycle.action)] if lifecycle.action else []
            if changed:
                self.metrics["cpu_lifecycle_takeovers"] += 1
            proposal = self._proposal("lumine2-cpu-lifecycle", actions,
                "; ".join(lifecycle.evidence) or f"lifecycle state: {lifecycle.state}",
                release_inputs=changed or lifecycle.action is not None)
        elif lifecycle.state == "active":
            select_candidate = getattr(self.explorer, "select_from_assessment", None)
            cpu_candidate = select_candidate(observation) if callable(select_candidate) else None
            self._cached_candidate = cpu_candidate
            now = float(getattr(observation, "t", 0.0))
            progress = self._visual_progress(signal)
            if self._recovery_started_s is not None:
                expired = now - self._recovery_started_s >= VisualLifecycleManager.OWNERSHIP_LIMIT_S
                if progress or expired:
                    reason = "visible_progress" if progress else "ownership_watchdog"
                    self._recovery_started_s = None
                    self._recovery_cooldown_until_s = now + VisualLifecycleManager.OWNERSHIP_LIMIT_S
                    self.metrics["cpu_recovery_returns"] += 1
                    self._set_owner("lumine2", observation, reason)
                else:
                    actions = [dict(action) for action in getattr(getattr(
                        getattr(cpu_candidate, "decision", None), "plan", None), "actions", ())]
                    if actions and all(self._candidate_grounded(action, observation) for action in actions):
                        candidate_grounded = True
                        proposal = self._cpu_recovery_proposal(observation,
                            reason="recovery_window_active", release_inputs=False,
                            selected=cpu_candidate)
                    else:
                        self._recovery_started_s = None
                        self._set_owner("lumine2", observation, "recovery_no_longer_justified")

            signal_stagnated = bool(signal is not None and getattr(signal, "new_evidence", False)
                                    and getattr(signal, "stagnated", False))
            recovery_trigger = repeated_ineffective
            candidate_actions = [dict(action) for action in getattr(getattr(
                getattr(cpu_candidate, "decision", None), "plan", None), "actions", ())]
            candidate_grounded = bool(candidate_actions) and all(
                self._candidate_grounded(action, observation) for action in candidate_actions)
            if (proposal is None and self._recovery_started_s is None and
                    recovery_trigger and candidate_grounded and
                    now >= self._recovery_cooldown_until_s):
                self._recovery_started_s = now
                self.metrics["cpu_recovery_takeovers"] += 1
                self._set_owner("cpu-recovery", observation,
                    "repeated_ineffective_input")
                proposal = self._cpu_recovery_proposal(observation,
                    reason="repeated_ineffective_action", release_inputs=True, selected=cpu_candidate)
            elif proposal is None and self._recovery_started_s is None:
                self._set_owner("lumine2", observation, "active_gameplay_confirmed")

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
                "stagnated": bool(getattr(signal, "stagnated", False)),
                "new_evidence": bool(getattr(signal, "new_evidence", False)),
                "takeover_requires_failed_lumine_action": lifecycle.state == "active",
                "lumine_failure_observations": self._ineffective_action_count,
                "cpu_action_grounded": candidate_grounded,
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
                "stagnated": bool(getattr(signal, "stagnated", False)),
                "new_evidence": bool(getattr(signal, "new_evidence", False)),
            }
            self._emit("lumine_cpu.assessment", payload, observation)
            self._emit("cpu.visual_assessment", payload, observation)
        self._cached_observation_id = observation_id
        self._cached_proposal = proposal
        return proposal

    def _cpu_recovery_proposal(self, observation, *, reason: str, release_inputs: bool,
                               selected=None):
        selected = selected or self._cached_candidate
        if selected is None:
            select_candidate = getattr(self.explorer, "select_from_assessment", None)
            selected = select_candidate(observation) if callable(select_candidate) else None
        actions = [dict(action) for action in getattr(
            getattr(getattr(selected, "decision", None), "plan", None), "actions", ())]
        if not actions:
            actions = [{"action": "wait", "duration": 0.2, "release_inputs": release_inputs}]
        self._emit("lumine_cpu.recovery", {
            "state": "selected", "reason": reason,
            "actions": actions, "observation_id": observation.observation_id,
            "controls_source": "public_game_controls",
        }, observation)
        return self._proposal("lumine2-cpu-recovery", actions, reason,
                              release_inputs=release_inputs, source=selected)

    async def decide_cpu_while_lumine_pending(self, observation):
        """Assess this fresh frame while the sequential Lumine HTTP call is pending."""
        return await self._monitor(observation)

    async def decide(self, observation):
        cpu_proposal = await self._monitor(observation)
        if cpu_proposal is not None:
            return cpu_proposal
        self._set_owner("lumine2", observation, "lumine_gameplay_policy_selected")
        cpu_candidate = self._cached_candidate
        cpu_actions = [dict(action) for action in getattr(
            getattr(getattr(cpu_candidate, "decision", None), "plan", None), "actions", ())]
        cpu_actions_grounded = bool(cpu_actions) and all(
            self._candidate_grounded(action, observation) for action in cpu_actions)
        try:
            lumine_proposal = await self.lumine.decide(observation)
        except Exception as exc:
            if cpu_actions_grounded:
                return self._arbitration_proposal(observation, cpu_candidate, cpu_actions,
                    "lumine_unavailable", f"{type(exc).__name__}: {exc}")
            self._emit("lumine_cpu.arbitration", {"selected": "lumine2",
                "reason": "lumine_unavailable_no_cpu_candidate", "cpu_candidate_available": False},
                observation)
            raise

        lumine_actions = list(getattr(getattr(getattr(lumine_proposal, "decision", None),
            "plan", None), "actions", ()) or ())
        if not lumine_actions and cpu_actions_grounded:
            return self._arbitration_proposal(observation, cpu_candidate, cpu_actions,
                "lumine_empty_response")
        self._emit("lumine_cpu.arbitration", {
            "selected": "lumine2", "reason": "normal_gameplay" if lumine_actions else
                "lumine_empty_no_cpu_candidate", "cpu_candidate_available": bool(cpu_actions),
            "lumine_candidate_available": bool(lumine_actions),
            "cpu_candidate_actions": cpu_actions[:8],
            "lumine_candidate_actions": lumine_actions[:8],
            "observation_id": getattr(observation, "observation_id", None)}, observation)
        return lumine_proposal

    def _arbitration_proposal(self, observation, candidate, actions, reason, detail=None):
        self._set_owner("cpu-arbitration", observation, reason)
        self._emit("lumine_cpu.arbitration", {
            "selected": "cpu", "reason": reason, "detail": detail,
            "cpu_candidate_available": bool(actions), "lumine_candidate_available": False,
            "cpu_candidate_actions": actions[:8],
            "candidate_id": getattr(candidate, "candidate_id", None),
            "observation_id": getattr(observation, "observation_id", None)}, observation)
        return self._proposal("lumine2-cpu-arbitration", actions, reason, source=candidate)


def make_lumine2_cpu_policy(config: dict) -> Lumine2CPUPolicy:
    # The shared factory keeps endpoint/model/session settings identical across modes.
    lumine = make_lumine2_policy(config)
    seed = int(config.get("seed", 67))
    return Lumine2CPUPolicy(lumine=lumine,
        explorer=AdaptiveExplorer(ExplorerConfig(seed=seed)),
        lifecycle=VisualLifecycleManager(enabled=True))


__all__ = ["Lumine2CPUPolicy", "make_lumine2_cpu_policy"]
