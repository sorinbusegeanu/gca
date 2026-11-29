"""Asynchronous strategic guidance layered over the shared CPU explorer.

The VLM never executes browser inputs. It returns a one-step candidate action and
durable strategic guidance; arbitration and the GGA ActionExecutor remain in the
benchmark runtime.
"""

from __future__ import annotations

import asyncio
import json
import math
import re
import time
import uuid
from dataclasses import replace
from pathlib import Path
from typing import Any

from harnesses.actions import ActionContract, ActionPlan, PLAYWRIGHT_KEYS
from harnesses.base import Decision, GameKnowledge, HarnessContext, HarnessObservation, KnowledgeFact
from harnesses.cpu import AdaptiveExplorer, ExplorerConfig
from harnesses.runtime import (ControllerProposal, StrategicGuidance,
                               StrategicProposal, StrategicRequest)
from harnesses.vlm import VLMConfig, VLMHarness
from harnesses.macros import ActionProgramError, CompiledActionProgram, compile_action_program
from harnesses.vlm.temporal_memory import TemporalVisualMemory


GUIDANCE_MAX_AGE_S = 30.0
IMMEDIATE_MAX_AGE_S = 1.0
REQUEST_DEADLINE_S = 90.0

GUIDANCE_INSTRUCTIONS = """This is an asynchronous strategy request. Keep playing from the current screen.
Choose the immediate action using the normal computer_use action. In its required `note`
field, return compact JSON with this model-independent shape:
{"guidance":{"scene_interpretation":"...","immediate_objective":"...","discovered_mechanics":["..."],"preferred_actions":["candidate-id"],"ineffective_actions":["candidate-id"],"recommended_trial_duration_s":0.2,"rationale":"...","scene_dependent":true},"action_program":null}
You may instead set action_program to {"source":"tap ArrowRight 2; hold ArrowUp+Space 600","scene_dependent":true}.
Use only candidate IDs supplied in the user context. The note must be JSON, not prose.
Action programs are optional. Use them only for a short coherent sequence directly supported
by the current screen. The runtime validates controls, coordinates, duration and freshness.
Coordinate-based programs must be scene-dependent. Prefer null when no sequence is useful.
Do not claim objective progress unless it is visibly supported."""

MACRO_FIRST_INSTRUCTIONS = """This is an asynchronous macro-first gameplay request. Inspect the current screenshot, recent visual history, prior executed actions/effects, public game brief and controls, viewport dimensions, remaining time, and supplied CPU action candidates.
Return JSON in the tool note using exactly this contract:
{"mode":"macro","action_program":{"source":"tap ArrowRight 2; wait 500","scene_dependent":true},"reason":"...","guidance":{"scene_interpretation":"...","immediate_objective":"...","discovered_mechanics":[],"preferred_actions":[],"ineffective_actions":[],"recommended_trial_duration_s":0.2,"rationale":"...","scene_dependent":true}}
or {"mode":"cpu","action_program":null,"reason":"why no safe or useful macro is supported","guidance":{...same fields...}}.
Choose macro mode with a short executable program addressing the visible immediate objective whenever justified. Choose CPU mode only when no safe/helpful program is supported and explain why.
DSL: tap KEY [COUNT [INTERVAL_MS]]; hold KEYS DURATION_MS; click X Y [BUTTON]; move X Y; drag X1 Y1 X2 Y2 DURATION_MS [BUTTON]; wait DURATION_MS. Commands are semicolon-separated. Keys must be documented controls. Coordinates use current screenshot pixels. Repeated taps default to 200 ms from one key-down to the next; programs are limited to five seconds including repeat intervals. Coordinate actions require scene_dependent=true.
The computer_use action itself must be wait. Use public controls and visible evidence only; never evaluator-only state."""

V5_RESPONSE_SCHEMA: dict[str, Any] = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "action": {"type": "string", "enum": ["wait"]},
        "mode": {"type": "string", "enum": ["macro", "cpu"]},
        "scene_interpretation": {"type": "string"},
        "objective": {"type": "string"},
        "sub_objective": {"type": "string"},
        "progress_evidence": {"type": "string"},
        "mechanics": {"type": "array", "items": {"type": "string"}},
        "landmarks": {"type": "array", "items": {"type": "string"}},
        "action_assessment": {"type": "string"},
        "confidence": {"type": "number", "minimum": 0, "maximum": 1},
        "provenance": {"type": "string"},
        "program": {"type": "object", "additionalProperties": False,
            "properties": {
                "source": {"type": "string"}, "scene_dependent": {"type": "boolean"},
                "applicability": {"type": "string"},
                "max_age_s": {"type": "number", "minimum": 0, "maximum": 30},
            }, "required": ["source", "scene_dependent", "applicability", "max_age_s"]},
        "reason": {"type": "string"},
    }, "required": ["action", "mode", "scene_interpretation", "objective", "sub_objective",
        "progress_evidence", "mechanics", "landmarks", "action_assessment", "confidence",
        "provenance", "program", "reason"],
}

