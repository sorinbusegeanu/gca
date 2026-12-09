"""Asynchronous strategic guidance layered over the shared CPU explorer.

The VLM never executes browser inputs. It returns a one-step candidate action and
durable strategic guidance; arbitration and the GGA ActionExecutor remain in the
benchmark runtime.
"""

from __future__ import annotations

import asyncio
import contextlib
import copy
import difflib
import hashlib
import json
import logging
import math
import re
import shutil
import subprocess
import threading
import tempfile
import time
import uuid
from PIL import Image, ImageChops, ImageStat
from agents.types import ContextEntry
from agents.context_management import ContextManager
from functools import lru_cache
from dataclasses import asdict, replace
from pathlib import Path
from typing import Any, Mapping

logger = logging.getLogger(__name__)

from harnesses.actions import (ActionContract, ActionPlan, PLAYWRIGHT_KEYS,
                               normalize_key, validate_competition_actions)
from harnesses.base import Decision, GameKnowledge, HarnessContext, HarnessObservation, KnowledgeFact
from harnesses.cpu import AdaptiveExplorer, ExplorerConfig
from harnesses.cpu.adaptive_explorer import DYNAMIC_CANDIDATE_PREFIXES
from harnesses.cpu.frames import VisualAlgorithmWorker, VisualFrame
from harnesses.runtime import (ControllerProposal, StrategicGuidance,
                               StrategicProposal, StrategicRequest)
from harnesses.vlm import VLMConfig, VLMHarness
from harnesses.macros import (ActionProgramError, CompiledActionProgram,
                              COORDINATE_REGION_MAX_DISTANCE, MACRO_TERMINAL_COUNTERS,
                              MACRO_TERMINAL_STATES, MacroRuntimeConstraints, compile_action_program,
                              compile_typed_macro, macro_command_reference,
                              SCHEMA_SAFE_PLAYWRIGHT_KEYS,
                              macro_command_schema, normalize_provider_program,
                              validate_typed_macro)
from harnesses.vlm.temporal_memory import TemporalVisualMemory
from harnesses.generated_controller import (DECISION_BUDGET_S, GeneratedControllerSpec,
    IsolatedControllerRuntime, controller_validation_sequence, dry_run_controller,
    validate_controller_source)
from harnesses.strategy import StrategicEventDetector, StrategyTrial, assess_trial_outcome
from harnesses.objectives import (OBJECTIVE_SCHEMA, validate_objective_model,
    validate_objective_model_components,
    merge_objectives, select_current_objective, next_intermediate_objective,
    advance_lifecycle_entry_objective)
from harnesses.rewards import (INDICATOR_SCHEMA, ObjectiveRewardEngine,
    ProgressIndicator, RewardEvent)
from harnesses.cpu.programs import (ActionSequenceMemory, ExecutionProgressTracker,
    MechanicsHypothesis, MechanicsMemory, validate_program_definition)
from harnesses.cpu.behaviors import validate_reusable_behavior
from harnesses.capabilities import CapabilityConfig
from harnesses.tactical import TacticalConfig, TacticalWorker
from harnesses.cpu.tracking import (AutonomousObjectTracker, ObjectTracker,
                                    VisualEntityDescription)
from harnesses.cpu.spatial import (SpatialWorldModel, SpatialUpdateWorker,
    capability_evidence as spatial_capability_evidence)
from harnesses.lifecycle import (VisualLifecycleManager, RejectionFeedback,
    VisualKnowledgeMemory, causal_dispatched_actions, collect_eligible_dispatches,
    select_causal_dispatch, select_causal_action_identity,
    normalize_lifecycle_label, LIFECYCLE_LABELS)


GUIDANCE_MAX_AGE_S = 30.0
IMMEDIATE_MAX_AGE_S = 1.0
REQUEST_DEADLINE_S = 90.0


def _merge_confirmed_spatial_player(entities: list[dict[str, Any]], snapshot: Any, *,
                                    episode_id: str | None, scene_id: str | None,
                                    decision_timestamp_s: float) -> list[dict[str, Any]]:
    """Expose a fresh input-correlated spatial player track to CPU candidates.

    Entity recognition and spatial tracking run asynchronously and can publish
    different track subsets. A player claim is admitted only when the spatial
    snapshot itself validates its identity and remains applicable to this exact
    episode and scene.
    """
    if snapshot is None or not snapshot.player_track_id:
        return entities
    if (str(snapshot.episode_id) != str(episode_id) or
            str(snapshot.scene_id) != str(scene_id) or snapshot.scene_changed or
            not snapshot.player_claim_valid(str(snapshot.player_track_id),
                                            minimum_confidence=.6)):
        return entities
    try:
        decision_time = float(decision_timestamp_s)
        snapshot_time = float(snapshot.timestamp_s)
        player = snapshot.entities[str(snapshot.player_track_id)]
        source_time = float(player.source_timestamp_s)
        viewport_position = tuple(float(value) for value in player.viewport_position)
        freshness = float(player.freshness_s)
        identity_confidence = float(snapshot.player_identity_confidence)
        appearance_confidence = float(player.confidence)
    except (KeyError, TypeError, ValueError, AttributeError):
        return entities
    if (len(viewport_position) != 2 or
            not all(math.isfinite(value) for value in (*viewport_position,
                decision_time, snapshot_time, source_time, freshness,
                identity_confidence, appearance_confidence)) or
            snapshot_time > decision_time + .001 or
            decision_time - snapshot_time > .6 or
            source_time > snapshot_time + .001 or
            decision_time - source_time > .6 or freshness < 0 or freshness > .6):
        return entities
    player_id = str(snapshot.player_track_id)
    if any(str(row.get("track_id")) == player_id for row in entities):
        return entities
    merged = [*entities, {
        "track_id": player_id,
        "entity_type": player.semantic_role or "player",
        "semantic_role": "player",
        "centroid": viewport_position,
        "world_position": player.world_position,
        "velocity": player.velocity,
        "acceleration": player.acceleration,
        "confidence": min(identity_confidence, appearance_confidence),
        "missed_observations": 0,
        "captured_at_monotonic_s": source_time,
        "timestamp_s": source_time,
        "episode_id": str(episode_id),
        "scene_id": str(scene_id),
        "observation_id": player.source_observation_id,
        "spatial_source_observation_id": player.source_observation_id,
        "spatial_provenance": player.provenance,
        "player_identity_confidence": identity_confidence,
        "player_identity_provenance": snapshot.player_identity_provenance,
        "coordinate_space": "viewport_pixels",
    }]
    return merged


def _tactical_selection_event(*, request_id: str | None, candidate_id: str,
                              cpu_preferred_candidate_id: str | None,
                              final_candidate_id: str | None, final_owner: str,
                              has_executable_action: bool, observation_id: str,
                              arbitrated_at_monotonic_s: float) -> dict[str, Any]:
    """Describe tactical selection after all action owners have arbitrated."""
    selected = bool(final_owner == "cpu" and has_executable_action and
                    final_candidate_id == candidate_id)
    return {
        "request_id": request_id,
        "candidate_id": candidate_id,
        "selected": selected,
        "cpu_candidate_id": final_candidate_id,
        "cpu_preferred_candidate_id": cpu_preferred_candidate_id,
        "changed_cpu_decision": bool(selected and
            cpu_preferred_candidate_id != candidate_id),
        "final_owner": final_owner,
        "observation_id": observation_id,
        "arbitrated_at_monotonic_s": float(arbitrated_at_monotonic_s),
    }


def _reconcile_tactical_recommendation_event(
        recommendation_event: dict[str, Any], selection_event: Mapping[str, Any] | None
        ) -> dict[str, Any]:
    """Set recommendation influence only from the matching final arbitration."""
    matching = bool(selection_event and
        selection_event.get("request_id") == recommendation_event.get("request_id") and
        selection_event.get("observation_id") == recommendation_event.get("observation_id"))
    if not matching:
        recommendation_event.update(selected=False, changed_cpu_decision=False,
            final_owner=None, cpu_candidate_id=None,
            arbitration_evidence="matching_final_selection_unavailable")
        return recommendation_event
    recommendation_event.update(
        selected=bool(selection_event.get("selected")),
        changed_cpu_decision=bool(selection_event.get("changed_cpu_decision")),
        final_owner=selection_event.get("final_owner"),
        cpu_candidate_id=selection_event.get("cpu_candidate_id"),
        arbitrated_at_monotonic_s=selection_event.get("arbitrated_at_monotonic_s"),
        arbitration_evidence="matching_final_selection")
    return recommendation_event


def _context_size_metrics(entries: tuple[ContextEntry, ...] | list[ContextEntry],
                          system_prompt: str, response_schema: Mapping[str, Any], *,
                          model: str = "unknown", context_capacity: int | None = None,
                          completion_tokens: int = 0, tokenizer: Any | None = None,
                          image_processor: Any | None = None
                          ) -> dict[str, Any]:
    """Measure context in tokens, retaining byte counts only as diagnostics."""
    component_bytes: dict[str, int] = {}
    text_chars = 0
    image_bytes = 0
    image_count = 0
    for entry in entries:
        field_name = entry.field or "unclassified"
        if entry.type == "text":
            text = entry.text or ""
            encoded_size = len(text.encode("utf-8"))
            component_bytes[field_name] = component_bytes.get(field_name, 0) + encoded_size
            text_chars += len(text)
        elif entry.type == "image":
            image_count += 1
            try:
                path = entry.image_file()
                size = path.stat().st_size if path and path.is_file() else 0
            except OSError:
                size = 0
            component_bytes[f"{field_name}:image_bytes"] = (
                component_bytes.get(f"{field_name}:image_bytes", 0) + size)
            image_bytes += size
    system_bytes = len(system_prompt.encode("utf-8"))
    schema_bytes = len(json.dumps(response_schema, ensure_ascii=False,
                                   separators=(",", ":")).encode("utf-8"))
    component_bytes["system_prompt"] = system_bytes
    component_bytes["response_schema"] = schema_bytes
    content = [{"type": "text", "text": entry.text or ""} if entry.type == "text" else
               {"type": "image_url", "image_url": {"url": "historical"}}
               for entry in entries]
    content.append({"type": "text", "text": "Current game screen:"})
    content.append({"type": "image_url", "image_url": {"url": "current"}})
    manager = ContextManager(model=model, context_capacity=context_capacity,
                             tokenizer=tokenizer, image_processor=image_processor)
    estimate = manager.estimate({"messages": [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": content}],
        "response_format": {"type": "json_schema", "json_schema": {"schema": response_schema}},
        "max_tokens": completion_tokens})
    return {
        "context_component_bytes": component_bytes,
        "context_text_chars": text_chars,
        "context_image_bytes": image_bytes,
        "context_image_counts": image_count,
        "context_system_prompt_bytes": system_bytes,
        "context_schema_bytes": schema_bytes,
        "context_model": estimate.model,
        "context_capacity": estimate.context_capacity,
        "context_capacity_source": estimate.capacity_source,
        "context_message_count": estimate.message_count,
        "context_text_input_tokens": estimate.text_input_tokens,
        "context_image_input_tokens": estimate.image_input_tokens,
        "context_schema_tool_tokens": estimate.schema_tool_tokens,
        "context_completion_tokens": estimate.completion_tokens,
        "context_total_input_tokens": estimate.total_input_tokens,
        "context_total_tokens": estimate.total_tokens,
        "context_utilization": estimate.utilization,
    }


def _proposal_selection_reason(proposal: ControllerProposal) -> str:
    """Return a proposal's rationale without assuming an undeclared attribute."""
    reason = getattr(proposal, "reason", None)
    if isinstance(reason, str) and reason:
        return reason
    return str(getattr(proposal.decision, "note", "") or "")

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

V6_RESPONSE_SCHEMA = copy.deepcopy(V51_RESPONSE_SCHEMA)
V6_RESPONSE_SCHEMA["properties"]["mode"]["enum"] = ["cpu", "strategic", "macro", "controller"]
V6_RESPONSE_SCHEMA["properties"]["controller_decision"] = {
    "type": "string", "enum": ["continue", "replace", "terminate"]}
V6_RESPONSE_SCHEMA["properties"]["controller"] = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "source": {"type": "string"}, "objective": {"type": "string"},
        "mechanics": {"type": "array", "items": {"type": "string"}},
        "visual_detection": {"type": "string"}, "action_selection": {"type": "string"},
        "applicability": {"type": "string"},
        "expected_progress": {"type": "array", "items": {"type": "string"}},
        "termination_conditions": {"type": "array", "items": {"type": "string"}},
        "handoff_conditions": {"type": "array", "items": {"type": "string"}},
        "max_age_s": {"type": "number", "minimum": 0, "maximum": 30},
        "max_lifetime_s": {"type": "number", "minimum": 1, "maximum": 120},
        "scene_dependent": {"type": "boolean"},
        "conditions": copy.deepcopy(V51_RESPONSE_SCHEMA["properties"]["program"]["properties"]["conditions"]),
        "ongoing_conditions": copy.deepcopy(V51_RESPONSE_SCHEMA["properties"]["program"]["properties"]["conditions"]),
    },
    "required": ["source", "objective", "mechanics", "visual_detection", "action_selection",
        "applicability", "expected_progress", "termination_conditions", "handoff_conditions",
        "max_age_s", "max_lifetime_s", "scene_dependent", "conditions",
        "ongoing_conditions"],
}
V6_RESPONSE_SCHEMA["required"].extend(["controller", "controller_decision"])

# Keep structured responses concise enough for local offline models to complete
# within the normal output budget. The full field set and meaning remain unchanged.
for _field, _limit in {
    "scene_interpretation": 180, "objective": 160, "sub_objective": 160,
    "progress_evidence": 180, "action_assessment": 200, "provenance": 120,
    "reason": 180,
}.items():
    V6_RESPONSE_SCHEMA["properties"][_field]["maxLength"] = _limit
for _field in ("mechanics", "landmarks"):
    V6_RESPONSE_SCHEMA["properties"][_field]["maxItems"] = 8
    V6_RESPONSE_SCHEMA["properties"][_field]["items"]["maxLength"] = 100
V6_RESPONSE_SCHEMA["properties"]["program"]["properties"]["source"]["maxLength"] = 500
V6_RESPONSE_SCHEMA["properties"]["program"]["properties"]["applicability"]["maxLength"] = 160
V6_RESPONSE_SCHEMA["properties"]["program"]["properties"]["conditions"]["properties"]["held_keys"]["items"]["maxLength"] = 40
for _field in ("preferred_actions", "ineffective_actions"):
    V6_RESPONSE_SCHEMA["properties"]["guidance"]["properties"][_field]["maxItems"] = 5
    V6_RESPONSE_SCHEMA["properties"]["guidance"]["properties"][_field]["items"]["maxLength"] = 64
for _field, _limit in {
    "objective": 160, "visual_detection": 220, "action_selection": 220,
    "applicability": 160,
}.items():
    V6_RESPONSE_SCHEMA["properties"]["controller"]["properties"][_field]["maxLength"] = _limit
V6_RESPONSE_SCHEMA["properties"]["controller"]["properties"]["source"]["maxLength"] = 12000
for _field in ("mechanics", "expected_progress", "termination_conditions", "handoff_conditions"):
    V6_RESPONSE_SCHEMA["properties"]["controller"]["properties"][_field]["maxItems"] = 8
    V6_RESPONSE_SCHEMA["properties"]["controller"]["properties"][_field]["items"]["maxLength"] = 120

COMPACT_RESPONSE_SCHEMA_VERSION = "gca-compact-v1"
V7_RESPONSE_SCHEMA_VERSION = "gca-v7-coaching-v1"
V71_RESPONSE_SCHEMA_VERSION = "gca-v7.1-coaching-v1"
V80_RESPONSE_SCHEMA_VERSION = "gca-v8.0-objectives-v2"
V81_RESPONSE_SCHEMA_VERSION = "gca-v8.1-objectives-visual-v3"
V81B_RESPONSE_SCHEMA_VERSION = "gca-v8.1b-minimal-v1"
V81C_RESPONSE_SCHEMA_VERSION = "gca-v8.1c-request-v1"
V81C_OBJECTIVE_INIT_V2_SCHEMA_VERSION = V81C_RESPONSE_SCHEMA_VERSION + ":objective_understanding_v2"
V81D_RESPONSE_SCHEMA_VERSION = "gca-v8.1d-ultra-minimal-v1"
V81F_RESPONSE_SCHEMA_VERSION = "gca-v8.1f-tactical-memory-v1"
V81_MINIMAL_MODES = frozenset({"v8.1b-coaching", "v8.1c-coaching",
                               "v8.1d-coaching", "v8.1e-coaching",
                               "v8.1f-coaching"})
V7_RESPONSE_MODES = frozenset({"v7-coaching", "v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES})


def classify_inference_failure(*, state: str, reason: str = "") -> str:
    """Normalize inference terminal causes for traces and offline reconciliation."""
    text = reason.lower()
    if state == "parsing_failed":
        return "response_parsing_failure"
    if state == "timed_out" or "timeout" in text or "timed out" in text:
        return "inference_timeout"
    if state == "failed":
        return "provider_failure"
    if state == "cancelled":
        if any(token in text for token in ("episode", "shutdown", "cleanup", "lifecycle")):
            return "expected_episode_end_cancellation"
        return "unexpected_cancellation"
    if "schema" in text or "validation" in text:
        return "schema_validation_failure"
    if "applicab" in text or "stale" in text:
        return "applicability_rejection"
    return "unknown"

V81B_COACHING_PROMPT = """You are playing a game. Your objective is to achieve the highest possible gameplay progress.

Examine the current screenshot, game instructions, available controls and recent action outcomes.

Identify what is happening and what immediate goal would best advance the game objective.

Recommend actions that achieve this goal. Continue successful approaches and change ineffective approaches.

If the game displays a start screen, menu, dialog, death screen or restart screen, prioritize the action required to enter or resume gameplay.

Use the supplied candidate IDs when recommending or discouraging individual actions.

When a short sequence of actions would be more effective, provide a macro using the supplied macro command definitions.

Base recommendations on the current screen and observed action outcomes.

Evaluate these reusable behaviors whenever tracked opportunities or learned mechanics support them: `follow_target` approaches a fresh target/resource; `avoid_threat` moves away from a fresh threat; `intercept_target` leads a moving target using estimated velocity; `maintain_position` corrects deviation from a useful visible region; `repeat_interaction` repeats a physically verified productive control; `follow_path` follows a current navigable path. State the prerequisites in the proposal: fresh player/target tracks, measured target motion, a grounded useful region, a validated interaction, or a current path, respectively. When one is applicable, return a structured `reusable_behavior` with objective, target entity type or region, documented controls, bounded parameters, and observable completion/failure conditions. Pair it with `program_definition` for expected visible progress and scene/lifecycle/entity/objective applicability. Omit it only when current evidence does not support the prerequisites.

Return only the structured response. Keep the situation and goal concise."""

V85_STRATEGY_REASSESSMENT_PROMPT = """Reassess the current strategy using the current screenshot, public instructions, objective progress, execution outcomes, and the supplied history.

Continue a productive strategy while its objective and applicability remain valid. Adjust it when progress is uncertain. Replace or explore when objective progress regresses, the strategy repeatedly stagnates, or its conditions no longer apply.

Choose an intermediate objective that supports the primary objective. Do not repeat an unsuccessful approach under equivalent conditions unless new evidence or changed conditions make it relevant.

Evaluate the six reusable behaviors before selecting an execution mechanism: `follow_target` approaches a fresh useful target, `avoid_threat` increases separation from a threat, `intercept_target` leads a moving target, `maintain_position` corrects drift from a useful region, `repeat_interaction` repeats a verified productive interaction, and `follow_path` follows a current navigation route. Require the corresponding fresh player/target, motion, region, learned interaction, or route evidence. For an applicable behavior, return `execution_mechanism=behavior`, its structured `reusable_behavior` definition, and a paired `program_definition` with expected progress, applicability, completion and failure conditions. Select cpu for exploration, macro for confirmed fixed sequences, and controller only for more complex closed-loop tasks. Treat small samples as uncertain. Continue a productive behavior while it remains applicable and progresses.

When the objective changes, return its existing addressed_objective_id. A behavior definition must use current tracked entities, documented controls, and explicit completion/failure conditions. A macro must use the supplied command definitions. Return only the structured response."""

_OUTCOME_CONDITION_SCHEMA = {"type": "object", "additionalProperties": False,
    "properties": {"kind": {"type": "string", "enum": ["indicator", "lifecycle", "entity_present", "entity_absent"]},
        "indicator_id": {"type": "string", "maxLength": 64},
        "operator": {"type": "string", "enum": ["eq", "gte", "lte"]},
        "value": {"type": ["number", "string", "boolean"]},
        "state": {"type": "string", "enum": ["active", "title", "loading", "overlay", "failure", "success", "recovery"]},
        "entity_type": {"type": "string", "maxLength": 64}},
    "required": ["kind"]}
_PROGRAM_DEFINITION_SCHEMA = {"type": "object", "additionalProperties": False,
    "properties": {"objective": {"type": "string", "minLength": 1, "maxLength": 160},
        "expected_progress": {"type": "array", "maxItems": 4,
            "items": {"type": "string", "minLength": 1, "maxLength": 120}},
        "applicability": {"type": "object", "additionalProperties": False,
            "properties": {"scene_ids": {"type": "array", "maxItems": 8, "items": {"type": "string"}},
                "lifecycle_states": {"type": "array", "maxItems": 8, "items": {"type": "string"}},
                "entity_type": {"type": ["string", "null"], "maxLength": 64},
                "objective_id": {"type": ["string", "null"], "maxLength": 64}}},
        "completion_condition": _OUTCOME_CONDITION_SCHEMA,
        "failure_condition": _OUTCOME_CONDITION_SCHEMA},
    "required": ["objective", "expected_progress", "applicability", "completion_condition", "failure_condition"]}
_REUSABLE_BEHAVIOR_SCHEMA = {"type": "object", "additionalProperties": False,
    "properties": {"behavior_type": {"type": "string", "enum": ["follow_target", "avoid_threat", "intercept_target", "maintain_position", "repeat_interaction", "follow_path"]},
        "objective": {"type": "string", "minLength": 1, "maxLength": 160},
        "target_entity_type": {"type": ["string", "null"], "maxLength": 64},
        "target_region": {"type": ["array", "null"], "minItems": 4, "maxItems": 4,
            "items": {"type": "number", "minimum": 0, "maximum": 1}},
        "controls": {"type": "object", "additionalProperties": False,
            "properties": {key: {"type": "string", "maxLength": 32}
                for key in ("up", "down", "left", "right")}},
        # Codex strict structured outputs do not support maxProperties or
        # arbitrary-key objects. Enumerate the supported behavior parameters;
        # the runtime validator still enforces the tighter eight-value cap.
        "parameters": {"type": "object", "additionalProperties": False,
            "properties": {
                "lookahead_s": {"type": "number", "minimum": 0, "maximum": 1.5},
                "lookahead_px": {"type": "number", "minimum": 0, "maximum": 512},
                "tolerance_px": {"type": "number", "minimum": 0, "maximum": 512},
                "duration_s": {"type": "number", "minimum": 0.05, "maximum": 0.2},
                "path_color_ranges": {"type": "array", "maxItems": 4,
                    "items": {"type": "object", "additionalProperties": False,
                        "properties": {
                            "lower": {"type": "array", "minItems": 3, "maxItems": 3,
                                "items": {"type": "integer", "minimum": 0, "maximum": 255}},
                            "upper": {"type": "array", "minItems": 3, "maxItems": 3,
                                "items": {"type": "integer", "minimum": 0, "maximum": 255}}},
                        "required": ["lower", "upper"]}},
                "color_space": {"type": "string", "enum": ["RGB", "HSV"]},
                "forward": {"type": "string", "enum": ["auto", "increasing", "decreasing"]},
                "horizontal": {"type": "boolean"},
                "interaction": {"type": "object", "additionalProperties": False,
                    "properties": {
                        "action": {"type": "string", "enum": ["press_key", "press_keys", "click", "click_hold"]},
                        "key": {"type": "string", "maxLength": 32},
                        "keys": {"type": "array", "maxItems": 8,
                            "items": {"type": "string", "maxLength": 32}},
                        "x": {"type": "number", "minimum": 0, "maximum": 100000},
                        "y": {"type": "number", "minimum": 0, "maximum": 100000},
                        "button": {"type": "string", "enum": ["left", "right", "middle"]},
                        "duration": {"type": "number", "minimum": 0.05, "maximum": 0.2}},
                    "required": ["action", "key", "keys", "x", "y", "button", "duration"]}}},
        "completion_condition": _OUTCOME_CONDITION_SCHEMA,
        "failure_condition": _OUTCOME_CONDITION_SCHEMA},
    "required": ["behavior_type", "objective", "target_entity_type", "target_region",
        "controls", "parameters", "completion_condition", "failure_condition"]}

V81D_COACHING_PROMPT = """Maximize gameplay progress. Examine the current screen, game instructions and recent action outcomes. Identify the immediate goal and recommend effective actions or a short executable macro. Continue successful approaches and change ineffective ones. Prioritize entering or resuming gameplay when necessary."""

INITIAL_PROGRESS_INDICATOR_SCHEMA: dict[str, Any] = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "indicator_id": {"type": "string", "minLength": 1, "maxLength": 64},
        "label": {"type": "string", "minLength": 1, "maxLength": 80},
        "category": {"type": "string", "enum": ["score", "resource", "health", "progress", "objective", "penalty", "terminal", "other"]},
        "value_type": {"type": "string", "enum": ["numeric", "boolean", "categorical", "proportional", "count", "spatial", "event"]},
        "region": {"type": "array", "minItems": 4, "maxItems": 4,
            "description": "Normalized screenshot [x,y,width,height] region.",
            "items": {"type": "number", "minimum": 0, "maximum": 1}},
        "extraction_method": {"type": "string", "enum": ["numeric_ocr", "visual_template", "color_fill", "connected_components", "region_change", "spatial_measurement"]},
        "reward_direction": {"type": "string", "enum": ["increase", "decrease", "target", "target_range", "state_transition", "event_occurrence"]},
        "importance": {"type": "number", "minimum": 0, "maximum": 1},
        "confidence": {"type": "number", "minimum": 0, "maximum": 1},
        "evidence": {"type": "string", "minLength": 1, "maxLength": 240},
        "attribution_mode": {"type": "string", "enum": [
            "action_dependent", "passive", "mixed", "delayed_action", "held_input"]},
        "expected_action_kinds": {"type": "array", "maxItems": 8,
            "items": {"type": "string", "minLength": 1, "maxLength": 64}},
    },
    "required": ["indicator_id", "label", "category", "value_type", "region",
        "extraction_method", "reward_direction", "importance", "confidence", "evidence",
        "attribution_mode", "expected_action_kinds"],
}


def _expand_initial_progress_indicator(value: Any) -> dict[str, Any]:
    """Fill runtime-owned provenance and conservative defaults for compact discovery."""
    if not isinstance(value, dict) or set(value) != set(INITIAL_PROGRESS_INDICATOR_SCHEMA["properties"]):
        raise ValueError("initial progress indicator fields do not match the compact contract")
    indicator = dict(value)
    attribution_mode = indicator["attribution_mode"]
    expected_action_kinds = indicator["expected_action_kinds"]
    if (attribution_mode in {"action_dependent", "mixed", "delayed_action"} and
            not expected_action_kinds):
        raise ValueError(
            f"{attribution_mode} progress indicator requires expected_action_kinds for reward attribution")
    indicator.update({
        "objective_id": "primary",
        "applicability": "active gameplay; current episode screenshot region",
        "max_effect_delay_s": 2.0,
        "extraction_parameters": {
            **({"numeric_format": "auto"} if indicator.get("extraction_method") == "numeric_ocr" else {}),
            "attribution_mode": indicator["attribution_mode"],
            "expected_action_kinds": list(indicator["expected_action_kinds"]),
        },
        "applicability_conditions": {"lifecycle_states": ["active"],
                                     "objective_ids": ["primary"]},
    })
    # These fields belong to the compact model contract. The runtime
    # ProgressIndicator stores them in extraction_parameters; retaining them
    # at top level makes the strict runtime validator reject the definition.
    indicator.pop("attribution_mode", None)
    indicator.pop("expected_action_kinds", None)
    return indicator


def _coaching_sub_objective(coaching_goal: Any,
                            objective_model: Mapping[str, Any] | None) -> str:
    """Prefer fresh per-request coaching over a potentially stale stored claim."""
    if isinstance(coaching_goal, str) and coaching_goal.strip():
        return coaching_goal.strip()
    if not isinstance(objective_model, Mapping):
        return ""
    current_id = objective_model.get("current_id")
    current = next((item for item in objective_model.get("intermediate", ())
                    if isinstance(item, Mapping) and item.get("id") == current_id), None)
    claim = current.get("claim", {}) if isinstance(current, Mapping) else {}
    if isinstance(claim, Mapping) and isinstance(claim.get("text"), str):
        return claim["text"]
    primary = objective_model.get("primary", {})
    return primary.get("text", "") if isinstance(primary, Mapping) else ""

V81C_PROMPTS = {
    "lifecycle_recovery": "Examine the current screenshot and recent recovery attempts. Identify the current game state and determine the action required to enter or resume active gameplay. If a previous recovery action failed, recommend an alternative supported by the visible screen and available controls. Return the lifecycle state, concise visible evidence and the recommended recovery macro.",
    "rejection_investigation": "Inspect the current screenshot and recent physically executed actions with their observed effects. Identify only explicit visible indicators that an action was rejected. For each indicator, report its localized screen region, meaning, and the associated action only when evidence supports attribution. Do not infer rejection from lack of progress alone. Return visual findings; do not recommend or execute actions.",
    "objective_understanding": "Use the public instructions and first informative screenshot to initialize gameplay immediately. Return a compact objective_model with the primary objective, the most useful immediate intermediate objective, visible progress-indicator claims, resources and constraints. Also return up to four typed progress_indicators using the compact supplied schema for visible, measurable HUD or playfield indicators. The runtime binds each definition to this screenshot and primary objective. Return [] only when no indicator can be measured reliably. Also return initial_guidance with one actionable sub-objective, a concise approach and only supplied candidate IDs. List up to three essential mechanics hypotheses as unconfirmed hypotheses, never as facts. Cite screenshot claims with the exact current observation ID and public-instruction claims with public_instruction. Preserve established identities. Never use evaluator scores.",
    "indicator_discovery": "Use the accepted objectives, public instructions and current screenshot. Find visible HUD or playfield indicators whose changes show objective progress, setbacks, or terminal outcomes. Return progress_indicators using the supplied schema. Each region is [x,y,width,height] normalized to 0..1. objective_id must be 'primary' or an ID present in the accepted objective model. Use numeric_ocr for numeric/proportional/count values, color_fill for numeric/proportional bars, connected_components for counts, spatial_measurement for spatial values, visual_template for boolean/categorical/event states, and region_change only for explicitly objective-related transitions. Choose attribution_mode explicitly. For action-dependent, mixed or delayed_action modes, provide expected_action_kinds using exact allowed controls or canonical action semantics supported by the public instructions; do not leave them empty. Use passive only when changes occur independently of physical input; use held_input only when the effect requires sustained input. Use a supported reward_direction for the value_type. Give concise visual evidence and current observation provenance where the schema requests it. Never use evaluator scores. Return an empty list only when no visible, measurable indicator can be identified; do not invent values or controls.",
    "entity_discovery": "Inspect the current screenshot and public game controls. When CPU-discovered track boxes are supplied, enrich those tracks using their stable track IDs when they match visible entities. Describe at most six visually distinctive entities useful for objective progress, survival, or interaction. Include a player only when the controlled entity is clearly visible in this exact screenshot; instructions alone do not establish its visible location. Assign semantic_role=player when the screenshot and public controls together identify the controlled physical entity. The structured semantic_role is the classification; visual_evidence describes visible pixels and need not repeat words such as player, controlled, avatar, or character. Do not omit a source-grounded player only because those words are absent. Distinguish the entity from cursor or reticle graphics using the actual screenshot and pointer position. Player definitions must use recognition_method=template and a tight template_region around the complete visible entity, separate from cursor/reticle graphics. Broad color or edge segmentation alone is not specific enough to preserve player identity. If the controlled entity cannot be isolated, omit the player and return grounded definitions so discovery can retry with a later frame. Never describe a cursor, crosshair, reticle, hover highlight, selection marker, HUD text, or background texture as a player. An actionable role must be a specific visible object or object class the instructions say can be acted on; do not label terrain/background as a target without explaining actionability. Prioritize whichever required role is listed as missing. When visible, include moving entities, threats, and newly actionable objects even when player and target roles are already known. Preserve accurate accepted definitions and correct supplied validation feedback. Use semantic_role from player, target, resource, threat, interactable, objective, obstacle, environment. Give a stable lowercase entity_type, exact source_observation_id, visible distinguishing characteristics, normalized search_region, recognition_method (color, edges, or template), component min_area/max_area, applicability, and recognition parameters. Both search_region and template_region use normalized [x, y, width, height] coordinates relative to the full screenshot. x and y are in [0,1); width and height must be positive; x + width and y + height must each be <= 1. Express min_area/max_area in original screenshot pixels. For template matching, ensure these bounds contain the full template_region crop area because that crop defines the matched bounding box. In applicability, use exact current scene IDs and lifecycle_states only from unknown, uncertain, title, overlay, loading, active, failure, success, recovery, recovery_exhausted; use the lifecycle state supported by the current screenshot; if uncertain, use uncertain rather than assuming active. For color use color_ranges in Pillow RGB/HSV 0..255 channel bounds; for template give a valid template_region in this screenshot. Do not invent entities or use evaluator state.",
    "mechanics_discovery": "Use public observations to form at most one testable mechanics hypothesis. Name a supplied action candidate and applicable context, then define an observable predicate: indicator_change (increase/decrease/change), target_state, entity_appearance, entity_disappearance, entity_movement (minimum distance), rejection, or lifecycle_transition. State the expected outcome and bounded observation window. Proposed actions are not evidence until the candidate's physical dispatch is observed; unavailable evidence must remain uncertain.",
    "controller_development": "Develop a short execution program for the current gameplay goal. Evaluate all six reusable behaviors: follow_target approaches a fresh useful target; avoid_threat increases distance from a fresh threat; intercept_target leads a moving target using measured velocity; maintain_position corrects deviation from a useful visible region; repeat_interaction repeats an interaction with confirmed positive outcomes; follow_path follows a current valid navigation path. Require fresh, source-grounded prerequisites and documented controls. When applicable, return execution_mode=behavior with a structured reusable_behavior (type, objective, target entity or region, controls, parameters, completion and failure conditions) and program_definition (expected visible progress and applicability). Otherwise choose CPU exploration, a supported macro, or a closed-loop controller based on evidence. Ground every proposal in current observations and observed action outcomes.",
    "strategy_reassessment": V85_STRATEGY_REASSESSMENT_PROMPT,
}
V81C_PROMPTS["entity_discovery"] += (
    " Also return up to four compact progress_indicators for clearly visible numeric HUD or playfield values "
    "that track the accepted primary objective. Use exact visible labels and normalized regions; return an empty "
    "array when none is measurable. For each, choose an attribution_mode; action-dependent, mixed and delayed_action "
    "indicators must name expected_action_kinds grounded in the public controls, while passive is only for progress "
    "independent of input. This lets one screenshot-grounded discovery request initialize player tracking and "
    "objective measurement together. Do not infer evaluator scores or invent regions."
)
OBJECTIVE_INIT_V2_PROMPT = (
    "Identify the primary objective and the most useful immediate objective from the public game instructions "
    "and current screenshot. Preserve established objective identities. Ground each claim in supplied public or "
    "visual evidence, cite the current observation ID for visual claims, and state uncertainty honestly. "
    "Also return up to four compact progress_indicators for clearly visible measurable HUD or playfield values "
    "that track the primary objective. Use exact visible labels and normalized regions. Return an empty array only "
    "when this screenshot has no measurable progress indicator. Choose attribution_mode explicitly and name grounded "
    "expected_action_kinds for action-dependent, mixed or delayed_action indicators. Do not infer evaluator scores "
    "or invent regions. "
    "Return only the compact objective model and progress_indicators; mechanics and action recommendations use later requests."
)


def _final_execution_mode(*, macro_selected: bool, generated_controller: bool,
                          controller_preserved: bool, controller_terminated: bool,
                          immediate_used: bool, requested_mode: str | None) -> str:
    if macro_selected:
        return "macro"
    if generated_controller or controller_preserved:
        return "controller"
    if immediate_used:
        return "immediate"
    return "cpu"


def _broaden_stale_entity_search_regions(
        descriptions: list[VisualEntityDescription], *,
        source_capture_timestamp_s: float | None,
        registered_at_monotonic_s: float,
        timestamp_uncertain: bool = False,
        max_source_age_s: float = .6
        ) -> tuple[list[VisualEntityDescription], float | None, bool]:
    """Keep source-grounded appearance, but discard stale normalized locations."""
    try:
        source_s = float(source_capture_timestamp_s)
        registered_s = float(registered_at_monotonic_s)
        age_s = registered_s - source_s
    except (TypeError, ValueError):
        age_s = float("inf")
    valid_age = math.isfinite(age_s) and age_s >= 0
    stale = timestamp_uncertain or not valid_age or age_s > max_source_age_s
    if stale:
        descriptions = [replace(item, region=None)
            if item.semantic_role in {"player", "target", "resource", "threat",
                "interactable", "objective", "obstacle"} else item
            for item in descriptions]
    return descriptions, age_s if valid_age else None, stale
V7_COACHING_INSTRUCTIONS = """You are the strategic coach for a continuously running CPU game agent. React to triggering events and compare the previous strategy's expected outcomes with actual inputs and visual effects. Keep the objective persistent when supported; choose continue, adjust, replace, or explore. Required fields: situation, objective, decision, preferred_actions, ineffective_actions, action_combinations, trial_duration_s, expected_outcomes, reassessment_conditions, mechanics, confidence, execution_mode. Candidate arrays must use exact IDs from the supplied list. Trial duration is 0.2, 0.4, 0.8, or null. Describe expected visible outcomes and reassessment conditions. Mechanics updates need confidence and provenance. Choose execution_mode=cpu, macro, or controller. For CPU, macro may be null or omitted. For macro, provide a short DSL program. For controller, provide a complete V6-compatible controller object and controller_decision=replace; set macro=null. Other modes may omit controller fields, or set controller=null and controller_decision=continue. Terminate only the exact active controller identified in runtime_constraints. Controller source is validated and isolated before activation. No evaluator state. Return JSON only."""

V7_RESPONSE_SCHEMA: dict[str, Any] = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "situation": {"type": "string", "maxLength": 180},
        "objective": {"type": "string", "maxLength": 160},
        "decision": {"type": "string", "enum": ["continue", "adjust", "replace", "explore"]},
        "preferred_actions": {"type": "array", "maxItems": 5, "items": {"type": "string"}},
        "ineffective_actions": {"type": "array", "maxItems": 5, "items": {"type": "string"}},
        "action_combinations": {"type": "array", "maxItems": 3,
            "items": {"type": "array", "maxItems": 3, "items": {"type": "string"}}},
        "trial_duration_s": {"type": ["number", "null"], "enum": [0.2, 0.4, 0.8, None]},
        "expected_outcomes": {"type": "array", "maxItems": 4, "items": {"type": "string", "maxLength": 120}},
        "reassessment_conditions": {"type": "array", "maxItems": 4, "items": {"type": "string", "maxLength": 120}},
        "mechanics": {"type": "array", "maxItems": 6, "items": {
            "type": "object", "additionalProperties": False,
            "properties": {"claim": {"type": "string", "maxLength": 100},
                "confidence": {"type": "number", "minimum": 0, "maximum": 1},
                "provenance": {"type": "string", "maxLength": 100}},
            "required": ["claim", "confidence", "provenance"]}},
        "confidence": {"type": "number", "minimum": 0, "maximum": 1},
        "execution_mode": {"type": "string", "enum": ["cpu", "macro", "controller"]},
        "macro": {"type": ["string", "null"], "maxLength": 500},
        "controller": {"type": ["object", "null"], "additionalProperties": False,
            "properties": copy.deepcopy(V6_RESPONSE_SCHEMA["properties"]["controller"]["properties"]),
            "required": list(V6_RESPONSE_SCHEMA["properties"]["controller"]["required"])},
        "controller_decision": {"type": "string", "enum": ["continue", "replace", "terminate"]},
    },
    "required": ["situation", "objective", "decision", "preferred_actions", "ineffective_actions",
        "action_combinations", "trial_duration_s", "expected_outcomes", "reassessment_conditions",
        "mechanics", "confidence", "execution_mode"],
}

V71_RESPONSE_SCHEMA: dict[str, Any] = copy.deepcopy(V7_RESPONSE_SCHEMA)
V71_RESPONSE_SCHEMA["properties"]["macro"] = {
    "type": "array", "maxItems": 64,
    "items": macro_command_schema(MacroRuntimeConstraints()),
}
V71_RESPONSE_SCHEMA["required"].append("macro")

V71_COACHING_INSTRUCTIONS = V7_COACHING_INSTRUCTIONS.replace(
    "For CPU, macro may be null or omitted. For macro, provide a short DSL program.",
    "Macro is always an array: provide at least one typed command for macro mode and an empty array for cpu or controller mode.",
).replace(
    "set macro=null.", "set macro=[].",
)
V71_COACHING_INSTRUCTIONS += """

Macro commands are structured JSON objects, never DSL strings or function calls.
The authoritative command fields, units, semantics and bounds follow. Use only the
commands permitted by the runtime schema and documented game controls.
""" + macro_command_reference(
    MacroRuntimeConstraints(), include_allowed_keys=False)
V71_COACHING_INSTRUCTIONS += """

Example macro value: [{"command":"hold","keys":["ArrowRight"],"duration_ms":800},
{"command":"tap","key":"Space","count":3,"interval_ms":200}]. The tap interval
is measured between successive key-down events. The executor releases each tap before
the next; each hold releases its keys at command completion. Coordinate commands must
be valid for the current screenshot and remain applicable when execution begins. Use
mouse commands only when enabled: [{"command":"click","x":320,"y":240,"button":"left"},
{"command":"drag","x1":320,"y1":240,"x2":400,"y2":240,"duration_ms":300,
"button":"left"}]. Keep every coordinate inside the runtime viewport. Use
CPU coaching for preferences among autonomous candidates, a macro for a short coherent
open-loop sequence, and a generated controller when actions need repeated visual
feedback. When the visible screen explicitly instructs a single start or restart
keypress, select macro mode and return one tap command for that key, with count 1 and
the minimum valid interval. Never use CPU mode for that single instructed keypress.
Use CPU coaching for ongoing exploration. Never use evaluator-only state.
For coordinate macros, use a conservative target-region similarity limit of 0.02; the
runtime checks the target at arbitration and again immediately before each coordinate
command. Missing, changed, displaced or replaced targets must reject or interrupt the macro.
"""


def validate_v7_response(value: Any, *, candidate_ids: set[str],
                         contract_name: str = "V7",
                         situation_max_chars: int = 180) -> dict[str, Any]:
    """Validate a V7 coach response against the originating action vocabulary."""
    required = set(V7_RESPONSE_SCHEMA["required"])
    if (not isinstance(value, dict) or not required <= set(value) or
            set(value) - (required | {"macro", "controller", "controller_decision"})):
        missing = sorted(required - set(value)) if isinstance(value, dict) else sorted(required)
        unexpected = sorted(set(value) - (required | {"macro", "controller", "controller_decision"})) if isinstance(value, dict) else []
        details = []
        if missing:
            details.append("missing: " + ", ".join(missing))
        if unexpected:
            details.append("unexpected: " + ", ".join(unexpected))
        raise ValueError(f"{contract_name} response fields do not match the coaching contract" +
                         (" (" + "; ".join(details) + ")" if details else ""))
    value = dict(value)
    normalizations: list[str] = []
    value.setdefault("macro", None)
    value.setdefault("controller", None)
    value.setdefault("controller_decision", "continue")
    if isinstance(value["macro"], str) and value["macro"].strip().casefold() in {
            "none", "null", "not_required", "not required", "no macro", "n/a"}:
        value["macro"] = None
        normalizations.append("macro_placeholder_to_null")
    if value["execution_mode"] != "controller" and value["controller"] is None and value["controller_decision"] == "replace":
        value["controller_decision"] = "continue"
        normalizations.append("unmatched_replace_directive_to_continue")
    # Some local-model responses populate every optional field regardless of
    # the selected mode. Treat the explicit execution_mode as authoritative;
    # never activate a controller or macro that the selected mode does not
    # request. A missing macro program safely falls back to CPU coaching.
    if value["execution_mode"] == "macro" and not value["macro"]:
        value["execution_mode"] = "cpu"
        normalizations.append("empty_macro_mode_to_cpu")
    if value["execution_mode"] != "macro" and value["macro"]:
        value["macro"] = None
        normalizations.append("discarded_macro_outside_macro_mode")
    if value["execution_mode"] != "controller" and value["controller"] is not None:
        value["controller"] = None
        value["controller_decision"] = "continue"
        normalizations.append("discarded_controller_outside_controller_mode")
    if value["decision"] not in {"continue", "adjust", "replace", "explore"}:
        raise ValueError("invalid strategy decision")
    if value["execution_mode"] not in {"cpu", "macro", "controller"}:
        raise ValueError("invalid execution mode")
    for name in ("situation", "objective"):
        limit = situation_max_chars if name == "situation" else 160
        if not isinstance(value[name], str) or len(value[name]) > limit:
            raise ValueError(f"invalid {name}")
    for name in ("preferred_actions", "ineffective_actions"):
        items = value[name]
        if not isinstance(items, list) or len(items) > 5 or any(
                not isinstance(item, str) or item not in candidate_ids for item in items):
            raise ValueError(f"{name} contains invalid candidate IDs")
    combos = value["action_combinations"]
    if (not isinstance(combos, list) or len(combos) > 3 or any(
            not isinstance(combo, list) or not 1 <= len(combo) <= 3 or
            any(not isinstance(item, str) or item not in candidate_ids for item in combo)
            for combo in combos)):
        raise ValueError("action_combinations contains invalid candidate IDs")
    duration = value["trial_duration_s"]
    if duration not in (None, 0.2, 0.4, 0.8):
        raise ValueError("trial_duration_s must be null, 0.2, 0.4, or 0.8")
    for field_name in ("expected_outcomes", "reassessment_conditions"):
        items = value[field_name]
        if (not isinstance(items, list) or len(items) > 4 or
                any(not isinstance(item, str) or len(item) > 120 for item in items)):
            raise ValueError(f"invalid {field_name}")
    mechanics = value["mechanics"]
    if not isinstance(mechanics, list) or len(mechanics) > 6:
        raise ValueError("mechanics must contain at most six claims")
    for mechanic in mechanics:
        if (not isinstance(mechanic, dict) or set(mechanic) != {"claim", "confidence", "provenance"} or
                not isinstance(mechanic["claim"], str) or len(mechanic["claim"]) > 100 or
                not isinstance(mechanic["provenance"], str) or len(mechanic["provenance"]) > 100 or
                isinstance(mechanic["confidence"], bool) or
                not isinstance(mechanic["confidence"], (float, int)) or
                not 0 <= mechanic["confidence"] <= 1):
            raise ValueError("invalid mechanics knowledge update")
    if isinstance(value["confidence"], bool) or not isinstance(value["confidence"], (int, float)) or not 0 <= value["confidence"] <= 1:
        raise ValueError("confidence must be in [0, 1]")
    macro = value["macro"]
    if macro is not None and (not isinstance(macro, str) or len(macro) > 500):
        raise ValueError("macro must be null or at most 500 characters")
    if value["execution_mode"] == "macro" and not macro:
        raise ValueError("macro execution mode requires a program")
    if value["execution_mode"] != "macro" and macro:
        raise ValueError("macro program requires macro execution mode")
    controller = value["controller"]
    if value["execution_mode"] == "controller":
        if not isinstance(controller, dict) or value["controller_decision"] != "replace":
            value["execution_mode"] = "cpu"
            value["controller"] = None
            value["controller_decision"] = "continue"
            normalizations.append("invalid_controller_mode_to_cpu")
            controller = None
        if controller is not None:
            v6_shape = {
                "action": "wait", "mode": "controller", "scene_interpretation": value["situation"],
                "objective": value["objective"], "sub_objective": value["objective"],
                "progress_evidence": "", "mechanics": [m["claim"] for m in mechanics],
                "landmarks": [], "action_assessment": value["decision"],
                "confidence": value["confidence"], "provenance": "V7 strategic coach",
                "program": {"source": "", "scene_dependent": True,
                    "applicability": "controller activation context", "max_age_s": 30.0,
                    "conditions": {"scene_id": None, "screenshot_similarity_max_distance": 0.8,
                        "visual_state": "any", "held_keys": None,
                        "remaining_time_min_s": None, "remaining_time_max_s": None}},
                "guidance": {"preferred_actions": value["preferred_actions"],
                    "ineffective_actions": value["ineffective_actions"],
                    "recommended_trial_duration_s": value["trial_duration_s"]},
                "reason": value["decision"], "controller": controller,
                "controller_decision": "replace",
            }
            try:
                validate_v6_response(v6_shape, candidate_ids=candidate_ids)
            except ValueError:
                value["execution_mode"] = "cpu"
                value["controller"] = None
                value["controller_decision"] = "continue"
                normalizations.append("invalid_controller_payload_to_cpu")
    elif controller is not None or value["controller_decision"] not in {"continue", "terminate"}:
        raise ValueError("controller fields are only valid for controller execution")
    result = dict(value)
    result["action_combinations"] = [list(dict.fromkeys(combo)) for combo in combos]
    result["preferred_actions"] = list(dict.fromkeys(value["preferred_actions"]))
    result["ineffective_actions"] = list(dict.fromkeys(value["ineffective_actions"]))
    result["_normalizations"] = normalizations
    return result


def validate_v71_response(value: Any, *, candidate_ids: set[str],
                          macro_constraints: MacroRuntimeConstraints,
                          contract_name: str = "V7.1",
                          situation_max_chars: int = 180) -> dict[str, Any]:
    """Validate strategic fields while keeping typed macro failures independent."""
    if not isinstance(value, dict):
        raise ValueError(f"{contract_name} response must be an object")
    raw = dict(value)
    mode = raw.get("execution_mode")
    macro = raw.get("macro")
    macro_error: str | None = None
    checked_macro: list[dict[str, Any]] = []
    if mode == "macro":
        try:
            checked_macro = list(validate_typed_macro(macro, macro_constraints))
        except (ActionProgramError, TypeError, ValueError) as exc:
            macro_error = str(exc)[:300]
        # V7 owns all shared strategy and controller checks. A placeholder here
        # ensures a bad macro cannot cause otherwise-valid guidance to be discarded.
        raw["macro"] = ("v7.1-typed-macro" if macro_error is None
                        else "v7.1-invalid-macro")
    else:
        if macro != []:
            macro_error = "macro must be an empty array outside macro execution mode"
        raw["macro"] = None
    response = validate_v7_response(raw, candidate_ids=candidate_ids,
        contract_name=contract_name, situation_max_chars=situation_max_chars)
    response["macro"] = checked_macro if mode == "macro" and macro_error is None else []
    response["_macro_validation_error"] = macro_error
    return response


def prepare_v81_strategy_response(value: Any) -> dict[str, Any]:
    """Prepare V8.1's shared coaching fields for the V7.1 strategy validator."""
    if not isinstance(value, dict):
        raise ValueError("V8.1 response must be an object")
    prepared = dict(value)
    # Duration guidance is optional; absence has the same meaning as null.
    prepared.setdefault("trial_duration_s", None)
    return prepared


def adapt_v81_minimal_response(value: Any, request_type: str,
                              candidate_ids: set[str], *,
                              contract_variant: str = "b") -> dict[str, Any]:
    """Translate a focused V8.1b/c response into the existing V7.1 coach contract."""
    if not isinstance(value, dict):
        raise ValueError(f"{request_type} response must be an object")
    raw = dict(value)
    source: dict[str, Any] = {}
    program_definition = None
    reusable_behavior = None
    strategy_selection = None
    adapter_warnings: list[str] = []
    if request_type == "minimal_coaching":
        source = raw
        program_definition = source.pop("program_definition", None)
        reusable_behavior = source.pop("reusable_behavior", None)
        if contract_variant == "d":
            source = {**raw, "situation": ""}
        elif contract_variant == "f":
            mechanic = raw.get("mechanic")
            source = dict(raw)
            source.pop("mechanic", None)
            if mechanic is not None:
                if not isinstance(mechanic, str) or not mechanic.strip() or len(mechanic) > 160:
                    raise ValueError("mechanic must be absent or a concise nonempty string of at most 160 characters")
                source["mechanics"] = [{"claim": mechanic.strip(),
                    "confidence": 0.7, "provenance": "observed gameplay evidence"}]
    elif request_type == "lifecycle_recovery":
        state = normalize_lifecycle_label(raw.get("state"))
        if state is None:
            raise ValueError("state must be a recognized V8.1 lifecycle label")
        evidence = raw.get("evidence", "")
        if not isinstance(evidence, str) or len(evidence) > 300:
            raise ValueError("lifecycle evidence must be at most 300 characters")
        findings = raw.get("visual_findings", [])
        # Findings are validated one at a time by the visual-evidence validator;
        # a malformed optional finding must not discard otherwise valid guidance.
        # The focused lifecycle schema accepts up to 300 characters, while the
        # shared V7 situation field is limited to 180. Keep the useful prefix
        # and satisfy the downstream contract instead of dropping the response.
        source = {"situation": evidence[:180].rstrip(),
                  "goal": f"Enter or resume gameplay from {state} state",
                  "preferred_actions": [], "ineffective_actions": [], "macro": raw.get("macro", [])}
        source["visual_findings"] = findings
        source["lifecycle_state"] = state
    elif request_type == "rejection_investigation":
        source = {"situation": "Inspecting a possible visible action rejection",
                  "goal": "Identify explicit rejection evidence",
                  "preferred_actions": [], "ineffective_actions": [], "macro": [],
                  "visual_findings": raw.get("visual_findings", [])}
    elif request_type == "objective_understanding":
        model = raw.get("objective_model")
        if not isinstance(model, dict):
            raise ValueError("objective_model is required")
        model = copy.deepcopy(model)
        # The V10.2.28 objective-init contract omits optional knowledge groups.
        # Materialize only genuinely absent groups as empty; malformed supplied
        # values remain visible to the existing component validator.
        for field in ("success_conditions", "failure_conditions", "constraints",
                      "progress_indicators", "unknowns", "resources"):
            model.setdefault(field, [])
        model.setdefault("current_id", "")
        model.setdefault("refinement_reason", "")
        initial = raw.get("initial_guidance") or {}
        if not isinstance(initial, dict):
            adapter_warnings.append("initial_guidance must be an object; objective model retained")
            initial = {}
        preferred = initial.get("preferred_actions", [])
        ineffective = initial.get("ineffective_actions", [])
        if not isinstance(preferred, list) or any(not isinstance(item, str) or item not in candidate_ids
                for item in preferred):
            adapter_warnings.append("invalid preferred action IDs; objective model retained")
            preferred = []
        if len(preferred) > 3:
            adapter_warnings.append("preferred action list truncated to the three-action contract")
            preferred = preferred[:3]
        if not isinstance(ineffective, list) or any(not isinstance(item, str) or item not in candidate_ids
                for item in ineffective):
            adapter_warnings.append("invalid ineffective action IDs; objective model retained")
            ineffective = []
        if len(ineffective) > 3:
            adapter_warnings.append("ineffective action list truncated to the three-action contract")
            ineffective = ineffective[:3]
        immediate_goal = initial.get("immediate_sub_objective")
        if not isinstance(immediate_goal, str) or not immediate_goal.strip():
            current_id = model.get("current_id")
            immediate_goal = next((item.get("claim", {}).get("text", "")
                for item in model.get("intermediate", [])
                if isinstance(item, dict) and item.get("id") == current_id), "")
        if not isinstance(immediate_goal, str) or len(immediate_goal.split()) > 25:
            if immediate_goal:
                adapter_warnings.append("invalid immediate sub-objective; primary objective used")
            immediate_goal = model.get("primary", {}).get("text", "")
        source = {"situation": "Objective understanding",
                  "goal": immediate_goal,
                  "preferred_actions": preferred, "ineffective_actions": ineffective, "macro": [],
                  "objective_model": model, "addressed_objective_id": model.get("current_id", "")}
        # Objective initialization is the first strategic intervention. Preserve
        # independently useful discoveries even if another optional component is
        # malformed later in response processing.
        initial_hypotheses = raw.get("initial_mechanics_hypotheses", [])
        if not isinstance(initial_hypotheses, list) or any(not isinstance(item, str) for item in initial_hypotheses):
            adapter_warnings.append("invalid initial mechanics hypotheses; objective model retained")
            initial_hypotheses = []
        source["initial_mechanics_hypotheses"] = initial_hypotheses[:3]
        source["initial_approach"] = str(initial.get("approach") or "")[:240]
        for field in ("progress_indicators", "mechanics_hypotheses"):
            if field in raw:
                source[field] = raw[field]
    elif request_type == "indicator_discovery":
        indicators = raw.get("progress_indicators", [])
        source = {"situation": "Discovering visible objective progress evidence",
                  "goal": "Track objective-related visible indicators",
                  "preferred_actions": [], "ineffective_actions": [], "macro": [],
                  "progress_indicators": indicators}
    elif request_type == "entity_discovery":
        entities = raw.get("visual_entities", [])
        if not isinstance(entities, list) or len(entities) > 6:
            raise ValueError("visual_entities must contain at most six descriptions")
        indicators = raw.get("progress_indicators", [])
        if not isinstance(indicators, list) or len(indicators) > 4:
            raise ValueError("progress_indicators must contain at most four compact definitions")
        source = {"situation": "Discovering visible gameplay entities",
                  "goal": "Track useful targets and threats",
                  "preferred_actions": [], "ineffective_actions": [], "macro": [],
                  "visual_entities": entities,
                  "progress_indicators": indicators}
    elif request_type == "mechanics_discovery":
        hypotheses = raw.get("mechanics_hypotheses", [])
        if not isinstance(hypotheses, list) or len(hypotheses) > 1:
            raise ValueError("mechanics_hypotheses must contain at most one hypothesis")
        for item in hypotheses:
            required = {"hypothesis_id", "claim", "action_candidate_id", "applicable_context",
                        "expected_outcome", "expected_outcome_predicate", "objective_relevance"}
            if (not isinstance(item, dict) or set(item) != required or
                    any(not isinstance(item.get(key), str) or not item[key].strip()
                        for key in ("hypothesis_id", "claim", "action_candidate_id", "expected_outcome")) or
                    item["action_candidate_id"] not in candidate_ids or
                    not isinstance(item.get("applicable_context"), str) or
                    isinstance(item.get("objective_relevance"), bool) or
                    not isinstance(item.get("objective_relevance"), (int, float)) or
                    not 0 <= item["objective_relevance"] <= 1):
                raise ValueError("mechanics hypothesis has invalid evidence or candidate reference")
            predicate = item["expected_outcome_predicate"]
            if not isinstance(predicate, dict):
                raise ValueError("mechanics hypothesis requires an observable outcome predicate")
            kind = predicate.get("kind")
            requirements = {
                "indicator_change": {"indicator_id", "direction"},
                "entity_appearance": {"entity_type"}, "entity_disappearance": {"entity_type"},
                "entity_movement": {"entity_type"}, "target_state": {"entity_type", "state"},
                "rejection": set(), "lifecycle_transition": {"state"}}
            if (kind not in requirements or set(predicate) - {
                    "kind", "indicator_id", "direction", "entity_type", "state", "min_distance"} or
                    not requirements[kind].issubset(predicate)):
                raise ValueError("mechanics hypothesis predicate has invalid fields")
            if kind == "indicator_change" and predicate.get("direction") not in {"increase", "decrease", "change"}:
                raise ValueError("indicator_change requires increase, decrease, or change direction")
            for field_name in ("indicator_id", "entity_type", "state"):
                if field_name in predicate and (not isinstance(predicate[field_name], str) or not predicate[field_name]):
                    raise ValueError(f"mechanics predicate {field_name} must be nonempty text")
        source = {"situation": "Testing a possible game mechanic", "goal": "Test the proposed interaction",
                  "mechanics": [{"claim": item["claim"], "confidence": .5,
                      "provenance": "testable hypothesis"} for item in hypotheses],
                  "preferred_actions": [item["action_candidate_id"] for item in hypotheses],
                  "ineffective_actions": raw.get("ineffective_actions", []),
                  "expected_outcome": hypotheses[0]["expected_outcome"] if hypotheses else "",
                  "macro": raw.get("macro", []), "mechanics_hypotheses": hypotheses}
    elif request_type == "controller_development":
        mode = raw.get("execution_mode")
        controller_value = raw.get("controller")
        if mode not in {"cpu", "macro", "behavior", "controller"}:
            raise ValueError("execution_mode must be cpu, macro, behavior, or controller")
        if mode == "cpu" and (raw.get("macro") or controller_value is not None):
            raise ValueError("cpu mode requires an empty macro and null controller")
        if mode == "macro" and (not raw.get("macro") or controller_value is not None):
            raise ValueError("macro mode requires a nonempty macro and null controller")
        if mode == "behavior" and (raw.get("macro") or controller_value is not None or
                not isinstance(raw.get("reusable_behavior"), dict) or
                not isinstance(raw.get("program_definition"), dict)):
            raise ValueError("behavior mode requires a reusable_behavior and program_definition, with no macro/controller")
        if mode == "controller" and (raw.get("macro") or not isinstance(controller_value, dict)):
            raise ValueError("controller mode requires a controller and an empty macro")
        source = {"situation": "Developing an executable gameplay strategy",
                  "goal": raw.get("expected_outcome", "Advance gameplay"),
                  "preferred_actions": [], "ineffective_actions": [],
                  # The legacy coach contract owns CPU/macro/controller modes;
                  # the structured behavior proposal is activated alongside CPU
                  # guidance and its explicit strategy-selection metadata.
                  "execution_mode": "cpu" if mode == "behavior" else mode,
                  "macro": raw.get("macro", []),
                  "controller": controller_value,
                  "program_definition": raw.get("program_definition"),
                  "reusable_behavior": raw.get("reusable_behavior"),
                  "controller_decision": "replace" if mode == "controller" else "continue"}
        if mode == "behavior":
            strategy_selection = {"execution_mechanism": "behavior",
                "addressed_objective_id": raw.get("addressed_objective_id"),
                "approach": raw.get("expected_outcome", "")}
    elif request_type == "strategy_reassessment":
        program_definition = raw.get("program_definition")
        reusable_behavior = raw.get("reusable_behavior")
        mechanism = raw.get("execution_mechanism", "cpu")
        if mechanism not in {"cpu", "macro", "behavior", "controller"}:
            raise ValueError("execution_mechanism must be cpu, macro, behavior, or controller")
        if ((mechanism == "macro" and not raw.get("macro")) or
                (mechanism == "behavior" and not isinstance(raw.get("reusable_behavior"), dict)) or
                (mechanism == "controller" and not isinstance(raw.get("controller"), dict))):
            mechanism = "cpu"
        strategy_selection = {"execution_mechanism": mechanism,
            "addressed_objective_id": raw.get("addressed_objective_id"),
            "approach": raw.get("approach", "")}
        selected_mode = ("controller" if mechanism == "controller" and isinstance(raw.get("controller"), dict)
            else "macro" if mechanism == "macro" and raw.get("macro") else "cpu")
        source = {"situation": "Reassessing the previous gameplay strategy", **raw,
                  "execution_mode": selected_mode,
                  "objective": raw.get("goal", "Continue visible progress")}
        raw_invalidations = raw.get("invalidate_components", [])
        allowed_invalidations = {"objective_model", "active_strategy", "tactical_guidance",
            "progress_indicators", "initial_approach", "initial_mechanics_hypotheses"}
        if not isinstance(raw_invalidations, list) or len(raw_invalidations) > 4:
            raise ValueError("invalidate_components contains unsupported state components")
        invalidations, reasons = [], {}
        for item in raw_invalidations:
            if (not isinstance(item, dict) or set(item) != {"component", "reason"} or
                    item.get("component") not in allowed_invalidations or
                    not isinstance(item.get("reason"), str) or not item["reason"].strip() or
                    len(item["reason"]) > 160):
                raise ValueError("each invalidation requires a supported component and explicit reason")
            if item["component"] in invalidations:
                raise ValueError("invalidate_components entries must be unique")
            invalidations.append(item["component"])
            reasons[item["component"]] = item["reason"]
        source["invalidate_components"] = invalidations
        source["invalidation_reasons"] = reasons
        if selected_mode == "controller":
            source["controller_decision"] = "replace"
        for private_field in ("execution_mechanism", "addressed_objective_id",
                              "reusable_behavior", "program_definition"):
            source.pop(private_field, None)
    else:
        raise ValueError(f"unknown focused response type {request_type!r}")
    situation = source.get("situation", "")
    goal = source.get("goal", source.get("objective", ""))
    if not isinstance(situation, str) or len(situation.split()) > 50:
        raise ValueError("situation must be a string of at most 50 words")
    if not isinstance(goal, str) or len(goal.split()) > 25:
        raise ValueError("goal must be a string of at most 25 words")
    preferred = source.get("preferred_actions", [])
    ineffective = source.get("ineffective_actions", [])
    for field_name, values in (("preferred_actions", preferred), ("ineffective_actions", ineffective)):
        if not isinstance(values, list) or len(values) > 3 or any(not isinstance(i, str) or i not in candidate_ids for i in values):
            raise ValueError(f"{field_name} must contain up to three supplied candidate IDs")
    preferred = list(dict.fromkeys(preferred))
    ineffective = [item for item in dict.fromkeys(ineffective) if item not in set(preferred)]
    macro = source.get("macro", [])
    if not isinstance(macro, list):
        raise ValueError("macro must be a typed command array")
    execution_mode = source.get("execution_mode", "macro" if macro else "cpu")
    if execution_mode == "macro" and not macro:
        execution_mode = "cpu"
    if execution_mode != "macro" and macro and request_type != "controller_development":
        raise ValueError("macro commands require macro execution mode")
    if execution_mode == "controller_development":
        raise ValueError("invalid execution mode")
    decision = source.get("decision", "continue")
    if decision not in {"continue", "adjust", "replace", "explore"}:
        raise ValueError("decision must be continue, adjust, replace, or explore")
    result = {
        "situation": situation, "objective": goal, "decision": decision,
        "preferred_actions": preferred, "ineffective_actions": ineffective,
        "action_combinations": [], "trial_duration_s": None,
        "expected_outcomes": [source.get("expected_outcome", "")[:120]] if source.get("expected_outcome") else [],
        "reassessment_conditions": list(source.get("reassessment_conditions", ()))[:4], "mechanics": source.get("mechanics", []),
        "confidence": 0.7, "execution_mode": execution_mode,
        "macro": macro, "controller": source.get("controller"),
        "controller_decision": source.get("controller_decision", "continue"),
    }
    if isinstance(source.get("expected_outcomes"), list):
        result["expected_outcomes"] = [str(item)[:120] for item in source["expected_outcomes"][:4]]
    if adapter_warnings:
        result["_adaptation_warnings"] = adapter_warnings
    for field in ("objective_model", "addressed_objective_id", "visual_findings",
                  "progress_indicators", "mechanics_hypotheses", "visual_entities",
                  "lifecycle_state", "initial_mechanics_hypotheses", "initial_approach",
                  "invalidate_components", "invalidation_reasons"):
        if field in source:
            result[field] = source[field]
    for field, item in (("program_definition", program_definition or source.get("program_definition")),
                        ("reusable_behavior", reusable_behavior or source.get("reusable_behavior"))):
        if item is not None:
            result[field] = item
    if strategy_selection is not None:
        result["_strategy_selection"] = strategy_selection
    return result


def _lifecycle_recovery_evidence_matches(*, requested_key: Any, current_key: Any,
        requested_state: str, current_state: str, current_evidence: tuple[str, ...],
        visual_matches: tuple[dict[str, Any], ...] | list[dict[str, Any]],
        current_observation_id: str | None) -> bool:
    """Allow fresh cue refinements while a lifecycle state remains confirmed."""
    if requested_key == current_key:
        return True
    state = normalize_lifecycle_label(requested_state)
    if state is None or state != normalize_lifecycle_label(current_state):
        return False
    source_marker = f"ocr:{state}:{current_observation_id}" if current_observation_id else None
    if source_marker and any(source_marker in str(item) for item in current_evidence):
        return True
    return any(isinstance(match, dict) and
        match.get("kind") == "lifecycle" and
        normalize_lifecycle_label(match.get("label")) == state and
        (match.get("source_observation_id") or match.get("observation_id")) == current_observation_id
        for match in visual_matches)


COMPACT_RESPONSE_INSTRUCTIONS = """Return only the compact JSON response required by the schema. `objective` is the immediate gameplay objective supported by the current screenshot and public game brief. `preferred_actions` and `ineffective_actions` must copy exact candidate IDs from the supplied list; use empty arrays when uncertain. `macro` is either null or a short action DSL program (maximum five seconds) using only listed controls. The complete DSL is: `tap KEY [COUNT [INTERVAL_MS]]`; `hold KEYS DURATION_MS`; `click X Y [BUTTON]`; `move X Y`; `drag X1 Y1 X2 Y2 DURATION_MS [BUTTON]`; `wait DURATION_MS`. Separate commands with semicolons. Valid examples: `tap Space`; `hold ArrowRight 800; tap Space`; `click 320 240`. Do not use CPU candidate action names such as `set_keys` in the macro. Prefer null when autonomous CPU exploration is more appropriate. Coordinate values use pixels from the current screenshot. No extra fields and no prose outside JSON."""


@lru_cache(maxsize=128)
def _cached_structured_schema(
    contract_version: str, candidate_ids: tuple[str, ...],
    macro_constraints: MacroRuntimeConstraints | None = None,
) -> dict[str, Any]:
    """Cache schemas by contract, candidate IDs, and all runtime macro limits."""
    if contract_version == V7_RESPONSE_SCHEMA_VERSION:
        schema = copy.deepcopy(V7_RESPONSE_SCHEMA)
        candidates = list(candidate_ids) or [""]
        for name in ("preferred_actions", "ineffective_actions"):
            schema["properties"][name]["items"]["enum"] = candidates
        schema["properties"]["action_combinations"]["items"]["items"]["enum"] = candidates
        return schema
    if contract_version in {V81B_RESPONSE_SCHEMA_VERSION, V81D_RESPONSE_SCHEMA_VERSION,
                            V81F_RESPONSE_SCHEMA_VERSION}:
        constraints = macro_constraints or MacroRuntimeConstraints()
        ids = list(candidate_ids) or [""]
        properties = {
                "goal": {"type": "string", "maxLength": 250},
                "preferred_actions": {"type": "array", "minItems": 0, "maxItems": 3,
                    "items": {"type": "string", "enum": ids}},
                "ineffective_actions": {"type": "array", "minItems": 0, "maxItems": 3,
                    "items": {"type": "string", "enum": ids}},
                "macro": {"type": "array", "maxItems": constraints.max_commands,
                    "items": macro_command_schema(constraints)},
            }
        required = ["goal", "preferred_actions", "ineffective_actions", "macro"]
        if contract_version == V81B_RESPONSE_SCHEMA_VERSION:
            properties = {"situation": {"type": "string", "maxLength": 500}, **properties}
            properties["program_definition"] = copy.deepcopy(_PROGRAM_DEFINITION_SCHEMA)
            properties["reusable_behavior"] = copy.deepcopy(_REUSABLE_BEHAVIOR_SCHEMA)
            required.insert(0, "situation")
        if contract_version == V81F_RESPONSE_SCHEMA_VERSION:
            properties["mechanic"] = {"type": "string", "maxLength": 160}
        return {"type": "object", "additionalProperties": False,
                "properties": properties, "required": required}
    if contract_version.startswith(V81C_RESPONSE_SCHEMA_VERSION + ":"):
        request_type = contract_version.split(":", 1)[1]
        if request_type == "objective_understanding_v2":
            objective = copy.deepcopy(OBJECTIVE_SCHEMA)
            objective["properties"] = {
                "primary": copy.deepcopy(OBJECTIVE_SCHEMA["properties"]["primary"]),
                "intermediate": {"type": "array", "maxItems": 2,
                    "items": copy.deepcopy(OBJECTIVE_SCHEMA["properties"]["intermediate"]["items"])},
                "current_id": copy.deepcopy(OBJECTIVE_SCHEMA["properties"]["current_id"]),
                "refinement_reason": copy.deepcopy(OBJECTIVE_SCHEMA["properties"]["refinement_reason"]),
            }
            objective["required"] = ["primary", "intermediate", "current_id", "refinement_reason"]
            return {"type": "object", "additionalProperties": False,
                "properties": {
                    "objective_model": objective,
                    "progress_indicators": {"type": "array", "maxItems": 4,
                        "items": copy.deepcopy(INITIAL_PROGRESS_INDICATOR_SCHEMA)},
                },
                "required": ["objective_model", "progress_indicators"]}
        macro = {"type": "array", "maxItems": (macro_constraints or MacroRuntimeConstraints()).max_commands,
                 "items": macro_command_schema(macro_constraints or MacroRuntimeConstraints())}
        candidates = list(candidate_ids) or [""]
        candidate_list = {"type": "array", "minItems": 0, "maxItems": 3,
                          "items": {"type": "string", "enum": candidates}}
        if request_type == "lifecycle_recovery":
            full_schema = _cached_structured_schema(V81_RESPONSE_SCHEMA_VERSION, candidate_ids, macro_constraints)
            schema = {"type": "object", "additionalProperties": False}
            findings_schema = copy.deepcopy(full_schema["properties"]["visual_findings"])
            findings_schema["items"]["properties"]["kind"]["enum"] = ["lifecycle"]
            schema["properties"] = {"state": {"type": "string", "enum": list(LIFECYCLE_LABELS)},
                "evidence": {"type": "string", "maxLength": 300},
                "visual_findings": findings_schema, "macro": macro}
            schema["required"] = ["state", "evidence", "visual_findings", "macro"]
            return schema
        if request_type == "rejection_investigation":
            full_schema = _cached_structured_schema(V81_RESPONSE_SCHEMA_VERSION, candidate_ids, macro_constraints)
            findings_schema = copy.deepcopy(full_schema["properties"]["visual_findings"])
            findings_schema["items"]["properties"]["kind"]["enum"] = ["rejection"]
            return {"type": "object", "additionalProperties": False,
                "properties": {"visual_findings": findings_schema},
                "required": ["visual_findings"]}
        if request_type == "objective_understanding":
            objective = copy.deepcopy(OBJECTIVE_SCHEMA)
            guidance = {"type": "object", "additionalProperties": False,
                "properties": {"immediate_sub_objective": {"type": "string", "maxLength": 160},
                    "approach": {"type": "string", "maxLength": 240},
                    "preferred_actions": copy.deepcopy(candidate_list),
                    "ineffective_actions": copy.deepcopy(candidate_list)},
                "required": ["immediate_sub_objective", "approach",
                    "preferred_actions", "ineffective_actions"]}
            return {"type": "object", "additionalProperties": False,
                "properties": {"objective_model": objective,
                    "initial_guidance": guidance,
                    "progress_indicators": {"type": "array", "maxItems": 4,
                        "items": copy.deepcopy(INITIAL_PROGRESS_INDICATOR_SCHEMA)},
                    "initial_mechanics_hypotheses": {"type": "array", "maxItems": 3,
                        "items": {"type": "string", "maxLength": 160}}},
                "required": ["objective_model", "initial_guidance",
                    "progress_indicators", "initial_mechanics_hypotheses"]}
        if request_type == "indicator_discovery":
            return {"type": "object", "additionalProperties": False,
                "properties": {"progress_indicators": {"type": "array", "maxItems": 8,
                    "items": copy.deepcopy(INDICATOR_SCHEMA)}},
                "required": ["progress_indicators"]}
        if request_type == "entity_discovery":
            return {"type": "object", "additionalProperties": False,
                "properties": {"visual_entities": {"type": "array", "maxItems": 6,
                    "items": {"type": "object", "additionalProperties": False,
                        "properties": {
                            "entity_type": {"type": "string", "pattern": "^[a-z][a-z0-9_-]{0,39}$"},
                            "semantic_role": {"type": "string", "enum": ["player", "target", "resource", "threat", "interactable", "objective", "obstacle", "environment"]},
                            "source_observation_id": {"type": "string"}, "visual_evidence": {"type": "string", "minLength": 1, "maxLength": 200},
                            "search_region": {"type": "array", "minItems": 4, "maxItems": 4, "description": "Normalized [x, y, width, height] relative to the full screenshot; width and height must be positive, and x+width <= 1 and y+height <= 1.", "items": {"type": "number", "minimum": 0, "maximum": 1}},
                            "recognition_method": {"type": "string", "enum": ["color", "edges", "template"]},
                            "min_area": {"type": "integer", "minimum": 1, "maximum": 100000}, "max_area": {"type": "integer", "minimum": 1, "maximum": 1000000},
                            "applicability": {"type": "object", "additionalProperties": False,
                                "properties": {"scene_ids": {"type": "array", "items": {"type": "string"}}, "lifecycle_states": {"type": "array", "items": {"type": "string", "enum": ["unknown", "uncertain", "title", "overlay", "loading", "active", "failure", "success", "recovery", "recovery_exhausted"]}}}},
                            "color_ranges": {"type": "array", "items": {"type": "object", "additionalProperties": False,
                                "properties": {"lower": {"type": "array", "minItems": 3, "maxItems": 3, "items": {"type": "integer", "minimum": 0, "maximum": 255}}, "upper": {"type": "array", "minItems": 3, "maxItems": 3, "items": {"type": "integer", "minimum": 0, "maximum": 255}}}, "required": ["lower", "upper"]}},
                            "color_space": {"type": "string", "enum": ["RGB", "HSV"]}, "shape": {"type": "string", "enum": ["any", "square", "horizontal", "vertical", "roundish"]},
                            "template_region": {"type": "array", "minItems": 4, "maxItems": 4, "description": "Normalized [x, y, width, height] relative to the full screenshot; width and height must be positive, and x+width <= 1 and y+height <= 1.", "items": {"type": "number", "minimum": 0, "maximum": 1}},
                            "template_threshold": {"type": "number", "minimum": 0.5, "maximum": 1}},
                        "required": ["entity_type", "semantic_role", "source_observation_id", "visual_evidence", "search_region", "recognition_method", "min_area", "max_area", "applicability"]}},
                    "progress_indicators": {"type": "array", "maxItems": 4,
                        "items": copy.deepcopy(INITIAL_PROGRESS_INDICATOR_SCHEMA)}},
                "required": ["visual_entities", "progress_indicators"]}
        if request_type == "mechanics_discovery":
            return {"type": "object", "additionalProperties": False,
                "properties": {"mechanics_hypotheses": {"type": "array", "maxItems": 1,
                    "items": {"type": "object", "additionalProperties": False,
                        "properties": {"hypothesis_id": {"type": "string", "minLength": 1, "maxLength": 64},
                            "claim": {"type": "string", "minLength": 1, "maxLength": 160},
                            "action_candidate_id": {"type": "string", "enum": candidates},
                            "applicable_context": {"type": "string", "maxLength": 120},
                            "expected_outcome": {"type": "string", "minLength": 1, "maxLength": 160},
                            "expected_outcome_predicate": {"type": "object", "additionalProperties": False,
                                "properties": {"kind": {"type": "string", "enum": ["indicator_change",
                                    "entity_appearance", "entity_disappearance", "entity_movement",
                                    "target_state", "rejection", "lifecycle_transition"]},
                                    "indicator_id": {"type": "string", "minLength": 1, "maxLength": 64},
                                    "direction": {"type": "string", "enum": ["increase", "decrease", "change"]},
                                    "entity_type": {"type": "string", "minLength": 1, "maxLength": 64},
                                    "state": {"type": "string", "minLength": 1, "maxLength": 64},
                                    "min_distance": {"type": "number", "minimum": 0}},
                                "required": ["kind"]},
                            "objective_relevance": {"type": "number", "minimum": 0, "maximum": 1}},
                        "required": ["hypothesis_id", "claim", "action_candidate_id",
                            "applicable_context", "expected_outcome", "expected_outcome_predicate", "objective_relevance"]}},
                    "ineffective_actions": candidate_list,
                    "macro": macro},
                "required": ["mechanics_hypotheses", "ineffective_actions", "macro"]}
        if request_type == "controller_development":
            return {"type": "object", "additionalProperties": False,
                "properties": {"execution_mode": {"type": "string", "enum": ["cpu", "macro", "behavior", "controller"]},
                    "expected_outcome": {"type": "string", "maxLength": 300}, "macro": macro,
                    "program_definition": copy.deepcopy(_PROGRAM_DEFINITION_SCHEMA),
                    "reusable_behavior": copy.deepcopy(_REUSABLE_BEHAVIOR_SCHEMA),
                    "controller": {"anyOf": [copy.deepcopy(V6_RESPONSE_SCHEMA["properties"]["controller"]),
                        {"type": "null"}]},
                    "controller_decision": {"type": "string", "enum": ["continue", "replace"]}},
                "required": ["execution_mode", "expected_outcome", "macro", "controller"]}
        if request_type == "strategy_reassessment":
            return {"type": "object", "additionalProperties": False,
                "properties": {"decision": {"type": "string", "enum": ["continue", "adjust", "replace", "explore"]},
                    "goal": {"type": "string", "maxLength": 250},
                    "approach": {"type": "string", "maxLength": 160},
                    "expected_outcomes": {"type": "array", "maxItems": 4,
                        "items": {"type": "string", "maxLength": 160}},
                    "reassessment_conditions": {"type": "array", "maxItems": 4,
                        "items": {"type": "string", "maxLength": 160}},
                    "preferred_actions": candidate_list, "ineffective_actions": candidate_list,
                    "macro": macro,
                    "addressed_objective_id": {"type": "string", "maxLength": 40},
                    "execution_mechanism": {"type": "string", "enum": ["cpu", "macro", "behavior", "controller"]},
                    "reusable_behavior": copy.deepcopy(_REUSABLE_BEHAVIOR_SCHEMA),
                    "invalidate_components": {"type": "array", "maxItems": 4,
                        "items": {"type": "object", "additionalProperties": False,
                            "properties": {
                                "component": {"type": "string", "enum": [
                                    "objective_model", "active_strategy", "tactical_guidance",
                                    "progress_indicators", "initial_approach",
                                    "initial_mechanics_hypotheses"]},
                                "reason": {"type": "string", "minLength": 1, "maxLength": 160}},
                            "required": ["component", "reason"]}},
                    "program_definition": copy.deepcopy(_PROGRAM_DEFINITION_SCHEMA),
                    "controller": {"anyOf": [copy.deepcopy(V6_RESPONSE_SCHEMA["properties"]["controller"]),
                        {"type": "null"}]}},
                "required": ["decision", "goal", "preferred_actions", "ineffective_actions", "macro"]}
        raise ValueError(f"unknown V8.1c request type {request_type!r}")
    if contract_version in {V71_RESPONSE_SCHEMA_VERSION, V80_RESPONSE_SCHEMA_VERSION,
                            V81_RESPONSE_SCHEMA_VERSION}:
        schema = copy.deepcopy(V71_RESPONSE_SCHEMA)
        candidates = list(candidate_ids) or [""]
        for name in ("preferred_actions", "ineffective_actions"):
            schema["properties"][name]["items"]["enum"] = candidates
        schema["properties"]["action_combinations"]["items"]["items"]["enum"] = candidates
        if contract_version in {V80_RESPONSE_SCHEMA_VERSION, V81_RESPONSE_SCHEMA_VERSION}:
            schema["properties"]["objective_model"] = copy.deepcopy(OBJECTIVE_SCHEMA)
            schema["properties"]["addressed_objective_id"] = {"type": "string", "maxLength": 40}
            schema["required"] += ["objective_model", "addressed_objective_id"]
        if contract_version == V81_RESPONSE_SCHEMA_VERSION:
            schema["properties"]["visual_findings"] = {
                "type": "array", "maxItems": 8, "items": {
                    "type": "object", "additionalProperties": False,
                    "properties": {
                        "kind": {"type": "string", "enum": ["lifecycle", "rejection", "mechanic"]},
                        "label": {"type": "string", "maxLength": 48},
                        "meaning": {"type": "string", "maxLength": 200},
                        "region": {"type": "array", "minItems": 4, "maxItems": 4,
                            "items": {"type": "number", "minimum": 0, "maximum": 1}},
                        "visual_anchor": {"type": "string", "maxLength": 120},
                        "associated_action": {"type": ["object", "null"],
                            "additionalProperties": False,
                            "properties": {
                                "action": {"type": "string", "enum": [
                                    "press_key", "press_keys", "click", "click_hold", "mouse_move"]},
                                "key": {"type": "string", "maxLength": 32},
                                "keys": {"type": "array", "maxItems": 4,
                                    "items": {"type": "string", "maxLength": 32}},
                                "x": {"type": "number", "minimum": 0, "maximum": 1},
                                "y": {"type": "number", "minimum": 0, "maximum": 1},
                                "button": {"type": "string", "enum": ["left", "middle", "right"]},
                                "duration": {"type": "number", "minimum": 0, "maximum": 10},
                                "coordinate_space": {"type": "string", "enum": ["normalized"]}},
                            "required": ["action"]},
                        "confidence": {"type": "number", "minimum": 0, "maximum": 1},
                    },
                    "required": ["kind", "label", "meaning", "region", "visual_anchor",
                                 "confidence"]}}
            schema["required"].append("visual_findings")
            # Trial duration is optional guidance. Responses that omit it safely
            # mean no duration recommendation, matching the downstream default.
            schema["required"].remove("trial_duration_s")
        constraints = macro_constraints or MacroRuntimeConstraints()
        schema["properties"]["macro"]["items"] = macro_command_schema(constraints)
        schema["properties"]["macro"]["maxItems"] = constraints.max_commands
        return schema
    if contract_version == COMPACT_RESPONSE_SCHEMA_VERSION:
        candidate_enum = list(candidate_ids) or [""]
        return {
            "type": "object", "additionalProperties": False,
            "properties": {
                "objective": {"type": "string", "maxLength": 160},
                "preferred_actions": {"type": "array", "maxItems": 5,
                    "items": {"type": "string", "enum": candidate_enum}},
                "ineffective_actions": {"type": "array", "maxItems": 5,
                    "items": {"type": "string", "enum": candidate_enum}},
                "macro": {"type": ["string", "null"], "maxLength": 500},
            },
            "required": ["objective", "preferred_actions", "ineffective_actions", "macro"],
        }
    if contract_version != "gca-v6":
        raise ValueError(f"unknown cached response schema version: {contract_version}")
    schema = copy.deepcopy(V6_RESPONSE_SCHEMA)
    ids = list(candidate_ids) or [""]
    for field_name in ("preferred_actions", "ineffective_actions"):
        schema["properties"]["guidance"]["properties"][field_name]["items"]["enum"] = ids
    return schema


def structured_response_schema(
    contract_version: str, candidate_ids: set[str] | tuple[str, ...],
    macro_constraints: MacroRuntimeConstraints | None = None,
) -> dict[str, Any]:
    """Return an isolated schema copy; callers cannot mutate the bounded cache."""
    return copy.deepcopy(_cached_structured_schema(
        contract_version, tuple(sorted(candidate_ids)), macro_constraints))


def validate_visual_findings(value: Any, *, allowed_keys: set[str], allow_mouse: bool = True) -> list[dict[str, Any]]:
    """Validate VLM-local visual labels before retaining screenshot templates."""
    if not isinstance(value, list) or len(value) > 8:
        raise ValueError("visual_findings must be an array of at most eight findings")
    result = []
    for index, item in enumerate(value):
        required = {"kind", "label", "meaning", "region", "visual_anchor",
                    "associated_action", "confidence"}
        if (not isinstance(item, dict) or not required - {"associated_action"} <= item.keys()
                or item.keys() - required):
            raise ValueError(f"visual_findings[{index}] fields do not match the V8.1 contract")
        if item["kind"] not in {"lifecycle", "rejection", "mechanic"}:
            raise ValueError(f"visual_findings[{index}].kind is invalid")
        if not isinstance(item["label"], str) or not item["label"].strip() or len(item["label"]) > 48:
            raise ValueError(f"visual_findings[{index}].label must be a nonempty short string")
        label = item["label"]
        if item["kind"] == "lifecycle":
            label = normalize_lifecycle_label(label)
        if item["kind"] == "lifecycle" and label is None:
            raise ValueError(f"visual_findings[{index}] has an unknown lifecycle label")
        if not isinstance(item["meaning"], str) or not item["meaning"].strip() or len(item["meaning"]) > 200:
            raise ValueError(f"visual_findings[{index}].meaning must be a nonempty short string")
        region = item["region"]
        if (not isinstance(region, (list, tuple)) or len(region) != 4 or
                any(isinstance(value, bool) or not isinstance(value, (int, float)) or
                    not math.isfinite(value) or not 0 <= value <= 1 for value in region)):
            raise ValueError(f"visual_findings[{index}].region must be normalized [x,y,width,height]")
        x, y, width, height = map(float, region)
        if width < 0.02 or height < 0.02 or x + width > 1 or y + height > 1:
            raise ValueError(f"visual_findings[{index}].region is empty or extends outside the screenshot")
        anchor = item["visual_anchor"]
        if not isinstance(anchor, str) or not anchor.strip() or len(anchor) > 120:
            raise ValueError(f"visual_findings[{index}].visual_anchor must describe visible evidence")
        action = item.get("associated_action")
        if action is not None:
            if not isinstance(action, dict) or not isinstance(action.get("action"), str):
                raise ValueError(f"visual_findings[{index}].associated_action must be typed action or null")
            kind = action["action"]
            if kind not in {"press_key", "press_keys", "click", "click_hold", "mouse_move"}:
                raise ValueError(f"visual_findings[{index}].associated_action.action is unsupported")
            action_fields = {
                "press_key": {"action", "key", "duration"},
                "press_keys": {"action", "keys", "duration"},
                "click": {"action", "x", "y", "button", "duration", "coordinate_space"},
                "click_hold": {"action", "x", "y", "button", "duration", "coordinate_space"},
                "mouse_move": {"action", "x", "y", "duration", "coordinate_space"},
            }[kind]
            if set(action) - action_fields:
                raise ValueError(f"visual_findings[{index}].associated_action has unsupported fields")
            if ("duration" in action and (isinstance(action["duration"], bool) or
                    not isinstance(action["duration"], (int, float)) or not math.isfinite(action["duration"]) or
                    not 0 <= action["duration"] <= 10)):
                raise ValueError(f"visual_findings[{index}].associated_action duration is invalid")
            if kind in {"click", "click_hold", "mouse_move"} and not allow_mouse:
                raise ValueError(f"visual_findings[{index}].associated_action requires unavailable mouse input")
            allowed = {normalize_key(key) for key in allowed_keys}
            if kind == "press_key":
                key = normalize_key(action.get("key", ""))
                if not key or key not in allowed:
                    raise ValueError(f"visual_findings[{index}].associated_action.key is not a public control")
                action = {"action": kind, "key": key, **({"duration": action["duration"]}
                    if "duration" in action else {})}
            elif kind == "press_keys":
                keys = action.get("keys")
                if not isinstance(keys, list) or not keys or any(normalize_key(key) not in allowed for key in keys):
                    raise ValueError(f"visual_findings[{index}].associated_action.keys are not public controls")
                action = {"action": kind, "keys": [normalize_key(key) for key in keys]}
            else:
                if ("x" in action) != ("y" in action):
                    raise ValueError(f"visual_findings[{index}].associated_action requires both normalized x/y")
                if any(isinstance(action.get(name), bool) or not isinstance(action.get(name), (int, float))
                       or not 0 <= action[name] <= 1 for name in ("x", "y") if name in action):
                    raise ValueError(f"visual_findings[{index}].associated_action coordinates must be normalized")
                action = {key: value for key, value in action.items()
                          if key in {"action", "x", "y", "button", "duration", "coordinate_space"}}
                action["coordinate_space"] = "normalized"
        confidence = item["confidence"]
        if isinstance(confidence, bool) or not isinstance(confidence, (int, float)) or not math.isfinite(confidence) or not 0 <= confidence <= 1:
            raise ValueError(f"visual_findings[{index}].confidence must be between 0 and 1")
        result.append({**item, "label": label, "region": [x, y, width, height],
                       "associated_action": action, "confidence": float(confidence)})
    return result


def validate_compact_response(value: Any, *, candidate_ids: set[str]) -> dict[str, Any]:
    """Validate compact Game2Player output and translate it to the shared proposal shape."""
    if not isinstance(value, dict) or set(value) != {"objective", "preferred_actions", "ineffective_actions", "macro"}:
        raise ValueError("compact response fields do not match compact contract")
    objective = value["objective"]
    if not isinstance(objective, str) or len(objective) > 160:
        raise ValueError("objective must be a string of at most 160 characters")
    guidance: dict[str, Any] = {}
    for field_name in ("preferred_actions", "ineffective_actions"):
        values = value[field_name]
        if (not isinstance(values, list) or len(values) > 5 or
                any(not isinstance(item, str) or item not in candidate_ids for item in values)):
            raise ValueError(f"{field_name} contains invalid candidate IDs")
        guidance[field_name] = list(dict.fromkeys(values))
    guidance["recommended_trial_duration_s"] = None
    macro = value["macro"]
    if macro is not None and (not isinstance(macro, str) or len(macro) > 500):
        raise ValueError("macro must be null or a string of at most 500 characters")
    program_source = macro.strip() if isinstance(macro, str) else ""
    return {
        "action": "wait", "mode": "macro" if program_source else "cpu",
        "scene_interpretation": "compact model response",
        "objective": objective, "sub_objective": objective,
        "progress_evidence": "", "mechanics": [], "landmarks": [],
        "action_assessment": "compact structured guidance", "confidence": 0.5,
        "provenance": "current visual observation", "reason": "compact response",
        "program": {"source": program_source, "scene_dependent": True,
            "applicability": "current screenshot context", "max_age_s": 30.0,
            "conditions": {"scene_id": None, "screenshot_similarity_max_distance": 0.8,
                "visual_state": "any", "held_keys": None,
                "remaining_time_min_s": None, "remaining_time_max_s": None}},
        "guidance": guidance,
    }


def _request_audit_payload(serialized: str | None) -> dict[str, Any] | None:
    """Decode the exact backend request and redact only embedded image bytes."""
    if not serialized:
        return None
    try:
        payload = json.loads(serialized)
    except (TypeError, json.JSONDecodeError):
        return {"serialized": serialized[:30000]}
    for message in payload.get("messages", ()) if isinstance(payload, dict) else ():
        content = message.get("content") if isinstance(message, dict) else None
        if not isinstance(content, list):
            continue
        for item in content:
            if not isinstance(item, dict):
                continue
            image = item.get("image_url")
            if isinstance(image, dict) and isinstance(image.get("url"), str):
                image["url"] = f"[redacted image data URL; {len(image['url'])} characters]"
    return payload

V6_INSTRUCTIONS = """V6 supports four execution modes: cpu (autonomous explorer), strategic (guide CPU candidates), macro (short DSL program), and controller (Python closed-loop controller). Choose a generated controller only when current pixels and action history support a repeatable observation-to-action algorithm; otherwise choose the safest useful mode. CPU observations continue while a generated controller owns actions, but CPU action selection is suspended during that ownership.

When an active controller is identified in runtime constraints, set controller_decision to exactly one of continue, replace, or terminate. Continue means preserve that controller and ignore replacement/controller-mode output. Replace means prepare and activate a new validated controller; if it fails, the current controller remains active. Terminate applies only to the exact controller ID and version named in the request, and is valid only for the same episode and scene before the request deadline and freshness limit; otherwise preserve the current controller. With no active controller, use replace only when mode=controller; otherwise use continue. A rejected macro does not implicitly terminate an active controller.

For controller mode, return source that defines `class Controller` with synchronous `initialize(context)`, `process(observation)`, and `terminate(reason)` methods. `context` includes the latest public `initial_observation`; `observation` is JSON-compatible. Decode the current screenshot with `vision.open_png(observation['screenshot_png_b64'])` (returns a PIL RGB image); recent screenshots are transferred only when new, while actual executed input/outcome records are supplied. `context` contains the public brief, controls, viewport, deterministic seed, allowed imports and dynamically bounded decision budget. Return from process a dict with `actions` (zero or one canonical keyboard/mouse action), optional `macro_source` in the existing five-second DSL, optional `progress` and `confidence` in [0,1], optional `release_inputs` boolean, and optional `handoff_reason`. An empty action list means skip and keep current input state; set release_inputs=true to release while retaining ownership, or request handoff to terminate and return to CPU. Canonical keyboard actions are `{"action":"press_key","key":"ArrowLeft","duration":0.05}` or `{"action":"set_keys","keys":["ArrowLeft"]}`; mouse actions use the existing action contract. Do not return DSL-only names such as `tap` inside `actions`. Use only public controls. Do not access browser, evaluator, network, host files or hidden game state. Allowed imports: math, statistics, random, collections, itertools, PIL, numpy, cv2 and the supplied `vision` screenshot helper. Controller state persists in the worker process.

Return the full V6 structured response. In controller mode populate `controller` with source, objective, mechanics, visual detection approach, action selection approach, applicability, expected visible progress indicators, termination and handoff conditions, a 0–30 second source-age bound, lifetime up to 120 seconds, scene dependence, activation `conditions`, and `ongoing_conditions`. Activation conditions are checked once when a controller starts: use screenshot similarity and held keys only when needed to establish safe initial applicability. Ongoing conditions must allow normal gameplay changes to original pixels, player position, appearance, and held keys; use them for genuine runtime constraints such as scene identity, a visual-state safety bound, or remaining-time bounds. The controller should return `handoff_reason` when an explicit termination or handoff condition occurs. Coordinate actions must derive targets from the latest screenshot; macro coordinates are checked against their target region when executed. For keyboard-only strategies use broad safe conditions. Keep `program.source` empty unless mode=macro. Use mode=cpu or strategic with an empty program when generation is not justified. Model-reported progress is not trusted evaluator score."""

V6_INSTRUCTIONS += """

Candidate and applicability rules are strict: preferred_actions and ineffective_actions
must contain only exact candidate IDs copied from the supplied CPU candidate list. Do
not put action names or explanations in these arrays; use [] when no exact candidate
applies. Include all six fields in program.conditions and in both controller.conditions and controller.ongoing_conditions:
scene_id, screenshot_similarity_max_distance, visual_state, held_keys,
remaining_time_min_s, remaining_time_max_s. Use null for unknown/unneeded values,
visual_state='any', and held_keys=null unless they are real preconditions. Every
controller field is required in every mode; when mode is not controller, supply an
empty controller.source, empty descriptive fields/lists, conservative age/lifetime, and
the full conditions object. The strict schema may reject otherwise useful responses.

V6's key experiment is closed-loop control: keep title/restart handling brief, then
choose controller mode by default during active gameplay when any safe visual feedback
rule can improve on blind repetition. Do not stay in strategic CPU mode merely because
the complete route is unknown; the generated controller can explore and hand back when
its visual rule stalls. At a title screen, choose CPU only when an exact candidate safely
starts the game; otherwise choose a one-step macro using a documented start control,
then re-observe.
For macros, set program.max_age_s to at least the measured inference p95 plus two
seconds (capped at 30); an explicit smaller value can expire before execution. Set
program.source to an empty string in every non-macro mode. During active play, prefer a
closed-loop controller whenever a compact visual rule can select between valid actions
from the changing screenshot. If the route is unknown, explore with that visual rule
rather than staying strategic. Keep source concise, use only
the documented Controller API, and return to CPU when the rule or scene is no longer
valid. Use strategic mode for exact CPU candidate preferences when code generation is
not justified. Never invent candidate IDs or controls.

For mode=macro, program.source must use this exact DSL (milliseconds for durations):
`tap KEY [COUNT [INTERVAL_MS]]`; `hold KEYS DURATION_MS`; `click X Y [BUTTON]`;
`move X Y`; `drag X1 Y1 X2 Y2 DURATION_MS [BUTTON]`; `wait DURATION_MS`.
Separate commands with semicolons, use only listed controls, and keep the total at or
below five seconds. Do not write computer-use forms such as `press KEY 0.2` or
`press KEY for 0.2s`; the executor may reject them.

Controllers may need to survive visible title, death, restart and level transitions.
When the controller can detect and handle those states from pixels, set
scene_dependent=false and use broad conditions so source-age latency does not discard a
 useful controller. Bind to a particular scene only when its algorithm is genuinely
unsafe elsewhere. Set controller.max_age_s to at least measured inference p95 plus five
seconds to cover controller startup and activation checks, up to 30 seconds."""

V6_INSTRUCTIONS += """

Consistency check before returning: cpu/strategic means program.source="", controller.source="", and controller_decision="continue" unless terminating the exact active controller. Macro means a valid DSL program, empty controller.source, and no replacement directive. Controller means valid Python source, empty program.source, and controller_decision="replace". Copy only exact candidate IDs; use empty guidance arrays when unsure."""


def validate_v6_response(value: Any, *, candidate_ids: set[str] | None = None) -> dict[str, Any]:
    """Validate the model-independent V6 execution-mode and controller contract."""
    if not isinstance(value, dict) or "controller" not in value:
        raise ValueError("V6 response requires a controller object")
    mode = value.get("mode")
    if mode not in {"cpu", "strategic", "macro", "controller"}:
        raise ValueError("V6 mode must be cpu, strategic, macro or controller")
    normalized = copy.deepcopy(value)
    controller_decision = value.get("controller_decision")
    if controller_decision not in {"continue", "replace", "terminate"}:
        raise ValueError("controller_decision must be continue, replace or terminate")
    normalized.pop("controller", None)
    normalized.pop("controller_decision", None)
    normalized["mode"] = "macro" if mode == "macro" else "cpu"
    validated = validate_v5_response(normalized, candidate_ids=candidate_ids, v51=True)
    normalized["program"] = validated["program"]
    normalized["guidance"] = validated["guidance"]
    controller = copy.deepcopy(value["controller"])
    fields = set(V6_RESPONSE_SCHEMA["properties"]["controller"]["required"])
    if not isinstance(controller, dict) or set(controller) != fields:
        raise ValueError("controller does not match V6 controller contract")
    for key in ("source", "objective", "visual_detection", "action_selection", "applicability"):
        if not isinstance(controller[key], str):
            raise ValueError(f"controller.{key} must be a string")
    for key in ("mechanics", "expected_progress", "termination_conditions", "handoff_conditions"):
        if not isinstance(controller[key], list) or any(not isinstance(item, str) for item in controller[key]):
            raise ValueError(f"controller.{key} must be a string list")
    for key, lower, upper in (("max_age_s", 0.0, 30.0), ("max_lifetime_s", 1.0, 120.0)):
        number = controller[key]
        if isinstance(number, bool) or not isinstance(number, (int, float)) or not lower <= number <= upper:
            raise ValueError(f"controller.{key} must be in [{lower:g}, {upper:g}]")
    if not isinstance(controller["scene_dependent"], bool):
        raise ValueError("controller.scene_dependent must be boolean")
    condition_fields = set(V6_RESPONSE_SCHEMA["properties"]["controller"]["properties"]["conditions"]["required"])
    for condition_name in ("conditions", "ongoing_conditions"):
        condition_value = controller[condition_name]
        if not isinstance(condition_value, dict) or not set(condition_value) <= condition_fields:
            raise ValueError(f"controller.{condition_name} contains unknown fields or is not an object")
        for key, default in {
            "scene_id": None, "screenshot_similarity_max_distance": None,
            "visual_state": "any", "held_keys": None,
            "remaining_time_min_s": None, "remaining_time_max_s": None,
        }.items():
            condition_value.setdefault(key, default)
        condition_probe = copy.deepcopy(normalized)
        condition_probe["mode"] = "macro"
        condition_probe["program"]["source"] = "wait 1"
        condition_probe["program"]["applicability"] = f"controller {condition_name}"
        condition_probe["program"]["conditions"] = condition_value
        validate_v5_response(condition_probe, candidate_ids=candidate_ids, v51=True)
    if candidate_ids is not None:
        for key in ("preferred_actions", "ineffective_actions"):
            if not set(value["guidance"][key]) <= candidate_ids:
                raise ValueError(f"guidance.{key} contains IDs absent from originating request")
    if mode == "controller":
        validate_controller_source(controller["source"])
        if controller_decision != "replace":
            raise ValueError("controller mode requires controller_decision=replace")
    elif controller["source"].strip():
        raise ValueError("non-controller modes require empty controller.source")
    if controller_decision == "replace" and mode != "controller":
        raise ValueError("replace requires a generated controller mode")
    if controller_decision == "continue" and mode == "controller":
        raise ValueError("continue cannot include a replacement controller")
    if mode in {"cpu", "strategic", "controller"} and normalized["program"]["source"].strip():
        raise ValueError(f"{mode} mode requires empty program.source")
    normalized["mode"] = mode
    normalized["controller"] = controller
    normalized["controller_decision"] = controller_decision
    return normalized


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

    macro_terminal_states = MACRO_TERMINAL_STATES
    macro_events = metrics.get("macro_events", [])
    macro_ids = {event.get("macro_id") for event in macro_events
                 if event.get("state") == "generated" and event.get("macro_id")}
    macro_terminal = {
        event.get("macro_id") for event in macro_events
        if event.get("state") in macro_terminal_states and event.get("macro_id")
    }
    macro_terminal_counts: dict[str, int] = {}
    for event in macro_events:
        macro_id = event.get("macro_id")
        if macro_id and event.get("state") in macro_terminal_states:
            macro_terminal_counts[macro_id] = macro_terminal_counts.get(macro_id, 0) + 1
    started_count = len(request_started)
    proposal_count = len(proposal_ids)
    macro_count = len(macro_ids)
    return {
        "inference_requests": {"started": started_count, "terminal": len(request_terminal),
                               "reconciled": request_started == request_terminal},
        "proposals": {"produced": proposal_count, "terminal": len(proposal_terminal),
                      "reconciled": proposal_ids == proposal_terminal},
        "macros": {"generated": macro_count, "terminal": len(macro_terminal),
                   "reconciled": (macro_ids == macro_terminal and
                                  all(macro_terminal_counts.get(macro_id) == 1
                                      for macro_id in macro_ids))},
        "macro_terminal_event_counts": macro_terminal_counts,
        "macro_terminals_match_counters": (
            len(macro_terminal) == int(metrics.get("macros_completed", 0)) +
            int(metrics.get("macros_interrupted", 0)) + int(metrics.get("macros_rejected", 0)) +
            int(metrics.get("macros_expired", 0))
            + int(metrics.get("macro_horizon_completions", 0))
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


class _TacticalMemory:
    """Small episode-local memory updated only from accepted coaching and actual effects."""

    def __init__(self) -> None:
        self.goal: str | None = None
        self.patterns: dict[str, dict[str, Any]] = {}
        self.mechanics: dict[str, dict[str, Any]] = {}

    def clear(self) -> None:
        self.goal = None
        self.patterns.clear()
        self.mechanics.clear()

    @staticmethod
    def _rank(entry: dict[str, Any], *, scene_id: str | None,
              context_key: str | None = None) -> tuple[int, int, float, float]:
        return (int(bool(scene_id and entry.get("scene_id") == scene_id)),
                int(bool(context_key and entry.get("context_key") == context_key)),
                float(entry.get("confidence", 0.0)) * int(entry.get("attempts", 0)),
                float(entry.get("last_seen", 0.0)))

    @staticmethod
    def _trim(entries: dict[str, dict[str, Any]], *, scene_id: str | None,
              context_key: str | None = None, capacity: int = 3) -> None:
        keep = sorted(entries, key=lambda key: _TacticalMemory._rank(
            entries[key], scene_id=scene_id, context_key=context_key), reverse=True)[:capacity]
        for key in tuple(entries):
            if key not in keep:
                entries.pop(key, None)

    def observe_effects(self, effects: list[Any], *, scene_id: str | None) -> None:
        for effect in effects:
            if not getattr(effect, "actual_input", False) or not getattr(effect, "actions", ()):
                continue
            context = str(getattr(effect, "context_key", "unknown"))
            outcome = ("successful" if getattr(effect, "assessment", "") == "changed" or
                       getattr(effect, "objective_progress", None) else
                       "ineffective" if getattr(effect, "assessment", "") in {"stagnant", "failed"}
                       else "uncertain")
            if outcome == "uncertain":
                continue
            for action in effect.actions:
                if not isinstance(action, dict):
                    action = {"action": str(action)}
                action_key = json.dumps(action, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
                key = f"{scene_id or 'any'}|{context}|{action_key}"
                entry = self.patterns.setdefault(key, {"action": action, "scene_id": scene_id,
                    "context_key": context, "attempts": 0, "outcomes": {"successful": 0,
                    "ineffective": 0}, "observations": [], "last_seen": 0.0})
                entry["attempts"] += 1
                entry["outcomes"][outcome] = int(entry["outcomes"].get(outcome, 0)) + 1
                entry["last_seen"] = float(getattr(effect, "t", 0.0))
                entry["scene_id"] = scene_id or entry.get("scene_id")
                entry["context_key"] = context
                observation_id = str(getattr(effect, "observation_id", "") or "")
                if observation_id and observation_id not in entry["observations"]:
                    entry["observations"].append(observation_id)
                    entry["observations"] = entry["observations"][-8:]
                total = sum(entry["outcomes"].values())
                entry["confidence"] = max(entry["outcomes"].values()) / max(1, total)
            self._trim(self.patterns, scene_id=scene_id, context_key=context, capacity=6)

    def add_mechanic(self, claim: str, *, observation_id: str,
                     evidence_ids: tuple[str, ...] = (), confidence: float = 0.7,
                     recency: float = 0.0, scene_id: str | None = None,
                     context_key: str | None = None) -> None:
        normalized = " ".join("".join(char.lower() if char.isalnum() else " "
                                     for char in claim).split())
        if not normalized:
            return
        key = next((old for old in self.mechanics if old == normalized or
            difflib.SequenceMatcher(None, old, normalized).ratio() >= 0.88), normalized)
        item = self.mechanics.setdefault(key, {"claim": claim.strip(),
            "confidence": confidence, "supporting_observations": [], "supporting_effects": [],
            "attempts": 0, "last_seen": recency, "scene_id": scene_id,
            "context_key": context_key})
        item["attempts"] += 1
        if float(confidence) > float(item["confidence"]):
            item["claim"] = claim.strip()
        item["confidence"] = max(float(item["confidence"]), float(confidence))
        item["last_seen"] = max(float(item["last_seen"]), recency)
        item["scene_id"] = scene_id or item.get("scene_id")
        item["context_key"] = context_key or item.get("context_key")
        for value, key in ((observation_id, "supporting_observations"),
                           *((value, "supporting_effects") for value in evidence_ids)):
            if value and value not in item[key]:
                item[key].append(value)
                item[key] = item[key][-8:]
        ranked = sorted(self.mechanics, key=lambda key: self._rank(
            {**self.mechanics[key], "attempts": len(self.mechanics[key]["supporting_observations"])
                + len(self.mechanics[key]["supporting_effects"])},
            scene_id=scene_id, context_key=context_key), reverse=True)[:3]
        self.mechanics = {key: self.mechanics[key] for key in ranked}

    def summary(self, *, scene_id: str | None,
                context_key: str | None = None) -> dict[str, Any]:
        def ranked(outcome: str) -> list[dict[str, Any]]:
            entries = []
            for value in self.patterns.values():
                count = int(value.get("outcomes", {}).get(outcome, 0))
                total = int(value.get("attempts", 0))
                rate = count / max(1, total)
                if count and (rate > 0.5 if outcome == "successful" else rate <= 0.5):
                    entries.append(value)
            entries.sort(key=lambda item: (*self._rank(item, scene_id=scene_id,
                context_key=context_key), int(item.get("outcomes", {}).get(outcome, 0))), reverse=True)
            return copy.deepcopy(entries[:3])
        mechanics = sorted(self.mechanics.values(), key=lambda item: (
            int(bool(scene_id and item.get("scene_id") == scene_id)),
            int(bool(context_key and item.get("context_key") == context_key)),
            int(bool(item.get("supporting_observations") or item.get("supporting_effects"))),
            float(item.get("confidence", 0.0)), float(item.get("last_seen", 0.0))), reverse=True)
        return {"current_goal": self.goal, "successful_action_patterns": ranked("successful"),
                "ineffective_action_patterns": ranked("ineffective"),
                "established_mechanics": copy.deepcopy(mechanics[:3])}


def _bind_unreferenced_objective_screenshots(model: dict[str, Any], observation_id: str,
                                             rebindings: list[dict[str, str]] | None = None
                                             ) -> dict[str, Any]:
    """Bind screenshot claims lacking provenance to the focused request frame.

    The objective request supplies one current screenshot. Explicitly wrong or
    stale IDs remain invalid; only omitted IDs are repaired.
    """
    result = copy.deepcopy(model)
    claims = [result.get("primary")]
    for key in ("success_conditions", "failure_conditions", "constraints",
                "progress_indicators", "unknowns"):
        claims.extend(result.get(key) or [])
    claims.extend(item.get("claim") for item in result.get("resources") or [] if isinstance(item, dict))
    claims.extend(item.get("claim") for item in result.get("intermediate") or [] if isinstance(item, dict))
    for claim in claims:
        if not isinstance(claim, dict):
            continue
        evidence = claim.get("evidence")
        if not isinstance(evidence, dict) or evidence.get("kind") != "screenshot":
            continue
        source_id = evidence.get("observation_id")
        normalized = "".join(char.lower() for char in str(source_id or "") if char.isalnum())
        aliases = {"image1", "screenshot1", "currentimage", "currentscreenshot"}
        if not source_id or normalized in aliases:
            evidence["observation_id"] = observation_id
            if source_id and rebindings is not None:
                rebindings.append({"claimed_observation_id": str(source_id),
                    "resolved_observation_id": observation_id,
                    "reason": "recognized_current_image_alias"})
    return result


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
                 strategy_max_age_s: float = 180.0,
                 temporal_memory_enabled: bool = True,
                 strategic_context_enabled: bool = True,
                 action_effect_adaptation_enabled: bool = True,
                 strategic_guidance_enabled: bool = True,
                 macro_execution_enabled: bool = True,
                 controller_decision_budget_s: float = DECISION_BUDGET_S,
                 controller_max_lifetime_s: float = 120.0,
                 controller_cpu_limit: float = 2.0,
                 controller_memory_limit_mb: int = 1024,
                 controller_generation_probe: bool = False,
                 strategic_event_cooldown_s: float = 10.0,
                 strategic_periodic_s: float = 60.0,
                 strategic_context_token_budget: int = 32768,
                 objective_initialization_reasoning_effort: str | None = None,
                 lifecycle_enabled: bool = False,
                 action_rejection_enabled: bool = False,
                 objective_reward_mode: str = "coach",
                 objective_reward_weight: float = .35,
                 exploration_reward_weight: float = .40,
                 controllability_reward_weight: float = .25,
                 capabilities: CapabilityConfig | dict[str, bool] | None = None,
                 tactical_config: TacticalConfig | dict[str, Any] | None = None,
                 tactical_client: Any | None = None):
        if guidance_max_age_s <= 0 or immediate_max_age_s <= 0 or strategy_max_age_s <= 0:
            raise ValueError("proposal ages must be positive")
        if not 0 < macro_horizon_s <= 5.0:
            raise ValueError("macro_horizon_s must be in (0, 5]")
        self.model_id = model_id
        self.fast_objective_initialization = objective_initialization_reasoning_effort is not None
        self.guidance_max_age_s = guidance_max_age_s
        self.strategy_max_age_s = strategy_max_age_s
        self.immediate_max_age_s = immediate_max_age_s
        self.macro_horizon_s = macro_horizon_s
        if response_mode not in {"strategic", "macro-first", "v5-structured", "v5.1-structured", "v6-structured", "compact-structured", "v7-coaching", "v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES, "native-qwen"}:
            raise ValueError("unknown hybrid response mode")
        if controller_generation_probe and response_mode != "v6-structured":
            raise ValueError("controller-generation probe requires the V6 structured response mode")
        if not 50 <= discrete_key_interval_ms <= 1000:
            raise ValueError("discrete_key_interval_ms must be in 50..1000")
        if not 0 < controller_decision_budget_s <= 0.2:
            raise ValueError("controller decision budget must be in (0, 200 ms]")
        if not 0 < controller_max_lifetime_s <= 120.0:
            raise ValueError("controller lifetime must be in (0, 120] seconds")
        if controller_cpu_limit <= 0 or controller_memory_limit_mb < 128:
            raise ValueError("controller sandbox limits are invalid")
        self.response_mode = response_mode
        self.capabilities = CapabilityConfig.from_mapping(capabilities)
        if isinstance(tactical_config, dict):
            tactical_config = TacticalConfig(**tactical_config)
        if tactical_config is None:
            import os
            tactical_config = TacticalConfig(enabled=self.capabilities.tactical_vlm,
                endpoint=os.environ.get("GCA_TACTICAL_ENDPOINT", "http://127.0.0.1:30001/v1"))
        elif tactical_config.enabled != self.capabilities.tactical_vlm:
            tactical_config = replace(tactical_config, enabled=self.capabilities.tactical_vlm)
        self.tactical_worker = TacticalWorker(tactical_config, client=tactical_client)
        self.tactical_worker.event_sink = self._emit_tactical_trace_event
        self._tactical_event_game_time_s: float | None = None
        self._tactical_candidate_id: str | None = None
        self._tactical_recommendation_id: str | None = None
        # A selected recommendation remains the provenance for its CPU action
        # trial after the one-shot recommendation has been consumed.
        self._tactical_trial_provenance: dict[str, dict[str, Any]] = {}
        self._tactical_dispatches_by_execution: dict[str, dict[str, Any]] = {}
        self._tactical_input_history: list[dict[str, Any]] = []
        self._tactical_outcome_stats: dict[str, dict[str, float]] = {}
        self._tactical_last_cpu_choice: str | None = None
        self._tactical_last_changed_decision = False
        self._tactical_arbitrated_at_s: float | None = None
        self._tactical_current_objective_id = "primary"
        self._tactical_current_kind = "candidate"
        self._tactical_behavior_context: dict[str, str | None] = {}
        self._tactical_recommendations_seen = 0
        self.visual_entity_tracking_enabled = self.capabilities.entity_tracking
        self.spatial_world_model = (SpatialWorldModel(
            minimum_identity_observations=3 if self.capabilities.robust_spatial_correlation else 2,
            camera_static_masking=self.capabilities.robust_spatial_correlation,
            reconstruct_visual_grid=self.capabilities.visual_navigation_reconstruction,
            smooth_motion=self.capabilities.robust_spatial_correlation)
            if self.capabilities.spatial_world_model else None)
        self.spatial_worker = (SpatialUpdateWorker(self.spatial_world_model)
            if self.spatial_world_model is not None else None)
        self._spatial_latest_result = None
        self._spatial_worker_generation = 0
        self._spatial_trace_generation = 0
        self._spatial_input_history: list[dict[str, Any]] = []
        self._spatial_entities_current: list[dict[str, Any]] = []
        self._spatial_snapshot_observation_id: str | None = None
        self.temporal_memory_enabled = temporal_memory_enabled
        self.strategic_context_enabled = strategic_context_enabled
        self.action_effect_adaptation_enabled = action_effect_adaptation_enabled
        self.strategic_guidance_enabled = strategic_guidance_enabled
        self.macro_execution_enabled = macro_execution_enabled
        self.lifecycle_enabled = bool(lifecycle_enabled)
        self.action_rejection_enabled = bool(action_rejection_enabled)
        if objective_reward_mode not in {"disabled", "observe", "learn", "coach"}:
            raise ValueError("objective_reward_mode must be disabled, observe, learn, or coach")
        self.objective_reward_mode = objective_reward_mode
        explorer_config = explorer_config or ExplorerConfig()
        if objective_reward_mode != "disabled":
            explorer_config = replace(explorer_config,
                objective_reward_enabled=objective_reward_mode in {"learn", "coach"},
                objective_reward_weight=objective_reward_weight,
                exploration_reward_weight=exploration_reward_weight,
                controllability_reward_weight=controllability_reward_weight)
        self.objective_reward_engine = ObjectiveRewardEngine(
            enabled=objective_reward_mode != "disabled", mode=objective_reward_mode)
        self.execution_progress_tracker = ExecutionProgressTracker()
        self.mechanics_memory = MechanicsMemory()
        self._mechanics_entity_seen: set[tuple[str, str]] = set()
        self._reward_discovery_last_request_s = 0.0
        self._reward_discovery_attempts = 0
        self._last_indicator_discovery_eligibility_signature = None
        self._entity_discovery_last_request_s = 0.0
        self._entity_discovery_attempts = 0
        self._last_lifecycle_request_s = 0.0
        self._lifecycle_request_count = 0
        self._lifecycle_request_counts: dict[str, int] = {}
        self._last_lifecycle_request_evidence: str | None = None
        self._lifecycle_recovery_epoch = 0
        self._lifecycle_scheduler_was_active = False
        self._pending_lifecycle_request_key: str | None = None
        self._objective_init_last_request_s = 0.0
        self._objective_init_attempts = 0
        self._objective_refresh_pending = False
        self._strategic_requests_since_coaching = 0
        self._strategic_request_eligible_since: dict[str, float] = {}
        self._strategy_reassessment_cooldown_until_s = 0.0
        self._last_successful_strategic_intervention_s: float | None = None
        self._indicator_discovery_request_by_id: dict[str, str] = {}
        self._last_rejection_request_s = 0.0
        self._rejection_request_count = 0
        self._rejection_inspected_cues: set[str] = set()
        self._last_reward_events: list[RewardEvent] = []
        self._productive_macro_sources: dict[str, StrategicProposal] = {}
        self._productive_repeat_queue: list[str] = []
        self._active_reusable_behavior: dict[str, Any] | None = None
        self._active_behavior_started_s: float | None = None
        self._active_behavior_progress: dict[str, Any] = {}
        self._controller_monitor_state: dict[tuple[str, str, int], dict[str, Any]] = {}
        self.lifecycle_manager = VisualLifecycleManager(enabled=self.lifecycle_enabled)
        self.rejection_feedback = RejectionFeedback(enabled=self.action_rejection_enabled)
        self.visual_knowledge = VisualKnowledgeMemory()
        self.visual_entity_descriptions: list[VisualEntityDescription] = []
        self.visual_entity_trackers: dict[str, ObjectTracker] = {}
        self.autonomous_object_tracker = AutonomousObjectTracker()
        self._entity_detection_results: dict[str, list[dict[str, Any]]] = {}
        self._entity_detector_health: dict[str, dict[str, Any]] = {}
        self._entity_detector_revisions: dict[str, str] = {}
        self._entity_template_source_owners: dict[str, str] = {}
        self._entity_track_event_state: dict[str, dict[str, dict[str, Any]]] = {}
        self._entity_source_frame_cache: dict[tuple[str, str], VisualFrame] = {}
        self.learned_rejections: list[dict[str, Any]] = []
        self._rejection_dispatch_history = []
        self._ambiguous_rejections = []
        self._lifecycle_macro_proposal = None
        self.discrete_key_interval_ms = discrete_key_interval_ms
        self.controller_decision_budget_s = controller_decision_budget_s
        self.controller_max_lifetime_s = controller_max_lifetime_s
        self.controller_cpu_limit = controller_cpu_limit
        self.controller_memory_limit_mb = controller_memory_limit_mb
        self.controller_generation_probe = bool(controller_generation_probe)
        vlm_config = config or VLMConfig()
        if objective_initialization_reasoning_effort is not None:
            request_overrides = dict(vlm_config.request_thinking_overrides)
            request_overrides["objective_understanding"] = objective_initialization_reasoning_effort
            vlm_config = replace(vlm_config, request_thinking_overrides=request_overrides)
        if response_mode in {"v5-structured", "v5.1-structured", "v6-structured", "compact-structured", *V7_RESPONSE_MODES}:
            # V5's selector owns the image budget; avoid double-sending overlapping
            # VLMHistory screenshots and retain a compact textual interaction tail.
            vlm_config = replace(vlm_config, images_max=0,
                                 history_steps=min(vlm_config.history_steps, 12))
        elif response_mode == "native-qwen":
            # Keep the pretrained Qwen format but leave room below SGLang's multimodal
            # KV-cache context ceiling for the current image and model output. The
            # temporal-memory selector below is the sole historical-image source.
            vlm_config = replace(vlm_config, images_max=0,
                                 history_steps=min(vlm_config.history_steps, 8))
        response_instructions = (
            None if response_mode == "native-qwen" else
            V6_INSTRUCTIONS + "\n\nFor this controller-generation validation probe, once active gameplay is visible, "
            "choose mode=controller and return a concise, screenshot-conditioned controller "
            "that uses public controls; use CPU or one macro only for title/restart handling."
            if response_mode == "v6-structured" and self.controller_generation_probe else
            V51_INSTRUCTIONS if response_mode == "v5.1-structured" else
            V6_INSTRUCTIONS if response_mode == "v6-structured" else
            (V71_COACHING_INSTRUCTIONS + "\nDerive objective_model from public instructions, controls, the current screenshot and established knowledge. Keep the primary objective identity stable; preserve established claims verbatim unless a supported refinement is justified. Keep the same IDs for intermediate objectives and resource definitions; IDs represent identity, not wording. Each claim requires verifiable evidence {kind, reference, observation_id}: cite public_instruction/control_definition with a source reference, or screenshot with the exact current observation ID. Do not replace documented evidence with weaker visual/hypothesis evidence. When later evidence explicitly invalidates prior knowledge, set refinement_reason to `supersedes: <exact prior claim text>` for claim lists or `supersedes: id:<stable-id>` for intermediate objectives/resources, followed by the supporting reason. Only supersede a claim when cited evidence supports the contradiction. Omit unknown claims with empty text or arrays, and do not repeat current resource quantities as persistent resource definitions. Resource definitions require importance critical/high/medium/low; raise or lower importance when supporting evidence justifies it. Dynamic quantities belong in transient scene interpretation. List prioritized intermediate objectives (1 is highest), select current_id, and set addressed_objective_id to that exact objective. Make coaching objective, guidance, strategy, and expected outcomes serve the accepted primary objective and addressed intermediate objective. Progress indicators are observable evidence, never evaluator scores.") if response_mode in {"v8.0-coaching", "v8.1-coaching"} else
            V71_COACHING_INSTRUCTIONS if response_mode == "v7.1-coaching" else
            V7_COACHING_INSTRUCTIONS if response_mode == "v7-coaching" else
            COMPACT_RESPONSE_INSTRUCTIONS if response_mode == "compact-structured" else
            V5_INSTRUCTIONS if response_mode == "v5-structured" else
            MACRO_FIRST_INSTRUCTIONS if response_mode == "macro-first" else GUIDANCE_INSTRUCTIONS
        )
        if response_mode in V81_MINIMAL_MODES:
            response_instructions = ""
        if response_mode == "v8.1-coaching":
            response_instructions = response_instructions.replace(
                "action_combinations, trial_duration_s, expected_outcomes",
                "action_combinations, expected_outcomes")
            response_instructions += ("\n`trial_duration_s` is optional guidance. If omitted, the runtime uses no "
                                      "duration recommendation; when supplied use 0.2, 0.4, 0.8, or null.")
            response_instructions += ("\nFor `visual_findings`, inspect the current screenshot and identify only visible, localized evidence: "
                "lifecycle labels title/overlay/loading/active/failure/success/recovery/uncertain; explicit action rejection indicators; "
                "or reusable mechanics cues. Each finding must give a normalized screenshot region [x,y,width,height], "
                "a visible visual_anchor, semantic meaning, and confidence 0..1. Omit associated_action or use null when no action is supported. "
                "Identify active gameplay from visible evidence. During lifecycle recovery propose a validated alternative action, macro or controller. "
                "For rejection cues specify the causal associated_action only when supported by evidence. "
                "Use canonical press_key/press_keys or click/click_hold/mouse_move actions only; mouse x/y are normalized "
                "to the screenshot and grounded in the region. Use null or an empty array when uncertain; never infer evaluator state. "
                "These findings are used to learn region templates, which the CPU will later match without model calls or OCR.")
        self.vlm = VLMHarness(
            model_id=model_id,
            config=replace(vlm_config, prompt_suffix=response_instructions,
                minimal_context=response_mode in V81_MINIMAL_MODES,
                images_max=0 if response_mode in V81_MINIMAL_MODES else vlm_config.images_max,
                history_steps=min(vlm_config.history_steps, 1) if response_mode in V81_MINIMAL_MODES else vlm_config.history_steps,
                system_prompt_override=(self._minimal_system_prompt() if response_mode in V81_MINIMAL_MODES else None)),
        )
        if response_mode in {"v5-structured", "v5.1-structured", "v6-structured", "compact-structured", *V7_RESPONSE_MODES}:
            self.vlm.action_contract = replace(
                self.vlm.action_contract, structured_schema=(
                    V6_RESPONSE_SCHEMA if response_mode == "v6-structured" else
                    structured_response_schema(V81_RESPONSE_SCHEMA_VERSION, ()) if response_mode == "v8.1-coaching" else
                    structured_response_schema((V81D_RESPONSE_SCHEMA_VERSION if response_mode == "v8.1d-coaching" else
                        V81F_RESPONSE_SCHEMA_VERSION if response_mode == "v8.1f-coaching" else
                        V81B_RESPONSE_SCHEMA_VERSION), ()) if response_mode in V81_MINIMAL_MODES else
                    structured_response_schema(V80_RESPONSE_SCHEMA_VERSION, ()) if response_mode in {"v8.0-coaching", "v8.1-coaching"} else
                    structured_response_schema(V71_RESPONSE_SCHEMA_VERSION, ()) if response_mode == "v7.1-coaching" else
                    structured_response_schema(V7_RESPONSE_SCHEMA_VERSION, ()) if response_mode == "v7-coaching" else
                    structured_response_schema(COMPACT_RESPONSE_SCHEMA_VERSION, ()) if response_mode == "compact-structured" else
                    V51_RESPONSE_SCHEMA if response_mode == "v5.1-structured" else V5_RESPONSE_SCHEMA),
                structured_name=("v8_1_visual_objective_coaching" if response_mode == "v8.1-coaching" else
                                 "v8_1d_ultra_minimal_coaching" if response_mode == "v8.1d-coaching" else
                                 "v8_1f_tactical_memory_coaching" if response_mode == "v8.1f-coaching" else
                                 "v8_1b_minimal_coaching" if response_mode == "v8.1b-coaching" else
                                 "v8_1c_coaching" if response_mode == "v8.1c-coaching" else
                                 "v8_0_objective_coaching" if response_mode in {"v8.0-coaching", "v8.1-coaching"} else
                                 "v7_1_strategic_coaching" if response_mode == "v7.1-coaching" else
                                 "v7_strategic_coaching" if response_mode == "v7-coaching" else
                                 "compact_gameplay_response" if response_mode == "compact-structured"
                                 else "gameplay_response"), note=False,
            )
        if response_mode in {"v5.1-structured", "v6-structured", *V7_RESPONSE_MODES}:
            explorer_config = replace(explorer_config or ExplorerConfig(),
                                      require_verified_execution=True)
        self.explorer = AdaptiveExplorer(explorer_config)
        self._entity_worker_enabled = False
        self._entity_worker_lock = threading.RLock()
        self.entity_worker: VisualAlgorithmWorker | None = None
        self._visual_worker_episode_id: str | None = None
        self.action_contract = self.explorer.action_contract
        self._task: asyncio.Task | None = None
        self._task_request_id: str | None = None
        self._task_request_type: str | None = None
        self._objective_discovery_phase_started_s: float | None = None
        self._discrete_objective_next_action_s: float | None = None
        self._discrete_objective_pending_observation_id: str | None = None
        self._proposal: StrategicProposal | None = None
        self._screenshot_lease_owners: dict[str, str] = {}
        self._last_minimal_coaching: dict[str, Any] | None = None
        self.tactical_memory = _TacticalMemory()
        self._accepted_guidance_ids: set[str] = set()
        self._episode_id: str | None = None
        self._game: Any | None = None
        self._contract = ActionContract(max_actions=1, duration_policy="optional")
        self._closed = False
        self.metrics: dict[str, Any] = self._new_metrics()
        self.metrics["objective_reward_config"] = {
            "mode": self.objective_reward_mode,
            "weights": {"objective": self.explorer.config.objective_reward_weight,
                "exploration": self.explorer.config.exploration_reward_weight,
                "controllability": self.explorer.config.controllability_reward_weight},
            "evaluator_data_available_to_agent": False,
        }
        self.last_trace: dict[str, Any] = {}
        self.scene_id = "episode:0"
        self.rejection_reasons: dict[str, int] = {}
        self.temporal_memory = TemporalVisualMemory()
        self.action_sequence_memory = ActionSequenceMemory()
        self.strategic_state: dict[str, Any] = {}
        self._strategic_state_owner_proposal_id: str | None = None
        self.strategic_event_detector = StrategicEventDetector(
            cooldown_s=strategic_event_cooldown_s, periodic_s=strategic_periodic_s)
        self.strategic_context_token_budget = max(1024, int(strategic_context_token_budget))
        self._active_strategy_trial: StrategyTrial | None = None
        self._strategy_version = 0
        self._strategy_last_outcome = "inconclusive"
        self._strategy_history: list[dict[str, Any]] = []
        self._completed_objective_ids: set[str] = set()
        self._strategy_entity_seen: set[tuple[str, str]] = set()
        self._selected_execution_mechanism = "cpu"
        self._published_explorer_knowledge_ids: set[str] = set()
        self._strategy_mechanism_stats: dict[str, dict[str, float]] = {}
        self._v7_trigger_events: tuple[dict[str, Any], ...] = ()
        self._committed_update_ids: set[str] = set()
        self._learned_visual_finding_proposal_ids: set[str] = set()
        self._macro_compilation_attempt_ids: set[str] = set()
        self._harness_context: HarnessContext | None = None
        self._active_generated_runtime: IsolatedControllerRuntime | None = None
        self._active_generated_spec: GeneratedControllerSpec | None = None
        self._active_generated_started_s: float | None = None
        self._active_generated_scene_id: str | None = None
        self._active_generated_proposal: StrategicProposal | None = None
        self._active_controller_screenshot_owner: str | None = None
        self._pending_runtime_cleanup: list[IsolatedControllerRuntime] = []
        self._cleanup_tasks: set[asyncio.Task] = set()
        self._cleanup_runtimes: set[IsolatedControllerRuntime] = set()
        self._pending_controller_activation: tuple[GeneratedControllerSpec, IsolatedControllerRuntime,
                                                   StrategicProposal, asyncio.Task] | None = None

    @staticmethod
    def _new_metrics() -> dict[str, Any]:
        return {
            "proposals_received": 0, "proposals_accepted": 0, "proposals_rejected": 0,
            "proposal_expirations": 0, "proposal_scene_invalidations": 0,
            "proposal_parsing_failures": 0, "proposal_execution_failures": 0,
            "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0,
            "tactical_memory_summary": {},
            "immediate_overrides": 0, "immediate_rejections": 0,
            "native_actions_proposed": 0, "native_actions_accepted": 0,
            "native_actions_rejected": 0,
            "decisions_influenced": 0, "guidance_influence_proposals": 0,
            "guidance_accepted": 0, "guidance_applicable": 0,
            "guidance_candidate_scores_modified": 0,
            "guidance_action_selection_changed": 0, "guidance_effect_events": [],
            "model_calls": 0, "tokens": {},
            "inference_latency_s": [], "inference_errors": [], "rejection_reasons": {},
            "macros_generated": 0, "macros_accepted": 0, "macros_completed": 0,
            "macros_interrupted": 0, "macros_rejected": 0, "macros_expired": 0,
            "macro_horizon_completions": 0,
            "macro_scene_invalidations": 0,
            "macro_parse_failures": 0, "macro_execution_failures": 0,
            "macro_validation_attempts": 0, "macro_validation_successes": 0,
            "macro_compilation_attempts": 0, "macro_compilation_successes": 0,
            "macro_typed_compilation_successes": 0,
            "macro_acceptance_attempts": 0, "macro_acceptance_successes": 0,
            "macro_execution_attempts": 0, "macro_execution_successes": 0,
            "macro_failure_reasons": {},
            "macro_validation_failure_reasons": {},
            "macro_compilation_failure_reasons": {},
            "macro_recent_failures": [],
            "macro_seconds": 0.0, "macro_duration_samples_s": [],
            "cpu_fallback_decisions": 0, "model_responses_received": 0,
            "schema_preparation_s": [], "schema_cache_hits": 0, "schema_cache_misses": 0,
            "macro_generation_attempts": 0, "raw_model_outputs": [],
            "response_modes": {"macro": 0, "cpu": 0, "strategic": 0,
                                "controller": 0, "native-qwen": 0},
            "response_requested_modes": {"macro": 0, "cpu": 0, "strategic": 0,
                                         "controller": 0, "native-qwen": 0},
            "response_selected_modes": {"macro": 0, "cpu": 0, "strategic": 0,
                                         "controller": 0, "native-qwen": 0},
            "response_executed_modes": {"macro": 0, "cpu": 0, "strategic": 0,
                                         "controller": 0, "native-qwen": 0},
            "response_mode_events": [],
            "structured_response_attempts": 0, "structured_response_valid": 0,
            "structured_response_invalid": 0, "structured_response_received": 0,
            "context_image_counts": [],
            "context_text_chars": [], "temporal_memory_bytes": [],
            "strategic_objective_updates": 0, "same_objective_continuations": 0,
            "objective_validation_errors": [],
            "indicator_validation_errors": [], "capability_request_routes": [],
            "objective_reward_events": [],
            "objective_reward_measurements": [], "objective_reward_learning_updates": [],
            "objective_reward_execution_feedback": [],
            "execution_objectives": [], "mechanics_hypotheses": [],
            "objective_reward_config": {},
            "action_effect_samples": 0, "unchanged_action_effects": 0,
            "repeated_ineffective_action_effects": 0,
            "strategic_updates_accepted": 0, "strategic_updates_rejected": 0,
            "objective_validation_events": [],
            "inference_requests_started": 0, "inference_requests_completed": 0,
            "inference_requests_cancelled": 0, "inference_requests_timed_out": 0,
            "proposal_ids": [], "macro_ids": [],
            "model_response_events": [],
            "inference_events": [], "proposal_events": [], "macro_events": [],
            "macro_normalizations": [],
            "applicability_rejections": 0, "ineffective_memory_applied": 0,
            "controllers_generated": 0, "controllers_validated": 0,
            "controllers_rejected": 0, "controllers_activated": 0,
            "controllers_terminated": 0, "controller_decisions": 0,
            "controller_directives_rejected": 0,
            "controller_decision_latency_s": [], "controller_generation_latency_s": [],
            "controller_lifetime_s": [], "controller_events": [],
            "controller_handoff_reasons": {}, "controller_active_input_s": 0.0,
            "controller_waiting_s": 0.0, "controller_ownership_s": 0.0,
            "controller_sources": [],
            "penalty_selection_changes": 0,
            "lifecycle": {"states": {}, "transitions": 0, "start_attempts": 0,
                "restart_attempts": 0, "successful_transitions": 0,
                "recovery_failures": 0, "recovery_latency_s": []},
            "action_rejections": 0, "repeated_rejected_actions": 0,
            "unattributed_rejection_cues": 0,
            "rejection_selection_changes": 0, "learned_constraints": [],
            "rejection_cue_events": [], "rejection_penalty_events": [],
            "visual_signatures_learned": 0, "visual_signatures_recognized": 0,
            "lifecycle_evidence_chain": [],
            "visual_finding_validation_errors": 0, "visual_finding_errors": [],
            "strategic_events": {}, "strategic_event_log": [],
            "strategic_event_to_request_s": [], "strategic_event_to_intervention_s": [],
            "strategy_lifecycles": [], "strategy_assessments": {},
            "strategy_history": [], "strategy_mechanism_outcomes": [],
            "objective_strategy_outcomes": [],
            "reflection_events": [], "context_assembly_s": [],
            "coaching_influence_decisions": 0,
            "coaching_response_normalizations": [],
        }

    def _macro_runtime_constraints(self) -> MacroRuntimeConstraints:
        controls = getattr(getattr(self._game, "player", None), "controls", None)
        allowed = set(getattr(controls, "allowed_keys", ()) or ())
        allowed.update(getattr(controls, "lifecycle_keys", ()) or ())
        public_brief = str(getattr(self.explorer, "public_brief", ""))
        if re.search(r"\bany\s+key\b", public_brief, re.IGNORECASE):
            allowed.update(PLAYWRIGHT_KEYS)
        canonical_keys = frozenset(key for raw_key in allowed
                                   if (key := normalize_key(raw_key)) in SCHEMA_SAFE_PLAYWRIGHT_KEYS)
        width = int(getattr(self._game, "width", 1280))
        height = int(getattr(self._game, "height", 720))
        return MacroRuntimeConstraints(
            allowed_keys=canonical_keys,
            allow_mouse=bool(getattr(controls, "allow_clicks", True)),
            viewport=(width, height),
            max_horizon_ms=round(self.macro_horizon_s * 1000),
        )

    def _minimal_system_prompt(self, request_type: str = "minimal_coaching",
                               constraints: MacroRuntimeConstraints | None = None,
                               candidate_ids: set[str] | None = None) -> str:
        constraints = constraints or MacroRuntimeConstraints()
        mode = self.response_mode
        if request_type == "minimal_coaching":
            if mode == "v8.1d-coaching":
                return V81D_COACHING_PROMPT
            version = (V81D_RESPONSE_SCHEMA_VERSION if mode == "v8.1d-coaching" else
                       V81F_RESPONSE_SCHEMA_VERSION if mode == "v8.1f-coaching" else
                       V81B_RESPONSE_SCHEMA_VERSION)
            prompt = V81B_COACHING_PROMPT
        else:
            if request_type == "objective_understanding" and self.fast_objective_initialization:
                return (OBJECTIVE_INIT_V2_PROMPT +
                    " Cite screenshot claims with the exact current observation ID. "
                    "Cite documented claims with public-instruction evidence and no observation ID.")
            version = (V81C_OBJECTIVE_INIT_V2_SCHEMA_VERSION
                if request_type == "objective_understanding" and self.fast_objective_initialization
                else V81C_RESPONSE_SCHEMA_VERSION + ":" + request_type)
            prompt = V81C_PROMPTS[request_type]
        if request_type == "objective_understanding":
            prompt += (" For every screenshot-backed claim, set evidence.observation_id to the exact current "
                       "observation ID supplied in context. Public-instruction claims must cite public_instruction "
                       "and must not include an observation_id.")
        schema = structured_response_schema(version, candidate_ids or set(), constraints)
        pieces = [prompt, "Response schema: " + json.dumps(schema, ensure_ascii=False, separators=(",", ":"))]
        if request_type in {"minimal_coaching", "lifecycle_recovery", "mechanics_discovery",
                            "controller_development", "strategy_reassessment"}:
            pieces.append("Typed macro command definitions:\n" + macro_command_reference(constraints))
        return "\n\n".join(pieces)

    def _select_mandatory_capability_request(self, observation: HarnessObservation) -> str | None:
        now = time.monotonic()
        state = self.lifecycle_manager.recovery_context_state
        lifecycle_state = self.lifecycle_manager.state
        evidence_key = repr(self.lifecycle_manager._evidence_key)
        if lifecycle_state == "active":
            self._lifecycle_scheduler_was_active = True
        elif self._lifecycle_scheduler_was_active:
            self._lifecycle_recovery_epoch += 1
            self._lifecycle_scheduler_was_active = False
        unresolved = lifecycle_state in {"uncertain", "unknown", "recovery_exhausted"}
        inspection_slot = int(now // 60) if unresolved else 0
        recovery_key = (f"{self._episode_id}|{self._lifecycle_recovery_epoch}|"
                        f"{evidence_key}|{inspection_slot}")
        evidence_requests = self._lifecycle_request_counts.get(recovery_key, 0)
        key_changed = evidence_key != self._last_lifecycle_request_evidence
        verification_pending = bool(self.lifecycle_manager._awaiting_transition or
                                    self.lifecycle_manager._pending_action is not None)
        lifecycle_due = (evidence_requests == 0 or key_changed or
            (unresolved and
             now - self._last_lifecycle_request_s >= 20.0) or
            (verification_pending and now - self._last_lifecycle_request_s >= 5.0))
        if (self.lifecycle_enabled and state != "active" and lifecycle_due and
                evidence_requests < 3 and
                now - self._last_lifecycle_request_s >= (0.0 if key_changed else 5.0)):
            self._pending_lifecycle_request_key = recovery_key
            return "lifecycle_recovery"
        kinds = {str(event.get("kind")) for event in self._v7_trigger_events}
        priority = {"action_rejection": 5, "ineffective_action": 4,
                    "action_loop": 3, "stagnation": 2}
        triggers = [{**event, "kind": "action_rejection", "event_id": event.get("cue_id")}
                    for event in self.rejection_feedback.events if event.get("cue_id")]
        triggers.extend(event for event in self._v7_trigger_events if event.get("kind") in priority)
        triggers = [event for event in triggers if str(event.get("event_id") or
                    event.get("observation_id") or event.get("cue_id") or "")
                    not in self._rejection_inspected_cues]
        trigger = max(triggers, key=lambda item: priority.get(str(item.get("kind")), 0), default=None)
        rejection_key = str((trigger or {}).get("event_id") or (trigger or {}).get("cue_id") or
                            (trigger or {}).get("observation_id") or "")
        rejection_triggered = bool(rejection_key)
        if (self.rejection_feedback.enabled and rejection_triggered and
                self._rejection_request_count < 12 and
                now - self._last_rejection_request_s >= (8.0 if self._rejection_request_count else 0.0)):
            self._pending_rejection_trigger_key = rejection_key
            return "rejection_investigation"
        return None

    def _fresh_provisional_entity_tracks(self,
            observation: HarnessObservation | None) -> list[dict[str, Any]]:
        """Return recent CPU-discovered objects eligible for semantic enrichment."""
        if observation is None or not self.capabilities.autonomous_object_discovery:
            return []
        worker = getattr(self, "entity_worker", None)
        latest = getattr(worker, "latest", None)
        if not callable(latest) or not getattr(worker, "is_alive", False):
            return []
        episode_id = str(getattr(observation, "episode_id", "") or "")
        capture = getattr(observation, "captured_at_monotonic_s", None)
        if capture is None:
            capture = getattr(getattr(observation, "visual_frame", None),
                "captured_at_monotonic_s", None)
        try:
            capture = float(capture)
        except (TypeError, ValueError, OverflowError):
            return []
        if not episode_id or not math.isfinite(capture):
            return []
        try:
            result = latest(episode_id=episode_id, max_age_s=.6,
                not_after_monotonic_s=capture)
        except TypeError:
            result = latest()
        if (result is None or str(getattr(result, "episode_id", episode_id)) != episode_id or
                not isinstance(getattr(result, "payload", None), list)):
            return []
        rows = []
        for raw in result.payload:
            if not isinstance(raw, dict) or not raw.get("provisional"):
                continue
            try:
                timestamp = float(raw.get("captured_at_monotonic_s",
                    raw.get("track_timestamp_s")))
                confidence = float(raw.get("confidence"))
                missed = int(raw.get("missed_observations", 0))
            except (TypeError, ValueError, OverflowError):
                continue
            if (not math.isfinite(timestamp) or not math.isfinite(confidence) or
                    timestamp > capture + .001 or capture - timestamp > .6 or
                    confidence < .45 or missed != 0 or
                    str(raw.get("episode_id", episode_id)) != episode_id or
                    (raw.get("scene_id") is not None and raw.get("scene_id") != self.scene_id)):
                continue
            rows.append(dict(raw))
        return sorted(rows, key=lambda row: float(row.get("confidence", 0.0)),
            reverse=True)[:12]

    def _entity_discovery_source_block(self, observation: HarnessObservation) -> dict[str, Any] | None:
        """Reject discovery sources contradicted by repeated fresh OCR evidence.

        Lifecycle state can lag short transitions. Two distinct OCR results from
        the same current episode and scene provide a conservative gate against
        sending title/loading/terminal screenshots to entity discovery after a
        stale active-state classification.
        """
        current_capture = getattr(observation, "captured_at_monotonic_s", None)
        frame = getattr(observation, "visual_frame", None)
        if frame is not None:
            current_capture = getattr(frame, "captured_at_monotonic_s", current_capture)
        try:
            current_capture = float(current_capture)
        except (TypeError, ValueError, OverflowError):
            return None
        if (not math.isfinite(current_capture) or
                bool(getattr(observation, "capture_timestamp_uncertain", False))):
            return None
        source_rows = getattr(self, "metrics", {}).get("lifecycle_source_recognitions", ())
        eligible = []
        for row in source_rows:
            if not isinstance(row, dict):
                continue
            if (row.get("source_episode_id") != observation.episode_id or
                    row.get("source_scene_id") != self.scene_id or
                    row.get("source_capture_timestamp_uncertain", False)):
                continue
            state = str(row.get("state", "")).casefold()
            if state not in {"active", "title", "loading", "overlay", "failure", "success"}:
                continue
            try:
                captured = float(row.get("source_capture_monotonic_s"))
            except (TypeError, ValueError):
                continue
            age = current_capture - captured
            if not math.isfinite(captured) or age < -.001 or age > 2.2:
                continue
            source_id = row.get("source_observation_id")
            if not source_id:
                continue
            eligible.append((captured, state, str(source_id), row))
        eligible.sort(key=lambda item: item[0])
        if len(eligible) < 2:
            return None
        previous, latest = eligible[-2:]
        source_id = str(getattr(observation, "observation_id", "") or "")

        # OCR can label the pre-input title frame as `title` after the start
        # key has already been dispatched. If the current image differs
        # materially from the most recent certain title source, and lifecycle
        # verification is waiting for that dispatch, let discovery inspect the
        # new screen while ordinary lifecycle verification continues.
        manager = getattr(self, "lifecycle_manager", None)
        try:
            dispatch_s = float(getattr(manager, "_last_dispatch_monotonic_s", None))
        except (TypeError, ValueError, OverflowError):
            dispatch_s = float("nan")
        dispatch_age = current_capture - dispatch_s
        if (manager is not None and getattr(manager, "_awaiting_transition", False) and
                math.isfinite(dispatch_s) and -.001 <= dispatch_age <= 3.0):
            title_sources = []
            for row in source_rows:
                if not isinstance(row, dict) or row.get("state") != "title":
                    continue
                if (row.get("source_episode_id") != observation.episode_id or
                        row.get("source_scene_id") != self.scene_id or
                        row.get("source_capture_timestamp_uncertain", True)):
                    continue
                try:
                    title_capture = float(row.get("source_capture_monotonic_s"))
                except (TypeError, ValueError, OverflowError):
                    continue
                if math.isfinite(title_capture) and title_capture <= dispatch_s:
                    title_sources.append((title_capture, row))
            current_path = (getattr(observation, "screenshot_archive_path", None) or
                            getattr(observation, "screenshot_path", None))
            current_frame = getattr(observation, "visual_frame", None)
            if title_sources and (current_path or current_frame is not None):
                title_capture, title_row = max(title_sources, key=lambda item: item[0])
                title_path = title_row.get("source_screenshot")
                try:
                    with Image.open(title_path) as title_image:
                        title_image = title_image.convert("L").resize((48, 48))
                    visual_frame = getattr(observation, "visual_frame", None)
                    if visual_frame is not None and callable(getattr(visual_frame, "rgb_image", None)):
                        current_image = visual_frame.rgb_image()
                    else:
                        if not current_path:
                            raise OSError("current source frame is unavailable")
                        with Image.open(current_path) as opened:
                            current_image = opened.convert("RGB")
                    current_image = current_image.convert("L").resize((48, 48))
                    delta = ImageChops.difference(title_image, current_image)
                    changed_fraction = sum(value > 12 for value in delta.get_flattened_data()) / 2304.0
                except (OSError, ValueError, TypeError):
                    changed_fraction = 0.0
                if changed_fraction >= .10 and current_capture > title_capture:
                    override = {"decision_observation_id": source_id,
                        "active_evidence_observation_id": title_row.get("source_observation_id"),
                        "active_evidence_frame_id": title_row.get("source_frame_id"),
                        "source_age_s": max(0.0, current_capture - title_capture),
                        "conflicting_ocr_state": latest[1],
                        "reason": "post_dispatch_visual_transition_after_title"}
                    self.metrics.setdefault("entity_discovery_lifecycle_conflict_overrides", []).append(override)
                    writer = getattr(self, "trace_writer", None)
                    if writer is not None:
                        writer.emit("capability.entity_discovery_lifecycle_override", {
                            **override, "physical_dispatch_age_s": dispatch_age,
                            "title_to_current_changed_fraction": round(changed_fraction, 4),
                        }, correlations={"observation_id": source_id,
                            "episode_id": str(observation.episode_id or "")})
                    return None
        active_evidence = []
        for event in getattr(self, "metrics", {}).get("lifecycle_evidence_chain", ()):
            if not isinstance(event, dict) or event.get("state") != "active":
                continue
            if (event.get("source_episode_id") != observation.episode_id or
                    event.get("scene_id") != self.scene_id or
                    event.get("source_timestamp_uncertain", True) or
                    event.get("source_frame_id") is None):
                continue
            try:
                event_capture = float(event.get("source_capture_monotonic_s"))
            except (TypeError, ValueError, OverflowError):
                continue
            age = current_capture - event_capture
            # Off Line's playable intervals are brief, but the retained source
            # frame and confirmed lifecycle state can remain trustworthy for a
            # few decision seconds. Keep this bounded so a later title frame
            # does not inherit old active evidence.
            if not math.isfinite(event_capture) or age < -.001 or age > 3.0:
                continue
            evidence = " ".join(str(item) for item in event.get("evidence", ())).casefold()
            if (event.get("positive_gameplay_evidence") or
                    any(term in evidence for term in (
                        "numeric_indicator", "player_movement", "gameplay_activity",
                        "active_gameplay", "input_response"))):
                active_evidence.append((event_capture, event))
        if active_evidence:
            active_evidence.sort(key=lambda row: row[0])
            captured, event = active_evidence[-1]
            self.metrics.setdefault("entity_discovery_lifecycle_conflict_overrides", []).append({
                "decision_observation_id": source_id,
                "active_evidence_observation_id": event.get("observation_id"),
                "active_evidence_frame_id": event.get("source_frame_id"),
                "source_age_s": max(0.0, current_capture - captured),
                "conflicting_ocr_state": latest[1],
                "reason": "fresh_recent_active_gameplay_evidence",
            })
            writer = getattr(self, "trace_writer", None)
            if writer is not None:
                writer.emit("capability.entity_discovery_lifecycle_override", {
                    "decision_observation_id": source_id,
                    "active_evidence_observation_id": event.get("observation_id"),
                    "active_evidence_frame_id": event.get("source_frame_id"),
                    "active_evidence_age_s": max(0.0, current_capture - captured),
                    "conflicting_ocr_state": latest[1],
                    "reason": "fresh_same_episode_scene_source_grounded_active_evidence",
                }, correlations={"observation_id": source_id,
                    "episode_id": str(observation.episode_id or "")})
            return None
        if (previous[2] == latest[2] or previous[1] != latest[1] or
                latest[1] == "active" or latest[0] - previous[0] > 1.6):
            return None
        return {"reason": "repeated_fresh_source_lifecycle_evidence",
            "source_lifecycle_state": latest[1],
            "source_observation_ids": [previous[2], latest[2]],
            "source_capture_timestamps_monotonic_s": [previous[0], latest[0]],
            "source_age_s": max(0.0, current_capture - latest[0]),
            "decision_observation_id": observation.observation_id,
            "episode_id": observation.episode_id,
            "scene_id": self.scene_id}

    def _select_v81c_request_type(self, observation: HarnessObservation, *,
                                  refresh_only: bool = False) -> str | None:
        """Select requests by expected gameplay value while bounding diagnostics."""
        now = time.monotonic()
        request_outcomes = self.metrics.get("strategic_request_outcomes", {})
        low_yield_outcomes = {"empty_or_rejected", "no_actionable_finding",
            "invalid_or_missing_objective", "response_parse_failed", "failed", "timed_out"}

        def low_yield_streak(request_type: str) -> int:
            streak = 0
            for row in reversed(list(request_outcomes.get(request_type, ())) [-8:]):
                if row.get("outcome") not in low_yield_outcomes:
                    break
                streak += 1
            return streak

        mandatory = self._select_mandatory_capability_request(observation)
        state = self.lifecycle_manager.recovery_context_state
        urgent_lifecycle = (mandatory == "lifecycle_recovery" and (
            state in {"title", "loading", "failure", "success", "recovery"} or
            self.lifecycle_manager.recovery_program_running or
            self.lifecycle_manager._pending_action is not None or
            self.lifecycle_manager._awaiting_transition))
        objective_due = (((self.response_mode == "v8.1c-coaching" or
                self.objective_reward_mode != "disabled") and
                not self.strategic_state.get("objective_model") or
                self._objective_refresh_pending) and
                self._objective_init_attempts < 5 and
                now - self._objective_init_last_request_s >=
                    (min(90.0, 30.0 * (2 ** low_yield_streak("objective_understanding")))
                     if self._objective_init_attempts else 0.0))
        objective_due = (objective_due and (self._objective_init_attempts == 0 or
                self._strategic_requests_since_coaching < 2))

        indicator_due = False
        if self.objective_reward_mode != "disabled" and self.strategic_state.get("objective_model"):
            engine = self.objective_reward_engine
            healthy = any(int(row.get("valid_count", 0)) > 0 or
                          row.get("last_successful_at") is not None
                          for row in engine.extraction_health.values())
            due = not engine.indicators or not healthy or bool(engine.rediscovery_diagnostics())
            retry_delay = (min(90.0, 30.0 * (2 ** low_yield_streak("indicator_discovery")))
                if self._reward_discovery_attempts else 0.0)
            indicator_due = (due and self._reward_discovery_attempts < 5 and
                now - self._reward_discovery_last_request_s >= retry_delay)
            indicator_due = (indicator_due and (self._reward_discovery_attempts == 0 or
                    self._strategic_requests_since_coaching < 2))

        kinds = {str(event.get("kind")) for event in self._v7_trigger_events}
        strategy_kinds = {"objective_completed", "strategy_failure", "strategy_regression",
            "controller_failure", "opportunity_discovered", "threat_change", "resource_change",
            "visible_progress", "periodic_review", "stagnation", "objective_initialized", "objective_progress",
            "objective_regression"}
        strategy_events = kinds & strategy_kinds
        urgent_strategy_event = bool(strategy_events & {
            "objective_completed", "strategy_failure", "strategy_regression",
            "controller_failure", "objective_regression", "threat_change"})
        strategy_due = self._strategy_version > 0 and (
            self._strategy_last_outcome in {"failed", "regressing", "stagnant", "completed"} or
            bool(strategy_events))
        if (strategy_due and now < self._strategy_reassessment_cooldown_until_s and
                not urgent_strategy_event):
            strategy_due = False
        mechanics_due = self.capabilities.mechanics_experiments and bool(kinds & {
            "action_loop", "stagnation", "mechanic_candidate", "action_rejection",
            "action_effect_uncertain", "objective_unexplained_change", "entity_discovered"})
        entity_missing_roles = self._missing_entity_discovery_roles()
        provisional_entity_tracks = self._fresh_provisional_entity_tracks(observation)
        provisional_discovery_due = (len(provisional_entity_tracks) >= 2 and
            bool(entity_missing_roles) and self.lifecycle_manager.state in {"unknown", "uncertain"})
        has_fresh_visual_source = (observation is not None and
            (getattr(observation, "visual_frame", None) is not None or
             bool(getattr(observation, "screenshot_path", None))))
        entity_source_block = (self._entity_discovery_source_block(observation)
            if observation is not None else None)
        entity_lifecycle_override = any(
            isinstance(row, dict) and
            row.get("decision_observation_id") == getattr(observation, "observation_id", None) and
            row.get("reason") in {"fresh_recent_active_gameplay_evidence",
                "post_dispatch_visual_transition_after_title"}
            for row in self.metrics.get("entity_discovery_lifecycle_conflict_overrides", ()))
        if entity_source_block is not None:
            skips = self.metrics.setdefault("entity_discovery_source_skips", [])
            source_pair = tuple(entity_source_block["source_observation_ids"])
            if not skips or tuple(skips[-1].get("source_observation_ids", ())) != source_pair:
                skips.append(entity_source_block)
                self.metrics["entity_discovery_source_skips"] = skips[-64:]
                writer = getattr(self, "trace_writer", None)
                if writer is not None:
                    writer.emit("capability.entity_discovery_skipped", entity_source_block,
                        elapsed_s=getattr(observation, "t", None),
                        correlations={"observation_id": str(observation.observation_id or ""),
                            "episode_id": str(observation.episode_id or "")})
        player_definition_due = (self.capabilities.entity_discovery and
            has_fresh_visual_source and "player" in entity_missing_roles and
            entity_source_block is None)
        # A missing player definition blocks reliable relative navigation.
        # Once active gameplay is established, give discovery an early retry
        # opportunity even when tracking is disabled for this isolated stage. If
        # a prior request used an uninformative frame or returned an ambiguous
        # player, retry promptly with the current screenshot. Keep a bounded
        # backoff so repeated unproductive requests cannot monopolize the VLM.
        entity_retry_delay = (min(15.0, 1.0 * (2 ** low_yield_streak("entity_discovery")))
            if player_definition_due else
            min(45.0, 8.0 * (2 ** low_yield_streak("entity_discovery"))))
        periodic_entity_inventory_due = bool(self.visual_entity_descriptions) and (
            now - self._entity_discovery_last_request_s >= 30.0)
        entity_due = (self.capabilities.entity_discovery and
            (self.lifecycle_manager.state == "active" or entity_lifecycle_override or
             provisional_discovery_due) and
            entity_source_block is None and
            self._entity_discovery_attempts < 8 and
            now - self._entity_discovery_last_request_s >= entity_retry_delay and
            (player_definition_due or not self.visual_entity_descriptions or self._visual_entity_refinement_due() or
             periodic_entity_inventory_due))
        rejection_due = mandatory == "rejection_investigation"
        if rejection_due and "action_rejection" in kinds:
            mechanics_due = False
        lifecycle_due = mandatory == "lifecycle_recovery"
        controller_due = False
        behavior_priority = 5.8
        remaining_s = getattr(observation, "remaining_s", None)
        if (self.capabilities.reusable_behaviors and self._active_generated_runtime is None and
                self._lifecycle_macro_proposal is None):
            effects = self.temporal_memory.summary(limit=5).get("effects", [])
            signatures = [json.dumps(item.get("actions", []), sort_keys=True) for item in effects]
            repeated_interaction = len(effects) >= 3 and bool(signatures) and len(set(signatures)) <= 2
            current_entities = self._current_entity_evidence()
            opportunity_roles = {str(row.get("semantic_role", "")).casefold()
                for row in current_entities if isinstance(row, dict)}
            recognized_opportunity = bool(opportunity_roles & {
                "target", "resource", "objective", "interactable", "threat", "enemy", "hazard"})
            spatial = getattr(self, "spatial_world_model", None)
            navigation_opportunity = bool(getattr(spatial, "_latest_snapshot", None) and
                any(row.semantic_role in {"objective", "resource", "target"}
                    for row in spatial._latest_snapshot.entities.values()))
            active = self._active_reusable_behavior
            productive_active = bool(active and self._active_behavior_progress.get("positive_rewards", 0) >
                self._active_behavior_progress.get("negative_rewards", 0))
            controller_due = bool((repeated_interaction or recognized_opportunity or navigation_opportunity)
                and (remaining_s is None or float(remaining_s) >= 8.0)
                and not productive_active)
            if controller_due:
                threat_present = bool(opportunity_roles & {"threat", "enemy", "hazard"})
                # Relevant current opportunities receive a timely strategic slot;
                # urgency rises when a threat exists or no productive behavior
                # currently owns the opportunity.
                behavior_priority = 5.8 + (1.1 if threat_present else 0.0) + (
                    .3 if not active else 0.0) + (.4 if not productive_active else 0.0)

        elapsed_s = float(getattr(observation, "t", 0.0) or 0.0)
        if objective_due:
            candidates_due_objective = True
        else:
            candidates_due_objective = False
        last_intervention = self._last_successful_strategic_intervention_s
        intervention_gap = (now - last_intervention if last_intervention is not None
                            else min(elapsed_s, 120.0))
        progress_rows = [item for item in list(self.objective_reward_engine.events)[-8:]
            if item.classification in {"beneficial", "detrimental"}]
        recent_progress = sum(1 if item.classification == "beneficial" else -1
                              for item in progress_rows)
        unresolved_mechanics = sum(1 for item in self.mechanics_memory.hypotheses.values()
            if item.confirmations <= item.contradictions)

        candidates: list[tuple[float, str, str]] = []
        recent_outcomes = request_outcomes
        requests = (
            (candidates_due_objective, "objective_understanding", 9.0, "retry objective initialization after prior validation or inference failure"),
            (indicator_due, "indicator_discovery",
                20.0 if self._reward_discovery_attempts == 0 else 8.0,
                "discover objective progress indicators before optional entity refinement"
                    if self._reward_discovery_attempts == 0 else
                    "retry indicator discovery using current screenshot and extraction health"),
            (strategy_due, "strategy_reassessment", 6.0, "strategy outcome needs reassessment"),
            (mechanics_due, "mechanics_discovery", 6.5 + min(1.0, unresolved_mechanics * .2), "unresolved mechanics affect action choice"),
            (rejection_due, "rejection_investigation", 5.5, "fresh rejection evidence needs attribution"),
            (lifecycle_due, "lifecycle_recovery", 5.0, "bounded lifecycle inspection while CPU continues"),
            (controller_due, "controller_development", behavior_priority,
                "current target, threat, destination, resource or verified repeatable interaction supports reusable behavior development"),
            (entity_due, "entity_discovery",
                21.5 if player_definition_due or provisional_discovery_due else 7.5,
                "provisional tracks need semantic enrichment" if provisional_discovery_due and
                    not player_definition_due else
                    "missing player definition" if player_definition_due else
                    "missing or unreliable actionable entities"),
            (not strategy_due and self._strategy_version > 0 and intervention_gap >= 45.0 and
                now >= self._strategy_reassessment_cooldown_until_s,
                "strategy_reassessment", min(6.0, 3.5 + intervention_gap / 45.0 +
                    (1.0 if recent_progress < 0 else 0.0)),
                "time since last successful strategic intervention"),
            (True, "minimal_coaching", 4.2 + (0.8 if recent_progress < 0 else 0.0),
                "routine immediate gameplay decision support"),
        )
        eligible_types = {request_type for enabled, request_type, _, _ in requests if enabled}
        for request_type in tuple(self._strategic_request_eligible_since):
            if request_type not in eligible_types:
                self._strategic_request_eligible_since.pop(request_type, None)
        for enabled, request_type, priority, reason in requests:
            if not enabled:
                continue
            eligible_since = self._strategic_request_eligible_since.setdefault(request_type, now)
            history = list(recent_outcomes.get(request_type, ()))
            low_yield = low_yield_streak(request_type)
            # Aging belongs to eligible wait time, not historical request
            # volume. This gives neglected discoveries a bounded path to the
            # top without rewarding a request type merely for having run often.
            wait_bonus = min(8.0, max(0.0, now - eligible_since) * .20)
            # Do not suppress a required player-discovery retry merely because
            # earlier source frames did not contain an identifiable player.
            # Validation remains strict; the next request must use fresh
            # visual evidence.
            low_yield_penalty = (0.0 if request_type == "entity_discovery" and
                player_definition_due else min(4.5, low_yield * 1.5))
            score = priority + wait_bonus - low_yield_penalty
            if remaining_s is not None and float(remaining_s) < 30.0 and request_type in {
                    "objective_understanding", "indicator_discovery", "entity_discovery"}:
                score -= 1.0
            if request_type == "strategy_reassessment" and recent_progress > 1:
                score -= min(1.5, recent_progress * .25)
            candidates.append((score, request_type, reason))
        # Update eligibility aging on every observation, including while a
        # different request occupies the single inference slot. The caller may
        # refresh without selecting or scheduling a request.
        if refresh_only:
            return None
        if urgent_lifecycle and self.response_mode == "v8.1c-coaching":
            self._last_capability_route_reason = "confirmed_lifecycle_intervention_or_verification"
            return "lifecycle_recovery"
        if objective_due:
            self._last_capability_route_reason = (
                "initialize_objective_from_public_instructions_and_first_observation_before_optional_reasoning")
            return "objective_understanding"
        if urgent_lifecycle:
            self._last_capability_route_reason = "confirmed_lifecycle_intervention_or_verification"
            return "lifecycle_recovery"
        # Preserve accumulated age for eligible requests waiting behind the
        # reserved coaching turn; scheduling coaching only resets its own entry.
        initial_indicator_discovery_due = bool(indicator_due and
            not self.objective_reward_engine.indicators)
        if (self._strategic_requests_since_coaching >= 2 and
                not (entity_due and player_definition_due) and
                not initial_indicator_discovery_due):
            self._last_capability_route_reason = "reserved_routine_coaching_slot_after_diagnostics"
            self._pending_request_route_score = next((candidate[0]
                for candidate in candidates if candidate[1] == "minimal_coaching"), 4.2)
            return "minimal_coaching"
        if candidates:
            selected_score, selected, reason = max(candidates, key=lambda item: item[0])
            self._last_capability_route_reason = reason
            self._pending_request_route_score = selected_score
            return selected
        self._last_capability_route_reason = "ordinary_gameplay_coaching"
        return "minimal_coaching"

    def _emit_indicator_discovery_eligibility(self, observation: HarnessObservation,
                                              selected_request_type: str | None) -> None:
        """Record why discovery was selected or blocked, without exposing evaluator state."""
        if self.objective_reward_mode == "disabled":
            return
        now = time.monotonic()
        engine = self.objective_reward_engine
        has_objective = bool(self.strategic_state.get("objective_model"))
        healthy = any(int(row.get("valid_count", 0)) > 0 or
            row.get("last_successful_at") is not None
            for row in engine.extraction_health.values())
        discovery_needed = not engine.indicators or not healthy or bool(engine.rediscovery_diagnostics())
        attempts_limit = 5
        retry_delay = (min(90.0, 30.0 * (2 ** self._reward_discovery_attempts))
            if self._reward_discovery_attempts else 0.0)
        cooldown_ready = now - self._reward_discovery_last_request_s >= retry_delay
        blockers = []
        if not has_objective:
            blockers.append("objective_model_unavailable")
        elif not discovery_needed:
            blockers.append("registered_indicators_healthy")
        elif self._reward_discovery_attempts >= attempts_limit:
            blockers.append("discovery_attempt_limit_reached")
        elif not cooldown_ready:
            blockers.append("discovery_retry_cooldown")
        elif self._reward_discovery_attempts > 0 and self._strategic_requests_since_coaching >= 2:
            blockers.append("strategic_request_priority_limit")
        elif selected_request_type != "indicator_discovery":
            blockers.append("another_strategic_request_selected")
        status = {
            "stage": "discovery_eligibility",
            "observation_id": observation.observation_id,
            "objective_model_available": has_objective,
            "registered_indicator_count": len(engine.indicators),
            "healthy_indicator_count": sum(int(row.get("valid_count", 0)) > 0 or
                row.get("last_successful_at") is not None
                for row in engine.extraction_health.values()),
            "discovery_needed": discovery_needed,
            "attempts": self._reward_discovery_attempts,
            "attempt_limit": attempts_limit,
            "retry_cooldown_ready": cooldown_ready,
            "selected_request_type": selected_request_type,
            "eligible_and_selected": not blockers,
            "stop_reasons": blockers,
        }
        signature = json.dumps({key: value for key, value in status.items()
            if key != "observation_id"}, sort_keys=True, default=str)
        if signature == getattr(self, "_last_indicator_discovery_eligibility_signature", None):
            return
        self._last_indicator_discovery_eligibility_signature = signature
        self.metrics.setdefault("indicator_discovery_eligibility", []).append(status)
        writer = getattr(self, "trace_writer", None)
        if writer is not None:
            writer.emit("reward.indicator_discovery_eligibility", status,
                elapsed_s=observation.t,
                correlations={"observation_id": observation.observation_id})

    def _refresh_strategic_request_eligibility(self,
            observation: HarnessObservation) -> None:
        """Age eligible V8.1c requests while the single inference slot is busy."""
        if (self._task is None or self._task.done() or
                self.response_mode not in V81_MINIMAL_MODES or
                not self.capabilities.slow_llm):
            return
        self._select_v81c_request_type(observation, refresh_only=True)

    def _reset_indicator_discovery_budget(self, reason: str) -> None:
        attempts = self._reward_discovery_attempts
        if attempts:
            self.metrics.setdefault("indicator_discovery_budget_resets", []).append({
                "reason": reason, "previous_attempts": attempts,
                "scene_id": self.scene_id,
            })
            self.metrics["indicator_discovery_budget_resets"] = (
                self.metrics["indicator_discovery_budget_resets"][-32:])
        self._reward_discovery_attempts = 0
        self._reward_discovery_last_request_s = 0.0

    def _minimal_context(self, observation: HarnessObservation, request_type: str,
                         candidates: tuple[dict[str, Any], ...]) -> tuple[ContextEntry, ...]:
        entries: list[ContextEntry] = []
        if request_type == "objective_understanding":
            visual_frame = getattr(observation, "visual_frame", None)
            has_visual_source = bool(visual_frame is not None or
                getattr(observation, "screenshot_path", None) or
                getattr(observation, "screenshot_archive_path", None))
            entries.append(ContextEntry(type="text", role="user",
                field="current_observation_provenance",
                text="Current objective-understanding observation: " + json.dumps({
                    "episode_id": observation.episode_id,
                    "observation_id": observation.observation_id,
                    "frame_id": getattr(visual_frame, "frame_id", None) or
                        observation.frame_number,
                    "capture_timestamp_monotonic_s": (
                        getattr(visual_frame, "captured_at_monotonic_s", None) or
                        observation.captured_at_monotonic_s),
                    "capture_timestamp_uncertain": bool(
                        observation.capture_timestamp_uncertain),
                    "current_screenshot_attached": has_visual_source,
                }, ensure_ascii=False, separators=(",", ":"))))
        brief = str(getattr(self.explorer, "public_brief", "") or "")
        if request_type == "objective_understanding" and self.fast_objective_initialization:
            paragraphs = [part.strip() for part in re.split(r"\n\s*\n", brief) if part.strip()]
            brief = "\n\n".join(dict.fromkeys(paragraphs))
        if brief:
            entries.append(ContextEntry(type="text", role="user", field="public_game_instructions",
                                        text="Public game instructions and objective:\n" +
                                            brief[:3000 if request_type == "objective_understanding" and
                                                self.fast_objective_initialization else 6000]))
        controls = getattr(getattr(self._game, "player", None), "controls", None)
        control_text = {"allowed_keys": list(getattr(controls, "allowed_keys", ()) or ()),
                        "lifecycle_keys": list(getattr(controls, "lifecycle_keys", ()) or ()),
                        "allow_mouse": bool(getattr(controls, "allow_clicks", True)),
                        "viewport": [getattr(self._game, "width", 1280), getattr(self._game, "height", 720)]}
        if request_type != "objective_understanding" or not self.fast_objective_initialization:
            entries.append(ContextEntry(type="text", role="user", field="allowed_controls",
                                        text="Allowed game controls: " + json.dumps(control_text, separators=(",", ":"))))
        if request_type == "objective_understanding":
            if self.fast_objective_initialization:
                # The screenshot is attached by VLMHarness. This first request
                # establishes only the primary and current objective; follow-up
                # requests handle actions, mechanics and progress indicators.
                return tuple(entries)
            entries.append(ContextEntry(type="text", role="user", field="cpu_candidates",
                text="Current CPU candidate IDs and actions: " + json.dumps(
                    candidates, ensure_ascii=False, separators=(",", ":"))))
            current_model = self.strategic_state.get("objective_model") or {}
            if current_model:
                entries.append(ContextEntry(type="text", role="user",
                    field="previous_objective_model",
                    text="Previously validated objective model: " + json.dumps(
                        current_model, ensure_ascii=False, separators=(",", ":"))))
            if self.metrics.get("objective_validation_errors"):
                entries.append(ContextEntry(type="text", role="user", field="objective_retry_feedback",
                    text="Objective initialization retry feedback: " + json.dumps({
                        "previous_validation_failures": list(
                            self.metrics.get("objective_validation_errors", ())[-3:]),
                        "retry_instruction": "Correct every listed validation error. Screenshot claims must cite the current observation ID; public instruction claims cite public_instruction."},
                        ensure_ascii=False, separators=(",", ":"))))
            # Initial objective discovery needs only provenance, public rules and
            # the screenshot attached by VLMHarness. Candidate preferences,
            # indicators and mechanics are handled by later focused requests.
            return tuple(entries)
        history = self.temporal_memory.historical_context(Path(observation.screenshot_path),
            current_archive_path=observation.screenshot_archive_path,
            max_images=2 if self.capabilities.spatial_world_model else 1, max_effects=0)
        previous_image = next((entry for entry in reversed(history)
                               if entry.type == "image" and entry.image_path != observation.screenshot_path), None)
        previous_is_relevant = previous_image is not None
        if previous_image is not None and self.response_mode == "v8.1d-coaching":
            current_hash = self.temporal_memory._fingerprint(Path(observation.screenshot_path))
            previous_hash = self.temporal_memory._fingerprint(Path(previous_image.image_path))
            pixel_distance = 0.0
            try:
                with Image.open(previous_image.image_path) as older, Image.open(observation.screenshot_path) as newer:
                    older_small = older.convert("L").resize((16, 16))
                    newer_small = newer.convert("L").resize((16, 16))
                    pixel_distance = sum(ImageStat.Stat(ImageChops.difference(
                        older_small, newer_small)).mean) / 255.0
            except (OSError, ValueError) as exc:
                logger.warning("Could not compare prior/current coaching frames; omitting temporal cue: %s",
                               exc, exc_info=True)
            previous_is_relevant = (
                self.temporal_memory.hash_distance(current_hash, previous_hash) >= 0.08 or
                pixel_distance >= 0.05 or
                any(effect.scene_changed for effect in list(self.temporal_memory._effects)[-2:]))
        if previous_is_relevant and previous_image is not None:
            entries.append(ContextEntry(type="text", role="user", field="previous_frame_label",
                                        text="Immediately preceding distinct screenshot:"))
            entries.append(previous_image)
            if self.capabilities.spatial_world_model and observation.screenshot_path:
                try:
                    with Image.open(previous_image.image_path) as older, Image.open(observation.screenshot_path) as newer:
                        older = older.convert("RGB").resize((160, 120), Image.Resampling.BILINEAR)
                        newer = newer.convert("RGB").resize((160, 120), Image.Resampling.BILINEAR)
                        difference = ImageChops.difference(older, newer)
                        difference = Image.eval(difference.convert("L"), lambda value: min(255, value * 4))
                    episode_key = hashlib.sha256(str(observation.episode_id or "episode").encode()).hexdigest()[:12]
                    difference_dir = Path(tempfile.gettempdir()) / "gca-spatial-context" / episode_key
                    difference_dir.mkdir(parents=True, exist_ok=True)
                    difference_path = difference_dir / (hashlib.sha256(
                        str(observation.observation_id).encode()).hexdigest()[:20] + ".png")
                    difference.save(difference_path)
                    entries.append(ContextEntry(type="text", role="user",
                        field="visual_difference_provenance",
                        text="Difference image: 4x amplified pixel change between the previous distinct and current agent screenshots."))
                    entries.append(ContextEntry(type="image", role="user",
                        field="visual_difference", image_path=str(difference_path)))
                    old_differences = sorted(difference_dir.glob("*.png"), key=lambda path: path.stat().st_mtime)
                    for stale in old_differences[:-8]:
                        stale.unlink(missing_ok=True)
                except (OSError, ValueError) as exc:
                    logger.warning("Could not build strategic visual-difference image; omitting it: %s",
                                   exc, exc_info=True)
        effects = self.temporal_memory.summary(limit=20).get("effects", [])
        action_rows = [{"actions": effect.get("actions", []),
            "observed_effect": effect.get("assessment"), "visual_change": effect.get("visual_change"),
            "execution_status": effect.get("program_status"),
            "execution_feedback": effect.get("program_reason"),
            "observation_id": effect.get("observation_id")} for effect in effects[-5:]]
        if self.response_mode == "v8.1d-coaching":
            grouped: dict[str, dict[str, Any]] = {}
            for row in action_rows:
                identity = json.dumps(row["actions"], sort_keys=True, ensure_ascii=False,
                                      separators=(",", ":"))
                item = grouped.setdefault(identity, {"actions": row["actions"], "count": 0,
                    "observed_effects": [], "execution_feedback": []})
                item["count"] += 1
                item["observed_effects"].append(row["observed_effect"])
                if row["execution_feedback"]:
                    item["execution_feedback"].append(row["execution_feedback"])
            action_rows = list(grouped.values())
        entries.append(ContextEntry(type="text", role="user", field="recent_actions",
            text="Last executed actions and observed effects: " + json.dumps(action_rows, ensure_ascii=False, separators=(",", ":"))))
        if self.response_mode == "v8.1d-coaching":
            entries.append(ContextEntry(type="text", role="user", field="macro_command_reference",
                text="Macro commands and runtime bounds: " + macro_command_reference(
                    self._macro_runtime_constraints(), compact=True)))
        entries.append(ContextEntry(type="text", role="user", field="cpu_candidates",
            text="Current CPU candidate IDs and actions: " + json.dumps(candidates, ensure_ascii=False, separators=(",", ":"))))
        current_model = self.strategic_state.get("objective_model") or {}
        provisional = self.strategic_state.get("provisional_objective") or {}
        if provisional:
            entries.append(ContextEntry(type="text", role="user", field="provisional_objective",
                text="Provisional gameplay objective from public instructions: " +
                    json.dumps(provisional, ensure_ascii=False, separators=(",", ":"))))
        active_strategy = self._applicable_active_strategy(self.scene_id)
        persistent_guidance = self._stored_tactical_guidance(self.scene_id)
        if active_strategy or persistent_guidance:
            entries.append(ContextEntry(type="text", role="user", field="active_strategic_state",
                text="Current applicable strategy and fresh action guidance: " + json.dumps({
                    "strategy": active_strategy,
                    "tactical_guidance": ({
                        "immediate_objective": persistent_guidance.immediate_objective,
                        "preferred_actions": list(persistent_guidance.preferred_actions),
                        "ineffective_actions": list(persistent_guidance.ineffective_actions),
                        "rationale": persistent_guidance.rationale}
                        if persistent_guidance else None)},
                    ensure_ascii=False, separators=(",", ":"))))
        sequence_context = (self.explorer._context_key(self.explorer.assessor.last_features)
                            if self.explorer.assessor.last_features is not None else "initial")
        objective_id = str(current_model.get("current_id") or "primary")
        sequence_summary = self.action_sequence_memory.summary(
            context_key=sequence_context, objective_id=objective_id,
            scene_id=self.scene_id)
        behavior_context = {"active_behavior": self._active_reusable_behavior,
            "recent_effectiveness": self._active_behavior_progress,
            "available_types": ["follow_target", "avoid_threat", "intercept_target",
                "maintain_position", "repeat_interaction", "follow_path"],
            "fresh_entities": self._current_entity_evidence()[:8],
            "survival": (asdict(self.explorer.last_survival_signal)
                if self.explorer.last_survival_signal is not None else None)}
        entries.append(ContextEntry(type="text", role="user", field="execution_behaviors",
            text="Sustained execution and reactive behavior state: " +
                json.dumps(behavior_context, ensure_ascii=False, default=str, separators=(",", ":"))))
        mechanics_summary = [{"hypothesis_id": item.hypothesis_id,
            "context": item.context, "actions": list(item.action_sequence),
            "expected_outcome": item.expected_outcome, "confidence": item.confidence,
            "confirmations": item.confirmations, "contradictions": item.contradictions}
            for item in self.mechanics_memory.prioritize(context=self.scene_id)[:4]
            if item.confirmations > item.contradictions]
        if sequence_summary["successful_sequences"] or sequence_summary["ineffective_sequences"] or mechanics_summary:
            entries.append(ContextEntry(type="text", role="user", field="learned_gameplay_knowledge",
                text="Relevant episode learning: " + json.dumps({
                    "objective_id": objective_id,
                    "confirmed_mechanics": mechanics_summary,
                    "action_sequences": sequence_summary,
                    "effective_actions": [row["actions"][0] for row in sequence_summary["successful_sequences"]
                        if row.get("actions")],
                    "ineffective_actions": [row["actions"][0] for row in sequence_summary["ineffective_sequences"]
                        if row.get("actions")]}, ensure_ascii=False, separators=(",", ":"))))
        if self._last_minimal_coaching:
            entries.append(ContextEntry(type="text", role="user", field="previous_coaching",
                text="Previous accepted coaching recommendation: " + json.dumps(self._last_minimal_coaching, ensure_ascii=False, separators=(",", ":"))))
        spatial_result = getattr(self, "_spatial_latest_result", None)
        if self.capabilities.spatial_world_model:
            spatial_context = {"status": "unavailable"}
            if (spatial_result is not None and
                    spatial_result.snapshot.episode_id == observation.episode_id and
                    spatial_result.snapshot.scene_id == self.scene_id and
                    -.001 <= (observation.captured_at_monotonic_s or observation.t) -
                        spatial_result.snapshot.timestamp_s <= .6):
                spatial_context = dict(spatial_result.context)
            spatial_context["physical_inputs_between_observations"] = self._spatial_input_history[-12:]
            def json_safe_context(value: Any) -> Any:
                if isinstance(value, dict):
                    return {str(key): json_safe_context(item) for key, item in value.items()}
                if isinstance(value, (list, tuple)):
                    return [json_safe_context(item) for item in value]
                if isinstance(value, float) and not math.isfinite(value):
                    return None
                return value
            entries.append(ContextEntry(type="text", role="user", field="spatial_world_model",
                text="Screenshot-derived world model with source provenance: " +
                    json.dumps(json_safe_context(spatial_context), ensure_ascii=False,
                        default=str, separators=(",", ":"))))
        if request_type == "indicator_discovery":
            retry_evidence = {
                "previous_validation_failures": list(
                    self.metrics.get("indicator_validation_errors", ())[-3:]),
                "extraction_health": self.objective_reward_engine.rediscovery_diagnostics(),
            }
            entries.append(ContextEntry(type="text", role="user", field="objective_indicator_context",
                text="Accepted structured objective and discovered indicators: " + json.dumps({
                    "objective_model": self.strategic_state.get("objective_model"),
                    "indicators": [asdict(item) for item in self.objective_reward_engine.indicators.values()],
                    **retry_evidence,
                    "retry_instruction": "Correct prior schema/evidence errors; do not repeat an invalid indicator definition."},
                    ensure_ascii=False, separators=(",", ":"))))
        if request_type == "entity_discovery":
            evidence = self._current_entity_evidence()
            provisional_tracks = self._fresh_provisional_entity_tracks(observation)
            entity_health = [{"entity_type": item.entity_type,
                "active_tracks": sum(row.get("entity_type") == item.entity_type for row in evidence),
                "registered": True}
                for item in getattr(self, "visual_entity_descriptions", ())]
            entity_validation_failures = [row for row in
                self.metrics.get("visual_entity_validation_errors", ())[-6:]]
            missing_roles = self._missing_entity_discovery_roles()
            entries.append(ContextEntry(type="text", role="user", field="visual_entity_context",
                text="Previously validated entity descriptions and recognition health: " + json.dumps({
                    "descriptions": [asdict(item) for item in getattr(self, "visual_entity_descriptions", ())],
                    "cpu_discovered_tracks_for_semantic_enrichment": [{key: row.get(key) for key in (
                        "track_id", "bbox", "centroid", "mean_rgb", "area", "confidence",
                        "captured_at_monotonic_s", "source_observation_id", "scene_id")
                        if row.get(key) is not None} for row in provisional_tracks],
                    "missing_required_roles": missing_roles,
                    "recognition_health": entity_health,
                    "current_source_observation_id": observation.observation_id,
                    "current_scene_id": self.scene_id,
                    "source_lifecycle_state": self.lifecycle_manager.state,
                    "source_pointer": (getattr(observation, "held_state", None) or {}).get("pointer"),
                    "viewport_size": [getattr(self._game, "width", None),
                        getattr(self._game, "height", None)],
                    "allowed_lifecycle_states": ["unknown", "uncertain", "title", "overlay",
                        "loading", "active", "failure", "success", "recovery",
                        "recovery_exhausted"],
                    "previous_validation_failures": entity_validation_failures,
                    "source_identity_rule": (
                        "Every new visual entity must cite current_source_observation_id exactly. "
                        "Do not cite image aliases, prior observations, or a historical frame. "
                        "Describe only entities visible in the current screenshot."),
                    "applicability_rule": (
                        "If scene_ids are supplied, use current_scene_id exactly. "
                        "lifecycle_states must use one of allowed_lifecycle_states; use title, not menu. "
                        "Correct all previous_validation_failures."),
                    "required_roles_rule": (
                        "The required roles are player and at least one actionable role "
                        "(target, resource, threat, interactable, or objective). Discover or enrich "
                        "entities from this current screenshot and the listed CPU track boxes; preserve existing "
                        "validated definitions. The source_pointer is the known cursor position: "
                        "do not use its cursor/hover-highlight region as the player; the player must "
                        "be a distinct visible entity elsewhere in the screenshot. Reuse a listed stable "
                        "CPU track ID as entity_id when its box matches; cite current_source_observation_id "
                        "for claims grounded in the current screenshot."),
                    "refinement_reason": "missing or unreliable relevant tracks"},
                    ensure_ascii=False, separators=(",", ":"))))
        if request_type == "minimal_coaching" and self.objective_reward_mode == "coach":
            recent = [asdict(item) for item in list(self.objective_reward_engine.events)[-6:]]
            attributed = [item for item in recent if item.get("attributed_execution_ids")
                          and item.get("attribution_confidence", 0) >=
                          self.objective_reward_engine.min_attribution_confidence]
            beneficial = [item for item in attributed if item["classification"] == "beneficial"][-3:]
            detrimental = [item for item in attributed if item["classification"] == "detrimental"][-3:]
            passive = [item for item in recent if not item.get("attributed_execution_ids")]
            ambiguous = [item for item in recent if item.get("attributed_execution_ids")
                         and item.get("attribution_confidence", 0) <
                         self.objective_reward_engine.min_attribution_confidence]
            progress = "increasing" if beneficial and len(beneficial) > len(detrimental) else (
                "regressing" if detrimental and len(detrimental) > len(beneficial) else "uncertain")
            entries.append(ContextEntry(type="text", role="user", field="objective_reward_context",
                text="Recent objective progress evidence (unattributed outcomes are not action claims): " +
                    json.dumps({"objective": self.strategic_state.get("scene_state", {}).get("sub_objective") or
                                (self._last_minimal_coaching or {}).get("goal"),
                        "progress": progress, "events": recent,
                        "successful_actions": beneficial, "ineffective_actions": detrimental,
                        "passive_or_unattributed_progress": passive[-3:],
                        "ambiguous_attribution": ambiguous[-3:],
                        "uncertainties": [item for item in recent if item["classification"] == "uncertain"][-3:]},
                        ensure_ascii=False, default=str, separators=(",", ":"))))
        if self.response_mode == "v8.1f-coaching":
            features = self.explorer.assessor.last_features
            tactical_context = (self.explorer._context_key(features) if features is not None else None)
            entries.append(ContextEntry(type="text", role="user", field="tactical_memory",
                text="Episode tactical memory: " + json.dumps(
                    self.tactical_memory.summary(scene_id=self.scene_id,
                                                 context_key=tactical_context),
                    ensure_ascii=False, separators=(",", ":"))))
        additional: dict[str, Any] = {}
        if request_type == "lifecycle_recovery":
            additional = {"lifecycle_state": self.lifecycle_manager.state,
                "recent_recovery_actions": action_rows[-3:],
                "recovery_evidence": self.lifecycle_manager._text[:300]}
        elif request_type == "rejection_investigation":
            additional = {"recent_physical_dispatches": self._rejection_dispatch_history[-12:],
                "observed_action_effects": [asdict(item) if hasattr(item, "__dataclass_fields__") else item
                    for item in self.temporal_memory.last_batch_effects[-8:]],
                "active_rejection_cues": self._ambiguous_rejections[-4:]}
        elif request_type == "objective_understanding":
            additional = {"objective_model": self.strategic_state.get("objective_model"),
                "provisional_objective": provisional,
                "latest_coaching_goal": (self._last_minimal_coaching or {}).get("goal"),
                "expected_deliverable": "validated primary objective, immediate sub-objective, approach, indicators, and testable mechanics hypotheses"}
        elif request_type == "mechanics_discovery":
            additional = {"current_goal": (self._last_minimal_coaching or {}).get("goal"),
                "established_mechanics": (self.strategic_state.get("mechanics") or [])[:3]}
        elif request_type == "controller_development":
            additional = {"current_goal": (self._last_minimal_coaching or {}).get("goal"),
                "established_mechanics": (self.strategic_state.get("mechanics") or [])[:5],
                "active_behavior": self._active_reusable_behavior,
                "current_entities": self._current_entity_evidence()[:8],
                "survival_signal": (asdict(self.explorer.last_survival_signal)
                    if self.explorer.last_survival_signal is not None else None),
                "controller_api": {"name": "gca.controller.v1", "cadence_ms": 200,
                    "decision_budget_ms": 200, "maximum_lifetime_s": self.controller_max_lifetime_s,
                    "available_inputs": ["current screenshot", "public controls", "action history"],
                    "vision_helpers": ({"follow_path_step": "vision.follow_path_step(player_xy, waypoints_xy, controls={up,down,left,right})",
                        "follow_target": "vision.follow_target(player_xy, target_xy, controls=...)",
                        "avoid_threat": "vision.avoid_threat(player_xy, threat_xy, controls=...)",
                        "intercept_target": "vision.intercept_target(player_xy,target_xy,velocity,controls=...)",
                        "maintain_position": "vision.maintain_position(player_xy,desired_xy,controls=...)",
                        "repeat_interaction": "vision.repeat_interaction(action,allowed_keys=...,allow_mouse=...)"}
                        if self.capabilities.reusable_behaviors else {}),
                    "imports": ["math", "statistics", "random", "collections", "itertools", "PIL", "numpy", "cv2", "vision"]}}
        elif request_type == "strategy_reassessment":
            trial = self._active_strategy_trial
            model = self.strategic_state.get("objective_model") or {}
            current_intermediate = next((item for item in model.get("intermediate", ())
                if item.get("id") == model.get("current_id")), None)
            model_current_id = str(model.get("current_id") or "primary")
            mechanism_stats = {key: value for key, value in self._strategy_mechanism_stats.items()
                if key.endswith(f"|{model_current_id}|{self.scene_id}")}
            current_rewards = [asdict(item) for item in list(self.objective_reward_engine.events)[-8:]]
            attributed = [item for item in current_rewards if item.get("attributed_execution_ids")
                and item.get("attribution_confidence", 0) >=
                    self.objective_reward_engine.min_attribution_confidence]
            additional = {"primary_objective": (model.get("primary") or {}).get("text") or
                    (self._last_minimal_coaching or {}).get("goal"),
                "current_intermediate_objective": current_intermediate,
                "available_intermediate_objectives": model.get("intermediate", []),
                "current_strategy": (asdict(trial) if trial else None),
                "strategy_assessment": self._strategy_last_outcome,
                "recent_objective_progress": current_rewards,
                "successful_and_unsuccessful_actions": {
                    "beneficial": [item for item in attributed if item.get("classification") == "beneficial"][-4:],
                    "detrimental": [item for item in attributed if item.get("classification") == "detrimental"][-4:]},
                "confirmed_mechanics": [{"claim": item.expected_outcome, "confidence": item.confidence,
                    "context": item.context} for item in self.mechanics_memory.prioritize(context=self.scene_id)[:5]
                    if item.confirmations > item.contradictions],
                "entities_and_threats": self._current_entity_evidence()[:8],
                "survival": (asdict(self.explorer.last_survival_signal)
                    if self.explorer.last_survival_signal else None),
                "execution_mechanism_effectiveness": mechanism_stats,
                "previous_strategy_outcomes": self._strategy_history[-8:],
                "available_execution_mechanisms": ["cpu", "macro", "behavior", "controller"]}
        if additional:
            entries.append(ContextEntry(type="text", role="user", field="focused_request_context",
                text="Focused request context: " + json.dumps(additional, ensure_ascii=False, separators=(",", ":"))))
        return tuple(entries)

    async def activate(self, context: HarnessContext) -> None:
        if self._task is not None:
            if not self._task.done():
                await self.cancel(self._task_request_id or "")
            else:
                try:
                    pending = self._task.result()
                    if (pending.generated_runtime is not None and
                            pending.generated_runtime is not self._active_generated_runtime):
                        await self._close_generated_runtime(pending.generated_runtime, "episode_reactivated_before_activation")
                except asyncio.CancelledError:
                    pass  # Cancellation is the normal terminal state for replaced work.
                except Exception as exc:
                    logger.error("Background strategic task failed before episode activation: %s: %s",
                                 type(exc).__name__, exc, exc_info=True)
                    self.metrics.setdefault("background_task_failures", []).append({
                        "stage": "episode_reactivation", "error": f"{type(exc).__name__}: {exc}"})
        if self._proposal is not None and self._proposal.generated_runtime is not None and (
                self._proposal.generated_runtime is not self._active_generated_runtime):
            await self._close_generated_runtime(self._proposal.generated_runtime, "episode_reactivated_before_activation")
        await self._stop_generated_controller("episode_reactivated")
        await self._discard_pending_activation("episode_reactivated")
        await self._drain_runtime_cleanup()
        await self.explorer.activate(context)
        await self.tactical_worker.finish_episode()
        self.tactical_worker.reset_episode()
        self._tactical_dispatches_by_execution.clear()
        self._tactical_input_history.clear()
        self._tactical_trial_provenance.clear()
        self._tactical_outcome_stats.clear()
        self._tactical_recommendations_seen = 0
        self._tactical_candidate_id = None
        self._tactical_behavior_context = {}
        self._tactical_recommendation_id = None
        self._tactical_last_cpu_choice = None
        self._tactical_last_changed_decision = False
        self._harness_context = context
        await self.vlm.reset(context)
        self._episode_id = None
        self._latest_observation = None
        self._game = context.game
        self._closed = False
        self._last_indicator_discovery_eligibility_signature = None
        self.lifecycle_manager.reset()
        self.rejection_feedback = RejectionFeedback(enabled=self.action_rejection_enabled)
        self.visual_knowledge.clear()
        with getattr(self, "_entity_worker_lock", contextlib.nullcontext()):
            old_store = getattr(self, "_ram_screenshot_store", None)
            for owner in getattr(self, "_entity_template_source_owners", {}).values():
                if old_store is not None:
                    old_store.release(owner)
            self._entity_template_source_owners = {}
            self.visual_entity_descriptions.clear()
            # HarnessContext identifies the game, while episode identity arrives
            # with observations. Do not assume the context carries an episode ID.
            self.autonomous_object_tracker.reset()
            for tracker in self.visual_entity_trackers.values():
                tracker.reset()
            self.visual_entity_trackers.clear()
            self._entity_detection_results.clear()
            self._entity_detector_health.clear()
            self._entity_track_event_state.clear()
            self._entity_source_frame_cache.clear()
            self._previous_entity_descriptions = ()
            self._entity_detector_cursor = 0
        self.learned_rejections = []
        self._rejection_dispatch_history = []
        self._ambiguous_rejections = []
        self._lifecycle_macro_proposal = None
        self._proposal = None
        self._accepted_guidance_ids.clear()
        self._task = None
        self._task_request_id = None
        self._task_request_type = None
        self._objective_discovery_phase_started_s = None
        self._discrete_objective_next_action_s = None
        self._discrete_objective_pending_observation_id = None
        self.metrics = self._new_metrics()
        if self.spatial_worker is not None:
            self.spatial_worker.reset()
            self._spatial_latest_result = None
            self._spatial_worker_generation = 0
            self._spatial_trace_generation = 0
            self._spatial_input_history = []
            self._spatial_entities_current = []
            self._spatial_snapshot_observation_id = None
            self.metrics["spatial_updates_ms"] = []
            self.metrics["spatial_player_identity"] = []
        self.metrics["objective_reward_config"] = {
            "mode": self.objective_reward_mode,
            "weights": {"objective": self.explorer.config.objective_reward_weight,
                "exploration": self.explorer.config.exploration_reward_weight,
                "controllability": self.explorer.config.controllability_reward_weight},
            "evaluator_data_available_to_agent": False,
        }
        self.metrics["tactical"] = self.tactical_worker.metrics
        self.scene_id = "episode:0"
        self.rejection_reasons = {}
        self.temporal_memory.clear()
        self.action_sequence_memory.clear()
        self.objective_reward_engine.reset()
        self.execution_progress_tracker = ExecutionProgressTracker()
        self.mechanics_memory.reset_episode()
        self._mechanics_entity_seen.clear()
        self._reward_discovery_last_request_s = 0.0
        self._reward_discovery_attempts = 0
        self._entity_discovery_last_request_s = 0.0
        self._entity_discovery_attempts = 0
        self._last_lifecycle_request_s = 0.0
        self._lifecycle_request_count = 0
        self._lifecycle_request_counts.clear()
        self._last_lifecycle_request_evidence = None
        self._lifecycle_recovery_epoch = 0
        self._lifecycle_scheduler_was_active = False
        self._pending_lifecycle_request_key = None
        self._objective_init_last_request_s = 0.0
        self._objective_init_attempts = 0
        self._objective_refresh_pending = False
        self._strategic_requests_since_coaching = 0
        self._strategic_request_eligible_since.clear()
        self._strategy_reassessment_cooldown_until_s = 0.0
        self._last_successful_strategic_intervention_s = None
        self._indicator_discovery_request_by_id.clear()
        self._last_rejection_request_s = 0.0
        self._rejection_request_count = 0
        self._rejection_inspected_cues.clear()
        self._last_reward_events = []
        self._productive_macro_sources.clear()
        self._productive_repeat_queue.clear()
        self._active_reusable_behavior = None
        self._active_behavior_started_s = None
        self._active_behavior_progress.clear()
        self._controller_monitor_state.clear()
        self._stagnation_by_action: dict[str, int] = {}
        self.strategic_state = {}
        public_objective = str(getattr(self.explorer, "public_brief", "") or "").strip()
        task_prompt = str(getattr(getattr(context, "task", None), "task_prompt", "") or "").strip()
        provisional_text = (public_objective or task_prompt or
            "Make visible progress toward the game's stated goal while avoiding failure.")
        self.strategic_state["provisional_objective"] = {
            "text": provisional_text[:600], "source": "public_instruction" if public_objective or task_prompt else "generic_fallback",
            "status": "provisional", "confidence": .35,
            "created_at_monotonic_s": time.monotonic()}
        self.metrics["objective_initialization"] = {
            "provisional_available_at_activation": True,
            "provisional_source": self.strategic_state["provisional_objective"]["source"],
            "first_observation_at_monotonic_s": None,
            "objective_request_scheduled_at_monotonic_s": None,
            "objective_committed_at_monotonic_s": None,
            "first_guidance_committed_at_monotonic_s": None,
        }
        self._last_minimal_coaching = None
        self.tactical_memory.clear()
        self._strategic_state_owner_proposal_id = None
        self.strategic_event_detector.reset()
        self._active_strategy_trial = None
        self._strategy_version = 0
        self._strategy_last_outcome = "inconclusive"
        self._strategy_history = []
        self._completed_objective_ids.clear()
        self._strategy_entity_seen.clear()
        self._selected_execution_mechanism = "cpu"
        self._strategy_mechanism_stats.clear()
        self._v7_trigger_events = ()
        self._committed_update_ids.clear()
        self._learned_visual_finding_proposal_ids.clear()
        self._macro_compilation_attempt_ids.clear()
        self._active_generated_runtime = None
        self._active_generated_spec = None
        self._active_generated_started_s = None
        self._active_generated_scene_id = None
        self._active_generated_proposal = None
        self._pending_runtime_cleanup.clear()
        self._cleanup_runtimes.clear()
        self._visual_worker_episode_id = None
        self.enable_visual_workers()

    async def prepare_runtime(self) -> bool:
        """Verify/build the isolated worker image once before launching a game."""
        if self.response_mode not in {"v6-structured", *V7_RESPONSE_MODES}:
            return False
        if not IsolatedControllerRuntime.docker_available():
            self.metrics["controller_runtime_unavailable"] = "docker executable unavailable"
            return False
        await IsolatedControllerRuntime.ensure_image()
        return True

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
    def last_reward_updates(self):
        return self.explorer.last_reward_updates

    @property
    def _decision_index(self):
        return self.explorer._decision_index

    def _initial_objective_pending_for_discrete_controls(self) -> bool:
        if self._objective_discovery_phase_started_s is None:
            return False
        objective_model = (getattr(self, "strategic_state", {}) or {}).get("objective_model")
        if (isinstance(objective_model, dict) and
                isinstance(objective_model.get("primary"), dict) and
                str(objective_model["primary"].get("text") or "").strip()):
            return False
        controls = getattr(getattr(self._game, "player", None), "controls", None)
        semantics = getattr(controls, "input_semantics", {}) or {}
        return bool(semantics) and all(kind == "discrete" for kind in semantics.values())

    def _should_pause_initial_objective_discrete_input(self) -> bool:
        """Pause until startup grace or the next dispatch-anchored fallback slot."""
        if not self._initial_objective_pending_for_discrete_controls():
            self._objective_discovery_phase_started_s = None
            self._discrete_objective_next_action_s = None
            self._discrete_objective_pending_observation_id = None
            return False
        if self._discrete_objective_pending_observation_id is not None:
            return True
        now = time.monotonic()
        next_action_s = self._discrete_objective_next_action_s
        if next_action_s is None:
            phase_started = self._objective_discovery_phase_started_s
            next_action_s = (float(phase_started) if phase_started is not None else now) + 2.0
            self._discrete_objective_next_action_s = next_action_s
        return now < next_action_s

    def _gate_initial_objective_discrete_fallback(self, plan: ActionPlan,
            observation: HarnessObservation, *, controller_owned: bool
            ) -> tuple[ActionPlan, bool]:
        """Gate eligible CPU fallback plans, allowing one physical discrete input."""
        # Ownership and action availability must be resolved before consulting
        # or mutating the objective-discovery cadence.
        if controller_owned or not plan.actions:
            return plan, False
        if not self._initial_objective_pending_for_discrete_controls():
            return plan, False
        controls = getattr(getattr(self._game, "player", None), "controls", None)
        semantics = getattr(controls, "input_semantics", {}) or {}
        first = plan.actions[0]
        kind = str(first.get("action") or "") if isinstance(first, dict) else ""
        if kind not in {"press_key", "key_down", "press_keys", "set_keys", "hold_keys", "tap"}:
            return plan, False
        raw_keys = first.get("keys", ()) if kind in {
            "press_keys", "set_keys", "hold_keys"} else (first.get("key"),)
        keys = (raw_keys,) if isinstance(raw_keys, str) else tuple(raw_keys or ())
        keys = tuple(str(key) for key in keys if key)
        if not keys or any(semantics.get(key) != "discrete" for key in keys):
            return plan, False
        if self._should_pause_initial_objective_discrete_input():
            return ActionPlan.empty(), False
        self._discrete_objective_pending_observation_id = observation.observation_id
        return ActionPlan(list(plan.actions[:1])), True

    def _confirm_discrete_objective_fallback_dispatch(self,
            observation: HarnessObservation) -> None:
        pending_observation_id = self._discrete_objective_pending_observation_id
        if pending_observation_id is None:
            return
        self._discrete_objective_pending_observation_id = None
        outcome = observation.action_outcome
        if outcome is None or not outcome.completed:
            return
        confirmed = next((event for event in outcome.input_events
            if event.get("source_observation_id") == pending_observation_id and
            str(event.get("event") or "").casefold() in {"keydown", "key_down"}), None)
        if confirmed is None:
            return
        try:
            dispatched_at = float(confirmed.get("input_dispatch_monotonic_s"))
        except (TypeError, ValueError, OverflowError):
            dispatched_at = time.monotonic()
        if not math.isfinite(dispatched_at):
            dispatched_at = time.monotonic()
        self._discrete_objective_next_action_s = dispatched_at + 2.0
        self.metrics.setdefault("objective_discrete_fallback_dispatches", 0)
        self.metrics["objective_discrete_fallback_dispatches"] += 1
        writer = getattr(self, "trace_writer", None)
        if writer is not None:
            payload = {"source_observation_id": pending_observation_id,
                "observation_id": observation.observation_id,
                "execution_id": confirmed.get("execution_id"),
                "dispatch_id": confirmed.get("physical_dispatch_id") or confirmed.get("event_id"),
                "dispatched_at_monotonic_s": dispatched_at,
                "next_action_at_monotonic_s": self._discrete_objective_next_action_s,
                "state": "effective_input_confirmed"}
            writer.emit("strategy.discrete_input_fallback", payload,
                elapsed_s=observation.t,
                correlations={key: payload[key] for key in (
                    "source_observation_id", "observation_id", "execution_id", "dispatch_id")
                    if payload.get(key)}, critical=True)

    async def decide(self, observation: HarnessObservation) -> ControllerProposal:
        decision_started = time.monotonic()
        self._confirm_discrete_objective_fallback_dispatch(observation)
        self._record_tactical_dispatches(observation)
        self._trace_behavior_dispatches(observation)
        self._submit_visual_observation(observation)
        self._tactical_event_game_time_s = observation.t
        if self._closed:
            raise RuntimeError("hybrid harness is closed")
        if self._episode_id is None:
            self._episode_id = observation.episode_id
        initialization = self.metrics.get("objective_initialization")
        if isinstance(initialization, dict) and initialization.get("first_observation_at_monotonic_s") is None:
            initialization["first_observation_at_monotonic_s"] = time.monotonic()
            initialization["first_observation_id"] = observation.observation_id
            writer = getattr(self, "trace_writer", None)
            provisional = self.strategic_state.get("provisional_objective")
            if writer is not None:
                writer.emit("objective.provisional", {**provisional,
                    "available_before_decision": True,
                    "first_observation_id": observation.observation_id},
                    elapsed_s=observation.t,
                    correlations={"observation_id": observation.observation_id}, critical=True)
        self._latest_observation_capture_time = (observation.captured_at_monotonic_s or observation.t)
        self._latest_observation = observation
        self._tactical_candidate_id = None
        self._tactical_recommendation_id = None
        completed = self._collect_completed()
        if completed is None and self.capabilities.productive_persistence:
            completed = self._build_productive_repeat(observation)
        for stale_runtime in self._pending_runtime_cleanup:
            await self._close_generated_runtime(stale_runtime, "cross_episode_rejected")
        self._pending_runtime_cleanup.clear()
        current_guidance_valid = False
        current_scene_id = self.scene_id
        previous_scene_id = self.scene_id
        current_visual_matches: list[dict[str, Any]] | None = None
        self._pending_execution_interrupt_reason = None
        recommendation_event: dict[str, Any] | None = None

        def apply_current_context(_signal, scene_id: str) -> None:
            nonlocal recommendation_event
            nonlocal current_guidance_valid, current_scene_id, current_visual_matches
            current_scene_id = scene_id
            self.scene_id = scene_id
            if scene_id != previous_scene_id and self.strategic_state.get("scene_state"):
                self.strategic_state["scene_state"] = {}
            if scene_id != previous_scene_id and previous_scene_id is not None:
                self._reset_indicator_discovery_budget("scene_transition")
            if current_visual_matches is None and (observation.visual_frame is not None or observation.screenshot_path) and (
                    self.response_mode == "v8.1-coaching" or self.response_mode in V81_MINIMAL_MODES):
                current_visual_matches = self.visual_knowledge.recognize(
                    observation.visual_frame or observation.screenshot_path, scene_id=scene_id)
            self._evaluate_active_reusable_behavior(observation, scene_id,
                current_visual_matches)
            for track in self._current_entity_evidence():
                key = (scene_id, track["track_id"])
                if (track["confidence"] >= .7 and track.get("missed_observations", 0) == 0 and
                        key not in self._strategy_entity_seen):
                    self._strategy_entity_seen.add(key)
                    role = str(track["semantic_role"]).casefold()
                    if any(term in role for term in ("resource", "goal", "objective", "target")):
                        self._emit_v81_event("opportunity_discovered", observation,
                            scene_id, (f"entity_type={track['entity_type']}",
                                       f"semantic_role={track['semantic_role']}"))
                    elif any(term in role for term in ("threat", "enemy", "hazard")):
                        self._emit_v81_event("threat_change", observation, scene_id,
                            (f"entity_type={track['entity_type']}",
                             f"semantic_role={track['semantic_role']}"))
                if (track["confidence"] >= .7 and track.get("missed_observations", 0) == 0 and
                        key not in self._mechanics_entity_seen):
                    self._mechanics_entity_seen.add(key)
                    if self.capabilities.mechanics_experiments:
                        self._emit_v81_event("entity_discovered", observation, scene_id,
                            (f"entity_type={track['entity_type']}",
                             f"semantic_role={track['semantic_role']}",
                             f"track_id={track['track_id']}"))
            objective_model = self.strategic_state.get("objective_model") or {}
            objective_id = str(objective_model.get("current_id") or
                ("provisional-primary" if self.strategic_state.get("provisional_objective") else "primary"))
            context_features = self.explorer.assessor.last_features
            sequence_context = (self.explorer._context_key(context_features)
                                if context_features is not None else "initial")
            mechanics_context = f"{scene_id}|{sequence_context}|objective-{objective_id}"
            confirmed_mechanics = {}
            if self.capabilities.mechanics_experiments:
                confirmed_mechanics = {candidate: min(.5, .5 * hypothesis.confidence)
                    for hypothesis in self.mechanics_memory.hypotheses.values()
                    if hypothesis.confidence >= .7 and hypothesis.confirmations > hypothesis.contradictions
                    and self.mechanics_memory.applicable(hypothesis, mechanics_context)
                    for candidate in hypothesis.action_sequence}
            if self.capabilities.mechanics_experiments and not any(
                    not item.terminal for item in self.mechanics_memory.pending.values()):
                for hypothesis in self.mechanics_memory.prioritize(context=scene_id)[:3]:
                    if not self.mechanics_memory.applicable(hypothesis, mechanics_context):
                        continue
                    for candidate_id in hypothesis.action_sequence:
                        confirmed_mechanics[candidate_id] = max(
                            confirmed_mechanics.get(candidate_id, 0.0),
                            min(.5, max(.15, hypothesis.objective_relevance *
                                (1.0 - hypothesis.confidence))))
            self.explorer.set_mechanics_preferences(confirmed_mechanics)
            tactical_recommendation = None
            if self.capabilities.tactical_vlm:
                objective_id = str(objective_model.get("current_id") or "primary")
                current_candidates = self.explorer.action_candidates()
                tactical_recommendation = self.tactical_worker.take_valid(
                    observation, scene_id=scene_id, objective=objective_id,
                    current_candidates=current_candidates)
                self._tactical_candidate_id = None
                self._tactical_recommendation_id = None
                if tactical_recommendation is not None:
                    finding_results = self._validate_tactical_visual_findings(
                        tactical_recommendation, observation, scene_id)
                    if finding_results:
                        tactical_recommendation = replace(tactical_recommendation,
                            visual_findings=tuple(tactical_recommendation.visual_findings))
                    if tactical_recommendation.kind == "abstain":
                        tactical_candidate_id, tactical_action, validation_reason = None, None, None
                    else:
                        tactical_candidate_id, tactical_action, validation_reason = self._resolve_tactical_recommendation(
                            tactical_recommendation, observation, scene_id)
                    if validation_reason:
                        tactical_recommendation = None
                        self.tactical_worker.metrics["invalid"] += 1
                        self.tactical_worker._emit_event("tactical.recommendation.rejected", {
                            "request_id": self._tactical_recommendation_id,
                            "reason": validation_reason,
                            "source_frame_id": getattr(self.tactical_worker.recommendation, "frame_id", None),
                        })
                if tactical_recommendation is not None:
                    self._tactical_candidate_id = tactical_candidate_id
                    self._tactical_recommendation_id = tactical_recommendation.request_id
                    self._tactical_current_objective_id = tactical_recommendation.objective_id
                    self._tactical_current_kind = tactical_recommendation.kind
                    self._tactical_behavior_context = {
                        "behavior": getattr(tactical_recommendation, "behavior", None),
                        "target_id": getattr(tactical_recommendation, "target_id", None),
                        "expected_effect": getattr(tactical_recommendation, "expected_effect", None),
                    }
                    if tactical_candidate_id:
                        authority, weight, authority_reason = self._tactical_authority_for(
                            tactical_recommendation, tactical_candidate_id)
                    else:
                        authority, weight, authority_reason = "advisory", 0.0, "explicit_abstention"
                    self.explorer.set_tactical_recommendation(tactical_candidate_id,
                        weight=weight, authority=authority,
                        **self._tactical_behavior_context)
                    self.metrics["tactical"] = self.tactical_worker.metrics
                    self.metrics["tactical"]["recommendation_events"] = self.metrics["tactical"].get(
                        "recommendation_events", [])
                    recommendation_event = {
                        "request_id": tactical_recommendation.request_id,
                        "source_frame_id": tactical_recommendation.frame_id,
                        "candidate_id": tactical_recommendation.candidate_id,
                        "resolved_candidate_id": tactical_candidate_id,
                        "kind": tactical_recommendation.kind,
                        "selected_alias": tactical_recommendation.selected_alias,
                        "observation_id": observation.observation_id,
                        "recommendation_age_s": max(0.0, time.monotonic() -
                            tactical_recommendation.source_capture_s),
                        "authority": authority, "authority_reason": authority_reason,
                        "action": dict(tactical_action) if tactical_action is not None else None,
                        "cpu_preferred_candidate_id": self._tactical_last_cpu_choice,
                        # Final influence is filled after this decision's arbitration.
                        # Never copy the previous decision's cached result here.
                        "changed_cpu_decision": False,
                        "visual_findings": finding_results if tactical_recommendation else [],
                        **self._tactical_behavior_context,
                    }
                    tactical_metrics = self.metrics["tactical"]
                    tactical_metrics["recommendation_event_count"] = int(
                        tactical_metrics.get("recommendation_event_count", 0)) + 1
                    tactical_metrics["recommendation_events"].append(recommendation_event)
                    del tactical_metrics["recommendation_events"][:-64]
                else:
                    self.explorer.set_tactical_recommendation(None)
                    self._tactical_behavior_context = {}
                self.explorer.set_mechanics_preferences(confirmed_mechanics)
            self.explorer.set_sequence_preferences(
                self.action_sequence_memory.action_preferences(
                    context_key=sequence_context, objective_id=objective_id,
                    scene_id=scene_id))
            self.explorer.set_effect_preferences(
                self.temporal_memory.action_effect_relationships.preferences(scene_id))
            if self.objective_reward_mode != "disabled":
                features = self.explorer.assessor.last_features
                context_key = self.explorer._context_key(features) if features is not None else "unknown"
                self.objective_reward_engine.record_executions(
                    observation, scene_id=scene_id, context_key=context_key,
                    context_resolver=self.explorer.context_for_candidate)
                objective_model = self.strategic_state.get("objective_model") or {}
                objective_ids = {"primary", str(objective_model.get("current_id") or "")}
                objective_ids.update(str(item.get("id")) for item in objective_model.get("intermediate", ())
                                     if isinstance(item, dict))
                lifecycle_state = self.lifecycle_manager.recovery_context_state if self.lifecycle_enabled else "active"
                anchors: set[str] = set()
                ocr_source = self.lifecycle_manager._text_source
                if (ocr_source is not None and ocr_source.text and
                        ocr_source.episode_id == observation.episode_id and
                        not ocr_source.capture_timestamp_uncertain and
                        isinstance(ocr_source.captured_at_monotonic_s, (int, float)) and
                        isinstance(observation.captured_at_monotonic_s, (int, float)) and
                        0.0 <= observation.captured_at_monotonic_s -
                            ocr_source.captured_at_monotonic_s <= self.lifecycle_manager.OCR_MAX_AGE_S):
                    # Keep the text tied to its OCR source frame; the reward
                    # engine uses these words only as visual applicability
                    # anchors, never as evaluator-side score data.
                    anchors.add(ocr_source.text)
                lifecycle_matches = []
                for match in current_visual_matches or ():
                    for key in ("signature_id", "label", "visual_anchor"):
                        value = match.get(key)
                        if isinstance(value, str) and value:
                            anchors.add(value)
                    if match.get("kind") == "lifecycle":
                        label = normalize_lifecycle_label(match.get("label"))
                        score = float(match.get("similarity", 1.0)) * float(match.get("confidence", 0.0))
                        if label and score >= .75:
                            lifecycle_matches.append((score, label))
                lifecycle_matches.sort(reverse=True)
                if lifecycle_matches:
                    if (len(lifecycle_matches) > 1 and
                            lifecycle_matches[0][0] - lifecycle_matches[1][0] <
                            self.lifecycle_manager.LIFECYCLE_CONFLICT_MARGIN):
                        lifecycle_state = "uncertain"
                    else:
                        lifecycle_state = lifecycle_matches[0][1]
                reward_events = self.objective_reward_engine.observe(
                    observation, scene_id=scene_id, objective_ids=objective_ids,
                    lifecycle_state=lifecycle_state, visible_anchors=anchors)
                self._last_reward_events = reward_events
                writer = getattr(self, "trace_writer", None)
                for skipped in self.objective_reward_engine.last_skips:
                    indicator_id = str(skipped.get("indicator_id") or "")
                    reason = str(skipped.get("reason") or "unknown")
                    if self.objective_reward_engine._last_skip_reason.get(indicator_id) != reason:
                        self.objective_reward_engine._last_skip_reason[indicator_id] = reason
                        if writer is not None:
                            writer.emit("reward.measurement_skipped", skipped,
                                elapsed_s=observation.t,
                                correlations={"observation_id": observation.observation_id,
                                    "indicator_id": indicator_id})
                for reward_event in reward_events:
                    self.explorer.record_objective_outcome(
                        reward_event.reward_event_id, reward_event.classification,
                        context_key=reward_event.context_key or context_key,
                        candidate_id=reward_event.candidate_id,
                        trial_ids=reward_event.attributed_trial_ids,
                        learning_eligible=reward_event.learning_eligible,
                        attribution_confidence=reward_event.attribution_confidence)
                if not any(item.valid for item in self.objective_reward_engine.last_measurements):
                    self.explorer.objective_evidence_state = "unknown"
                    self.explorer.record_objective_outcome(
                        f"unknown:{observation.episode_id}:{observation.observation_id}",
                        "uncertain", context_key=context_key)
                for measurement in self.objective_reward_engine.last_measurements:
                    record = asdict(measurement)
                    diagnostic = next((item for item in reversed(
                        self.objective_reward_engine.last_measurement_diagnostics)
                        if item.get("indicator_id") == measurement.indicator_id and
                           item.get("observation_id") == measurement.observation_id), None)
                    if diagnostic is not None:
                        record["diagnostic"] = diagnostic
                    record["discovery_request_id"] = self._indicator_discovery_request_by_id.get(
                        measurement.indicator_id)
                    self.metrics["objective_reward_measurements"].append(record)
                    if measurement.valid and self.objective_reward_engine.extraction_health.get(
                            measurement.indicator_id, {}).get("last_successful_at") is not None:
                        self._reset_indicator_discovery_budget("indicator_health_confirmed")
                    if writer is not None:
                        writer.emit("reward.indicator_measurement", record,
                            elapsed_s=observation.t,
                            correlations={"observation_id": measurement.observation_id,
                                "indicator_id": measurement.indicator_id,
                                **({"request_id": record["discovery_request_id"]}
                                   if record["discovery_request_id"] else {})})
                if writer is not None:
                    for diagnostic in self.objective_reward_engine.last_measurement_diagnostics:
                        writer.emit("reward.measurement_diagnostic", diagnostic,
                            elapsed_s=observation.t,
                            correlations={"observation_id": diagnostic.get("observation_id"),
                                "indicator_id": diagnostic.get("indicator_id")})
                for event in reward_events:
                    indicator = self.objective_reward_engine.indicators.get(event.indicator_id)
                    if indicator is not None and str(indicator.category).casefold() == "resource":
                        self._emit_v81_event("resource_change", observation, scene_id,
                            (f"indicator_id={event.indicator_id}",
                             f"classification={event.classification}"))
                    behavior_candidate = next((row for index, row in enumerate(self.explorer.candidates)
                        if self.explorer._action_id(index, row) == event.candidate_id and
                        str(row.get("_candidate_key", "")).startswith("behavior:")), None)
                    if (behavior_candidate is not None and
                            event.classification in {"beneficial", "detrimental"}):
                        reward = max(-1.0, min(1.0, float(event.reward)))
                        key = "positive_rewards" if reward > 0 else "negative_rewards"
                        if (self._active_reusable_behavior is not None and
                                event.candidate_id == self.explorer._strategic_behavior_candidate_id):
                            self._active_behavior_progress[key] = float(
                                self._active_behavior_progress.get(key, 0.0)) + abs(reward)
                        behavior_event = {
                            "state": "progress" if reward > 0 else "regression",
                            "behavior_type": behavior_candidate.get("_behavior_type"),
                            "objective": behavior_candidate.get("_behavior_objective"),
                            "objective_id": behavior_candidate.get("_behavior_objective_id"),
                            "target_track_id": behavior_candidate.get("_behavior_target_track_id"),
                            "reward_event_id": event.reward_event_id,
                            "candidate_id": event.candidate_id, "reward": reward,
                            "confidence": event.confidence,
                            "observation_id": event.source_observation_id}
                        self.metrics.setdefault("reusable_behavior_events", []).append(behavior_event)
                        if writer is not None:
                            writer.emit("behavior.lifecycle", behavior_event,
                                elapsed_s=observation.t,
                                correlations={"observation_id": event.source_observation_id,
                                    "candidate_id": event.candidate_id,
                                    "execution_id": next(iter(event.attributed_execution_ids), None),
                                    "episode_id": observation.episode_id})
                        if (self._active_behavior_progress.get("negative_rewards", 0) >
                                self._active_behavior_progress.get("positive_rewards", 0)):
                            self._evaluate_active_reusable_behavior(observation, scene_id, [])
                    applied = False
                    self._record_tactical_reward(event)
                    if (self.objective_reward_mode in {"learn", "coach"} and
                            event.attributed_execution_ids and event.learning_eligible):
                        applied = self.explorer.apply_objective_reward(
                            event_id=event.reward_event_id, candidate_id=event.candidate_id,
                            context_key=event.context_key, reward=event.reward,
                            confidence=event.confidence,
                            source_observation_id=event.source_observation_id,
                            measurement_confidence=event.extraction_confidence,
                            indicator_confidence=event.semantic_confidence,
                            objective_relevance=event.objective_relevance,
                            attribution_confidence=event.attribution_confidence,
                            trial_ids=event.attributed_trial_ids,
                            physical_dispatch_ids=event.attributed_dispatch_ids,
                            context_keys=event.attributed_context_keys)
                    if applied:
                        event = replace(event, applied_to_learning=True)
                        self.objective_reward_engine.events = type(self.objective_reward_engine.events)(
                            (event if item.reward_event_id == event.reward_event_id else item
                             for item in self.objective_reward_engine.events), maxlen=256)
                        self.objective_reward_engine.metrics["applied_learning_updates"] += 1
                        self.metrics["objective_reward_learning_updates"].append({
                            "reward_event_id": event.reward_event_id,
                            "candidate_id": event.candidate_id,
                            "execution_ids": list(event.attributed_execution_ids),
                            "weighted_reward": self.explorer.config.objective_reward_weight * event.reward,
                            "source_observation_id": event.source_observation_id})
                    event_record = asdict(event)
                    discovery_request_id = self._indicator_discovery_request_by_id.get(
                        event.indicator_id)
                    if discovery_request_id:
                        event_record["discovery_request_id"] = discovery_request_id
                    self.metrics["objective_reward_events"].append(event_record)
                    if event.attributed_execution_ids:
                        feedback = {"reward_event_id": event.reward_event_id,
                            "objective_id": event.objective_id,
                            "classification": event.classification, "reward": event.reward,
                            "components": event.components, "confidence": event.confidence,
                            "execution_id": event.attributed_execution_ids[0],
                            "physical_dispatch_ids": list(event.attributed_dispatch_ids),
                            "execution_type": event.execution_type,
                            "execution_elapsed_s": event.execution_elapsed_s,
                            "terminal_state": event.execution_terminal_state,
                            "source_observation_id": event.source_observation_id}
                        self.metrics["objective_reward_execution_feedback"].append(feedback)
                        if writer is not None:
                            writer.emit("reward.execution_feedback", feedback,
                                elapsed_s=observation.t,
                                correlations={"reward_event_id": event.reward_event_id,
                                    "execution_id": event.attributed_execution_ids[0],
                                    **({"physical_dispatch_id": event.attributed_dispatch_ids[0]}
                                       if event.attributed_dispatch_ids else {})})
                    if (self.objective_reward_mode in {"learn", "coach"} and event.parent_program_id and
                            self.execution_progress_tracker.observe_reward(
                            event.parent_program_id, reward=event.reward,
                            measurement_confidence=event.extraction_confidence,
                            semantic_confidence=event.semantic_confidence,
                            objective_relevance=event.objective_relevance,
                            attribution_confidence=event.attribution_confidence,
                            reward_event_id=event.reward_event_id,
                            thresholds=(self.explorer.config.min_measurement_confidence,
                                self.explorer.config.min_indicator_confidence,
                                self.explorer.config.min_objective_relevance,
                                self.explorer.config.min_attribution_confidence),
                            physical_dispatch_id=(event.attributed_dispatch_ids[0]
                                if event.attributed_dispatch_ids else None))):
                        progress_record = self.execution_progress_tracker.records[event.parent_program_id].to_dict()
                        self.metrics["execution_objectives"].append({
                            "state": "reward_observed", "program": progress_record,
                            "reward_event_id": event.reward_event_id})
                        if (self.capabilities.productive_persistence and
                                self.execution_progress_tracker.repetition_policy(
                                    event.parent_program_id, applicable=True,
                                    remaining_budget_s=self.execution_progress_tracker.records[
                                        event.parent_program_id].duration_budget_s) == "repeat_productive" and
                                event.parent_program_id not in self._productive_repeat_queue):
                            self._productive_repeat_queue.append(event.parent_program_id)
                    if (event.candidate_id and event.attributed_dispatch_ids and
                            not self.capabilities.mechanics_experiments and
                            self.objective_reward_mode != "observe"):
                        for hypothesis in self.mechanics_memory.hypotheses.values():
                            if (event.candidate_id not in hypothesis.action_sequence or
                                    not hypothesis.context.startswith(f"{event.scene_id or 'any'}|")):
                                continue
                            predicate = hypothesis.expected_predicate or {}
                            if (predicate.get("kind") != "indicator_change" or
                                    predicate.get("indicator_id") != event.indicator_id or
                                    not isinstance(event.previous_value, (int, float)) or
                                    not isinstance(event.current_value, (int, float))):
                                continue
                            delta = float(event.current_value) - float(event.previous_value)
                            matches = (delta > 0 if predicate.get("direction") == "increase" else
                                       delta < 0 if predicate.get("direction") == "decrease" else
                                       abs(delta) > 1e-9)
                            updated = self.mechanics_memory.observe(hypothesis.hypothesis_id,
                                actual_input=bool(event.attributed_dispatch_ids), outcome_matches=matches,
                                execution_id=(event.attributed_execution_ids[0]
                                    if event.attributed_execution_ids else None),
                                observation_id=event.source_observation_id,
                                confidence=min(event.extraction_confidence, event.semantic_confidence,
                                    event.objective_relevance, event.attribution_confidence))
                            if updated:
                                record = {"hypothesis_id": hypothesis.hypothesis_id,
                                    "confidence": hypothesis.confidence,
                                    "confirmations": hypothesis.confirmations,
                                    "contradictions": hypothesis.contradictions,
                                    "reward_event_id": event.reward_event_id,
                                    "observation_id": event.source_observation_id}
                                self.metrics["mechanics_hypotheses"].append(record)
                                if writer is not None:
                                    writer.emit("learning.mechanics_hypothesis", record,
                                        elapsed_s=observation.t,
                                        correlations={"reward_event_id": event.reward_event_id,
                                            "observation_id": event.source_observation_id})
                    if writer is not None:
                        writer.emit("learning.objective_reward" if applied else "reward.objective_event",
                            event_record, elapsed_s=observation.t,
                            correlations={"observation_id": event.source_observation_id,
                                "reward_event_id": event.reward_event_id,
                                "indicator_id": event.indicator_id,
                                **({"request_id": discovery_request_id}
                                   if discovery_request_id else {}),
                                **({"execution_id": event.attributed_execution_ids[0]}
                                   if event.attributed_execution_ids else {})}, critical=applied)
                    if (self.objective_reward_mode == "coach" and event.confidence >= .65 and
                            event.classification in {"beneficial", "detrimental"}):
                        self._emit_v81_event("objective_progress" if event.reward > 0 else "objective_regression",
                            observation, scene_id, (event.evidence,))
                    if (self.capabilities.mechanics_experiments and
                            event.classification in {"beneficial", "detrimental"} and
                            not event.attributed_trial_ids):
                        self._emit_v81_event("objective_unexplained_change", observation,
                            scene_id, (event.evidence, f"indicator={event.indicator_id}"))
            writer = getattr(self, "trace_writer", None)
            current_indicators = list(self.objective_reward_engine.indicators.values())
            if writer is not None and self.objective_reward_mode != "disabled":
                reward_records = [item for item in self.metrics.get("objective_reward_events", [])
                    if item.get("source_observation_id") == observation.observation_id]
                skip_records = list(self.objective_reward_engine.last_skips[:12])
                measurement_records = [asdict(item) for item in
                    self.objective_reward_engine.last_measurements
                    if item.observation_id == observation.observation_id][:12]
                if current_indicators or reward_records or skip_records or measurement_records:
                    if not current_indicators:
                        stop_stage = "indicator_discovery_or_registration"
                    elif skip_records or not any(row.get("valid") for row in measurement_records):
                        stop_stage = "measurement_applicability_or_extraction"
                    elif not reward_records:
                        stop_stage = "objective_change_confirmation"
                    elif not any(row.get("attributed_execution_ids") or
                                 row.get("attributed_trial_ids") for row in reward_records):
                        stop_stage = "action_trial_or_execution_attribution"
                    elif not any(row.get("applied_to_learning") for row in reward_records):
                        stop_stage = "learning_eligibility_or_application"
                    else:
                        stop_stage = "complete"
                    pipeline = {
                        "observation_id": observation.observation_id,
                        "scene_id": scene_id,
                        "lifecycle_state": lifecycle_state,
                        "objective_ids": sorted(objective_ids),
                        "visible_anchors": sorted(anchors)[:12],
                        "discovery_request_ids": sorted(set(
                            self._indicator_discovery_request_by_id.values()))[:8],
                        "indicator_definitions_registered": len(current_indicators),
                        "measurement_count": len(measurement_records),
                        "valid_measurement_count": sum(row.get("valid") is True
                            for row in measurement_records),
                        "measurements": [{key: row.get(key) for key in (
                            "indicator_id", "observation_id", "valid", "reason", "confidence",
                            "lifecycle_state", "visible_anchors", "capture_timestamp_uncertain",
                            "value", "diagnostic")}
                            for row in measurement_records],
                        "measurement_diagnostics": list(
                            self.objective_reward_engine.last_measurement_diagnostics[:12]),
                        "measurement_skips": skip_records,
                        "rewards": [{key: row.get(key) for key in (
                            "reward_event_id", "indicator_id", "classification", "reward",
                            "attributed_execution_ids", "attributed_trial_ids",
                            "attributed_dispatch_ids", "attribution_confidence",
                            "learning_eligible", "applied_to_learning")}
                            for row in reward_records[:12]],
                        "stop_stage": stop_stage,
                        "stop_reasons": sorted({str(row.get("reason") or "unknown")
                            for row in skip_records})[:12],
                    }
                    writer.emit("reward.pipeline", pipeline, elapsed_s=observation.t,
                        correlations={"observation_id": observation.observation_id},
                        critical=bool(reward_records))
            # Program predicates also run when reward extraction is disabled;
            # lifecycle/entity conditions remain useful in that configuration.
            self._evaluate_active_programs(observation, scene_id)
            # Active mechanics experiments are an independent capability. They
            # may use entity, rejection, lifecycle, or indicator evidence and
            # therefore must not depend on objective reward collection being on.
            self._update_mechanics_experiments(observation, current_visual_matches)
            candidate = self._proposal
            guidance = None
            if self.action_effect_adaptation_enabled:
                visual = self.explorer.assessor.last_features
                context_key = self.explorer._context_key(visual)
                penalties = self._ineffective_penalties(scene_id, context_key)
                rejection_penalties = self.rejection_feedback.penalties(
                    scene_id=scene_id, now=time.monotonic(),
                    candidates=self.explorer.action_candidates(),
                    viewport=self.explorer.viewport)
                penalties.update(rejection_penalties)
                self.explorer.set_action_penalties(penalties)
                self.metrics["ineffective_memory_applied"] = len(penalties)
                if rejection_penalties:
                    rejection_events = [event for event in self.rejection_feedback.events
                                        if event.get("scene_id") == scene_id]
                    record = {"observation_id": observation.observation_id,
                              "scene_id": scene_id,
                              "candidate_penalties": rejection_penalties,
                              "cue_observation_ids": [event.get("cue_observation_id")
                                  for event in rejection_events],
                              "physical_dispatch_ids": [event.get("physical_dispatch_id")
                                  for event in rejection_events],
                              "causal_dispatch_ids": list(dict.fromkeys(
                                  dispatch_id for event in rejection_events
                                  for dispatch_id in (event.get("causal_dispatch_ids") or
                                      ([event.get("physical_dispatch_id")]
                                       if event.get("physical_dispatch_id") else [])))),
                              "attribution_kinds": sorted({str(event.get("attribution_kind", "single_dispatch"))
                                  for event in rejection_events}),
                              "source": "visual_action_rejection"}
                    self.metrics.setdefault("rejection_penalty_events", []).append(record)
                    writer = getattr(self, "trace_writer", None)
                    if writer is not None:
                        writer.emit("learning.rejection_penalty_applied", record,
                            correlations={"observation_id": record["observation_id"]}
                                if record["observation_id"] else None)
            if candidate is not None:
                now = time.monotonic()
                current_guidance_valid = candidate.is_guidance_valid_for(
                    observation, now, scene_id=scene_id,
                )
                if current_guidance_valid:
                    guidance = candidate.guidance
                    request_id = candidate.request.request_id
                    first_acceptance = request_id not in self._accepted_guidance_ids
                    if request_id not in self._accepted_guidance_ids:
                        self._accepted_guidance_ids.add(request_id)
                        self.metrics["proposals_accepted"] += 1
                        self.metrics["proposal_events"].append({
                            "proposal_id": candidate.proposal_id,
                            "request_id": request_id, "state": "accepted",
                            "age_s": now - candidate.request.observation_monotonic_s,
                            "max_age_s": candidate.guidance_max_age_s,
                        })
                    if (candidate.staged_strategic_update and
                            candidate.proposal_id not in self._committed_update_ids):
                        self._commit_strategic_update(candidate)
                    if self.response_mode in V7_RESPONSE_MODES and first_acceptance:
                        for event in candidate.request.triggering_events:
                            self.metrics["strategic_event_to_intervention_s"].append(
                                max(0.0, now - float(event.get("monotonic_s", now))))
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
                    # Guidance can expire while an asynchronous response is in
                    # flight. Its screenshot-grounded visual findings remain
                    # useful only after learning and matching them against the
                    # current screenshot below; never revive its action/guidance.
                    self._learn_visual_findings(candidate)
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
                    self._release_screenshot_lease(candidate.proposal_id)
                    self._proposal = None
            if guidance is None:
                guidance = self._stored_tactical_guidance(scene_id)
            self.explorer.set_guidance(
                guidance if self.strategic_guidance_enabled else None)

        visual_tracking_latency_s = 0.0
        def refresh_entity_candidates(_signal, scene_id: str) -> None:
            nonlocal visual_tracking_latency_s
            tracking_started = time.monotonic()
            self._update_visual_entity_candidates(observation, scene_id,
                visual_matches=current_visual_matches)
            dynamic_rows = [row for row in self.explorer.candidates
                if str(row.get("_candidate_key", "")).startswith(
                    (*DYNAMIC_CANDIDATE_PREFIXES, "behavior:"))]
            dynamic_by_key = {str(row.get("_candidate_key")): row for row in dynamic_rows}
            previous_dynamic = getattr(self, "_traced_dynamic_candidate_keys", set())
            previous_sources = getattr(self, "_traced_dynamic_candidate_sources", {})
            added_dynamic = sorted(key for key, row in dynamic_by_key.items()
                if key not in previous_dynamic or
                (key.startswith("behavior:") and
                 row.get("_behavior_source", "cpu_opportunity") != previous_sources.get(key)))
            removed_dynamic = sorted(previous_dynamic - set(dynamic_by_key))
            writer = getattr(self, "trace_writer", None)
            if (added_dynamic or removed_dynamic or dynamic_by_key) and writer is not None:
                objective_model = self.strategic_state.get("objective_model") or {}
                current_objective = next((item for item in objective_model.get("intermediate", [])
                    if item.get("id") == objective_model.get("current_id")), None)
                current_objective_text = (current_objective or objective_model.get("primary") or {}).get("text")
                candidates = []
                for key in added_dynamic:
                    row = dynamic_by_key[key]
                    action = {name: value for name, value in row.items()
                        if not str(name).startswith("_")}
                    candidate_index = self.explorer.candidates.index(row)
                    metadata = self.explorer._behavior_metadata(row) if key.startswith("behavior:") else {}
                    candidates.append({"candidate_id": self.explorer._action_id(candidate_index, row),
                        "candidate_key": key,
                        "track_id": row.get("_entity_track_id"),
                        "entity_type": row.get("_entity_type"),
                        "semantic_role": row.get("_entity_semantic_role"),
                        "behavior_source": row.get("_behavior_source") or "cpu_opportunity",
                        "behavior_type": row.get("_behavior_type"),
                        "behavior_objective": row.get("_behavior_objective"),
                        "behavior_objective_id": row.get("_behavior_objective_id"),
                        "current_objective_id": objective_model.get("current_id"),
                        "current_objective": current_objective_text,
                        "expected_effect": row.get("_behavior_expected_effect"),
                        "eligibility": "candidate_pool_member",
                        "applicability": "generated_from_current_observation",
                        "behavior_metadata": metadata,
                        "action": action})
                writer.emit("cpu.dynamic_candidate_pool", {
                    "added": candidates, "removed_candidate_keys": removed_dynamic,
                    "candidate_count": len(dynamic_by_key),
                    "behavior_candidate_count": sum(key.startswith("behavior:")
                        for key in dynamic_by_key),
                    "behavior_candidates": [
                        {"candidate_id": self.explorer._action_id(self.explorer.candidates.index(row), row),
                         "candidate_key": key, "behavior_type": row.get("_behavior_type"),
                         "target_track_id": row.get("_behavior_target_track_id") or row.get("_entity_track_id"),
                         "objective_id": row.get("_behavior_objective_id"),
                         "objective": row.get("_behavior_objective"),
                         "current_objective_id": objective_model.get("current_id"),
                         "current_objective": current_objective_text,
                         "expected_effect": row.get("_behavior_expected_effect"),
                         "source": row.get("_behavior_source") or "cpu_opportunity",
                         "behavior_source": row.get("_behavior_source") or "cpu_opportunity",
                         "eligibility": "candidate_pool_member",
                         "applicability": "generated_from_current_observation",
                         "action": {name: value for name, value in row.items()
                             if not str(name).startswith("_")}}
                        for key, row in dynamic_by_key.items() if key.startswith("behavior:")],
                    "source_observation_id": observation.observation_id,
                }, elapsed_s=observation.t,
                    correlations={"observation_id": observation.observation_id,
                                  "scene_id": scene_id})
                for row in candidates:
                    key = str(row.get("candidate_key") or "")
                    if key.startswith("behavior:"):
                        writer.emit("behavior.lifecycle", {
                            "state": "candidate_available",
                            "behavior_type": row.get("behavior_type") or key.split(":", 2)[1],
                            "candidate_id": row.get("candidate_id"),
                            "candidate_key": key,
                            "target_track_id": row.get("track_id"),
                            "target_entity_type": row.get("entity_type"),
                            "objective": row.get("behavior_objective"),
                            "objective_id": row.get("behavior_objective_id"),
                            "expected_effect": row.get("expected_effect"),
                            "eligibility": row.get("eligibility"),
                            "applicability": row.get("applicability"),
                            "action": row.get("action"),
                            "source": row.get("behavior_source") or "cpu_opportunity",
                            "source_observation_id": observation.observation_id,
                        }, elapsed_s=observation.t, correlations={
                            "observation_id": observation.observation_id,
                            "candidate_id": row.get("candidate_id"),
                            "scene_id": scene_id})
            self._traced_dynamic_candidate_keys = set(dynamic_by_key)
            self._traced_dynamic_candidate_sources = {
                key: row.get("_behavior_source") or "cpu_opportunity"
                for key, row in dynamic_by_key.items() if key.startswith("behavior:")}
            visual_tracking_latency_s = max(0.0, time.monotonic() - tracking_started)

        cpu_started = time.monotonic()
        controller_owned_at_observation = bool(
            self._active_generated_runtime is not None and
            not self._active_generated_runtime._closed)
        self.scene_id = current_scene_id
        cpu = await self.explorer.decide(
            observation, before_select=apply_current_context,
            before_action_selection=refresh_entity_candidates,
            select_action=not controller_owned_at_observation)
        writer = getattr(self, "trace_writer", None)
        if writer is not None:
            candidate_rows = []
            score_parts = ("objective_exploitation", "exploration_bonus", "exploration",
                "controllability", "strategic_preference", "tactical_preference",
                "mechanics_preference", "causal_effect_preference", "rejection_penalty",
                "switching_cost")
            for score_row in self.explorer.last_selection_scores:
                candidate_id = str(score_row.get("candidate_id") or "")
                candidate_index = score_row.get("index")
                candidate_action = (self.explorer.candidates[candidate_index]
                    if isinstance(candidate_index, int) and
                    0 <= candidate_index < len(self.explorer.candidates) else None)
                behavior_metadata = (self.explorer._behavior_metadata(candidate_action)
                    if candidate_action is not None else {})
                is_behavior = bool(behavior_metadata.get("behavior_type") or
                    ":behavior:" in candidate_id)
                eligible = bool(score_row.get("eligible"))
                if len(candidate_rows) >= 16 and not is_behavior:
                    continue
                candidate_rows.append({
                    "candidate_id": candidate_id,
                    "candidate_key": (candidate_action or {}).get("_candidate_key"),
                    "action": candidate_action,
                    "score": score_row.get("final_score"),
                    "score_components": {key: score_row[key] for key in score_parts
                        if key in score_row},
                    "expected_effect": (self.explorer._expected_effect(candidate_action)
                        if candidate_action is not None else None),
                    "behavior_metadata": behavior_metadata,
                    "selected": candidate_id == cpu.candidate_id,
                    "eligible": eligible,
                    "eligibility_reason": score_row.get("eligibility_reason") or (
                        "included_in_cpu_ranking" if eligible else
                        "excluded_by_current_rejection_filter"),
                    "applicable": True if is_behavior else score_row.get("applicable"),
                    "applicability": ("generated_from_current_observation" if is_behavior else
                        score_row.get("applicability")),
                })
            objective_model = self.strategic_state.get("objective_model") or {}
            current_objective = next((item for item in objective_model.get("intermediate", [])
                if item.get("id") == objective_model.get("current_id")), None)
            selected_score = next((row for row in self.explorer.last_selection_scores
                if str(row.get("candidate_id")) == str(cpu.candidate_id)), None)
            selected_candidate = (self.explorer.candidates[selected_score["index"]]
                if selected_score is not None and isinstance(selected_score.get("index"), int)
                and 0 <= selected_score["index"] < len(self.explorer.candidates) else None)
            selected_behavior = (self._tactical_behavior_context
                if cpu.candidate_id == self._tactical_candidate_id else
                self.explorer._behavior_metadata(selected_candidate)
                if selected_candidate is not None else {})
            writer.emit("cpu.action_selection", {
                "observation_id": observation.observation_id,
                "candidate_id": cpu.candidate_id,
                "trial_id": cpu.candidate_trial_id,
                "selected_action": cpu.decision.plan.actions[0] if cpu.decision.plan.actions else None,
                **selected_behavior,
                "selection_rationale": ({key: selected_score[key] for key in score_parts
                    if key in selected_score} if selected_score is not None else None),
                "expected_effect": self.explorer._expected_effect(
                    cpu.decision.plan.actions[0]) if cpu.decision.plan.actions else None,
                "cpu_processing_latency_s": max(0.0, time.monotonic() - cpu_started),
                "candidate_scores": candidate_rows,
                "counterfactual_candidate_id": self.explorer.last_guidance_effect.get(
                    "counterfactual_action_id"),
                "objective_id": objective_model.get("current_id"),
                "objective": (current_objective or objective_model.get("primary", {})).get("text"),
                "scene_id": current_scene_id,
            }, elapsed_s=observation.t,
                correlations={"observation_id": observation.observation_id,
                    "candidate_id": cpu.candidate_id,
                    "trial_id": cpu.candidate_trial_id,
                    "episode_id": observation.episode_id})
            selected_behavior_type = (selected_behavior.get("behavior_type") if
                isinstance(selected_behavior, dict) else None)
            selected_candidate_key = (selected_candidate or {}).get("_candidate_key")
            if (selected_behavior_type or str(selected_candidate_key or "").startswith("behavior:") or
                    ":behavior:" in str(cpu.candidate_id or "")):
                writer.emit("behavior.lifecycle", {
                    "state": "selected",
                    "behavior_type": selected_behavior_type or (selected_candidate or {}).get("_behavior_type"),
                    "objective": (selected_behavior or {}).get("behavior_objective") or
                        (selected_candidate or {}).get("_behavior_objective"),
                    "objective_id": (selected_behavior or {}).get("behavior_objective_id") or
                        (selected_candidate or {}).get("_behavior_objective_id"),
                    "target_track_id": (selected_behavior or {}).get("target_id") or
                        (selected_candidate or {}).get("_behavior_target_track_id"),
                    "candidate_key": selected_candidate_key,
                    "candidate_id": cpu.candidate_id,
                    "trial_id": cpu.candidate_trial_id,
                    "action": cpu.decision.plan.actions[0] if cpu.decision.plan.actions else None,
                    "expected_effect": (selected_behavior or {}).get("expected_effect") or
                        (selected_candidate or {}).get("_behavior_expected_effect"),
                    "selection_reason": _proposal_selection_reason(cpu),
                    "observation_id": observation.observation_id,
                }, elapsed_s=observation.t, correlations={
                    "observation_id": observation.observation_id,
                    "candidate_id": cpu.candidate_id, "trial_id": cpu.candidate_trial_id,
                    "episode_id": observation.episode_id})
        assessment_signal = getattr(self.explorer, "_last_signal", None)
        if writer is not None and assessment_signal is not None:
            assessed_features = self.explorer.assessor.last_features
            feature_source_matches = bool(assessed_features is not None and
                assessment_signal.new_evidence and
                assessed_features.source_episode_id in (None, observation.episode_id) and
                assessed_features.source_frame_id == assessment_signal.source_frame_id and
                assessed_features.source_capture_monotonic_s is not None and
                abs(assessed_features.source_capture_monotonic_s -
                    assessment_signal.measured_at_monotonic_s) <= 1e-6)
            writer.emit("cpu.visual_assessment", {
                "state": "assessed" if feature_source_matches else "unavailable",
                "observation_id": assessment_signal.observation_id,
                "source_observation_id": observation.observation_id,
                "source_frame_id": assessment_signal.source_frame_id,
                "source_capture_timestamp_monotonic_s": assessment_signal.measured_at_monotonic_s,
                "episode_id": observation.episode_id,
                "new_evidence": bool(assessment_signal.new_evidence),
                "confidence": assessment_signal.confidence,
                "stagnated": assessment_signal.stagnated,
                "visual_change": assessment_signal.visual_change,
                "evidence": list(assessment_signal.evidence[:8]),
                "features": ({
                    "difference": assessed_features.difference,
                    "changed_fraction": assessed_features.changed_fraction,
                    "motion_x": assessed_features.motion_x,
                    "motion_y": assessed_features.motion_y,
                    "novelty": assessed_features.novelty,
                    "scene_change": assessed_features.scene_change,
                    "static": assessed_features.static,
                    "repetitive": assessed_features.repetitive,
                } if feature_source_matches else None),
            }, elapsed_s=observation.t,
                correlations={"observation_id": observation.observation_id,
                    "frame_id": assessment_signal.source_frame_id,
                    "episode_id": observation.episode_id})
        if writer is not None:
            for record in self.explorer._knowledge_events[-16:]:
                event_id = str(record.get("event_id") or "")
                if not event_id or event_id in self._published_explorer_knowledge_ids:
                    continue
                self._published_explorer_knowledge_ids.add(event_id)
                kind = str(record.get("kind", "knowledge"))
                event_type = ("learning.context_reused" if kind == "context_knowledge_reused" else
                    "learning.context_invalidated" if kind == "context_knowledge_invalidated" else
                    "learning.scene_transition" if kind == "scene_transition" else
                    "learning.action_trial")
                writer.emit(event_type, dict(record), elapsed_s=observation.t,
                    correlations={"observation_id": observation.observation_id,
                        "trial_id": record.get("trial_id"), "candidate_id": record.get("candidate_id")})
            if len(self._published_explorer_knowledge_ids) > 2048:
                self._published_explorer_knowledge_ids = set(
                    list(self._published_explorer_knowledge_ids)[-1024:])
        if not controller_owned_at_observation:
            self._schedule_mechanics_experiment(observation, current_scene_id)
        if self.capabilities.tactical_vlm:
            score_rows = self.explorer.last_selection_scores
            if controller_owned_at_observation:
                self._tactical_last_cpu_choice = cpu.candidate_id
            elif score_rows:
                baseline = max(score_rows, key=lambda row: float(row.get("final_score", 0.0)) -
                    float(row.get("tactical_preference", 0.0)))
                self._tactical_last_cpu_choice = str(baseline.get("candidate_id"))
            else:
                self._tactical_last_cpu_choice = None
            self._tactical_last_changed_decision = bool(self._tactical_candidate_id and
                cpu.candidate_id == self._tactical_candidate_id and
                self._tactical_last_cpu_choice != cpu.candidate_id)
            self._submit_tactical_request(observation, cpu, current_scene_id,
                cpu_preferred_candidate_id=self._tactical_last_cpu_choice)
        cpu_completed = time.monotonic()
        cpu_decision_latency_s = cpu_completed - cpu_started
        action_effect_processing_started = cpu_completed
        penalty_effect = dict(self.explorer.last_penalty_effect)
        if penalty_effect.get("selection_changed"):
            self.metrics["penalty_selection_changes"] += 1
            if self.rejection_feedback.events:
                self.metrics["rejection_selection_changes"] += 1
                rejection_events = list(self.rejection_feedback.events)
                selection_record = {"observation_id": observation.observation_id,
                    "selected_candidate_id": penalty_effect.get("selected_action_id"),
                    "counterfactual_candidate_id": penalty_effect.get("counterfactual_action_id"),
                    "cue_observation_ids": [event.get("cue_observation_id")
                        for event in rejection_events],
                    "physical_dispatch_ids": [event.get("physical_dispatch_id")
                        for event in rejection_events],
                    "causal_dispatch_ids": list(dict.fromkeys(
                        dispatch_id for event in rejection_events
                        for dispatch_id in (event.get("causal_dispatch_ids") or
                            ([event.get("physical_dispatch_id")]
                             if event.get("physical_dispatch_id") else [])))),
                    "attribution_kinds": sorted({str(event.get("attribution_kind", "single_dispatch"))
                        for event in rejection_events})}
                self.metrics.setdefault("rejection_selection_events", []).append(selection_record)
                writer = getattr(self, "trace_writer", None)
                if writer is not None:
                    writer.emit("learning.rejection_selection", selection_record,
                        correlations={"observation_id": observation.observation_id}, critical=True)
        if (completed is not None and completed.generated_runtime is not None and
                completed is not self._proposal and
                completed.generated_runtime is not self._active_generated_runtime):
            await self._close_generated_runtime(completed.generated_runtime, "proposal_rejected")
        scene_changed = bool(self.explorer._last_signal and
                             "scene_change" in self.explorer._last_signal.evidence)
        action_effect = self.temporal_memory.observe(
            replace(observation, scene_id=current_scene_id),
            visual_features=self.explorer.assessor.last_features,
            require_dispatched_input=self.response_mode in {"v5.1-structured", "v6-structured", *V7_RESPONSE_MODES},
            entities=self._current_entity_evidence())
        new_effects = list(self.temporal_memory.last_batch_effects)
        current_objective_model = self.strategic_state.get("objective_model") or {}
        current_objective_id = str(current_objective_model.get("current_id") or "primary")
        for effect in new_effects:
            if not effect.actual_input or not effect.candidate_id:
                continue
            self.action_sequence_memory.record_trial(
                trial_id=effect.trial_id or effect.execution_id or "",
                candidate_id=effect.candidate_id, scene_id=effect.scene_id or current_scene_id,
                context_key=effect.context_key or "unknown",
                objective_id=effect.objective_id or current_objective_id,
                target_id=effect.target_id)
        for event in self._last_reward_events:
            if event.classification in {"beneficial", "detrimental"}:
                sequence_updates = self.action_sequence_memory.observe_outcome(
                    event_id=event.reward_event_id,
                    trial_ids=event.attributed_trial_ids, reward=event.reward)
                if sequence_updates:
                    record = {"reward_event_id": event.reward_event_id,
                        "trial_ids": list(event.attributed_trial_ids),
                        "classification": event.classification,
                        "sequence_updates": sequence_updates,
                        "objective_id": event.objective_id}
                    self.metrics.setdefault("action_sequence_learning_updates", []).append(record)
                    writer = getattr(self, "trace_writer", None)
                    if writer is not None:
                        writer.emit("learning.action_sequence", record,
                            correlations={"reward_event_id": event.reward_event_id},
                            critical=True)
        if self.capabilities.mechanics_experiments:
            trial_outcomes = {trial_id for event in self._last_reward_events
                for trial_id in event.attributed_trial_ids}
            for effect in new_effects:
                trial_id = effect.trial_id or effect.execution_id
                if effect.actual_input and effect.assessment in {"changed", "stagnant"} and trial_id not in trial_outcomes:
                    self._emit_v81_event("action_effect_uncertain", observation,
                        current_scene_id, (f"candidate={effect.candidate_id}",
                            f"trial={trial_id}", f"visual_effect={effect.assessment}"))
        if self.response_mode == "v8.1f-coaching":
            self.tactical_memory.observe_effects(new_effects, scene_id=current_scene_id)
            self.metrics["tactical_memory_effect_updates"] += sum(
                bool(effect.actual_input) for effect in new_effects)
        self.rejection_feedback.scene_changed(current_scene_id)
        recognition_started = time.monotonic()
        visual_matches = (self.visual_knowledge.recognize(observation.visual_frame or observation.screenshot_path,
                          scene_id=current_scene_id)
                          if (self.response_mode == "v8.1-coaching" or self.response_mode in V81_MINIMAL_MODES)
                          and (observation.visual_frame is not None or observation.screenshot_path) else [])
        source_frame_id = getattr(observation.visual_frame, "frame_id", None)
        source_capture_s = getattr(observation.visual_frame, "captured_at_monotonic_s",
                                   observation.captured_at_monotonic_s)
        for match in visual_matches:
            # The signature's observation_id identifies where its template was
            # learned. Keep the current recognition source separately.
            match.setdefault("source_observation_id", observation.observation_id)
            match.setdefault("source_frame_id", source_frame_id)
            match.setdefault("source_capture_s", source_capture_s)
            match.setdefault("source_episode_id", observation.episode_id)
            match.setdefault("source_timestamp_uncertain",
                             observation.capture_timestamp_uncertain)
            match.setdefault("source_screenshot", str(observation.screenshot_archive_path or
                observation.screenshot_path or "") or None)
        recognition_completed = time.monotonic()
        action_effect_processing_completed = recognition_started
        controls = getattr(getattr(getattr(self._game, "player", None), "controls", None), "allowed_keys", ())
        lifecycle_keys = getattr(getattr(getattr(self._game, "player", None), "controls", None), "lifecycle_keys", ())
        allow_mouse = bool(getattr(getattr(getattr(self._game, "player", None), "controls", None), "allow_clicks", True))
        viewport = (int(getattr(self._game, "width", 1280)), int(getattr(self._game, "height", 720)))
        self.metrics["visual_signatures_recognized"] += len(visual_matches)
        writer = getattr(self, "trace_writer", None)
        for match in visual_matches:
            chain_event = {"phase": "signature_matched", "signature_id": match.get("signature_id"),
                "kind": match.get("kind"), "label": match.get("label"),
                "source_observation_id": match.get("observation_id"),
                "observation_id": observation.observation_id,
                "scene_id": current_scene_id, "similarity": match.get("similarity"),
                "confidence": match.get("confidence"), "region": match.get("region")}
            self.metrics.setdefault("lifecycle_evidence_chain", []).append(chain_event)
            if writer is not None:
                writer.emit("visual.signature_match", chain_event, elapsed_s=observation.t,
                    correlations={"observation_id": observation.observation_id,
                        "signature_id": str(match.get("signature_id") or "")})
        active_scores = [float(match.get("similarity", 1.0)) * float(match.get("confidence", 0.0))
            for match in visual_matches if match.get("kind") == "lifecycle" and
            normalize_lifecycle_label(match.get("label")) == "active"]
        competing_scores = [float(match.get("similarity", 1.0)) * float(match.get("confidence", 0.0))
            for match in visual_matches if match.get("kind") == "lifecycle" and
            normalize_lifecycle_label(match.get("label")) not in {None, "active", "uncertain"}]
        positive_gameplay = bool(active_scores and (not competing_scores or
            max(active_scores) - max(competing_scores) >= self.lifecycle_manager.LIFECYCLE_CONFLICT_MARGIN))
        lifecycle_state_before = self.lifecycle_manager.state
        lifecycle_decision = self.lifecycle_manager.observe(
            observation, features=self.explorer.assessor.last_features,
            visual_matches=visual_matches,
            public_instructions=str(getattr(self.explorer, "public_brief", "")),
            allowed_keys=controls, lifecycle_keys=lifecycle_keys, allow_mouse=allow_mouse,
            viewport=viewport, scene_id=current_scene_id,
            positive_gameplay_evidence=positive_gameplay)
        self._advance_lifecycle_entry_objective(
            observation, previous_state=lifecycle_state_before,
            current_state=lifecycle_decision.state,
            transition=lifecycle_decision.transition,
            evidence=lifecycle_decision.evidence)
        source_recognition = lifecycle_decision.source_recognition
        if source_recognition is not None:
            source_capture = source_recognition.get("source_capture_monotonic_s")
            current_capture = observation.captured_at_monotonic_s
            source_age = (max(0.0, float(current_capture) - float(source_capture))
                if current_capture is not None and source_capture is not None else None)
            source_elapsed = (max(0.0, observation.t - source_age)
                if source_age is not None else observation.t)
            source_id = source_recognition.get("source_observation_id")
            if source_recognition.get("evidence_type") == "numeric_indicator":
                numeric_value = (source_recognition.get("numeric_indicator") or {}).get("value")
                applied_to_current = bool(lifecycle_decision.state == "active" and
                    any(f"source-grounded numeric indicator {numeric_value}" in item
                        for item in lifecycle_decision.evidence))
            else:
                applied_to_current = bool(
                    lifecycle_decision.state == source_recognition.get("state") and
                    any(f"ocr:{source_recognition.get('state')}:{source_id}" in item
                        for item in lifecycle_decision.evidence))
            source_event = {**source_recognition,
                "recognition_method": "local_ocr",
                "applied_to_current_state": applied_to_current,
                "current_observation_id": observation.observation_id,
                "current_state": lifecycle_decision.state,
                "source_age_at_processing_s": source_age}
            if source_recognition.get("evidence_type") == "numeric_indicator":
                source_event["lifecycle_assessment_evidence"] = list(
                    lifecycle_decision.evidence[-4:])
            source_screenshot = source_event.get("source_screenshot")
            if writer is not None and source_screenshot:
                source_path = Path(source_screenshot)
                if source_path.is_file():
                    try:
                        source_event["source_screenshot"] = writer.archive_screenshot(source_path)
                    except OSError:
                        logger.debug("could not retain lifecycle OCR source frame: %s", source_path)
            self.metrics.setdefault("lifecycle_source_recognitions", []).append(source_event)
            if writer is not None:
                writer.emit("lifecycle.source_recognition", source_event,
                    elapsed_s=source_elapsed,
                    correlations={"observation_id": str(source_id or ""),
                        "frame_id": str(source_recognition.get("source_frame_id") or ""),
                        "episode_id": str(source_recognition.get("source_episode_id") or "")},
                    critical=True)
        if (lifecycle_decision.transition or positive_gameplay or visual_matches or
                lifecycle_decision.state != "active"):
            lifecycle_event = {"phase": "lifecycle_evaluated",
                "observation_id": observation.observation_id,
                "source_episode_id": observation.episode_id,
                "source_frame_id": source_frame_id,
                "source_capture_monotonic_s": source_capture_s,
                "source_timestamp_uncertain": bool(
                    getattr(observation.visual_frame, "capture_timestamp_uncertain",
                            observation.capture_timestamp_uncertain)),
                "scene_id": current_scene_id, "previous_state": lifecycle_state_before,
                "state": lifecycle_decision.state, "transition": lifecycle_decision.transition,
                "positive_gameplay_evidence": positive_gameplay,
                "confirmation_gates": copy.deepcopy(
                    lifecycle_decision.confirmation_gates or {}),
                "visual_signature_ids": [match.get("signature_id") for match in visual_matches],
                "evidence": list(lifecycle_decision.evidence),
                "action": lifecycle_decision.action,
                "control_required": lifecycle_decision.control_required}
            self.metrics.setdefault("lifecycle_evidence_chain", []).append(lifecycle_event)
            if writer is not None:
                writer.emit("lifecycle.evidence", lifecycle_event, elapsed_s=observation.t,
                    correlations={"observation_id": observation.observation_id}, critical=True)
        self.metrics["lifecycle"] = copy.deepcopy(self.lifecycle_manager.metrics)
        rejection_signatures = [item for item in visual_matches if item.get("kind") == "rejection"]
        rejection_signature = rejection_signatures[0] if rejection_signatures else None
        ocr_source = self.lifecycle_manager._text_source
        cue_observation_id = (rejection_signature.get("source_observation_id")
            if rejection_signature else getattr(ocr_source, "observation_id", None)
            or observation.observation_id)
        cue_frame_id = (rejection_signature.get("source_frame_id") if rejection_signature else
                        getattr(ocr_source, "frame_id", None) if cue_observation_id != observation.observation_id else
                        source_frame_id)
        cue_capture_s = (rejection_signature.get("source_capture_s") if rejection_signature else
                         getattr(ocr_source, "captured_at_monotonic_s", None)
                         if cue_observation_id != observation.observation_id else source_capture_s)
        cue_game_time_s = (getattr(ocr_source, "elapsed_gameplay_s", None)
            if cue_observation_id != observation.observation_id else observation.t)
        cue_timestamp_uncertain = (bool(rejection_signature.get("source_timestamp_uncertain"))
            if rejection_signature else bool(getattr(ocr_source, "capture_timestamp_uncertain",
                observation.capture_timestamp_uncertain)))
        cue_scene_id = (current_scene_id if rejection_signature else
                        getattr(ocr_source, "scene_id", None) if cue_observation_id != observation.observation_id else
                        current_scene_id)
        cue_id, cue_onset = self.rejection_feedback.begin_frame(
            text=self.lifecycle_manager._text, visual_rejection=rejection_signature)
        if cue_id and cue_onset:
            cue_record = {"cue_id": cue_id, "observation_id": cue_observation_id,
                "frame_id": cue_frame_id,
                "captured_at_monotonic_s": cue_capture_s,
                "capture_timestamp_uncertain": cue_timestamp_uncertain,
                "screenshot": ((rejection_signature or {}).get("source_screenshot") or
                    getattr(ocr_source, "screenshot_reference", None) or
                    str(observation.screenshot_archive_path or observation.screenshot_path)),
                "scene_id": cue_scene_id,
                "visual_signature_id": (rejection_signature or {}).get("signature_id"),
                "meaning": (rejection_signature or {}).get("meaning") or self.lifecycle_manager._text,
                "source": "visual_finding" if rejection_signature else "ocr_text"}
            self.metrics.setdefault("rejection_cue_events", []).append(cue_record)
            writer = getattr(self, "trace_writer", None)
            if writer is not None:
                writer.emit("perception.action_rejection_cue", cue_record,
                    elapsed_s=(getattr(ocr_source, "elapsed_gameplay_s", None)
                        if cue_observation_id != observation.observation_id else observation.t),
                    correlations={"observation_id": observation.observation_id,
                        "cue_observation_id": str(cue_observation_id or ""),
                        "frame_id": str(cue_frame_id) if cue_frame_id is not None else ""})
        input_actions = causal_dispatched_actions(observation, viewport=viewport)
        capture = observation.captured_at_monotonic_s
        if self.rejection_feedback.enabled and capture is not None:
            for item in input_actions:
                item["scene_id"] = item.get("scene_id") or previous_scene_id
            self._rejection_dispatch_history = [
                item for item in (*self._rejection_dispatch_history, *input_actions)
                if item["dispatch_monotonic_s"] >= capture - 10.0
            ][-256:]
        attribution_candidates: dict[str, tuple[dict[str, Any], float, Any]] = {}
        # OCR/screencast time uncertainty is diagnostic evidence, not a safe
        # causal boundary. Keep the cue for inspection but never penalize an
        # action based on an uncertain ordering.
        causal_capture_s = cue_capture_s if not cue_timestamp_uncertain else None
        causal_game_time_s = cue_game_time_s if cue_timestamp_uncertain else None
        causal_boundary_valid = (causal_capture_s is not None or
            (causal_game_time_s is not None and cue_frame_id is not None))
        if rejection_signature and causal_boundary_valid:
            for matched_signature in rejection_signatures:
                hints = self.visual_knowledge.action_hints(matched_signature)
                if matched_signature.get('associated_action') and matched_signature['associated_action'] not in hints:
                    hints.insert(0, matched_signature['associated_action'])
                for hint in hints:
                    candidate_signature = {**matched_signature, 'associated_action': hint}
                    eligible = collect_eligible_dispatches(
                        self._rejection_dispatch_history, captured_at_monotonic_s=causal_capture_s,
                        scene_id=cue_scene_id, visual_rejection=candidate_signature,
                        viewport=viewport, captured_at_game_time_s=causal_game_time_s)
                    for dispatch in eligible:
                        attribution_candidates[dispatch.get("physical_dispatch_id") or
                            repr(sorted(dispatch.items()))] = (dispatch, 0.95, candidate_signature)
        elif causal_boundary_valid:
            eligible = collect_eligible_dispatches(
                self._rejection_dispatch_history, captured_at_monotonic_s=causal_capture_s,
                scene_id=cue_scene_id, visual_rejection=None, viewport=viewport,
                captured_at_game_time_s=causal_game_time_s)
            for dispatch in eligible:
                attribution_candidates[dispatch.get("physical_dispatch_id") or
                    repr(sorted(dispatch.items()))] = (dispatch, 0.95, None)
        # Union matches across all hints before deciding uniqueness. A macro may
        # contain several physical actions under one parent execution ID.
        if len(attribution_candidates) == 1:
            causal_action, attribution_confidence, chosen_signature = next(
                iter(attribution_candidates.values()))
            if chosen_signature is not None:
                rejection_signature = chosen_signature
        elif attribution_candidates:
            candidate_rows = list(attribution_candidates.values())
            action, confidence = select_causal_action_identity(
                [row[0] for row in candidate_rows],
                captured_at_monotonic_s=causal_capture_s,
                captured_at_game_time_s=causal_game_time_s,
                max_age_s=2.0, scene_id=cue_scene_id, viewport=viewport)
            if action is not None:
                causal_action, attribution_confidence = action, confidence
                signatures = [row[2] for row in candidate_rows if row[2] is not None]
                if signatures and all(item == signatures[0] for item in signatures):
                    rejection_signature = signatures[0]
            else:
                causal_action, attribution_confidence = None, 0.0
        else:
            causal_action, attribution_confidence = None, 0.0
        if self.rejection_feedback.enabled and cue_id and cue_onset and causal_action is None:
            self.metrics["unattributed_rejection_cues"] += 1
            candidate_dispatch_ids = [dispatch_id for dispatch_id in attribution_candidates]
            self._ambiguous_rejections = [*self._ambiguous_rejections[-7:], {
                "cue": cue_id, "observation_id": observation.observation_id,
                "scene_id": current_scene_id, "candidate_dispatches": [
                    item.get("physical_dispatch_id") for item in self._rejection_dispatch_history
                    if not candidate_dispatch_ids or item.get("physical_dispatch_id") in candidate_dispatch_ids]}]
            writer = getattr(self, "trace_writer", None)
            if writer is not None:
                writer.emit("learning.rejection_unattributed", {
                    "cue_id": cue_id, "observation_id": observation.observation_id,
                    "scene_id": current_scene_id,
                    "candidate_physical_dispatch_ids": [item.get("physical_dispatch_id")
                        for item in self._rejection_dispatch_history
                        if not candidate_dispatch_ids or
                           item.get("physical_dispatch_id") in candidate_dispatch_ids],
                }, elapsed_s=observation.t,
                    correlations={"observation_id": observation.observation_id})
        if cue_id and cue_onset and causal_action is not None:
            action_record = dict(causal_action)
            rejection = self.rejection_feedback.observe(
                self.lifecycle_manager._text, action_record, scene_id=cue_scene_id or current_scene_id,
                now=time.monotonic(), confirmed_dispatch=bool(causal_action.get("dispatches")),
                visual_rejection=rejection_signature,
                observation_id=cue_observation_id,
                execution_id=str(causal_action.get("execution_id") or "") or None,
                physical_dispatch_id=causal_action.get("physical_dispatch_id"),
                certainty=attribution_confidence, viewport=viewport, cue_onset=cue_onset)
            if rejection:
                rejection["visual_region"] = (rejection_signature.get("region")
                    if rejection_signature else None)
                rejection["target_signature"] = rejection_signature.get("signature_id") if rejection_signature else None
                rejection["cue_observation_id"] = cue_observation_id
                rejection["physical_dispatch_id"] = causal_action.get("physical_dispatch_id")
                rejection["execution_id"] = causal_action.get("execution_id")
                rejection["attribution_kind"] = causal_action.get("attribution_kind", "single_dispatch")
                rejection["causal_dispatch_ids"] = causal_action.get("causal_dispatch_ids") or (
                    [causal_action.get("physical_dispatch_id")]
                    if causal_action.get("physical_dispatch_id") else [])
                rejection["canonical_action"] = causal_action.get("identity")
                rejection["target_region"] = causal_action.get("target_region")
                writer = getattr(self, "trace_writer", None)
                if writer is not None:
                    writer.emit("learning.rejection_attributed", rejection,
                        elapsed_s=observation.t,
                        correlations={"observation_id": observation.observation_id,
                            "execution_id": rejection.get("execution_id")}, critical=True)
                self.metrics["action_rejections"] += 1
                if rejection["count"] > 1:
                    self.metrics["repeated_rejected_actions"] += 1
                self.learned_rejections.append(rejection)
                rejection["observation_id"] = observation.observation_id
                self.learned_rejections = self.learned_rejections[-24:]
                self.metrics["learned_constraints"] = copy.deepcopy(self.learned_rejections)
                self._emit_v81_event("action_rejection", observation, current_scene_id,
                    ("explicit visual rejection", rejection["text"],
                     f"candidate={rejection.get('candidate_id') or rejection['action_identity']}",
                     f"target={rejection['target_region']}"))
        for effect in new_effects:
            if not effect.actual_input or not effect.candidate_id:
                continue
            self.metrics["action_effect_samples"] += 1
            if effect.assessment == "stagnant":
                self.metrics["unchanged_action_effects"] += 1
                if len(self._ineffective_penalties(
                        current_scene_id,
                        self.explorer._context_key(self.explorer.assessor.last_features))):
                    self.metrics["repeated_ineffective_action_effects"] += 1

        lifecycle_rejection_completed = time.monotonic()
        arbitration_started = lifecycle_rejection_completed

        recovery_gate_reason = "no_recovery_proposal"
        def recovery_applicable(proposal):
            nonlocal recovery_gate_reason
            request = proposal.request
            state = self.lifecycle_manager.recovery_context_state
            if (not self.lifecycle_enabled or request.request_type != "lifecycle_recovery" or
                    not (proposal.staged_strategic_update or {}).get("lifecycle_recovery_intent") or
                    state not in {"title", "overlay", "failure", "success", "recovery"} or
                    request.episode_id != observation.episode_id or
                    request.source_scene_id != current_scene_id or
                    request.lifecycle_state != state):
                recovery_gate_reason = "episode_scene_or_semantic_state_mismatch"
                return False
            key = self.lifecycle_manager._evidence_key
            evidence_matches = _lifecycle_recovery_evidence_matches(
                requested_key=request.lifecycle_evidence_key, current_key=key,
                requested_state=request.lifecycle_state,
                current_state=lifecycle_decision.state,
                current_evidence=lifecycle_decision.evidence,
                visual_matches=visual_matches,
                current_observation_id=observation.observation_id)
            if not evidence_matches:
                recovery_gate_reason = "current_semantic_state_evidence_mismatch"
                return False
            commands = getattr(proposal.action_program, "actions", ()) if proposal.action_program else ()
            transition_program = any((command.get("action") if isinstance(command, dict) else None)
                in {"press_key", "press_keys", "set_keys", "click", "click_hold", "drag"}
                for command in commands)
            findings = (proposal.staged_strategic_update or {}).get("visual_findings", ())
            transition_finding = any(item.get("kind") == "lifecycle" and
                item.get("associated_action") for item in findings if isinstance(item, dict))
            immediate_transition = bool(proposal.immediate_action and
                self.lifecycle_manager._pending_action is not None)
            if not (transition_program or transition_finding or immediate_transition):
                recovery_gate_reason = "no_validated_transition_action"
                return False
            current_evidence = self.lifecycle_manager._pending_action is not None or bool(
                self.lifecycle_manager._text or any(
                    match.get("kind") == "lifecycle" and match.get("label") == state
                    for match in visual_matches))
            if not current_evidence:
                recovery_gate_reason = "current_lifecycle_evidence_missing"
                return False
            recovery_gate_reason = "applicable"
            return True

        def recovery_program_continuation_applicable(proposal):
            """Keep an already-authorized recovery macro owned through execution.

            Dispatching a recovery program changes the lifecycle manager's state to
            ``recovery`` while the proposal still names the state in which it was
            authorized (for example, ``title``). Requiring fresh title evidence on
            every decision therefore releases the macro immediately after its first
            dispatch. Activation is evidence-gated by ``recovery_applicable``; while
            the executor owns the program, retain that ownership until its terminal
            event, scene/episode change, confirmed gameplay, or normal applicability
            checks terminate it.
            """
            request = proposal.request
            return bool(
                self.lifecycle_manager.recovery_program_running
                and self.lifecycle_manager.recovery_context_state in {
                    "recovery", request.lifecycle_state
                }
                and request.request_type == "lifecycle_recovery"
                and (proposal.staged_strategic_update or {}).get("lifecycle_recovery_intent")
                and request.episode_id == observation.episode_id
                and request.source_scene_id == current_scene_id
                and lifecycle_decision.state != "active"
            )

        strategic_recovery = bool(completed and recovery_applicable(completed))
        immediate_used = False
        selected_plan = cpu.decision.plan
        completed_is_recovery = bool(completed and
            (completed.staged_strategic_update or {}).get("lifecycle_recovery_intent"))
        if completed_is_recovery:
            writer = getattr(self, "trace_writer", None)
            if writer is not None:
                writer.emit("lifecycle.recovery_arbitration", {
                    "request_id": completed.request.request_id,
                    "source_observation_id": completed.request.observation_id,
                    "current_observation_id": observation.observation_id,
                    "requested_state": completed.request.lifecycle_state,
                    "current_state": self.lifecycle_manager.recovery_context_state,
                    "accepted": strategic_recovery,
                    "reason": recovery_gate_reason,
                }, elapsed_s=observation.t,
                    correlations={"request_id": completed.request.request_id,
                        "observation_id": observation.observation_id,
                        "episode_id": observation.episode_id})
        recovery_context_valid = not completed_is_recovery or strategic_recovery
        immediate = completed if recovery_context_valid else None
        if completed is not None and completed.response_mode in {"macro", "cpu"} and not strategic_recovery:
            immediate = None
        if immediate is not None and immediate.immediate_action is not None:
            validity_now = time.monotonic()
            immediate_valid = immediate.is_valid_for(observation, validity_now)
            native_failures = (
                self._applicability_failures(immediate, observation)
                if immediate_valid and immediate.response_mode == "native-qwen" else [])
            grounded_recovery = strategic_recovery and any(
                normalize_lifecycle_label(match.get("label")) == lifecycle_decision.state and
                match.get("observation_id") == immediate.request.observation_id and
                match.get("associated_action") for match in visual_matches)
            coordinate_recovery = strategic_recovery and immediate.immediate_action.get("action") in {
                "click", "click_hold", "mouse_move", "drag"}
            if (immediate_valid and not native_failures and (grounded_recovery or
                    not coordinate_recovery and self._compatible(
                    immediate.immediate_action, observation))):
                selected_plan = ActionPlan([immediate.immediate_action])
                self.explorer.discard_pending_outcome()
                immediate_used = True
                self.metrics["immediate_overrides"] += 1
                if immediate.response_mode == "native-qwen":
                    self.metrics["native_actions_accepted"] += 1
            else:
                self.metrics["proposals_rejected"] += 1
                self.metrics["immediate_rejections"] += 1
                if immediate.response_mode == "native-qwen":
                    self.metrics["native_actions_rejected"] += 1
                age = time.monotonic() - immediate.request.observation_monotonic_s
                if (age > immediate.max_observation_age_s or
                        time.monotonic() > immediate.request.deadline_monotonic_s):
                    self.metrics["proposal_expirations"] += 1
                    self._record_rejection("immediate_action_expired")
                else:
                    reason = ("native_action_context_invalid:" + ",".join(native_failures)
                              if native_failures else "immediate_action_incompatible")
                    self._record_rejection(reason)

        macro_proposal = None
        if completed is not None and completed.action_program is not None:
            if self.response_mode in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES}:
                self.metrics["macro_acceptance_attempts"] += 1
            validity_now = time.monotonic()
            program_provenance_failures = list(completed.action_program_provenance_failures(
                observation, validity_now, scene_id=current_scene_id))
            if not recovery_context_valid:
                program_provenance_failures.append("recovery_intent_not_applicable")
            provenance_valid = not program_provenance_failures
            applicability_failures = self._applicability_failures(completed, observation)
            if provenance_valid and not applicability_failures:
                macro_proposal = completed
            else:
                age = validity_now - completed.request.observation_monotonic_s
                if age > completed.action_program.max_observation_age_s:
                    self._record_rejection("macro_expired")
                    terminal_state = "expired"
                else:
                    self.metrics["macro_scene_invalidations"] += 1
                    self._record_rejection("macro_scene_or_episode_invalid")
                    terminal_state = "rejected"
                self.metrics["applicability_rejections"] += 1
                terminal_recorded = self._record_macro_terminal(
                    completed, state=terminal_state,
                    reason=("program_provenance_failed:" + ",".join(program_provenance_failures)
                            if not provenance_valid
                            else "applicability_conditions_failed"))
                if terminal_recorded:
                    self.metrics["macro_events"][-1].update({
                        "age_s": round(age, 4),
                        "max_age_s": completed.action_program.max_observation_age_s,
                        "failed_conditions": [*program_provenance_failures, *applicability_failures],
                    })
                if applicability_failures:
                    self._record_rejection("macro_applicability_conditions_failed")

        controller_release_inputs = False
        controller_terminated_this_decision = False
        active_before_arbitration = self._active_generated_runtime
        preserve_active_controller = False
        if (completed is not None and self.response_mode in {"v6-structured", *V7_RESPONSE_MODES}
                and recovery_context_valid
                and self._lifecycle_macro_proposal is None
                and (not lifecycle_decision.control_required or strategic_recovery)):
            controller_decision = completed.controller_decision
            if controller_decision == "continue" and active_before_arbitration is not None:
                preserve_active_controller = True
            elif controller_decision == "terminate":
                directive_applied, _ = await self._apply_controller_termination_directive(
                    completed, observation, current_scene_id)
                if not directive_applied:
                    preserve_active_controller = active_before_arbitration is not None
                else:
                    controller_release_inputs = True
                    controller_terminated_this_decision = True
            elif (controller_decision == "replace"
                    and not self.lifecycle_manager.recovery_program_running):
                spec, runtime = completed.generated_controller, completed.generated_runtime
                rejection = await self._queue_controller_replacement(
                    completed, observation, current_scene_id)
                if rejection is None:
                    self.metrics["controller_events"].append({
                        "controller_id": runtime.controller_id, "proposal_id": completed.proposal_id,
                        "state": "activation_initializing", "observation_id": observation.observation_id,
                    })
                    preserve_active_controller = active_before_arbitration is not None
                else:
                    if runtime is not None:
                        await self._close_generated_runtime(runtime, "activation_rejected")
                    self.metrics["controllers_rejected"] += 1
                    self.metrics["controller_directives_rejected"] += 1
                    self.metrics["controller_events"].append({
                        "controller_id": runtime.controller_id if runtime else None,
                        "proposal_id": completed.proposal_id, "state": "rejected",
                        "directive": "replace",
                        "reason": rejection or "invalid_replacement",
                        "age_s": round(time.monotonic() - completed.request.observation_monotonic_s, 4),
                        "preserved_controller_id": (active_before_arbitration.controller_id
                            if active_before_arbitration is not None else None),
                    })
                    self._record_rejection(f"controller_replacement_{rejection or 'invalid'}")
                    preserve_active_controller = active_before_arbitration is not None
                    if runtime is None:
                        self._record_rejection("generated_controller_activation_rejected")
        pending_activation = self._pending_controller_activation
        if pending_activation is not None and self.lifecycle_enabled:
            pending_recovery = pending_activation[2].request.lifecycle_state not in (None, "active")
            if (self._lifecycle_macro_proposal is not None
                    or (lifecycle_decision.control_required or pending_recovery)
                    and not recovery_applicable(pending_activation[2])):
                await self._discard_pending_activation("lifecycle_context_changed")
        activated_now = await self._finish_pending_activation(observation, current_scene_id)
        controller_just_activated = False
        if activated_now:
            # The runner applies release_inputs immediately after this proposal.
            # Defer the first controller decision until the next observation so it
            # sees an observation captured with a clean held-input state.
            controller_release_inputs = True
            controller_just_activated = True
            preserve_active_controller = False
            if immediate_used:
                self.metrics.setdefault("immediate_events", []).append({
                    "proposal_id": completed.proposal_id if completed else None,
                    "state": "suppressed", "reason": "suppressed_by_controller_activation",
                })
                immediate_used = False
            if macro_proposal is not None:
                self._record_macro_terminal(
                    macro_proposal, state="rejected",
                    reason="suppressed_by_controller_activation")
                macro_proposal = None
        if preserve_active_controller:
            # A failed replacement or explicit continue cannot leak a macro/immediate
            # action into the active controller's exclusive ownership interval.
            immediate_used = False
            if macro_proposal is not None:
                self._record_macro_terminal(
                    macro_proposal, state="rejected",
                    reason="suppressed_by_active_controller")
            macro_proposal = None

        generated_controller_id = None
        generated_result = None
        generated_decision_latency_s = 0.0
        active_runtime = self._active_generated_runtime
        active_spec = self._active_generated_spec
        if active_runtime is not None and active_spec is not None and controller_just_activated:
            generated_controller_id = active_runtime.controller_id
            self.explorer.discard_pending_outcome()
            selected_plan = ActionPlan.empty()
            self.last_trace["controller_activation_input_reset"] = True
        elif active_runtime is not None and active_spec is not None:
            age = time.monotonic() - (self._active_generated_started_s or time.monotonic())
            stop_reason = None
            if age >= min(active_spec.max_lifetime_s, self.controller_max_lifetime_s):
                stop_reason = "lifetime_limit"
            elif (self.execution_progress_tracker.records.get(active_runtime.controller_id) is not None and
                    self.execution_progress_tracker.records[active_runtime.controller_id].decision == "complete"):
                stop_reason = "objective_condition_completed"
            elif (self.execution_progress_tracker.records.get(active_runtime.controller_id) is not None and
                    self.execution_progress_tracker.records[active_runtime.controller_id].decision in {"interrupt", "reconsider"}):
                stop_reason = self._pending_execution_interrupt_reason or "objective_progress_reconsidered"
            elif active_spec.scene_dependent and active_runtime._context is not None and (
                    current_scene_id != getattr(self, "_active_generated_scene_id", current_scene_id)):
                stop_reason = "scene_changed"
            elif self._applicability_failures(
                    self._active_generated_proposal, observation, phase="ongoing") if getattr(
                        self, "_active_generated_proposal", None) is not None else False:
                stop_reason = "applicability_changed"
            elif (self.explorer.last_survival_signal is not None and
                    (self.explorer.last_survival_signal.health_loss or
                     self.explorer.last_survival_signal.threat_closing)):
                stop_reason = "survival_threat"
            if stop_reason:
                await self._stop_generated_controller(stop_reason)
                controller_release_inputs = True
                controller_terminated_this_decision = True
            elif not (observation.program_left_s and observation.program_left_s > 0):
                try:
                    generated_started = time.monotonic()
                    materialize = getattr(self, "_materialize_screenshot_paths", None)
                    screenshot_store = getattr(self, "_ram_screenshot_store", None)
                    screenshot_owner = f"controller:{active_runtime.controller_id}:{observation.observation_id}"
                    image_paths: list[Path] = []
                    if materialize is not None:
                        current_path = observation.screenshot_path or observation.screenshot_archive_path
                        image_paths = [Path(current_path)] if current_path else []
                        optional_paths = [Path(entry.image_path) for entry in observation.memory_context
                            if getattr(entry, "type", None) == "image" and getattr(entry, "image_path", None)]
                        optional_paths.extend(Path(path) for _, path in observation.frame_history)
                        optional_paths = [path for path in optional_paths if path.is_file() or
                            (screenshot_store is not None and screenshot_store.has(path))]
                        image_paths.extend(optional_paths)
                        if screenshot_store is not None:
                            screenshot_store.pin(tuple(image_paths), screenshot_owner)
                        if not image_paths or not await materialize(tuple(dict.fromkeys(image_paths))):
                            if screenshot_store is not None:
                                screenshot_store.release(screenshot_owner)
                            raise RuntimeError("controller observation images were not archived")
                    try:
                        generated = await active_runtime.decide(
                            observation,
                            deadline_monotonic_s=(observation.public_info or {}).get(
                                "decision_deadline_monotonic_s"))
                    finally:
                        if screenshot_store is not None:
                            screenshot_store.release(screenshot_owner)
                    if (self._active_generated_runtime is not active_runtime or
                            active_runtime._closed):
                        raise RuntimeError("controller ownership changed during its decision")
                    generated_decision_latency_s = time.monotonic() - generated_started
                    generated_result = generated
                    self.metrics["controller_decisions"] += 1
                    self.metrics["controller_decision_latency_s"].append(
                        round(generated.decision_latency_s, 6))
                    generated_controller_id = active_runtime.controller_id
                    self.explorer.discard_pending_outcome()
                    if generated.handoff_reason:
                        self.metrics["controller_events"].append({
                            "controller_id": generated_controller_id, "state": "handoff_requested",
                            "reason": generated.handoff_reason,
                            "observation_id": observation.observation_id,
                        })
                        await self._stop_generated_controller(generated.handoff_reason)
                        generated_controller_id = None
                        controller_release_inputs = True
                        controller_terminated_this_decision = True
                    elif generated.macro_program is not None and macro_proposal is None:
                        self.explorer.discard_pending_outcome()
                        selected_plan = ActionPlan.empty()
                        now = time.monotonic()
                        macro_id = uuid.uuid4().hex
                        self.metrics["macros_generated"] += 1
                        self.metrics["macro_ids"].append(macro_id)
                        self.metrics["macro_events"].append({"macro_id": macro_id,
                            "proposal_id": getattr(self._active_generated_proposal, "proposal_id", None),
                            "controller_id": active_runtime.controller_id, "state": "generated"})
                        if self.response_mode in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES}:
                            self._register_macro_compilation_attempt(macro_id,
                                getattr(self._active_generated_proposal, "proposal_id", None),
                                controller_id=active_runtime.controller_id)
                        program = replace(generated.macro_program,
                            max_observation_age_s=0.8)
                        request = StrategicRequest(
                            request_id=uuid.uuid4().hex,
                            episode_id=observation.episode_id or self._episode_id or "",
                            observation_id=observation.observation_id or str(observation.step_index),
                            observation_monotonic_s=observation.captured_at_monotonic_s or now,
                            deadline_monotonic_s=now + 2.0,
                            objective=active_spec.objective,
                            source_scene_id=current_scene_id,
                            source_scene_hash=(self.explorer.assessor.last_features.perceptual_hash
                                if self.explorer.assessor.last_features else None),
                            source_screenshot_path=str(
                                observation.screenshot_archive_path or observation.screenshot_path),
                        )
                        macro_proposal = StrategicProposal(
                            request=request, plan=ActionPlan.empty(), created_at_monotonic_s=now,
                            max_observation_age_s=0.8, guidance_max_age_s=0.8,
                            action_program=program, response_mode="macro",
                            response_reason="generated-controller macro",
                            proposal_id=uuid.uuid4().hex, macro_id=macro_id,
                            applicability_conditions={
                                "scene_id": current_scene_id,
                                "screenshot_similarity_max_distance": (
                                    0.8 if program.coordinate_sensitive else None),
                                "visual_state": "any", "held_keys": None,
                                "remaining_time_min_s": None,
                                "remaining_time_max_s": None,
                            }, context_fingerprint=request.source_scene_hash,
                            controller_id=active_runtime.controller_id,
                        )
                        self.metrics["macro_events"][-1]["proposal_id"] = macro_proposal.proposal_id
                    elif generated.actions:
                        selected_plan = ActionPlan(list(generated.actions))
                        self.last_trace["generated_controller_action"] = generated.actions[0]
                    elif generated.release_inputs:
                        selected_plan = ActionPlan.empty()
                        controller_release_inputs = True
                    else:
                        # Empty output is the GGA skip action: keep this controller's
                        # current inputs and ownership until it explicitly releases.
                        selected_plan = ActionPlan.empty()
                    if active_runtime is not None and generated_controller_id is not None:
                        progress_state = self.execution_progress_tracker.observe_progress(
                            generated_controller_id, generated.progress,
                            confidence=float(generated.confidence or 0.0), timestamp_s=time.monotonic())
                        if generated.progress is not None:
                            self.metrics["execution_objectives"].append({
                                "state": progress_state, "execution_id": generated_controller_id,
                                "progress": generated.progress, "confidence": generated.confidence,
                                "observation_id": observation.observation_id})
                        if progress_state == "interrupt":
                            controller_id = generated_controller_id
                            await self._stop_generated_controller("objective_progress_regressed")
                            self.metrics["controller_events"].append({
                                "controller_id": controller_id, "state": "progress_handoff",
                                "reason": "repeated confident objective-progress regression",
                                "observation_id": observation.observation_id})
                            generated_controller_id = None
                            controller_release_inputs = True
                            controller_terminated_this_decision = True
                        self.metrics["controller_events"].append({
                            "controller_id": generated_controller_id, "state": "decision",
                            "observation_id": observation.observation_id,
                            "progress": generated.progress, "confidence": generated.confidence,
                            "action_count": len(generated.actions),
                            "decision_latency_s": round(generated.decision_latency_s, 6),
                        })
                except (TimeoutError, asyncio.TimeoutError, Exception) as exc:
                    controller_id = active_runtime.controller_id
                    message = str(exc)
                    if (self.response_mode in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES} and
                            message.startswith("invalid controller macro:")):
                        source_proposal = self._active_generated_proposal
                        macro_id = uuid.uuid4().hex
                        self.metrics["macros_generated"] += 1
                        self.metrics["macro_ids"].append(macro_id)
                        self.metrics["macro_events"].append({"macro_id": macro_id,
                            "proposal_id": getattr(source_proposal, "proposal_id", None),
                            "controller_id": controller_id, "state": "generated"})
                        self._register_macro_compilation_attempt(macro_id,
                            getattr(source_proposal, "proposal_id", None),
                            controller_id=controller_id)
                        if source_proposal is not None:
                            self._record_runtime_macro_compilation(
                                replace(source_proposal, macro_id=macro_id),
                                success=False, reason=message)
                    self.metrics["controller_events"].append({
                        "controller_id": controller_id, "state": "failed",
                        "reason": f"{type(exc).__name__}: {exc}"[:400],
                        "observation_id": observation.observation_id,
                    })
                    self._record_rejection("generated_controller_decision_failed")
                    await self._stop_generated_controller("decision_failure")
                    generated_controller_id = None
                    controller_release_inputs = True
                    controller_terminated_this_decision = True
            else:
                # The generated controller's already-dispatched program still owns
                # inputs between observations. Do not leak this interval's CPU plan.
                selected_plan = ActionPlan.empty()
        if controller_terminated_this_decision:
            # Assessment, reward attribution and temporal memory have already run
            # once above. Reuse that signal and select a CPU action in this same slot.
            if macro_proposal is not None:
                self._record_macro_terminal(
                    macro_proposal, state="rejected",
                    reason="suppressed_by_controller_termination")
            macro_proposal = None
            immediate_used = False
            cpu = self.explorer.select_from_assessment(observation)
            selected_plan = cpu.decision.plan
        if not self.macro_execution_enabled:
            if macro_proposal is not None:
                self._record_macro_terminal(
                    macro_proposal, state="rejected", reason="macro_execution_disabled")
                self._record_rejection("macro_execution_disabled")
            macro_proposal = None

        if macro_proposal is not None and immediate_used:
            # An action program is the response's executable intent; do not count or
            # emit the same response's one-step action as if it also took effect.
            selected_plan = cpu.decision.plan
            immediate_used = False
            self.metrics["immediate_overrides"] = max(
                0, int(self.metrics["immediate_overrides"]) - 1
            )

        # Select the executable plan only after arbitration has resolved ownership.
        # Macro programs are dispatched by the runner; their ordinary plan must be
        # empty so a CPU/native action cannot execute alongside them.
        if controller_just_activated:
            selected_plan = ActionPlan.empty()
        elif macro_proposal is not None:
            selected_plan = ActionPlan.empty()
            immediate_used = False
        elif generated_controller_id is not None:
            selected_plan = (ActionPlan(list(generated_result.actions))
                             if generated_result is not None and generated_result.actions
                             else ActionPlan.empty())
        elif not controller_terminated_this_decision and not immediate_used:
            selected_plan = cpu.decision.plan

        lifecycle_control = lifecycle_decision.control_required
        recovery_controller = (self._active_generated_proposal is not None and
            recovery_applicable(self._active_generated_proposal) and generated_controller_id is not None)
        if recovery_controller and lifecycle_decision.recovery_failed and not controller_just_activated:
            recovery_controller = False
        recovery_macro = strategic_recovery and macro_proposal is completed and completed is not None
        recovery_immediate = strategic_recovery and immediate_used
        if self.lifecycle_manager._awaiting_transition or self.lifecycle_manager.recovery_program_running:
            recovery_macro = recovery_immediate = False
        if recovery_macro:
            recovery_macro = self.lifecycle_manager.accept_alternative(
                repr(macro_proposal.action_program.actions))
        if recovery_immediate:
            alternative = selected_plan.actions[0]
            identity = RejectionFeedback.action_identity(alternative, viewport=viewport)
            previous = RejectionFeedback.action_identity(
                self.lifecycle_manager._last_action or {}, viewport=viewport)
            recovery_immediate = identity != previous and self.lifecycle_manager.accept_alternative(identity)
        if recovery_controller and controller_just_activated:
            recovery_controller = self.lifecycle_manager.accept_alternative(
                self._active_generated_spec.source)
        active_recovery_macro = self._lifecycle_macro_proposal
        continuing_macro = bool(active_recovery_macro is not None and
            recovery_program_continuation_applicable(active_recovery_macro)
            and not self._applicability_failures(active_recovery_macro, observation, during_execution=True, phase="ongoing"))
        if active_recovery_macro is not None and not continuing_macro:
            self.lifecycle_manager.finish_recovery_program(observation)
            controller_release_inputs = True

        lifecycle_control = bool(lifecycle_control or continuing_macro or recovery_controller
                                 or recovery_macro or recovery_immediate)
        if lifecycle_control and continuing_macro:
            if macro_proposal is not None:
                self._record_macro_terminal(macro_proposal, state="rejected",
                                            reason="lifecycle_recovery_in_progress")
            macro_proposal = None
            controller_release_inputs = False
            self.explorer.discard_pending_outcome()
            selected_plan = ActionPlan.empty()
        elif lifecycle_control and (recovery_controller or recovery_macro or recovery_immediate):
            self.explorer.discard_pending_outcome()
            self._lifecycle_macro_proposal = None
            if recovery_macro:
                self._lifecycle_macro_proposal = macro_proposal
                self.lifecycle_manager.begin_recovery_program(macro_proposal.macro_id,
                    deadline=time.monotonic() + self.macro_horizon_s + 0.4, macro=True)
                controller_release_inputs = True
            elif recovery_immediate:
                self.lifecycle_manager.track_strategic_dispatch(observation, selected_plan.actions[0])
                controller_release_inputs = True
            elif controller_just_activated:
                lifetime = min(self._active_generated_spec.max_lifetime_s, self.controller_max_lifetime_s)
                self.lifecycle_manager.begin_recovery_program(generated_controller_id,
                    deadline=self._active_generated_started_s + lifetime, macro=False)
        elif lifecycle_control:
            self._lifecycle_macro_proposal = None
            # Lifecycle recovery owns this action slot. Revoke other controller
            # ownership and ask the single runner executor to release held inputs.
            if macro_proposal is not None:
                self._record_macro_terminal(macro_proposal, state="rejected",
                                            reason="lifecycle_action_priority")
                macro_proposal = None
            if generated_controller_id is not None or self._active_generated_runtime is not None:
                await self._stop_generated_controller("lifecycle_action_priority")
                generated_controller_id = None
                generated_result = None
                controller_terminated_this_decision = True
            immediate_used = False
            self.explorer.discard_pending_outcome()
            selected_plan = (ActionPlan([lifecycle_decision.action]) if lifecycle_decision.action
                             else ActionPlan.empty())
            controller_release_inputs = bool(
                controller_release_inputs or lifecycle_decision.action is not None or
                not self.last_trace.get("execution_lifecycle_owner"))

        if not lifecycle_control and (self._lifecycle_macro_proposal is not None or (
                self._active_generated_proposal is not None and
                self._active_generated_proposal.request.lifecycle_state not in (None, "active"))):
            self._lifecycle_macro_proposal = None
            await self._stop_generated_controller("lifecycle_gameplay_confirmed")
            generated_controller_id = None
            macro_proposal = None
            controller_release_inputs = True
            cpu = self.explorer.select_from_assessment(observation)
            selected_plan = cpu.decision.plan

        # Unknown lifecycle classification needs a short, executor-owned idle
        # interval to gather two animation-baseline frames. Explicit recovery,
        # active controller ownership and newly proposed macros retain priority.
        if (self.lifecycle_manager.requires_idle_baseline and not lifecycle_control and
                not controller_owned_at_observation and macro_proposal is None):
            selected_plan = ActionPlan.empty()
            immediate_used = False
            controller_release_inputs = True
            self.metrics.setdefault("lifecycle_baseline_pauses", 0)
            self.metrics["lifecycle_baseline_pauses"] += 1
            if writer is not None:
                writer.emit("lifecycle.baseline_pause", {
                    "observation_id": observation.observation_id,
                    "scene_id": current_scene_id,
                    "baseline_observations": len(self.lifecycle_manager._gameplay_activity_idle_baseline),
                    "reason": "bounded input-free visual baseline collection"},
                    elapsed_s=observation.t,
                    correlations={"observation_id": observation.observation_id})

        discrete_fallback_plan, _fallback_permitted = (
            self._gate_initial_objective_discrete_fallback(selected_plan, observation,
                controller_owned=bool(lifecycle_control or generated_controller_id is not None or
                    macro_proposal is not None or immediate_used)))
        if discrete_fallback_plan is not selected_plan:
            if not discrete_fallback_plan.actions:
                self.metrics.setdefault("objective_initialization_input_pauses", 0)
                self.metrics["objective_initialization_input_pauses"] += 1
                controller_release_inputs = True
                if writer is not None:
                    writer.emit("strategy.discrete_input_pause", {
                        "request_id": self._task_request_id,
                        "request_type": self._task_request_type,
                        "observation_id": observation.observation_id,
                        "next_action_interval_s": 2.0,
                        "reason": "startup grace, dispatch cadence, or awaiting dispatch confirmation"},
                        elapsed_s=observation.t,
                        correlations={"request_id": self._task_request_id,
                            "observation_id": observation.observation_id})
            else:
                selected_plan = discrete_fallback_plan
                if writer is not None:
                    writer.emit("strategy.discrete_input_fallback", {
                        "request_id": self._task_request_id,
                        "request_type": self._task_request_type,
                        "observation_id": observation.observation_id,
                        "action": selected_plan.actions[0],
                        "state": "selected_awaiting_effective_dispatch",
                        "next_action_interval_s": 2.0},
                        elapsed_s=observation.t,
                        correlations={"request_id": self._task_request_id,
                            "observation_id": observation.observation_id})

        program = self.lifecycle_manager._recovery_program
        if program is not None and not program.macro and (
                self._active_generated_runtime is None or
                self._active_generated_runtime.controller_id != program.owner):
            self.lifecycle_manager.finish_recovery_program(observation, verify=True)
            if lifecycle_control:
                self.lifecycle_manager._pending_action = None
                selected_plan = ActionPlan.empty()

        guidance = self._proposal.guidance if current_guidance_valid and self._proposal else None
        guidance_effect = dict(self.explorer.last_guidance_effect)
        guidance_score_modified = bool(guidance and
            guidance_effect.get("candidate_scores_modified", False))
        guidance_record = {
            "observation_id": observation.observation_id,
            "request_id": self._proposal.request.request_id if self._proposal else None,
            "accepted": bool(self._proposal and self._proposal.guidance is not None),
            "applicable": bool(guidance),
            "arbitration_reason": ("accepted_applicable" if guidance else
                "stale_or_inapplicable" if self._proposal and not current_guidance_valid else
                "proposal_without_guidance" if self._proposal else "no_current_proposal"),
            "response_reason": getattr(self._proposal, "response_reason", None)
                if self._proposal else None,
            "applicability": getattr(self._proposal, "program_applicability", None)
                if self._proposal else None,
            "candidate_scores_modified": guidance_score_modified,
            "action_selection_changed": bool(guidance_effect.get("action_selection_changed")),
            "selected_action_id": guidance_effect.get("selected_action_id"),
            "counterfactual_action_id": guidance_effect.get("counterfactual_action_id"),
            "trial_duration_changed": bool(guidance_effect.get("trial_duration_changed")),
        }
        self.metrics.setdefault("guidance_influence_events", []).append(guidance_record)
        writer = getattr(self, "trace_writer", None)
        if writer is not None:
            writer.emit("strategy.guidance_influence", guidance_record,
                elapsed_s=observation.t,
                correlations={"observation_id": observation.observation_id,
                    **({"request_id": guidance_record["request_id"]}
                       if guidance_record["request_id"] else {})})
        influenced = bool(
            guidance and (
                guidance_effect.get("candidate_scores_modified") or
                guidance_effect.get("action_selection_changed") or
                guidance_effect.get("trial_duration_changed")
            )
        )
        if influenced:
            self.metrics["guidance_influence_proposals"] = int(
                self.metrics.get("guidance_influence_proposals", 0)) + 1
            if self.response_mode in V7_RESPONSE_MODES:
                self.metrics["coaching_influence_decisions"] += 1
        decision = replace(
            cpu.decision, plan=selected_plan,
            note=(f"visual lifecycle {lifecycle_decision.state}; {lifecycle_decision.evidence}" if lifecycle_control
                  else f"hybrid immediate override; {immediate.rationale or ''}" if immediate_used
                  else cpu.decision.note),
        )
        if immediate_used and completed is not None:
            self._record_macro_selection(completed, mode="immediate", execution_owner="model")
        elif macro_proposal is not None:
            self._record_macro_selection(macro_proposal, mode="macro",
                execution_owner=f"macro:{macro_proposal.macro_id or 'runtime'}")
        elif generated_controller_id is not None and completed is not None:
            if completed.response_mode != "macro":
                self._record_macro_selection(completed, mode="controller",
                    execution_owner=generated_controller_id)
        elif completed is not None and completed.response_mode in {"macro", "cpu", "controller"}:
            selected_mode = _final_execution_mode(macro_selected=macro_proposal is not None,
                generated_controller=generated_controller_id is not None,
                controller_preserved=preserve_active_controller,
                controller_terminated=controller_terminated_this_decision,
                immediate_used=immediate_used, requested_mode=completed.response_mode)
            owner = (getattr(active_before_arbitration, "controller_id", None)
                     if preserve_active_controller else
                     self.controller_id if selected_mode == "cpu" else selected_mode)
            self._record_macro_selection(completed, mode=selected_mode,
                execution_owner=str(owner or selected_mode))
        if lifecycle_decision.escalate:
            self._emit_v81_event("lifecycle_intervention_required", observation, current_scene_id,
                ("lifecycle_state=" + lifecycle_decision.state,
                 *lifecycle_decision.evidence[:3]))
        if lifecycle_decision.recovery_failed:
            self._emit_v81_event("controller_failure", observation, current_scene_id,
                ("lifecycle_recovery_failed", lifecycle_decision.state,
                 "bounded lifecycle retries exhausted"))
        result = replace(cpu, controller_id=(generated_controller_id or self.controller_id),
                         candidate_id=(None if (lifecycle_control or generated_controller_id or immediate_used or macro_proposal)
                                       else cpu.candidate_id),
                         release_inputs=bool(controller_release_inputs or
                            (cpu.release_inputs and not lifecycle_control and
                             generated_controller_id is None and not immediate_used and
                             macro_proposal is None)),
                         decision=decision,
                         macro_proposal=macro_proposal)
        tactical_selection_event = None
        if self._tactical_candidate_id:
            final_owner = ("lifecycle" if lifecycle_control else
                "macro" if macro_proposal is not None else
                "generated_controller" if generated_controller_id is not None else
                "model" if immediate_used else "cpu" if result.candidate_id else "none")
            selection_event = _tactical_selection_event(
                request_id=self._tactical_recommendation_id,
                candidate_id=self._tactical_candidate_id,
                cpu_preferred_candidate_id=self._tactical_last_cpu_choice,
                final_candidate_id=result.candidate_id,
                final_owner=final_owner,
                has_executable_action=bool(selected_plan.actions),
                observation_id=observation.observation_id,
                arbitrated_at_monotonic_s=time.monotonic())
            selection_event.update(self._tactical_behavior_context)
            tactical_selection_event = selection_event
            self._tactical_last_changed_decision = selection_event["changed_cpu_decision"]
            self._tactical_arbitrated_at_s = selection_event["arbitrated_at_monotonic_s"]
            tactical_metrics = self.metrics.setdefault("tactical", self.tactical_worker.metrics)
            tactical_metrics["selected"] = int(tactical_metrics.get("selected", 0)) + int(
                selection_event["selected"])
            tactical_metrics["decision_influence"] = int(
                tactical_metrics.get("decision_influence", 0)) + int(
                selection_event["changed_cpu_decision"])
            tactical_metrics["selection_event_count"] = int(
                tactical_metrics.get("selection_event_count", 0)) + 1
            selection_events = tactical_metrics.setdefault("selection_events", [])
            selection_events.append(selection_event)
            del selection_events[:-64]
            if selection_event["selected"]:
                trial_id = getattr(cpu, "candidate_trial_id", None)
                if trial_id:
                    self._remember_tactical_trial_selection(str(trial_id), selection_event,
                        objective_id=self._tactical_current_objective_id,
                        scene_id=current_scene_id, kind=self._tactical_current_kind)
                self._selected_execution_mechanism = "tactical_vlm"
            writer = getattr(self, "trace_writer", None)
            if writer is not None:
                writer.emit("tactical.recommendation_selection", selection_event,
                    correlations={key: selection_event[key] for key in
                        ("request_id", "observation_id") if selection_event.get(key)})
        if recommendation_event is not None:
            _reconcile_tactical_recommendation_event(
                recommendation_event, tactical_selection_event)
            writer = getattr(self, "trace_writer", None)
            if writer is not None:
                writer.emit("tactical.recommendation", recommendation_event,
                    correlations={key: recommendation_event.get(key) for key in
                        ("request_id", "observation_id") if recommendation_event.get(key)})
        arbitration_completed = time.monotonic()
        lean_artifacts = bool(getattr(self, "_lean_artifacts", False))
        tactical_trace = None
        trial_id = getattr(cpu, "candidate_trial_id", None)
        if self._tactical_candidate_id:
            tactical_trace = {
                "request_id": self._tactical_recommendation_id,
                "candidate_id": self._tactical_candidate_id,
                "objective_id": self._tactical_current_objective_id,
                "kind": self._tactical_current_kind,
                "scene_id": current_scene_id,
                "selected": cpu.candidate_id == self._tactical_candidate_id,
                "changed_cpu_decision": self._tactical_last_changed_decision,
                "cpu_preferred_candidate_id": self._tactical_last_cpu_choice,
                "arbitrated_at_monotonic_s": self._tactical_arbitrated_at_s,
                "trial_id": trial_id,
                **self._tactical_behavior_context,
            }
        if trial_id and str(trial_id) in self._tactical_trial_provenance:
            tactical_trace = dict(self._tactical_trial_provenance[str(trial_id)])
        entity_rows = self._current_entity_evidence() if self.capabilities.entity_tracking else []
        entity_trace = [{key: row.get(key) for key in (
            "track_id", "entity_type", "semantic_role", "bbox", "centroid", "velocity",
            "confidence", "missed_observations", "observation_id", "source_observation_id",
            "frame_id", "captured_at_monotonic_s", "freshness_s", "episode_id", "scene_id",
            "detector_revision", "coordinate_space") if key in row}
            for row in entity_rows[:32]]
        self.last_trace = {
            "guidance_valid": current_guidance_valid,
            "guidance": guidance.__dict__ if guidance and hasattr(guidance, "__dict__") else (
                {name: getattr(guidance, name) for name in guidance.__dataclass_fields__} if guidance else None),
            "immediate_proposal_used": immediate_used,
            "cpu_action": cpu.decision.plan.actions[0] if cpu.decision.plan.actions else None,
            "cpu_candidate_id": cpu.candidate_id,
            "cpu_counterfactual_candidate_id": self._tactical_last_cpu_choice,
            "current_objective_id": current_objective_model.get("current_id"),
            "current_objective": (next((item.get("text") for item in
                current_objective_model.get("intermediate", [])
                if item.get("id") == current_objective_model.get("current_id")), None) or
                (current_objective_model.get("primary") or {}).get("text")),
            "cpu_candidate_index": self.explorer.last_selected_action_index,
            "selected_candidate_index": (next((index for index, candidate in enumerate(self.explorer.candidates)
                if result.candidate_id and self.explorer._action_id(index, candidate) == result.candidate_id), None)),
            "selected_candidate_id": result.candidate_id,
            "selected_trial_id": result.candidate_trial_id,
            "selected_action": selected_plan.actions[0] if selected_plan.actions else None,
            "selected_execution_mode": _final_execution_mode(
                macro_selected=macro_proposal is not None,
                generated_controller=generated_controller_id is not None,
                controller_preserved=preserve_active_controller,
                controller_terminated=controller_terminated_this_decision,
                immediate_used=immediate_used,
                requested_mode=completed.response_mode if completed is not None else None),
            "execution_lifecycle_owner": "lifecycle" if lifecycle_control else None,
            "strategic_recovery_applicable": strategic_recovery,
            "cpu_suppressed_by_lifecycle": bool(lifecycle_control and cpu.decision.plan.actions),
            "visual_signatures_recognized": len(visual_matches),
            **({} if lean_artifacts else {
                "lifecycle_metrics": {key: value for key, value in self.lifecycle_manager.metrics.items()
                    if key not in {"states", "state_seconds", "recovery_latency_s"}},
            }),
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
            **({} if lean_artifacts else {"temporal_memory": self.temporal_memory.summary()}),
            "action_effects": [asdict(effect) for effect in new_effects],
            "internal_reward_updates": list(self.explorer.last_reward_updates),
            "generated_controller_id": generated_controller_id,
            "generated_controller_result": ({
                "actions": list(generated_result.actions),
                "progress": generated_result.progress,
                "confidence": generated_result.confidence,
                "handoff_reason": generated_result.handoff_reason,
                "decision_latency_s": generated_result.decision_latency_s,
            } if generated_result else None),
            "learned_penalty_effect": penalty_effect,
            "lifecycle": {"state": lifecycle_decision.state,
                "transition": lifecycle_decision.transition,
                "action": lifecycle_decision.action,
                "recovery_failed": lifecycle_decision.recovery_failed,
                "confidence": lifecycle_decision.confidence,
                "evidence": list(lifecycle_decision.evidence)},
            **({} if lean_artifacts else {
                "action_rejections": copy.deepcopy(self.learned_rejections[-8:]),
            }),
            "recognized_visual_signatures": visual_matches,
            "objective_reward_events": [asdict(item) for item in self._last_reward_events],
            **({} if lean_artifacts else {
                "objective_reward_metrics": dict(self.objective_reward_engine.metrics),
            }),
            "tactical_recommendation": tactical_trace,
            "entity_tracking": {"track_count": len(entity_trace), "tracks": entity_trace}
                if self.capabilities.entity_tracking else None,
        }
        self._observe_strategic_events(observation, current_scene_id, new_effects)
        self._refresh_strategic_request_eligibility(observation)
        task_busy = self._task is not None and not self._task.done()
        detector_required = self.response_mode in V7_RESPONSE_MODES
        request_eligible = (not detector_required or
                            self.strategic_event_detector.can_request())
        if self.response_mode in V7_RESPONSE_MODES:
            writer = getattr(self, "trace_writer", None)
            if writer is not None:
                writer.emit("strategic.scheduler", {
                    "response_mode": self.response_mode,
                    "slow_llm_enabled": bool(self.capabilities.slow_llm),
                    "task_busy": task_busy,
                    "pending_event_count": len(self.strategic_event_detector.pending),
                    "request_eligible": request_eligible,
                    "decision": ("task_pending" if task_busy else
                        "scheduled" if request_eligible else "waiting_for_trigger_or_cooldown"),
                    "episode_id": observation.episode_id,
                    "observation_id": observation.observation_id,
                }, elapsed_s=observation.t,
                    correlations={"observation_id": observation.observation_id})
        if not task_busy and request_eligible:
            if self.response_mode in V7_RESPONSE_MODES:
                queued = self.strategic_event_detector.take_for_request()
                self._v7_trigger_events = tuple({
                    "event_id": event.event_id, "kind": event.kind,
                    "priority": event.priority, "observation_id": event.observation_id,
                    "scene_id": event.scene_id, "evidence": event.evidence,
                    "monotonic_s": event.monotonic_s,
                } for event in queued)
            try:
                self._schedule(observation)
            except Exception as exc:
                # A malformed optional strategic context must not abort the
                # synchronous CPU decision. Keep the failure visible so the
                # scheduler can be repaired from production evidence.
                failure = f"{type(exc).__name__}: {exc}"[:400]
                self.metrics.setdefault("strategic_schedule_errors", []).append({
                    "observation_id": observation.observation_id,
                    "error": failure,
                })
                del self.metrics["strategic_schedule_errors"][:-32]
                writer = getattr(self, "trace_writer", None)
                if writer is not None:
                    writer.emit("strategic.schedule_failed", {
                        "observation_id": observation.observation_id,
                        "response_mode": self.response_mode,
                        "error": failure,
                    }, elapsed_s=observation.t,
                        correlations={"observation_id": observation.observation_id},
                        critical=True)
        self.last_trace["decision_phase_monotonic_s"] = {
            "cpu": [cpu_started, cpu_completed],
            "recognition": [recognition_started, recognition_completed],
            "action_effect_processing": [action_effect_processing_started,
                action_effect_processing_completed],
            "lifecycle_rejection": [recognition_completed, lifecycle_rejection_completed],
            "arbitration": [arbitration_started, arbitration_completed],
            "hybrid_arbitration": [recognition_completed, arbitration_completed],
        }
        self.last_trace["decision_phase_latency_s"] = {
            "cpu_assessment_and_selection": round(cpu_decision_latency_s, 6),
            "visual_tracking_and_candidates": round(visual_tracking_latency_s, 6),
            "action_effect_processing": round(action_effect_processing_completed -
                action_effect_processing_started, 6),
            "visual_signature_recognition": round(recognition_completed - recognition_started, 6),
            "lifecycle_and_rejection": round(lifecycle_rejection_completed -
                recognition_completed, 6),
            "arbitration": round(arbitration_completed - arbitration_started, 6),
            "generated_controller_call": round(generated_decision_latency_s, 6),
            "hybrid_total": round(time.monotonic() - decision_started, 6),
        }
        self.last_trace["cpu_internal_stage_latency_s"] = dict(
            getattr(self.explorer, "last_decision_stages_s", {}) or {})
        return result

    def _stored_tactical_guidance(self, scene_id: str) -> StrategicGuidance | None:
        state = self.strategic_state.get("tactical_guidance")
        if not isinstance(state, dict):
            return None
        source_scene = state.get("scene_id")
        source_time = state.get("source_observation_monotonic_s")
        now = time.monotonic()
        if source_scene not in (None, scene_id) or not isinstance(source_time, (int, float)):
            return None
        if now - float(source_time) > self.guidance_max_age_s:
            return None
        model = self.strategic_state.get("objective_model") or {}
        objective_id = str(model.get("current_id") or "primary")
        if state.get("objective_id") not in (None, objective_id):
            return None
        return StrategicGuidance(
            scene_interpretation="Persistent applicable strategic guidance",
            immediate_objective=str(state.get("immediate_objective") or ""),
            preferred_actions=tuple(state.get("preferred_actions", ())),
            ineffective_actions=tuple(state.get("ineffective_actions", ())),
            rationale="reused within source-observation freshness window",
            scene_dependent=True, objective_id=objective_id)

    def _applicable_active_strategy(self, scene_id: str) -> dict[str, Any] | None:
        strategy = self.strategic_state.get("active_strategy")
        if not isinstance(strategy, dict):
            return None
        if strategy.get("scene_id") not in (None, scene_id):
            return None
        updated_at = strategy.get("updated_at_monotonic_s")
        if (not isinstance(updated_at, (int, float)) or
                time.monotonic() - float(updated_at) > self.strategy_max_age_s):
            return None
        model = self.strategic_state.get("objective_model") or {}
        objective_id = str(model.get("current_id") or "primary")
        if strategy.get("objective_id") not in (None, objective_id):
            return None
        return strategy

    def _emit_tactical_trace_event(self, event_type: str, payload: dict[str, Any]) -> None:
        """Persist tactical worker lifecycle events to the episode's current trace."""
        writer = getattr(self, "trace_writer", None)
        if writer is None:
            return
        writer.emit(event_type, payload,
            elapsed_s=getattr(self, "_tactical_event_game_time_s", None),
            correlations={key: payload[key] for key in
                ("request_id", "observation_id", "episode_id") if payload.get(key)},
            critical=event_type in {"tactical.request", "tactical.response"})

    def _record_tactical_dispatches(self, observation: HarnessObservation) -> None:
        """Retain confirmed physical actions even when visual effect assessment lags."""
        outcome = observation.action_outcome
        if outcome is None:
            return
        seen = {str(item.get("dispatch_key")) for item in self._tactical_input_history}
        for event in outcome.input_events or ():
            if not isinstance(event, dict):
                continue
            event_kind = str(event.get("event") or "").casefold()
            if event_kind not in {"keydown", "key_down", "mousedown", "mouse_down", "mousemove", "mouse_move"}:
                continue
            execution_id = str(event.get("execution_id") or "")
            action_index = event.get("action_index")
            dispatch_key = (f"{execution_id}:{action_index}" if execution_id and
                action_index is not None else str(event.get("physical_dispatch_id") or
                    event.get("event_id") or f"{execution_id}:{event_kind}:{event.get('key')}"))
            if dispatch_key in seen:
                continue
            action = event.get("action")
            if not isinstance(action, dict):
                if event_kind in {"keydown", "key_down"} and event.get("key"):
                    action = {"action": "press_key", "key": event["key"]}
                elif event_kind in {"mousedown", "mouse_down"}:
                    action = {"action": "click", "x": event.get("x"), "y": event.get("y")}
                else:
                    continue
            self._tactical_input_history.append({
                "dispatch_key": dispatch_key,
                "execution_id": execution_id or None,
                "candidate_id": event.get("candidate_id"),
                "action": dict(action),
                "dispatched_at_monotonic_s": event.get("input_dispatch_monotonic_s"),
            })
            seen.add(dispatch_key)
        self._tactical_input_history = self._tactical_input_history[-64:]

    def _trace_behavior_dispatches(self, observation: HarnessObservation) -> None:
        """Trace confirmed physical inputs belonging to selected behavior candidates."""
        outcome = observation.action_outcome
        if outcome is None:
            return
        writer = getattr(self, "trace_writer", None)
        if writer is None:
            return
        candidates = {self.explorer._action_id(index, row): row
            for index, row in enumerate(self.explorer.candidates)
            if str(row.get("_candidate_key", "")).startswith("behavior:")}
        feedback_by_execution = {str(item.get("execution_id")): item
            for item in (outcome.execution_events or ()) if isinstance(item, dict) and
            item.get("execution_id") and item.get("candidate_id")}
        seen = getattr(self, "_traced_behavior_dispatch_ids", set())
        for item in outcome.input_events or ():
            if not isinstance(item, dict) or str(item.get("event") or "").casefold() not in {
                    "keydown", "key_down", "mousedown", "mouse_down", "mousemove", "mouse_move"}:
                continue
            execution_id = str(item.get("execution_id") or "")
            feedback = feedback_by_execution.get(execution_id, {})
            candidate_id = str(item.get("candidate_id") or feedback.get("candidate_id") or "")
            candidate = candidates.get(candidate_id)
            if candidate is None:
                continue
            dispatch_id = str(item.get("physical_dispatch_id") or item.get("event_id") or
                f"{execution_id}:{item.get('action_index')}:{item.get('event')}")
            if dispatch_id in seen:
                continue
            payload = {"state": "physical_dispatch",
                "behavior_type": candidate.get("_behavior_type"),
                "objective": candidate.get("_behavior_objective"),
                "objective_id": candidate.get("_behavior_objective_id"),
                "target_track_id": candidate.get("_behavior_target_track_id"),
                "source": candidate.get("_behavior_source", "cpu_opportunity"),
                "candidate_id": candidate_id, "execution_id": execution_id or None,
                "physical_dispatch_id": dispatch_id,
                "episode_id": observation.episode_id,
                "source_observation_id": item.get("source_observation_id"),
                "observed_at_observation_id": observation.observation_id,
                "input_event": item.get("event"), "key": item.get("key"),
                "owner": item.get("owner") or item.get("controller_id") or "cpu"}
            writer.emit("behavior.lifecycle", payload, elapsed_s=observation.t,
                correlations={key: payload[key] for key in (
                    "candidate_id", "execution_id", "physical_dispatch_id",
                    "source_observation_id", "observed_at_observation_id",
                    "episode_id") if payload.get(key)})
            seen.add(dispatch_id)
        self._traced_behavior_dispatch_ids = set(list(seen)[-1024:])

    def _recent_tactical_action_context(self) -> tuple[str, ...]:
        """Return measured outcomes plus recent confirmed dispatches with unknown effects labeled."""
        from harnesses.tactical import describe_action
        recent: list[str] = []
        represented_executions: set[str] = set()
        for effect in (self.last_trace.get("action_effects") or ())[-5:]:
            if not isinstance(effect, dict):
                continue
            actions = effect.get("actions") or ()
            name = ", ".join(describe_action(action) for action in actions
                             if isinstance(action, dict)) or "action"
            outcome = str(effect.get("objective_progress") or effect.get("assessment") or
                          effect.get("program_reason") or "uncertain")
            if effect.get("errors"):
                outcome = "failed: " + "; ".join(map(str, effect["errors"][:2]))
            elif effect.get("completed") is False:
                outcome = "not completed: " + outcome
            recent.append(f"{name} -> {outcome[:70]}")
            if effect.get("execution_id"):
                represented_executions.add(str(effect["execution_id"]))
        dispatch_context: list[str] = []
        for dispatch in reversed(self._tactical_input_history):
            execution_id = str(dispatch.get("execution_id") or "")
            if execution_id and execution_id in represented_executions:
                continue
            action = dispatch.get("action")
            if not isinstance(action, dict):
                continue
            candidate = str(dispatch.get("candidate_id") or "")
            suffix = (f"; candidate {candidate}" if candidate else "")
            if execution_id:
                suffix += f"; execution {execution_id}"
            dispatch_context.append(
                f"executed {describe_action(action)} -> effect not yet assessed{suffix}")
            if execution_id:
                represented_executions.add(execution_id)
            if len(recent) + len(dispatch_context) >= 5:
                break
        recent.extend(reversed(dispatch_context))
        return tuple(recent[-5:])

    def _submit_tactical_request(self, observation: HarnessObservation,
                                  cpu: ControllerProposal, scene_id: str,
                                  cpu_preferred_candidate_id: str | None = None) -> None:
        """Publish a compact latest-frame request without waiting on inference."""
        if not self.capabilities.tactical_vlm or observation.visual_frame is None:
            return
        from harnesses.tactical import split_public_instructions
        model = self.strategic_state.get("objective_model") or {}
        objective_id = str(model.get("current_id") or "primary")
        objective = next((item for item in model.get("intermediate", ())
                          if isinstance(item, dict) and str(item.get("id")) == objective_id), {})
        intermediate_claim = objective.get("claim") or {}
        primary_claim = model.get("primary") or {}
        public_context = getattr(self, "_harness_context", None)
        game_context = getattr(public_context, "game", None)
        task = getattr(public_context, "task", None)
        game_player = getattr(game_context, "player", None)
        player_context = getattr(game_player, "context", None)
        public_goal, public_controls = split_public_instructions(
            getattr(game_context, "game_rules", ""),
            getattr(player_context, "control_notes", ""),
            getattr(task, "task_prompt", ""),
            getattr(self.explorer, "public_brief", ""))
        objective_text = str(intermediate_claim.get("text") or
            primary_claim.get("text") or
            public_goal or
            (self.strategic_state.get("provisional_objective") or {}).get("text") or
            (self._proposal.guidance.immediate_objective if self._proposal and
             self._proposal.guidance else "") or "make useful gameplay progress")
        guidance = ""
        if self._proposal and self._proposal.guidance:
            current = self._proposal.guidance
            if self._proposal.is_guidance_valid_for(observation, time.monotonic(),
                    scene_changed=False, scene_id=scene_id):
                guidance = str(current.immediate_objective or current.rationale or "")
        if not guidance:
            stored = self._stored_tactical_guidance(scene_id)
            if stored is not None:
                guidance = str(stored.immediate_objective or stored.rationale or "")
        active_strategy = self._applicable_active_strategy(scene_id)
        if active_strategy:
            approach = str(active_strategy.get("approach") or "").strip()
            if approach:
                guidance = "; ".join(part for part in (guidance, approach) if part)[:320]
        context_features = self.explorer.assessor.last_features
        context_key = (self.explorer._context_key(context_features)
                       if context_features is not None else "")
        mechanics_context = f"{scene_id}|{context_key}"
        relevant_mechanics = [item for item in self.mechanics_memory.prioritize(context=scene_id)
            if item.confidence >= .7 and item.confirmations > item.contradictions and
            self.mechanics_memory.applicable(item, mechanics_context)]
        objective_terms = {term.casefold() for term in objective_text.split() if len(term) > 3}
        mechanic_text = lambda item: (", ".join(item.action_sequence) + ": " +
                                      item.expected_outcome).strip(": ")
        relevant_mechanics.sort(key=lambda item: (
            bool(objective_terms.intersection(mechanic_text(item).casefold().split())),
            item.objective_relevance, item.confidence), reverse=True)
        mechanics = tuple(mechanic_text(item) for item in relevant_mechanics[:3])
        tracks = self._current_entity_evidence()
        spatial_summary = ""
        spatial_result = getattr(self, "_spatial_latest_result", None)
        if (self.capabilities.spatial_world_model and spatial_result is not None and
                spatial_result.snapshot.episode_id == observation.episode_id and
                spatial_result.snapshot.scene_id == self.scene_id and
                -.001 <= (observation.captured_at_monotonic_s or observation.t) -
                    spatial_result.snapshot.timestamp_s <= .6):
            snapshot = spatial_result.snapshot
            observation_capture = observation.captured_at_monotonic_s or observation.t
            if (snapshot.episode_id == observation.episode_id and
                    snapshot.scene_id == self.scene_id and
                    -.001 <= observation_capture - snapshot.timestamp_s <= .6):
                spatial_summary = json.dumps({
                    "camera_displacement": snapshot.camera_motion,
                    "camera_confidence": snapshot.camera_confidence,
                    "player_track_id": snapshot.player_track_id,
                    "player_identity_confidence": snapshot.player_identity_confidence,
                    "navigation": spatial_result.navigation,
                    "provenance": "current agent screenshot and confirmed dispatches",
                }, ensure_ascii=False, separators=(",", ":"))
        player = next((item for item in tracks if str(item.get("semantic_role", "")).casefold()
                       in {"player", "avatar"}), None)
        def position_text(item: dict[str, Any]) -> str:
            x, y = item.get("centroid", (None, None))
            role = str(item.get("semantic_role") or item.get("entity_type") or "entity")
            if isinstance(x, (int, float)) and isinstance(y, (int, float)):
                width, height = self.explorer.viewport
                nx, ny = float(x) / max(1, width), float(y) / max(1, height)
                vx, vy = item.get("velocity", (0.0, 0.0))
                motion = (f" moving {float(vx)/max(1,width):+.2f},{float(vy)/max(1,height):+.2f}"
                          if isinstance(vx, (int, float)) and isinstance(vy, (int, float)) and
                          (abs(float(vx)) + abs(float(vy))) > 2 else "")
                return f"{role} {item.get('track_id', 'unknown')} at {nx:.2f},{ny:.2f}{motion}"
            return role
        player_text = position_text(player) if player else None
        def relative_text(item: dict[str, Any]) -> str:
            line = position_text(item)
            if player and isinstance(item.get("centroid"), (tuple, list)) and isinstance(player.get("centroid"), (tuple, list)):
                px, py = map(float, player["centroid"])
                x, y = map(float, item["centroid"])
                width, height = self.explorer.viewport
                dx, dy = (x-px)/max(1, width), (y-py)/max(1, height)
                distance = min(1.0, math.hypot(dx, dy))
                direction = ("right" if dx > .02 else "left" if dx < -.02 else "center") + "/" + (
                    "below" if dy > .02 else "above" if dy < -.02 else "level")
                line += f" {direction} distance {distance:.2f}"
            return line
        targets = tuple(relative_text(item) for item in tracks
            if any(word in str(item.get("semantic_role", "")).casefold()
                   for word in ("target", "resource", "objective", "interactable")))[:3]
        threats = tuple(relative_text(item) for item in tracks
            if any(word in str(item.get("semantic_role", "")).casefold()
                   for word in ("threat", "enemy", "hazard")))[:3]
        obstacles = tuple(relative_text(item) for item in tracks
            if any(word in str(item.get("semantic_role", "")).casefold()
                   for word in ("obstacle", "wall", "blocked")))[:2]
        recent = self._recent_tactical_action_context()
        candidates = list(self.explorer.action_candidates())
        by_id = {str(item["id"]): dict(item["action"]) for item in candidates}
        candidate_intents: dict[str, dict[str, Any]] = {}
        for index, candidate in enumerate(getattr(self.explorer, "candidates", ())):
            if not isinstance(candidate, dict):
                continue
            candidate_id = self.explorer._action_id(index, candidate)
            candidate_intents[str(candidate_id)] = self.explorer._behavior_metadata(candidate)
        ordered: list[str] = []
        if cpu.candidate_id in by_id:
            ordered.append(str(cpu.candidate_id))
        if self._proposal and self._proposal.guidance:
            for candidate_id in self._proposal.guidance.preferred_actions:
                if candidate_id in by_id and candidate_id not in ordered:
                    ordered.append(candidate_id)
        # Preserve useful action diversity before filling by explorer ordering.
        for item in candidates:
            candidate_id = str(item["id"])
            action = item["action"]
            kind = str(action.get("action", ""))
            if kind in {"press_key", "press_keys", "set_keys", "click", "click_hold"} and candidate_id not in ordered:
                ordered.append(candidate_id)
        selected = tuple((candidate_id, by_id[candidate_id], candidate_intents.get(candidate_id, {}))
            for candidate_id in ordered[:12])
        entity_context = tuple({key: item.get(key) for key in
            ("track_id", "entity_type", "semantic_role", "bbox", "centroid", "velocity",
             "world_position", "acceleration", "predicted_positions", "confidence",
             "spatial_source_observation_id", "player_identity_confidence")}
            for item in tracks if float(item.get("confidence", 0.0)) >= .55 and
            int(item.get("missed_observations", 0)) == 0)
        ui_regions = []
        for indicator in self.objective_reward_engine.indicators.values():
            region = indicator.region
            if isinstance(region, dict):
                values = tuple(region.get(key) for key in ("x", "y", "width", "height"))
            elif isinstance(region, (tuple, list)) and len(region) == 4:
                # ProgressIndicator stores normalized regions as (x, y, w, h).
                values = tuple(region)
            else:
                values = ()
            if len(values) == 4 and all(isinstance(value, (int, float)) and
                    math.isfinite(float(value)) for value in values):
                ui_regions.append((*map(float, values), str(indicator.label)))
            if len(ui_regions) >= 2:
                break
        previous_image = None
        temporal_needed = bool(recent or any(abs(float(v)) > 2 for item in tracks
            for v in (item.get("velocity") or (0.0, 0.0)) if isinstance(v, (int, float))))
        if temporal_needed and observation.recent_observations:
            previous_path = observation.recent_observations[-1].screenshot_path
            if Path(previous_path).is_file() and observation.recent_observations[-1].t < observation.t:
                previous_image = previous_path
        self.tactical_worker.submit(observation, objective=objective_text,
            controls=public_controls,
            objective_id=objective_id, guidance=guidance, mechanics=mechanics,
            player=player_text, targets=targets, threats=threats,
            obstacles=obstacles,
            spatial_context=spatial_summary,
            recent=tuple(recent), candidates=selected,
            cpu_candidate_id=cpu_preferred_candidate_id or cpu.candidate_id, scene_id=scene_id,
            entities=entity_context, ui_regions=tuple(ui_regions),
            previous_image=previous_image,
            allow_mouse=self.explorer._allow_mouse)
        self.metrics["tactical"] = self.tactical_worker.metrics

    def _resolve_tactical_recommendation(self, recommendation: Any,
                                         observation: HarnessObservation,
                                         scene_id: str) -> tuple[str | None, dict[str, Any] | None, str | None]:
        """Validate model proposals against current controls, viewport and entity tracks."""
        current = {item["id"]: item["action"] for item in self.explorer.action_candidates()}
        if recommendation.kind == "candidate":
            return recommendation.candidate_id, dict(current.get(recommendation.candidate_id, {})), None
        proposal = dict(recommendation.proposal or {})
        action: dict[str, Any] | None = None
        semantic = ""
        viewport = self.explorer.viewport
        tracks = self._current_entity_evidence()
        if recommendation.kind == "action":
            action = dict(proposal.get("action") or {})
            if (not self.explorer._allow_mouse and action.get("action") in
                    {"click", "click_hold", "mouse_move", "drag", "scroll"}):
                return None, None, "mouse_interaction_not_available"
            if action.get("action") in {"click", "click_hold", "mouse_move"}:
                # Tactical wire coordinates are normalized. Keep normalized
                # coordinates in the candidate pool; convert a validation copy
                # once at the executor boundary in AdaptiveExplorer.decide().
                action["coordinate_space"] = "normalized"
            # Structured tactical output may contain a free-form action even
            # though inference only saw a bounded candidate snapshot.  Do not
            # let this branch manufacture an executable action (for example an
            # ungrounded mouse_move at 0,0). Resolve it to an action that was
            # actually offered for this observation and retain that candidate's
            # execution parameters and identity.
            try:
                proposal_for_match = self._canonical_tactical_action(action, viewport)
            except (ValueError, TypeError, KeyError) as exc:
                return None, None, f"action_validation_failed:{type(exc).__name__}:{str(exc)[:120]}"
            for candidate_id, candidate_action in current.items():
                try:
                    candidate_for_match = self._canonical_tactical_action(candidate_action, viewport)
                except (ValueError, TypeError, KeyError):
                    continue
                proposed_duration = proposal_for_match.get("duration")
                candidate_duration = candidate_for_match.get("duration")
                if proposed_duration is None:
                    proposal_for_match.pop("duration", None)
                    candidate_for_match.pop("duration", None)
                if (proposal_for_match == candidate_for_match and
                        (proposed_duration is None or proposed_duration == candidate_duration)):
                    return candidate_id, dict(current[candidate_id]), None
            return None, None, "action_not_in_current_candidate_set"
        elif recommendation.kind == "entity":
            ident = str(recommendation.entity_id or "")
            track = next((item for item in tracks if str(item.get("track_id")) == ident and
                float(item.get("confidence", 0.0)) >= .65 and
                int(item.get("missed_observations", 0)) == 0 and
                item.get("scene_id", scene_id) == scene_id), None)
            if track is None:
                return None, None, "entity_missing_stale_or_inapplicable"
            mode = str(proposal.get("mode"))
            # Prefer the CPU's current track-derived candidate so target positions
            # and stable learning identity stay current.
            prefixes = {"interact": "click:", "approach": "approach:", "avoid": "avoid:"}
            existing_id = next((candidate_id for candidate_id, candidate_action in current.items()
                if prefixes[mode] in candidate_id and ident in candidate_id), None)
            if existing_id:
                return existing_id, dict(current[existing_id]), None
            center = track.get("centroid")
            if not isinstance(center, (list, tuple)) or len(center) != 2:
                return None, None, "entity_has_no_current_position"
            x, y = float(center[0]), float(center[1])
            if mode == "interact":
                if not self.explorer._allow_mouse:
                    return None, None, "mouse_interaction_not_available"
                action = {"action": "click", "x": x / max(1, viewport[0]),
                          "y": y / max(1, viewport[1]), "coordinate_space": "normalized"}
            else:
                player = next((item for item in tracks if str(item.get("semantic_role", "")).casefold()
                    in {"player", "avatar"}), None)
                if player is None:
                    return None, None, "player_position_unavailable"
                px, py = map(float, player.get("centroid", (0, 0)))
                dx, dy = x-px, y-py
                if mode == "avoid":
                    dx, dy = -dx, -dy
                direction = max((("right" if dx > 0 else "left", abs(dx)),
                                 ("down" if dy > 0 else "up", abs(dy))), key=lambda row: row[1])[0]
                action = self._tactical_direction_action(direction)
                if action is None:
                    return None, None, "directional_control_not_available"
            semantic = f"entity:{mode}:{ident}"
        elif recommendation.kind == "move":
            action = self._tactical_direction_action(str(proposal.get("direction")))
            if action is None:
                return None, None, "directional_control_not_available"
            semantic = f"move:{proposal['direction']}"
        elif recommendation.kind == "target":
            x = min(viewport[0] - 1, float(proposal["x"]) * viewport[0])
            y = min(viewport[1] - 1, float(proposal["y"]) * viewport[1])
            mode = proposal.get("mode", "interact")
            if mode == "interact":
                if not self.explorer._allow_mouse:
                    return None, None, "mouse_interaction_not_available"
                action = {"action": "click", "x": float(proposal["x"]),
                          "y": float(proposal["y"]), "coordinate_space": "normalized"}
            else:
                player = next((item for item in tracks if str(item.get("semantic_role", "")).casefold()
                    in {"player", "avatar"}), None)
                if player is None:
                    return None, None, "player_position_unavailable"
                px, py = map(float, player.get("centroid", (0, 0)))
                dx, dy = x-px, y-py
                if mode == "avoid":
                    dx, dy = -dx, -dy
                direction = max((("right" if dx > 0 else "left", abs(dx)),
                                 ("down" if dy > 0 else "up", abs(dy))), key=lambda row: row[1])[0]
                action = self._tactical_direction_action(direction)
                if action is None:
                    return None, None, "directional_control_not_available"
            semantic = f"target:{mode}:{round(float(proposal['x']), 3)}:{round(float(proposal['y']), 3)}"
        else:
            return None, None, "unsupported_recommendation_kind"
        if action is None:
            return None, None, "empty_action_proposal"
        if isinstance(action.get("duration"), (int, float)) and float(action["duration"]) > 1.0:
            return None, None, "proposed_action_duration_exceeds_tactical_limit"
        try:
            validation_action = dict(action)
            if validation_action.get("coordinate_space") == "normalized":
                validation_action["x"] = min(viewport[0] - 1, float(validation_action["x"]) * viewport[0])
                validation_action["y"] = min(viewport[1] - 1, float(validation_action["y"]) * viewport[1])
            validated_pixels = validate_competition_actions([validation_action],
                allowed_keys=self.explorer._allowed_keys,
                allow_clicks=self.explorer._allow_mouse, viewport=viewport,
                max_actions=1).actions[0]
        except (ValueError, TypeError, KeyError) as exc:
            return None, None, f"action_validation_failed:{type(exc).__name__}:{str(exc)[:120]}"
        validated = dict(validated_pixels)
        if action.get("coordinate_space") == "normalized":
            validated.update({key: action[key] for key in ("x", "y") if key in action})
            validated["coordinate_space"] = "normalized"
        target_entity_id = (str(recommendation.entity_id) if recommendation.kind == "entity" else None)
        candidate_id = self.explorer.register_tactical_candidate(validated,
            semantic_key=semantic, target_entity_id=target_entity_id,
            target_entity_mode=(str(proposal.get("mode")) if recommendation.kind == "entity" else None),
            expires_at_s=getattr(recommendation, "expires_at_s", None),
            scene_id=getattr(recommendation, "scene_id", scene_id),
            objective_id=getattr(recommendation, "objective_id", None))
        if candidate_id is None:
            return None, None, str(getattr(self.explorer, "last_candidate_registration_error",
                "candidate_registration_failed"))
        return candidate_id, validated, None

    def _canonical_tactical_action(self, action: Mapping[str, Any],
                                   viewport: tuple[int, int]) -> dict[str, Any]:
        """Normalize an action to comparable executor semantics for candidate matching."""
        candidate = dict(action)
        coordinate_space = candidate.pop("coordinate_space", None)
        if coordinate_space == "normalized":
            for name in ("x", "x1", "x2", "from_x"):
                if name in candidate:
                    candidate[name] = min(viewport[0] - 1, max(0.0,
                        float(candidate[name]) * viewport[0]))
            for name in ("y", "y1", "y2", "from_y"):
                if name in candidate:
                    candidate[name] = min(viewport[1] - 1, max(0.0,
                        float(candidate[name]) * viewport[1]))
        return dict(validate_competition_actions([candidate],
            allowed_keys=self.explorer._allowed_keys,
            allow_clicks=self.explorer._allow_mouse, viewport=viewport,
            max_actions=1).actions[0])

    def _tactical_direction_action(self, direction: str) -> dict[str, Any] | None:
        options = {"left": ("ArrowLeft", "a"), "right": ("ArrowRight", "d"),
                   "up": ("ArrowUp", "w"), "down": ("ArrowDown", "s")}
        key = next((candidate for candidate in options.get(direction, ())
                    if normalize_key(candidate) in self.explorer._allowed_keys), None)
        if key is None:
            return None
        normalized = normalize_key(key)
        if normalized in self.explorer._continuous_keys:
            return {"action": "set_keys", "keys": [normalized]}
        return {"action": "press_key", "key": normalized, "duration": .2}

    def _validate_tactical_visual_findings(self, recommendation: Any,
            observation: HarnessObservation, scene_id: str) -> list[dict[str, Any]]:
        """Only corroborate model findings when the current CPU tracker sees the same region."""
        findings = tuple(getattr(recommendation, "visual_findings", ()) or ())
        if not findings:
            return []
        frame = observation.visual_frame
        if frame is None or recommendation.episode_id != observation.episode_id:
            return [{"status": "rejected", "reason": "source_episode_or_frame_unavailable"}]
        width, height = frame.original_size
        tracks = self._current_entity_evidence()
        outcomes = []
        for finding in findings:
            nx0, ny0, nx1, ny1 = map(float, finding["bbox"])
            box = (nx0*width, ny0*height, nx1*width, ny1*height)
            role = str(finding["semantic_role"]).casefold()
            matched = None
            for track in tracks:
                if track.get("scene_id", scene_id) != scene_id:
                    continue
                track_role = str(track.get("semantic_role", "")).casefold()
                if role not in track_role and track_role not in role:
                    continue
                if float(track.get("confidence", 0.0)) < .55 or int(track.get("missed_observations", 0)):
                    continue
                candidate_box = track.get("bbox")
                if not isinstance(candidate_box, (tuple, list)) or len(candidate_box) != 4:
                    continue
                ix0, iy0 = max(box[0], candidate_box[0]), max(box[1], candidate_box[1])
                ix1, iy1 = min(box[2], candidate_box[2]), min(box[3], candidate_box[3])
                intersection = max(0, ix1-ix0) * max(0, iy1-iy0)
                area_a = max(1, box[2]-box[0]) * max(1, box[3]-box[1])
                area_b = max(1, candidate_box[2]-candidate_box[0]) * max(1, candidate_box[3]-candidate_box[1])
                if intersection / max(1, area_a + area_b - intersection) >= .2:
                    matched = track
                    break
            status = "corroborated" if matched else "pending_cpu_confirmation"
            outcomes.append({"status": status, "semantic_role": role,
                "entity_id": matched.get("track_id") if matched else finding.get("entity_id"),
                "source_frame_id": recommendation.frame_id,
                "confidence": float(finding.get("confidence", 0.0)),
                "reason": "overlapping_current_cpu_track" if matched else "no_matching_cpu_track"})
        metrics = self.metrics.setdefault("tactical", self.tactical_worker.metrics)
        metrics.setdefault("visual_findings", []).extend(outcomes)
        del metrics["visual_findings"][:-128]
        return outcomes

    def _tactical_authority_for(self, recommendation: Any,
                                candidate_id: str | None) -> tuple[str, float, str]:
        base_key = f"{recommendation.objective_id}|{recommendation.scene_id}"
        stats = self._tactical_outcome_stats.get(f"{base_key}|{candidate_id}",
            self._tactical_outcome_stats.get(base_key,
                self._tactical_outcome_stats.get(str(recommendation.objective_id), {})))
        positive = float(stats.get("positive", 0))
        negative = float(stats.get("negative", 0))
        total = positive + negative
        reliability = (positive + 1.0) / (total + 2.0)
        if candidate_id == getattr(self.explorer, "_active_trial_candidate_id", None):
            return "advisory", .12, "continues_active_action"
        signal = self.explorer.last_survival_signal
        urgent = bool(signal and (signal.health_loss or signal.threat_closing))
        if urgent and ("avoid" in str(candidate_id) or "avoid_threat" in str(candidate_id)):
            return "intervention", .5, "urgent_survival_evidence"
        age = max(0.0, time.monotonic() - recommendation.source_capture_s)
        expiry = getattr(recommendation, "expires_at_s", None)
        tactical_config = getattr(getattr(self, "tactical_worker", None), "config", None)
        freshness_ttl_s = float(getattr(tactical_config, "recommendation_ttl_s", 2.0))
        fresh = (float(expiry) > time.monotonic() if isinstance(expiry, (int, float))
                 else age <= freshness_ttl_s)
        if total >= 3 and reliability >= .7 and fresh:
            return "preferred", min(.45, .25 + (reliability - .7)), "confirmed_contextual_effectiveness"
        if total >= 2 and reliability <= .35:
            return "advisory", .08, "negative_contextual_effectiveness"
        self._tactical_recommendations_seen = getattr(
            self, "_tactical_recommendations_seen", 0) + 1
        if self._tactical_recommendations_seen % 5 == 0 and fresh:
            # Bounded exploration is needed to collect causal outcome evidence;
            # otherwise authority remains advisory forever because no tactical
            # recommendation is allowed to reach the executor.
            return "preferred", .28, "bounded_outcome_exploration"
        return "advisory", .15, "limited_outcome_evidence"

    def record_tactical_dispatch(self, record: dict[str, Any]) -> None:
        execution_id = str(record.get("execution_id") or "")
        if not execution_id or not record.get("request_id"):
            return
        if execution_id in self._tactical_dispatches_by_execution:
            return
        self._tactical_dispatches_by_execution[execution_id] = dict(record)
        tactical = self.metrics.setdefault("tactical", self.tactical_worker.metrics)
        tactical["dispatched"] = int(tactical.get("dispatched", 0)) + 1
        tactical["dispatch_event_count"] = int(tactical.get("dispatch_event_count", 0)) + 1
        event = {key: record.get(key) for key in (
            "request_id", "execution_id", "trial_id", "candidate_id", "objective_id",
            "scene_id", "changed_cpu_decision", "behavior", "target_id",
            "expected_effect")}
        events = tactical.setdefault("dispatch_events", [])
        events.append(event)
        del events[:-64]
        writer = getattr(self, "trace_writer", None)
        if writer is not None:
            writer.emit("tactical.recommendation_dispatch", event,
                correlations={key: event[key] for key in (
                    "request_id", "execution_id", "trial_id") if event.get(key)},
                critical=True)
        while len(self._tactical_dispatches_by_execution) > 512:
            self._tactical_dispatches_by_execution.pop(next(iter(self._tactical_dispatches_by_execution)))

    def _remember_tactical_trial_selection(self, trial_id: str,
            selection: Mapping[str, Any], *, objective_id: str, scene_id: str,
            kind: str) -> None:
        """Keep recommendation provenance attached to a continuing CPU trial."""
        if not trial_id or not selection.get("request_id") or not selection.get("selected"):
            return
        provenance = {
            "request_id": str(selection["request_id"]),
            "candidate_id": str(selection.get("candidate_id") or ""),
            "objective_id": str(objective_id), "kind": str(kind),
            "scene_id": str(scene_id), "selected": True,
            "changed_cpu_decision": bool(selection.get("changed_cpu_decision")),
            "cpu_preferred_candidate_id": selection.get("cpu_preferred_candidate_id"),
            "arbitrated_at_monotonic_s": selection.get("arbitrated_at_monotonic_s"),
            "behavior": selection.get("behavior"),
            "target_id": selection.get("target_id"),
            "expected_effect": selection.get("expected_effect"),
            "trial_id": trial_id,
        }
        self._tactical_trial_provenance[trial_id] = {
            key: value for key, value in provenance.items() if value is not None}
        while len(self._tactical_trial_provenance) > 256:
            self._tactical_trial_provenance.pop(next(iter(self._tactical_trial_provenance)))

    def _record_tactical_reward(self, event: RewardEvent) -> None:
        dispatch = next((self._tactical_dispatches_by_execution.get(str(execution_id))
            for execution_id in event.attributed_execution_ids
            if self._tactical_dispatches_by_execution.get(str(execution_id))), None)
        if dispatch is None:
            return
        label = {"beneficial": "positive", "detrimental": "negative",
                 "neutral": "neutral", "uncertain": "unknown"}.get(event.classification, "unknown")
        stats = self._tactical_outcome_stats.setdefault(str(dispatch.get("objective_id") or "primary"),
            {"positive": 0, "negative": 0, "neutral": 0, "unknown": 0})
        # Agreement is reported, but only a changed CPU decision updates tactical
        # authority; otherwise the CPU recommendation remains the causal baseline.
        if dispatch.get("changed_cpu_decision"):
            stats[label] += 1
            for context_key in (f"{dispatch.get('objective_id') or 'primary'}|{dispatch.get('scene_id') or 'unknown'}",
                                f"{dispatch.get('objective_id') or 'primary'}|{dispatch.get('scene_id') or 'unknown'}|{dispatch.get('candidate_id') or 'unknown'}"):
                contextual = self._tactical_outcome_stats.setdefault(context_key,
                    {"positive": 0, "negative": 0, "neutral": 0, "unknown": 0})
                contextual[label] += 1
        self.metrics.setdefault("tactical", self.tactical_worker.metrics)
        outcome_record = {
            "request_id": dispatch.get("request_id"), "execution_id": dispatch.get("execution_id"),
            "reward_event_id": event.reward_event_id, "classification": label,
            "reward": event.reward, "attribution_confidence": event.attribution_confidence,
            "changed_cpu_decision": bool(dispatch.get("changed_cpu_decision")),
            "behavior": dispatch.get("behavior"), "target_id": dispatch.get("target_id"),
            "expected_effect": dispatch.get("expected_effect")}
        self.metrics["tactical"].setdefault("outcome_events", []).append(outcome_record)
        writer = getattr(self, "trace_writer", None)
        if writer is not None:
            writer.emit("tactical.outcome", outcome_record,
                correlations={key: outcome_record[key] for key in
                    ("request_id", "execution_id", "reward_event_id") if outcome_record.get(key)})

    def _release_screenshot_lease(self, proposal_id: str | None) -> None:
        if not proposal_id:
            return
        owner = self._screenshot_lease_owners.pop(proposal_id, None)
        store = getattr(self, "_ram_screenshot_store", None)
        if owner and store is not None:
            store.release(owner)

    def _pin_proposal_screenshot(self, proposal: StrategicProposal) -> None:
        store = getattr(self, "_ram_screenshot_store", None)
        source = proposal.request.source_screenshot_path
        if store is None or not source:
            return
        path = Path(source)
        if not store.has(path):
            return
        owner = f"proposal:{proposal.proposal_id}"
        store.pin((path,), owner)
        self._screenshot_lease_owners[proposal.proposal_id] = owner

    def _collect_completed(self) -> StrategicProposal | None:
        task = self._task
        if task is None or not task.done():
            return None
        request_id = self._task_request_id
        self._task = None
        self._task_request_id = None
        self._task_request_type = None
        request_event = next((event for event in reversed(self.metrics.get("inference_events", ()))
            if event.get("request_id") == request_id), {})
        request_type = request_event.get("request_type")

        def record_capability_outcome(outcome: str, reason: str | None = None,
                                      proposal_id: str | None = None) -> None:
            self._record_capability_request_outcome(request_id, request_type,
                outcome, reason, proposal_id)

        def record_capability_failure(outcome: str, reason: str) -> None:
            record_capability_outcome(outcome, reason)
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
                    "failure_class": classify_inference_failure(state="cancelled",
                        reason="request task was cancelled before producing a proposal"),
                    "at_monotonic_s": time.monotonic(),
                })
            record_capability_failure("cancelled", "request cancelled before producing a proposal")
            return None
        except ValueError as exc:
            self._record_rejection(f"response_parse_error:{exc}")
            self.metrics["inference_requests_completed"] += 1
            self.metrics["inference_events"].append({"request_id": request_id,
                "state": "parsing_failed", "failure_class": classify_inference_failure(
                    state="parsing_failed", reason=str(exc)), "reason": str(exc)[:300]})
            if self.response_mode in {"v5-structured", "v5.1-structured", "v6-structured", "compact-structured", *V7_RESPONSE_MODES}:
                self.metrics["structured_response_invalid"] += 1
            record_capability_failure("response_parse_failed", str(exc))
            return None
        except Exception as exc:
            self.metrics["inference_errors"].append(f"{type(exc).__name__}: {exc}")
            self.metrics["inference_requests_completed"] += 1
            state = "timed_out" if isinstance(exc, TimeoutError) else "failed"
            if state == "timed_out":
                self.metrics["inference_requests_timed_out"] += 1
            self.metrics["inference_events"].append({"request_id": request_id,
                "state": state, "failure_class": classify_inference_failure(
                    state=state, reason=f"{type(exc).__name__}: {exc}"),
                "reason": f"{type(exc).__name__}: {exc}"[:300]})
            record_capability_failure(state, f"{type(exc).__name__}: {exc}")
            return None
        # Older callers and replay fixtures may not have recorded the request
        # metadata event. The immutable proposal request is authoritative.
        request_id = proposal.request.request_id
        request_type = getattr(proposal.request, "request_type", request_type or "minimal_coaching")
        self.metrics["proposals_received"] += 1
        self.metrics["inference_requests_completed"] += 1
        self.metrics["inference_events"].append({"request_id": proposal.request.request_id,
            "state": "completed", "proposal_id": proposal.proposal_id})
        if proposal.request.episode_id != self._episode_id:
            if proposal.generated_runtime is not None:
                self._pending_runtime_cleanup.append(proposal.generated_runtime)
            self.metrics["proposals_rejected"] += 1
            self.metrics["proposal_events"].append({"proposal_id": proposal.proposal_id,
                "request_id": proposal.request.request_id, "state": "cross_episode_rejected"})
            record_capability_outcome("cross_episode_rejected",
                "response belongs to an obsolete episode", proposal.proposal_id)
            return None
        self.metrics["proposal_events"].append({"proposal_id": proposal.proposal_id,
            "request_id": proposal.request.request_id, "state": "produced"})
        # Historical callers and focused tests may construct a proposal with
        # the pre-request-type request shape. Treat it as ordinary coaching.
        request_type = getattr(proposal.request, "request_type", "minimal_coaching")
        # Focused requests update their durable knowledge domains directly. They
        # must never replace the active gameplay proposal with their empty coach
        # contract. Their discoveries are independent of immediate guidance age.
        diagnostic_types = {"objective_understanding", "indicator_discovery",
            "entity_discovery", "mechanics_discovery", "rejection_investigation"}
        if request_type in diagnostic_types:
            self._commit_strategic_update(proposal)
            if (request_type == "objective_understanding" and self._proposal is None and
                    proposal.guidance is not None and
                    proposal.guidance.immediate_objective.strip()):
                # First-response guidance is allowed to seed an empty strategy;
                # later diagnostic responses can never replace active guidance.
                self._proposal = proposal
                self._pin_proposal_screenshot(proposal)
            committed = bool(proposal.proposal_id in self._committed_update_ids)
            outcome = "knowledge_committed" if committed else "no_actionable_finding"
            if request_type == "objective_understanding":
                status = self.strategic_state.get("objective_model_status") or {}
                committed = status.get("source_request_id") == proposal.request.request_id
                outcome = "knowledge_committed" if committed else "invalid_or_missing_objective"
            elif request_type == "indicator_discovery":
                found = proposal.request.request_id in getattr(
                    self, "_indicator_discovery_request_by_id", {}).values()
                outcome = "knowledge_committed" if found else "no_actionable_finding"
            elif request_type == "entity_discovery":
                source_observation = proposal.request.observation_id
                found = any(item.source_observation_id == source_observation
                    for item in getattr(self, "visual_entity_descriptions", ()))
                outcome = "knowledge_committed" if found else "no_actionable_finding"
            reason = None
            if outcome != "knowledge_committed":
                failure_sources = {
                    "entity_discovery": ("visual_entity_validation_errors",
                        "response contained no validated entity description for its source observation"),
                    "indicator_discovery": ("indicator_validation_errors",
                        "response contained no registered objective indicator"),
                    "rejection_investigation": ("visual_finding_errors",
                        "response contained no validated rejection finding"),
                    "mechanics_discovery": ("mechanics_validation_errors",
                        "response contained no validated testable mechanics hypothesis"),
                }
                source, fallback = failure_sources.get(request_type, (None,
                    "response contained no validated finding"))
                failures = [item for item in self.metrics.get(source, ())
                    if item.get("request_id") == proposal.request.request_id] if source else []
                if request_type == "rejection_investigation" and not failures:
                    failures = [item for item in self.metrics.get("visual_finding_errors", ())
                        if item.get("request_id") == proposal.request.request_id]
                reason = ("; ".join(str(item.get("reason", "validation_failed"))
                    for item in failures[:3]) if failures else fallback)
            record_capability_outcome(outcome, reason, proposal.proposal_id)
            return None
        if request_type == "lifecycle_recovery":
            # Lifecycle findings and a proposed recovery action are transient;
            # gameplay strategy remains stored independently in _proposal.
            self._commit_strategic_update(proposal)
            committed = proposal.proposal_id in self._committed_update_ids
            record_capability_outcome(
                "lifecycle_evidence_committed" if committed else "no_actionable_finding",
                None if committed else "response supplied no validated lifecycle update",
                proposal.proposal_id)
            return proposal
        if self._proposal is not None:
            self._release_screenshot_lease(self._proposal.proposal_id)
        self._proposal = proposal
        self._pin_proposal_screenshot(proposal)
        record_capability_outcome("proposal_produced",
            "validated proposal awaits applicability and arbitration",
            proposal.proposal_id)
        return proposal

    def _emit_v81_event(self, kind: str, observation: HarnessObservation,
                        scene_id: str, evidence: tuple[str, ...]) -> None:
        event = self.strategic_event_detector.emit(
            kind, observation_id=observation.observation_id or f"step:{observation.step_index}",
            scene_id=scene_id, evidence=evidence)
        if event is None:
            return
        self.metrics["strategic_events"][kind] = int(
            self.metrics["strategic_events"].get(kind, 0)) + 1
        record = {"event_id": event.event_id, "kind": event.kind,
            "priority": event.priority, "observation_id": event.observation_id,
            "scene_id": event.scene_id, "monotonic_s": event.monotonic_s,
            "evidence": list(event.evidence)}
        self.metrics["strategic_event_log"].append(record)
        self.metrics["reflection_events"].append(record)
        writer = getattr(self, "trace_writer", None)
        if writer is not None:
            writer.emit("strategy.event", record, elapsed_s=observation.t,
                correlations={"observation_id": event.observation_id},
                critical=event.priority >= 75)

    def _observe_strategic_events(self, observation: HarnessObservation,
                                  scene_id: str, effects: list[Any]) -> None:
        signal = self.explorer._last_signal
        evidence = tuple(getattr(signal, "evidence", ()) or ())
        actual = [item for item in effects if getattr(item, "actual_input", False)]
        candidates = [item.candidate_id for item in self.temporal_memory._effects
                      if getattr(item, "actual_input", False) and item.candidate_id]
        action_loop = len(candidates) >= 5 and len(set(candidates[-5:])) <= 2
        controller_failure = bool(self._active_generated_runtime is not None and
                                  getattr(self._active_generated_runtime, "_closed", False))
        controller_handoff = any("handoff" in str(item).lower() for item in evidence)
        death_or_restart = any(any(word in str(item).lower()
                                  for word in ("death", "restart", "game over"))
                               for item in evidence)
        visible_progress = bool(getattr(signal, "progress", None) is not None and
                                any("progress" in str(item).lower() for item in evidence))
        mechanic_candidate = any("mechanic" in str(item).lower() for item in evidence)
        observation_id = observation.observation_id or f"step:{observation.step_index}"
        emitted = self.strategic_event_detector.observe(
            observation_id=observation_id, scene_id=scene_id,
            elapsed_s=float(observation.t), evidence=evidence,
            stagnant=bool(getattr(signal, "stagnated", False)), action_loop=action_loop,
            controller_failure=controller_failure, controller_handoff=controller_handoff,
            death_or_restart=death_or_restart, visible_progress=visible_progress,
            mechanic_candidate=mechanic_candidate)
        for event in emitted:
            counts = self.metrics["strategic_events"]
            counts[event.kind] = int(counts.get(event.kind, 0)) + 1
            record = {"event_id": event.event_id, "kind": event.kind,
                      "priority": event.priority, "observation_id": event.observation_id,
                      "scene_id": event.scene_id, "monotonic_s": event.monotonic_s,
                      "evidence": list(event.evidence)}
            self.metrics["strategic_event_log"].append(record)
            self.metrics["reflection_events"].append(record)
            writer = getattr(self, "trace_writer", None)
            if writer is not None:
                writer.emit("strategy.event", record, elapsed_s=observation.t,
                            correlations={"observation_id": event.observation_id},
                            critical=event.priority >= 75)
        loop_event = next((event for event in emitted
            if event.kind in {"action_loop", "stagnation"}), None)
        if loop_event is not None:
            recent_trials = [row["trial_id"] for row in list(self.action_sequence_memory.trials)[-5:]]
            reward_trials = {trial_id for reward in self._last_reward_events
                for trial_id in reward.attributed_trial_ids}
            fresh_rejection = any(item.get("cue_observation_id") == observation_id
                for item in self.rejection_feedback.events)
            unexplained_trials = [trial_id for trial_id in recent_trials
                if trial_id not in reward_trials]
            if unexplained_trials and not fresh_rejection:
                updated = self.action_sequence_memory.observe_outcome(
                    event_id=f"stagnation:{loop_event.event_id}",
                    trial_ids=tuple(unexplained_trials), reward=-.25)
                if updated:
                    record = {"event_id": loop_event.event_id,
                        "trial_ids": unexplained_trials,
                        "outcome": "repeated_stagnation", "sequence_updates": updated}
                    self.metrics.setdefault("action_sequence_learning_updates", []).append(record)
                    writer = getattr(self, "trace_writer", None)
                    if writer is not None:
                        writer.emit("learning.action_sequence", record,
                            correlations={"observation_id": observation_id,
                                "strategic_event_id": loop_event.event_id}, critical=True)
        if emitted:
            self._v7_trigger_events = tuple({
                "event_id": event.event_id, "kind": event.kind,
                "priority": event.priority, "observation_id": event.observation_id,
                "scene_id": event.scene_id, "evidence": event.evidence,
                "monotonic_s": event.monotonic_s,
            } for event in emitted)
        if self._active_strategy_trial is not None:
            trial = self._active_strategy_trial
            objective_events = [item for item in self._last_reward_events
                if (not trial.objective_id or item.objective_id == trial.objective_id)]
            attributed_rewards = [item for item in objective_events
                if item.attributed_execution_ids and item.attribution_confidence >=
                    self.objective_reward_engine.min_attribution_confidence]
            objective_reward = (sum(item.reward for item in attributed_rewards)
                                if attributed_rewards else None)
            event_text = " ".join(str(item).lower() for item in evidence)
            objective_completed = any(term in event_text for term in
                ("objective complete", "objective completed", "target reached", "level complete"))
            status = assess_trial_outcome(
                trial,
                visual_change=getattr(signal, "visual_change", None),
                stagnant=getattr(signal, "stagnated", None),
                actual_input=bool(actual), objective_progress=visible_progress,
                objective_reward=objective_reward, objective_completed=objective_completed,
                objective_failed=controller_failure,
                applicability_valid=(not bool(getattr(signal, "scene_changed", False))))
            self._strategy_last_outcome = status
            self.strategic_event_detector.adapt_review_frequency(
                productive=status == "productive", uncertain=status == "uncertain")
            if objective_completed and trial.objective_id:
                self._completed_objective_ids.add(trial.objective_id)
                model = self.strategic_state.get("objective_model")
                if model:
                    next_id = next_intermediate_objective(
                        model, trial.objective_id,
                        unavailable_ids=self._completed_objective_ids)
                    if next_id:
                        next_model = select_current_objective(model, next_id)
                        self.strategic_state["objective_model"] = next_model
                        self.strategic_state.setdefault("scene_state", {})[
                            "addressed_objective_id"] = next_id
                        selected = next(item for item in next_model["intermediate"]
                                        if item["id"] == next_id)
                        self.strategic_state["scene_state"]["sub_objective"] = selected["claim"]["text"]
                    else:
                        completed_model = copy.deepcopy(model)
                        completed_model["current_id"] = ""
                        self.strategic_state["objective_model"] = completed_model
                        self.strategic_state.setdefault("scene_state", {})[
                            "addressed_objective_id"] = "primary"
                        self.strategic_state["scene_state"]["sub_objective"] = (
                            completed_model["primary"]["text"])
                    self._refresh_objective_dependents(trial.objective_id, observation,
                        reason="sub_objective_completed")
                self.strategic_event_detector.emit("objective_completed",
                    observation_id=observation_id, scene_id=scene_id,
                    evidence=evidence or ("objective completion evidence",))
            if status in {"completed", "failed", "stagnant", "regressing"}:
                trial.status = status
                self._strategy_last_outcome = status
                lifecycle = {"strategy_id": trial.strategy_id, "version": trial.version,
                    "status": status, "objective": trial.objective,
                    "objective_id": trial.objective_id, "approach": trial.approach,
                    "execution_mechanisms": list(trial.execution_mechanisms),
                    "progress_value": trial.progress_value,
                    "positive_rewards": trial.positive_rewards,
                    "negative_rewards": trial.negative_rewards,
                    "lifetime_s": max(0.0, time.monotonic() - trial.started_at_monotonic_s),
                    "observation_id": observation_id}
                self.metrics["strategy_lifecycles"].append(lifecycle)
                history = self.strategic_event_detector.record_strategy_outcome(
                    objective_id=trial.objective_id or "primary", approach=trial.approach or trial.decision,
                    mechanism=(trial.execution_mechanisms[-1] if trial.execution_mechanisms else "cpu"),
                    status=status, scene_id=scene_id, progress=trial.progress_value)
                self._strategy_history.append(history)
                self.metrics["strategy_history"].append(history)
                del self._strategy_history[:-32]
                del self.metrics["strategy_history"][:-32]
                mechanism = history["mechanism"]
                mechanism_key = f"{mechanism}|{trial.objective_id or 'primary'}|{scene_id}"
                aggregate = self._strategy_mechanism_stats.setdefault(mechanism_key,
                    {"trials": 0.0, "productive": 0.0, "failures": 0.0, "progress": 0.0,
                     "duration_s": 0.0, "progress_per_execution_second": 0.0})
                aggregate["trials"] += 1
                aggregate["productive"] += float(status in {"productive", "completed"})
                aggregate["failures"] += float(status in {"failed", "stagnant", "regressing"})
                aggregate["progress"] += trial.progress_value
                aggregate["duration_s"] += history["monotonic_s"] - trial.started_at_monotonic_s
                aggregate["progress_per_execution_second"] = aggregate["progress"] / max(
                    aggregate["duration_s"], 1e-6)
                self.metrics["strategy_mechanism_outcomes"].append({**history,
                    "strategy_id": trial.strategy_id, "objective_id": trial.objective_id})
                writer = getattr(self, "trace_writer", None)
                if writer is not None:
                    writer.emit("strategy.assessment", lifecycle,
                        correlations={"strategy_id": trial.strategy_id,
                                      "observation_id": observation_id}, critical=True)
                assessments = self.metrics["strategy_assessments"]
                assessments[status] = int(assessments.get(status, 0)) + 1
                self.metrics["objective_strategy_outcomes"].append({
                    "strategy_id": trial.strategy_id, "objective_id": trial.objective_id,
                    "status": status, "reward": objective_reward,
                    "evidence_observation_id": observation_id})
                self.strategic_event_detector.emit(
                    "strategy_success" if status == "completed" else "strategy_failure",
                    observation_id=observation_id, scene_id=scene_id,
                    evidence=evidence or ("actual action outcome",))
                self._active_strategy_trial = None

    def _advance_lifecycle_entry_objective(self, observation: HarnessObservation, *,
                                           previous_state: str, current_state: str,
                                           transition: str | None,
                                           evidence: tuple[str, ...]) -> None:
        """Align the current objective with a verified transition into play."""
        if not transition or current_state != "active" or previous_state == "active":
            return
        prior = self.strategic_state.get("objective_model")
        updated, completed_id = advance_lifecycle_entry_objective(
            prior, previous_state=previous_state, current_state=current_state,
            completed_ids=self._completed_objective_ids)
        if not completed_id or updated is None:
            return
        self._completed_objective_ids.add(completed_id)
        self.strategic_state["objective_model"] = updated
        selected = next((item for item in updated.get("intermediate", ())
            if item.get("id") == updated.get("current_id")), None)
        scene_state = self.strategic_state.setdefault("scene_state", {})
        scene_state["addressed_objective_id"] = updated.get("current_id") or "primary"
        scene_state["sub_objective"] = (selected["claim"]["text"] if selected else
            updated.get("primary", {}).get("text", ""))
        scene_state["objective"] = updated.get("primary", {}).get("text", "")
        # The confirmed transition has already advanced this objective locally.
        # A second objective request would repeat that work and delay current
        # scene entity discovery, so keep the next request slot available.
        self._objective_refresh_pending = False
        self._refresh_objective_dependents(completed_id, observation,
            reason="objective_completed_by_lifecycle_transition")
        change = {"reason": "verified_lifecycle_transition_completed_entry_objective",
            "transition": transition, "previous_objective_id": completed_id,
            "current_objective_id": scene_state["addressed_objective_id"],
            "current_objective": scene_state["sub_objective"],
            "evidence": list(evidence), "observation_id": observation.observation_id,
            "refresh_pending": False}
        self.metrics.setdefault("objective_changes", []).append(change)
        writer = getattr(self, "trace_writer", None)
        if writer is not None:
            writer.emit("strategy.objectives", change, elapsed_s=observation.t,
                correlations={"observation_id": observation.observation_id,
                    "scene_id": observation.scene_id, "episode_id": observation.episode_id},
                critical=True)

    def _refresh_objective_dependents(self, previous_objective_id: str,
                                      observation: HarnessObservation, *, reason: str) -> None:
        """Rebind or invalidate objective-scoped guidance and active behavior."""
        model = self.strategic_state.get("objective_model") or {}
        current_id = str(model.get("current_id") or "primary")
        selected = next((item for item in model.get("intermediate", ())
            if item.get("id") == current_id), None)
        current_text = ((selected or model.get("primary") or {}).get("claim", {}).get("text")
            if selected else (model.get("primary") or {}).get("text", ""))
        guidance = self.strategic_state.get("tactical_guidance")
        if isinstance(guidance, dict) and guidance.get("objective_id") == previous_objective_id:
            guidance.update({"objective_id": current_id,
                "immediate_objective": current_text or "",
                "preferred_actions": [], "ineffective_actions": [],
                "requires_refresh": True})
        behavior = self._active_reusable_behavior
        if not isinstance(behavior, dict):
            return
        applicability = behavior.get("applicability", {})
        behavior_objective_id = ((applicability.get("objective_id") or
            behavior.get("objective_id")) if isinstance(applicability, dict) else
            behavior.get("objective_id"))
        if behavior_objective_id != previous_objective_id:
            return
        event = {"state": "interrupted", "reason": reason,
            "behavior_type": behavior.get("behavior_type"),
            "objective_id": previous_objective_id,
            "next_objective_id": current_id,
            "observation_id": observation.observation_id}
        self.metrics.setdefault("reusable_behavior_events", []).append(event)
        writer = getattr(self, "trace_writer", None)
        if writer is not None:
            writer.emit("behavior.lifecycle", event, elapsed_s=observation.t,
                correlations={"observation_id": observation.observation_id,
                    "candidate_id": self.explorer._strategic_behavior_candidate_id,
                    "scene_id": self.scene_id, "episode_id": observation.episode_id})
        self._active_reusable_behavior = None
        self._active_behavior_started_s = None
        self._active_behavior_progress = {}
        self.explorer._behavior_state.clear()

    def _record_rejection(self, reason: str) -> None:
        reasons = self.metrics.setdefault("rejection_reasons", {})
        reasons[reason] = int(reasons.get(reason, 0)) + 1

    def _set_macro_effective_mode(self, proposal: StrategicProposal, *,
                                  mode: str, reason: str,
                                  execution_owner: str | None = None) -> None:
        update = proposal.staged_strategic_update
        if update:
            strategy = update.get("scene_state", {}).get("strategy")
            if isinstance(strategy, dict):
                strategy["execution_mode"] = mode
                strategy["controller_requested"] = mode == "controller"
        if (proposal.proposal_id in self._committed_update_ids and
                self._strategic_state_owner_proposal_id == proposal.proposal_id):
            strategy = self.strategic_state.get("scene_state", {}).get("strategy")
            if isinstance(strategy, dict):
                strategy["execution_mode"] = mode
                strategy["controller_requested"] = mode == "controller"
        event = next((item for item in reversed(self.metrics["response_mode_events"])
                      if item.get("proposal_id") == proposal.proposal_id), None)
        if event is None:
            return
        previous_mode = event.get("effective_mode")
        if previous_mode != mode:
            modes = self.metrics["response_modes"]
            if previous_mode in modes:
                modes[previous_mode] = max(0, int(modes[previous_mode]) - 1)
            modes[mode] = int(modes.get(mode, 0)) + 1
            event["effective_mode"] = mode
        event["effective_reason"] = reason
        event["arbitration_outcome"] = reason
        if execution_owner is not None:
            event["effective_execution_owner"] = execution_owner
        if reason == "suppressed_by_active_controller":
            execution_owner = execution_owner or (
                getattr(self._active_generated_runtime, "controller_id", None) or "controller")
            self._record_macro_selection(proposal, mode="controller", execution_owner=execution_owner)
        elif event.get("executed_mode") is None:
            previous_selected = event.get("selected_mode")
            counts = self.metrics.setdefault("response_selected_modes", {})
            if previous_selected != mode:
                if previous_selected in counts:
                    counts[previous_selected] = max(0, int(counts[previous_selected]) - 1)
                counts[mode] = int(counts.get(mode, 0)) + 1
            event["selected_mode"] = mode
        if execution_owner is not None and (
                event.get("executed_mode") is None or reason == "suppressed_by_active_controller"):
            event["execution_owner"] = execution_owner

    def _record_macro_selection(self, proposal: StrategicProposal, *, mode: str,
                                execution_owner: str, executed: bool = False) -> None:
        event = next((item for item in reversed(self.metrics["response_mode_events"])
                      if item.get("proposal_id") == proposal.proposal_id), None)
        if event is None:
            return
        old_selected = event.get("selected_mode")
        selected_counts = self.metrics.setdefault("response_selected_modes", {})
        if old_selected != mode:
            if old_selected in selected_counts:
                selected_counts[old_selected] = max(0, int(selected_counts[old_selected]) - 1)
            selected_counts[mode] = int(selected_counts.get(mode, 0)) + 1
        event["selected_mode"] = mode
        event["execution_owner"] = execution_owner
        if executed:
            if event.get("executed_mode") is None:
                counts = self.metrics.setdefault("response_executed_modes", {})
                counts[mode] = int(counts.get(mode, 0)) + 1
            event["executed_mode"] = mode
            event["executed_inputs"] = int(event.get("executed_inputs", 0)) + 1
            macro_id = getattr(proposal, "macro_id", None)
            if mode == "macro" and macro_id and macro_id not in self.execution_progress_tracker.records:
                self._productive_macro_sources[macro_id] = proposal
                guidance = proposal.guidance
                definition = (proposal.staged_strategic_update or {}).get("program_definition", {})
                outcome = self.execution_progress_tracker.start(macro_id,
                    execution_type="macro",
                    objective=(definition.get("objective") or
                        (guidance.immediate_objective if guidance else proposal.request.objective)),
                    expected_progress=(tuple(definition.get("expected_progress", ())) or
                        (guidance.expected_outcomes if guidance else ())),
                    applicability={**proposal.applicability_conditions,
                        **definition.get("applicability", {})},
                    timestamp_s=time.monotonic(),
                    completion_condition=(definition.get("completion_condition") or
                        proposal.applicability_conditions.get("completion_condition", {})),
                    failure_condition=(definition.get("failure_condition") or
                        proposal.applicability_conditions.get("failure_condition", {})),
                    max_repetitions=2,
                    repetition_count=proposal.repetition_count,
                    duration_budget_s=proposal.program_budget_s,
                    recommended_window_s=min(self.macro_horizon_s, max(.2,
                        getattr(proposal.action_program, "duration_s", 1.0))))
                self.metrics["execution_objectives"].append({"state": "started", "program": outcome.to_dict()})

    def _build_productive_repeat(self, observation: HarnessObservation) -> StrategicProposal | None:
        while self._productive_repeat_queue:
            prior_id = self._productive_repeat_queue.pop(0)
            prior = self._productive_macro_sources.get(prior_id)
            record = self.execution_progress_tracker.records.get(prior_id)
            if prior is None or record is None or not prior.action_program:
                continue
            remaining = record.duration_budget_s - record.duration_consumed_s
            if record.repetition_count >= record.max_repetitions or remaining <= 0:
                continue
            if (observation.episode_id != prior.request.episode_id or
                    not observation.screenshot_path or self.lifecycle_manager.state != "active"):
                continue
            # Check the original proposal's applicability before refreshing its
            # provenance. Otherwise refreshing source_scene_id would conceal a
            # scene change that should invalidate the learned program.
            original_failures = self._applicability_failures(prior, observation)
            if original_failures:
                self.metrics.setdefault("productive_repeat_rejections", []).append({
                    "macro_id": prior_id, "reasons": original_failures,
                    "observation_id": observation.observation_id})
                continue
            program_failures = self._program_applicability_failures(
                record.applicability, scene_id=self.scene_id,
                lifecycle=self.lifecycle_manager.state,
                objective_id=str((self.strategic_state.get("objective_model") or {}).get("current_id") or "primary"),
                entities=self._current_entity_evidence())
            if program_failures:
                self.metrics.setdefault("productive_repeat_rejections", []).append({
                    "macro_id": prior_id, "reasons": program_failures,
                    "observation_id": observation.observation_id})
                continue
            completion = ExecutionProgressTracker.condition_met(
                record.completion_condition,
                indicators={item.indicator_id: item.value for item in
                    self.objective_reward_engine.last_measurements if item.valid},
                entities=self._current_entity_evidence(),
                lifecycle_state=self.lifecycle_manager.state)
            failure = ExecutionProgressTracker.condition_met(
                record.failure_condition,
                indicators={item.indicator_id: item.value for item in
                    self.objective_reward_engine.last_measurements if item.valid},
                entities=self._current_entity_evidence(),
                lifecycle_state=self.lifecycle_manager.state)
            if failure is True:
                record.decision = "interrupt"
                continue
            if self.execution_progress_tracker.repetition_policy(prior_id,
                    applicable=True, completion_met=completion,
                    remaining_budget_s=remaining) != "repeat_productive":
                continue
            try:
                constraints = self._macro_runtime_constraints()
                program = compile_action_program(prior.action_program.source,
                    allowed_keys=constraints.allowed_keys or None,
                    allow_mouse=constraints.allow_mouse,
                    width=constraints.viewport[0], height=constraints.viewport[1],
                    max_horizon_s=min(self.macro_horizon_s, remaining,
                        record.recommended_window_s),
                    scene_dependent=prior.action_program.scene_dependent,
                    repeat_interval_ms=self.discrete_key_interval_ms)
            except (ActionProgramError, ValueError):
                continue
            now = time.monotonic()
            req = replace(prior.request, request_id=uuid.uuid4().hex,
                observation_id=observation.observation_id or "",
                observation_monotonic_s=now, deadline_monotonic_s=now + .2,
                source_scene_id=self.scene_id,
                source_screenshot_path=str(observation.screenshot_archive_path or observation.screenshot_path),
                candidate_ids=tuple(item["id"] for item in self.explorer.action_candidates()))
            repeat = replace(prior, request=req, created_at_monotonic_s=now,
                action_program=program, proposal_id=uuid.uuid4().hex,
                macro_id=uuid.uuid4().hex, guidance=None, staged_strategic_update=None,
                repetition_count=record.repetition_count + 1,
                program_budget_s=remaining,
                response_reason="repeat previously productive program after fresh validation")
            failures = self._applicability_failures(repeat, observation)
            if failures:
                self.metrics.setdefault("productive_repeat_rejections", []).append({
                    "macro_id": prior_id, "reasons": failures,
                    "observation_id": observation.observation_id})
                continue
            self.metrics.setdefault("productive_repeat_events", []).append({
                "source_macro_id": prior_id, "macro_id": repeat.macro_id,
                "repetition_count": repeat.repetition_count,
                "observation_id": observation.observation_id,
                "duration_budget_remaining_s": remaining})
            self.metrics["response_mode_events"].append({"proposal_id": repeat.proposal_id,
                "selected_mode": "macro", "executed_mode": None,
                "source": "productive_repeat"})
            return repeat
        return None

    def _register_macro_compilation_attempt(self, macro_id: str | None,
                                            proposal_id: str | None, *,
                                            controller_id: str | None = None) -> bool:
        """Count each macro compiler invocation once, regardless of its source."""
        if not macro_id or macro_id in self._macro_compilation_attempt_ids:
            return False
        self._macro_compilation_attempt_ids.add(macro_id)
        self.metrics["macro_compilation_attempts"] += 1
        self.metrics["macro_events"].append({"macro_id": macro_id,
            "proposal_id": proposal_id, "controller_id": controller_id,
            "state": "compilation_attempted"})
        return True

    def _record_runtime_macro_compilation(self, proposal: StrategicProposal, *,
                                          success: bool, reason: str | None = None) -> None:
        """Finish V7.1 compilation accounting after GGA runtime adaptation and validation."""
        if self.response_mode not in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES}:
            return
        if success:
            if any(event.get("macro_id") == proposal.macro_id and event.get("state") == "compiled"
                   for event in self.metrics["macro_events"]):
                return
            self.metrics["macro_compilation_successes"] += 1
            self.metrics["macro_events"].append({
                "macro_id": proposal.macro_id, "proposal_id": proposal.proposal_id,
                "state": "compiled", "reason": None,
            })
            return
        failure = (reason or "runtime macro adaptation failed")[:300]
        self.metrics["macro_parse_failures"] += 1
        self.metrics["macro_failure_reasons"][failure] = int(
            self.metrics["macro_failure_reasons"].get(failure, 0)) + 1
        self.metrics["macro_compilation_failure_reasons"][failure] = int(
            self.metrics["macro_compilation_failure_reasons"].get(failure, 0)) + 1
        self.metrics["macro_recent_failures"].append(failure)
        del self.metrics["macro_recent_failures"][:-32]
        self._record_rejection(f"macro_parse_error:{failure}")
        self._record_macro_terminal(proposal, state="compilation_failed", reason=failure)

    def _record_macro_terminal(self, proposal: StrategicProposal | None = None, *,
                               state: str, reason: str,
                               macro_id: str | None = None,
                               proposal_id: str | None = None) -> bool:
        macro_id = macro_id or (proposal.macro_id if proposal is not None else None)
        proposal_id = proposal_id or (proposal.proposal_id if proposal is not None else None)
        if not macro_id:
            return False
        if state not in MACRO_TERMINAL_STATES:
            raise ValueError(f"not a macro terminal state: {state}")
        if any(event.get("macro_id") == macro_id and event.get("state") in MACRO_TERMINAL_STATES
               for event in self.metrics["macro_events"]):
            return False
        self.metrics["macro_events"].append({
            "macro_id": macro_id, "proposal_id": proposal_id,
            "state": state, "reason": reason,
        })
        outcome = self.execution_progress_tracker.finish(macro_id,
            state=state, reason=reason)
        if outcome is not None:
            self.metrics["execution_objectives"].append({"state": "terminal", "program": outcome.to_dict()})
            if state == "completed" and self.capabilities.productive_persistence:
                remaining = outcome.duration_budget_s - outcome.duration_consumed_s
                decision = self.execution_progress_tracker.repetition_policy(
                    macro_id, applicable=True,
                    completion_met=(reason == "objective_condition_completed"),
                    remaining_budget_s=remaining)
                if decision == "repeat_productive" and macro_id not in self._productive_repeat_queue:
                    self._productive_repeat_queue.append(macro_id)
        counter = MACRO_TERMINAL_COUNTERS[state]
        self.metrics[counter] = int(self.metrics.get(counter, 0)) + 1
        if proposal is not None and state in {
                "interrupted", "execution_failed", "rejected", "expired",
                "validation_failed", "compilation_failed"}:
            runtime = self._active_generated_runtime
            controller_owned = (runtime is not None and not getattr(runtime, "_closed", True)
                                and reason != "episode_end")
            self._set_macro_effective_mode(proposal,
                mode="controller" if controller_owned else "cpu", reason=reason,
                execution_owner=(getattr(runtime, "controller_id", None)
                    if controller_owned else self.controller_id))
        response_event = next((item for item in reversed(self.metrics["response_mode_events"])
                               if item.get("proposal_id") == proposal_id), None)
        if response_event is not None:
            response_event["macro_terminal_state"] = state
        return True

    def _termination_directive_rejection(
        self, proposal: StrategicProposal, observation: HarnessObservation,
        scene_id: str,
    ) -> str | None:
        """Return a machine-readable reason when a terminate directive is stale or mis-targeted."""
        request = proposal.request
        now = time.monotonic()
        if observation.episode_id != request.episode_id:
            return "episode_mismatch"
        if proposal.created_at_monotonic_s > now:
            return "proposal_future_dated"
        if now > request.deadline_monotonic_s:
            return "request_deadline_expired"
        age = now - request.observation_monotonic_s
        if age < 0 or age > proposal.guidance_max_age_s:
            return "request_stale"
        if request.source_scene_id != scene_id:
            return "scene_mismatch"
        if request.target_controller_id is None or request.target_controller_version is None:
            return "request_had_no_controller_target"
        active = self._active_generated_runtime
        spec = self._active_generated_spec
        if active is None or spec is None:
            return "target_controller_not_active"
        if request.target_controller_id != active.controller_id:
            return "target_controller_id_mismatch"
        if request.target_controller_version != spec.version:
            return "target_controller_version_mismatch"
        return None

    def _replacement_directive_rejection(
        self, proposal: StrategicProposal, observation: HarnessObservation,
        scene_id: str,
    ) -> str | None:
        """Validate replacement provenance against the request's target snapshot."""
        request = proposal.request
        spec = proposal.generated_controller
        runtime = proposal.generated_runtime
        now = time.monotonic()
        if proposal.response_mode != "controller" or spec is None or runtime is None:
            return "replacement_payload_missing"
        if observation.episode_id != request.episode_id:
            return "episode_mismatch"
        if proposal.created_at_monotonic_s > now:
            return "proposal_future_dated"
        age = now - request.observation_monotonic_s
        if age < 0 or age > spec.max_age_s:
            return "request_stale"
        if now > request.deadline_monotonic_s:
            return "request_deadline_expired"
        if request.source_scene_id is not None and request.source_scene_id != scene_id:
            return "scene_mismatch"
        active = self._active_generated_runtime
        active_spec = self._active_generated_spec
        if active is None or active_spec is None:
            if request.target_controller_id is not None or request.target_controller_version is not None:
                return "target_controller_not_active"
        else:
            if request.target_controller_id != active.controller_id:
                return "target_controller_id_mismatch"
            if request.target_controller_version != active_spec.version:
                return "target_controller_version_mismatch"
        if getattr(runtime, "_closed", False):
            return "replacement_runtime_inactive"
        if spec.scene_dependent and request.source_scene_id not in (None, scene_id):
            return "scene_mismatch"
        if self._applicability_failures(proposal, observation, phase="activation"):
            return "activation_applicability_failed"
        return None

    async def _apply_controller_termination_directive(
        self, proposal: StrategicProposal, observation: HarnessObservation,
        scene_id: str,
    ) -> tuple[bool, str | None]:
        reason = self._termination_directive_rejection(proposal, observation, scene_id)
        if reason is not None:
            self.metrics["controller_directives_rejected"] += 1
            self.metrics["controller_events"].append({
                "controller_id": proposal.request.target_controller_id,
                "controller_version": proposal.request.target_controller_version,
                "proposal_id": proposal.proposal_id,
                "request_id": proposal.request.request_id,
                "state": "directive_rejected", "directive": "terminate",
                "reason": reason,
            })
            self._record_rejection(f"controller_termination_{reason}")
            return False, reason
        await self._discard_pending_activation("model_requested_termination")
        await self._stop_generated_controller("model_requested_termination")
        return True, None

    def _ineffective_candidate_ids(self) -> tuple[str, ...]:
        """Return candidate IDs penalized by repeated failures in comparable contexts."""
        return tuple(self._ineffective_penalties(
            self.scene_id,
            self.explorer._context_key(self.explorer.assessor.last_features)))

    def _ineffective_penalties(self, scene_id: str,
                               context_key: str | None = None) -> dict[str, float]:
        grouped: dict[tuple[str, str, str, str], list[Any]] = {}
        objective_stats = self.explorer.objective_reward_stats
        for effect in self.temporal_memory._effects:
            if (effect.episode_id != self._episode_id or effect.scene_id != scene_id or
                    (context_key is not None and effect.context_key != context_key) or
                    effect.controller_id not in {self.controller_id, self.explorer.controller_id} or
                    not effect.candidate_id or not effect.execution_id or not effect.actual_input):
                continue
            key = (effect.scene_id or scene_id, effect.context_key,
                   effect.candidate_id, effect.trial_id or effect.execution_id)
            grouped.setdefault(key, []).append(effect)
        penalties: dict[str, float] = {}
        if context_key is not None:
            objective_model = self.strategic_state.get("objective_model") or {}
            objective_id = str(objective_model.get("current_id") or "primary")
            applicable_context = f"{scene_id}|{context_key}|objective-{objective_id}"
            for hypothesis in self.mechanics_memory.hypotheses.values():
                if (not hypothesis.evidence or
                        not self.mechanics_memory.applicable(hypothesis, applicable_context) or
                        hypothesis.contradictions <= hypothesis.confirmations):
                    continue
                penalty = min(.75, .25 * (hypothesis.contradictions - hypothesis.confirmations))
                for candidate_id in hypothesis.action_sequence:
                    penalties[candidate_id] = max(penalties.get(candidate_id, 0.0), penalty)
        diagnostics = []
        for (effect_scene, effect_context, candidate_id, trial_id), samples in grouped.items():
            # Objective rewards, explicit rejection feedback, and mechanics
            # hypotheses already have their own learning paths. Do not count the
            # same trial again as a generic visual penalty.
            if any((ctx, candidate_id) in objective_stats and
                   objective_stats[(ctx, candidate_id)][2] > 0
                   for ctx in self.explorer._context_chain(effect_context)):
                continue
            mechanic = next((item for item in self.mechanics_memory.hypotheses.values()
                if candidate_id in item.action_sequence and item.evidence and
                (item.context.startswith(f"{effect_scene}|") or item.context.startswith("any|"))), None)
            if mechanic is not None:
                continue
            if any(item.assessment == "failed" for item in samples):
                outcome = "ineffective"
            else:
                # Pixel motion, novelty and stagnation alone are not objective
                # outcomes. Structured indicator, entity and rejection evidence
                # have independent learning paths.
                outcome = "unknown"
            diagnostics.append((effect_scene, effect_context, candidate_id, trial_id, outcome))
        by_constraint: dict[tuple[str, str, str], list[tuple[str, str]]] = {}
        for effect_scene, effect_context, candidate_id, trial_id, outcome in diagnostics:
            by_constraint.setdefault((effect_scene, effect_context, candidate_id), []).append((trial_id, outcome))
        records = []
        for (effect_scene, effect_context, candidate_id), outcomes in by_constraint.items():
            unique: dict[str, str] = {}
            for trial_id, outcome in outcomes:
                unique[trial_id] = outcome
            negative = sum(value == "ineffective" for value in unique.values())
            positive = 0
            independent = negative
            confidence = (negative + 1) / (independent + 2) if independent else 0.0
            penalty = (min(.9, .3 * max(0, negative - positive))
                       if negative >= 2 and negative > positive else 0.0)
            if penalty and effect_scene == scene_id and (context_key is None or effect_context == context_key):
                penalties[candidate_id] = max(penalties.get(candidate_id, 0.0), penalty)
            records.append({"scene_id": effect_scene, "context_key": effect_context,
                "candidate_id": candidate_id, "positive_trials": positive,
                "negative_trials": negative, "confidence": confidence,
                "last_outcome": next(reversed(unique.values()), "uncertain"),
                "supporting_trial_ids": list(unique)[-8:], "penalty": penalty})
        self.metrics["learned_action_constraints"] = records[-64:]
        return penalties

    def _learn_visual_findings(self, proposal: StrategicProposal) -> None:
        """Learn validated screenshot findings independently of coaching freshness.

        Model guidance may arrive after its action window. Visual knowledge is
        retained with source provenance and only affects policy after CPU
        recognition matches the current frame.
        """
        if (proposal.proposal_id in self._learned_visual_finding_proposal_ids or
                proposal.request.episode_id != self._episode_id or
                not proposal.request.source_screenshot_path):
            return
        findings = (proposal.staged_strategic_update or {}).get("visual_findings", ())
        if not findings:
            return
        self._learned_visual_finding_proposal_ids.add(proposal.proposal_id)
        for finding in findings:
            signature = self.visual_knowledge.learn(
                proposal.request.source_screenshot_path, finding,
                observation_id=proposal.request.observation_id,
                scene_id=proposal.request.source_scene_id)
            if signature is None:
                continue
            self.metrics["visual_signatures_learned"] += 1
            chain_event = {"phase": "signature_learned", "signature_id": signature.signature_id,
                "kind": signature.kind, "label": signature.label,
                "request_id": getattr(proposal.request, "request_id", None), "proposal_id": proposal.proposal_id,
                "source_observation_id": proposal.request.observation_id,
                "current_frame_required": True}
            self.metrics.setdefault("lifecycle_evidence_chain", []).append(chain_event)
            writer = getattr(self, "trace_writer", None)
            if writer is not None:
                writer.emit("visual.signature_learned", {
                    "signature_id": signature.signature_id, "kind": signature.kind,
                    "label": signature.label, "meaning": signature.meaning,
                    "region": signature.region, "visual_anchor": signature.visual_anchor,
                    "associated_action": signature.associated_action,
                    "observation_id": signature.observation_id,
                    "scene_id": signature.scene_id, "confidence": signature.confidence,
                    "learned_without_guidance_commit":
                        proposal.request.request_id not in self._accepted_guidance_ids,
                }, correlations={"request_id": proposal.request.request_id,
                                 "proposal_id": proposal.proposal_id,
                                 "observation_id": proposal.request.observation_id})

    def configure_visual_entities(self, descriptions: list[VisualEntityDescription], *,
                                  merge: bool = False) -> None:
        """Install bounded, screenshot-grounded CPU entity detectors for this harness."""
        if merge:
            retained = {item.entity_type: item for item in getattr(self, "visual_entity_descriptions", ())}
            retained.update({item.entity_type: item for item in descriptions})
            descriptions = list(retained.values())
        if len(descriptions) > 32:
            raise ValueError("at most 32 visual entity descriptions are supported")
        keys = [item.entity_type for item in descriptions]
        if len(set(keys)) != len(keys):
            raise ValueError("visual entity descriptions require unique entity_type values")
        for item in descriptions:
            if not item.entity_type or not item.semantic_role or item.min_area < 1:
                raise ValueError("visual entity descriptions require role, type and positive min_area")
            if item.region is not None:
                x, y, width, height = item.region
                if not (0 <= x < 1 and 0 <= y < 1 and width > 0 and height > 0
                        and x + width <= 1 and y + height <= 1):
                    raise ValueError(f"invalid normalized region for {item.entity_type}")
        with getattr(self, "_entity_worker_lock", contextlib.nullcontext()):
            if not hasattr(self, "_entity_detection_results"):
                self._entity_detection_results = {}
            prior = self.visual_entity_trackers
            previous_descriptions = {item.entity_type: item for item in getattr(
                self, "_previous_entity_descriptions", ())}
            fresh_trackers = {}
            next_descriptions = {item.entity_type: item for item in descriptions}
            invalidated = {entity_type for entity_type in
                (set(previous_descriptions) | set(next_descriptions))
                if HybridHarness._entity_detection_signature(previous_descriptions.get(entity_type)) !=
                   HybridHarness._entity_detection_signature(next_descriptions.get(entity_type))}

            # Template definitions refer to source screenshots in the bounded
            # episode RAM store. Keep those exact images owned for as long as
            # their detector is active; discovery-request ownership ends when
            # inference returns, which may be much earlier than detector use.
            store = getattr(self, "_ram_screenshot_store", None)
            prior_owners = dict(getattr(self, "_entity_template_source_owners", {}))
            next_owners: dict[str, str] = {}
            for item in descriptions:
                source = item.template_screenshot if item.recognition_method == "template" else None
                if not source or store is None:
                    continue
                source_path = Path(source)
                if not store.has(source_path):
                    continue
                revision = HybridHarness._entity_detection_revision(item)
                owner = f"entity-template:{getattr(self, '_episode_id', '')}:{item.entity_type}:{revision}"
                store.pin((source_path,), owner)
                next_owners[item.entity_type] = owner
            for entity_type, owner in prior_owners.items():
                if next_owners.get(entity_type) != owner and store is not None:
                    store.release(owner)
            self._entity_template_source_owners = next_owners

            self.visual_entity_descriptions = list(descriptions)
            if getattr(getattr(self, "capabilities", None), "entity_tracking", True):
                for item in descriptions:
                    if (HybridHarness._entity_detection_signature(previous_descriptions.get(item.entity_type)) ==
                            HybridHarness._entity_detection_signature(item) and item.entity_type in prior):
                        fresh_trackers[item.entity_type] = prior[item.entity_type]
                    else:
                        previous = previous_descriptions.get(item.entity_type)
                        existing = prior.get(item.entity_type)
                        preserve_identity = bool(existing is not None and previous is not None and
                            previous.entity_type == item.entity_type and
                            previous.semantic_role == item.semantic_role)
                        if existing is not None and preserve_identity:
                            existing.invalidate_definition(preserve_tracks=True)
                            fresh_trackers[item.entity_type] = existing
                        else:
                            fresh_trackers[item.entity_type] = ObjectTracker()
            self.visual_entity_trackers = fresh_trackers
            self._previous_entity_descriptions = tuple(descriptions)
            self._entity_detector_revisions = {
                item.entity_type: HybridHarness._entity_detection_revision(item)
                for item in descriptions}
            writer = getattr(self, "trace_writer", None)
            if writer is not None:
                for item in descriptions:
                    if item.entity_type not in invalidated:
                        continue
                    source_frame_match = re.search(r"frame_(\d+)",
                        Path(item.template_screenshot or "").name)
                    writer.emit("visual.detector_definition", {
                        "entity_type": item.entity_type,
                        "semantic_role": item.semantic_role,
                        "detector_revision": self._entity_detector_revisions[item.entity_type],
                        "source_observation_id": item.source_observation_id,
                        "template_source_frame_id": (int(source_frame_match.group(1))
                            if source_frame_match else None),
                        "recognition_method": item.recognition_method,
                        "search_region": list(item.region) if item.region else None,
                        "template_region": list(item.template_region) if item.template_region else None,
                        "template_threshold": item.template_threshold,
                        "min_area": item.min_area, "max_area": item.max_area,
                        "shape": item.shape, "color_space": item.color_space,
                        "color_ranges": list(item.color_ranges),
                        "applicable_scenes": list(item.applicable_scenes),
                        "applicable_lifecycle_states": list(item.applicable_lifecycle_states),
                        "visual_evidence": item.evidence,
                    }, correlations={"source_observation_id": item.source_observation_id,
                        "detector_revision": self._entity_detector_revisions[item.entity_type]})
            if invalidated:
                for entity_type in invalidated:
                    self._entity_detection_results.pop(entity_type, None)
                    getattr(self, "_entity_detector_health", {}).pop(entity_type, None)
                self.explorer.invalidate_visual_candidates(invalidated)
                if hasattr(self, "_entity_worker_results"):
                    self._entity_worker_results = []

    @staticmethod
    def _entity_detection_signature(item: VisualEntityDescription | None) -> tuple[Any, ...] | None:
        if item is None:
            return None
        return (item.semantic_role, item.color_ranges, item.color_space, item.min_area,
            item.max_area, item.applicable_scenes, item.region, item.shape,
            item.recognition_method, item.template_screenshot, item.template_region,
            item.template_threshold, item.applicable_lifecycle_states)

    @staticmethod
    def _entity_detection_revision(item: VisualEntityDescription | None) -> str | None:
        signature = HybridHarness._entity_detection_signature(item)
        if signature is None:
            return None
        return hashlib.sha256(repr(signature).encode("utf-8")).hexdigest()[:20]

    def _missing_entity_discovery_roles(self) -> list[str]:
        descriptions = list(self.visual_entity_descriptions)
        roles = {str(getattr(item, "semantic_role", "")).strip().lower()
                 for item in descriptions}
        missing = []
        grounded_players = [item for item in descriptions
            if HybridHarness._player_description_semantically_grounded(item)]
        if not grounded_players:
            missing.append("player")
        actionable = {"target", "resource", "threat", "interactable", "objective"}
        if not roles.intersection(actionable):
            missing.append("actionable")
        return missing

    def _visual_entity_refinement_due(self) -> bool:
        if self._missing_entity_discovery_roles():
            return True
        # Discovery completeness is definition-based when tracking is disabled;
        # repeated completed failures can trigger a new definition when tracking
        # is enabled. A detector that has already worked and is currently absent
        # is treated as temporary invisibility or an off-screen entity.
        if not self.capabilities.entity_tracking:
            return False
        return any(self._entity_detector_has_persistent_failure(item.entity_type)
                   for item in getattr(self, "visual_entity_descriptions", ()))

    @staticmethod
    def _player_description_semantically_grounded(description: Any) -> bool:
        """Shared eligibility rule for validated and registered player roles."""
        if str(getattr(description, "semantic_role", "")).strip().lower() != "player":
            return False
        evidence = str(getattr(description, "evidence", "")).strip().lower()
        if not evidence or not getattr(description, "source_observation_id", None):
            return False
        if re.search(r"\b(?:not discernible|not visible|not identifiable|cannot identify|"
                     r"can't identify|not clearly distinguishable|unclear where|not apparent)\b",
                     evidence):
            return False
        # semantic_role is the structured player classification. Do not also
        # require visual_evidence to repeat particular English role words:
        # valid source-grounded Core/character descriptions were rejected
        # solely because they described appearance instead of saying "player".
        # Template quality and pointer separation are checked independently.
        pointer_terms = (r"cursor|crosshair|reticle|pointer|hover marker|"
                         r"selection marker|four-corner marker")
        mentions_pointer = bool(re.search(rf"\b(?:{pointer_terms})\b", evidence))
        explicitly_distinguishes_pointer = bool(re.search(
            rf"\b(?:distinct|separate|different|unlike|not|away\s+from|apart\s+from)\b[^.\n]{{0,48}}\b(?:the\s+)?(?:{pointer_terms})\b",
            evidence))
        marker_only = bool(re.search(
            r"\b(?:cursor|crosshair|reticle|pointer|hover marker|selection marker)\b",
            evidence)) and not explicitly_distinguishes_pointer
        if marker_only or (mentions_pointer and not explicitly_distinguishes_pointer):
            return False
        # Player identity must be tied to a source-frame appearance signature;
        # broad color/edge components can select unrelated terrain or units.
        return (getattr(description, "recognition_method", None) == "template" and
                bool(getattr(description, "template_screenshot", None)) and
                bool(getattr(description, "template_region", None)))

    @staticmethod
    def _validate_player_template_source(description: VisualEntityDescription,
                                         source_screenshot: str) -> tuple[int, int, int, int]:
        """Verify the template crop is an informative region of the cited frame."""
        region = description.template_region
        if region is None or description.region is None:
            raise ValueError("player template requires source and search regions")
        sx, sy, sw, sh = description.region
        tx, ty, tw, th = region
        tolerance = 1e-6
        if (tx < sx - tolerance or ty < sy - tolerance or
                tx + tw > sx + sw + tolerance or ty + th > sy + sh + tolerance):
            raise ValueError("player template crop must lie inside its source-grounded search region")
        try:
            with Image.open(source_screenshot) as source:
                source.load()
                width, height = source.size
                box = (round(tx * width), round(ty * height),
                       round((tx + tw) * width), round((ty + th) * height))
                crop = source.crop(box).convert("L")
                if crop.width < 8 or crop.height < 8:
                    raise ValueError("player template crop is too small to identify an entity")
                deviation = ImageStat.Stat(crop).stddev[0]
                if not math.isfinite(deviation) or deviation < 2.0:
                    raise ValueError("player template crop lacks visible source detail")
                return box
        except (OSError, ValueError) as exc:
            if isinstance(exc, ValueError):
                raise
            raise ValueError("player template source screenshot is unavailable") from exc

    @staticmethod
    def _source_template_ui_text(source_screenshot: str,
                                 template_region: tuple[float, float, float, float],
                                 executable: str | None = None) -> str | None:
        """Detect UI labels/messages overlapping the proposed source template.

        This is a narrow, response-time check: OCR sees only the template crop
        and its immediate neighborhood. It supplies exclusion evidence, never
        gameplay or entity discovery facts.
        """
        from io import BytesIO
        executable = executable or shutil.which("tesseract")
        if not executable:
            return None
        try:
            with Image.open(source_screenshot) as opened:
                image = opened.convert("RGB")
            x, y, width, height = template_region
            left, top = round(x * image.width), round(y * image.height)
            right, bottom = round((x + width) * image.width), round((y + height) * image.height)
            pad_x, pad_y = max(12, (right-left)//2), max(12, (bottom-top)//2)
            crop = image.crop((max(0, left-pad_x), max(0, top-pad_y),
                min(image.width, right+pad_x), min(image.height, bottom+pad_y)))
            crop = crop.resize((crop.width * 2, crop.height * 2), Image.Resampling.BILINEAR)
            stream = BytesIO()
            crop.save(stream, format="PNG")
            result = subprocess.run([executable, "stdin", "stdout", "--psm", "6"],
                input=stream.getvalue(), capture_output=True, timeout=.8, check=False)
            text = result.stdout.decode("utf-8", errors="replace").casefold()
            text = text.replace("’", "'").replace("‘", "'")
            patterns = (
                (r"\berror\b", "error"),
                (r"\bunreach(?:able|ab\w*)\b", "unreachable"),
                (r"\bcan[' ]?t\b", "can't"),
                (r"\bcannot\b", "cannot"),
                (r"\bnot\s+(?:reachable|accessible|available)\b", "not_actionable"),
                (r"\b(?:click|press|rmb|lmb)\b", "interaction_prompt"),
                (r"\bto\s+move\s+here\b", "movement_tooltip"),
                (r"\b(?:tooltip|score|energy|health|inventory)\b", "ui_label"),
            )
            return next((category for pattern, category in patterns
                         if re.search(pattern, text)), None)
        except (OSError, ValueError, subprocess.SubprocessError, TimeoutError):
            return None

    @staticmethod
    def _template_evidence_color_mismatch(source_screenshot: str,
            template_region: tuple[float, float, float, float], evidence: str) -> str | None:
        """Check explicitly named appearance colors against the exact source crop."""
        color_rules = {
            "red": lambda r, g, b: r > 80 and r > 1.25 * g and r > 1.18 * b,
            "orange": lambda r, g, b: r > 100 and r > 1.2 * g and g > 1.08 * b,
            "yellow": lambda r, g, b: r > 100 and g > 90 and r > 1.25 * b and g > 1.18 * b,
            "green": lambda r, g, b: g > 60 and g > 1.15 * r and g > 1.08 * b,
            # Permit cyan/silver-blue objects whose green channel is close to blue.
            "blue": lambda r, g, b: b > 60 and b > 1.08 * r and b > .94 * g,
            "purple": lambda r, g, b: r > 35 and b > 35 and r > 1.1 * g and b > 1.1 * g,
            "brown": lambda r, g, b: r > 40 and r > 1.08 * g and g > 1.08 * b,
            "white": lambda r, g, b: min(r, g, b) > 165 and max(r, g, b) - min(r, g, b) < 75,
            "black": lambda r, g, b: max(r, g, b) < 65,
            "gray": lambda r, g, b: 45 < (r + g + b) / 3 < 205 and max(r, g, b) - min(r, g, b) < 22,
            "grey": lambda r, g, b: 45 < (r + g + b) / 3 < 205 and max(r, g, b) - min(r, g, b) < 22,
        }
        described = [name for name in color_rules if re.search(rf"\b{name}\b", evidence.casefold())]
        if not described:
            return None
        try:
            with Image.open(source_screenshot) as opened:
                image = opened.convert("RGB")
            x, y, width, height = template_region
            box = (round(x * image.width), round(y * image.height),
                   round((x + width) * image.width), round((y + height) * image.height))
            pixels = list(image.crop(box).get_flattened_data())
            if not pixels:
                return described[0]
            if not any(sum(bool(color_rules[color](*pixel)) for pixel in pixels) /
                       len(pixels) >= .03 for color in described):
                return "/".join(described)
        except (OSError, ValueError, TypeError):
            return described[0]
        return None

    @staticmethod
    def _actionability_evidence_valid(role: str, evidence: str,
                                      public_instructions: str) -> bool:
        """Require source description and public instructions to support an action."""
        role_verbs = {
            "target": ("dig", "mine", "attack", "shoot", "destroy", "interact", "use", "click"),
            "resource": ("collect", "gather", "mine", "harvest", "dig", "interact", "use", "click", "pickup"),
            "interactable": ("interact", "use", "open", "click", "select", "build"),
            "objective": ("collect", "reach", "activate", "complete", "build", "interact", "use"),
            "threat": ("avoid", "attack", "shoot", "fight", "escape", "move"),
        }
        verbs = role_verbs.get(role, ())
        evidence_text = evidence.casefold()
        instruction_text = public_instructions.casefold()
        irregular = {
            "dig": r"dig(?:s|ging)?|dug",
            "collect": r"collect(?:s|ed|ing)?",
            "gather": r"gather(?:s|ed|ing)?",
            "mine": r"mine|mines|mined|mining",
            "attack": r"attack(?:s|ed|ing)?",
            "shoot": r"shoot|shoots|shot|shooting",
            "build": r"build|builds|built|building",
            "destroy": r"destroy(?:s|ed|ing)?",
            "harvest": r"harvest(?:s|ed|ing)?",
            "interact": r"interact(?:s|ed|ing)?",
            "use": r"use|uses|used|using",
            "click": r"click(?:s|ed|ing)?",
            "open": r"open(?:s|ed|ing)?",
            "select": r"select(?:s|ed|ing)?",
            "reach": r"reach(?:es|ed|ing)?",
            "activate": r"activat(?:e|es|ed|ing)",
            "complete": r"complet(?:e|es|ed|ing)",
            "avoid": r"avoid(?:s|ed|ing)?",
            "fight": r"fight|fights|fought|fighting",
            "escape": r"escap(?:e|es|ed|ing)",
            "move": r"mov(?:e|es|ed|ing)",
            "pickup": r"pick\s*up|pickups?",
        }
        return any(re.search(rf"\b(?:{irregular.get(verb, re.escape(verb))})\b", evidence_text) and
                   re.search(rf"\b(?:{irregular.get(verb, re.escape(verb))})\b", instruction_text)
                   for verb in verbs)

    def _validate_visual_entity_discovery(self, raw_entities: Any, *,
            observation_id: str, source_screenshot: str,
            request_id: str | None = None,
            source_pointer_normalized: tuple[float, float] | None = None,
            public_instructions: str | None = None) -> list[VisualEntityDescription]:
        """Validate a focused VLM discovery response against its source frame."""
        if not isinstance(raw_entities, list):
            self.metrics.setdefault("visual_entity_validation_errors", []).append({
                "request_id": request_id, "reason": "visual_entities must be an array"})
            return []
        descriptions = []
        pointer_terms = r"cursor|crosshair|reticle|pointer|hover marker|selection marker|four-corner marker"
        for index, item in enumerate(raw_entities[:6]):
            try:
                normalized_item = dict(item) if isinstance(item, dict) else item
                # Some model responses prefix the request observation identity
                # with the established frame-source label. Accept only this exact
                # alias; arbitrary or neighboring observation IDs remain invalid.
                if (isinstance(normalized_item, dict) and
                        normalized_item.get("source_observation_id") == f"frame:{observation_id}"):
                    normalized_item["source_observation_id"] = observation_id
                    self.metrics.setdefault("visual_entity_source_aliases", []).append({
                        "request_id": request_id, "entity_index": index,
                        "alias": f"frame:{observation_id}",
                        "canonical_observation_id": observation_id,
                        "reason": "exact frame-prefixed request observation identity"})
                description = VisualEntityDescription.from_mapping(normalized_item,
                    observation_id=observation_id, source_screenshot=source_screenshot)
                if (description.recognition_method == "template" and
                        description.template_region is not None and description.region is not None):
                    # Normalized boxes supplied by a model can differ by a few
                    # pixels after rounding. A tightly bounded union preserves
                    # the source-grounded search while avoiding rejection of a
                    # valid player crop that extends just beyond that box.
                    with Image.open(source_screenshot) as source_image:
                        image_width, image_height = source_image.size
                    sx, sy, sw, sh = description.region
                    tx, ty, tw, th = description.template_region
                    search_box = (round(sx * image_width), round(sy * image_height),
                                  round((sx + sw) * image_width), round((sy + sh) * image_height))
                    template_box_px = (round(tx * image_width), round(ty * image_height),
                                       round((tx + tw) * image_width), round((ty + th) * image_height))
                    union_box = (min(search_box[0], template_box_px[0]),
                                 min(search_box[1], template_box_px[1]),
                                 max(search_box[2], template_box_px[2]),
                                 max(search_box[3], template_box_px[3]))
                    expansion = (search_box[0] - union_box[0],
                                 search_box[1] - union_box[1],
                                 union_box[2] - search_box[2],
                                 union_box[3] - search_box[3])
                    if any(value > 0 for value in expansion):
                        search_width = max(1, search_box[2] - search_box[0])
                        search_height = max(1, search_box[3] - search_box[1])
                        union_width = union_box[2] - union_box[0]
                        union_height = union_box[3] - union_box[1]
                        per_edge_limit = (max(4, round(search_width * .25)),
                                          max(4, round(search_height * .25)),
                                          max(4, round(search_width * .25)),
                                          max(4, round(search_height * .25)))
                        area_ratio = (union_width * union_height) / (search_width * search_height)
                        if (all(value <= limit for value, limit in zip(expansion, per_edge_limit))
                                and area_ratio <= 1.5):
                            corrected_region = (union_box[0] / image_width,
                                union_box[1] / image_height, union_width / image_width,
                                union_height / image_height)
                            self.metrics.setdefault("visual_entity_search_region_expansions", []).append({
                                "request_id": request_id, "entity_index": index,
                                "entity_type": description.entity_type,
                                "source_observation_id": observation_id,
                                "pixels": max(expansion), "per_edge_pixels": list(expansion),
                                "area_ratio": round(area_ratio, 4),
                                "reason": "template_source_rounding_overflow_within_bounded_margin"})
                            description = replace(description, region=corrected_region)
                if (description.semantic_role == "player" and
                        set(description.applicable_lifecycle_states) & {"success", "failure"}):
                    # Player appearance is a world entity signature, not a
                    # terminal-UI control. A terminal screenshot may be the
                    # clearest frame for identifying the avatar; retain that
                    # source-grounded identity through restart and reacquisition.
                    persistent_states = ("active", "uncertain", "success", "failure",
                        "recovery", "recovery_exhausted")
                    description = replace(description,
                        applicable_lifecycle_states=persistent_states)
                    self.metrics.setdefault("player_signature_lifecycle_scopes", []).append({
                        "entity_type": description.entity_type,
                        "source_observation_id": observation_id,
                        "previous_states": list(normalized_item.get("applicability", {}).get(
                            "lifecycle_states", ())),
                        "applicable_states": list(persistent_states),
                        "reason": "player entity appearance persists across terminal recovery",
                    })
                evidence = description.evidence.lower()
                mentions_pointer = bool(re.search(rf"\b(?:{pointer_terms})\b", evidence))
                explicitly_distinguishes_pointer = bool(re.search(
                    rf"\b(?:distinct|separate|different|unlike|not|away\s+from|apart\s+from)\b[^.\n]{{0,48}}\b(?:the\s+)?(?:{pointer_terms})\b",
                    evidence))
                describes_marker = bool(re.search(
                    r"\b(?:four[- ]cornered|cornered|bracketed|reticle|crosshair|marker)\b",
                    evidence))
                if (description.semantic_role == "player" and re.search(
                        r"\b(?:not discernible|not visible|not identifiable|cannot identify|"
                        r"can't identify|not clearly distinguishable|unclear where|not apparent)\b",
                        evidence)):
                    raise ValueError("player is not visibly identifiable in the source screenshot")
                if (description.semantic_role == "player" and mentions_pointer and
                        not explicitly_distinguishes_pointer):
                    raise ValueError("player description identifies a cursor/selection marker, not a grounded entity")
                if (description.semantic_role == "player" and describes_marker and
                        not explicitly_distinguishes_pointer):
                    raise ValueError("player description identifies a cursor/selection marker, not a grounded entity")
                if description.semantic_role == "player":
                    if description.template_region is None:
                        raise ValueError("player definition requires a source template region for identity tracking")
                    if description.recognition_method != "template":
                        description = replace(description, recognition_method="template",
                            template_screenshot=source_screenshot)
                template_box = None
                if description.recognition_method == "template" and description.template_region:
                    if description.region is not None:
                        sx, sy, sw, sh = description.region
                        tx, ty, tw, th = description.template_region
                        with Image.open(source_screenshot) as source_image:
                            tolerance_x = 1 / max(1, source_image.width)
                            tolerance_y = 1 / max(1, source_image.height)
                            template_area = (round(tw * source_image.width) *
                                             round(th * source_image.height))
                        if (tx < sx - tolerance_x or ty < sy - tolerance_y or
                                tx + tw > sx + sw + tolerance_x or
                                ty + th > sy + sh + tolerance_y):
                            raise ValueError("template_source_region_not_contained_in_search_region")
                    if description.semantic_role == "player":
                        template_box = HybridHarness._validate_player_template_source(
                            description, source_screenshot)
                    with Image.open(source_screenshot) as source_image:
                        tx, ty, tw, th = description.template_region
                        template_area = (round(tw * source_image.width) *
                                         round(th * source_image.height))
                    if not (description.min_area <= template_area <=
                            (description.max_area or 0)):
                        # The full template crop is the detector's matched
                        # component. Normalize inconsistent model-supplied
                        # area bounds instead of discarding an otherwise
                        # source-grounded player/actionable definition.
                        normalized_min = min(description.min_area, template_area)
                        normalized_max = max(description.max_area or template_area, template_area)
                        self.metrics.setdefault("visual_entity_definition_corrections", []).append({
                            "request_id": request_id, "entity_type": description.entity_type,
                            "reason": "template_crop_area_included_in_component_bounds",
                            "template_area": template_area,
                            "previous_min_area": description.min_area,
                            "previous_max_area": description.max_area,
                            "min_area": normalized_min, "max_area": normalized_max,
                        })
                        description = replace(description, min_area=normalized_min,
                                              max_area=normalized_max)
                    actionable_roles = {"target", "resource", "threat", "interactable", "objective"}
                    if description.semantic_role in actionable_roles:
                        if re.search(r"\b(?:unreachable|inaccessible|unavailable|not\s+actionable|"
                                r"cannot\s+(?:reach|dig|collect|attack|use|interact)|"
                                r"can[' ]?t\s+(?:reach|dig|collect|attack|use|interact)|error\s*:)",
                                evidence):
                            raise ValueError("source_evidence_describes_non_actionable_entity")
                        if description.recognition_method == "template" and description.template_region:
                            ui_category = HybridHarness._source_template_ui_text(source_screenshot,
                                description.template_region,
                                getattr(getattr(self, "lifecycle_manager", None), "ocr_executable", None))
                            if ui_category:
                                raise ValueError(f"template_matches_ui_text:{ui_category}")
                        if public_instructions and not HybridHarness._actionability_evidence_valid(
                                description.semantic_role, evidence, public_instructions):
                            raise ValueError("actionability_not_supported_by_source_and_public_instructions")
                    if description.recognition_method == "template" and description.template_region:
                        mismatch = HybridHarness._template_evidence_color_mismatch(
                            source_screenshot, description.template_region, evidence)
                        if mismatch:
                            raise ValueError(f"template_evidence_color_mismatch:{mismatch}")
                if (description.semantic_role == "player" and
                        source_pointer_normalized is not None and template_box is not None):
                    px, py = source_pointer_normalized
                    if (not math.isfinite(px) or not math.isfinite(py) or
                            not (0 <= px <= 1 and 0 <= py <= 1)):
                        raise ValueError("source screenshot pointer coordinates are invalid")
                    image_width, image_height = Image.open(source_screenshot).size
                    px *= image_width
                    py *= image_height
                    left, top, right, bottom = template_box
                    pointer_inside = left <= px <= right and top <= py <= bottom
                    center_x, center_y = (left + right) / 2, (top + bottom) / 2
                    center_distance = math.hypot(px - center_x, py - center_y)
                    isolated_entity_offset = center_distance >= max(
                        6.0, min(right - left, bottom - top) * .25)
                    if pointer_inside and not (
                            explicitly_distinguishes_pointer and isolated_entity_offset):
                        raise ValueError("player template identifies the source-frame cursor/selection marker")
                if description.semantic_role == "player" and not HybridHarness._player_description_semantically_grounded(description):
                    raise ValueError("player description is not grounded in a distinct source-frame entity")
                descriptions.append(description)
            except (TypeError, ValueError) as exc:
                self.metrics.setdefault("visual_entity_validation_errors", []).append({
                    "request_id": request_id, "entity_index": index,
                    "reason": str(exc)[:200]})
        return descriptions

    def _preserve_satisfied_entity_definitions(
            self, descriptions: list[VisualEntityDescription]) -> list[VisualEntityDescription]:
        """Keep healthy definitions while allowing replacement of failed detectors."""
        missing_roles = set(self._missing_entity_discovery_roles())
        existing_by_type = {item.entity_type: item for item in getattr(self, "visual_entity_descriptions", ())}
        retained = []
        preserved_types = []
        refined_types = []
        unverified_types = []
        for item in descriptions:
            existing = existing_by_type.get(item.entity_type)
            if existing is not None and existing.semantic_role == item.semantic_role:
                if item.semantic_role not in missing_roles:
                    old_signature = self._entity_detection_signature(existing)
                    new_signature = self._entity_detection_signature(item)
                    # When tracking is disabled, registration is the only
                    # available evidence: we cannot claim the existing visual
                    # definition is healthy. Permit a newly validated
                    # source-grounded definition to replace it when its actual
                    # detector parameters changed. Ignore template file path
                    # alone, since every source frame has a different path.
                    if old_signature is not None and new_signature is not None:
                        old_signature = old_signature[:9] + old_signature[10:]
                        new_signature = new_signature[:9] + new_signature[10:]
                    fresh_untracked_refinement = bool(
                        not self.capabilities.entity_tracking and
                        item.source_observation_id and
                        item.source_observation_id != existing.source_observation_id and
                        old_signature != new_signature)
                    if (not self._entity_detector_has_persistent_failure(item.entity_type) and
                            not fresh_untracked_refinement):
                        preserved_types.append(item.entity_type)
                        continue
                    if fresh_untracked_refinement:
                        unverified_types.append(item.entity_type)
                    else:
                        refined_types.append(item.entity_type)
            retained.append(item)
        if preserved_types:
            self.metrics.setdefault("visual_entity_definition_preserved", []).append({
                "entity_types": preserved_types,
                "reason": "targeted_discovery_preserves_satisfied_role_definition"})
        if refined_types:
            self.metrics.setdefault("visual_entity_definition_refined", []).append({
                "entity_types": refined_types,
                "reason": "validated_replacement_for_persistently_failing_detector"})
        if unverified_types:
            self.metrics.setdefault("visual_entity_definition_refined", []).append({
                "entity_types": unverified_types,
                "reason": "fresh_source_definition_without_tracking_evidence"})
        return retained

    def _evaluate_active_reusable_behavior(self, observation: HarnessObservation,
                                           scene_id: str | None,
                                           visual_matches: list[dict[str, Any]] | None) -> None:
        behavior = self._active_reusable_behavior
        if behavior is None:
            return
        applicability = behavior.get("applicability", {})
        objective_model = self.strategic_state.get("objective_model") or {}
        objective_id = str(objective_model.get("current_id") or "primary")
        entities = self._current_entity_evidence()
        lifecycle = self.lifecycle_manager.state
        for match in visual_matches or ():
            if match.get("kind") == "lifecycle":
                lifecycle = normalize_lifecycle_label(match.get("label")) or lifecycle
        failed_reason = None
        if applicability.get("scene_ids") and scene_id not in applicability["scene_ids"]:
            failed_reason = "scene_not_applicable"
        elif applicability.get("lifecycle_states") and lifecycle not in applicability["lifecycle_states"]:
            failed_reason = "lifecycle_not_applicable"
        elif applicability.get("entity_type") and not any(
                row.get("entity_type") == applicability["entity_type"] for row in entities):
            failed_reason = "required_entity_unavailable"
        elif applicability.get("objective_id") and applicability["objective_id"] != objective_id:
            failed_reason = "objective_changed"
        elif (behavior.get("objective_id") and
                behavior["objective_id"] != objective_id):
            failed_reason = "objective_changed"
        elif (self._active_behavior_progress.get("negative_rewards", 0) >
                self._active_behavior_progress.get("positive_rewards", 0)):
            failed_reason = "confirmed_objective_regression"
        indicators = {item.indicator_id: item.value for item in
            self.objective_reward_engine.last_measurements if item.valid}
        completion = (True if getattr(self.explorer, "_strategic_behavior_state", None) and
            self.explorer._strategic_behavior_state.get("complete") else
            ExecutionProgressTracker.condition_met(
            behavior.get("completion_condition", {}), indicators=indicators,
            entities=entities, lifecycle_state=lifecycle))
        failure = ExecutionProgressTracker.condition_met(
            behavior.get("failure_condition", {}), indicators=indicators,
            entities=entities, lifecycle_state=lifecycle)
        terminal = "failed" if failure is True else "completed" if completion is True else None
        if failed_reason or terminal:
            record = {"state": terminal or "interrupted", "reason": failed_reason or
                ("failure_condition" if failure is True else "completion_condition"),
                "behavior_type": behavior.get("behavior_type"),
                "objective": behavior.get("objective"),
                "observation_id": observation.observation_id,
                "elapsed_s": max(0.0, time.monotonic() - (self._active_behavior_started_s or time.monotonic())),
                **self._active_behavior_progress}
            self.metrics.setdefault("reusable_behavior_events", []).append(record)
            writer = getattr(self, "trace_writer", None)
            if writer is not None:
                writer.emit("behavior.lifecycle", {**record,
                    "candidate_id": self.explorer._strategic_behavior_candidate_id,
                    "objective_id": objective_id, "scene_id": scene_id},
                    elapsed_s=observation.t, correlations={
                        "observation_id": observation.observation_id,
                        "candidate_id": self.explorer._strategic_behavior_candidate_id,
                        "scene_id": scene_id, "episode_id": observation.episode_id})
            self._active_reusable_behavior = None
            self._active_behavior_started_s = None
            self._active_behavior_progress = {}
            self.explorer._behavior_state.clear()

    def _evaluate_active_programs(self, observation: HarnessObservation,
                                  scene_id: str | None) -> None:
        indicators = {item.indicator_id: item.value for item in
            self.objective_reward_engine.last_measurements if item.valid}
        entities = self._current_entity_evidence()
        lifecycle = self.lifecycle_manager.state
        objective_model = self.strategic_state.get("objective_model") or {}
        current_objective = str(objective_model.get("current_id") or "primary")
        active = [record for record in self.execution_progress_tracker.records.values()
                  if record.terminal_state == "active"]
        for record in active:
            if (record.execution_type == "generated_controller" and
                    getattr(self.capabilities, "controller_effectiveness_monitoring", False) and
                    self._active_generated_runtime is not None and
                    self._active_generated_runtime.controller_id == record.execution_id):
                measurements = []
                for measurement in self.objective_reward_engine.last_measurements:
                    if not measurement.valid or not isinstance(measurement.value, (int, float)) or isinstance(measurement.value, bool):
                        continue
                    indicator = self.objective_reward_engine.indicators.get(measurement.indicator_id)
                    if indicator is not None and indicator.category in {
                            "score", "progress", "objective", "resource", "health"}:
                        measurements.append((float(indicator.importance), measurement, indicator))
                if measurements:
                    _, measurement, indicator = max(measurements, key=lambda row: row[0])
                    value = float(measurement.value)
                    if indicator.reward_direction == "decrease":
                        value = -value
                    elif indicator.reward_direction == "target" and isinstance(indicator.target_value, (int, float)):
                        value = -abs(value - float(indicator.target_value))
                    key = (record.execution_id, measurement.indicator_id, measurement.indicator_revision)
                    state = self._controller_monitor_state.setdefault(key, {
                        "value": None, "stagnant": 0, "regressed": 0})
                    previous = state.get("value")
                    delta = value - previous if isinstance(previous, (int, float)) else None
                    tolerance = max(1e-6, float(indicator.extraction_parameters.get("value_tolerance", 0.0)))
                    monitoring_status = ("baseline" if delta is None else
                        "progress_observed" if delta > tolerance else
                        "progress_regressed" if delta < -tolerance else "progress_stagnant")
                    inputs = (observation.action_outcome.input_events
                              if observation.action_outcome is not None else ())
                    confirmed_inputs = sum(1 for event in inputs if isinstance(event, Mapping) and
                        event.get("event") in {"keydown", "keyup", "mousedown", "mouseup", "mousemove"} and
                        (event.get("controller_id") in {None, record.execution_id} or
                         event.get("owner") == record.execution_id))
                    state["value"] = value
                    state["stagnant"] = state.get("stagnant", 0) + 1 if monitoring_status == "progress_stagnant" else 0
                    state["regressed"] = state.get("regressed", 0) + 1 if monitoring_status == "progress_regressed" else 0
                    self.metrics["controller_events"].append({
                        "controller_id": record.execution_id, "execution_id": record.execution_id,
                        "state": "effectiveness", "monitoring_status": monitoring_status,
                        "indicator_id": measurement.indicator_id,
                        "indicator_revision": measurement.indicator_revision,
                        "value": measurement.value, "delta": delta,
                        "confirmed_input_count": confirmed_inputs,
                        "stagnant_observations": state["stagnant"],
                        "regressed_observations": state["regressed"],
                        "observation_id": measurement.observation_id,
                        "source_timestamp_monotonic_s": measurement.captured_at_monotonic_s,
                        "evaluator_data_used": False,
                    })
                    if confirmed_inputs and state["regressed"] >= 2:
                        record.decision = "interrupt"
                        self._pending_execution_interrupt_reason = "controller_visual_progress_regressed"
                    elif confirmed_inputs and state["stagnant"] >= self.execution_progress_tracker.max_stagnant_windows:
                        record.decision = "interrupt"
                        self._pending_execution_interrupt_reason = "controller_visual_progress_stagnated"
            applicable = record.applicability
            if self._program_applicability_failures(applicable, scene_id=scene_id,
                    lifecycle=lifecycle, objective_id=current_objective, entities=entities):
                record.decision = "interrupt"
                self._pending_execution_interrupt_reason = "program_applicability_lost"
                continue
            failure = ExecutionProgressTracker.condition_met(record.failure_condition,
                indicators=indicators, entities=entities, lifecycle_state=lifecycle)
            completion = ExecutionProgressTracker.condition_met(record.completion_condition,
                indicators=indicators, entities=entities, lifecycle_state=lifecycle)
            if failure is True:
                record.decision = "interrupt"
                self.execution_progress_tracker.finish(record.execution_id,
                    state="failed", reason="objective_failure_condition")
                self._pending_execution_interrupt_reason = "objective_failure_condition"
                continue
            if completion is True:
                record.decision = "complete"
                self._pending_execution_interrupt_reason = "objective_condition_completed"
                continue
            condition = record.completion_condition
            indicator_id = condition.get("indicator_id") if condition.get("kind") == "indicator" else None
            measurement = next((item for item in reversed(self.objective_reward_engine.last_measurements)
                if item.indicator_id == indicator_id and item.valid), None) if indicator_id else None
            value = measurement.value if measurement is not None else None
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                direction = -1.0 if condition.get("operator") == "lte" else 1.0
                state = self.execution_progress_tracker.observe_progress(
                    record.execution_id, direction * float(value), confidence=.9,
                    timestamp_s=measurement.captured_at_monotonic_s,
                    measurement_id=(f"{measurement.indicator_id}:{measurement.indicator_revision}:"
                                    f"{measurement.observation_id}"))
                if state == "interrupt":
                    self._pending_execution_interrupt_reason = "objective_progress_regressed"
                elif state == "reconsider" and record.stagnant_windows >= self.execution_progress_tracker.max_stagnant_windows:
                    self._pending_execution_interrupt_reason = "objective_progress_stagnated"

    @staticmethod
    def _program_applicability_failures(applicability: dict[str, Any], *,
            scene_id: str | None, lifecycle: str, objective_id: str,
            entities: list[dict[str, Any]]) -> list[str]:
        failures = []
        if applicability.get("scene_ids") and scene_id not in applicability["scene_ids"]:
            failures.append("scene")
        if applicability.get("lifecycle_states") and lifecycle not in applicability["lifecycle_states"]:
            failures.append("lifecycle")
        if applicability.get("objective_id") and applicability["objective_id"] != objective_id:
            failures.append("objective")
        entity_type = applicability.get("entity_type")
        if entity_type and not any(row.get("entity_type") == entity_type for row in entities):
            failures.append("entity")
        return failures


    def _update_visual_entity_candidates(self, observation: HarnessObservation,
                                         scene_id: str | None,
                                         visual_matches: list[dict[str, Any]] | None = None) -> None:
        objective_model = getattr(self, "strategic_state", {}).get("objective_model") or {}
        current_objective_id = (str(objective_model.get("current_id") or "primary")
            if isinstance(objective_model, dict) else "primary")
        if (not getattr(self.capabilities, "entity_tracking", True) or
                (not observation.screenshot_path and observation.visual_frame is None)):
            self.explorer.update_visual_candidates([], timestamp_s=observation.captured_at_monotonic_s or observation.t,
                scene_id=scene_id, objective_id=current_objective_id,
                gameplay_context={"scene_id": scene_id},
                generate_candidates=self.capabilities.dynamic_cpu_candidates,
                semantic_learning=self.capabilities.semantic_learning)
            return
        entities = None
        decision_time = time.monotonic()
        boundary_rejections: list[dict[str, Any]] = []
        input_track_ids: list[str] = []
        worker_source: dict[str, Any] = {"status": "synchronous_or_unavailable"}
        if getattr(self, "_entity_worker_enabled", False) and observation.visual_frame is not None:
            result = (self.entity_worker.latest(episode_id=observation.episode_id, max_age_s=.6,
                        not_after_monotonic_s=observation.captured_at_monotonic_s or observation.t)
                      if self.entity_worker else None)
            if (result is not None and result.episode_id == observation.episode_id and
                    isinstance(result.payload, list) and
                    result.captured_at_monotonic_s <= (observation.captured_at_monotonic_s or observation.t) + .001):
                revisions = getattr(self, "_entity_detector_revisions", {})
                worker_source = {"status": "fresh_result", "source_frame_id": result.frame_id,
                    "source_capture_timestamp_monotonic_s": result.captured_at_monotonic_s,
                    "episode_id": result.episode_id, "payload_count": len(result.payload)}
                entities = []
                for raw in result.payload:
                    if not isinstance(raw, dict):
                        boundary_rejections.append({"track_id": None, "reason": "malformed_track_row"})
                        continue
                    track_id = str(raw.get("track_id", "")) or None
                    if track_id:
                        input_track_ids.append(track_id)
                    reasons = []
                    if raw.get("scene_id") != scene_id:
                        reasons.append("scene_mismatch")
                    if raw.get("detector_revision") != revisions.get(str(raw.get("entity_type"))):
                        reasons.append("detector_revision_mismatch")
                    if not HybridHarness._entity_row_is_fresh(raw, decision_time):
                        reasons.append("source_stale_or_invalid")
                    if reasons:
                        boundary_rejections.append({"track_id": track_id, "reason": "+".join(reasons)})
                    else:
                        entities.append(dict(raw))
            else:
                entities = []
                worker_source = {"status": "no_eligible_worker_result",
                    "reason": ("no_result" if result is None else
                        "episode_mismatch" if result.episode_id != observation.episode_id else
                        "invalid_payload_or_source_after_observation")}
        if entities is None and getattr(self, "_entity_worker_enabled", False):
            entities = []
        if entities is None:
            frame = observation.visual_frame
            if frame is None and observation.screenshot_path:
                from io import BytesIO
                from harnesses.cpu.frames import CapturedFrame, preprocess_frame
                image = Image.open(observation.screenshot_path).convert("RGB")
                buffer = BytesIO(); image.save(buffer, format="PNG")
                captured = float(observation.captured_at_monotonic_s or observation.t)
                frame = preprocess_frame(CapturedFrame(int(observation.step_index),
                    observation.episode_id or "legacy", captured, captured,
                    buffer.getvalue(), source_format="png", source="legacy_path"))
            entities = HybridHarness._process_visual_entity_frame(self, frame)[0] if frame else []
            # Legacy path-based observations have no capture-time scene metadata;
            # these synchronous detections are grounded in this current decision.
            for row in entities:
                if row.get("scene_id") is None:
                    row["scene_id"] = scene_id
        matched_labels = [normalize_lifecycle_label(row.get("label"))
            for row in (visual_matches or ()) if row.get("kind") == "lifecycle"]
        lifecycle = matched_labels[0] if matched_labels else self.lifecycle_manager.state
        valid_types = {item.entity_type for item in getattr(self, "visual_entity_descriptions", ())
            if HybridHarness._entity_perception_lifecycle_applicable(item, lifecycle)}
        applicable_entities = []
        for item in entities:
            # Unlabelled CPU discoveries are visual evidence, not action
            # permissions. Retain them for spatial modelling in every scene;
            # lifecycle arbitration still owns which actions may be executed.
            provisional_applicable = bool(item.get("provisional"))
            if item.get("entity_type") in valid_types or provisional_applicable:
                applicable_entities.append(item)
            else:
                boundary_rejections.append({"track_id": item.get("track_id"),
                    "reason": "lifecycle_or_definition_not_applicable"})
        entities = applicable_entities
        width, height = self.explorer.viewport
        # Entity worker results are published in viewport pixels (including
        # detector downscaling); legacy/source-size results are mapped here.
        transformed_entities = []
        for raw_entity in entities:
            if not isinstance(raw_entity, dict):
                boundary_rejections.append({"track_id": None, "reason": "malformed_track_row"})
                continue
            entity = dict(raw_entity)
            try:
                if entity.get("coordinate_space") != "viewport_pixels":
                    image_width = (observation.visual_frame.original_size[0]
                        if observation.visual_frame else width)
                    image_height = (observation.visual_frame.original_size[1]
                        if observation.visual_frame else height)
                    scale_x, scale_y = width / max(1, image_width), height / max(1, image_height)
                    center = entity.get("centroid")
                    if not isinstance(center, (tuple, list)) or len(center) != 2:
                        boundary_rejections.append({"track_id": entity.get("track_id"),
                            "reason": "invalid_centroid_or_coordinate_space"})
                        continue
                    entity["centroid"] = (float(center[0]) * scale_x, float(center[1]) * scale_y)
                    velocity = entity.get("velocity")
                    if isinstance(velocity, (tuple, list)) and len(velocity) == 2:
                        entity["velocity"] = (float(velocity[0]) * scale_x,
                                               float(velocity[1]) * scale_y)
                    entity["bbox"] = tuple(round(float(value) *
                        (scale_x if index % 2 == 0 else scale_y))
                        for index, value in enumerate(entity.get("bbox", ())))
                    entity["coordinate_space"] = "viewport_pixels"
                transformed_entities.append(entity)
            except (TypeError, ValueError, IndexError):
                boundary_rejections.append({"track_id": entity.get("track_id"),
                    "reason": "invalid_coordinate_transform"})
                continue
        entities = transformed_entities
        health_measurement = next((measurement for measurement in self.objective_reward_engine.last_measurements
                       if self.objective_reward_engine.indicators.get(measurement.indicator_id) and
                       self.objective_reward_engine.indicators[measurement.indicator_id].category == "health" and
                       measurement.valid and isinstance(measurement.value, (int, float))), None)
        health = None
        if health_measurement is not None:
            indicator = self.objective_reward_engine.indicators[health_measurement.indicator_id]
            low, high = indicator.expected_min, indicator.expected_max
            unit = str(indicator.extraction_parameters.get("unit", "")).casefold()
            if high is None or low is None or high <= low:
                if unit in {"%", "percent", "percentage"}:
                    low, high = 0.0, 100.0
                elif indicator.value_type in {"proportional", "numeric"} and 0 <= health_measurement.value <= 1:
                    low, high = 0.0, 1.0
            if low is not None and high is not None and high > low:
                health = min(1.0, max(0.0, (float(health_measurement.value) - low) / (high - low)))
        indicator_states = {}
        for measurement in self.objective_reward_engine.last_measurements:
            if not measurement.valid:
                continue
            indicator = self.objective_reward_engine.indicators.get(measurement.indicator_id)
            if indicator is None:
                continue
            indicator_states[measurement.indicator_id] = {
                "value": measurement.value, "value_type": indicator.value_type,
                "category": indicator.category,
                "expected_min": indicator.expected_min, "expected_max": indicator.expected_max,
                "unit": indicator.extraction_parameters.get("unit"),
            }
        objective_model = getattr(self, "strategic_state", {}).get("objective_model") or {}
        primary = objective_model.get("primary", {}) if isinstance(objective_model, dict) else {}
        primary_text = primary.get("text") if isinstance(primary, dict) else None
        intermediate = next((item for item in objective_model.get("intermediate", ())
            if isinstance(item, dict) and item.get("id") == objective_model.get("current_id")), {})
        intermediate_claim = intermediate.get("claim", {}) if isinstance(intermediate, dict) else {}
        active_strategy = getattr(self, "strategic_state", {}).get("active_strategy") or {}
        strategy_text = (active_strategy.get("approach") or active_strategy.get("summary") or
            active_strategy.get("strategy_id")) if isinstance(active_strategy, dict) else None
        confirmed_mechanics = [str(item.get("claim") or item.get("expected_outcome") or
            item.get("action")) for item in (getattr(self, "strategic_state", {}).get("mechanics") or ())
            if isinstance(item, dict)][:3]
        context_program = getattr(self, "_active_generated_runtime", None)
        execution_phase = ("generated_controller" if context_program is not None else
            "reusable_behavior" if getattr(self, "_active_reusable_behavior", None) else "cpu")
        # Context and health preparation may consume time. This is the final
        # freshness gate immediately before candidate generation, using wall
        # time for age and source capture time only for causal ordering.
        decision_time = time.monotonic()
        observation_capture = (observation.captured_at_monotonic_s
            if observation.captured_at_monotonic_s is not None else observation.t)
        expected_revisions = getattr(self, "_entity_detector_revisions", {})
        width, height = self.explorer.viewport
        final_entities = []
        player_candidates = []
        for raw_entity in entities:
            track_id = raw_entity.get("track_id") if isinstance(raw_entity, dict) else None
            reasons = []
            if not isinstance(raw_entity, dict):
                boundary_rejections.append({"track_id": None, "reason": "malformed_track_row"})
                continue
            try:
                capture = float(raw_entity.get("captured_at_monotonic_s",
                    raw_entity.get("track_timestamp_s", raw_entity.get("timestamp_s"))))
                confidence = float(raw_entity.get("confidence"))
                missed_raw = raw_entity.get("missed_observations", 0)
                if isinstance(missed_raw, bool) or not isinstance(missed_raw, int):
                    reasons.append("invalid_missed_observations")
                    missed = -1
                else:
                    missed = missed_raw
                center = raw_entity.get("centroid")
                if not isinstance(center, (tuple, list)) or len(center) != 2:
                    reasons.append("invalid_centroid")
                    x = y = float("nan")
                else:
                    x, y = float(center[0]), float(center[1])
            except (TypeError, ValueError, IndexError):
                boundary_rejections.append({"track_id": track_id, "reason": "malformed_timestamp_confidence_or_position"})
                continue
            age = decision_time - capture
            entity_type = str(raw_entity.get("entity_type", ""))
            if not math.isfinite(capture) or age < -.001 or age > .6:
                reasons.append("stale_or_invalid_capture_timestamp")
            if not math.isfinite(confidence) or not 0.0 <= confidence <= 1.0:
                reasons.append("invalid_confidence")
            if not math.isfinite(x) or not math.isfinite(y) or not (0 <= x < width and 0 <= y < height):
                reasons.append("invalid_or_out_of_viewport_centroid")
            if missed < 0:
                if "invalid_missed_observations" not in reasons:
                    reasons.append("invalid_missed_observations")
            elif missed != 0:
                reasons.append("missed_observation")
            if capture > float(observation_capture) + .001:
                reasons.append("source_after_decision_observation")
            if raw_entity.get("episode_id") != observation.episode_id:
                reasons.append("episode_mismatch")
            if raw_entity.get("scene_id") != scene_id:
                reasons.append("scene_mismatch")
            if (entity_type in expected_revisions and
                    raw_entity.get("detector_revision") != expected_revisions[entity_type]):
                reasons.append("detector_revision_mismatch")
            if reasons:
                boundary_rejections.append({"track_id": track_id, "reason": "+".join(reasons)})
                continue
            entity = dict(raw_entity)
            entity.update({"confidence": confidence, "missed_observations": missed,
                "centroid": (x, y), "captured_at_monotonic_s": capture,
                "freshness_s": max(0.0, age)})
            velocity = entity.get("velocity")
            try:
                parsed_velocity = tuple(float(value) for value in velocity)
                if len(parsed_velocity) != 2 or not all(math.isfinite(value) for value in parsed_velocity):
                    parsed_velocity = None
            except (TypeError, ValueError):
                parsed_velocity = None
            entity["velocity"] = parsed_velocity
            final_entities.append(entity)
            if (str(entity.get("semantic_role", "")).casefold() in {"player", "avatar"} and
                    confidence >= .55 and missed == 0):
                player_candidates.append((confidence, capture, entity))
        entities = final_entities
        spatial_snapshot = None
        navigation_suggestion = None
        spatial = getattr(self, "spatial_world_model", None)
        spatial_worker = getattr(self, "spatial_worker", None)
        if spatial is not None and spatial_worker is not None and observation.episode_id and observation.observation_id:
            spatial_frame = observation.visual_frame
            if spatial_frame is None and observation.screenshot_path:
                try:
                    spatial_frame = Image.open(observation.screenshot_path).convert("RGB")
                except (OSError, ValueError):
                    spatial_frame = None
            if spatial_frame is not None:
                physical_inputs = (observation.action_outcome.input_events
                    if observation.action_outcome is not None else ())
                for event in physical_inputs:
                    if isinstance(event, dict):
                        keys = ("event", "event_id", "execution_id", "controller_id", "candidate_id",
                            "input_dispatch_monotonic_s", "source_observation_id", "action_index", "action",
                            "input_dispatch_timestamp_uncertain", "input_dispatch_timestamp_source",
                            "input_dispatch_confirmed_at_monotonic_s")
                        self._spatial_input_history.append({key: event.get(key) for key in keys if key in event})
                del self._spatial_input_history[:-48]
                objective_text = " ".join((str(primary_text or ""),
                    str(intermediate_claim.get("text") if isinstance(intermediate_claim, dict) else ""))).casefold()
                target_roles = ( ("resource", "objective", "target")
                    if any(word in objective_text for word in ("collect", "resource", "coin", "battery", "fuel"))
                    else ("objective", "target", "resource"))
                resource_budgets = {indicator_id: float(state["value"])
                    for indicator_id, state in indicator_states.items()
                    if state.get("category") in {"resource", "health"} and
                       isinstance(state.get("value"), (int, float)) and
                       not isinstance(state.get("value"), bool) and
                       math.isfinite(float(state["value"])) and float(state["value"]) >= 0}
                spatial_result, spatial_generation = spatial_worker.submit(spatial_frame,
                    observation_id=observation.observation_id,
                    episode_id=observation.episode_id, scene_id=scene_id,
                    timestamp_s=float(observation.captured_at_monotonic_s or observation.t),
                    entities=entities, input_events=self._spatial_input_history,
                    semantic_player_claims=self._spatial_semantic_player_claims(
                        entities, observation, scene_id=scene_id),
                    held_state=observation.held_state or {},
                    elapsed_gameplay_s=observation.t,
                    target_roles=target_roles, resource_budgets=resource_budgets)
                self._spatial_latest_result = spatial_result
                self._spatial_worker_generation = spatial_generation
                if spatial_result is not None:
                    candidate_snapshot = spatial_result.snapshot
                    result_age = decision_time - candidate_snapshot.timestamp_s
                    if (candidate_snapshot.episode_id == observation.episode_id and
                            candidate_snapshot.scene_id == scene_id and
                            -.001 <= result_age <= .6 and
                            candidate_snapshot.timestamp_s <= float(observation_capture) + .001):
                        spatial_snapshot = candidate_snapshot
                        navigation_suggestion = spatial_result.navigation
                if (spatial_snapshot is not None and
                        spatial_generation != getattr(self, "_spatial_trace_generation", 0)):
                    self._spatial_trace_generation = spatial_generation
                    self.metrics.setdefault("spatial_updates_ms", []).append(
                        spatial_snapshot.processing_ms)
                    self.metrics.setdefault("spatial_player_identity", []).append({
                        "observation_id": spatial_snapshot.observation_id,
                        "track_id": spatial_snapshot.player_track_id,
                        "confidence": spatial_snapshot.player_identity_confidence,
                        "provenance": spatial_snapshot.player_identity_provenance,
                        **{key: value for key, value in spatial_capability_evidence(
                            spatial_snapshot).items() if key.startswith("player_position_")}})
                    writer = getattr(self, "trace_writer", None)
                    if writer is not None:
                        writer.emit("spatial.world_state", {
                            "camera_displacement": spatial_snapshot.camera_motion,
                            "camera_confidence": spatial_snapshot.camera_confidence,
                            "camera_following": spatial_snapshot.camera_following,
                            "camera_follow_confidence": spatial_snapshot.camera_follow_confidence,
                            "entity_count": len(spatial_snapshot.entities),
                            "provisional_entity_count": sum(bool(row.get("provisional"))
                                for row in entities),
                            "motion_profile_count": sum(row.estimated_speed_px_s > 0 or
                                row.estimated_inertia_s is not None
                                for row in spatial_snapshot.entities.values()),
                            "visual_grid_reconstructed": bool(spatial_result.grid.get(
                                "geometry_confidence", 0) >= .35),
                            "player_track_id": spatial_snapshot.player_track_id,
                            "player_identity_confidence": spatial_snapshot.player_identity_confidence,
                            "player_identity_provenance": spatial_snapshot.player_identity_provenance,
                            "identity_diagnostics": spatial_snapshot.identity_diagnostics,
                            **spatial_capability_evidence(spatial_snapshot,
                                navigation_suggestion=spatial_result.navigation,
                                movement_cost_samples=spatial_result.movement_cost_samples),
                            "scene_changed": spatial_snapshot.scene_changed,
                            "navigation_grid": spatial_result.grid,
                            "processing_ms": spatial_snapshot.processing_ms,
                            "source_observation_id": spatial_snapshot.observation_id,
                            "source_capture_monotonic_s": spatial_snapshot.timestamp_s,
                            "evaluator_data_used": False,
                        }, elapsed_s=spatial_result.elapsed_gameplay_s,
                            correlations={"observation_id": spatial_snapshot.observation_id,
                                "episode_id": spatial_snapshot.episode_id}, critical=False)
                    self._spatial_snapshot_observation_id = spatial_snapshot.observation_id
                for entity in entities:
                    if spatial_snapshot is None:
                        break
                    state = spatial_snapshot.entities.get(str(entity.get("track_id")))
                    if state is None:
                        continue
                    entity.update({"world_position": state.world_position,
                        "velocity": state.velocity, "camera_compensated_velocity": state.velocity,
                        "acceleration": state.acceleration, "movement_direction": state.direction,
                        "predicted_positions": state.predicted_positions,
                        "spatial_source_observation_id": state.source_observation_id,
                        "spatial_provenance": state.provenance})
                identified = spatial_snapshot.player_track_id if spatial_snapshot else None
                if identified and spatial_snapshot.player_identity_confidence >= .6:
                    for entity in entities:
                        if str(entity.get("track_id")) != identified:
                            continue
                        entity["semantic_role"] = "player"
                        state = spatial_snapshot.entities.get(identified)
                        if state is not None:
                            entity.update({"world_position": state.world_position,
                                "camera_compensated_velocity": state.velocity,
                                "acceleration": state.acceleration,
                                "predicted_positions": state.predicted_positions,
                                "player_identity_confidence": spatial_snapshot.player_identity_confidence,
                                "player_identity_provenance": spatial_snapshot.player_identity_provenance,
                                "spatial_source_observation_id": observation.observation_id})
                self._spatial_entities_current = [dict(entity) for entity in entities]
        player_entity = (max(player_candidates, key=lambda row: (row[0], row[1]))[2]
                         if player_candidates else None)
        if spatial is not None:
            for entity in entities:
                if str(entity.get("semantic_role", "")).casefold() not in {"player", "avatar"}:
                    continue
                validated_player_template = any(
                    item.entity_type == entity.get("entity_type") and
                    item.semantic_role in {"player", "avatar"} and
                    item.recognition_method == "template"
                    for item in getattr(self, "visual_entity_descriptions", ()))
                verified = bool(spatial_snapshot and
                    spatial_snapshot.player_track_id == str(entity.get("track_id")) and
                    spatial_snapshot.player_identity_confidence >= .6)
                if not verified and not validated_player_template:
                    entity["unvalidated_player_claim"] = {
                        "claimed_role": entity.get("semantic_role"),
                        "validation_status": "insufficient_input_motion_evidence",
                        "source_observation_id": observation.observation_id}
                    entity["semantic_role"] = "unknown"
                    if player_entity is entity:
                        player_entity = None
                elif not verified:
                    entity["player_identity_confidence"] = min(.95, max(.7,
                        float(entity.get("confidence", .7))))
                    entity["player_identity_provenance"] = "validated_visual_player_template"
        if spatial_snapshot and spatial_snapshot.player_track_id:
            identified_player = next((entity for entity in entities if
                str(entity.get("track_id")) == spatial_snapshot.player_track_id and
                spatial_snapshot.player_identity_confidence >= .6), None)
            if identified_player is not None:
                player_entity = identified_player
        if (player_entity is None and spatial_snapshot is not None and
                spatial_snapshot.player_identity_confidence >= .6):
            entities = _merge_confirmed_spatial_player(entities, spatial_snapshot,
                episode_id=observation.episode_id, scene_id=scene_id,
                decision_timestamp_s=decision_time)
            player_entity = next((entity for entity in entities
                if str(entity.get("track_id")) == spatial_snapshot.player_track_id and
                entity.get("semantic_role") == "player"), None)
        player = tuple(player_entity["centroid"]) if player_entity else None
        player_velocity = (player_entity.get("velocity") if player_entity else None)
        candidate_keys_before = {
            str(row.get("_candidate_key", "")) for row in self.explorer.candidates
            if str(row.get("_candidate_key", "")).startswith(DYNAMIC_CANDIDATE_PREFIXES)
        }
        objective_region = None
        for row in entities:
            if str(row.get("semantic_role", "")).casefold() != "objective":
                continue
            box = row.get("bbox")
            if not isinstance(box, (list, tuple)) or len(box) != 4:
                continue
            try:
                x1, y1, x2, y2 = (float(value) for value in box)
                if x2 > x1 and y2 > y1:
                    objective_region = (max(0.0, x1 / width), max(0.0, y1 / height),
                        min(1.0, x2 / width) - max(0.0, x1 / width),
                        min(1.0, y2 / height) - max(0.0, y1 / height))
                    break
            except (TypeError, ValueError):
                continue
        self.explorer.update_visual_candidates(entities, player_position=player,
            player_velocity=player_velocity,
            objective_region=objective_region,
            lifecycle_state=self.lifecycle_manager.state,
            health_value=float(health) if health is not None else None,
            health_indicator_id=health_measurement.indicator_id if health_measurement else None,
            health_indicator_revision=(health_measurement.indicator_revision if health_measurement else None),
            objective_id=current_objective_id,
            indicator_states=indicator_states,
            gameplay_context={
                "objective": (intermediate_claim.get("text") if isinstance(intermediate_claim, dict) else None)
                    or primary_text or "unknown",
                "strategy": strategy_text or "unknown",
                "mechanics": confirmed_mechanics,
                "execution": execution_phase,
                "execution_mechanism": getattr(self, "_selected_execution_mechanism", "cpu"),
                "scene_id": scene_id,
                "controls": sorted(self.explorer._allowed_keys)[:8],
                "navigation_path": (navigation_suggestion.get("path")
                    if navigation_suggestion else None),
                "navigation_cell_size_px": (getattr(spatial, "last_grid", {}).get("cell_size_px", 32)
                    if spatial is not None else 32),
                "recent_outcome": (self.explorer.last_reward_updates[-1].get("reward_scope")
                    if self.explorer.last_reward_updates else "unknown"),
            },
            timestamp_s=decision_time,
            scene_id=scene_id,
            episode_id=observation.episode_id,
            generate_candidates=self.capabilities.dynamic_cpu_candidates,
            semantic_learning=self.capabilities.semantic_learning,
            reusable_behavior=(getattr(self, "_active_reusable_behavior", None)
                if getattr(self.capabilities, "reusable_behaviors", True) else None),
            screenshot_path=str(observation.screenshot_path) if observation.screenshot_path else None,
            visual_frame=observation.visual_frame,
            navigation_direction=(navigation_suggestion.get("direction")
                if navigation_suggestion else None),
            spatial_control=bool(getattr(self.capabilities,
                "spatial_control_primitives", False)))
        dynamic_candidates = [row for row in self.explorer.candidates
            if str(row.get("_candidate_key", "")).startswith(DYNAMIC_CANDIDATE_PREFIXES)]
        dynamic_keys = {str(row.get("_candidate_key")) for row in dynamic_candidates}
        writer = getattr(self, "trace_writer", None)
        if self.capabilities.dynamic_cpu_candidates and writer is not None:
            records = []
            for row in dynamic_candidates:
                key = str(row.get("_candidate_key", ""))
                candidate_index = self.explorer.candidates.index(row)
                records.append({
                    "candidate_id": self.explorer._action_id(candidate_index, row),
                    "candidate_key": key,
                    "track_id": row.get("_entity_track_id"),
                    "entity_type": row.get("_entity_type"),
                    "semantic_role": row.get("_entity_semantic_role"),
                    "action": {name: value for name, value in row.items()
                               if not str(name).startswith("_")},
                })
            predicted_track_ids = ({track_id for track_id, state in spatial_snapshot.entities.items()
                if state.previous_position is not None and state.predicted_positions and
                   (abs(state.velocity[0]) + abs(state.velocity[1]) > 1e-6)}
                if spatial_snapshot is not None else set())
            prediction_action_count = sum(
                str(row.get("candidate_key", "")).startswith(("approach:", "avoid:")) and
                str(row.get("track_id")) in predicted_track_ids for row in records)
            target_entities = [row for row in entities if str(row.get("semantic_role", "")).casefold()
                in {"target", "resource", "interactable", "threat", "enemy", "hazard"}]
            if dynamic_candidates:
                empty_reason = None
            elif not entities:
                empty_reason = "no_fresh_applicable_entities"
            elif not target_entities:
                empty_reason = "no_actionable_semantic_roles"
            elif not player:
                empty_reason = ("mouse_interactions_disabled" if not self.explorer._allow_mouse
                    else "player_track_unavailable_for_relative_actions")
            elif not self.explorer._allowed_keys:
                empty_reason = "no_allowed_directional_controls"
            else:
                empty_reason = "no_candidate_for_available_entity_and_controls"
            explorer_diagnostics = getattr(self.explorer,
                "last_visual_candidate_diagnostics", {})
            writer.emit("cpu.dynamic_candidate_evaluation", {
                "source_observation_id": observation.observation_id,
                "source_frame_id": getattr(observation.visual_frame, "frame_id", None),
                "source_capture_timestamp_monotonic_s": observation_capture,
                "decision_timestamp_monotonic_s": decision_time,
                "scene_id": scene_id,
                "worker_source": worker_source,
                "input_track_ids": input_track_ids[:32],
                "eligible_track_ids": [str(row.get("track_id")) for row in entities[:32]],
                "candidate_input_track_ids": [str(row.get("track_id")) for row in final_entities[:32]],
                "filter_rejections": boundary_rejections[:32],
                "entity_count": len(entities),
                "entity_roles": sorted({str(row.get("semantic_role", "unknown"))
                                         for row in entities}),
                "player_position_available": player is not None,
                "mouse_interaction_allowed": bool(self.explorer._allow_mouse),
                "allowed_directional_controls": sorted(self.explorer._allowed_keys),
                "dynamic_enabled": bool(self.capabilities.dynamic_cpu_candidates),
                "candidate_count": len(records),
                "provisional_entity_count": sum(bool(row.get("provisional")) for row in entities),
                "approach_candidate_count": sum(str(row.get("candidate_key", "")).startswith("approach:")
                                                 for row in records),
                "avoidance_candidate_count": sum(str(row.get("candidate_key", "")).startswith("avoid:")
                                                  for row in records),
                "navigation_candidate_count": sum(str(row.get("candidate_key", "")).startswith("navigate:")
                                                   for row in records),
                "prediction_action_count": prediction_action_count,
                "spatial_control_candidate_count": sum(
                    str(row.get("candidate_key", "")).startswith("spatial-plan:")
                    for row in records),
                "candidates": records,
                "explorer_candidate_diagnostics": explorer_diagnostics,
                "added_candidate_keys": sorted(dynamic_keys - candidate_keys_before),
                "removed_candidate_keys": sorted(candidate_keys_before - dynamic_keys),
                "empty_reason": empty_reason,
            }, elapsed_s=observation.t,
                correlations={"observation_id": observation.observation_id,
                              "scene_id": scene_id})

    def _cache_visual_source_frame(self, frame: VisualFrame) -> None:
        # Keep the exact screencast bytes in the bounded RAM ring so benchmark
        # evidence can later retain the same source frame as a detector row.
        # This runs on the visual worker and performs no disk I/O.
        ram_store = getattr(self, "_ram_screenshot_store", None)
        if ram_store is not None and getattr(frame, "compressed_rgb", None):
            suffix = ".png" if str(getattr(frame, "source_format", "jpeg")).lower() == "png" else ".jpg"
            try:
                ram_store.store(int(frame.frame_id), frame.compressed_rgb, suffix)
            except (BufferError, OSError):
                logger.warning("could not retain visual source frame in RAM: episode=%s frame=%s",
                    frame.episode_id, frame.frame_id, exc_info=True)

    def _process_visual_entity_frame(self, frame: VisualFrame) -> tuple[list[dict[str, Any]], float]:
        from harnesses.cpu.perception import OBSERVATION_IMAGE_CACHE
        source_frames = getattr(self, "_entity_source_frame_cache", None)
        if source_frames is None:
            source_frames = {}
            self._entity_source_frame_cache = source_frames
        source_frames[(str(frame.episode_id), str(frame.frame_id))] = frame
        # Detector results are fresh for at most 600 ms; keep a little more
        # than that source window so delayed worker publication can still
        # retain the exact immutable frame that produced a track.
        if len(source_frames) > 32:
            for key in list(source_frames)[:-32]:
                source_frames.pop(key, None)
        cache_source = getattr(self, "_cache_visual_source_frame", None)
        if callable(cache_source):
            cache_source(frame)
        image = OBSERVATION_IMAGE_CACHE.load(frame)
        original_size = image.size
        if image.width * image.height > 512 * 512:
            scale = (512 * 512 / (image.width * image.height)) ** .5
            image = image.resize((max(1, round(image.width * scale)),
                                  max(1, round(image.height * scale))), Image.Resampling.BILINEAR)
        entities = []
        with getattr(self, "_entity_worker_lock", contextlib.nullcontext()):
            if not hasattr(self, "_entity_detection_results"):
                self._entity_detection_results = {}
            worker = getattr(self, "entity_worker", None)
            if worker is not None and worker.episode_id != frame.episode_id:
                return [], 0.0
            current_scene_id = getattr(self, "scene_id", None) or frame.source_scene_id
            scene_id = getattr(frame, "source_scene_id", None) or current_scene_id
            # Process against the immutable source scene, even if the main loop
            # has since advanced. The result remains tagged with that source
            # scene and the CPU consumer applies its freshness/applicability
            # gate; dropping it here starved discovery whenever queued work
            # crossed a scene update.
            lifecycle_state = (getattr(frame, "source_lifecycle_state", None) or
                getattr(getattr(self, "lifecycle_manager", None), "state", None))
            descriptions = tuple(item for item in getattr(self, "visual_entity_descriptions", ())
                if (not item.applicable_scenes or scene_id in item.applicable_scenes) and
                   HybridHarness._entity_perception_lifecycle_applicable(item, lifecycle_state))
            if current_scene_id and scene_id != current_scene_id:
                # VLM-defined semantic templates are scene-specific evidence.
                # Do not learn from or publish a stale semantic detector result
                # after the live scene has changed. The independent CPU
                # provisional tracker below still consumes the source frame,
                # tagged with its original scene provenance.
                descriptions = ()
            detector_budget_s = max(.001, float(getattr(self, "entity_detector_budget_s", .012)))
            processing_deadline = time.perf_counter() + detector_budget_s
            detector_start = 0
            detector_budget = max(1, int(getattr(self, "entity_detector_budget", 8)))
            if descriptions:
                actionable_roles = {"target", "resource", "threat", "interactable", "objective"}
                def detector_priority(item: VisualEntityDescription) -> tuple[int, str]:
                    role = str(item.semantic_role).lower()
                    return (0 if role == "player" else 1 if role in actionable_roles else 2, item.entity_type)
                priority_order = sorted(descriptions, key=detector_priority)
                player_description = next((item for item in priority_order
                    if str(item.semantic_role).lower() == "player"), None)
                ordinary_order = ([item for item in priority_order if item is not player_description]
                    if player_description is not None else priority_order)
                detector_start = (int(getattr(self, "_entity_detector_cursor", 0)) %
                    max(1, len(ordinary_order)))
                ordinary_rotated = (ordinary_order[detector_start:] + ordinary_order[:detector_start]
                    if ordinary_order else [])
                # A semantic player template is a prerequisite for spatial
                # localization. Keep one bounded slot for it on every source
                # frame; round-robin fairness applies to the remaining entity
                # detectors, so a large inventory cannot rotate player search
                # out past the position freshness window.
                rotated = ([player_description] if player_description is not None else []) + ordinary_rotated
                def tracker_has_pending(tracker: Any) -> bool:
                    if tracker is None:
                        return False
                    pending_flag = getattr(tracker, "has_pending_search", None)
                    if pending_flag is not None:
                        return bool(pending_flag)
                    return bool(getattr(tracker, "_template_progress", {}) or
                                getattr(tracker, "_component_progress", {}))
                pending = [item for item in priority_order
                    if tracker_has_pending(self.visual_entity_trackers.get(item.entity_type))]
                pending_player = next((item for item in pending
                    if str(item.semantic_role).lower() == "player"), None)
                pending_ordinary = ([item for item in pending if item is not pending_player]
                    if pending_player is not None else pending)
                pending_start = (int(getattr(self, "_entity_pending_cursor", 0)) %
                    max(1, len(pending_ordinary)))
                pending_ordinary_rotated = (pending_ordinary[pending_start:] + pending_ordinary[:pending_start]
                    if pending_ordinary else [])
                pending_rotated = ([pending_player] if pending_player is not None else []) + pending_ordinary_rotated
                pending_types = {item.entity_type for item in pending}
                if len(descriptions) == 1:
                    scheduled = rotated[:1]
                    round_robin_types = {scheduled[0].entity_type}
                elif detector_budget == 1:
                    # Alternate pending-search service with ordinary rotation
                    # so a single-slot budget cannot starve either class.
                    turn = int(getattr(self, "_entity_detector_schedule_tick", 0))
                    if pending_rotated and turn % 2 == 0:
                        scheduled = pending_rotated[:1]
                        round_robin_types = set()
                    else:
                        scheduled = rotated[:1]
                        round_robin_types = {scheduled[0].entity_type}
                else:
                    pending_slots = min(len(pending), max(1, detector_budget // 2))
                    pending_selected = pending_rotated[:pending_slots]
                    remaining_slots = detector_budget - len(pending_selected)
                    round_robin = [item for item in rotated
                        if item.entity_type not in {row.entity_type for row in pending_selected}]
                    rr_selected = round_robin[:remaining_slots]
                    scheduled = pending_selected + rr_selected
                    round_robin_types = {item.entity_type for item in rr_selected}
            else:
                scheduled = ()
                round_robin_types = set()
            processed_detectors = 0
            detector_deadline_s = detector_budget_s
            detector_slice_s = detector_deadline_s / max(1, len(scheduled))
            detector_slices = [detector_slice_s] * len(scheduled)
            if (scheduled and player_description is not None and
                    scheduled[0].entity_type == player_description.entity_type and
                    len(scheduled) > 1):
                # Global player template searches were repeatedly abandoned
                # after tiny equal-share slices and restarted on newer frames.
                # Give the current player search most of this bounded worker
                # budget, leaving the remainder for other detectors.
                player_slice = min(detector_deadline_s * .75, .009)
                remainder_slice = (detector_deadline_s - player_slice) / (len(scheduled) - 1)
                detector_slices = [player_slice] + [remainder_slice] * (len(scheduled) - 1)
            scale_x = self.explorer.viewport[0] / max(1, image.width)
            scale_y = self.explorer.viewport[1] / max(1, image.height)
            for detector_index, description in enumerate(scheduled):
                if time.perf_counter() >= processing_deadline:
                    break
                attempt_start = time.perf_counter()
                detector_deadline = min(processing_deadline,
                    attempt_start + detector_slices[detector_index])
                # Advance only for a detector whose update will actually be
                # invoked. If the overall budget expires first, its scheduled
                # position remains available on the next source frame.
                if description.entity_type in round_robin_types:
                    if description is not player_description:
                        for position, rotated_item in enumerate(ordinary_rotated):
                            if rotated_item.entity_type == description.entity_type:
                                self._entity_detector_cursor = (detector_start + position + 1) % max(
                                    1, len(ordinary_order))
                                break
                if description.entity_type in pending_types and pending_rotated:
                    if description is not pending_player:
                        for position, pending_item in enumerate(pending_ordinary_rotated):
                            if pending_item.entity_type == description.entity_type:
                                self._entity_pending_cursor = (pending_start + position + 1) % max(
                                    1, len(pending_ordinary))
                                break
                if detector_budget == 1 and len(descriptions) > 1:
                    self._entity_detector_schedule_tick = int(
                        getattr(self, "_entity_detector_schedule_tick", 0)) + 1
                tracker = self.visual_entity_trackers.get(description.entity_type)
                if tracker is None:
                    # A missing tracker is a failed scheduled attempt. Advance
                    # fairness state so a stale registration cannot pin the
                    # detector budget forever.
                    logger.warning("scheduled visual detector has no tracker: type=%s",
                        description.entity_type)
                    continue
                scaled_description = description
                if image.size != original_size:
                    area_scale = image.width * image.height / (original_size[0] * original_size[1])
                    scaled_description = replace(description,
                        min_area=max(1, round(description.min_area * area_scale)),
                        max_area=(max(1, round(description.max_area * area_scale))
                                  if description.max_area is not None else None))
                try:
                    tracks = tracker.update(image, scaled_description,
                        observation_id=f"frame:{frame.episode_id}:{frame.frame_id}",
                        timestamp_s=frame.captured_at_monotonic_s, scene_id=scene_id,
                        deadline_s=detector_deadline, frame_id=frame.frame_id)
                except Exception:
                    logger.exception("entity detector failed: type=%s episode=%s frame=%s",
                        description.entity_type, frame.episode_id, frame.frame_id)
                    record_health = getattr(self, "_record_entity_detector_health", None)
                    if callable(record_health):
                        record_health(description.entity_type, frame=frame,
                            tracker=tracker, error=True)
                    clear_pending = getattr(tracker, "clear_pending", None)
                    if callable(clear_pending):
                        clear_pending()
                    processed_detectors += 1
                    continue
                record_health = getattr(self, "_record_entity_detector_health", None)
                if callable(record_health):
                    record_health(description.entity_type, frame=frame,
                        tracker=tracker, tracks=tracks,
                        image_size=image.size, viewport_size=self.explorer.viewport,
                        scene_id=scene_id)
                processed_detectors += 1
                for track in tracks:
                    if track.confidence >= .35:
                        # Tracker coordinates are in the bounded processing
                        # image. Publish all geometry in original viewport px.
                        source_observation_id = track.last_observation_id
                        source_frame_id = track.last_frame_id
                        if source_frame_id is None and source_observation_id.startswith("frame:"):
                            source_frame_id = source_observation_id.rsplit(":", 1)[-1]
                            if str(source_frame_id).isdigit():
                                source_frame_id = int(source_frame_id)
                        source_timestamp = float(track.last_timestamp_s)
                        entities.append({"track_id": track.track_id, "entity_type": track.entity_type,
                            "detector_revision": getattr(self, "_entity_detector_revisions", {}).get(
                                description.entity_type),
                            "semantic_role": track.semantic_role,
                            "bbox": tuple(round(value * (scale_x if index % 2 == 0 else scale_y))
                                for index, value in enumerate(track.bbox)),
                            "centroid": (track.centroid[0] * scale_x, track.centroid[1] * scale_y),
                            "velocity": (track.velocity[0] * scale_x, track.velocity[1] * scale_y),
                            "confidence": track.confidence,
                            "observation_id": source_observation_id,
                            "source_observation_id": source_observation_id,
                            "frame_id": source_frame_id,
                            "captured_at_monotonic_s": source_timestamp,
                            "timestamp_s": source_timestamp,
                            "missed_observations": track.missed_observations,
                            "track_timestamp_s": track.last_timestamp_s,
                            "freshness_s": max(0.0, frame.captured_at_monotonic_s-track.last_timestamp_s), "episode_id": frame.episode_id,
                            "scene_id": scene_id, "coordinate_space": "viewport_pixels"})
                # Update only this detector's published snapshot. A scheduled
                # detector miss is meaningful; unscheduled detectors retain
                # their own last valid result until their tracks age out.
                self._entity_detection_results[description.entity_type] = [
                    row for row in entities if row["entity_type"] == description.entity_type]
            now = frame.captured_at_monotonic_s
            combined = []
            valid_types = {item.entity_type for item in descriptions}
            for entity_type in list(self._entity_detection_results):
                if entity_type not in valid_types:
                    self._entity_detection_results.pop(entity_type, None)
                    continue
                for row in self._entity_detection_results[entity_type]:
                    if row.get("detector_revision") != getattr(self, "_entity_detector_revisions", {}).get(entity_type):
                        continue
                    age = max(0.0, now - float(row.get("track_timestamp_s", now)))
                    if row.get("episode_id") == frame.episode_id and age <= .6:
                        combined.append({**row, "freshness_s": age})
            capabilities = getattr(self, "capabilities", None)
            if (getattr(capabilities, "autonomous_object_discovery", False) and
                    getattr(capabilities, "entity_tracking", False)):
                # CPU proposals remain available before the asynchronous VLM
                # has supplied semantic definitions. Accepted definitions can
                # enrich a nearby provisional visual identity on later frames.
                provisional = self.autonomous_object_tracker.update(image,
                    observation_id=f"frame:{frame.episode_id}:{frame.frame_id}",
                    episode_id=frame.episode_id, scene_id=scene_id,
                    timestamp_s=frame.captured_at_monotonic_s)
                provisional_rows = []
                for track in provisional:
                    if track.missed_observations != 0:
                        continue
                    semantic = min(combined, key=lambda row: math.dist(
                        tuple(row.get("centroid", (float("inf"), float("inf")))),
                        track.centroid), default=None)
                    if semantic is not None and math.dist(
                            tuple(semantic.get("centroid", (float("inf"), float("inf")))),
                            track.centroid) <= 32.0:
                        track.enrich(entity_type=str(semantic.get("entity_type", track.entity_type)),
                                     semantic_role=str(semantic.get("semantic_role", "unknown")))
                        combined.remove(semantic)
                    bbox = tuple(round(value * (scale_x if index % 2 == 0 else scale_y))
                                 for index, value in enumerate(track.bbox))
                    centroid = (track.centroid[0] * scale_x, track.centroid[1] * scale_y)
                    provisional_rows.append({
                        "track_id": track.track_id, "entity_type": track.entity_type,
                        "semantic_role": track.semantic_role, "bbox": bbox,
                        "centroid": centroid,
                        # SpatialWorldModel uses appearance and size to safely
                        # carry motion/player evidence across CPU track-ID churn.
                        "appearance_signature": track.mean_rgb,
                        "mean_rgb": track.mean_rgb, "area": track.area,
                        "velocity": (track.velocity[0] * scale_x, track.velocity[1] * scale_y),
                        "confidence": track.confidence, "observation_id": track.last_observation_id,
                        "source_observation_id": track.last_observation_id,
                        "frame_id": frame.frame_id,
                        "captured_at_monotonic_s": track.last_timestamp_s,
                        "timestamp_s": track.last_timestamp_s,
                        "missed_observations": track.missed_observations,
                        "track_timestamp_s": track.last_timestamp_s,
                        "freshness_s": max(0.0, now-track.last_timestamp_s),
                        "episode_id": frame.episode_id, "scene_id": scene_id,
                        "coordinate_space": "viewport_pixels",
                        "provisional": track.provisional,
                        "static_fraction": track.static_fraction,
                        "association_ambiguous": track.association_ambiguous,
                        "spatial_provenance": "cpu_quantized_components"})
                combined.extend(provisional_rows)
        return combined, 1.0 if combined else .5

    def _record_entity_detector_health(self, entity_type: str, *, frame: VisualFrame,
            tracker: Any, tracks: list[Any] | None = None, error: bool = False,
            image_size: tuple[int, int] | None = None,
            viewport_size: tuple[int, int] | None = None,
            scene_id: str | None = None) -> None:
        """Count completed detector passes separately from temporary invisibility."""
        health = self._entity_detector_health.setdefault(entity_type, {
            "searches_started": 0, "completed_searches": 0, "successful_searches": 0,
            "consecutive_empty_searches": 0, "runtime_errors": 0,
            "resumed_slices": 0, "expired_searches": 0,
            "invalidated_searches": 0, "processing_seconds": 0.0,
            "pending_slices": 0,
            "first_consecutive_empty_at_monotonic_s": None,
            "last_outcome": "unobserved", "last_completed_at_monotonic_s": None,
            "last_detection_at_monotonic_s": None, "last_pending_event_at_monotonic_s": None,
            "_tracker_stats": {}, "_unreported_search_deltas": {},
        })
        stats = getattr(tracker, "processing_stats", None)
        expired_delta = invalidated_delta = started_delta = 0
        pending = bool(getattr(tracker, "has_pending_search", False))
        if isinstance(stats, dict):
            previous = health.setdefault("_tracker_stats", {})
            deltas = {}
            for key in ("searches_started", "resumed_slices", "expired_searches",
                        "invalidated_searches", "processing_seconds", "completed_searches"):
                current = stats.get(key, 0)
                old = previous.get(key, 0)
                delta = max(0, current - old) if isinstance(current, (int, float)) and isinstance(old, (int, float)) else 0
                deltas[key] = delta
                previous[key] = current
            for key in ("searches_started", "resumed_slices", "expired_searches", "invalidated_searches",
                        "processing_seconds"):
                health[key] = health.get(key, 0) + deltas[key]
            unreported = health.setdefault("_unreported_search_deltas", {})
            for key in ("searches_started", "resumed_slices", "expired_searches",
                        "invalidated_searches", "completed_searches", "processing_seconds"):
                unreported[key] = unreported.get(key, 0) + deltas[key]
            if pending:
                health["pending_slices"] += 1
                health["last_outcome"] = "search_pending"
            completed_delta = int(deltas["completed_searches"])
            expired_delta = int(deltas["expired_searches"])
            invalidated_delta = int(deltas["invalidated_searches"])
            started_delta = int(deltas["searches_started"])
        else:
            completed_delta = 0 if pending else 1
            expired_delta = invalidated_delta = started_delta = 0
            unreported = health.setdefault("_unreported_search_deltas", {})
            if completed_delta:
                unreported["completed_searches"] = unreported.get("completed_searches", 0) + completed_delta
        if error:
            health["runtime_errors"] = int(health.get("runtime_errors", 0)) + 1
            health["last_outcome"] = "runtime_error"
        if completed_delta > 0:
            health["completed_searches"] = int(health.get("completed_searches", 0)) + completed_delta
            health["last_completed_at_monotonic_s"] = frame.captured_at_monotonic_s
            fresh = any(getattr(track, "entity_type", None) == entity_type and
                        getattr(track, "missed_observations", 1) == 0 and
                        0 <= frame.captured_at_monotonic_s - getattr(track, "last_timestamp_s", float("inf")) <= .6
                        for track in (tracks or ()))
            if fresh:
                health["successful_searches"] = int(health.get("successful_searches", 0)) + 1
                health["consecutive_empty_searches"] = 0
                health["first_consecutive_empty_at_monotonic_s"] = None
                health["last_outcome"] = "detected"
                health["last_detection_at_monotonic_s"] = frame.captured_at_monotonic_s
            else:
                if int(health.get("consecutive_empty_searches", 0)) == 0:
                    health["first_consecutive_empty_at_monotonic_s"] = frame.captured_at_monotonic_s
                health["consecutive_empty_searches"] = int(
                    health.get("consecutive_empty_searches", 0)) + 1
                health["last_outcome"] = "no_match_or_not_visible"
                description = next((item for item in getattr(self, "visual_entity_descriptions", ())
                    if item.entity_type == entity_type), None)
                role = str(getattr(description, "semantic_role", "")).lower()
                last_evidence = health.get("last_failure_evidence_at_monotonic_s")
                if (role in {"player", "target", "resource", "threat", "interactable", "objective"} and
                        (last_evidence is None or
                         frame.captured_at_monotonic_s - float(last_evidence) >= 5.0)):
                    retain = getattr(self, "_retain_entity_evidence_frame", None)
                    if callable(retain):
                        retain(frame, f"entity_tracking_failure:{entity_type}")
                        health["last_failure_evidence_at_monotonic_s"] = frame.captured_at_monotonic_s

            HybridHarness._record_entity_track_transitions(self, entity_type, frame=frame,
                tracker=tracker, tracks=tracks or (), image_size=image_size,
                viewport_size=viewport_size, scene_id=scene_id)

        pending_heartbeat = pending and (
            health.get("last_pending_event_at_monotonic_s") is None or
            frame.captured_at_monotonic_s - float(health["last_pending_event_at_monotonic_s"]) >= 1.0)
        if completed_delta or expired_delta or invalidated_delta or error or pending_heartbeat:
            writer = getattr(self, "trace_writer", None)
            if writer is not None:
                source_tracks = [track for track in (tracks or ())
                    if getattr(track, "entity_type", None) == entity_type
                    and getattr(track, "missed_observations", 1) == 0]
                fresh_source_tracks = [track for track in source_tracks
                    if 0 <= frame.captured_at_monotonic_s - float(
                        getattr(track, "last_timestamp_s", float("inf"))) <= .6]
                if image_size and viewport_size and image_size[0] > 0 and image_size[1] > 0:
                    scale_x = viewport_size[0] / image_size[0]
                    scale_y = viewport_size[1] / image_size[1]
                else:
                    scale_x = scale_y = 1.0
                fresh_track_details = []
                for track in sorted(fresh_source_tracks,
                        key=lambda item: float(getattr(item, "confidence", 0.0)), reverse=True)[:8]:
                    try:
                        source_timestamp = float(track.last_timestamp_s)
                        confidence = float(track.confidence)
                        bbox = [round(float(value) * (scale_x if index % 2 == 0 else scale_y), 2)
                            for index, value in enumerate(track.bbox)]
                        centroid = [round(float(track.centroid[0]) * scale_x, 2),
                            round(float(track.centroid[1]) * scale_y, 2)]
                        velocity = [round(float(track.velocity[0]) * scale_x, 2),
                            round(float(track.velocity[1]) * scale_y, 2)]
                        if len(bbox) != 4 or not all(math.isfinite(value) for value in bbox + centroid
                                + velocity + [source_timestamp, confidence]):
                            continue
                    except (AttributeError, TypeError, ValueError, IndexError):
                        continue
                    source_frame = getattr(track, "last_frame_id", None)
                    fresh_track_details.append({
                        "track_id": str(getattr(track, "track_id", "")),
                        "entity_type": entity_type,
                        "semantic_role": getattr(track, "semantic_role", None),
                        "confidence": confidence,
                        "bbox_viewport_px": bbox,
                        "centroid_viewport_px": centroid,
                        "velocity_viewport_px_s": velocity,
                        "source_observation_id": getattr(track, "last_observation_id", None),
                        "source_frame_id": source_frame,
                        "source_capture_timestamp_monotonic_s": source_timestamp,
                        "freshness_s": max(0.0, frame.captured_at_monotonic_s - source_timestamp),
                        "episode_id": frame.episode_id,
                        "scene_id": scene_id,
                        "detector_revision": getattr(self, "_entity_detector_revisions", {}).get(entity_type),
                    })
                payload = {
                    "entity_type": entity_type,
                    "detector_revision": getattr(self, "_entity_detector_revisions", {}).get(entity_type),
                    "episode_id": frame.episode_id, "frame_id": frame.frame_id,
                    "captured_at_monotonic_s": frame.captured_at_monotonic_s,
                    # Deltas are accumulated until the next emitted event so
                    # pending heartbeats do not consume unreported changes.
                    "searches_started_delta": unreported.get("searches_started", 0),
                    "completed_searches_delta": unreported.get("completed_searches", 0),
                    "expired_searches_delta": unreported.get("expired_searches", 0),
                    "invalidated_searches_delta": unreported.get("invalidated_searches", 0),
                    "searches_started_total": health.get("searches_started", 0),
                    "completed_searches_total": health.get("completed_searches", 0),
                    "expired_searches_total": health.get("expired_searches", 0),
                    "invalidated_searches_total": health.get("invalidated_searches", 0),
                    "resumed_slices_delta": unreported.get("resumed_slices", 0),
                    "resumed_slices_total": health.get("resumed_slices", 0),
                    "processing_seconds_total": health.get("processing_seconds", 0.0),
                    "processing_seconds_delta": unreported.get("processing_seconds", 0.0),
                    "pending": pending,
                    "outcome": health.get("last_outcome"),
                    "fresh_track_source_frames": [getattr(track, "last_frame_id", None)
                        for track in fresh_source_tracks],
                    "fresh_track_count": len(fresh_source_tracks),
                    "stale_track_count": len(source_tracks) - len(fresh_source_tracks),
                    "fresh_tracks": fresh_track_details,
                    "search_diagnostics": dict(getattr(tracker,
                        "last_search_diagnostics", {}) or {}),
                    "coordinate_space": "viewport_pixels",
                }
                writer.emit("visual.detector_search", payload,
                    elapsed_s=getattr(frame, "elapsed_gameplay_s", None),
                    correlations={"episode_id": frame.episode_id,
                        "frame_id": frame.frame_id, "detector_revision": payload["detector_revision"]})
                health["_unreported_search_deltas"] = {}
            if pending_heartbeat:
                health["last_pending_event_at_monotonic_s"] = frame.captured_at_monotonic_s

    def _record_entity_track_transitions(self, entity_type: str, *, frame: VisualFrame,
            tracker: Any, tracks: Any, image_size: tuple[int, int] | None,
            viewport_size: tuple[int, int] | None, scene_id: str | None) -> None:
        """Persist bounded identity, movement, loss and reacquisition evidence."""
        writer = getattr(self, "trace_writer", None)
        if writer is None:
            return
        event_state = getattr(self, "_entity_track_event_state", None)
        if event_state is None:
            event_state = {}
            self._entity_track_event_state = event_state
        state_by_type = event_state.setdefault(entity_type, {})
        scale_x = (viewport_size[0] / image_size[0] if image_size and viewport_size and
            image_size[0] > 0 else 1.0)
        scale_y = (viewport_size[1] / image_size[1] if image_size and viewport_size and
            image_size[1] > 0 else 1.0)
        current_ids: set[str] = set()
        callback = getattr(self, "_retain_entity_evidence_frame", None)
        source_frames = getattr(self, "_entity_source_frame_cache", {})
        description_by_type = {item.entity_type: item for item in
            getattr(self, "visual_entity_descriptions", ())}
        semantic_role = str(getattr(description_by_type.get(entity_type),
            "semantic_role", "unknown")).lower()

        def emit(state: str, payload: dict[str, Any]) -> None:
            body = {"entity_type": entity_type, "state": state,
                "semantic_role": semantic_role,
                "episode_id": frame.episode_id, "scene_id": scene_id,
                "detector_revision": getattr(self, "_entity_detector_revisions", {}).get(entity_type),
                "event_frame_id": frame.frame_id,
                "event_capture_timestamp_monotonic_s": frame.captured_at_monotonic_s,
                **payload}
            writer.emit("visual.entity_track", body,
                correlations={"episode_id": frame.episode_id, "frame_id": frame.frame_id,
                    "track_id": payload.get("track_id"),
                    "detector_revision": body["detector_revision"]})
            # Lean evidence keeps every lifecycle transition and a bounded
            # movement sample, rather than enqueueing a screenshot for every
            # 24 px trace movement event. This preserves verifiable source
            # frames without letting animated/moving entities saturate the
            # 100-image episode evidence budget.
            retain_frame = (state != "moved" and semantic_role in {
                "player", "target", "resource", "threat", "interactable", "objective"})
            if state == "moved":
                row = state_by_type.get(str(payload.get("track_id", "")), {})
                previous_evidence = row.get("movement_evidence_at_s")
                displacement = payload.get("displacement_px")
                try:
                    retain_frame = (semantic_role in {
                        "player", "target", "resource", "threat", "interactable", "objective"} and
                        float(displacement) >= 60.0 and
                        (previous_evidence is None or
                         frame.captured_at_monotonic_s - float(previous_evidence) >= 1.0))
                except (TypeError, ValueError, OverflowError):
                    retain_frame = False
                if retain_frame:
                    row["movement_evidence_at_s"] = frame.captured_at_monotonic_s
            source_id = payload.get("source_frame_id", payload.get("last_seen_frame_id"))
            source_frame = (source_frames.get((str(frame.episode_id), str(source_id)))
                if source_id is not None else None)
            if callable(callback) and retain_frame:
                try:
                    callback(source_frame or frame,
                        f"entity_tracking_source:{state}:{semantic_role}")
                    if state == "missing":
                        # Keep both the last visible frame above and the
                        # current frame establishing absence.
                        callback(frame, f"entity_tracking_absence:missing:{semantic_role}")
                except Exception:
                    logger.exception("failed to enqueue entity evidence frame=%s state=%s",
                        frame.frame_id, state)

        for track in tracks:
            if getattr(track, "entity_type", None) != entity_type:
                continue
            track_id = str(getattr(track, "track_id", ""))
            if not track_id:
                continue
            current_ids.add(track_id)
            try:
                missed = int(track.missed_observations)
                captured = float(track.last_timestamp_s)
                confidence = float(track.confidence)
                centroid = [float(track.centroid[0]) * scale_x,
                    float(track.centroid[1]) * scale_y]
                bbox = [float(value) * (scale_x if i % 2 == 0 else scale_y)
                    for i, value in enumerate(track.bbox)]
                if (not math.isfinite(captured) or not math.isfinite(confidence) or
                        not all(math.isfinite(value) for value in centroid + bbox)):
                    continue
            except (AttributeError, TypeError, ValueError, IndexError, OverflowError):
                continue
            prior = state_by_type.get(track_id)
            if missed > 0 or frame.captured_at_monotonic_s - captured > .6:
                if prior is not None and prior.get("state") == "visible":
                    prior["state"] = "missing"
                    prior["missing_since_monotonic_s"] = frame.captured_at_monotonic_s
                    emit("missing", {"track_id": track_id,
                        "last_seen_frame_id": prior.get("source_frame_id"),
                        "last_seen_capture_timestamp_monotonic_s": prior.get("source_timestamp_s"),
                        "last_seen_centroid_viewport_px": prior.get("centroid"),
                        "missed_observations": missed,
                        "confidence": confidence})
                continue
            if captured > frame.captured_at_monotonic_s:
                continue
            previous_centroid = prior.get("event_centroid") if prior else None
            displacement = (math.dist(previous_centroid, centroid)
                if previous_centroid is not None else None)
            if prior is None:
                state = "appeared"
            elif prior.get("state") == "missing":
                state = "reacquired"
            elif displacement is not None and displacement >= 24.0:
                state = "moved"
            else:
                state = None
            if state is not None:
                emit(state, {"track_id": track_id,
                    "source_observation_id": getattr(track, "last_observation_id", None),
                    "source_frame_id": getattr(track, "last_frame_id", None),
                    "source_capture_timestamp_monotonic_s": captured,
                    "confidence": confidence,
                    "bbox_viewport_px": bbox,
                    "centroid_viewport_px": centroid,
                    "previous_centroid_viewport_px": previous_centroid,
                    "displacement_px": displacement})
                prior = state_by_type.setdefault(track_id, {})
                prior["event_centroid"] = list(centroid)
            row = state_by_type.setdefault(track_id, {})
            row.update({"state": "visible", "centroid": list(centroid),
                "source_frame_id": getattr(track, "last_frame_id", None),
                "source_timestamp_s": captured,
                "last_observed_at_s": frame.captured_at_monotonic_s,
                "confidence": confidence})
            row.setdefault("event_centroid", list(centroid))

        # A tracker can retire a track after its configured miss budget. Emit
        # the terminal loss once even though that ID is no longer returned.
        for track_id, prior in list(state_by_type.items()):
            if track_id in current_ids or prior.get("state") != "visible":
                continue
            prior["state"] = "missing"
            prior["missing_since_monotonic_s"] = frame.captured_at_monotonic_s
            emit("missing", {"track_id": track_id,
                "last_seen_frame_id": prior.get("source_frame_id"),
                "last_seen_capture_timestamp_monotonic_s": prior.get("source_timestamp_s"),
                "last_seen_centroid_viewport_px": prior.get("centroid"),
                "missed_observations": None, "confidence": prior.get("confidence")})
        if len(state_by_type) > 256:
            for track_id, row in sorted(state_by_type.items(),
                    key=lambda pair: float(pair[1].get("last_observed_at_s", 0.0)))[:64]:
                if row.get("state") != "visible":
                    state_by_type.pop(track_id, None)

    def _entity_detector_has_persistent_failure(self, entity_type: str) -> bool:
        health = getattr(self, "_entity_detector_health", {}).get(entity_type, {})
        # Once a detector has worked, later misses are treated as temporary
        # invisibility/off-screen movement. A replacement is permitted only
        # when completed fresh searches have never found the entity, or the
        # detector repeatedly raised runtime errors.
        never_succeeded = int(health.get("successful_searches", 0)) == 0
        first_empty = health.get("first_consecutive_empty_at_monotonic_s")
        last_completed = health.get("last_completed_at_monotonic_s")
        persistent_empty = (int(health.get("consecutive_empty_searches", 0)) >= 8 and
            first_empty is not None and last_completed is not None and
            float(last_completed) - float(first_empty) >= 3.0)
        return never_succeeded and (
            persistent_empty or
            int(health.get("runtime_errors", 0)) >= 3)

    @staticmethod
    def _entity_row_is_fresh(row: dict[str, Any], decision_time_s: float, *,
                             max_age_s: float = .6) -> bool:
        try:
            source_time = float(row.get("captured_at_monotonic_s",
                row.get("track_timestamp_s", row.get("timestamp_s"))))
            decision_time_s = float(decision_time_s)
        except (TypeError, ValueError):
            return False
        if not math.isfinite(source_time) or not math.isfinite(decision_time_s):
            return False
        age = decision_time_s - source_time
        return -0.001 <= age <= max_age_s

    def enable_visual_workers(self) -> tuple[VisualAlgorithmWorker, ...]:
        if self.explorer.assessor.worker is None or not self.explorer.assessor.worker.is_alive:
            self.explorer.assessor.enable_async_worker()
        workers = [self.explorer.assessor.worker]
        if self.capabilities.entity_tracking:
            if self.entity_worker is None or not self.entity_worker.is_alive:
                self.entity_worker = VisualAlgorithmWorker("entity_recognition",
                    self._process_visual_entity_frame, frequency_hz=20.0, input_capacity=3)
            self._entity_worker_enabled = True
            workers.append(self.entity_worker)
        else:
            self._entity_worker_enabled = False
        return tuple(workers)

    def _submit_visual_observation(self, observation: HarnessObservation) -> None:
        """Feed the current immutable frame to CPU perception workers."""
        frame = observation.visual_frame
        if frame is None:
            return
        workers = self.enable_visual_workers()
        episode_id = str(observation.episode_id or frame.episode_id)
        if self._visual_worker_episode_id != episode_id:
            for worker in workers:
                worker.reset_episode(episode_id)
            self._visual_worker_episode_id = episode_id
        # Attach source-time context before queueing; workers may process this
        # frame after the harness has advanced to another lifecycle state.
        source_frame = replace(frame,
            source_scene_id=observation.scene_id or self.scene_id,
            source_lifecycle_state=normalize_lifecycle_label(self.lifecycle_manager.state))
        for worker in workers:
            worker.publish(source_frame)

    def _spatial_semantic_player_claims(self, entities: list[dict[str, Any]],
            observation: HarnessObservation, *, scene_id: str | None) -> list[dict[str, Any]]:
        """Translate fresh detections from validated player templates into spatial evidence."""
        descriptions = {item.entity_type: item for item in
            getattr(self, "visual_entity_descriptions", ())
            if item.semantic_role in {"player", "avatar"} and
               item.recognition_method == "template"}
        frame = getattr(observation, "visual_frame", None)
        observation_time = (getattr(frame, "captured_at_monotonic_s", None) or
            getattr(observation, "captured_at_monotonic_s", None))
        if observation_time is None:
            return []
        claims = []
        for entity in entities:
            if (not isinstance(entity, dict) or
                    entity.get("entity_type") not in descriptions or
                    entity.get("semantic_role") not in {"player", "avatar"}):
                continue
            try:
                confidence = float(entity.get("confidence", 0.0))
                timestamp = float(entity.get("captured_at_monotonic_s"))
                age = float(observation_time) - timestamp
            except (TypeError, ValueError, OverflowError):
                continue
            source_observation = entity.get("source_observation_id") or entity.get("observation_id")
            if (not math.isfinite(confidence) or not .5 <= confidence <= 1.0 or
                    not math.isfinite(timestamp) or not 0 <= age <= .6 or
                    entity.get("episode_id") != observation.episode_id or
                    entity.get("scene_id") != scene_id or not source_observation):
                continue
            claims.append({
                "track_id": str(entity.get("track_id")),
                # A validated, source-grounded player template match is
                # independent semantic identity evidence. The spatial model
                # still combines it with motion evidence and refuses ambiguous
                # claims across IDs or scenes.
                "confidence": max(.7, min(.95, confidence)),
                "timestamp_s": timestamp,
                "episode_id": str(observation.episode_id),
                "scene_id": scene_id,
                "observation_id": str(source_observation),
                "provenance": "validated_visual_player_template",
            })
        return claims

    def _current_entity_evidence(self) -> list[dict[str, Any]]:
        worker = self.entity_worker
        episode_id = self._episode_id
        if worker is None or not episode_id or not worker.is_alive:
            return []
        lifecycle = normalize_lifecycle_label(self.lifecycle_manager.state)
        descriptions = {item.entity_type: item for item in getattr(self, "visual_entity_descriptions", ())}
        revisions = getattr(self, "_entity_detector_revisions", {})
        latest_observation_time = getattr(self, "_latest_observation_capture_time", None)
        # Read the worker's immutable per-frame publication, not its mutable
        # detector cache. The worker can process frames captured after the
        # decision observation while arbitration is running; such results are
        # rejected by the causal boundary and must not hide an earlier eligible
        # result for this decision.
        latest_result = getattr(worker, "latest", None)
        if not callable(latest_result):
            return []
        published = latest_result(episode_id=episode_id, max_age_s=.6,
            not_after_monotonic_s=latest_observation_time)
        if published is None or not isinstance(published.payload, list):
            return []
        rows = [dict(row) for row in published.payload if isinstance(row, dict)]
        now = time.monotonic()
        output = []
        viewport = getattr(self.explorer, "viewport", (0, 0))
        for row in rows:
            try:
                seen_at = float(row.get("captured_at_monotonic_s",
                    row.get("track_timestamp_s", row.get("timestamp_s"))))
                confidence = float(row.get("confidence"))
                missed_raw = row.get("missed_observations", 0)
                if isinstance(missed_raw, bool) or not isinstance(missed_raw, int):
                    continue
                missed = missed_raw
                center = row.get("centroid")
                if not isinstance(center, (tuple, list)) or len(center) != 2:
                    continue
                x, y = float(center[0]), float(center[1])
            except (TypeError, ValueError):
                continue
            description = descriptions.get(row.get("entity_type"))
            if (description is None or row.get("detector_revision") !=
                    revisions.get(str(row.get("entity_type")))):
                continue
            lifecycle_applicable = (description is not None and
                HybridHarness._entity_perception_lifecycle_applicable(description, lifecycle))
            role = str(row.get("semantic_role", "")).casefold()
            if (not math.isfinite(seen_at) or not math.isfinite(confidence) or
                    not 0.0 <= confidence <= 1.0 or missed < 0 or
                    not math.isfinite(x) or not math.isfinite(y) or len(viewport) != 2 or
                    not (0 <= x < viewport[0] and 0 <= y < viewport[1]) or
                    (role in {"player", "avatar"} and (confidence < .55 or missed != 0)) or
                    row.get("episode_id") != episode_id or row.get("scene_id") != self.scene_id or
                    (latest_observation_time is not None and
                     seen_at > latest_observation_time + .001) or
                    not self._entity_row_is_fresh(row, now) or
                    not lifecycle_applicable or
                    confidence < .5 or now-seen_at > .6):
                continue
            entity = {**row, "centroid": (x, y), "confidence": confidence,
                "missed_observations": missed, "freshness_s": max(0.0, now-seen_at),
                "observation_id": str(row.get("observation_id") or
                    f"frame:{row.get('episode_id')}:{row.get('frame_id')}")}
            velocity = row.get("velocity")
            try:
                parsed_velocity = tuple(float(value) for value in velocity)
                if len(parsed_velocity) != 2 or not all(math.isfinite(value) for value in parsed_velocity):
                    parsed_velocity = None
            except (TypeError, ValueError):
                parsed_velocity = None
            entity["velocity"] = parsed_velocity
            output.append(entity)
        return output

    @staticmethod
    def _entity_perception_lifecycle_applicable(description: VisualEntityDescription,
            lifecycle: str | None) -> bool:
        """Allow validated player signatures to resolve uncertainty in their scene.

        Entity signatures are also perception evidence. Requiring the lifecycle
        manager to already say ``active`` before recognizing its validated
        player template creates a deadlock: an uncertain state blocks the visual
        evidence that could confirm active gameplay. This exception is limited
        to player templates in ``uncertain``; action arbitration still enforces
        lifecycle ownership and terminal/menu states do not inherit the match.
        """
        allowed = tuple(getattr(description, "applicable_lifecycle_states", ()) or ())
        state = normalize_lifecycle_label(lifecycle)
        if not allowed or state in allowed:
            return True
        return (state == "uncertain" and
            description.semantic_role in {"player", "avatar"} and
            description.recognition_method == "template" and "active" in allowed)

    def _schedule_mechanics_experiment(self, observation: HarnessObservation,
                                       scene_id: str | None) -> None:
        if not self.capabilities.mechanics_experiments:
            return
        candidate_id = self.explorer._active_trial_candidate_id
        if not candidate_id:
            return
        context_key = self.explorer.context_for_candidate(candidate_id) or ""
        context = f"{scene_id or 'any'}|{context_key}"
        for hypothesis in self.mechanics_memory.prioritize(context=scene_id):
            if candidate_id not in hypothesis.action_sequence:
                continue
            baseline = {"indicators": {item.indicator_id: item.value
                for item in self.objective_reward_engine.last_measurements if item.valid},
                "entities": {item["entity_type"]: item["centroid"]
                    for item in self._current_entity_evidence()},
                "entity_types": [item["entity_type"] for item in self._current_entity_evidence()],
                "lifecycle_state": self.lifecycle_manager.state}
            experiment = self.mechanics_memory.start_experiment(hypothesis,
                candidate_id=candidate_id, observation_id=observation.observation_id or "",
                timestamp_s=observation.captured_at_monotonic_s or observation.t,
                baseline=baseline, context=context,
                trial_id=self.explorer._active_trial_id)
            if experiment:
                record = asdict(experiment)
                self.metrics["mechanics_hypotheses"].append({"state": "experiment_started", **record})
                writer = getattr(self, "trace_writer", None)
                if writer is not None:
                    writer.emit("learning.mechanics_experiment", {"state": "started", **record},
                        elapsed_s=observation.t, correlations={"observation_id": observation.observation_id,
                            "experiment_id": experiment.experiment_id})
            break

    def _update_mechanics_experiments(self, observation: HarnessObservation,
                                     visual_matches: list[dict[str, Any]] | None) -> None:
        if not self.capabilities.mechanics_experiments:
            return
        outcome = observation.action_outcome
        execution_by_id = {str(row.get("execution_id")): row for row in
            (outcome.execution_events if outcome else ()) if row.get("execution_id")}
        for experiment_id, experiment in list(self.mechanics_memory.pending.items()):
            input_rows = [row for row in (outcome.input_events if outcome else ())
                if row.get("candidate_id") == experiment.candidate_id and
                (experiment.trial_id is None or row.get("trial_id") == experiment.trial_id)]
            dispatch_ids = tuple(str(row.get("event_id") or
                f"{row.get('execution_id')}:{row.get('action_index')}") for row in input_rows)
            dispatched = bool(input_rows and any(
                execution_by_id.get(str(row.get("execution_id")), {}).get("state") in {"running", "completed"}
                for row in input_rows))
            indicators = {item.indicator_id: item.value for item in self.objective_reward_engine.last_measurements
                          if item.valid}
            matches = visual_matches or []
            entities = self._current_entity_evidence()
            rejected = any(row.get("kind") == "rejection" for row in matches)
            state = self.mechanics_memory.observe_experiment(experiment_id,
                actual_input=dispatched, dispatch_ids=dispatch_ids,
                observation_id=observation.observation_id or "",
                timestamp_s=observation.captured_at_monotonic_s or observation.t,
                indicators=indicators, entities=entities,
                lifecycle_state=self.lifecycle_manager.state, rejection_observed=rejected)
            if state not in {"awaiting_dispatch", "awaiting_evidence"}:
                self.metrics["mechanics_hypotheses"].append({"state": f"experiment_{state}",
                    "experiment_id": experiment_id, "hypothesis_id": experiment.hypothesis_id,
                    "observation_id": observation.observation_id,
                    "physical_dispatch_ids": list(experiment.physical_dispatch_ids)})

    def _commit_strategic_update(self, proposal: StrategicProposal) -> None:
        if proposal.request.episode_id != self._episode_id:
            self.metrics["strategic_updates_rejected"] += 1
            return
        update = proposal.staged_strategic_update
        if not update:
            return
        # A response can only activate capabilities enabled for this run.
        # Specialized diagnostics and optional model fields are filtered before
        # touching persistent strategy, reward or perception state.
        update = copy.deepcopy(update)
        if self.objective_reward_mode == "disabled":
            # Strategic objective understanding remains useful to CPU/VLM
            # coaching without enabling visual reward extraction.
            update.pop("progress_indicators", None)
        if not self.capabilities.entity_discovery:
            update.pop("visual_entity_descriptions", None)
        if not self.capabilities.mechanics_experiments:
            update.pop("mechanics_hypotheses", None)
            update.pop("initial_mechanics_hypotheses", None)
            update.pop("mechanic_updates", None)
        if not self.capabilities.reusable_behaviors:
            update.pop("reusable_behavior", None)
            update.pop("program_definition", None)
        if hasattr(proposal, "__dataclass_fields__"):
            proposal = replace(proposal, staged_strategic_update=update)
        else:
            # Lightweight proposal adapters used by offline replay/tests may be
            # mutable namespace objects rather than StrategicProposal records.
            proposal.staged_strategic_update = update
        request_type = getattr(proposal.request, "request_type", "minimal_coaching")
        scoped_fields = {
            "objective_understanding": {"objective_model", "progress_indicators",
                "mechanics_hypotheses", "visual_findings", "minimal_coaching",
                "initial_mechanics_hypotheses", "initial_approach"},
            "indicator_discovery": {"progress_indicators"},
            "entity_discovery": {"visual_entity_descriptions", "progress_indicators"},
            "mechanics_discovery": {"mechanics_hypotheses", "persistent_knowledge"},
            "rejection_investigation": {"visual_findings"},
            "lifecycle_recovery": {"visual_findings", "lifecycle_recovery_intent"},
            "strategy_reassessment": {"persistent_knowledge", "scene_state", "objective_model",
                "program_definition", "reusable_behavior", "invalidate_components",
                "invalidation_reasons", "minimal_coaching"},
        }
        if request_type in scoped_fields:
            scoped = {key: copy.deepcopy(value) for key, value in update.items()
                      if key in scoped_fields[request_type]}
            # Specialized response contracts often carry generic empty coach
            # fields. Strip them before committing to preserve the active plan.
            proposal = replace(proposal, staged_strategic_update=scoped)
            update = scoped
            if not update:
                self.metrics["strategic_updates_rejected"] += 1
                return
        previous_state = copy.deepcopy(self.strategic_state)
        strategy_choice = update.get("scene_state", {}).get("strategy")
        if isinstance(strategy_choice, dict):
            requested_mechanism = str(strategy_choice.get("execution_mechanism") or
                strategy_choice.get("execution_mode") or "cpu")
            if requested_mechanism in {"behavior", "controller"} and not self.capabilities.reusable_behaviors:
                requested_mechanism = "cpu"
            previous_mechanism = self._selected_execution_mechanism
            self._selected_execution_mechanism = requested_mechanism
            self.metrics.setdefault("execution_mechanism_selections", []).append({
                "requested": requested_mechanism,
                "previous": previous_mechanism,
                "changed": requested_mechanism != previous_mechanism,
                "objective_id": update.get("scene_state", {}).get("addressed_objective_id"),
                "scene_id": self.scene_id,
                "observation_id": proposal.request.observation_id})
            if requested_mechanism != previous_mechanism:
                self.metrics.setdefault("execution_mechanism_switches", 0)
                self.metrics["execution_mechanism_switches"] += 1
        if "reusable_behavior" in update and self.capabilities.reusable_behaviors:
            behavior = update["reusable_behavior"]
            self._active_reusable_behavior = copy.deepcopy(behavior) if isinstance(behavior, dict) else None
            if self._active_reusable_behavior is not None:
                self._active_reusable_behavior.setdefault("objective_id",
                    update.get("scene_state", {}).get("addressed_objective_id") or
                    (update.get("objective_model") or self.strategic_state.get(
                        "objective_model") or {}).get("current_id") or "primary")
            self._active_behavior_started_s = time.monotonic() if self._active_reusable_behavior else None
            self._active_behavior_progress = {"positive_rewards": 0.0,
                "negative_rewards": 0.0, "stagnant_windows": 0,
                "objective": (self._active_reusable_behavior or {}).get("objective"),
                "objective_id": (self._active_reusable_behavior or {}).get("objective_id")}
            self.explorer._behavior_state.clear()
            self.metrics.setdefault("reusable_behavior_events", []).append({
                "state": "activated" if self._active_reusable_behavior else "cleared",
                "behavior": copy.deepcopy(self._active_reusable_behavior),
                "source_observation_id": proposal.request.observation_id})
            writer = getattr(self, "trace_writer", None)
            if writer is not None:
                writer.emit("behavior.lifecycle", {
                    "state": "activated" if self._active_reusable_behavior else "cleared",
                    "behavior": copy.deepcopy(self._active_reusable_behavior),
                    "behavior_type": (self._active_reusable_behavior or {}).get("behavior_type"),
                    "objective_id": update.get("scene_state", {}).get("addressed_objective_id"),
                    "request_id": proposal.request.request_id,
                    "proposal_id": proposal.proposal_id,
                    "source_observation_id": proposal.request.observation_id,
                }, correlations={"request_id": proposal.request.request_id,
                    "proposal_id": proposal.proposal_id,
                    "observation_id": proposal.request.observation_id})
        for item in (update.get("mechanics_hypotheses", ())
                     if self.capabilities.mechanics_experiments else ()):
            if not isinstance(item, dict):
                continue
            hypothesis = MechanicsHypothesis(
                hypothesis_id=str(item["hypothesis_id"]),
                context=f"{proposal.request.source_scene_id or 'any'}|{item['applicable_context']}",
                action_sequence=(str(item["action_candidate_id"]),),
                expected_outcome=str(item["expected_outcome"]),
                objective_relevance=float(item["objective_relevance"]),
                expected_predicate=dict(item["expected_outcome_predicate"]))
            self.mechanics_memory.register(hypothesis)
            self.metrics["mechanics_hypotheses"].append({
                "hypothesis_id": hypothesis.hypothesis_id, "state": "registered",
                "context": hypothesis.context, "action_sequence": list(hypothesis.action_sequence),
                "expected_outcome": hypothesis.expected_outcome,
                "objective_relevance": hypothesis.objective_relevance,
                "source_observation_id": proposal.request.observation_id})
        if self.response_mode in V81_MINIMAL_MODES and isinstance(update.get("minimal_coaching"), dict):
            self._last_minimal_coaching = copy.deepcopy(update["minimal_coaching"])
            if self.response_mode == "v8.1f-coaching":
                self.tactical_memory.goal = str(update["minimal_coaching"].get("goal") or "") or None
        persistent = dict(self.strategic_state.get("persistent_knowledge", {}))
        incoming = dict(update.get("persistent_knowledge", {}))
        facts = dict(persistent.get("facts", {}))
        confidence = float(incoming.get("confidence", 0.0))
        provenance = str(incoming.get("provenance", "unspecified"))
        source_observation = proposal.request.observation_id
        for mechanic in incoming.get("mechanics", ()):
            if not isinstance(mechanic, str) or not mechanic.strip():
                continue
            key = mechanic.strip().casefold()
            old = facts.get(key)
            if not isinstance(old, dict) or confidence >= float(old.get("confidence", 0.0)):
                facts[key] = {"value": mechanic.strip(), "confidence": confidence,
                              "provenance": provenance,
                              "source_observation_id": source_observation}
        for item in incoming.get("mechanic_updates", ()):
            claim = item.get("claim") if isinstance(item, dict) else None
            if not isinstance(claim, str) or not claim.strip():
                continue
            item_confidence = float(item.get("confidence", confidence))
            key = claim.strip().casefold()
            old = facts.get(key)
            if not isinstance(old, dict) or item_confidence >= float(old.get("confidence", 0.0)):
                facts[key] = {"value": claim.strip(), "confidence": item_confidence,
                    "provenance": str(item.get("provenance", provenance)),
                    "source_observation_id": source_observation}
        persistent["facts"] = facts
        persistent["mechanics"] = [item["value"] for item in facts.values()]
        previous_confidence = float(persistent.get("confidence", 0.0))
        if confidence >= previous_confidence:
            persistent["confidence"] = confidence
            persistent["provenance"] = provenance
            persistent["updated_from_observation"] = source_observation
        scene_state = dict(self.strategic_state.get("scene_state", {}))
        scene_state.update(dict(update.get("scene_state", {})))
        previous_objective = self.strategic_state.get("scene_state", {}).get("objective")
        if previous_objective:
            self.metrics["strategic_objective_updates"] += 1
            if previous_objective == scene_state.get("objective"):
                self.metrics["same_objective_continuations"] += 1
        prior_model = self.strategic_state.get("objective_model")
        late_entry_objective_completed_id: str | None = None
        next_model = prior_model
        if update.get("objective_model") is not None:
            next_model = merge_objectives(prior_model, update["objective_model"])
            requested_id = scene_state.get("addressed_objective_id")
            if (requested_id and requested_id not in self._completed_objective_ids and
                    requested_id in {item["id"] for item in next_model["intermediate"]}):
                next_model = select_current_objective(next_model, requested_id)
            current_id = str(next_model.get("current_id") or "")
            if current_id in self._completed_objective_ids:
                replacement_id = next_intermediate_objective(next_model, current_id,
                    unavailable_ids=self._completed_objective_ids)
                next_model = (select_current_objective(next_model, replacement_id)
                    if replacement_id else {**next_model, "current_id": ""})
            if next_model != prior_model:
                if prior_model is None:
                    self._objective_init_attempts = 0
                    self._objective_init_last_request_s = 0.0
                self._reset_indicator_discovery_budget("objective_model_changed")
                change = {"proposal_id": proposal.proposal_id, "observation_id": source_observation,
                          "previous": prior_model, "current": next_model,
                          "reason": next_model["refinement_reason"]}
                self.metrics.setdefault("objective_changes", []).append(change)
                writer = getattr(self, "trace_writer", None)
                if writer is not None:
                    writer.emit("strategy.objectives", change, correlations={"proposal_id": proposal.proposal_id,
                        "observation_id": source_observation}, critical=True)
        if next_model is not None:
            scene_state["objective"] = next_model["primary"]["text"]
            selected = next((item for item in next_model["intermediate"]
                             if item["id"] == next_model["current_id"]), None)
            scene_state["sub_objective"] = (selected["claim"]["text"] if selected else
                                             next_model["primary"]["text"])
            scene_state["addressed_objective_id"] = next_model["current_id"] or "primary"
        # Merge component state. Absence means preserve; only an explicit
        # validated replacement or invalidation can change an existing domain.
        self.strategic_state = {**self.strategic_state,
            "persistent_knowledge": persistent, "scene_state": scene_state}
        invalidations = update.get("invalidate_components", ())
        invalidation_changes = []
        if isinstance(invalidations, (list, tuple)):
            allowed_invalidations = {"objective_model", "active_strategy", "tactical_guidance",
                "progress_indicators", "initial_approach", "initial_mechanics_hypotheses"}
            reasons = update.get("invalidation_reasons", {})
            for component in invalidations:
                if component not in allowed_invalidations or component not in self.strategic_state:
                    continue
                previous = self.strategic_state.pop(component)
                reason = (reasons.get(component) if isinstance(reasons, dict) else None) or "explicit validated invalidation"
                invalidation_changes.append({"component": component, "previous": previous,
                    "current": None, "reason": str(reason),
                    "source_request_type": request_type,
                    "source_observation_id": source_observation,
                    "request_id": proposal.request.request_id})
                if component == "objective_model":
                    self.strategic_state.pop("objective_model_status", None)
                    # Do not leave derived objective text masquerading as a
                    # validated model after explicit invalidation.
                    for key in ("objective", "sub_objective", "addressed_objective_id"):
                        scene_state.pop(key, None)
                elif component == "progress_indicators":
                    self.objective_reward_engine.indicators.clear()
                    self.objective_reward_engine.extraction_health.clear()
                    self.objective_reward_engine._confirmed_measurements.clear()
                    self._reset_indicator_discovery_budget("explicit_indicator_invalidation")
        if next_model is not None and not (
                isinstance(invalidations, (list, tuple)) and
                "objective_model" in invalidations and update.get("objective_model") is None):
            self.strategic_state["objective_model"] = next_model
            latest_observation = getattr(self, "_latest_observation", None)
            if (prior_model is None and self.lifecycle_manager.state == "active" and
                    latest_observation is not None and
                    latest_observation.episode_id == self._episode_id):
                # The initial objective response can arrive after gameplay has
                # already started. Apply the same lifecycle-only completion
                # that would have happened had the model existed at transition
                # time, using the latest real observation for trace provenance.
                completed_before = set(self._completed_objective_ids)
                self._advance_lifecycle_entry_objective(latest_observation,
                    previous_state="unknown", current_state="active",
                    transition="objective_initialized_after_active_transition",
                    evidence=("objective model committed while active gameplay was confirmed",))
                late_entry_objective_completed_id = next(iter(
                    self._completed_objective_ids - completed_before), None)
                next_model = self.strategic_state.get("objective_model") or next_model
                scene_state = self.strategic_state.get("scene_state", scene_state)
            if "reusable_behavior" in update and self._active_reusable_behavior is not None:
                selected_objective = next((item for item in next_model.get("intermediate", ())
                    if item.get("id") == next_model.get("current_id")), None)
                self._active_reusable_behavior["objective_id"] = (
                    next_model.get("current_id") or "primary")
                if selected_objective is not None:
                    self._active_reusable_behavior["objective"] = selected_objective["claim"]["text"]
                self._active_behavior_progress["objective_id"] = (
                    next_model.get("current_id") or "primary")
                self._active_behavior_progress["objective"] = (
                    self._active_reusable_behavior.get("objective"))
            if self._objective_discovery_phase_started_s is not None:
                self._objective_discovery_phase_started_s = None
                self._discrete_objective_next_action_s = None
                self._discrete_objective_pending_observation_id = None
        if update.get("initial_approach"):
            self.strategic_state["initial_approach"] = {
                "text": str(update["initial_approach"])[:240],
                "source_request_id": proposal.request.request_id,
                "source_observation_id": source_observation,
                "status": "provisional"}
            if not self.strategic_state.get("active_strategy"):
                self.strategic_state["active_strategy"] = {
                    "approach": str(update["initial_approach"])[:240],
                    "objective_id": (next_model or {}).get("current_id") or "primary",
                    "status": "provisional",
                    "source_request_id": proposal.request.request_id,
                    "source_observation_id": source_observation,
                    "scene_id": proposal.request.source_scene_id or self.scene_id,
                    "updated_at_monotonic_s": time.monotonic()}
        if update.get("initial_mechanics_hypotheses") and self.capabilities.mechanics_experiments:
            self.strategic_state["initial_mechanics_hypotheses"] = [{
                "claim": str(item)[:160], "status": "unconfirmed",
                "source_request_id": proposal.request.request_id,
                "source_observation_id": source_observation}
                for item in update["initial_mechanics_hypotheses"] if isinstance(item, str)]
        if next_model is not None and prior_model is None:
            init_metrics = self.metrics.setdefault("objective_initialization", {})
            committed_at = time.monotonic()
            init_metrics["objective_committed_at_monotonic_s"] = committed_at
            scheduled_at = init_metrics.get("objective_request_scheduled_at_monotonic_s")
            first_seen = init_metrics.get("first_observation_at_monotonic_s")
            init_metrics["objective_commit_latency_s"] = (
                max(0.0, committed_at - float(scheduled_at))
                if scheduled_at is not None else None)
            init_metrics["objective_from_first_observation_s"] = (
                max(0.0, committed_at - float(first_seen))
                if first_seen is not None else None)
            validation_event = next((item for item in reversed(
                self.metrics.get("objective_validation_events", ()))
                if item.get("request_id") == proposal.request.request_id), None)
            route_event = next((item for item in reversed(
                self.metrics.get("capability_request_routes", ()))
                if item.get("request_id") == proposal.request.request_id), None)
            response_event = next((item for item in reversed(
                self.metrics.get("model_response_events", ()))
                if item.get("request_id") == proposal.request.request_id), None)
            validation_completed = (validation_event.get(
                "validation_completed_at_monotonic_s") if validation_event else None)
            stage_timings = {
                "scheduling_s": (max(0.0, float(scheduled_at) - float(first_seen))
                    if scheduled_at is not None and first_seen is not None else None),
                "eligible_wait_s": (route_event.get("eligible_wait_s")
                    if route_event else None),
                "request_preparation_s": (route_event.get("request_preparation_s")
                    if route_event else None),
                "inference_s": (response_event.get("latency_s")
                    if response_event else None),
                "validation_s": (validation_event.get("validation_latency_s")
                    if validation_event else None),
                "commit_s": (max(0.0, committed_at - float(validation_completed))
                    if validation_completed is not None else None),
            }
            init_metrics["stage_timings_s"] = stage_timings
            writer = getattr(self, "trace_writer", None)
            if writer is not None:
                writer.emit("objective.initialized", {
                    "primary_objective": next_model["primary"]["text"],
                    "current_objective_id": next_model.get("current_id"),
                    "request_id": proposal.request.request_id,
                    "observation_id": source_observation,
                    "latency_s": init_metrics["objective_from_first_observation_s"],
                    "stage_timings_s": stage_timings,
                }, correlations={"request_id": proposal.request.request_id,
                    "observation_id": source_observation}, critical=True)
        scene_update = update.get("scene_state", {})
        if (isinstance(scene_update, dict) and isinstance(scene_update.get("strategy"), dict)
                and "active_strategy" not in invalidations):
            active_strategy = copy.deepcopy(scene_update["strategy"])
            active_strategy.setdefault("source_request_id", proposal.request.request_id)
            active_strategy.setdefault("source_observation_id", source_observation)
            active_strategy.setdefault("scene_id", proposal.request.source_scene_id or self.scene_id)
            active_strategy.setdefault("updated_at_monotonic_s", time.monotonic())
            self.strategic_state["active_strategy"] = active_strategy
        proposal_guidance = getattr(proposal, "guidance", None)
        if request_type in {"minimal_coaching", "objective_understanding"} and proposal_guidance is not None:
            late_entry_objective = bool(late_entry_objective_completed_id)
            current_objective_text = str(scene_state.get("sub_objective") or
                scene_state.get("objective") or proposal_guidance.immediate_objective)
            self.strategic_state["tactical_guidance"] = {
                "immediate_objective": (current_objective_text if late_entry_objective else
                    proposal_guidance.immediate_objective),
                "preferred_actions": ([] if late_entry_objective else
                    list(proposal_guidance.preferred_actions)),
                "ineffective_actions": ([] if late_entry_objective else
                    list(proposal_guidance.ineffective_actions)),
                "scene_id": proposal.request.source_scene_id,
                "objective_id": str((next_model or {}).get("current_id") or "primary"),
                "source_observation_id": source_observation,
                "request_id": proposal.request.request_id,
                "source_observation_monotonic_s": proposal.request.observation_monotonic_s,
                "accepted_at_monotonic_s": time.monotonic(),
            }
            init_metrics = self.metrics.setdefault("objective_initialization", {})
            if init_metrics.get("first_guidance_committed_at_monotonic_s") is None:
                init_metrics["first_guidance_committed_at_monotonic_s"] = time.monotonic()
            self._last_successful_strategic_intervention_s = time.monotonic()
        elif request_type == "strategy_reassessment" and isinstance(scene_update.get("strategy"), dict):
            self._last_successful_strategic_intervention_s = time.monotonic()
        if request_type == "objective_understanding" and update.get("objective_model") is not None:
            self._objective_refresh_pending = False
            self.strategic_state["objective_model_status"] = {
                "status": "validated", "source_request_id": proposal.request.request_id,
                "source_observation_id": source_observation,
                "validated_at_monotonic_s": time.monotonic()}
        if update.get("progress_indicators") and self.objective_reward_mode != "disabled":
            parsed = []
            registration_errors = []
            for index, row in enumerate(update["progress_indicators"]):
                try:
                    parsed.append(ProgressIndicator(**row))
                except (TypeError, ValueError) as exc:
                    registration_errors.append({"indicator_index": index,
                        "reason": str(exc)[:200]})
                    continue
            accepted = self.objective_reward_engine.register(parsed)
            for ident in accepted:
                self._indicator_discovery_request_by_id[ident] = proposal.request.request_id
            self.metrics.setdefault("progress_indicators_registered", 0)
            self.metrics["progress_indicators_registered"] = len(self.objective_reward_engine.indicators)
            self.strategic_state["progress_indicators"] = [
                asdict(item) for item in self.objective_reward_engine.indicators.values()]
            registration = {"request_id": proposal.request.request_id,
                "proposal_id": proposal.proposal_id,
                "proposed_count": len(update["progress_indicators"]),
                "validated_count": len(parsed), "registered_count": len(accepted),
                "rejected_count": max(0, len(update["progress_indicators"]) - len(accepted)),
                "indicator_ids": list(accepted),
                "source_observation_id": source_observation,
                "validation_errors": registration_errors,
                "reason": None if accepted else (
                    registration_errors[0]["reason"] if registration_errors else
                    "definitions_duplicate_or_registry_capacity_reached")}
            self.metrics.setdefault("indicator_registration_events", []).append(registration)
            writer = getattr(self, "trace_writer", None)
            if writer is not None:
                writer.emit("reward.indicators_discovered", {
                    "indicator_ids": accepted,
                    "indicators": [asdict(self.objective_reward_engine.indicators[key])
                                   for key in accepted],
                    "request_id": proposal.request.request_id,
                    "source_observation_id": source_observation,
                    "registration": registration,
                }, correlations={"proposal_id": proposal.proposal_id,
                    "request_id": proposal.request.request_id,
                    "observation_id": source_observation}, critical=True)
            if not accepted:
                self.metrics.setdefault("indicator_validation_errors", []).append({
                    "request_id": proposal.request.request_id,
                    "reason": registration["reason"]})
                if writer is not None:
                    writer.emit("capability.validation_failed", {
                        "capability": "objective_indicator_registration",
                        **registration}, correlations={"request_id": proposal.request.request_id,
                            "observation_id": source_observation})
        if update.get("visual_entity_descriptions") and self.capabilities.entity_discovery:
            parsed_entities = []
            for item in update["visual_entity_descriptions"]:
                try:
                    parsed_entities.append(VisualEntityDescription(**item))
                except (TypeError, ValueError):
                    continue
            if parsed_entities:
                source_capture_s = getattr(proposal.request,
                    "source_capture_timestamp_monotonic_s", None)
                source_uncertain = bool(getattr(proposal.request,
                    "source_capture_timestamp_uncertain", False))
                # Entity appearance can remain useful after slow inference, but
                # the source screenshot's normalized location may no longer be
                # current. Retain its visual template while broadening the
                # first search to the full current frame.
                parsed_entities, source_age_s, stale_source = _broaden_stale_entity_search_regions(
                    parsed_entities, source_capture_timestamp_s=source_capture_s,
                    registered_at_monotonic_s=proposal.created_at_monotonic_s,
                    timestamp_uncertain=source_uncertain)
                self.configure_visual_entities(parsed_entities, merge=True)
                registered_at = time.monotonic()
                discovery_timing = {
                    "registered_at_monotonic_s": registered_at,
                    "response_to_registration_s": max(0.0,
                        registered_at - proposal.created_at_monotonic_s),
                    "source_observation_id": source_observation,
                    "source_frame_id": getattr(proposal.request, "source_frame_id", None),
                    "source_capture_timestamp_monotonic_s": source_capture_s,
                    "source_capture_timestamp_uncertain": source_uncertain,
                    "source_frame_age_at_response_s": source_age_s,
                    "stale_source_search_region_broadened": stale_source,
                    "request_id": proposal.request.request_id,
                }
                self.metrics.setdefault("entity_discovery_registration_events", []).append({
                    **discovery_timing,
                    "entity_types": [item.entity_type for item in parsed_entities],
                })
                writer = getattr(self, "trace_writer", None)
                if writer is not None:
                    writer.emit("visual.entities_discovered", {
                        "entity_types": [item.entity_type for item in parsed_entities],
                        **discovery_timing,
                    "detectors": [{
                        "entity_type": item.entity_type,
                        "semantic_role": item.semantic_role,
                        "recognition_method": item.recognition_method,
                        "search_region": item.region,
                        "template_region": item.template_region,
                        "template_threshold": item.template_threshold,
                        "shape": item.shape,
                        "min_area": item.min_area,
                        "max_area": item.max_area,
                        "applicable_scenes": list(item.applicable_scenes),
                        "applicable_lifecycle_states": list(item.applicable_lifecycle_states),
                        "source_observation_id": item.source_observation_id,
                    } for item in parsed_entities],
                        "source_observation_id": source_observation},
                        correlations={"proposal_id": proposal.proposal_id,
                                      "observation_id": source_observation}, critical=True)
        self._strategic_state_owner_proposal_id = proposal.proposal_id
        self._learn_visual_findings(proposal)
        self.metrics["strategic_updates_accepted"] += 1
        self._committed_update_ids.add(proposal.proposal_id)
        for item in incoming.get("mechanic_updates", ()):
            self.strategic_event_detector.emit(
                "mechanic_candidate", observation_id=source_observation,
                scene_id=proposal.request.source_scene_id or self.scene_id,
                evidence=(str(item.get("claim", "mechanic update")),))
            if self.response_mode == "v8.1f-coaching":
                evidence_effects = tuple(effect.observation_id for effect in
                    list(self.temporal_memory._effects)[-5:]
                    if effect.actual_input and effect.assessment in {"changed", "stagnant"})
                self.tactical_memory.add_mechanic(
                    str(item.get("claim", "")), observation_id=source_observation,
                    evidence_ids=evidence_effects,
                    confidence=float(item.get("confidence", confidence)),
                    recency=time.monotonic(),
                    scene_id=proposal.request.source_scene_id or self.scene_id,
                    context_key=(self.explorer._context_key(self.explorer.assessor.last_features)
                                 if self.explorer.assessor.last_features is not None else None))
                self.metrics["tactical_memory_mechanic_updates"] += 1
        incoming_scene_state = update.get("scene_state", {})
        strategy = (incoming_scene_state.get("strategy")
                    if isinstance(incoming_scene_state, dict) else None)
        if self.response_mode in V7_RESPONSE_MODES and isinstance(strategy, dict):
            lifecycle_start = len(self.metrics["strategy_lifecycles"])
            old = self._active_strategy_trial
            decision = str(strategy.get("decision", "continue"))
            objective_id = scene_state.get("addressed_objective_id")
            if old is not None and decision == "continue" and old.objective_id == objective_id:
                old.objective = str(scene_state.get("sub_objective", old.objective))
                old.expected_outcomes = tuple(strategy.get("expected_outcomes", old.expected_outcomes))
                old.reassessment_conditions = tuple(strategy.get("reassessment_conditions", old.reassessment_conditions))
                mechanism = str(strategy.get("execution_mechanism") or strategy.get("execution_mode") or "cpu")
                if mechanism not in old.execution_mechanisms:
                    old.execution_mechanisms.append(mechanism)
                old.last_reassessment_at_s = time.monotonic()
                self.metrics["strategy_lifecycles"].append({
                    "strategy_id": old.strategy_id, "version": old.version,
                    "status": "continued", "objective": old.objective,
                    "objective_id": objective_id,
                    "source_observation_id": proposal.request.observation_id})
            else:
                if old is not None:
                    old.status = "superseded"
                    history_row = {"objective_id": old.objective_id or "primary",
                        "approach": old.approach or old.decision,
                        "mechanism": (old.execution_mechanisms[-1] if old.execution_mechanisms else "cpu"),
                        "status": "superseded", "scene_id": self.scene_id,
                        "progress": old.progress_value, "monotonic_s": time.monotonic()}
                    self._strategy_history.append(history_row)
                    self.metrics["strategy_history"].append(history_row)
                    del self._strategy_history[:-32]
                    del self.metrics["strategy_history"][:-32]
                    self.metrics["strategy_lifecycles"].append({
                        "strategy_id": old.strategy_id, "version": old.version,
                        "status": "superseded",
                        "reason": "active objective changed" if old.objective_id != objective_id else decision,
                        "lifetime_s": max(0.0, time.monotonic() - old.started_at_monotonic_s)})
                self._strategy_version += 1
                self._active_strategy_trial = StrategyTrial(
                    strategy_id=uuid.uuid4().hex, version=self._strategy_version,
                    objective=str(scene_state.get("sub_objective", scene_state.get("objective", ""))),
                    decision=decision,
                    expected_outcomes=tuple(strategy.get("expected_outcomes", ())),
                    reassessment_conditions=tuple(strategy.get("reassessment_conditions", ())),
                    started_at_monotonic_s=time.monotonic(),
                    source_observation_id=proposal.request.observation_id,
                    objective_id=objective_id,
                    approach=str(strategy.get("approach") or decision),
                    applicability=dict(strategy.get("applicability") or {"scene_id": self.scene_id}),
                    execution_mechanisms=[str(strategy.get("execution_mechanism") or
                        strategy.get("execution_mode") or "cpu")])
                self.metrics["strategy_lifecycles"].append({
                    "strategy_id": self._active_strategy_trial.strategy_id,
                    "version": self._active_strategy_trial.version, "status": "active",
                    "decision": decision, "objective": self._active_strategy_trial.objective,
                    "objective_id": objective_id,
                    "source_observation_id": proposal.request.observation_id,
                    "expected_outcomes": list(self._active_strategy_trial.expected_outcomes)})
            writer = getattr(self, "trace_writer", None)
            if writer is not None:
                for lifecycle in self.metrics["strategy_lifecycles"][lifecycle_start:]:
                    writer.emit("strategy.lifecycle", lifecycle,
                        correlations={"request_id": proposal.request.request_id,
                                      "proposal_id": proposal.proposal_id,
                                      "strategy_id": lifecycle.get("strategy_id")}, critical=True)
        changed_components = []
        for component in ("objective_model", "objective_model_status", "scene_state",
                          "active_strategy", "tactical_guidance",
                          "progress_indicators", "initial_approach",
                          "initial_mechanics_hypotheses", "persistent_knowledge"):
            before = previous_state.get(component)
            after = self.strategic_state.get(component)
            if before != after:
                changed_components.append({"component": component,
                    "previous": before, "current": after,
                    "reason": "validated response component",
                    "source_request_type": request_type,
                    "source_observation_id": source_observation,
                    "request_id": proposal.request.request_id})
        changed_components.extend(invalidation_changes)
        self.metrics.setdefault("strategic_state_modifications", []).extend(changed_components)
        del self.metrics["strategic_state_modifications"][:-128]
        writer = getattr(self, "trace_writer", None)
        if writer is not None:
            for change in changed_components:
                writer.emit("strategy.state_modified", change,
                    correlations={"request_id": proposal.request.request_id,
                        "observation_id": source_observation}, critical=True)

    def _applicability_matches(self, proposal: StrategicProposal,
                               observation: HarnessObservation, *,
                               during_execution: bool = False) -> bool:
        return not self._applicability_failures(
            proposal, observation, during_execution=during_execution)

    def _applicability_failures(self, proposal: StrategicProposal,
                                observation: HarnessObservation, *,
                                during_execution: bool = False,
                                phase: str = "activation",
                                actions: list[dict[str, Any]] | None = None) -> list[str]:
        conditions = proposal.applicability_conditions
        if not conditions:
            return []
        if "activation" in conditions or "ongoing" in conditions:
            conditions = conditions.get(phase, {})
            if not conditions:
                return []
        failures: list[str] = []
        program = getattr(proposal, "action_program", None)
        coordinate_program = bool(program is not None and program.coordinate_sensitive)
        if (conditions.get("scene_id") and conditions["scene_id"] != self.scene_id and
                not (during_execution and coordinate_program)):
            failures.append("scene_id")
        expected_distance = conditions.get("screenshot_similarity_max_distance")
        if (expected_distance is not None and not during_execution and phase != "ongoing" and
                not (self.response_mode in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES} and coordinate_program)):
            current = self.explorer.assessor.last_features
            if current is None or not proposal.context_fingerprint:
                failures.append("screenshot_similarity_unavailable")
            elif self.temporal_memory.hash_distance(
                    proposal.context_fingerprint, current.perceptual_hash) > expected_distance:
                failures.append("screenshot_similarity")
        # During a running V7.1 macro, this broad liveness check must not
        # compare every future target against pixels changed by prior commands.
        # The executor supplies the single pending coordinate command at the
        # immediate pre-dispatch validation point.
        if (coordinate_program and not (during_execution and actions is None) and
                (self.response_mode == "v6-structured" or expected_distance is not None)):
            region_distance = self._coordinate_region_distance(proposal, observation, actions=actions)
            threshold = (COORDINATE_REGION_MAX_DISTANCE
                         if self.response_mode in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES} else expected_distance)
            if threshold is None or region_distance is None:
                failures.append("coordinate_region_evidence_unavailable")
            elif region_distance > threshold:
                failures.append("coordinate_region_changed")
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
        if phase == "activation" and not during_execution and required_held is not None and held != tuple(sorted(required_held)):
            failures.append("held_keys")
        remaining = observation.remaining_s
        if remaining is not None:
            low, high = conditions.get("remaining_time_min_s"), conditions.get("remaining_time_max_s")
            if low is not None and remaining < low:
                failures.append("remaining_time_min_s")
            if high is not None and remaining > high:
                failures.append("remaining_time_max_s")
        return failures

    @staticmethod
    def _coordinate_region_distance(proposal: StrategicProposal,
                                   observation: HarnessObservation, *,
                                   actions: list[dict[str, Any]] | None = None) -> float | None:
        """Compare pixels around every macro target against its source screenshot."""
        source_name = proposal.request.source_screenshot_path
        current_path = observation.screenshot_archive_path or observation.screenshot_path
        if not source_name or current_path is None:
            return None
        try:
            from PIL import Image, ImageChops, ImageStat
            source = Image.open(source_name).convert("RGB")
            current = Image.open(current_path).convert("RGB")
            if source.size != current.size:
                return None
            points: list[tuple[float, float]] = []
            target_actions = (actions if actions is not None else
                              proposal.action_program.actions if proposal.action_program else ())
            for action in target_actions:
                if all(key in action for key in ("x", "y")):
                    points.append((float(action["x"]), float(action["y"])))
                for xkey, ykey in (("x1", "y1"), ("x2", "y2")):
                    if xkey in action and ykey in action:
                        points.append((float(action[xkey]), float(action[ykey])))
            if not points:
                return None
            distances = []
            target_center_distances = []
            width, height = source.size
            for x, y in points:
                left, top = max(0, int(x) - 24), max(0, int(y) - 24)
                right, bottom = min(width, int(x) + 25), min(height, int(y) + 25)
                if right <= left or bottom <= top:
                    return None
                delta = ImageChops.difference(source.crop((left, top, right, bottom)),
                                              current.crop((left, top, right, bottom)))
                distances.append(sum(ImageStat.Stat(delta).mean) / (3 * 255.0))
                # The regional mean can dilute a small sprite or cursor-sized UI
                # target. Compare the 3x3 patch centered on the intended point too.
                center_left = max(left, min(right - 3, int(x) - 1))
                center_top = max(top, min(bottom - 3, int(y) - 1))
                target_delta = delta.crop((center_left - left, center_top - top,
                                           center_left - left + 3, center_top - top + 3))
                target_center_distances.append(
                    sum(ImageStat.Stat(target_delta).mean) / (3 * 255.0))
            return max(*distances, *target_center_distances)
        except (OSError, ValueError, TypeError):
            return None

    def _schedule(self, observation: HarnessObservation) -> None:
        context_started = time.monotonic()
        if not self.capabilities.slow_llm:
            self.metrics.setdefault("strategic_requests_suppressed", 0)
            self.metrics["strategic_requests_suppressed"] += 1
            self._last_capability_route_reason = "slow_llm_disabled_by_experiment_profile"
            return
        if not observation.episode_id or not observation.observation_id or not observation.screenshot_path:
            self.metrics["inference_errors"].append("observation lacks episode, id, or screenshot provenance")
            return
        source_time = observation.captured_at_monotonic_s or time.monotonic()
        if self.temporal_memory_enabled:
            self.temporal_memory.mark_strategically_relevant(
            observation.observation_id or f"step:{observation.step_index}"
            )
        candidates = self.explorer.action_candidates()
        if self.response_mode in V81_MINIMAL_MODES:
            request_type = self._select_v81c_request_type(observation)
            self._emit_indicator_discovery_eligibility(observation, request_type)
            self._schedule_minimal(observation, candidates, request_type)
            return
        if self.response_mode in {"v6-structured", "compact-structured", *V7_RESPONSE_MODES}:
            # Constrain local SGLang JSON-schema decoding to the actual candidate
            # vocabulary for this game and observation.
            schema_started = time.monotonic()
            candidate_ids = {str(candidate["id"]) for candidate in candidates}
            contract_version = (V7_RESPONSE_SCHEMA_VERSION if self.response_mode == "v7-coaching" else
                                COMPACT_RESPONSE_SCHEMA_VERSION if self.response_mode == "compact-structured" else
                                "gca-v6")
            cache_before = _cached_structured_schema.cache_info()
            macro_constraints = (self._macro_runtime_constraints()
                                 if self.response_mode in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES} else None)
            if self.response_mode in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES}:
                contract_version = (V81_RESPONSE_SCHEMA_VERSION if self.response_mode == "v8.1-coaching" else
                                    V80_RESPONSE_SCHEMA_VERSION if self.response_mode == "v8.0-coaching" else
                                    V71_RESPONSE_SCHEMA_VERSION)
            schema = structured_response_schema(contract_version, candidate_ids,
                                                macro_constraints=macro_constraints)
            cache_after = _cached_structured_schema.cache_info()
            self.metrics["schema_preparation_s"].append(time.monotonic() - schema_started)
            self.metrics["schema_cache_hits"] += cache_after.hits - cache_before.hits
            self.metrics["schema_cache_misses"] += cache_after.misses - cache_before.misses
            dynamic_contract = replace(self.vlm.action_contract, structured_schema=schema)
            self.vlm.action_contract = dynamic_contract
            # VLMHarness builds its persistent client at episode reset; update that
            # client's request contract too so the backend receives this schema.
            if self.vlm._client is not None:
                self.vlm._client.config.action_contract = dynamic_contract
        facts = list(observation.game_knowledge.facts if observation.game_knowledge else ())
        facts.append(KnowledgeFact("cpu_action_candidates", json.dumps(candidates), 1.0,
                                   observation.observation_id))
        spatial_result = getattr(self, "_spatial_latest_result", None)
        if (self.capabilities.spatial_world_model and spatial_result is not None and
                spatial_result.snapshot.episode_id == observation.episode_id and
                spatial_result.snapshot.scene_id == self.scene_id and
                -.001 <= (observation.captured_at_monotonic_s or observation.t) -
                    spatial_result.snapshot.timestamp_s <= .6):
            spatial_context = dict(spatial_result.context)
            spatial_context["physical_inputs_between_observations"] = self._spatial_input_history[-12:]
            facts.append(KnowledgeFact("spatial_world_model",
                json.dumps(spatial_context, ensure_ascii=False, default=str), .8,
                observation.observation_id))
        confirmed_mechanics = [{"hypothesis_id": item.hypothesis_id,
            "expected_outcome": item.expected_outcome, "context": item.context,
            "action_sequence": list(item.action_sequence), "confidence": item.confidence,
            "confirmations": item.confirmations, "contradictions": item.contradictions}
            for item in self.mechanics_memory.hypotheses.values()
            if item.confidence >= .7 and item.confirmations > item.contradictions]
        if confirmed_mechanics:
            facts.append(KnowledgeFact("confirmed_mechanics",
                json.dumps(confirmed_mechanics, ensure_ascii=False), 1.0,
                observation.observation_id))
        if self.learned_rejections:
            facts.append(KnowledgeFact("confirmed_action_rejection_history",
                json.dumps(self.learned_rejections[-8:], ensure_ascii=False), 1.0,
                observation.observation_id))
        if self._ambiguous_rejections:
            facts.append(KnowledgeFact("unattributed_visual_rejections",
                json.dumps(self._ambiguous_rejections), 0.5, observation.observation_id))
        lifecycle_state = self.lifecycle_manager.state
        if self.lifecycle_enabled:
            facts.append(KnowledgeFact("visual_lifecycle_state", json.dumps({
                "state": lifecycle_state, "last_text": self.lifecycle_manager._text[:300],
                "attempts": self.lifecycle_manager._attempts,
            }), 1.0, observation.observation_id))
        latency_values = sorted(float(value) for value in self.metrics["inference_latency_s"]
                                if isinstance(value, (int, float)))
        known_latency = None
        if latency_values:
            known_latency = {
                "mean_s": sum(latency_values) / len(latency_values),
                "p95_s": latency_values[min(len(latency_values) - 1,
                                            int(0.95 * (len(latency_values) - 1)))],
                "max_s": max(latency_values),
                "source": "current_episode_measurement",
            }
        if self.response_mode == "v6-structured" and "gpt-6-luna" in self.model_id.lower():
            # Keep the standard V5.1 latency floor throughout the episode. A short
            # early sample must not understate the occasional ~19 s response and cause
            # a valid long-running controller proposal to expire at activation.
            current = known_latency or {}
            known_latency = {
                "mean_s": current.get("mean_s", 11.2805),
                "p95_s": max(float(current.get("p95_s", 0.0)), 15.6149),
                "max_s": max(float(current.get("max_s", 0.0)), 18.470533),
                "source": "current_episode_with_V5.1_standard_prior_floor",
            }
        if known_latency is not None:
            facts.append(KnowledgeFact("measured_inference_latency",
                                       json.dumps(known_latency), 1.0,
                                       observation.observation_id))
        public_controls = getattr(getattr(self._game, "player", None), "controls", None)
        macro_constraints = (self._macro_runtime_constraints()
                             if self.response_mode in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES} else None)
        if macro_constraints is not None:
            facts.append(KnowledgeFact("macro_command_contract",
                macro_command_reference(macro_constraints), 1.0, observation.observation_id))
            recent_macro_failures = self.metrics.get("macro_recent_failures", [])[-4:]
            if recent_macro_failures:
                facts.append(KnowledgeFact("previous_macro_failures",
                    json.dumps(recent_macro_failures, ensure_ascii=False), 1.0,
                    observation.observation_id))
        facts.append(KnowledgeFact("macro_runtime_limits",
            json.dumps({"horizon_ms": round(self.macro_horizon_s * 1000),
                        "allowed_keys": sorted(macro_constraints.allowed_keys)
                            if macro_constraints is not None else sorted(getattr(public_controls, "allowed_keys", ()) or ()),
                        "allow_mouse": macro_constraints.allow_mouse if macro_constraints else
                            bool(getattr(public_controls, "allow_clicks", True)),
                        "viewport": macro_constraints.viewport if macro_constraints else None,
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
        if self.response_mode == "v8.1-coaching":
            visual_summaries = self.visual_knowledge.summaries()
            if visual_summaries:
                facts.append(KnowledgeFact("learned_visual_signatures",
                    json.dumps(visual_summaries[-8:], ensure_ascii=False), 1.0,
                    observation.observation_id))
        history_image_limit = 1 if self.response_mode == "native-qwen" else (2 if self.response_mode == "v8.1-coaching" else 4 if self.response_mode in V7_RESPONSE_MODES else 6)
        history_effect_limit = 4 if self.response_mode in {"native-qwen", "v8.1-coaching"} else (8 if self.response_mode in V7_RESPONSE_MODES else 12)
        memory_context = tuple(self.temporal_memory.historical_context(
            Path(observation.screenshot_path),
            current_archive_path=observation.screenshot_archive_path,
            max_images=history_image_limit, max_effects=history_effect_limit
        )) if self.temporal_memory_enabled and observation.screenshot_path else ()
        all_context = tuple(memory_context)
        if self.response_mode in V7_RESPONSE_MODES:
            facts.append(KnowledgeFact("strategic_events", json.dumps(self._v7_trigger_events,
                ensure_ascii=False), 1.0, observation.observation_id))
            trial = self._active_strategy_trial
            reflection = {
                "previous_objective": self.strategic_state.get("scene_state", {}).get("objective"),
                "current_strategy": ({"strategy_id": trial.strategy_id, "version": trial.version,
                    "decision": trial.decision, "objective": trial.objective,
                    "expected_outcomes": trial.expected_outcomes, "status": trial.status,
                    "observations": trial.observations[-8:]} if trial else None),
                "last_strategy_outcome": self._strategy_last_outcome,
                "recent_execution_effects": (None if self.response_mode == "v8.1-coaching"
                                             else self.temporal_memory.summary(limit=6)),
            }
            reflection_text = json.dumps(reflection, ensure_ascii=False, default=str)
            facts.append(KnowledgeFact("strategy_reflection", reflection_text, 1.0,
                                       observation.observation_id))
            if self.response_mode == "v8.1-coaching":
                facts = list({fact.key: fact for fact in facts}.values())
                facts.sort(key=lambda fact: fact.key == "persistent_strategic_state")
            self.metrics["context_assembly_s"].append(time.monotonic() - context_started)
        self.metrics["context_image_counts"].append(
            1 + sum(e.type == "image" for e in all_context))  # plus current screenshot
        self.metrics["context_text_chars"].append(sum(len(e.text or "") for e in all_context))
        self.metrics["temporal_memory_bytes"].append(sum(
            item.screenshot.stat().st_size for item in self.temporal_memory.selected(max_images=history_image_limit)
            if item.screenshot.is_file()))
        if self.response_mode == "v8.1-coaching":
            components = {fact.key: len(json.dumps(fact.value, ensure_ascii=False).encode("utf-8"))
                          for fact in facts}
            components["history_text"] = len(json.dumps(
                [entry.text for entry in memory_context if entry.type == "text"],
                ensure_ascii=False).encode("utf-8"))
            self.metrics.setdefault("context_component_bytes", []).append(components)
        public_info = dict(observation.public_info or {})
        if self.response_mode != "v8.1-coaching":
            public_info["cpu_action_candidates"] = candidates
        public_info["runtime_constraints"] = {
            "scene_id": self.scene_id,
            "macro_horizon_s": self.macro_horizon_s,
            "macro_runtime_limits": ({
                "allowed_keys": sorted(macro_constraints.allowed_keys),
                "allow_mouse": macro_constraints.allow_mouse,
                "viewport": macro_constraints.viewport,
                "max_horizon_ms": macro_constraints.max_horizon_ms,
                "max_commands": macro_constraints.max_commands,
                "max_expanded_actions": macro_constraints.max_expanded_actions,
                "max_simultaneous_keys": macro_constraints.max_simultaneous_keys,
                "tap_min_interval_ms": macro_constraints.tap_min_interval_ms,
                "max_tap_count": macro_constraints.max_tap_count,
            } if macro_constraints else None),
            "measured_inference_latency_s": known_latency,
            "active_controller": ({
                "controller_id": self._active_generated_runtime.controller_id,
                "controller_version": self._active_generated_spec.version,
                "objective": self._active_generated_spec.objective,
                "remaining_lifetime_s": max(0.0, self.controller_max_lifetime_s -
                    (time.monotonic() - (self._active_generated_started_s or time.monotonic()))),
            } if self._active_generated_runtime and self._active_generated_spec else None),
            "controller_api": "gca.controller.v1",
            "controller_imports": ["math", "statistics", "random", "collections",
                                   "itertools", "PIL", "numpy", "cv2", "vision"],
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
            source_frame_id=getattr(observation.visual_frame, "frame_id", None),
            source_capture_timestamp_monotonic_s=(
                getattr(observation.visual_frame, "captured_at_monotonic_s", None) or
                observation.captured_at_monotonic_s),
            source_capture_timestamp_uncertain=bool(observation.capture_timestamp_uncertain),
            candidate_ids=tuple(candidate["id"] for candidate in candidates),
            source_screenshot_path=str(observation.screenshot_archive_path or observation.screenshot_path),
            target_controller_id=(self._active_generated_runtime.controller_id
                                  if self._active_generated_runtime else None),
            target_controller_version=(self._active_generated_spec.version
                                       if self._active_generated_spec else None),
            triggering_events=tuple(self._v7_trigger_events),
            lifecycle_state=self.lifecycle_manager.recovery_context_state if self.lifecycle_enabled else None,
            lifecycle_evidence_key=self.lifecycle_manager._evidence_key if self.lifecycle_enabled else None,
        )
        if self.response_mode in V7_RESPONSE_MODES:
            for event in self._v7_trigger_events:
                self.metrics["strategic_event_to_request_s"].append(
                    max(0.0, time.monotonic() - float(event.get("monotonic_s", source_time))))
        self._v7_trigger_events = ()
        self.metrics["inference_requests_started"] += 1
        self.metrics["proposal_ids"].append(request.request_id)
        self.metrics["inference_events"].append({"request_id": request.request_id,
            "episode_id": request.episode_id, "observation_id": request.observation_id,
            "scene_id": request.source_scene_id,
            "target_controller_id": request.target_controller_id,
            "target_controller_version": request.target_controller_version,
            "state": "scheduled", "deadline_monotonic_s": request.deadline_monotonic_s})
        self._task_request_id = request.request_id
        self._task_request_type = request.request_type
        self._task = asyncio.create_task(self.propose(request, augmented))

    def _schedule_minimal(self, observation: HarnessObservation,
                          candidates: tuple[dict[str, Any], ...], request_type: str) -> None:
        if not self.capabilities.slow_llm:
            self.metrics.setdefault("strategic_requests_suppressed", 0)
            self.metrics["strategic_requests_suppressed"] += 1
            self._last_capability_route_reason = "slow_llm_disabled_by_experiment_profile"
            return
        source_time = observation.captured_at_monotonic_s or time.monotonic()
        constraints = self._macro_runtime_constraints()
        candidate_ids = {str(candidate["id"]) for candidate in candidates}
        version = ((V81D_RESPONSE_SCHEMA_VERSION if self.response_mode == "v8.1d-coaching" else
                    V81F_RESPONSE_SCHEMA_VERSION if self.response_mode == "v8.1f-coaching" else
                    V81B_RESPONSE_SCHEMA_VERSION) if request_type == "minimal_coaching" else
                   V81C_OBJECTIVE_INIT_V2_SCHEMA_VERSION
                   if request_type == "objective_understanding" and self.fast_objective_initialization
                   else V81C_RESPONSE_SCHEMA_VERSION + ":" + request_type)
        schema = structured_response_schema(version, candidate_ids, constraints)
        action_contract = replace(self.vlm.action_contract, structured_schema=schema,
            structured_name=("v81d_ultra_minimal_coaching" if self.response_mode == "v8.1d-coaching" else
                "v81f_tactical_memory_coaching" if self.response_mode == "v8.1f-coaching" else
                "v81b_minimal_coaching") if request_type == "minimal_coaching"
            else "v81c_" + ("objective_understanding_v2"
                if request_type == "objective_understanding" and
                   self.fast_objective_initialization else request_type))
        self.vlm.action_contract = action_contract
        system_prompt = self._minimal_system_prompt(request_type, constraints, candidate_ids)
        if self.vlm._client is not None:
            self.vlm._client.config.action_contract = action_contract
            self.vlm._client.config.system_prompt = system_prompt
        context_started = time.monotonic()
        memory_context = self._minimal_context(observation, request_type, candidates)
        profile_builder = getattr(self.vlm, "_request_profile", None)
        context_profile = (profile_builder(
            self._harness_context.seed if self._harness_context else None,
            thinking=self.vlm.request_reasoning_effort(request_type))
            if callable(profile_builder) else None)
        context_sizes = _context_size_metrics(memory_context, system_prompt, schema,
            model=getattr(context_profile, "model", "unknown"),
            context_capacity=getattr(context_profile, "context_capacity", None),
            completion_tokens=getattr(context_profile, "max_tokens", 0),
            tokenizer=getattr(context_profile, "tokenizer", None),
            image_processor=getattr(context_profile, "image_processor", None))
        source_pointer_normalized = None
        held_state = getattr(observation, "held_state", None) or {}
        pointer = held_state.get("pointer") if isinstance(held_state, dict) else None
        viewport_width = getattr(self._game, "width", None)
        viewport_height = getattr(self._game, "height", None)
        try:
            if (isinstance(pointer, (list, tuple)) and len(pointer) == 2 and
                    viewport_width and viewport_height):
                pointer_x, pointer_y = float(pointer[0]), float(pointer[1])
                normalized = (pointer_x / float(viewport_width),
                              pointer_y / float(viewport_height))
                if (all(math.isfinite(value) and 0 <= value <= 1 for value in normalized)):
                    source_pointer_normalized = normalized
        except (TypeError, ValueError, OverflowError, ZeroDivisionError):
            source_pointer_normalized = None
        augmented = replace(observation, game_knowledge=None, memory_context=memory_context,
            public_info=None, recent_observations=(), frame_history=(), action_outcome=None,
            previous_result=None, held_state=None, last_action=None, program_left_s=None)
        fingerprint = (self.explorer.assessor.last_features.perceptual_hash
                       if self.explorer.assessor.last_features else None)
        request = StrategicRequest(
            request_id=uuid.uuid4().hex, episode_id=observation.episode_id,
            observation_id=observation.observation_id, observation_monotonic_s=source_time,
            deadline_monotonic_s=source_time + REQUEST_DEADLINE_S,
            objective=(self._last_minimal_coaching or {}).get("goal") or
                      (self.strategic_state.get("provisional_objective") or {}).get("text") or
                      "maximize visible progress while sustaining autonomous CPU control",
            source_scene_id=self.scene_id, source_scene_hash=fingerprint,
            source_frame_id=getattr(observation.visual_frame, "frame_id", None),
            source_capture_timestamp_monotonic_s=(
                getattr(observation.visual_frame, "captured_at_monotonic_s", None) or
                observation.captured_at_monotonic_s),
            source_capture_timestamp_uncertain=bool(observation.capture_timestamp_uncertain),
            candidate_ids=tuple(candidate["id"] for candidate in candidates),
            source_screenshot_path=str(observation.screenshot_archive_path or observation.screenshot_path),
            source_pointer_normalized=source_pointer_normalized,
            target_controller_id=(self._active_generated_runtime.controller_id
                                  if self._active_generated_runtime else None),
            target_controller_version=(self._active_generated_spec.version
                                       if self._active_generated_spec else None),
            triggering_events=tuple(self._v7_trigger_events),
            lifecycle_state=self.lifecycle_manager.recovery_context_state if self.lifecycle_enabled else None,
            lifecycle_evidence_key=self.lifecycle_manager._evidence_key if self.lifecycle_enabled else None,
            request_type=request_type,
        )
        if request_type == "indicator_discovery":
            self._reward_discovery_last_request_s = time.monotonic()
            self._reward_discovery_attempts += 1
        if request_type == "objective_understanding":
            self._objective_init_last_request_s = time.monotonic()
            self._objective_init_attempts += 1
            if (self._objective_discovery_phase_started_s is None and
                    not (self.strategic_state.get("objective_model") or {}).get("primary")):
                self._objective_discovery_phase_started_s = self._objective_init_last_request_s
                self._discrete_objective_next_action_s = (
                    self._objective_discovery_phase_started_s + 2.0)
            init_metrics = self.metrics.setdefault("objective_initialization", {})
            if init_metrics.get("objective_request_scheduled_at_monotonic_s") is None:
                init_metrics["objective_request_scheduled_at_monotonic_s"] = (
                    self._objective_init_last_request_s)
            if not init_metrics.get("objective_request_id"):
                init_metrics["objective_request_id"] = request.request_id
        if request_type == "entity_discovery":
            self._entity_discovery_last_request_s = time.monotonic()
            self._entity_discovery_attempts += 1
        if request_type == "lifecycle_recovery":
            self._last_lifecycle_request_s = time.monotonic()
            self._lifecycle_request_count += 1
            evidence_key = repr(self.lifecycle_manager._evidence_key)
            recovery_key = self._pending_lifecycle_request_key or f"{self._episode_id}|{evidence_key}"
            self._lifecycle_request_counts[recovery_key] = self._lifecycle_request_counts.get(recovery_key, 0) + 1
            self._last_lifecycle_request_evidence = repr(self.lifecycle_manager._evidence_key)
        elif request_type == "rejection_investigation":
            self._last_rejection_request_s = time.monotonic()
            self._rejection_request_count += 1
            trigger_key = getattr(self, "_pending_rejection_trigger_key", None)
            if trigger_key:
                self._rejection_inspected_cues.add(trigger_key)
                self._pending_rejection_trigger_key = None
        elif request_type == "strategy_reassessment":
            self._strategy_last_outcome = "reassessment_requested"
            self._strategy_reassessment_cooldown_until_s = time.monotonic() + 30.0
            self.metrics.setdefault("strategy_reassessment_requests", 0)
            self.metrics["strategy_reassessment_requests"] += 1
        if request_type == "minimal_coaching":
            self._strategic_requests_since_coaching = 0
        else:
            self._strategic_requests_since_coaching += 1
        scheduled_monotonic_s = time.monotonic()
        eligible_since_monotonic_s = self._strategic_request_eligible_since.get(
            request_type, scheduled_monotonic_s)
        eligible_wait_s = max(0.0, scheduled_monotonic_s - eligible_since_monotonic_s)
        self._strategic_request_eligible_since.pop(request_type, None)
        route_record = {"request_id": request.request_id,
            "observation_id": request.observation_id, "request_type": request_type,
            "reason": getattr(self, "_last_capability_route_reason", request_type),
            "scheduler_score": getattr(self, "_pending_request_route_score", None),
            "eligible_since_monotonic_s": eligible_since_monotonic_s,
            "eligible_wait_s": eligible_wait_s,
            "request_preparation_s": max(0.0, time.monotonic() - context_started),
            "expected_deliverable": {
                "objective_understanding": "validated objective model",
                "indicator_discovery": "registered visible indicator later producing a valid measurement",
                "strategy_reassessment": "applicable strategy decision and observable outcomes",
                "mechanics_discovery": "testable action-effect hypothesis",
                "lifecycle_recovery": "source-supported state and applicable transition action",
                "rejection_investigation": "localized rejection cue with attributable dispatch",
                "entity_discovery": ("validated entity description producing fresh tracks"
                    if self.capabilities.entity_tracking else
                    "validated entity description registered"),
                "minimal_coaching": "applicable immediate action guidance for the current objective",
            }.get(request_type, "actionable gameplay guidance"),
            "validation_criterion": {
                "objective_understanding": "objective model validated and committed",
                "indicator_discovery": "indicator registered and measurement health confirmed",
                "strategy_reassessment": "strategy decision committed and later assessed",
                "mechanics_discovery": "hypothesis correlated with physical execution",
                "lifecycle_recovery": "transition verified with fresh evidence",
                "rejection_investigation": "unique attribution or explicit ambiguity",
                "entity_discovery": ("fresh applicable entity track observed"
                    if self.capabilities.entity_tracking else
                    "validated entity description registered"),
                "minimal_coaching": "guidance score changes or a documented no-match outcome",
            }.get(request_type, "guidance changes an eligible CPU or tactical decision"),
            "objective_attempts": self._objective_init_attempts,
            "indicator_attempts": self._reward_discovery_attempts,
            "lifecycle_state": self.lifecycle_manager.recovery_context_state}
        self.metrics["capability_request_routes"] = [
            *self.metrics.get("capability_request_routes", ())[-127:], route_record]
        writer = getattr(self, "trace_writer", None)
        if writer is not None:
            writer.emit("capability.request_routed", route_record,
                elapsed_s=observation.t,
                correlations={"request_id": request.request_id,
                    "observation_id": request.observation_id}, critical=True)
        self.metrics.setdefault("request_types", {}).setdefault(request_type, 0)
        self.metrics["request_types"][request_type] += 1
        self.metrics["context_assembly_s"].append(route_record["request_preparation_s"])
        for metric_name, metric_value in context_sizes.items():
            self.metrics.setdefault(metric_name, []).append(metric_value)
        self.metrics["context_image_counts"].append(1 + context_sizes["context_image_counts"])
        self._v7_trigger_events = ()
        self.metrics["inference_requests_started"] += 1
        self.metrics["proposal_ids"].append(request.request_id)
        self.metrics["inference_events"].append({"request_id": request.request_id,
            "episode_id": request.episode_id, "observation_id": request.observation_id,
            "scene_id": request.source_scene_id, "request_type": request_type,
            "state": "scheduled", "deadline_monotonic_s": request.deadline_monotonic_s})
        self._task_request_id = request.request_id
        self._task_request_type = request_type
        self._task = asyncio.create_task(self.propose(request, augmented))

    async def propose(self, request: StrategicRequest,
                      observation: HarnessObservation) -> StrategicProposal:
        """AsyncStrategicReasoner implementation using the selected profile/backend."""
        started = time.monotonic()
        self.metrics["model_calls"] += 1
        request_started = time.monotonic()
        self.metrics.setdefault("inference_events", []).append({
            "request_id": request.request_id, "episode_id": request.episode_id,
            "observation_id": request.observation_id, "source_scene_id": request.source_scene_id,
            "request_type": request.request_type,
            "state": "submitted", "submitted_at_monotonic_s": request_started,
            "deadline_monotonic_s": request.deadline_monotonic_s,
        })
        trace_writer = getattr(self, "trace_writer", None)
        if trace_writer is not None:
            trace_writer.emit("model.request.created", {
                "deadline_monotonic_s": request.deadline_monotonic_s,
                "source_scene_id": request.source_scene_id,
                "source_pointer_normalized": request.source_pointer_normalized,
            }, elapsed_s=observation.t,
                correlations={"request_id": request.request_id,
                              "observation_id": request.observation_id}, critical=True)
        structured_mode = self.response_mode in {"v5-structured", "v5.1-structured", "v6-structured", "compact-structured", *V7_RESPONSE_MODES}
        if structured_mode:
            self.metrics["structured_response_attempts"] += 1
        timeout_s = max(0.001, request.deadline_monotonic_s - time.monotonic())
        previous_capture_id = getattr(self.vlm, "capture_request_id", None)
        previous_capture_type = getattr(self.vlm, "capture_request_type", None)
        self.vlm.capture_request_id = request.request_id
        self.vlm.capture_request_type = request.request_type
        screenshot_store = getattr(self, "_ram_screenshot_store", None)
        screenshot_owner = f"strategic:{request.request_id}"
        try:
            try:
                async with asyncio.timeout(timeout_s):
                    materialize = getattr(self, "_materialize_screenshot_paths", None)
                    vlm_observation = observation
                    if materialize is not None:
                        backend = getattr(getattr(self.vlm, "profile", None), "backend", None)
                        current_path = Path(observation.screenshot_path) if observation.screenshot_path else None
                        current_requires_path = backend != "http_chat"
                        paths = ([current_path] if current_requires_path and current_path else [])
                        optional_paths = [Path(entry.image_path) for entry in observation.memory_context
                            if getattr(entry, "type", None) == "image" and getattr(entry, "image_path", None)]
                        optional_paths.extend(Path(path) for _, path in observation.frame_history)
                        memory = getattr(self.vlm, "_memory", None)
                        entries = getattr(memory, "entries", None)
                        if callable(entries):
                            optional_paths.extend(Path(entry.image_path) for entry in entries()
                                if getattr(entry, "type", None) == "image" and
                                   getattr(entry, "image_path", None))
                        optional_paths = list(dict.fromkeys(path for path in optional_paths
                            if path.is_file() or (screenshot_store is not None and screenshot_store.has(path))))
                        paths.extend(optional_paths)
                        if screenshot_store is not None:
                            screenshot_store.pin(tuple(paths), screenshot_owner)
                        if (current_requires_path and not current_path) or (
                                paths and not await materialize(tuple(dict.fromkeys(paths)))):
                            raise RuntimeError("queued observation screenshots were not archived before VLM use")
                        if current_requires_path and current_path is not None and not current_path.is_file():
                            raise RuntimeError("current screenshot is unavailable to path-based inference")
                        if screenshot_store is not None:
                            available = lambda path: Path(path).is_file()
                            memory_context = tuple(entry for entry in observation.memory_context
                                if getattr(entry, "type", None) != "image" or
                                (getattr(entry, "image_path", None) and available(entry.image_path)))
                            frame_history = tuple((t, path) for t, path in observation.frame_history
                                                  if available(path))
                            recent = tuple(frame for frame in observation.recent_observations
                                           if frame.screenshot_path == observation.screenshot_path or
                                           available(frame.screenshot_path))
                            vlm_observation = replace(observation, memory_context=memory_context,
                                frame_history=frame_history, recent_observations=recent)
                    decision = await self.vlm.step(vlm_observation)
            finally:
                if screenshot_store is not None:
                    screenshot_store.release(screenshot_owner)
                self.vlm.capture_request_id = previous_capture_id
                self.vlm.capture_request_type = previous_capture_type
        except TimeoutError:
            failed_event = {
                "request_id": request.request_id, "observation_id": request.observation_id,
                "state": "timeout", "latency_s": max(0.0, time.monotonic() - started),
                "error": "strategic request deadline exceeded",
            }
            self.metrics.setdefault("model_response_events", []).append(failed_event)
            if trace_writer is not None:
                trace_writer.append_artifact_jsonl("model_responses.jsonl", failed_event)
                trace_writer.emit("model.response", failed_event, elapsed_s=observation.t,
                    correlations={"request_id": request.request_id,
                                  "observation_id": request.observation_id}, critical=True)
            raise
        except asyncio.CancelledError:
            already_terminal = any(event.get("request_id") == request.request_id and
                event.get("state") in {"completed", "parsing_failed", "timed_out", "failed", "cancelled"}
                for event in self.metrics.get("inference_events", ()))
            if not already_terminal:
                cancelled_event = {
                    "request_id": request.request_id, "observation_id": request.observation_id,
                    "state": "cancelled", "latency_s": max(0.0, time.monotonic() - started),
                    "error": "strategic request task cancelled",
                }
                self.metrics.setdefault("model_response_events", []).append(cancelled_event)
                if trace_writer is not None:
                    trace_writer.append_artifact_jsonl("model_responses.jsonl", cancelled_event)
                    trace_writer.emit("model.response", cancelled_event, elapsed_s=observation.t,
                        correlations={"request_id": request.request_id,
                                      "observation_id": request.observation_id}, critical=True)
            raise
        except Exception as exc:
            request_group = {
                "objective_understanding": "G1",
                "lifecycle_recovery": "G2", "entity_discovery": "G2",
                "rejection_investigation": "G2", "strategy_reassessment": "G3",
                "minimal_coaching": "G3", "indicator_discovery": "G5",
                "mechanics_discovery": "G6",
            }.get(request.request_type, "G3")
            failed_event = {
                "request_id": request.request_id, "observation_id": request.observation_id,
                "state": "failed", "latency_s": max(0.0, time.monotonic() - started),
                "error": f"{type(exc).__name__}: {exc}",
                "request_type": request.request_type,
                "functional_group": request_group,
                "context_management": getattr(exc, "context_management", None),
            }
            self.metrics.setdefault("model_response_events", []).append(failed_event)
            if trace_writer is not None:
                trace_writer.append_artifact_jsonl("model_responses.jsonl", failed_event)
                trace_writer.emit("model.response", failed_event, elapsed_s=observation.t,
                    correlations={"request_id": request.request_id,
                                  "observation_id": request.observation_id}, critical=True)
            raise
        inference_duration = max(0.0, time.monotonic() - started)
        self.metrics["inference_latency_s"].append(inference_duration)
        if structured_mode:
            self.metrics["structured_response_received"] += 1
        self.metrics["model_responses_received"] = int(
            self.metrics.get("model_responses_received", 0)
        ) + 1
        request_profile_builder = getattr(self.vlm, "_request_profile", None)
        requested_profile = (request_profile_builder(
            self._harness_context.seed if self._harness_context else None,
            thinking=self.vlm.request_reasoning_effort(request.request_type))
            if callable(request_profile_builder) else None)
        self.metrics["model_response_events"].append({
            "request_id": request.request_id,
            "observation_id": request.observation_id,
                "request_type": request.request_type,
            "source_scene_id": request.source_scene_id,
            "latency_s": round(inference_duration, 6),
            "finish_reason": decision.finish_reason,
            "thinking_level_requested": (requested_profile.request_options.get("effort",
                requested_profile.request_options.get("reasoning_effort"))
                if requested_profile else getattr(getattr(self.vlm, "config", None), "thinking", None)),
            "model_configuration": ({
                "model": requested_profile.model,
                "max_tokens": requested_profile.max_tokens,
                "context_capacity": getattr(requested_profile, "context_capacity", None),
                "reasoning_effort": requested_profile.request_options.get(
                    "effort", requested_profile.request_options.get("reasoning_effort")),
                "temperature": requested_profile.request_options.get("temperature"),
                "response_mode": self.response_mode,
                "backend": requested_profile.backend,
            } if requested_profile else {"response_mode": self.response_mode}),
            "chat_template_kwargs": (requested_profile.request_options.get("chat_template_kwargs", {})
                                     if requested_profile else {}),
            "thinking_observed": bool(decision.thinking),
            "thinking": (decision.thinking or "")[:4000],
            "raw_text": (decision.model_output or "")[:24000],
            "raw_response": decision.model_raw_response,
            "actions": list(decision.plan.actions),
            "structured_response": decision.structured_response,
            "request_payload_audit": _request_audit_payload(decision.model_request),
            "context_management": ((_request_audit_payload(decision.model_request) or {}).get("_gca_context")
                if isinstance(_request_audit_payload(decision.model_request), dict) else None),
            "functional_group": {
                "objective_understanding": "G1", "lifecycle_recovery": "G2",
                "entity_discovery": "G2", "rejection_investigation": "G2",
                "strategy_reassessment": "G3", "minimal_coaching": "G3",
                "indicator_discovery": "G5", "mechanics_discovery": "G6",
            }.get(request.request_type, "G3"),
            "state": "completed", "request_started_monotonic_s": started,
            "response_arrived_monotonic_s": time.monotonic(),
            "screenshot_references": ([{"path": str(observation.screenshot_path),
                "role": "current", "captured_at_gameplay_s": observation.t}] +
                [{"path": str(path), "role": "historical", "captured_at_gameplay_s": t}
                 for t, path in observation.frame_history]),
            "usage": dict(decision.usage or {}),
            "provider_metadata": decision.provider_metadata,
        })
        response_record = self.metrics["model_response_events"][-1]
        response_record["request_type"] = request.request_type
        if trace_writer is not None:
            refs = []
            source_refs = decision.model_screenshot_references or []
            if not source_refs:
                source_refs = [{"path": str(path), "role": "historical"}
                               for _t, path in observation.frame_history]
                source_refs.append({"path": str(observation.screenshot_path), "role": "current"})
            for source_ref in source_refs:
                role, source = source_ref.get("role", "historical"), source_ref.get("path")
                if trace_writer.artifact_profile == "lean":
                    frame_id = (observation.visual_frame.frame_id if role == "current" and
                        observation.visual_frame is not None else source_ref.get("frame_id"))
                    refs.append({"frame_id": frame_id,
                        "observation_id": request.observation_id,
                        "role": role,
                        "captured_at_gameplay_s": source_ref.get("captured_at_gameplay_s"),
                        "retention": "selective_evidence"})
                elif source is not None and Path(source).is_file():
                    refs.append({"path": trace_writer.archive_screenshot(Path(source)),
                                 "role": role, "captured_at_gameplay_s": source_ref.get("captured_at_gameplay_s")})
            response_record["screenshot_references"] = refs
            request_record = {
                "request_id": request.request_id,
                "observation_id": request.observation_id,
                "request_type": request.request_type,
                "created_at_monotonic_s": started,
                "submitted_at_monotonic_s": request_started,
                "request_payload": response_record.get("request_payload_audit"),
                "screenshot_references": refs,
                "model_configuration": response_record.get("model_configuration"),
                "response_schema": (requested_profile.request_options.get("response_format")
                                     if requested_profile else None),
                "triggering_events": list(request.triggering_events),
                "context_assembly_s": (self.metrics["context_assembly_s"][-1]
                                        if self.metrics.get("context_assembly_s") else None),
                "source_pointer_normalized": request.source_pointer_normalized,
            }
            # Dataset capture writes the assembled request before inference. Keep
            # the legacy post-response request write for ordinary benchmark runs.
            if self.vlm.request_capture is None:
                trace_writer.append_artifact_jsonl("model_requests.jsonl", request_record)
                trace_writer.emit("model.request", request_record, elapsed_s=observation.t,
                    correlations={"request_id": request.request_id,
                                  "observation_id": request.observation_id}, critical=True)
            trace_writer.append_artifact_jsonl("model_responses.jsonl", response_record)
            trace_writer.emit("model.response", response_record, elapsed_s=observation.t,
                correlations={"request_id": request.request_id,
                              "observation_id": request.observation_id}, critical=True)
        for key, value in (decision.usage or {}).items():
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                self.metrics["tokens"][key] = self.metrics["tokens"].get(key, 0) + int(value)
        typed_macro_commands: Any = None
        macro_contract_error: str | None = None
        requested_response_mode: str | None = None
        objective_model = None
        addressed_objective_id = ""
        visual_findings: list[dict[str, Any]] = []
        progress_indicators: list[ProgressIndicator] = []
        visual_entity_descriptions: list[VisualEntityDescription] = []
        mechanics_hypotheses: list[dict[str, Any]] = []
        strategy_selection: dict[str, Any] | None = None
        program_definition: dict[str, Any] | None = None
        reusable_behavior: dict[str, Any] | None = None
        initial_mechanics_hypotheses: list[str] = []
        initial_approach = ""
        invalidate_components: list[str] = []
        invalidation_reasons: dict[str, str] = {}
        lifecycle_recovery_intent = False
        objective_validation_started = time.monotonic()
        try:
            response_mode, response_reason = "strategic", None
            self.metrics["macro_generation_attempts"] += int(self.response_mode in {"macro-first", "v5-structured", "v5.1-structured", "v6-structured", "compact-structured", *V7_RESPONSE_MODES})
            self.metrics["raw_model_outputs"].append(
                decision.structured_response if structured_mode else decision.model_output or decision.note)
            applicability = ""
            max_program_age_s = self.immediate_max_age_s
            staged_update = None
            applicability_conditions: dict[str, Any] = {}
            guidance_candidate_ids: tuple[str, ...] = ()
            generated_controller: GeneratedControllerSpec | None = None
            if structured_mode:
                v7_coaching = None
                if self.response_mode in V7_RESPONSE_MODES:
                    if self.response_mode in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES}:
                        raw_v7 = (adapt_v81_minimal_response(decision.structured_response,
                            request.request_type, set(request.candidate_ids),
                            contract_variant=("d" if self.response_mode == "v8.1d-coaching" else
                                              "f" if self.response_mode == "v8.1f-coaching" else "b"))
                            if self.response_mode in V81_MINIMAL_MODES else decision.structured_response)
                        if trace_writer is not None:
                            payload = raw_v7 if isinstance(raw_v7, dict) else {}
                            warnings = list(payload.pop("_adaptation_warnings", ()))
                            if warnings:
                                self.metrics.setdefault("response_adapter_warnings", []).append({
                                    "request_id": request.request_id, "warnings": warnings})
                            definitions = payload.get("progress_indicators", ())
                            entity_definitions = payload.get("visual_entities", ())
                            trace_writer.emit("capability.response_adapted", {
                                "request_type": request.request_type,
                                "outcome": "adapted" if isinstance(raw_v7, dict) else "invalid",
                                "objective_model_present": isinstance(payload.get("objective_model"), dict),
                                "indicator_definitions_proposed": len(definitions)
                                    if isinstance(definitions, list) else 0,
                                "entity_definitions_proposed": len(entity_definitions)
                                    if isinstance(entity_definitions, list) else 0,
                                "warnings": warnings,
                                "source_observation_id": request.observation_id,
                                "response_adapted_at_monotonic_s": time.monotonic(),
                            },
                                correlations={"request_id": request.request_id,
                                    "observation_id": request.observation_id})
                        elif isinstance(raw_v7, dict):
                            warnings = raw_v7.pop("_adaptation_warnings", [])
                            if warnings:
                                self.metrics.setdefault("response_adapter_warnings", []).append({
                                    "request_id": request.request_id, "warnings": warnings})
                        if isinstance(raw_v7, dict):
                            raw_v7 = dict(raw_v7)
                            if request.request_type == "strategy_reassessment":
                                invalidate_components = list(raw_v7.pop("invalidate_components", ()))
                                invalidation_reasons = dict(raw_v7.pop("invalidation_reasons", {}))
                            if request.request_type == "objective_understanding":
                                initial_mechanics_hypotheses = raw_v7.pop(
                                    "initial_mechanics_hypotheses", [])
                                initial_approach = raw_v7.pop("initial_approach", "")
                            else:
                                initial_mechanics_hypotheses = []
                                initial_approach = ""
                            raw_definition = raw_v7.pop("program_definition", None)
                            raw_behavior = raw_v7.pop("reusable_behavior", None)
                            raw_strategy_selection = raw_v7.pop("_strategy_selection", None)
                            if isinstance(raw_strategy_selection, dict):
                                strategy_selection = raw_strategy_selection
                            if raw_definition is not None:
                                try:
                                    program_definition = validate_program_definition(raw_definition)
                                except (TypeError, ValueError) as exc:
                                    self.metrics.setdefault("program_definition_errors", []).append({
                                        "request_id": request.request_id, "reason": str(exc)[:200]})
                            if raw_behavior is not None:
                                controls = getattr(getattr(self._game, "player", None), "controls", None)
                                allowed_behavior_keys = {normalize_key(key) for key in
                                    (getattr(controls, "allowed_keys", ()) or ())}
                                try:
                                    reusable_behavior = validate_reusable_behavior(raw_behavior,
                                        allowed_keys=allowed_behavior_keys,
                                        allow_mouse=bool(getattr(controls, "allow_clicks", True)))
                                except (TypeError, ValueError) as exc:
                                    self.metrics.setdefault("reusable_behavior_errors", []).append({
                                        "request_id": request.request_id, "reason": str(exc)[:200]})
                        if isinstance(raw_v7, dict) and request.request_type == "lifecycle_recovery":
                            raw_v7 = dict(raw_v7)
                            response_lifecycle_state = raw_v7.pop("lifecycle_state", None)
                            lifecycle_recovery_intent = response_lifecycle_state in {
                                "title", "overlay", "loading", "failure", "success", "recovery"}
                        if isinstance(raw_v7, dict) and request.request_type == "mechanics_discovery":
                            raw_v7 = dict(raw_v7)
                            mechanics_hypotheses = list(raw_v7.pop("mechanics_hypotheses", ()))
                        if isinstance(raw_v7, dict) and request.request_type == "entity_discovery":
                            raw_v7 = dict(raw_v7)
                            raw_entities = raw_v7.pop("visual_entities", [])
                            if not isinstance(raw_entities, list):
                                raw_entities = []
                            entity_response_received_s = time.monotonic()
                            validation_error_start = len(self.metrics.get(
                                "visual_entity_validation_errors", ()))
                            visual_entity_descriptions = self._validate_visual_entity_discovery(
                                raw_entities, observation_id=request.observation_id,
                                source_screenshot=request.source_screenshot_path or "",
                                request_id=request.request_id,
                                source_pointer_normalized=request.source_pointer_normalized,
                                public_instructions=str(getattr(self.explorer, "public_brief", "")))
                            visual_entity_descriptions = self._preserve_satisfied_entity_definitions(
                                visual_entity_descriptions)
                            validation_errors = list(self.metrics.get(
                                "visual_entity_validation_errors", ()))[validation_error_start:]
                            entity_validation_completed_s = time.monotonic()
                            if trace_writer is not None:
                                trace_writer.emit("capability.entity_discovery", {
                                    "request_id": request.request_id,
                                    "observation_id": request.observation_id,
                                    "proposed_count": min(len(raw_entities), 6),
                                    "validated_count": len(visual_entity_descriptions),
                                    "rejected_count": len(validation_errors),
                                    "validation_errors": validation_errors[:6],
                                    "outcome": ("validated" if visual_entity_descriptions else
                                        "empty_or_rejected"),
                                    "response_received_at_monotonic_s": entity_response_received_s,
                                    "validation_completed_at_monotonic_s": entity_validation_completed_s,
                                    "inference_to_validation_s": max(0.0,
                                        entity_validation_completed_s - entity_response_received_s),
                                },
                                    correlations={"request_id": request.request_id,
                                        "observation_id": request.observation_id}, critical=True)
                        objective_model = None
                        addressed_objective_id = ""
                        effective_objective_model = self.strategic_state.get("objective_model")
                        if self.response_mode in {"v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES}:
                            raw_v7 = dict(raw_v7) if isinstance(raw_v7, dict) else {}
                            if request.request_type in {"indicator_discovery", "objective_understanding",
                                                         "entity_discovery"}:
                                raw_indicators = raw_v7.pop("progress_indicators", [])
                                if not isinstance(raw_indicators, list):
                                    raw_indicators = []
                                validation_error_start = len(
                                    self.metrics.get("indicator_validation_errors", ()))
                                model = (raw_v7.get("objective_model") or {}
                                    if request.request_type == "objective_understanding" else
                                    self.strategic_state.get("objective_model") or {})
                                objective_ids = {"primary"}
                                if request.request_type == "indicator_discovery":
                                    objective_ids.add(str(model.get("current_id") or ""))
                                    objective_ids.update(str(item.get("id"))
                                        for item in model.get("intermediate", ())
                                        if isinstance(item, dict))
                                else:
                                    objective_ids.update(str(item.get("id"))
                                        for item in model.get("intermediate", ())
                                        if isinstance(item, dict) and item.get("id"))
                                for index, raw_indicator in enumerate(raw_indicators[:8 if
                                        request.request_type == "indicator_discovery" else 4]):
                                    try:
                                        if request.request_type in {"objective_understanding", "entity_discovery"}:
                                            raw_indicator = _expand_initial_progress_indicator(raw_indicator)
                                        indicator = ProgressIndicator.from_mapping(raw_indicator,
                                            observation_id=request.observation_id,
                                            screenshot_path=request.source_screenshot_path or "")
                                        if indicator.objective_id not in objective_ids:
                                            raise ValueError("objective_id must reference the accepted primary or intermediate objective")
                                        progress_indicators.append(indicator)
                                    except (TypeError, ValueError) as exc:
                                        failure = {
                                            "request_id": request.request_id, "indicator_index": index,
                                            "reason": str(exc)[:200]}
                                        self.metrics.setdefault("indicator_validation_errors", []).append(failure)
                                        if trace_writer is not None:
                                            trace_writer.emit("capability.validation_failed", {
                                                "capability": "objective_indicator",
                                                "observation_id": request.observation_id, **failure},
                                                elapsed_s=observation.t,
                                                correlations={"request_id": request.request_id,
                                                    "observation_id": request.observation_id})
                                if not progress_indicators and request.request_type == "indicator_discovery":
                                    failure = {"request_id": request.request_id,
                                        "reason": "indicator discovery returned no valid visible indicators"}
                                    self.metrics.setdefault("indicator_validation_errors", []).append(failure)
                                    if trace_writer is not None:
                                        trace_writer.emit("capability.validation_failed", {
                                            "capability": "objective_indicator",
                                            "observation_id": request.observation_id, **failure},
                                            elapsed_s=observation.t,
                                            correlations={"request_id": request.request_id,
                                                "observation_id": request.observation_id})
                                if trace_writer is not None:
                                    errors = self.metrics.get("indicator_validation_errors", [])[validation_error_start:]
                                    reason_counts: dict[str, int] = {}
                                    for error in errors:
                                        reason = str(error.get("reason", "unknown"))
                                        reason_counts[reason] = reason_counts.get(reason, 0) + 1
                                    trace_writer.emit("capability.indicator_discovery", {
                                        "request_id": request.request_id,
                                        "observation_id": request.observation_id,
                                        "source_request_type": request.request_type,
                                        "proposed_count": min(len(raw_indicators), 8),
                                        "accepted_count": len(progress_indicators),
                                        "rejected_count": len(errors),
                                        "rejection_reasons": reason_counts,
                                        "accepted_objective_ids": sorted({item.objective_id
                                            for item in progress_indicators}),
                                        "outcome": "accepted" if progress_indicators else
                                            "empty_or_rejected"},
                                        elapsed_s=observation.t,
                                        correlations={"request_id": request.request_id,
                                            "observation_id": request.observation_id})
                            if self.response_mode == "v8.1-coaching" or (self.response_mode in V81_MINIMAL_MODES and request.request_type in {"lifecycle_recovery", "rejection_investigation"}):
                                raw_visual_findings = raw_v7.pop("visual_findings", [])
                                public_controls = getattr(getattr(self._game, "player", None), "controls", None)
                                allowed_visual_keys = set(getattr(public_controls, "allowed_keys", ()) or ())
                                allowed_visual_keys.update(getattr(public_controls, "lifecycle_keys", ()) or ())
                                findings = raw_visual_findings if isinstance(raw_visual_findings, list) else None
                                findings = findings[:8] if findings is not None else None
                                expected_kind = ("lifecycle" if request.request_type == "lifecycle_recovery"
                                    else "rejection" if request.request_type == "rejection_investigation" else None)
                                for index, item in enumerate(findings or []):
                                    try:
                                        if expected_kind and (not isinstance(item, dict) or item.get("kind") != expected_kind):
                                            raise ValueError(f"focused {request.request_type} accepts {expected_kind} findings only")
                                        visual_findings.extend(validate_visual_findings(
                                            [item],
                                            allowed_keys=allowed_visual_keys,
                                            allow_mouse=bool(getattr(public_controls, "allow_clicks", True))))
                                    except (TypeError, ValueError) as exc:
                                        self.metrics["visual_finding_validation_errors"] += 1
                                        self.metrics.setdefault("visual_finding_errors", []).append({
                                            "request_id": request.request_id, "finding_index": index,
                                            "reason": str(exc)[:240]})
                            raw_objective = raw_v7.pop("objective_model", None)
                            requested_objective_id = raw_v7.pop("addressed_objective_id", None)
                            if raw_objective is not None:
                                objective_component_errors: list[dict[str, str]] = []
                                provenance_rebindings: list[dict[str, str]] = []
                                try:
                                    if request.request_type == "objective_understanding" and isinstance(raw_objective, dict):
                                        raw_objective = _bind_unreferenced_objective_screenshots(
                                            raw_objective, request.observation_id, provenance_rebindings)
                                    try:
                                        objective_model = validate_objective_model(
                                            raw_objective, observation_ids={request.observation_id})
                                    except (TypeError, ValueError):
                                        if request.request_type != "objective_understanding":
                                            raise
                                        objective_model, objective_component_errors = (
                                            validate_objective_model_components(
                                                raw_objective, observation_ids={request.observation_id}))
                                    valid_objectives = {item["id"] for item in objective_model["intermediate"]}
                                    if not isinstance(requested_objective_id, str) or (
                                            requested_objective_id and requested_objective_id not in valid_objectives):
                                        objective_component_errors.append({"component": "addressed_objective_id",
                                            "reason": "must reference a retained intermediate objective; cleared"})
                                        requested_objective_id = ""
                                    if objective_model["current_id"] and requested_objective_id != objective_model["current_id"]:
                                        objective_component_errors.append({"component": "addressed_objective_id",
                                            "reason": "did not match current_id; aligned with validated current objective"})
                                        requested_objective_id = objective_model["current_id"]
                                    addressed_objective_id = requested_objective_id
                                    effective_objective_model = merge_objectives(effective_objective_model, objective_model)
                                    for rebind in provenance_rebindings:
                                        self.metrics.setdefault("objective_provenance_revalidations", []).append({
                                            "request_id": request.request_id, "observation_id": request.observation_id,
                                            **rebind})
                                        if trace_writer is not None:
                                            trace_writer.emit("capability.provenance_revalidated", {
                                                "capability": "objective_model", **rebind},
                                                elapsed_s=observation.t,
                                                correlations={"request_id": request.request_id,
                                                    "observation_id": request.observation_id})
                                    for component_error in objective_component_errors:
                                        failure = {"request_id": request.request_id, **component_error}
                                        self.metrics.setdefault("objective_component_validation_errors", []).append(failure)
                                        if trace_writer is not None:
                                            trace_writer.emit("capability.component_validation_failed", {
                                                "capability": "objective_model", **component_error},
                                                elapsed_s=observation.t,
                                                correlations={"request_id": request.request_id,
                                                    "observation_id": request.observation_id})
                                except (TypeError, ValueError) as exc:
                                    objective_model = None
                                    addressed_objective_id = ""
                                    failure = {
                                        "request_id": request.request_id, "reason": str(exc)[:240]}
                                    self.metrics["objective_validation_errors"].append(failure)
                                    if trace_writer is not None:
                                        trace_writer.emit("capability.validation_failed", {
                                            "capability": "objective_model",
                                            "observation_id": request.observation_id, **failure},
                                            elapsed_s=observation.t,
                                            correlations={"request_id": request.request_id,
                                                "observation_id": request.observation_id})
                            elif request.request_type == "objective_understanding":
                                failure = {"request_id": request.request_id,
                                    "reason": "response omitted objective_model"}
                                self.metrics["objective_validation_errors"].append(failure)
                                if trace_writer is not None:
                                    trace_writer.emit("capability.validation_failed", {
                                        "capability": "objective_model",
                                        "observation_id": request.observation_id, **failure},
                                        elapsed_s=observation.t,
                                        correlations={"request_id": request.request_id,
                                            "observation_id": request.observation_id})
                            if effective_objective_model and not addressed_objective_id:
                                addressed_objective_id = (effective_objective_model.get("current_id") or "primary")
                            if self.response_mode == "v8.1-coaching":
                                raw_v7 = prepare_v81_strategy_response(raw_v7)
                        v7_coaching = validate_v71_response(
                            raw_v7,
                            candidate_ids=set(request.candidate_ids),
                            macro_constraints=self._macro_runtime_constraints(),
                            contract_name=(request.request_type if self.response_mode in V81_MINIMAL_MODES else "V8.1" if self.response_mode == "v8.1-coaching"
                                           else "V8.0" if self.response_mode == "v8.0-coaching"
                                           else "V7.1"),
                            situation_max_chars=(500 if self.response_mode in V81_MINIMAL_MODES else 180))
                        macro_contract_error = v7_coaching.get("_macro_validation_error")
                        if (v7_coaching["execution_mode"] == "macro" or
                                macro_contract_error is not None):
                            typed_macro_commands = v7_coaching["macro"]
                            self.metrics["macro_validation_attempts"] += 1
                            if macro_contract_error is None:
                                self.metrics["macro_validation_successes"] += 1
                            else:
                                failures = self.metrics["macro_failure_reasons"]
                                failures[macro_contract_error] = int(failures.get(macro_contract_error, 0)) + 1
                                stage_failures = self.metrics["macro_validation_failure_reasons"]
                                stage_failures[macro_contract_error] = int(
                                    stage_failures.get(macro_contract_error, 0)) + 1
                                self.metrics["macro_recent_failures"].append(macro_contract_error)
                                del self.metrics["macro_recent_failures"][:-32]
                    else:
                        v7_coaching = validate_v7_response(
                            decision.structured_response, candidate_ids=set(request.candidate_ids))
                    for normalization in v7_coaching.get("_normalizations", ()):
                        self.metrics["coaching_response_normalizations"].append({
                            "request_id": request.request_id, "normalization": normalization})
                    exec_mode = v7_coaching["execution_mode"]
                    has_coordinate_macro = (
                        self.response_mode in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES} and exec_mode == "macro" and
                        any(isinstance(item, dict) and item.get("command") in {"click", "move", "drag"}
                            for item in typed_macro_commands or ()))
                    macro_similarity_limit = (COORDINATE_REGION_MAX_DISTANCE
                                              if has_coordinate_macro else 0.8)
                    source = (json.dumps(v7_coaching["macro"], separators=(",", ":"))
                              if self.response_mode in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES} and exec_mode == "macro"
                              else v7_coaching["macro"] if exec_mode == "macro" else "")
                    claims = [item["claim"] for item in v7_coaching["mechanics"]]
                    response = {
                        "action": "wait", "mode": exec_mode,
                        "scene_interpretation": v7_coaching["situation"],
                        "objective": (effective_objective_model["primary"]["text"]
                                      if self.response_mode in {"v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES} and effective_objective_model
                                      else v7_coaching["objective"]),
                        "sub_objective": _coaching_sub_objective(
                            (v7_coaching["objective"] if self.response_mode in {
                                "v8.1-coaching", *V81_MINIMAL_MODES} else ""),
                            effective_objective_model if self.response_mode in {
                                "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES} else None),
                        "progress_evidence": "", "mechanics": claims, "landmarks": [],
                        "action_assessment": v7_coaching["decision"],
                        "confidence": v7_coaching["confidence"],
                        "provenance": "V7.1 coaching response" if self.response_mode in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES} else "V7 coaching response",
                        "reason": v7_coaching["decision"],
                        "program": {"source": source, "scene_dependent": True,
                            "applicability": "strategy remains applicable while scene is stable",
                            "max_age_s": 30.0,
                            "conditions": {"scene_id": request.source_scene_id,
                                "screenshot_similarity_max_distance": macro_similarity_limit,
                                "visual_state": "any", "held_keys": None,
                                "remaining_time_min_s": None, "remaining_time_max_s": None}},
                        "guidance": {"preferred_actions": list(v7_coaching["preferred_actions"]),
                            "ineffective_actions": list(v7_coaching["ineffective_actions"]),
                            "recommended_trial_duration_s": v7_coaching["trial_duration_s"]},
                        "controller": v7_coaching["controller"],
                        "controller_decision": v7_coaching["controller_decision"],
                    }
                else:
                    response = None
                response = response or (validate_compact_response(
                    decision.structured_response, candidate_ids=set(request.candidate_ids))
                    if self.response_mode == "compact-structured" else
                    validate_v6_response(
                        decision.structured_response, candidate_ids=set(request.candidate_ids))
                    if self.response_mode == "v6-structured" else
                    validate_v5_response(
                        decision.structured_response,
                        candidate_ids=set(request.candidate_ids),
                        v51=self.response_mode == "v5.1-structured"))
                response_mode = response["mode"]
                requested_response_mode = response_mode
                response_reason = response["reason"]
                cpu_guidance = response.get("guidance", {}) if self.response_mode in {"v5.1-structured", "v6-structured", "compact-structured", *V7_RESPONSE_MODES} else {}
                preferred = tuple(cpu_guidance.get("preferred_actions", ()))
                if v7_coaching:
                    preferred = tuple(dict.fromkeys((*preferred, *(
                        candidate_id for group in v7_coaching["action_combinations"]
                        for candidate_id in group))))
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
                    objective_id=(addressed_objective_id if self.response_mode in {"v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES} else None),
                    decision=(v7_coaching["decision"] if v7_coaching else "continue"),
                    expected_outcomes=tuple(v7_coaching["expected_outcomes"] if v7_coaching else ()),
                    reassessment_conditions=tuple(v7_coaching["reassessment_conditions"] if v7_coaching else ()),
                    confidence=float(v7_coaching["confidence"] if v7_coaching else response["confidence"]),
                )
                staged_update = {
                    "persistent_knowledge": {
                        "mechanics": response["mechanics"][:16],
                        "mechanic_updates": ([dict(item) for item in v7_coaching["mechanics"]]
                                              if v7_coaching else []),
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
                    "strategy": ({"decision": v7_coaching["decision"],
                        "approach": (strategy_selection or {}).get("approach", ""),
                        "expected_outcomes": v7_coaching["expected_outcomes"],
                        "reassessment_conditions": v7_coaching["reassessment_conditions"],
                        "action_combinations": v7_coaching["action_combinations"],
                        "execution_mode": v7_coaching["execution_mode"],
                        "controller_requested": v7_coaching["execution_mode"] == "controller",
                        "addressed_objective_id": addressed_objective_id or None,
                        "confidence": v7_coaching["confidence"]} if v7_coaching else None),
                    },
                }
                if strategy_selection is not None:
                    selected_id = strategy_selection.get("addressed_objective_id")
                    model_for_selection = effective_objective_model
                    if (isinstance(selected_id, str) and model_for_selection and
                            selected_id in {item["id"] for item in model_for_selection.get("intermediate", ())}):
                        selected_model = select_current_objective(model_for_selection, selected_id)
                        staged_update["objective_model"] = selected_model
                        staged_update["scene_state"]["addressed_objective_id"] = selected_id
                        selected_item = next(item for item in selected_model["intermediate"]
                                             if item["id"] == selected_id)
                        staged_update["scene_state"]["sub_objective"] = selected_item["claim"]["text"]
                    staged_update["scene_state"]["strategy"]["execution_mechanism"] = (
                        strategy_selection["execution_mechanism"])
                if program_definition is not None:
                    staged_update["program_definition"] = program_definition
                if reusable_behavior is not None:
                    staged_update["reusable_behavior"] = reusable_behavior
                if request.request_type == "controller_development":
                    staged_update["program_definition"] = program_definition
                    staged_update["reusable_behavior"] = reusable_behavior
                if self.response_mode in V81_MINIMAL_MODES:
                    staged_update["minimal_coaching"] = {
                        "situation": v7_coaching["situation"],
                        "goal": v7_coaching["objective"],
                        "preferred_actions": list(v7_coaching["preferred_actions"]),
                        "ineffective_actions": list(v7_coaching["ineffective_actions"]),
                    }
                if mechanics_hypotheses:
                    staged_update["mechanics_hypotheses"] = mechanics_hypotheses
                if initial_mechanics_hypotheses:
                    staged_update["initial_mechanics_hypotheses"] = [
                        str(item)[:160] for item in initial_mechanics_hypotheses
                        if isinstance(item, str) and item.strip()][:3]
                if initial_approach:
                    staged_update["initial_approach"] = str(initial_approach)[:240]
                if invalidate_components:
                    staged_update["invalidate_components"] = invalidate_components
                    staged_update["invalidation_reasons"] = invalidation_reasons
                if self.response_mode == "v8.1f-coaching" and v7_coaching["mechanics"]:
                    staged_update["persistent_knowledge"]["mechanic_updates"] = [
                        *staged_update["persistent_knowledge"].get("mechanic_updates", []),
                        *v7_coaching["mechanics"]]
                if self.response_mode in {"v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES} and objective_model is not None:
                    staged_update["objective_model"] = objective_model
                    staged_update["scene_state"]["addressed_objective_id"] = addressed_objective_id or "primary"
                if (self.response_mode == "v8.1-coaching" or self.response_mode in V81_MINIMAL_MODES) and visual_findings:
                    staged_update["visual_findings"] = visual_findings
                current_recovery_state = self.lifecycle_manager.recovery_context_state
                lifecycle_findings_support_intent = any(
                    item.get("kind") == "lifecycle" and
                    normalize_lifecycle_label(item.get("label")) == current_recovery_state and
                    item.get("associated_action")
                    for item in visual_findings)
                if request.request_type == "lifecycle_recovery" and (
                        lifecycle_recovery_intent or lifecycle_findings_support_intent):
                    staged_update["lifecycle_recovery_intent"] = True
                if progress_indicators:
                    staged_update["progress_indicators"] = [asdict(item) for item in progress_indicators]
                if visual_entity_descriptions:
                    staged_update["visual_entity_descriptions"] = [asdict(item) for item in visual_entity_descriptions]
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
                if self.response_mode in {"v5.1-structured", "v6-structured", "compact-structured", *V7_RESPONSE_MODES}:
                    applicability_conditions = response["program"]["conditions"]
                    guidance_candidate_ids = tuple(dict.fromkeys((*preferred, *ineffective,
                        *(item for group in (v7_coaching or {}).get("action_combinations", ())
                          for item in group))))
                if self.response_mode in {"v6-structured", *V7_RESPONSE_MODES}:
                    controller = response["controller"]
                    if response_mode == "controller":
                        generated_controller = GeneratedControllerSpec(
                            source=controller["source"], objective=controller["objective"],
                            mechanics=tuple(controller["mechanics"]),
                            applicability=controller["applicability"],
                            expected_progress=tuple(controller["expected_progress"]),
                            termination_conditions=tuple(controller["termination_conditions"]),
                            handoff_conditions=tuple(controller["handoff_conditions"]),
                            max_age_s=float(controller["max_age_s"]),
                            max_lifetime_s=float(controller["max_lifetime_s"]),
                            scene_dependent=controller["scene_dependent"],
                            conditions=dict(controller["conditions"]),
                            ongoing_conditions=dict(controller["ongoing_conditions"]),
                        )
                        applicability = generated_controller.applicability
                        applicability_conditions = {
                            "activation": dict(controller["conditions"]),
                            "ongoing": dict(controller["ongoing_conditions"]),
                        }
                        max_program_age_s = generated_controller.max_age_s
                        program_source = None
                        scene_dependent = generated_controller.scene_dependent
                        self.metrics["controllers_generated"] += 1
                        self.metrics["controller_sources"].append({
                            "controller_id": None,
                            "request_id": request.request_id,
                            "source": generated_controller.source,
                            "objective": generated_controller.objective,
                            "mechanics": list(generated_controller.mechanics),
                            "applicability": generated_controller.applicability,
                            "expected_progress": list(generated_controller.expected_progress),
                        })
                if request.request_type == "objective_understanding":
                    validation_completed = time.monotonic()
                    validation_event = {
                        "request_id": request.request_id,
                        "observation_id": request.observation_id,
                        "valid_objective": objective_model is not None,
                        "validation_latency_s": max(0.0,
                            validation_completed - objective_validation_started),
                        "validation_completed_at_monotonic_s": validation_completed,
                    }
                    self.metrics.setdefault("objective_validation_events", []).append(
                        validation_event)
                    del self.metrics["objective_validation_events"][:-32]
                    if trace_writer is not None:
                        trace_writer.emit("capability.objective_validation_completed",
                            validation_event, elapsed_s=observation.t,
                            correlations={"request_id": request.request_id,
                                "observation_id": request.observation_id}, critical=True)
                self.metrics["structured_response_valid"] += 1
            elif self.response_mode == "macro-first":
                response_mode, guidance, program_source, scene_dependent, response_reason = parse_macro_first_response(decision.note)
                requested_response_mode = response_mode
            elif self.response_mode == "native-qwen":
                guidance = StrategicGuidance(
                    scene_interpretation="native model action",
                    immediate_objective="act on the current game screen",
                    rationale="native Game2Player action response",
                    scene_dependent=True,
                )
                program_source = None
                scene_dependent = True
                response_mode = "native-qwen"
                requested_response_mode = response_mode
            else:
                guidance, program_source, scene_dependent = parse_strategic_response(decision.note)
        except (ValueError, TypeError, json.JSONDecodeError):
            self.metrics["proposal_parsing_failures"] += 1
            raise
        immediate = None
        if request.lifecycle_state not in (None, "active") and (self.response_mode == "v8.1-coaching" or (self.response_mode in V81_MINIMAL_MODES and request.request_type == "lifecycle_recovery")):
            for finding in visual_findings:
                if (finding["kind"] == "lifecycle" and finding["label"] in {
                        request.lifecycle_state, "uncertain"} and finding["confidence"] >= .8
                        and finding.get("associated_action")):
                    immediate = self.lifecycle_manager._typed_action(finding["associated_action"],
                        finding["region"], controls=allowed_visual_keys, lifecycle=set(),
                        allow_mouse=bool(getattr(public_controls, "allow_clicks", True)),
                        viewport=(self._game.width, self._game.height))
                    if immediate:
                        break
        if immediate is None and decision.plan.actions:
            normalized = self._contract.normalize(decision.plan.actions)
            if normalized.actions and normalized.actions[0].get("action") != "wait":
                immediate = normalized.actions[0]
                if self.response_mode == "native-qwen":
                    self.metrics["native_actions_proposed"] += 1
        native_action_age_s = self.immediate_max_age_s
        native_conditions: dict[str, Any] = {}
        if self.response_mode == "native-qwen" and immediate is not None:
            # Native keyboard decisions are strategic inputs that may remain useful
            # across slow local inference only while the episode scene is stable.
            # Pointer actions remain tightly bound to their source screenshot.
            coordinate_action = immediate.get("action") in {"click", "click_hold", "mouse_move", "drag"}
            native_action_age_s = (self.immediate_max_age_s if coordinate_action else
                                   min(self.guidance_max_age_s, 30.0))
            native_conditions = {"scene_id": request.source_scene_id}
            if coordinate_action:
                native_conditions["screenshot_similarity_max_distance"] = 0.12
        action_program: CompiledActionProgram | None = None
        macro_id: str | None = None
        macro_compile_error: str | None = None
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
                if self.response_mode in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES}:
                    if macro_contract_error:
                        raise ActionProgramError(macro_contract_error)
                    self._register_macro_compilation_attempt(macro_id, None)
                    action_program = compile_typed_macro(
                        typed_macro_commands, self._macro_runtime_constraints(),
                        scene_dependent=scene_dependent)
                else:
                    compile_source = (normalize_provider_program(program_source,
                        max_horizon_s=self.macro_horizon_s)
                        if self.response_mode in {"v5.1-structured", "v6-structured", "compact-structured", "v7-coaching"} else program_source)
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
                            max_program_age_s if self.response_mode == "v6-structured" else
                            effective_program_age_s if self.response_mode in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES} else
                            min(action_program.max_observation_age_s, max_program_age_s)))
                    if (self.response_mode in {"v5.1-structured", "v6-structured", *V7_RESPONSE_MODES} and
                            action_program.coordinate_sensitive and
                            (applicability_conditions.get("screenshot_similarity_max_distance") is None
                             if self.response_mode in {"v6-structured", *V7_RESPONSE_MODES} else
                             not (applicability_conditions.get("scene_id") or
                                  applicability_conditions.get("screenshot_similarity_max_distance") is not None))):
                        raise ActionProgramError(
                            "coordinate-sensitive V6 macros require screenshot applicability")
                if (action_program is not None and macro_id is not None and
                        self.response_mode in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES}):
                    self.metrics["macro_typed_compilation_successes"] += 1
                    self.metrics["macro_events"].append({"macro_id": macro_id,
                        "request_id": request.request_id, "state": "typed_compiled",
                        "duration_s": action_program.duration_s,
                        "action_count": len(action_program.actions)})
            except (ActionProgramError, TypeError, ValueError) as exc:
                self.metrics["macro_parse_failures"] += 1
                macro_compile_error = str(exc)[:300]
                if self.response_mode in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES} and not macro_contract_error:
                    failures = self.metrics["macro_failure_reasons"]
                    failures[macro_compile_error] = int(failures.get(macro_compile_error, 0)) + 1
                    stage_failures = self.metrics["macro_compilation_failure_reasons"]
                    stage_failures[macro_compile_error] = int(
                        stage_failures.get(macro_compile_error, 0)) + 1
                    self.metrics["macro_recent_failures"].append(macro_compile_error)
                    del self.metrics["macro_recent_failures"][:-32]
                self._record_rejection(f"macro_parse_error:{exc}")
                if response_mode == "macro":
                    response_mode = "cpu"
                    response_reason = "macro rejected; CPU coaching fallback"
                    if v7_coaching is not None:
                        v7_coaching["execution_mode"] = "cpu"
                    if staged_update is not None:
                        strategy_update = staged_update["scene_state"].get("strategy")
                        if strategy_update is not None:
                            strategy_update["execution_mode"] = "cpu"
        generated_runtime = None
        if generated_controller is not None:
            validation_started = time.monotonic()
            controller_id = f"generated:{uuid.uuid4().hex}"
            for source_record in reversed(self.metrics["controller_sources"]):
                if source_record.get("request_id") == request.request_id:
                    source_record["controller_id"] = controller_id
                    break
            try:
                validator = IsolatedControllerRuntime(
                    generated_controller.source, controller_id=controller_id,
                    decision_budget_s=self.controller_decision_budget_s,
                    cpu_limit=self.controller_cpu_limit,
                    memory_limit_mb=self.controller_memory_limit_mb)
                if self._harness_context is None:
                    raise RuntimeError("episode context unavailable for controller validation")
                validation_frames = controller_validation_sequence(observation, max_frames=3)
                smoke_results = await dry_run_controller(
                    validator, self._harness_context, validation_frames)
                await validator.close("smoke_validation_complete")
                await validator.wait_closed()
                # A second worker is the live instance. Smoke state and its unexecuted
                # output cannot leak into controller-local state or action history.
                generated_runtime = IsolatedControllerRuntime(
                    generated_controller.source, controller_id=controller_id,
                    decision_budget_s=self.controller_decision_budget_s,
                    cpu_limit=self.controller_cpu_limit,
                    memory_limit_mb=self.controller_memory_limit_mb)
                await generated_runtime.start(self._harness_context)
                self.metrics["controllers_validated"] += 1
                self.metrics["controller_events"].append({
                    "controller_id": controller_id, "request_id": request.request_id,
                    "state": "validated", "smoke_latency_s": round(time.monotonic() - validation_started, 6),
                    "smoke_action_count": sum(len(result.actions) for result in smoke_results),
                    "dry_run_observation_ids": [item.observation_id for item in validation_frames],
                    "dry_run_decision_count": len(smoke_results),
                    "dry_run_max_decision_latency_s": max(
                        (result.decision_latency_s for result in smoke_results), default=0.0),
                    "dry_run_stateful_replay": len(validation_frames) > 1,
                })
            except asyncio.CancelledError:
                if generated_runtime is not None:
                    await generated_runtime.close("inference_cancelled")
                    await generated_runtime.wait_closed()
                if "validator" in locals():
                    await validator.close("inference_cancelled")
                    await validator.wait_closed()
                raise
            except Exception as exc:
                if generated_runtime is not None:
                    await generated_runtime.close("validation_failed")
                    await generated_runtime.wait_closed()
                if "validator" in locals():
                    await validator.close("validation_failed")
                    await validator.wait_closed()
                self.metrics["controllers_rejected"] += 1
                self.metrics["controller_events"].append({
                    "controller_id": controller_id, "request_id": request.request_id,
                    "state": "rejected", "reason": f"{type(exc).__name__}: {exc}"[:500],
                    "validation_latency_s": round(time.monotonic() - validation_started, 6),
                })
                self._record_rejection("generated_controller_validation_failed")
                generated_runtime = None
                generated_controller = None
                response_mode = "cpu"
                response_reason = "generated controller rejected; autonomous CPU fallback"
            self.metrics["controller_generation_latency_s"].append(
                round(time.monotonic() - validation_started, 6))
        requested_response_mode = requested_response_mode or response_mode
        proposal_id = uuid.uuid4().hex
        proposal = StrategicProposal(
            request=request,
            plan=ActionPlan([immediate] if immediate else []),
            created_at_monotonic_s=max(started, time.monotonic()),
            usage=decision.usage or {}, rationale=guidance.rationale,
            max_observation_age_s=native_action_age_s,
            guidance=guidance, immediate_action=immediate,
            guidance_max_age_s=self.guidance_max_age_s,
            action_program=action_program,
            response_mode=response_mode,
            response_reason=response_reason,
            program_applicability=applicability or None,
            proposal_id=proposal_id,
            macro_id=macro_id,
            staged_strategic_update=staged_update,
            applicability_conditions=(native_conditions or applicability_conditions),
            context_fingerprint=request.source_scene_hash,
            guidance_candidate_ids=guidance_candidate_ids,
            generated_controller=generated_controller,
            generated_runtime=generated_runtime,
            controller_decision=response.get("controller_decision", "continue")
                if structured_mode and self.response_mode in {"v6-structured", *V7_RESPONSE_MODES} else "continue",
        )
        if macro_id:
            for event in self.metrics["macro_events"]:
                if event.get("macro_id") == macro_id and event.get("state") == "compilation_attempted":
                    event["proposal_id"] = proposal_id
        self.metrics["response_modes"][response_mode] = int(
            self.metrics["response_modes"].get(response_mode, 0)) + 1
        for name, selected in (("response_requested_modes", requested_response_mode),
                               ("response_selected_modes", response_mode)):
            counts = self.metrics.setdefault(name, {})
            counts[selected] = int(counts.get(selected, 0)) + 1
        self.metrics.setdefault("response_executed_modes", {}).setdefault("macro", 0)
        self.metrics["response_mode_events"].append({
            "request_id": request.request_id, "proposal_id": proposal_id,
            "requested_mode": requested_response_mode,
            "effective_mode": response_mode, "reason": response_reason,
            "selected_mode": response_mode, "executed_mode": None,
            "execution_owner": None, "executed_inputs": 0,
        })
        if macro_id:
            if action_program is not None:
                if self.response_mode not in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", *V81_MINIMAL_MODES}:
                    self.metrics["macro_events"].append({"macro_id": macro_id,
                        "proposal_id": proposal_id, "state": "compiled",
                        "reason": macro_compile_error})
                # V7.1 compilation is not successful until runtime input adaptation
                # and final duration validation complete in the benchmark runner.
            else:
                self._record_macro_terminal(
                    proposal,
                    state="validation_failed" if macro_contract_error else "compilation_failed",
                    reason=macro_compile_error or "macro compilation failed")
        return proposal

    async def cancel(self, request_id: str) -> None:
        """Cancel only the matching episode request; the CPU controller remains usable."""
        if self._task is not None and self._task_request_id == request_id:
            self._mark_inference_cancelled(request_id, "request cancelled by episode lifecycle")
            self._task.cancel()
            try:
                await self._task
            except (asyncio.CancelledError, Exception):
                pass
            self._task = None
            self._task_request_id = None
            self._task_request_type = None

    def _compatible(self, action: dict[str, Any], observation: HarnessObservation) -> bool:
        try:
            controls = getattr(getattr(self._game, "player", None), "controls", None)
            width = int((observation.public_info or {}).get("width", getattr(self._game, "width", 1280)))
            height = int((observation.public_info or {}).get("height", getattr(self._game, "height", 720)))
            normalized = validate_competition_actions(
                [action], allowed_keys=getattr(controls, "allowed_keys", None),
                lifecycle_keys=getattr(controls, "lifecycle_keys", ()),
                allow_clicks=bool(getattr(controls, "allow_clicks", True)),
                viewport=(width, height)).actions[0]
        except (ValueError, IndexError):
            return False
        # Limit keyboard proposals to documented controls when a list is available.
        controls = getattr(getattr(self._game, "player", None), "controls", None)
        allowed = set(getattr(controls, "allowed_keys", ()) or ())
        if normalized.get("action") in {"click", "click_hold", "drag", "scroll"} and not bool(getattr(controls, "allow_clicks", True)):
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
        await self._stop_generated_controller(reason)

    async def _stop_generated_controller(self, reason: str) -> None:
        runtime = self._active_generated_runtime
        if runtime is None:
            return
        started = self._active_generated_started_s
        # Revoke the proposal source before starting cleanup so no racing worker
        # result can regain action authority.
        self._active_generated_runtime = None
        self._active_generated_spec = None
        self._active_generated_started_s = None
        self._active_generated_scene_id = None
        self._active_generated_proposal = None
        store = getattr(self, "_ram_screenshot_store", None)
        if store is not None and self._active_controller_screenshot_owner:
            store.release(self._active_controller_screenshot_owner)
        self._active_controller_screenshot_owner = None
        await runtime.close(reason)
        ended = runtime.terminated_at_monotonic_s or time.monotonic()
        owned = max(0.0, ended - started) if started is not None else 0.0
        self.metrics["controller_ownership_s"] += owned
        self.metrics["controller_lifetime_s"].append(round(owned, 6))
        self.metrics["controllers_terminated"] += 1
        self.metrics["controller_handoff_reasons"][reason] = int(
            self.metrics["controller_handoff_reasons"].get(reason, 0)) + 1
        self.metrics["controller_events"].append({
            "controller_id": runtime.controller_id, "state": "terminated",
            "reason": reason, "runtime_termination_reason": runtime.termination_reason,
            "owned_duration_s": round(owned, 6),
            "started_at_monotonic_s": started,
            "terminated_at_monotonic_s": ended,
        })
        outcome = self.execution_progress_tracker.finish(runtime.controller_id,
            state="interrupted" if reason not in {"completed", "objective_reached",
                "objective_condition_completed"} else "completed",
            reason=reason)
        if outcome is not None:
            self.metrics["execution_objectives"].append({"state": "terminal", "program": outcome.to_dict()})
        if runtime._cleanup_task is not None:
            self._cleanup_tasks.add(runtime._cleanup_task)
            self._cleanup_runtimes.add(runtime)
            runtime._cleanup_task.add_done_callback(self._cleanup_tasks.discard)

    async def _close_generated_runtime(self, runtime: IsolatedControllerRuntime,
                                       reason: str) -> None:
        await runtime.close(reason)
        if runtime._cleanup_task is not None:
            self._cleanup_tasks.add(runtime._cleanup_task)
            self._cleanup_runtimes.add(runtime)
            runtime._cleanup_task.add_done_callback(self._cleanup_tasks.discard)

    async def _discard_pending_activation(self, reason: str) -> None:
        pending = self._pending_controller_activation
        self._pending_controller_activation = None
        if pending is None:
            return
        _, runtime, _, task = pending
        if not task.done():
            task.cancel()
            results = await asyncio.gather(task, return_exceptions=True)
            for result in results:
                if isinstance(result, BaseException) and not isinstance(result, asyncio.CancelledError):
                    logger.error("Controller activation task failed during cancellation: %s: %s",
                                 type(result).__name__, result,
                                 exc_info=(type(result), result, result.__traceback__))
                    self.metrics.setdefault("background_task_failures", []).append({
                        "stage": "controller_activation_cancel",
                        "error": f"{type(result).__name__}: {result}"})
        await self._close_generated_runtime(runtime, reason)

    async def _queue_controller_replacement(
        self, proposal: StrategicProposal, observation: HarnessObservation,
        scene_id: str,
    ) -> str | None:
        """Validate before superseding pending work, then validate again after cleanup."""
        reason = self._replacement_directive_rejection(proposal, observation, scene_id)
        if reason is not None:
            return reason
        await self._discard_pending_activation("superseded_by_replacement")
        reason = self._replacement_directive_rejection(proposal, observation, scene_id)
        if reason is not None:
            return reason
        runtime = proposal.generated_runtime
        assert runtime is not None
        # Initialization is staged off the decision path. The current owner stays
        # active until initialization and the activation-time checks both succeed.
        activation_task = asyncio.create_task(runtime.initialize(observation))
        self._pending_controller_activation = (
            proposal.generated_controller, runtime, proposal, activation_task)
        return None

    async def _finish_pending_activation(self, observation: HarnessObservation,
                                         scene_id: str) -> bool:
        pending = self._pending_controller_activation
        if pending is None or not pending[3].done():
            return False
        spec, runtime, proposal, task = pending
        self._pending_controller_activation = None
        try:
            task.result()
        except Exception as exc:
            await self._close_generated_runtime(runtime, "activation_initialization_failed")
            self.metrics["controllers_rejected"] += 1
            self.metrics["controller_events"].append({
                "controller_id": runtime.controller_id, "proposal_id": proposal.proposal_id,
                "state": "rejected", "reason": f"{type(exc).__name__}: {exc}"[:300],
                "preserved_controller_id": (self._active_generated_runtime.controller_id
                    if self._active_generated_runtime else None),
            })
            return False
        rejection = self._replacement_directive_rejection(proposal, observation, scene_id)
        if rejection is not None:
            await self._close_generated_runtime(runtime, "activation_context_expired")
            self.metrics["controllers_rejected"] += 1
            self.metrics["controller_directives_rejected"] += 1
            self.metrics["controller_events"].append({
                "controller_id": runtime.controller_id, "proposal_id": proposal.proposal_id,
                                 "request_id": getattr(proposal.request, "request_id", None),
                "state": "rejected", "directive": "replace", "reason": rejection,
                "preserved_controller_id": (self._active_generated_runtime.controller_id
                    if self._active_generated_runtime else None),
            })
            self._record_rejection(f"controller_replacement_activation_{rejection}")
            return False
        if self._active_generated_runtime is not None:
            await self._stop_generated_controller("replaced_by_new_controller")
        self._active_generated_runtime = runtime
        self._active_generated_spec = spec
        self._active_generated_started_s = time.monotonic()
        self._active_generated_scene_id = scene_id
        self._active_generated_proposal = proposal
        screenshot_store = getattr(self, "_ram_screenshot_store", None)
        source_screenshot = proposal.request.source_screenshot_path
        if screenshot_store is not None and source_screenshot and screenshot_store.has(Path(source_screenshot)):
            owner = f"controller:{runtime.controller_id}"
            screenshot_store.pin((Path(source_screenshot),), owner)
            self._active_controller_screenshot_owner = owner
        definition = (proposal.staged_strategic_update or {}).get("program_definition", {})
        self.execution_progress_tracker.start(runtime.controller_id,
            execution_type="generated_controller",
            objective=(definition.get("objective") or spec.objective),
            expected_progress=(definition.get("expected_progress") or spec.expected_progress),
            applicability={**definition.get("applicability", {}),
                           "scene_ids": definition.get("applicability", {}).get("scene_ids", [scene_id])},
            completion_condition=definition.get("completion_condition"),
            failure_condition=definition.get("failure_condition"),
            timestamp_s=self._active_generated_started_s,
            max_repetitions=0, duration_budget_s=spec.max_lifetime_s)
        self.metrics["controllers_activated"] += 1
        self.metrics["controller_events"].append({
            "controller_id": runtime.controller_id, "proposal_id": proposal.proposal_id,
            "state": "activated", "observation_id": observation.observation_id,
            "at_monotonic_s": self._active_generated_started_s,
            "age_s": self._active_generated_started_s - proposal.request.observation_monotonic_s,
            "max_age_s": spec.max_age_s,
        })
        return True

    async def _drain_runtime_cleanup(self) -> None:
        runtimes = tuple(self._cleanup_runtimes)
        tasks = tuple(task for task in self._cleanup_tasks if not task.done())
        if tasks:
            _, pending = await asyncio.wait(tasks, timeout=5.0)
            if pending:
                self.metrics.setdefault("runtime_cleanup_timeouts", 0)
                self.metrics["runtime_cleanup_timeouts"] += len(pending)
                for runtime in runtimes:
                    if runtime._cleanup_task in pending:
                        await runtime.force_cleanup()
                _, still_pending = await asyncio.wait(pending, timeout=2.0)
                if still_pending:
                    for task in still_pending:
                        task.cancel()
                    results = await asyncio.gather(*still_pending, return_exceptions=True)
                    for task, result in zip(still_pending, results):
                        if isinstance(result, BaseException) and not isinstance(result, asyncio.CancelledError):
                            logger.error("Controller cleanup task failed after cancellation (%s): %s: %s",
                                         task.get_name(), type(result).__name__, result,
                                         exc_info=(type(result), result, result.__traceback__))
        for runtime in runtimes:
            status = getattr(runtime, "cleanup_status", "not_started")
            errors = list(getattr(runtime, "cleanup_errors", ()))
            self.metrics["controller_events"].append({
                "controller_id": runtime.controller_id,
                "state": "cleanup_finished", "cleanup_status": status,
                "cleanup_forced": bool(getattr(runtime, "cleanup_forced", False)),
                "container_absence_verified": getattr(runtime, "container_absence_verified", None),
                "docker_rm_client_returncodes": list(
                    getattr(runtime, "docker_rm_client_returncodes", ())),
                "cleanup_errors": errors,
                "terminated_at_monotonic_s": runtime.terminated_at_monotonic_s,
                "cleanup_finished_monotonic_s": getattr(
                    runtime, "cleanup_finished_monotonic_s", None),
            })
        self._cleanup_runtimes.clear()

    def discard_pending_outcome(self) -> None:
        self.explorer.discard_pending_outcome()

    def _mark_inference_cancelled(self, request_id: str, reason: str) -> None:
        terminal = {"completed", "parsing_failed", "timed_out", "failed", "cancelled"}
        if not request_id or any(
                event.get("request_id") == request_id and event.get("state") in terminal
                for event in self.metrics["inference_events"]):
            return
        self.metrics["inference_requests_cancelled"] += 1
        request = next((event for event in reversed(self.metrics.get("inference_events", ()))
            if event.get("request_id") == request_id and event.get("request_type")), None)
        cancelled = {
            "request_id": request_id, "state": "cancelled", "reason": reason,
            "failure_class": classify_inference_failure(state="cancelled", reason=reason),
            "at_monotonic_s": time.monotonic(),
        }
        if request:
            for key in ("episode_id", "observation_id", "scene_id", "request_type"):
                if request.get(key) is not None:
                    cancelled[key] = request[key]
        self.metrics["inference_events"].append(cancelled)
        self.metrics.setdefault("model_response_events", []).append(dict(cancelled))
        writer = getattr(self, "trace_writer", None)
        if writer is not None:
            writer.emit("model.response", cancelled,
                elapsed_s=None, correlations={"request_id": request_id,
                    **({"observation_id": request["observation_id"]} if request and request.get("observation_id") else {})},
                critical=True)
        self._record_capability_request_outcome(request_id,
            request.get("request_type") if request else None,
            "cancelled", reason)

    def _record_capability_request_outcome(self, request_id: str | None,
            request_type: str | None, outcome: str, reason: str | None = None,
            proposal_id: str | None = None) -> None:
        """Persist exactly one terminal outcome for each typed strategic request."""
        if not request_id or not request_type:
            return
        history = self.metrics.setdefault("strategic_request_outcomes", {}).setdefault(
            request_type, [])
        if any(row.get("request_id") == request_id for row in history):
            return
        row = {"request_id": request_id, "request_type": request_type,
            "outcome": outcome, "reason": (reason or "")[:300],
            "at_monotonic_s": time.monotonic()}
        if proposal_id:
            row["proposal_id"] = proposal_id
        history.append(row)
        del history[:-32]
        writer = getattr(self, "trace_writer", None)
        if writer is not None:
            writer.emit("capability.request_outcome", row,
                correlations={"request_id": request_id,
                    **({"proposal_id": proposal_id} if proposal_id else {})},
                critical=True)

    async def finish_episode(self) -> None:
        """Cancel unfinished reasoning at the episode boundary and reconcile IDs."""
        await self.tactical_worker.finish_episode()
        self.metrics["tactical"] = self.tactical_worker.metrics
        task = self._task
        request_id = self._task_request_id
        if task is not None and task.done():
            proposal = self._collect_completed()
            if proposal is not None:
                self.metrics["proposals_rejected"] += 1
                self.metrics["proposal_events"].append({"proposal_id": proposal.proposal_id,
                    "request_id": proposal.request.request_id,
                    "state": "episode_ended_before_arbitration"})
                self.metrics["last_episode_guidance"] = (
                    proposal.guidance.immediate_objective if proposal.guidance else None)
                if proposal.action_program is not None:
                    self._record_macro_terminal(
                        proposal, state="rejected", reason="episode_ended_before_arbitration")
        elif task is not None:
            await self.cancel(request_id or "")

        # A request without a retained task can no longer be consumed. Give it an
        # explicit terminal state so it cannot be mistaken for a live next-episode result.
        terminal = {"completed", "parsing_failed", "timed_out", "failed", "cancelled"}
        latest_by_id = {}
        for event in self.metrics["inference_events"]:
            rid = event.get("request_id")
            if rid:
                latest_by_id[rid] = event
        for rid, event in latest_by_id.items():
            if event.get("state") in {"scheduled", "submitted"} and event.get("state") not in terminal:
                self._mark_inference_cancelled(rid,
                    "episode cleanup discarded an unfinished request")

        self._task = None
        self._task_request_id = None
        self._task_request_type = None
        if self._proposal and self._proposal.generated_runtime is not None and (
                self._proposal.generated_runtime is not self._active_generated_runtime):
            await self._close_generated_runtime(self._proposal.generated_runtime, "episode_end_before_activation")
        await self._discard_pending_activation("episode_end")
        await self._stop_generated_controller("episode_end")
        await self._drain_runtime_cleanup()
        if self._proposal is not None:
            self._release_screenshot_lease(self._proposal.proposal_id)
            self._proposal = None
        for proposal_id in tuple(self._screenshot_lease_owners):
            self._release_screenshot_lease(proposal_id)

        macro_terminal = MACRO_TERMINAL_STATES
        macro_ids = {event.get("macro_id") for event in self.metrics["macro_events"]
                     if event.get("state") == "generated" and event.get("macro_id")}
        terminal_macro_ids = {event.get("macro_id") for event in self.metrics["macro_events"]
                              if event.get("state") in macro_terminal and event.get("macro_id")}
        for macro_id in macro_ids - terminal_macro_ids:
            self._record_macro_terminal(
                state="rejected", macro_id=macro_id,
                reason="episode ended without executor terminal event")
        self.metrics["telemetry_reconciliation"] = reconcile_lifecycle_metrics(self.metrics)

    async def close(self) -> None:
        self._closed = True
        if self._task is not None:
            await self.cancel(self._task_request_id or "")
        if self._proposal and self._proposal.generated_runtime is not None and (
                self._proposal.generated_runtime is not self._active_generated_runtime):
            await self._close_generated_runtime(self._proposal.generated_runtime, "harness_closed")
        await self._discard_pending_activation("harness_closed")
        await self._stop_generated_controller("harness_closed")
        await self._drain_runtime_cleanup()
        await self.vlm.close()
        await self.explorer.close()
        if self.entity_worker is not None:
            self.entity_worker.close()
        if self.spatial_worker is not None:
            await asyncio.to_thread(self.spatial_worker.close)
        await self.tactical_worker.close()


__all__ = ["HybridHarness", "parse_guidance", "GUIDANCE_MAX_AGE_S", "IMMEDIATE_MAX_AGE_S",
           "V6_RESPONSE_SCHEMA", "validate_v6_response"]
