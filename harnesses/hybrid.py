"""Asynchronous strategic guidance layered over the shared CPU explorer.

The VLM never executes browser inputs. It returns a one-step candidate action and
durable strategic guidance; arbitration and the GGA ActionExecutor remain in the
benchmark runtime.
"""

from __future__ import annotations

import asyncio
import copy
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
from harnesses.macros import (ActionProgramError, CompiledActionProgram,
                              compile_action_program, normalize_provider_program)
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

V51_RESPONSE_SCHEMA = copy.deepcopy(V5_RESPONSE_SCHEMA)
V51_RESPONSE_SCHEMA["properties"]["guidance"] = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "preferred_actions": {"type": "array", "items": {"type": "string"}},
        "ineffective_actions": {"type": "array", "items": {"type": "string"}},
        "recommended_trial_duration_s": {"type": ["number", "null"], "minimum": 0.0, "maximum": 10.0},
    },
    "required": ["preferred_actions", "ineffective_actions", "recommended_trial_duration_s"],
}
V51_RESPONSE_SCHEMA["properties"]["program"]["properties"]["conditions"] = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "scene_id": {"type": ["string", "null"]},
        "screenshot_similarity_max_distance": {"type": ["number", "null"], "minimum": 0, "maximum": 1},
        "visual_state": {"type": "string", "enum": ["any", "moving", "stagnant"]},
        "held_keys": {"type": ["array", "null"], "items": {"type": "string"}},
        "remaining_time_min_s": {"type": ["number", "null"], "minimum": 0},
        "remaining_time_max_s": {"type": ["number", "null"], "minimum": 0},
    },
    "required": ["scene_id", "screenshot_similarity_max_distance", "visual_state",
                 "held_keys", "remaining_time_min_s", "remaining_time_max_s"],
}
V51_RESPONSE_SCHEMA["properties"]["program"]["required"].append("conditions")
V51_RESPONSE_SCHEMA["required"].append("guidance")

V51_INSTRUCTIONS = """V5.1 corrections are active. The autonomous controller continues every 200 ms while you reason. Candidate actions are listed in a dedicated user message as exact ID/action pairs. `preferred_actions` and `ineffective_actions` MUST contain exact IDs copied from that list; when no exact ID applies, use an empty list. Never put natural-language action descriptions in these arrays. Choose `recommended_trial_duration_s` from 0.2, 0.4, 0.8 or null. Include all schema fields. When in CPU mode use empty `program.source`. Respond only through the structured contract. Your strategic knowledge is staged and committed only after context validation. Public runtime constraints list the current scene ID, macro horizon, and measured inference mean/p95.

In an active game with at least one documented usable control, prefer mode=macro and return a short useful program; `tap`, `hold`, or a move-and-fire sequence is sufficient, and do not choose CPU merely because the full route is uncertain. Choose CPU only while the game is loading, at a title screen that must be started and re-observed, or when all available actions would be unsafe. Do not pad a macro, but use a useful multi-step sequence up to the five-second limit when the route is clear. For macros, choose max_age_s at least measured inference p95 plus two seconds, up to 30 seconds. Pair a coordinate-sensitive macro long age with a screenshot similarity threshold or scene condition. For coordinate-sensitive commands, require a screenshot similarity threshold or scene condition and use held-key/remaining-time conditions where relevant. Supply every condition: scene_id or null; screenshot_similarity_max_distance [0,1] or null; visual_state any/moving/stagnant; held_keys exact set or null wildcard; remaining_time_min_s/max_s or null. Use null when held inputs are not safety-critical, broad remaining-time bounds when possible, and visual_state=any unless movement is a real precondition. Coordinate plans without contextual conditions are rejected. Use the five-second horizon for a coherent sequence where justified. Action DSL syntax is exact: `tap KEY [COUNT [INTERVAL_MS]]`; `hold KEYS DURATION_MS`; `click X Y [BUTTON]`; `move X Y`; `drag X1 Y1 X2 Y2 DURATION_MS [BUTTON]`; `wait DURATION_MS`. Commands use semicolons. Valid example: `hold w 800; move 600 350; click 700 350; wait 300`. Do NOT use function-call/Python syntax such as `click(700, 350)`, `hold_key(...)`, `move_mouse(...)`, or `hold_mouse(...)`. Use only controls listed in the game instructions. The action must be wait. Never use evaluator-only state."""

V51_INSTRUCTIONS += """

Applicability calibration: for positive max_age_s, use at least measured inference p95 plus two seconds (maximum 30); zero means expire immediately. Coordinate validity is checked again before execution, so for animated gameplay use the current scene ID and screenshot_similarity_max_distance=0.8 (use a narrower threshold only for menus or a precise UI target). Set visual_state=any, held_keys=null, and remaining-time min/max=null unless each is truly required for safety. The runtime compares held_keys with actual current held keys; do not list keys that your program intends to press. Keep coordinate programs bounded to the five-second execution horizon."""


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