V5_INSTRUCTIONS = """Maintain a persistent strategy from supplied history. Update objective, current sub-objective, mechanics, landmarks and progress only from visible evidence; state uncertainty with confidence and provenance. Assess actual prior inputs and consequences, never proposed-but-unexecuted actions. Return mode=macro with an executable program only when it advances the sub-objective and remains applicable to this visual context. Otherwise return mode=cpu with an empty program source and explain why. Output one object matching this dedicated response shape (not in note): {"action":"wait","mode":"macro|cpu","scene_interpretation":"...","objective":"...","sub_objective":"...","progress_evidence":"...","mechanics":["..."],"landmarks":["..."],"action_assessment":"...","confidence":0.0,"provenance":"...","program":{"source":"tap ArrowRight 2","scene_dependent":true,"applicability":"...","max_age_s":30},"reason":"..."}. Include every field. Use mode=cpu with program.source="" when no macro is warranted. DSL: tap KEY [COUNT [INTERVAL_MS]], hold KEYS DURATION_MS, click X Y [BUTTON], move X Y, drag X1 Y1 X2 Y2 DURATION_MS [BUTTON], wait DURATION_MS. Separate commands with semicolons. Maximum five seconds including repeat intervals. Use documented controls and current-screen coordinates. Choose max_age_s with inference latency in mind: keyboard-only programs that remain safe across the same scene should normally allow up to 30 seconds; coordinate programs should use a short limit and are invalidated by relevant scene changes. Use the five-second horizon for a coherent sequence when justified by game mechanics. Never use evaluator-only state."""


def parse_guidance(value: Any) -> StrategicGuidance:
    """Normalize the shared JSON-in-note response across canonical and Qwen codecs."""
    if not isinstance(value, str):
        raise ValueError("model response did not contain a guidance note")
    text = value.strip()
    if text.startswith("GUIDANCE_JSON:"):
        text = text[len("GUIDANCE_JSON:"):].strip()
    if text.startswith("```json") and text.endswith("```"):
        text = text[7:-3].strip()
    raw = json.loads(text)
    if isinstance(raw, dict) and isinstance(raw.get("guidance"), dict):
        raw = raw["guidance"]
    if not isinstance(raw, dict):
        raise ValueError("guidance must be a JSON object")
    def strings(name: str) -> tuple[str, ...]:
        items = raw.get(name, [])
        if not isinstance(items, list) or any(not isinstance(item, str) for item in items):
            raise ValueError(f"guidance.{name} must be a list of strings")
        return tuple(items)
    duration = raw.get("recommended_trial_duration_s")
    if duration is not None:
        if isinstance(duration, bool):
            raise ValueError("recommended trial duration must be numeric")
        duration = float(duration)
        if not math.isfinite(duration) or duration <= 0 or duration > 10:
            raise ValueError("recommended trial duration must be in (0, 10]")
    scene = raw.get("scene_interpretation", "")
    objective = raw.get("immediate_objective", "")
    rationale = raw.get("rationale", "")
    if not all(isinstance(item, str) for item in (scene, objective, rationale)):
        raise ValueError("guidance text fields must be strings")
    scene_dependent = raw.get("scene_dependent", True)
    if not isinstance(scene_dependent, bool):
        raise ValueError("guidance.scene_dependent must be a boolean")
    return StrategicGuidance(
        scene_interpretation=scene[:1000], immediate_objective=objective[:500],
        discovered_mechanics=strings("discovered_mechanics")[:16],
        preferred_actions=strings("preferred_actions")[:16],
        ineffective_actions=strings("ineffective_actions")[:16],
        recommended_trial_duration_s=duration, rationale=rationale[:1000],
        scene_dependent=scene_dependent,
    )


def parse_strategic_response(value: Any) -> tuple[StrategicGuidance, str | None, bool | None]:
    """Decode shared guidance plus optional DSL source from the provider-neutral note."""
    if not isinstance(value, str):
        raise ValueError("model response did not contain a strategic response note")
    text = value.strip()
    if text.startswith("GUIDANCE_JSON:"):
        text = text[len("GUIDANCE_JSON:"):].strip()
    if text.startswith("```json") and text.endswith("```"):
        text = text[7:-3].strip()
    raw = json.loads(text)
    if not isinstance(raw, dict):
        raise ValueError("strategic response must be a JSON object")
    guidance = parse_guidance(json.dumps(raw.get("guidance", raw)))
    program = raw.get("action_program")
    if program is None:
        return guidance, None, None
    if isinstance(program, str):
        return guidance, program, None
    if not isinstance(program, dict):
        raise ValueError("action_program must be null, a source string, or an object")
    source = program.get("source", program.get("program"))
    if not isinstance(source, str):
        raise ValueError("action_program.source must be a string")
    dependent = program.get("scene_dependent")
    if dependent is not None and not isinstance(dependent, bool):
        raise ValueError("action_program.scene_dependent must be a boolean")
    return guidance, source, dependent