def reconcile_lifecycle_metrics(metrics: dict[str, Any]) -> dict[str, Any]:
    """Reconcile per-ID lifecycle events instead of summing intermediate stages."""
    inference_events = metrics.get("inference_events", [])
    request_started = {event.get("request_id") for event in inference_events
                       if event.get("state") in {"started", "scheduled"} and event.get("request_id")}
    request_terminal_states = {"completed", "parsing_failed", "timed_out", "failed", "cancelled"}
    request_terminal = {event.get("request_id") for event in inference_events
                        if event.get("state") in request_terminal_states and event.get("request_id")}

    proposal_terminal_states = {"accepted", "expired_or_invalid", "cross_episode_rejected",
                                "episode_ended_before_arbitration"}
    proposal_events = metrics.get("proposal_events", [])
    proposal_ids = {event.get("proposal_id") for event in proposal_events
                    if event.get("state") == "produced" and event.get("proposal_id")}
    proposal_terminal = {
        event.get("proposal_id") for event in proposal_events
        if event.get("state") in proposal_terminal_states and event.get("proposal_id")
    }

    macro_terminal_states = {"completed", "interrupted", "execution_failed", "rejected",
                             "expired", "compilation_failed"}
    macro_events = metrics.get("macro_events", [])
    macro_ids = {event.get("macro_id") for event in macro_events
                 if event.get("state") == "generated" and event.get("macro_id")}
    macro_terminal = {
        event.get("macro_id") for event in macro_events
        if event.get("state") in macro_terminal_states and event.get("macro_id")
    }
    started_count = len(request_started)
    proposal_count = len(proposal_ids)
    macro_count = len(macro_ids)
    return {
        "inference_requests": {"started": started_count, "terminal": len(request_terminal),
                               "reconciled": request_started == request_terminal},
        "proposals": {"produced": proposal_count, "terminal": len(proposal_terminal),
                      "reconciled": proposal_ids == proposal_terminal},
        "macros": {"generated": macro_count, "terminal": len(macro_terminal),
                   "reconciled": macro_ids == macro_terminal},
        "macro_terminals_match_counters": (
            len(macro_terminal) == int(metrics.get("macros_completed", 0)) +
            int(metrics.get("macros_interrupted", 0)) + int(metrics.get("macros_rejected", 0))
        ),
    }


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