def parse_macro_first_response(value: Any) -> tuple[str, StrategicGuidance, str | None, bool | None, str]:
    """Validate the explicit V4.1 macro-vs-CPU response contract."""
    if not isinstance(value, str):
        raise ValueError("model response did not contain a macro-first note")
    text = value.strip()
    if text.startswith("GUIDANCE_JSON:"):
        text = text[len("GUIDANCE_JSON:"):].strip()
    if text.startswith("```json") and text.endswith("```"):
        text = text[7:-3].strip()
    raw = json.loads(text)
    if not isinstance(raw, dict) or raw.get("mode") not in {"macro", "cpu"}:
        raise ValueError("response mode must be macro or cpu")
    mode, reason, program = raw["mode"], raw.get("reason"), raw.get("action_program")
    if not isinstance(reason, str) or not reason.strip():
        raise ValueError("response reason must be non-empty")
    if mode == "macro":
        if not isinstance(program, dict) or not isinstance(program.get("source"), str) or not program["source"].strip():
            raise ValueError("macro mode requires a non-empty action_program.source")
        dependent = program.get("scene_dependent")
        if not isinstance(dependent, bool):
            raise ValueError("macro action_program requires boolean scene_dependent")
        source = program["source"]
    else:
        if program is not None:
            raise ValueError("cpu mode requires action_program=null")
        source, dependent = None, None
    guidance = raw.get("guidance")
    if not isinstance(guidance, dict):
        raise ValueError("guidance must be an object")
    return mode, parse_guidance(json.dumps(guidance)), source, dependent, reason.strip()


def validate_v5_response(value: Any) -> dict[str, Any]:
    """Deterministic validation shared by all provider encodings for V5 responses."""
    if not isinstance(value, dict):
        raise ValueError("structured response is missing")
    required = set(V5_RESPONSE_SCHEMA["required"])
    if set(value) != required:
        raise ValueError("structured response fields do not match V5 contract")
    if value["action"] != "wait" or value["mode"] not in {"macro", "cpu"}:
        raise ValueError("response must select wait and macro or cpu mode")
    for key in ("scene_interpretation", "objective", "sub_objective", "progress_evidence",
                "action_assessment", "provenance", "reason"):
        if not isinstance(value[key], str):
            raise ValueError(f"{key} must be a string")
    for key in ("mechanics", "landmarks"):
        if not isinstance(value[key], list) or any(not isinstance(x, str) for x in value[key]):
            raise ValueError(f"{key} must be a string list")
    confidence = value["confidence"]
    if isinstance(confidence, bool) or not isinstance(confidence, (int, float)) or not 0 <= confidence <= 1:
        raise ValueError("confidence must be between zero and one")
    program = value["program"]
    if not isinstance(program, dict) or set(program) != {"source", "scene_dependent", "applicability", "max_age_s"}:
        raise ValueError("program must match the V5 program contract")
    if not isinstance(program["source"], str) or not isinstance(program["scene_dependent"], bool):
        raise ValueError("program source and scene_dependent have invalid types")
    if not isinstance(program["applicability"], str):
        raise ValueError("program applicability must be a string")
    age = program["max_age_s"]
    if isinstance(age, bool) or not isinstance(age, (int, float)) or not 0 <= age <= 30:
        raise ValueError("program max_age_s must be in [0, 30]")
    if value["mode"] == "macro" and not program["source"].strip():
        raise ValueError("macro mode requires a non-empty program")
    if value["mode"] == "macro" and not program["applicability"].strip():
        raise ValueError("macro mode requires an applicability condition")
    if value["mode"] == "cpu" and program["source"].strip():
        raise ValueError("cpu mode requires an empty program")
    return value