def validate_v5_response(value: Any, *, candidate_ids: set[str] | None = None,
                         v51: bool = False) -> dict[str, Any]:
    """Deterministic validation shared by all provider encodings for V5 responses."""
    if not isinstance(value, dict):
        raise ValueError("structured response is missing")
    if v51:
        # Some providers omit schema-optional values despite strict output mode.
        # Normalize only unambiguous safe defaults; candidate IDs remain strict.
        value = copy.deepcopy(value)
        guidance = value.get("guidance")
        if isinstance(guidance, dict):
            guidance.setdefault("preferred_actions", [])
            guidance.setdefault("ineffective_actions", [])
            guidance.setdefault("recommended_trial_duration_s", None)
        program = value.get("program")
        if isinstance(program, dict):
            conditions = program.setdefault("conditions", {})
            if isinstance(conditions, dict):
                for key, default in {
                    "scene_id": None,
                    "screenshot_similarity_max_distance": None,
                    "visual_state": "any",
                    "held_keys": None,
                    "remaining_time_min_s": None,
                    "remaining_time_max_s": None,
                }.items():
                    conditions.setdefault(key, default)
    schema = V51_RESPONSE_SCHEMA if v51 else V5_RESPONSE_SCHEMA
    required = set(schema["required"])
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
    expected_program_fields = {"source", "scene_dependent", "applicability", "max_age_s"}
    if v51:
        expected_program_fields.add("conditions")
    if not isinstance(program, dict) or set(program) != expected_program_fields:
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
    if v51:
        guidance = value["guidance"]
        if not isinstance(guidance, dict) or set(guidance) != {
                "preferred_actions", "ineffective_actions", "recommended_trial_duration_s"}:
            raise ValueError("guidance must contain preferred/ineffective IDs and duration")
        for field in ("preferred_actions", "ineffective_actions"):
            ids = guidance[field]
            if not isinstance(ids, list) or any(not isinstance(item, str) for item in ids):
                raise ValueError(f"guidance.{field} must be a list of candidate IDs")
            if candidate_ids is not None and not set(ids) <= candidate_ids:
                raise ValueError(f"guidance.{field} contains IDs absent from the originating request")
        trial = guidance["recommended_trial_duration_s"]
        if trial is not None and (isinstance(trial, bool) or not isinstance(trial, (int, float))
                                  or not math.isfinite(trial) or trial <= 0 or trial > 10):
            raise ValueError("recommended_trial_duration_s must be null or in (0, 10]")
        conditions = program["conditions"]
        condition_fields = {"scene_id", "screenshot_similarity_max_distance", "visual_state",
                            "held_keys", "remaining_time_min_s", "remaining_time_max_s"}
        if not isinstance(conditions, dict) or set(conditions) != condition_fields:
            raise ValueError("program conditions do not match applicability contract")
        if conditions["visual_state"] not in {"any", "moving", "stagnant"}:
            raise ValueError("program visual_state must be any, moving or stagnant")
        if conditions["scene_id"] is not None and not isinstance(conditions["scene_id"], str):
            raise ValueError("condition scene_id must be a string or null")
        if conditions["held_keys"] is not None and (
                not isinstance(conditions["held_keys"], list) or
                any(not isinstance(k, str) for k in conditions["held_keys"])):
            raise ValueError("condition held_keys must be null or a string list")
        for field in ("remaining_time_min_s", "remaining_time_max_s"):
            field_value = conditions[field]
            if field_value is not None and (isinstance(field_value, bool) or
                    not isinstance(field_value, (int, float)) or not math.isfinite(field_value) or field_value < 0):
                raise ValueError(f"{field} must be null or a non-negative number")
        distance = conditions["screenshot_similarity_max_distance"]
        if distance is not None and (isinstance(distance, bool) or not isinstance(distance, (int, float)) or
                                     not 0 <= distance <= 1):
            raise ValueError("screenshot similarity distance must be null or in [0, 1]")
        if conditions["remaining_time_min_s"] is not None and conditions["remaining_time_max_s"] is not None and conditions["remaining_time_min_s"] > conditions["remaining_time_max_s"]:
            raise ValueError("remaining-time minimum exceeds maximum")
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
                 discrete_key_interval_ms: int = 200,
                 temporal_memory_enabled: bool = True,
                 strategic_context_enabled: bool = True,
                 action_effect_adaptation_enabled: bool = True,
                 strategic_guidance_enabled: bool = True,
                 macro_execution_enabled: bool = True):
        if guidance_max_age_s <= 0 or immediate_max_age_s <= 0:
            raise ValueError("proposal ages must be positive")
        if not 0 < macro_horizon_s <= 5.0:
            raise ValueError("macro_horizon_s must be in (0, 5]")
        self.model_id = model_id
        self.guidance_max_age_s = guidance_max_age_s
        self.immediate_max_age_s = immediate_max_age_s
        self.macro_horizon_s = macro_horizon_s
        if response_mode not in {"strategic", "macro-first", "v5-structured", "v5.1-structured"}:
            raise ValueError("unknown hybrid response mode")
        if not 50 <= discrete_key_interval_ms <= 1000:
            raise ValueError("discrete_key_interval_ms must be in 50..1000")
        self.response_mode = response_mode
        self.temporal_memory_enabled = temporal_memory_enabled
        self.strategic_context_enabled = strategic_context_enabled
        self.action_effect_adaptation_enabled = action_effect_adaptation_enabled
        self.strategic_guidance_enabled = strategic_guidance_enabled
        self.macro_execution_enabled = macro_execution_enabled
        self.discrete_key_interval_ms = discrete_key_interval_ms
        vlm_config = config or VLMConfig()
        if response_mode in {"v5-structured", "v5.1-structured"}:
            # V5's selector owns the image budget; avoid double-sending overlapping
            # VLMHistory screenshots and retain a compact textual interaction tail.
            vlm_config = replace(vlm_config, images_max=0,
                                 history_steps=min(vlm_config.history_steps, 12))
        self.vlm = VLMHarness(
            model_id=model_id,
            config=replace(vlm_config, prompt_suffix=(
                V51_INSTRUCTIONS if response_mode == "v5.1-structured" else
                V5_INSTRUCTIONS if response_mode == "v5-structured" else
                MACRO_FIRST_INSTRUCTIONS if response_mode == "macro-first" else GUIDANCE_INSTRUCTIONS
            )),
        )
        if response_mode in {"v5-structured", "v5.1-structured"}:
            self.vlm.action_contract = replace(
                self.vlm.action_contract, structured_schema=(V51_RESPONSE_SCHEMA
                    if response_mode == "v5.1-structured" else V5_RESPONSE_SCHEMA),
                structured_name="gameplay_response", note=False,
            )
        self.explorer = AdaptiveExplorer(explorer_config)
        self.action_contract = self.explorer.action_contract
        self._task: asyncio.Task | None = None
        self._task_request_id: str | None = None
        self._proposal: StrategicProposal | None = None
        self._accepted_guidance_ids: set[str] = set()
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
        self._committed_update_ids: set[str] = set()

    @staticmethod
    def _new_metrics() -> dict[str, Any]:
        return {
            "proposals_received": 0, "proposals_accepted": 0, "proposals_rejected": 0,
            "proposal_expirations": 0, "proposal_scene_invalidations": 0,
            "proposal_parsing_failures": 0, "proposal_execution_failures": 0,
            "immediate_overrides": 0, "immediate_rejections": 0,
            "decisions_influenced": 0, "guidance_influence_proposals": 0,
            "model_calls": 0, "tokens": {},
            "inference_latency_s": [], "inference_errors": [], "rejection_reasons": {},
            "macros_generated": 0, "macros_accepted": 0, "macros_completed": 0,
            "macros_interrupted": 0, "macros_rejected": 0, "macros_expired": 0,
            "macro_horizon_completions": 0,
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
            "strategic_updates_accepted": 0, "strategic_updates_rejected": 0,
            "inference_requests_started": 0, "inference_requests_completed": 0,
            "inference_requests_cancelled": 0, "inference_requests_timed_out": 0,
            "proposal_ids": [], "macro_ids": [],
            "inference_events": [], "proposal_events": [], "macro_events": [],
            "macro_normalizations": [],
            "applicability_rejections": 0, "ineffective_memory_applied": 0,
        }

    async def activate(self, context: HarnessContext) -> None:
        if self._task is not None and not self._task.done():
            await self.cancel(self._task_request_id or "")
        await self.explorer.activate(context)
        await self.vlm.reset(context)
        self._episode_id = None
        self._game = context.game
        self._closed = False
        self._proposal = None
        self._accepted_guidance_ids.clear()
        self._task = None
        self._task_request_id = None
        self.metrics = self._new_metrics()
        self.scene_id = "episode:0"
        self.rejection_reasons = {}
        self.temporal_memory.clear()
        self._stagnation_by_action: dict[str, int] = {}
        self.strategic_state = {}
        self._committed_update_ids.clear()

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
        if self._episode_id is None:
            self._episode_id = observation.episode_id
        completed = self._collect_completed()
        current_guidance_valid = False
        current_scene_id = self.scene_id
        previous_scene_id = self.scene_id

        def apply_current_context(_signal, scene_id: str) -> None:
            nonlocal current_guidance_valid, current_scene_id
            current_scene_id = scene_id
            self.scene_id = scene_id
            if scene_id != previous_scene_id and self.strategic_state.get("scene_state"):
                self.strategic_state["scene_state"] = {}
            candidate = self._proposal
            guidance = None
            if self.action_effect_adaptation_enabled:
                penalties = self._ineffective_penalties(scene_id)
                self.explorer.set_action_penalties(penalties)
                self.metrics["ineffective_memory_applied"] = len(penalties)
            if candidate is not None:
                now = time.monotonic()
                current_guidance_valid = candidate.is_guidance_valid_for(
                    observation, now, scene_id=scene_id,
                )
                if current_guidance_valid:
                    guidance = candidate.guidance
                    learned_ineffective = tuple(self._ineffective_penalties(scene_id)) if self.action_effect_adaptation_enabled else ()
                    if learned_ineffective:
                        guidance = replace(guidance, ineffective_actions=tuple(dict.fromkeys(
                            (*guidance.ineffective_actions, *learned_ineffective))))
                    request_id = candidate.request.request_id
                    if request_id not in self._accepted_guidance_ids:
                        self._accepted_guidance_ids.add(request_id)
                        self.metrics["proposals_accepted"] += 1
                        self.metrics["proposal_events"].append({
                            "proposal_id": candidate.proposal_id,
                            "request_id": request_id, "state": "accepted",
                        })
                    if (candidate.staged_strategic_update and
                            candidate.proposal_id not in self._committed_update_ids):
                        self._commit_strategic_update(candidate)
                else:
                    age = now - candidate.request.observation_monotonic_s
                    request_already_accepted = (
                        candidate.request.request_id in self._accepted_guidance_ids)
                    if age > candidate.guidance_max_age_s or now > candidate.request.deadline_monotonic_s:
                        self.metrics["proposal_expirations"] += 1
                        self._record_rejection("expired")
                    elif (candidate.guidance and candidate.guidance.scene_dependent and
                          candidate.request.source_scene_id not in (None, scene_id)):
                        self.metrics["proposal_scene_invalidations"] += 1
                        self._record_rejection("scene_changed_during_inference")
                    else:
                        self._record_rejection("invalid_provenance")
                    # A proposal with valid guidance is terminally accepted once.
                    # Its later expiry is a guidance lifecycle event, not a second
                    # contradictory terminal result for the same proposal.
                    if not request_already_accepted:
                        self.metrics["proposals_rejected"] += 1
                    self.metrics["proposal_events"].append({
                        "proposal_id": candidate.proposal_id,
                        "request_id": candidate.request.request_id,
                        "state": ("guidance_expired_or_invalid" if request_already_accepted
                                  else "expired_or_invalid"),
                    })
                    self._proposal = None
            self.explorer.set_guidance(
                guidance if self.strategic_guidance_enabled else None)

        cpu = await self.explorer.decide(observation, before_select=apply_current_context)
        scene_changed = bool(self.explorer._last_signal and
                             "scene_change" in self.explorer._last_signal.evidence)
        self.scene_id = current_scene_id
        action_effect = self.temporal_memory.observe(
            replace(observation, scene_id=current_scene_id),
            visual_features=self.explorer.assessor.last_features,
            require_dispatched_input=self.response_mode == "v5.1-structured")
        new_effects = list(self.temporal_memory.last_batch_effects)
        for effect in new_effects:
            if not effect.actual_input or not effect.candidate_id:
                continue
            self.metrics["action_effect_samples"] += 1
            if effect.assessment == "stagnant":
                self.metrics["unchanged_action_effects"] += 1
                if len(self._ineffective_penalties(current_scene_id)):
                    self.metrics["repeated_ineffective_action_effects"] += 1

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
            validity_now = time.monotonic()
            provenance_valid = completed.is_action_program_valid_for(
                observation, validity_now, scene_id=current_scene_id,
            )
            applicability_failures = self._applicability_failures(completed, observation)
            if provenance_valid and not applicability_failures:
                macro_proposal = completed
            else:
                age = validity_now - completed.request.observation_monotonic_s
                if age > completed.action_program.max_observation_age_s:
                    self.metrics["macros_expired"] += 1
                    self._record_rejection("macro_expired")
                else:
                    self.metrics["macro_scene_invalidations"] += 1
                    self._record_rejection("macro_scene_or_episode_invalid")
                self.metrics["macros_rejected"] += 1
                self.metrics["applicability_rejections"] += 1
                self.metrics["macro_events"].append({
                    "macro_id": completed.macro_id,
                    "proposal_id": completed.proposal_id,
                    "state": "rejected",
                    "reason": ("stale_or_wrong_context" if not provenance_valid
                               else "applicability_conditions_failed"),
                    "age_s": round(age, 4),
                    "max_age_s": completed.action_program.max_observation_age_s,
                    "failed_conditions": applicability_failures,
                })
                if applicability_failures:
                    self._record_rejection("macro_applicability_conditions_failed")
        if not self.macro_execution_enabled:
            if macro_proposal is not None:
                self.metrics["macros_rejected"] += 1
                self.metrics["macro_events"].append({
                    "macro_id": macro_proposal.macro_id,
                    "proposal_id": macro_proposal.proposal_id,
                    "state": "rejected", "reason": "macro_execution_disabled",
                })
                self._record_rejection("macro_execution_disabled")
            macro_proposal = None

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
            self.metrics["guidance_influence_proposals"] = int(
                self.metrics.get("guidance_influence_proposals", 0)) + 1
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
            "proposal_id": completed.proposal_id if completed else None,
            "macro_id": completed.macro_id if completed else None,
                "applicability_conditions": (completed.applicability_conditions
                                             if completed else None),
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
        request_id = self._task_request_id
        self._task = None
        self._task_request_id = None
        try:
            proposal = task.result()
        except asyncio.CancelledError:
            if request_id and not any(
                    event.get("request_id") == request_id and event.get("state") == "cancelled"
                    for event in self.metrics["inference_events"]):
                self.metrics["inference_requests_cancelled"] += 1
                self.metrics["inference_events"].append({
                    "request_id": request_id, "state": "cancelled",
                    "reason": "request task was cancelled before producing a proposal",
                    "at_monotonic_s": time.monotonic(),
                })
            return None
        except ValueError as exc:
            self._record_rejection(f"response_parse_error:{exc}")
            self.metrics["inference_requests_completed"] += 1
            self.metrics["inference_events"].append({"request_id": request_id,
                "state": "parsing_failed", "reason": str(exc)[:300]})
            if self.response_mode in {"v5-structured", "v5.1-structured"}:
                self.metrics["structured_response_invalid"] += 1
            return None
        except Exception as exc:
            self.metrics["inference_errors"].append(f"{type(exc).__name__}: {exc}")
            self.metrics["inference_requests_completed"] += 1
            state = "timed_out" if isinstance(exc, TimeoutError) else "failed"
            if state == "timed_out":
                self.metrics["inference_requests_timed_out"] += 1
            self.metrics["inference_events"].append({"request_id": request_id,
                "state": state, "reason": f"{type(exc).__name__}: {exc}"[:300]})
            return None
        self.metrics["proposals_received"] += 1
        self.metrics["inference_requests_completed"] += 1
        self.metrics["inference_events"].append({"request_id": proposal.request.request_id,
            "state": "completed", "proposal_id": proposal.proposal_id})
        if proposal.request.episode_id != self._episode_id:
            self.metrics["proposals_rejected"] += 1
            self.metrics["proposal_events"].append({"proposal_id": proposal.proposal_id,
                "request_id": proposal.request.request_id, "state": "cross_episode_rejected"})
            return None
        self.metrics["proposal_events"].append({"proposal_id": proposal.proposal_id,
            "request_id": proposal.request.request_id, "state": "produced"})
        self._proposal = proposal
        return proposal

    def _record_rejection(self, reason: str) -> None:
        reasons = self.metrics.setdefault("rejection_reasons", {})
        reasons[reason] = int(reasons.get(reason, 0)) + 1

    def _ineffective_candidate_ids(self) -> tuple[str, ...]:
        """Return candidate IDs penalized by repeated failures in comparable contexts."""
        return tuple(self._ineffective_penalties(self.scene_id))

    def _ineffective_penalties(self, scene_id: str) -> dict[str, float]:
        grouped: dict[tuple[str, str, str, str, str], int] = {}
        for effect in self.temporal_memory._effects:
            if (effect.episode_id != self._episode_id or effect.scene_id != scene_id or
                    effect.controller_id not in {self.controller_id, self.explorer.controller_id} or
                    not effect.candidate_id or not effect.execution_id or not effect.actual_input):
                continue
            key = (effect.episode_id, effect.scene_id, effect.context_key,
                   effect.controller_id, effect.candidate_id)
            if effect.assessment == "changed" and effect.actual_input:
                grouped[key] = 0
                continue
            if effect.assessment == "stagnant":
                grouped[key] = grouped.get(key, 0) + 1
        penalties: dict[str, float] = {}
        for key, count in grouped.items():
            if count >= 3:
                penalties[key[-1]] = min(1.5, 0.25 * (count - 2))
        return penalties

    def _commit_strategic_update(self, proposal: StrategicProposal) -> None:
        if proposal.request.episode_id != self._episode_id:
            self.metrics["strategic_updates_rejected"] += 1
            return
        update = proposal.staged_strategic_update
        if not update:
            return
        persistent = dict(self.strategic_state.get("persistent_knowledge", {}))
        persistent.update(update.get("persistent_knowledge", {}))
        scene_state = dict(update.get("scene_state", {}))
        previous_objective = self.strategic_state.get("scene_state", {}).get("objective")
        if previous_objective:
            self.metrics["strategic_objective_updates"] += 1
            if previous_objective == scene_state.get("objective"):
                self.metrics["same_objective_continuations"] += 1
        self.strategic_state = {"persistent_knowledge": persistent,
                                "scene_state": scene_state}
        self.metrics["strategic_updates_accepted"] += 1
        self._committed_update_ids.add(proposal.proposal_id)

    def _applicability_matches(self, proposal: StrategicProposal,
                               observation: HarnessObservation, *,
                               during_execution: bool = False) -> bool:
        return not self._applicability_failures(
            proposal, observation, during_execution=during_execution)

    def _applicability_failures(self, proposal: StrategicProposal,
                                observation: HarnessObservation, *,
                                during_execution: bool = False) -> list[str]:
        conditions = proposal.applicability_conditions
        if not conditions:
            return []
        failures: list[str] = []
        if conditions.get("scene_id") and conditions["scene_id"] != self.scene_id:
            failures.append("scene_id")
        expected_distance = conditions.get("screenshot_similarity_max_distance")
        if expected_distance is not None and not during_execution:
            current = self.explorer.assessor.last_features
            if current is None or not proposal.context_fingerprint:
                failures.append("screenshot_similarity_unavailable")
            elif self.temporal_memory.hash_distance(
                    proposal.context_fingerprint, current.perceptual_hash) > expected_distance:
                failures.append("screenshot_similarity")
        visual_state = conditions.get("visual_state", "any")
        features = self.explorer.assessor.last_features
        if visual_state != "any":
            if features is None:
                failures.append("visual_state_unavailable")
            else:
                observed_state = "moving" if features.difference > 0.03 else "stagnant"
                if visual_state != observed_state:
                    failures.append("visual_state")
        held = tuple(sorted((observation.held_state or {}).get("keys", ())))
        required_held = conditions.get("held_keys")
        if not during_execution and required_held is not None and held != tuple(sorted(required_held)):
            failures.append("held_keys")
        remaining = observation.remaining_s
        if remaining is not None:
            low, high = conditions.get("remaining_time_min_s"), conditions.get("remaining_time_max_s")
            if low is not None and remaining < low:
                failures.append("remaining_time_min_s")
            if high is not None and remaining > high:
                failures.append("remaining_time_max_s")
        return failures

    def _schedule(self, observation: HarnessObservation) -> None:
        if not observation.episode_id or not observation.observation_id or not observation.screenshot_path:
            self.metrics["inference_errors"].append("observation lacks episode, id, or screenshot provenance")
            return
        source_time = observation.captured_at_monotonic_s or time.monotonic()
        if self.temporal_memory_enabled:
            self.temporal_memory.mark_strategically_relevant(
            observation.observation_id or f"step:{observation.step_index}"
            )
        candidates = self.explorer.action_candidates()
        facts = list(observation.game_knowledge.facts if observation.game_knowledge else ())
        facts.append(KnowledgeFact("cpu_action_candidates", json.dumps(candidates), 1.0,
                                   observation.observation_id))
        latency_values = sorted(float(value) for value in self.metrics["inference_latency_s"]
                                if isinstance(value, (int, float)))
        if latency_values:
            p95 = latency_values[min(len(latency_values) - 1,
                                     int(0.95 * (len(latency_values) - 1)))]
            facts.append(KnowledgeFact("measured_inference_latency",
                json.dumps({"mean_s": sum(latency_values) / len(latency_values),
                            "p95_s": p95}), 1.0, observation.observation_id))
        public_controls = getattr(getattr(self._game, "player", None), "controls", None)
        facts.append(KnowledgeFact("macro_runtime_limits",
            json.dumps({"horizon_s": self.macro_horizon_s,
                        "allowed_keys": sorted(getattr(public_controls, "allowed_keys", ()) or ()),
                        "remaining_s": observation.remaining_s}),
            1.0, observation.observation_id))
        if self._proposal and self._proposal.guidance:
            facts.append(KnowledgeFact("previous_strategic_guidance",
                                       json.dumps({name: getattr(self._proposal.guidance, name)
                                                   for name in self._proposal.guidance.__dataclass_fields__}),
                                       1.0, self._proposal.request.observation_id))
        if self.strategic_context_enabled and self.strategic_state:
            facts.append(KnowledgeFact("persistent_strategic_state",
                                       json.dumps(self.strategic_state, ensure_ascii=False),
                                       float(self.strategic_state.get("confidence", 0.5)),
                                       observation.observation_id))
        memory_context = tuple(self.temporal_memory.historical_context(
            Path(observation.screenshot_path),
            current_archive_path=observation.screenshot_archive_path,
            max_images=6, max_effects=12
        )) if self.temporal_memory_enabled and observation.screenshot_path else ()
        all_context = tuple(memory_context)
        self.metrics["context_image_counts"].append(
            1 + sum(e.type == "image" for e in all_context))  # plus current screenshot
        self.metrics["context_text_chars"].append(sum(len(e.text or "") for e in all_context))
        self.metrics["temporal_memory_bytes"].append(sum(
            item.screenshot.stat().st_size for item in self.temporal_memory.selected(max_images=6)
            if item.screenshot.is_file()))
        public_info = dict(observation.public_info or {})
        public_info["cpu_action_candidates"] = candidates
        public_info["runtime_constraints"] = {
            "scene_id": self.scene_id,
            "macro_horizon_s": self.macro_horizon_s,
            "measured_inference_latency_s": {
                "mean": (sum(latency_values) / len(latency_values)) if latency_values else None,
                "p95": (latency_values[min(len(latency_values) - 1,
                    int(.95 * (len(latency_values) - 1)))] if latency_values else None),
            },
        }
        public_info["inference_deadline_monotonic_s"] = source_time + REQUEST_DEADLINE_S
        augmented = replace(observation, game_knowledge=GameKnowledge(tuple(facts), source_time),
                            memory_context=memory_context, scene_id=self.scene_id,
                            public_info=public_info,
                            recent_observations=(), frame_history=())
        fingerprint = (self.explorer.assessor.last_features.perceptual_hash
                       if self.explorer.assessor.last_features else None)
        request = StrategicRequest(
            request_id=uuid.uuid4().hex,
            episode_id=observation.episode_id,
            observation_id=observation.observation_id,
            observation_monotonic_s=source_time,
            deadline_monotonic_s=source_time + REQUEST_DEADLINE_S,
            objective="maximize visible progress while sustaining autonomous CPU control",
            source_scene_id=self.scene_id,
            source_scene_hash=fingerprint,
            candidate_ids=tuple(candidate["id"] for candidate in candidates),
        )
        self.metrics["inference_requests_started"] += 1
        self.metrics["proposal_ids"].append(request.request_id)
        self.metrics["inference_events"].append({"request_id": request.request_id,
            "episode_id": request.episode_id, "observation_id": request.observation_id,
            "state": "scheduled", "deadline_monotonic_s": request.deadline_monotonic_s})
        self._task_request_id = request.request_id
        self._task = asyncio.create_task(self.propose(request, augmented))

    async def propose(self, request: StrategicRequest,
                      observation: HarnessObservation) -> StrategicProposal:
        """AsyncStrategicReasoner implementation using the selected profile/backend."""
        started = time.monotonic()
        self.metrics["model_calls"] += 1
        structured_mode = self.response_mode in {"v5-structured", "v5.1-structured"}
        if structured_mode:
            self.metrics["structured_response_attempts"] += 1
        timeout_s = max(0.001, request.deadline_monotonic_s - time.monotonic())
        try:
            async with asyncio.timeout(timeout_s):
                decision = await self.vlm.step(observation)
        except TimeoutError:
            raise
        inference_duration = max(0.0, time.monotonic() - started)
        self.metrics["inference_latency_s"].append(inference_duration)
        if structured_mode:
            self.metrics["structured_response_received"] += 1
        self.metrics["model_responses_received"] = int(
            self.metrics.get("model_responses_received", 0)
        ) + 1
        for key, value in (decision.usage or {}).items():
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                self.metrics["tokens"][key] = self.metrics["tokens"].get(key, 0) + int(value)
        try:
            response_mode, response_reason = "strategic", None
            self.metrics["macro_generation_attempts"] += int(self.response_mode in {"macro-first", "v5-structured", "v5.1-structured"})
            self.metrics["raw_model_outputs"].append(
                decision.structured_response if structured_mode else decision.note)
            applicability = ""
            max_program_age_s = self.immediate_max_age_s
            staged_update = None
            applicability_conditions: dict[str, Any] = {}
            guidance_candidate_ids: tuple[str, ...] = ()
            if structured_mode:
                response = validate_v5_response(
                    decision.structured_response,
                    candidate_ids=set(request.candidate_ids),
                    v51=self.response_mode == "v5.1-structured")
                response_mode = response["mode"]
                response_reason = response["reason"]
                cpu_guidance = response.get("guidance", {}) if self.response_mode == "v5.1-structured" else {}
                preferred = tuple(cpu_guidance.get("preferred_actions", ()))
                ineffective = tuple(cpu_guidance.get("ineffective_actions", ()))
                trial_duration = cpu_guidance.get("recommended_trial_duration_s")
                if not self.strategic_guidance_enabled:
                    preferred, ineffective, trial_duration = (), (), None
                guidance = StrategicGuidance(
                    scene_interpretation=response["scene_interpretation"],
                    immediate_objective=response["sub_objective"] or response["objective"],
                    discovered_mechanics=tuple(response["mechanics"][:16]),
                    preferred_actions=preferred, ineffective_actions=ineffective,
                    recommended_trial_duration_s=trial_duration,
                    rationale=response["action_assessment"], scene_dependent=True,
                )
                staged_update = {
                    "persistent_knowledge": {
                        "mechanics": response["mechanics"][:16],
                        "confidence": response["confidence"],
                        "provenance": response["provenance"],
                    },
                    "scene_state": {"objective": response["objective"], "sub_objective": response["sub_objective"],
                    "progress_evidence": response["progress_evidence"],
                    "landmarks": response["landmarks"][:16],
                    "last_action_assessment": response["action_assessment"],
                    "previous_intended_program": response["program"]["source"],
                    "previous_program_applicability": response["program"]["applicability"],
                    "confidence": response["confidence"], "provenance": response["provenance"],
                    "updated_from_observation": request.observation_id,
                    },
                }
                if self.response_mode == "v5-structured":
                    # Preserve the historical V5 configuration exactly; V5.1 stages
                    # this update until proposal arbitration accepts it.
                    self.strategic_state = {
                        **staged_update["persistent_knowledge"],
                        **staged_update["scene_state"],
                    }
                    staged_update = None
                applicability = response["program"]["applicability"]
                program_source = response["program"]["source"] or None
                scene_dependent = response["program"]["scene_dependent"]
                max_program_age_s = min(30.0, response["program"]["max_age_s"])
                if self.response_mode == "v5.1-structured":
                    applicability_conditions = response["program"]["conditions"]
                    guidance_candidate_ids = tuple((*preferred, *ineffective))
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
        macro_id: str | None = None
        if program_source is not None:
            self.metrics["macros_generated"] += 1
            macro_id = uuid.uuid4().hex
            self.metrics["macro_ids"].append(macro_id)
            self.metrics["macro_events"].append({"macro_id": macro_id,
                "request_id": request.request_id, "state": "generated"})
            controls = getattr(getattr(self._game, "player", None), "controls", None)
            allowed_keys = set(getattr(controls, "allowed_keys", ()) or ())
            if structured_mode:
                # Lifecycle/restart controls are public controls but are intentionally
                # absent from the explorer's ordinary action candidates.
                allowed_keys.update(getattr(controls, "lifecycle_keys", ()) or ())
                public_controls = str(getattr(self.explorer, "public_brief", ""))
                if re.search(r"\bany\s+key\b", public_controls, re.IGNORECASE):
                    allowed_keys.update(PLAYWRIGHT_KEYS)
            try:
                compile_source = (normalize_provider_program(program_source,
                    max_horizon_s=self.macro_horizon_s)
                    if self.response_mode == "v5.1-structured" else program_source)
                if compile_source != program_source:
                    self.metrics["macro_normalizations"].append({
                        "macro_id": macro_id, "model_source": program_source,
                        "compiled_source": compile_source,
                    })
                action_program = compile_action_program(
                    compile_source,
                    allowed_keys=allowed_keys or None,
                    allow_mouse=bool(getattr(controls, "allow_clicks", True)),
                    width=int(getattr(self._game, "width", 1280)),
                    height=int(getattr(self._game, "height", 720)),
                    max_horizon_s=self.macro_horizon_s,
                    scene_dependent=scene_dependent,
                    repeat_interval_ms=self.discrete_key_interval_ms,
                )
                if structured_mode:
                    # A scene-checked strategic program cannot be arbitrated before
                    # its inference finishes. Give a positive model-supplied age a
                    # small measured-latency allowance, capped at the protocol's
                    # 30-second strategic validity window. Explicit zero remains
                    # immediate expiry, as requested by the response contract.
                    effective_program_age_s = max_program_age_s
                    if (self.response_mode == "v5.1-structured" and
                            max_program_age_s > 0):
                        effective_program_age_s = min(
                            30.0,
                            max(max_program_age_s, inference_duration + 2.0),
                        )
                    action_program = replace(action_program,
                        max_observation_age_s=(effective_program_age_s
                            if self.response_mode == "v5.1-structured" else
                            min(action_program.max_observation_age_s, max_program_age_s)))
                    if (self.response_mode == "v5.1-structured" and
                            action_program.coordinate_sensitive and
                            not (applicability_conditions.get("scene_id") or
                                 applicability_conditions.get("screenshot_similarity_max_distance") is not None)):
                        raise ActionProgramError(
                            "coordinate-sensitive macros require scene or screenshot applicability")
            except (ActionProgramError, TypeError, ValueError) as exc:
                self.metrics["macro_parse_failures"] += 1
                self.metrics["macros_rejected"] += 1
                self.metrics["macro_events"].append({"macro_id": macro_id,
                    "request_id": request.request_id, "state": "compilation_failed",
                    "reason": str(exc)[:300]})
                self._record_rejection(f"macro_parse_error:{exc}")
        proposal_id = uuid.uuid4().hex
        if macro_id:
            self.metrics["macro_events"].append({"macro_id": macro_id,
                "proposal_id": proposal_id, "state": "compiled" if action_program else "compilation_failed"})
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
            proposal_id=proposal_id,
            macro_id=macro_id,
            staged_strategic_update=staged_update,
            applicability_conditions=applicability_conditions,
            context_fingerprint=request.source_scene_hash,
            guidance_candidate_ids=guidance_candidate_ids,
        )

    async def cancel(self, request_id: str) -> None:
        """Cancel only the matching episode request; the CPU controller remains usable."""
        if self._task is not None and self._task_request_id == request_id:
            self.metrics["inference_requests_cancelled"] += 1
            self.metrics["inference_events"].append({"request_id": request_id,
                "state": "cancelled", "at_monotonic_s": time.monotonic()})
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
            self.metrics["telemetry_reconciliation"] = reconcile_lifecycle_metrics(self.metrics)
            return
        try:
            await asyncio.wait_for(asyncio.shield(self._task), timeout=REQUEST_DEADLINE_S + 5)
            proposal = self._collect_completed()
            if proposal is not None:
                self.metrics["proposals_rejected"] += 1  # no following observation to validate against
                self.metrics["proposal_events"].append({"proposal_id": proposal.proposal_id,
                    "request_id": proposal.request.request_id,
                    "state": "episode_ended_before_arbitration"})
                self.metrics["last_episode_guidance"] = proposal.guidance.immediate_objective if proposal.guidance else None
                if proposal.action_program is not None:
                    self.metrics["macros_rejected"] += 1
                    self.metrics["macro_events"].append({
                        "macro_id": proposal.macro_id,
                        "proposal_id": proposal.proposal_id,
                        "state": "rejected", "reason": "episode_ended_before_arbitration",
                    })
        except TimeoutError:
            if self._task is not None and self._task.done():
                self._collect_completed()
            else:
                await self.cancel(self._task_request_id or "")
        except asyncio.CancelledError:
            request_id = self._task_request_id
            if self._task is not None and self._task.cancelled() and request_id and not any(
                    event.get("request_id") == request_id and event.get("state") == "cancelled"
                    for event in self.metrics["inference_events"]):
                self.metrics["inference_requests_cancelled"] += 1
                self.metrics["inference_events"].append({
                    "request_id": request_id, "state": "cancelled",
                    "reason": "request cancelled during episode cleanup",
                    "at_monotonic_s": time.monotonic(),
                })
        except Exception as exc:
            self.metrics["inference_errors"].append(f"{type(exc).__name__}: {exc}")
        finally:
            if self._task is not None and not self._task.done():
                await self.cancel(self._task_request_id or "")
            if self._task is not None and self._task.done():
                self._task = None
                self._task_request_id = None
            self.metrics["telemetry_reconciliation"] = reconcile_lifecycle_metrics(self.metrics)

    async def close(self) -> None:
        self._closed = True
        if self._task is not None:
            await self.cancel(self._task_request_id or "")
        await self.vlm.close()
        await self.explorer.close()


__all__ = ["HybridHarness", "parse_guidance", "GUIDANCE_MAX_AGE_S", "IMMEDIATE_MAX_AGE_S"]