class HybridHarness:
    """GameplayController that never waits for VLM inference on the CPU decision path."""

    controller_id = "hybrid-cpu-explorer-async-vlm-v3"

    def __init__(self, *, model_id: str, config: VLMConfig | None = None,
                 explorer_config: ExplorerConfig | None = None,
                 guidance_max_age_s: float = GUIDANCE_MAX_AGE_S,
                 immediate_max_age_s: float = IMMEDIATE_MAX_AGE_S,
                 macro_horizon_s: float = 5.0,
                 response_mode: str = "strategic",
                 discrete_key_interval_ms: int = 200):
        if guidance_max_age_s <= 0 or immediate_max_age_s <= 0:
            raise ValueError("proposal ages must be positive")
        if not 0 < macro_horizon_s <= 5.0:
            raise ValueError("macro_horizon_s must be in (0, 5]")
        self.model_id = model_id
        self.guidance_max_age_s = guidance_max_age_s
        self.immediate_max_age_s = immediate_max_age_s
        self.macro_horizon_s = macro_horizon_s
        if response_mode not in {"strategic", "macro-first", "v5-structured"}:
            raise ValueError("response_mode must be strategic, macro-first or v5-structured")
        if not 50 <= discrete_key_interval_ms <= 1000:
            raise ValueError("discrete_key_interval_ms must be in 50..1000")
        self.response_mode = response_mode
        self.discrete_key_interval_ms = discrete_key_interval_ms
        vlm_config = config or VLMConfig()
        if response_mode == "v5-structured":
            # V5's selector owns the image budget; avoid double-sending overlapping
            # VLMHistory screenshots and retain a compact textual interaction tail.
            vlm_config = replace(vlm_config, images_max=0,
                                 history_steps=min(vlm_config.history_steps, 12))
        self.vlm = VLMHarness(
            model_id=model_id,
            config=replace(vlm_config, prompt_suffix=(
                V5_INSTRUCTIONS if response_mode == "v5-structured" else
                MACRO_FIRST_INSTRUCTIONS if response_mode == "macro-first" else GUIDANCE_INSTRUCTIONS
            )),
        )
        if response_mode == "v5-structured":
            self.vlm.action_contract = replace(
                self.vlm.action_contract, structured_schema=V5_RESPONSE_SCHEMA,
                structured_name="gameplay_response", note=False,
            )
        self.explorer = AdaptiveExplorer(explorer_config)
        self.action_contract = self.explorer.action_contract
        self._task: asyncio.Task | None = None
        self._task_request_id: str | None = None
        self._proposal: StrategicProposal | None = None
        self._episode_id: str | None = None
        self._game: Any | None = None
        self._contract = ActionContract(max_actions=1, duration_policy="optional")
        self._closed = False
        self.metrics: dict[str, Any] = self._new_metrics()
        self.last_trace: dict[str, Any] = {}
        self.scene_id = "episode:0"
        self.rejection_reasons: dict[str, int] = {}
        self.temporal_memory = TemporalVisualMemory()
        self.strategic_state: dict[str, Any] = {}

    @staticmethod
    def _new_metrics() -> dict[str, Any]:
        return {
            "proposals_received": 0, "proposals_accepted": 0, "proposals_rejected": 0,
            "proposal_expirations": 0, "proposal_scene_invalidations": 0,
            "proposal_parsing_failures": 0, "proposal_execution_failures": 0,
            "immediate_overrides": 0, "immediate_rejections": 0,
            "decisions_influenced": 0, "model_calls": 0, "tokens": {},
            "inference_latency_s": [], "inference_errors": [], "rejection_reasons": {},
            "macros_generated": 0, "macros_accepted": 0, "macros_completed": 0,
            "macros_interrupted": 0, "macros_rejected": 0, "macros_expired": 0,
            "macro_scene_invalidations": 0,
            "macro_parse_failures": 0, "macro_execution_failures": 0,
            "macro_seconds": 0.0, "macro_duration_samples_s": [],
            "cpu_fallback_decisions": 0, "model_responses_received": 0,
            "macro_generation_attempts": 0, "raw_model_outputs": [],
            "response_modes": {"macro": 0, "cpu": 0},
            "structured_response_attempts": 0, "structured_response_valid": 0,
            "structured_response_invalid": 0, "structured_response_received": 0,
            "context_image_counts": [],
            "context_text_chars": [], "temporal_memory_bytes": [],
            "strategic_objective_updates": 0, "same_objective_continuations": 0,
            "action_effect_samples": 0, "unchanged_action_effects": 0,
            "repeated_ineffective_action_effects": 0,
        }

    async def activate(self, context: HarnessContext) -> None:
        if self._task is not None and not self._task.done():
            self._task.cancel()
            try:
                await self._task
            except (asyncio.CancelledError, Exception):
                pass
        await self.explorer.activate(context)
        await self.vlm.reset(context)
        self._episode_id = None
        self._game = context.game
        self._closed = False
        self._proposal = None
        self._accepted_guidance_ids: set[str] = set()
        self._task = None
        self._task_request_id = None
        self.metrics = self._new_metrics()
        self.scene_id = "episode:0"
        self.rejection_reasons = {}
        self.temporal_memory.clear()
        self._stagnation_by_action: dict[str, int] = {}
        self.strategic_state = {}

    @property
    def _last_signal(self):
        return self.explorer._last_signal

    @property
    def stats(self):
        return self.explorer.stats

    @property
    def recovery_count(self):
        return self.explorer.recovery_count

    @property
    def objective_categories(self):
        return self.explorer.objective_categories

    @property
    def last_trial_horizon_s(self):
        return self.explorer.last_trial_horizon_s

    @property
    def _decision_index(self):
        return self.explorer._decision_index

    async def decide(self, observation: HarnessObservation) -> ControllerProposal:
        if self._closed:
            raise RuntimeError("hybrid harness is closed")
        completed = self._collect_completed()
        current_guidance_valid = False
        current_scene_id = self.scene_id

        def apply_current_context(_signal, scene_id: str) -> None:
            nonlocal current_guidance_valid, current_scene_id
            current_scene_id = scene_id
            self.scene_id = scene_id
            candidate = self._proposal
            guidance = None
            if candidate is not None:
                now = time.monotonic()
                current_guidance_valid = candidate.is_guidance_valid_for(
                    observation, now, scene_id=scene_id,
                )
                if current_guidance_valid:
                    guidance = candidate.guidance
                    learned_ineffective = self._ineffective_candidate_ids()
                    if learned_ineffective:
                        guidance = replace(guidance, ineffective_actions=tuple(dict.fromkeys(
                            (*guidance.ineffective_actions, *learned_ineffective))))
                    request_id = candidate.request.request_id
                    if request_id not in self._accepted_guidance_ids:
                        self._accepted_guidance_ids.add(request_id)
                        self.metrics["proposals_accepted"] += 1
                else:
                    age = now - candidate.request.observation_monotonic_s
                    if age > candidate.guidance_max_age_s or now > candidate.request.deadline_monotonic_s:
                        self.metrics["proposal_expirations"] += 1
                        self._record_rejection("expired")
                    elif (candidate.guidance and candidate.guidance.scene_dependent and
                          candidate.request.source_scene_id not in (None, scene_id)):
                        self.metrics["proposal_scene_invalidations"] += 1
                        self._record_rejection("scene_changed_during_inference")
                    else:
                        self._record_rejection("invalid_provenance")
                    self.metrics["proposals_rejected"] += 1
                    self._proposal = None
            self.explorer.set_guidance(guidance)

        cpu = await self.explorer.decide(observation, before_select=apply_current_context)
        scene_changed = bool(self.explorer._last_signal and
                             "scene_change" in self.explorer._last_signal.evidence)
        self.scene_id = current_scene_id
        action_effect = self.temporal_memory.observe(replace(observation, scene_id=current_scene_id))
        if action_effect is not None and action_effect.actions:
            self.metrics["action_effect_samples"] += 1
            signature = json.dumps(action_effect.actions, sort_keys=True)
            if action_effect.assessment == "stagnant":
                self.metrics["unchanged_action_effects"] += 1
                self._stagnation_by_action[signature] = self._stagnation_by_action.get(signature, 0) + 1
                if self._stagnation_by_action[signature] >= 3:
                    self.metrics["repeated_ineffective_action_effects"] += 1
            else:
                self._stagnation_by_action[signature] = 0

        immediate_used = False
        selected_plan = cpu.decision.plan
        immediate = completed
        if completed is not None and completed.response_mode in {"macro", "cpu"}:
            immediate = None
        if immediate is not None and immediate.immediate_action is not None:
            if immediate.is_valid_for(observation, time.monotonic()) and self._compatible(
                    immediate.immediate_action, observation):
                selected_plan = ActionPlan([immediate.immediate_action])
                self.explorer.discard_pending_outcome()
                immediate_used = True
                self.metrics["immediate_overrides"] += 1
            else:
                self.metrics["proposals_rejected"] += 1
                self.metrics["immediate_rejections"] += 1
                age = time.monotonic() - immediate.request.observation_monotonic_s
                if (age > immediate.max_observation_age_s or
                        time.monotonic() > immediate.request.deadline_monotonic_s):
                    self.metrics["proposal_expirations"] += 1
                    self._record_rejection("immediate_action_expired")
                else:
                    self._record_rejection("immediate_action_incompatible")

        macro_proposal = None
        if completed is not None and completed.action_program is not None:
            if completed.is_action_program_valid_for(
                observation, time.monotonic(), scene_id=current_scene_id,
            ):
                macro_proposal = completed
            else:
                age = time.monotonic() - completed.request.observation_monotonic_s
                if age > completed.action_program.max_observation_age_s:
                    self.metrics["macros_expired"] += 1
                    self._record_rejection("macro_expired")
                else:
                    self.metrics["macro_scene_invalidations"] += 1
                    self._record_rejection("macro_scene_or_episode_invalid")
                self.metrics["macros_rejected"] += 1

        if completed is not None and completed.response_mode == "cpu":
            self.metrics["cpu_fallback_decisions"] += 1
        elif (completed is not None and completed.response_mode == "macro" and
              macro_proposal is None):
            self.metrics["cpu_fallback_decisions"] += 1

        if macro_proposal is not None and immediate_used:
            # An action program is the response's executable intent; do not count or
            # emit the same response's one-step action as if it also took effect.
            selected_plan = cpu.decision.plan
            immediate_used = False
            self.metrics["immediate_overrides"] = max(
                0, int(self.metrics["immediate_overrides"]) - 1
            )

        guidance = self._proposal.guidance if current_guidance_valid and self._proposal else None
        guidance_effect = dict(self.explorer.last_guidance_effect)
        influenced = bool(
            guidance and (
                guidance_effect.get("action_selection_changed") or
                guidance_effect.get("trial_duration_changed")
            )
        )
        if influenced:
            self.metrics["decisions_influenced"] += 1
        decision = replace(
            cpu.decision, plan=selected_plan,
            note=(f"hybrid immediate override; {immediate.rationale or ''}" if immediate_used
                  else cpu.decision.note),
        )
        result = replace(cpu, controller_id=self.controller_id, decision=decision,
                         macro_proposal=macro_proposal)
        self.last_trace = {
            "guidance_valid": current_guidance_valid,
            "guidance": guidance.__dict__ if guidance and hasattr(guidance, "__dict__") else (
                {name: getattr(guidance, name) for name in guidance.__dataclass_fields__} if guidance else None),
            "immediate_proposal_used": immediate_used,
            "cpu_action": cpu.decision.plan.actions[0] if cpu.decision.plan.actions else None,
            "selected_action": selected_plan.actions[0] if selected_plan.actions else None,
            "guidance_influenced_cpu": influenced,
            "guidance_effect": dict(self.explorer.last_guidance_effect),
            "scene_changed": scene_changed,
            "scene_id": current_scene_id,
            "action_program": (
                {"source": macro_proposal.action_program.source,
                 "actions": list(macro_proposal.action_program.actions),
                 "duration_s": macro_proposal.action_program.duration_s,
                 "coordinate_sensitive": macro_proposal.action_program.coordinate_sensitive,
                 "scene_dependent": macro_proposal.action_program.scene_dependent}
                if macro_proposal and macro_proposal.action_program else None
            ),
            "response_mode": completed.response_mode if completed else None,
            "response_reason": completed.response_reason if completed else None,
            "program_applicability": completed.program_applicability if completed else None,
            "inference_pending": bool(self._task and not self._task.done()),
            "temporal_memory": self.temporal_memory.summary(),
        }
        if self._task is None:
            self._schedule(observation)
        return result

    def _collect_completed(self) -> StrategicProposal | None:
        task = self._task
        if task is None or not task.done():
            return None
        self._task = None
        self._task_request_id = None
        try:
            proposal = task.result()
        except asyncio.CancelledError:
            return None
        except ValueError as exc:
            self._proposal = None
            self.metrics["proposals_rejected"] += 1
            self._record_rejection(f"response_parse_error:{exc}")
            if self.response_mode == "v5-structured":
                self.metrics["structured_response_invalid"] += 1
            return None
        except Exception as exc:
            self.metrics["inference_errors"].append(f"{type(exc).__name__}: {exc}")
            self._proposal = None
            self._task_request_id = None
            return None
        self.metrics["proposals_received"] += 1
        self.metrics["inference_latency_s"].append(max(0.0, proposal.created_at_monotonic_s -
                                                       proposal.request.observation_monotonic_s))
        self._proposal = proposal
        return proposal

    def _record_rejection(self, reason: str) -> None:
        reasons = self.metrics.setdefault("rejection_reasons", {})
        reasons[reason] = int(reasons.get(reason, 0)) + 1

    def _ineffective_candidate_ids(self) -> tuple[str, ...]:
        """Repeated stagnating effects demote matching CPU actions in this episode."""
        counts: dict[str, int] = {}
        for effect in self.temporal_memory._effects:
            if effect.assessment != "stagnant" or not effect.actions:
                continue
            signature = json.dumps(effect.actions[0], sort_keys=True)
            counts[signature] = counts.get(signature, 0) + 1
        ids = []
        for candidate in self.explorer.action_candidates():
            signature = json.dumps(candidate["action"], sort_keys=True)
            if counts.get(signature, 0) >= 3:
                ids.append(candidate["id"])
        return tuple(ids)

    def _schedule(self, observation: HarnessObservation) -> None:
        if not observation.episode_id or not observation.observation_id or not observation.screenshot_path:
            self.metrics["inference_errors"].append("observation lacks episode, id, or screenshot provenance")
            return
        source_time = observation.captured_at_monotonic_s or time.monotonic()
        self.temporal_memory.mark_strategically_relevant(
            observation.observation_id or f"step:{observation.step_index}"
        )
        candidates = self.explorer.action_candidates()
        facts = list(observation.game_knowledge.facts if observation.game_knowledge else ())
        facts.append(KnowledgeFact("cpu_action_candidates", json.dumps(candidates), 1.0,
                                   observation.observation_id))
        if self._proposal and self._proposal.guidance:
            facts.append(KnowledgeFact("previous_strategic_guidance",
                                       json.dumps({name: getattr(self._proposal.guidance, name)
                                                   for name in self._proposal.guidance.__dataclass_fields__}),
                                       1.0, self._proposal.request.observation_id))
        if self.strategic_state:
            facts.append(KnowledgeFact("persistent_strategic_state",
                                       json.dumps(self.strategic_state, ensure_ascii=False),
                                       float(self.strategic_state.get("confidence", 0.5)),
                                       observation.observation_id))
        memory_context = tuple(self.temporal_memory.historical_context(
            Path(observation.screenshot_path),
            current_archive_path=observation.screenshot_archive_path,
            max_images=6, max_effects=12
        )) if observation.screenshot_path else ()
        all_context = tuple(memory_context)
        self.metrics["context_image_counts"].append(
            1 + sum(e.type == "image" for e in all_context))  # plus current screenshot
        self.metrics["context_text_chars"].append(sum(len(e.text or "") for e in all_context))
        self.metrics["temporal_memory_bytes"].append(sum(
            item.screenshot.stat().st_size for item in self.temporal_memory.selected(max_images=6)
            if item.screenshot.is_file()))
        augmented = replace(observation, game_knowledge=GameKnowledge(tuple(facts), source_time),
                            memory_context=memory_context, scene_id=self.scene_id,
                            recent_observations=(), frame_history=())
        request = StrategicRequest(
            request_id=uuid.uuid4().hex,
            episode_id=observation.episode_id,
            observation_id=observation.observation_id,
            observation_monotonic_s=source_time,
            deadline_monotonic_s=source_time + REQUEST_DEADLINE_S,
            objective="maximize visible progress while sustaining autonomous CPU control",
            source_scene_id=self.scene_id,
        )
        self._task_request_id = request.request_id
        self._task = asyncio.create_task(self.propose(request, augmented))

    async def propose(self, request: StrategicRequest,
                      observation: HarnessObservation) -> StrategicProposal:
        """AsyncStrategicReasoner implementation using the selected profile/backend."""
        started = time.monotonic()
        self.metrics["model_calls"] += 1
        if self.response_mode == "v5-structured":
            self.metrics["structured_response_attempts"] += 1
        decision = await self.vlm.step(observation)
        if self.response_mode == "v5-structured":
            self.metrics["structured_response_received"] += 1
        self.metrics["model_responses_received"] = int(
            self.metrics.get("model_responses_received", 0)
        ) + 1
        for key, value in (decision.usage or {}).items():
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                self.metrics["tokens"][key] = self.metrics["tokens"].get(key, 0) + int(value)
        try:
            response_mode, response_reason = "strategic", None
            self.metrics["macro_generation_attempts"] += int(self.response_mode in {"macro-first", "v5-structured"})
            self.metrics["raw_model_outputs"].append(
                decision.structured_response if self.response_mode == "v5-structured" else decision.note)
            applicability = ""
            max_program_age_s = self.immediate_max_age_s
            if self.response_mode == "v5-structured":
                response = validate_v5_response(decision.structured_response)
                response_mode = response["mode"]
                response_reason = response["reason"]
                guidance = StrategicGuidance(
                    scene_interpretation=response["scene_interpretation"],
                    immediate_objective=response["sub_objective"] or response["objective"],
                    discovered_mechanics=tuple(response["mechanics"][:16]),
                    preferred_actions=(), ineffective_actions=(),
                    rationale=response["action_assessment"], scene_dependent=True,
                )
                old_objective = self.strategic_state.get("objective")
                if old_objective:
                    self.metrics["strategic_objective_updates"] += 1
                    if old_objective == response["objective"]:
                        self.metrics["same_objective_continuations"] += 1
                self.strategic_state = {
                    "objective": response["objective"], "sub_objective": response["sub_objective"],
                    "progress_evidence": response["progress_evidence"],
                    "mechanics": response["mechanics"][:16], "landmarks": response["landmarks"][:16],
                    "last_action_assessment": response["action_assessment"],
                    "previous_intended_program": response["program"]["source"],
                    "previous_program_applicability": response["program"]["applicability"],
                    "confidence": response["confidence"], "provenance": response["provenance"],
                    "updated_from_observation": request.observation_id,
                }
                applicability = response["program"]["applicability"]
                program_source = response["program"]["source"] or None
                scene_dependent = response["program"]["scene_dependent"]
                max_program_age_s = min(30.0, response["program"]["max_age_s"] or 30.0)
                self.metrics["structured_response_valid"] += 1
                self.metrics["response_modes"][response_mode] += 1
            elif self.response_mode == "macro-first":
                response_mode, guidance, program_source, scene_dependent, response_reason = parse_macro_first_response(decision.note)
                self.metrics["response_modes"][response_mode] += 1
            else:
                guidance, program_source, scene_dependent = parse_strategic_response(decision.note)
        except (ValueError, TypeError, json.JSONDecodeError):
            self.metrics["proposal_parsing_failures"] += 1
            raise
        immediate = None
        if decision.plan.actions:
            normalized = self._contract.normalize(decision.plan.actions)
            if normalized.actions and normalized.actions[0].get("action") != "wait":
                immediate = normalized.actions[0]
        action_program: CompiledActionProgram | None = None
        if program_source is not None:
            self.metrics["macros_generated"] += 1
            controls = getattr(getattr(self._game, "player", None), "controls", None)
            allowed_keys = set(getattr(controls, "allowed_keys", ()) or ())
            if self.response_mode == "v5-structured":
                # Lifecycle/restart controls are public controls but are intentionally
                # absent from the explorer's ordinary action candidates.
                allowed_keys.update(getattr(controls, "lifecycle_keys", ()) or ())
                public_controls = str(getattr(self.explorer, "public_brief", ""))
                if re.search(r"\bany\s+key\b", public_controls, re.IGNORECASE):
                    allowed_keys.update(PLAYWRIGHT_KEYS)
            try:
                action_program = compile_action_program(
                    program_source,
                    allowed_keys=allowed_keys or None,
                    allow_mouse=bool(getattr(controls, "allow_clicks", True)),
                    width=int(getattr(self._game, "width", 1280)),
                    height=int(getattr(self._game, "height", 720)),
                    max_horizon_s=self.macro_horizon_s,
                    scene_dependent=scene_dependent,
                    repeat_interval_ms=self.discrete_key_interval_ms,
                )
                if self.response_mode == "v5-structured":
                    action_program = replace(action_program,
                        max_observation_age_s=min(action_program.max_observation_age_s,
                                                  max_program_age_s))
            except (ActionProgramError, TypeError, ValueError) as exc:
                self.metrics["macro_parse_failures"] += 1
                self.metrics["macros_rejected"] += 1
                self._record_rejection(f"macro_parse_error:{exc}")
        return StrategicProposal(
            request=request,
            plan=ActionPlan([immediate] if immediate else []),
            created_at_monotonic_s=max(started, time.monotonic()),
            usage=decision.usage or {}, rationale=guidance.rationale,
            max_observation_age_s=self.immediate_max_age_s,
            guidance=guidance, immediate_action=immediate,
            guidance_max_age_s=self.guidance_max_age_s,
            action_program=action_program,
            response_mode=response_mode,
            response_reason=response_reason,
            program_applicability=applicability or None,
        )

    async def cancel(self, request_id: str) -> None:
        """Cancel only the matching episode request; the CPU controller remains usable."""
        if self._task is not None and self._task_request_id == request_id:
            self._task.cancel()
            try:
                await self._task
            except (asyncio.CancelledError, Exception):
                pass
            self._task = None
            self._task_request_id = None

    def _compatible(self, action: dict[str, Any], observation: HarnessObservation) -> bool:
        try:
            normalized = self._contract.normalize([action]).actions[0]
        except (ValueError, IndexError):
            return False
        # Limit keyboard proposals to documented controls when a list is available.
        controls = getattr(getattr(self._game, "player", None), "controls", None)
        allowed = set(getattr(controls, "allowed_keys", ()) or ())
        if normalized.get("action") in {"click", "click_hold", "drag", "mouse_move", "scroll"} and not bool(getattr(controls, "allow_clicks", True)):
            return False
        # VLM prompt is grounded in the game; current action candidates supply stricter
        # compatibility checks for key actions and screen bounds.
        for candidate in self.explorer.action_candidates():
            source = candidate["action"]
            if source.get("action") == normalized.get("action") and source.get("keys") == normalized.get("keys"):
                if normalized.get("action") not in {"click", "click_hold", "mouse_move"}:
                    return True
                width = int((observation.public_info or {}).get("width", 1280))
                height = int((observation.public_info or {}).get("height", 720))
                if abs(float(source.get("x", 0.5)) * width - float(normalized.get("x", -1000))) <= 3 and abs(float(source.get("y", 0.5)) * height - float(normalized.get("y", -1000))) <= 3:
                    return True
        if normalized.get("action") in {"press_key", "press_keys", "set_keys"}:
            keys = normalized.get("keys") or ([normalized.get("key")] if normalized.get("key") else [])
            return bool(allowed and set(keys) <= allowed)
        return False

    async def interrupt(self, reason: str) -> None:
        await self.explorer.interrupt(reason)

    def discard_pending_outcome(self) -> None:
        self.explorer.discard_pending_outcome()

    async def finish_episode(self) -> None:
        """Drain an outstanding request so it cannot leak into the next episode."""
        if self._task is None:
            return
        try:
            proposal = await asyncio.wait_for(asyncio.shield(self._task), timeout=REQUEST_DEADLINE_S + 5)
            self.metrics["proposals_received"] += 1
            self.metrics["proposals_rejected"] += 1  # no later observation in this episode
            self.metrics["inference_latency_s"].append(max(
                0.0, proposal.created_at_monotonic_s - proposal.request.observation_monotonic_s
            ))
            self.metrics["last_episode_guidance"] = proposal.guidance.immediate_objective if proposal.guidance else None
        except asyncio.CancelledError:
            pass
        except Exception as exc:
            self.metrics["inference_errors"].append(f"{type(exc).__name__}: {exc}")
        finally:
            if self._task is not None and not self._task.done():
                await self.cancel(self._task_request_id or "")
            if self._task is not None and self._task.done():
                self._task = None
                self._task_request_id = None

    async def close(self) -> None:
        self._closed = True
        if self._task is not None:
            await self.cancel(self._task_request_id or "")
        await self.vlm.close()
        await self.explorer.close()


__all__ = ["HybridHarness", "parse_guidance", "GUIDANCE_MAX_AGE_S", "IMMEDIATE_MAX_AGE_S"]
