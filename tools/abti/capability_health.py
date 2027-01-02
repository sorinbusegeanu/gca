"""Version-independent capability catalogue and trace-backed health assessment."""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Any, Iterable, Mapping


@dataclass(frozen=True, slots=True)
class CapabilityDefinition:
    capability_id: str
    name: str
    config_key: str | None
    always_enabled: bool = False


# Keep this catalogue independent of benchmark/version labels. New capabilities
# should add both a stable catalogue row and trace selectors below.
CAPABILITY_CATALOGUE: tuple[CapabilityDefinition, ...] = (
    CapabilityDefinition("runtime_initialization", "Runtime initialization", None, True),
    CapabilityDefinition("cpu_exploration_action_execution", "CPU exploration and action execution", None, True),
    CapabilityDefinition("visual_capture_processing", "Visual capture and processing", None, True),
    CapabilityDefinition("lifecycle_recognition_recovery", "Lifecycle recognition and recovery", None, True),
    CapabilityDefinition("strategic_llm_scheduling_guidance", "Strategic LLM scheduling and guidance", "slow_llm"),
    CapabilityDefinition("entity_discovery", "Entity discovery", "entity_discovery"),
    CapabilityDefinition("async_visual_semantic_observation", "Asynchronous visual semantic observation", "entity_discovery"),
    CapabilityDefinition("entity_tracking", "Entity tracking", "entity_tracking"),
    CapabilityDefinition("dynamic_cpu_candidate_generation", "Dynamic CPU candidate generation", "dynamic_cpu_candidates"),
    CapabilityDefinition("objective_understanding", "Objective understanding", "objective_understanding"),
    CapabilityDefinition("objective_indicator_extraction", "Objective indicator extraction", "objective_indicator_extraction"),
    CapabilityDefinition("objective_reward_learning", "Objective reward learning", "objective_reward_learning"),
    CapabilityDefinition("semantic_learning", "Semantic learning", "semantic_learning"),
    CapabilityDefinition("reusable_behaviors", "Reusable behaviours", "reusable_behaviors"),
    CapabilityDefinition("productive_persistence", "Productive persistence", "productive_persistence"),
    CapabilityDefinition("mechanics_discovery_experimentation", "Mechanics discovery and experimentation", "mechanics_experiments"),
    CapabilityDefinition("tactical_inference", "Tactical inference", "tactical_vlm"),
    CapabilityDefinition("adaptive_tactical_visual_input", "Adaptive tactical visual input", "adaptive_visual_input"),
    CapabilityDefinition("local_evaluator_scoring", "Local evaluator scoring", "local_evaluator"),
    CapabilityDefinition("player_identification_input_movement", "Grounded player identity and fresh position", "spatial_world_model"),
    CapabilityDefinition("camera_movement_estimation_compensation", "Camera movement estimation and compensation", "spatial_world_model"),
    CapabilityDefinition("entity_velocity_trajectory_prediction", "Entity velocity and trajectory prediction", "spatial_world_model"),
    CapabilityDefinition("predictive_interception_collision_avoidance", "Predictive interception and collision avoidance", "spatial_world_model"),
    CapabilityDefinition("spatial_world_model_resource_navigation", "Spatial world modelling and resource-aware navigation", "spatial_world_model"),
    CapabilityDefinition("spatial_frontier_exploration", "Evidence-bounded frontier exploration", "spatial_world_model"),
    CapabilityDefinition("verified_route_step_feedback", "Verified route-step execution feedback", "spatial_world_model"),
    CapabilityDefinition("multi_frame_strategic_visual_context", "Multi-frame strategic visual context", "temporal_memory"),
    CapabilityDefinition("autonomous_cpu_object_discovery", "Autonomous CPU object discovery and tracking", "autonomous_object_discovery"),
    CapabilityDefinition("adaptive_spatial_motion_model", "Adaptive motion estimation and confirmed movement-effect learning", "robust_spatial_correlation"),
    CapabilityDefinition("visual_navigation_reconstruction", "Screenshot-based navigation grid reconstruction", "visual_navigation_reconstruction"),
    CapabilityDefinition("short_horizon_spatial_control", "Short-horizon multi-threat spatial control", "spatial_control_primitives"),
    CapabilityDefinition("standalone_lumine_inference", "Standalone Lumine inference", "lumine2"),
    CapabilityDefinition("lumine_dynamic_prompt_composition", "Lumine dynamic public-metadata prompt composition", "lumine2"),
    CapabilityDefinition("lumine_action_execution", "Lumine validated physical input execution", "lumine2"),
    CapabilityDefinition("lumine_cpu_visual_monitoring", "CPU visual monitoring alongside Lumine gameplay", "lumine2-cpu"),
    CapabilityDefinition("lumine_cpu_action_arbitration", "Continuous CPU selection with direct execution of fresh grounded Lumine proposals", "lumine2-cpu"),
    CapabilityDefinition("lumine_cpu_verified_recovery", "Evidence-gated CPU recovery takeover", "lumine2-cpu"),
    CapabilityDefinition("gamescaling_async_proposals", "Asynchronous GameScaling vLLM action proposals", "gamescaling"),
    CapabilityDefinition("gamescaling_execution_history", "Confirmed screenshot and executed-action history sent to GameScaling", "gamescaling"),
    CapabilityDefinition("gamescaling_cpu_arbitration", "Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals", "gamescaling"),
    CapabilityDefinition("gcastarter_qwen_inference", "Structured JSON actions from the Qwen Starter inference endpoint", "gcastarter_qwen"),
    CapabilityDefinition("gcastarter_qwen_arbitration", "Fresh grounded Qwen actions selected over the GCA Starter explorer", "gcastarter_qwen"),
    CapabilityDefinition("gcastarter_qwen_execution_history", "Confirmed screenshot and executed-action history sent to Qwen", "gcastarter_qwen"),
    CapabilityDefinition("gcastarter_model_inference", "Asynchronous proposals from the configured GCA Starter inference backend", "gcastarter"),
    CapabilityDefinition("gcastarter_model_arbitration", "Fresh grounded GCA Starter model proposals selected over the CPU explorer", "gcastarter"),
    CapabilityDefinition("gcastarter_model_execution_history", "Confirmed screenshot and action history sent to the GCA Starter model backend", "gcastarter"),
    CapabilityDefinition("gcastarter_strategic_script_queue", "Strategic recommendations integrated into CPU explorer arbitration", "gcastarter_architecture"),
    CapabilityDefinition("visual_behaviour_strategy", "Structured visual identity, controls and persistent behaviour guidance", "gcastarter_architecture"),
    CapabilityDefinition("visual_behaviour_perception", "CPU localization of the player and matching behaviour targets", "gcastarter_architecture"),
    CapabilityDefinition("visual_behaviour_execution", "UCB selection influenced by current visual guidance, with verified execution feedback", "gcastarter_architecture"),
    CapabilityDefinition("gcastarter_semantic_visual_grounding", "Screenshot-bound visual candidate annotation, semantic identification and learned appearance tracking", "gcastarter_architecture"),
    CapabilityDefinition("gcastarter_named_native_actions", "Strategic named actions validated and dispatched through native CPU controls", "gcastarter_architecture"),
    CapabilityDefinition("gcav4_tesseract_lifecycle", "Asynchronous Tesseract recognition of current start and restart screens", "gcav4_lifecycle_ocr"),
    CapabilityDefinition("gcastarter_target_oriented_cpu_navigation", "V4 reactive, graph-routed, and frontier target navigation", "gcastarter_architecture"),
    CapabilityDefinition("gcastarter_strategic_recovery_assistance", "Strategic recovery actions grounded and executed by StartRestart", "gcastarter_architecture"),
    CapabilityDefinition("gcastarter_training_memory_consolidation", "Training-only consolidation of transferable strategic advice", "gcastarter_training_memory"),
    CapabilityDefinition("gcastarter_agent57_strategy_selection", "Opt-in score-driven GCA Starter strategy selection", "use_agent57"),
    CapabilityDefinition("gcastarter_visible_score_feedback", "Asynchronous visible-score extraction and strategy reward feedback", "use_agent57"),
    CapabilityDefinition("gcastarter_debug_evidence", "Optional correlated GCA Starter debug evidence capture", "gcastarter_debug"),
    CapabilityDefinition("gcastarter_ppocr_service", "Asynchronous PP-OCRv5 extraction using CUDA when available, with CPU fallback", "gcastarter_ppocr_enabled"),
    CapabilityDefinition("gcastarter_strategic_llm_measurements", "Source-correlated V6 strategic LLM score, resource and visible failure measurements", "gcastarter_architecture"),
    CapabilityDefinition("gcav4_policy_stage_execution", "V4 native execution of a strategic policy stage", "gcav4_strategic_prompt"),
    CapabilityDefinition("gcav4_selective_perception", "V4 descriptor processing for active gameplay requirements", "gcastarter_architecture"),
    CapabilityDefinition("gcav4_hierarchical_action_learning", "V4 reuse of verified action rewards across learning contexts", "gcav4_architecture_variant"),
    CapabilityDefinition("gcav4_graph_navigation_recovery", "V4 graph construction and route output for blocked spatial behaviour", "gcav4_architecture_variant"),
    CapabilityDefinition("gcav4_objective_indicator_discovery", "V9 discovers and registers objective indicators", "gcav4_strategic_prompt"),
    CapabilityDefinition("gcav4_recovery_dialogue", "V9 strategic exchange during prolonged recovery", "gcav4_strategic_prompt"),
    CapabilityDefinition("gcav4_prompt_preservation", "V9 prompt compaction retains strategic memory", "gcav4_strategic_prompt"),
    CapabilityDefinition("gcav4_execution_feedback", "V9 source-bound native execution feedback", "gcav4_strategic_prompt"),
    CapabilityDefinition("gcav4_stagnation_reassessment", "V9 requests reassessment of stalled tactics", "gcav4_strategic_prompt"),
    CapabilityDefinition("gcav4_failure_memory", "V9 retains observed failed tactics", "gcav4_strategic_prompt"),
    CapabilityDefinition("gcav4_policy_validation_feedback", "V9 delivers structured policy rejections after applying valid updates", "gcav4_strategic_prompt"),
    CapabilityDefinition("gcav4_objective_semantics", "V9 grounds objective semantics in public gameplay evidence", "gcav4_strategic_prompt"),
    CapabilityDefinition("gcav4_fresh_visual_grounding", "V9 localizes a player with current executable visual evidence", "gcav4_strategic_prompt"),
    CapabilityDefinition("gcastarter_objective_indicator_change_logging", "Source-correlated changes in valid strategic resource indicator values with overlapping executed scripts", "gcastarter_architecture"),
    CapabilityDefinition("gcastarter_objective_reward_learning", "Normalized objective rewards credited to verified GCA Starter executions", "gcastarter_architecture"),
    CapabilityDefinition("gcastarter_gameplay_failure_feedback", "Visible gameplay failure messages correlated with completed executions and applied to CPU action learning", "gcastarter_architecture"),
    CapabilityDefinition("gcastarter_gameplay_outcome_assessment", "Debug-only strategic assessment of executed script outcomes against physical and visual evidence", "gcastarter_debug"),
)

_V4_ARCHITECTURAL_CAPABILITIES = {
    "gcav4_policy_stage_execution", "gcav4_selective_perception",
    "gcav4_hierarchical_action_learning", "gcav4_graph_navigation_recovery",
}

_V9_DIALOGUE_CAPABILITIES = {
    "gcav4_recovery_dialogue", "gcav4_prompt_preservation", "gcav4_execution_feedback",
    "gcav4_stagnation_reassessment", "gcav4_failure_memory",
    "gcav4_policy_validation_feedback", "gcav4_objective_semantics",
    "gcav4_fresh_visual_grounding",
}


def _v9_dialogue_evidence(kind, payload, capability_id, boundary):
    state = payload.get("state")
    submitted = kind == "model.request.created"
    execution = kind == "gcav4.strategic_execution_feedback"
    stagnation = kind == "gcav4.strategic_stagnation"
    if capability_id == "gcav4_policy_validation_feedback":
        rejected = (kind == "gca_v4.strategy" and state == "completed" and
            bool(payload.get("object_rejections")))
        return {"opportunity": rejected, "activation": rejected,
            "success": submitted and _integer(payload.get("prepared_policy_rejections")) > 0,
            "error": False}[boundary]
    if capability_id == "gcav4_objective_semantics":
        definitions = payload.get("objective_indicators") or ()
        validated = kind == "model.response" and state == "completed" and any(
            isinstance(row, Mapping) and row.get("semantic_status") == "rule_grounded"
            and bool(row.get("reward_semantics")) for row in definitions)
        typed = kind == "model.response" and state == "completed" and any(
            isinstance(row, Mapping) and bool(row.get("semantic_status")) for row in definitions)
        return {"opportunity": typed, "activation": typed, "success": validated,
            "error": False}[boundary]
    if capability_id == "gcav4_fresh_visual_grounding":
        attempted = (kind == "gca_v4.behaviour" and
            payload.get("visual_localization_attempted") is True)
        current = attempted and bool(payload.get("source_observation_id")) and (
            payload.get("player_position_current") is True)
        return {"opportunity": attempted, "activation": attempted, "success": current,
            "error": attempted and payload.get("player_position_current") is True
                and not payload.get("source_observation_id")}[boundary]
    if capability_id == "gcav4_recovery_dialogue":
        recovery = payload.get("request_phase") == "recovery"
        return {
            "opportunity": kind == "gca_v4.lifecycle_recovery" and state == "selected",
            "activation": submitted and recovery,
            "success": kind == "model.response" and recovery and state == "observed_recovery"
                and payload.get("model_response_received") is True,
            "error": kind == "gca_v4.strategy" and recovery and state in {"failed", "invalid", "incomplete"},
        }[boundary]
    if capability_id == "gcav4_prompt_preservation":
        compact = payload.get("prompt_compaction") or {}
        memory = (compact.get("sections") or {}).get("memory") or {}
        reduced = _integer(compact.get("tokens_before")) > _integer(compact.get("tokens_after"))
        opportunity = submitted and reduced and _integer(memory.get("notes_before")) > 0
        return {"opportunity": opportunity, "activation": opportunity,
            "success": opportunity and 0 < _integer(compact.get("tokens_after")) <= 3000
                and _integer(memory.get("notes_after")) > 0,
            "error": kind == "gca_v4.strategy" and state == "failed"
                and "3000-token budget" in str(payload.get("error") or "")}[boundary]
    if capability_id == "gcav4_execution_feedback":
        bound = bool((payload.get("before") or {}).get("observation_id")
            and (payload.get("after") or {}).get("observation_id") and payload.get("action_id"))
        verified = payload.get("dispatch_confirmed") is True and (
            payload.get("input_status") == "completed" or payload.get("distance_change_px") is not None)
        return {"opportunity": kind == "gca_v4.action_proposed" and payload.get("lifecycle") is False,
            "activation": execution, "success": execution and bound and verified,
            "error": execution and not bound}[boundary]
    if capability_id == "gcav4_stagnation_reassessment":
        return {"opportunity": execution or kind == "gca_v4.measurement",
            "activation": stagnation and state == "reassessment_requested",
            "success": submitted and bool(payload.get("reassessment_evidence_id")) and
                payload.get("reassessment_evidence_id") == payload.get("prepared_stagnation_id"),
            "error": kind == "gca_v4.strategy" and bool(payload.get("reassessment_evidence_id"))
                and state in {"failed", "invalid", "incomplete"}}[boundary]
    memory = kind == "gcav4.strategic_failure_memory"
    return {"opportunity": stagnation or memory, "activation": memory,
        "success": memory and state == "retained" and bool(payload.get("entry_id")),
        "error": memory and state == "failed"}[boundary]


def _v4_architecture_evidence(kind, payload, capability_id, boundary):
    state = payload.get("state")
    if capability_id == "gcav4_policy_stage_execution":
        response = kind == "model.response" and payload.get("prompt_variant") == "v9"
        if boundary == "opportunity":
            return response and state == "completed" and bool(payload.get("behaviour_sequence"))
        if boundary == "activation":
            return kind == "gcav4.action_selection" and bool(payload.get("stage_id"))
        if boundary == "error":
            return response and any(row.get("field") == "behaviour_sequence"
                for row in payload.get("object_rejections", ()) if isinstance(row, Mapping))
        return False
    if capability_id == "gcav4_selective_perception":
        if boundary == "error":
            return (kind == "gcav4.perception_stage_detail" and
                payload.get("rejection_reason") == "screenshot_decode_failed")
        if kind != "gcav4.perception_stage_detail":
            return False
        if boundary == "success":
            return _integer(payload.get("unique_descriptors")) > 0 and (
                _integer(payload.get("detected_instances")) > 0)
        return _integer(payload.get("unique_descriptors")) > 0
    if capability_id == "gcav4_hierarchical_action_learning":
        if kind != "gcav4.cpu_reward_update" or not payload.get("execution_id"):
            return False
        if boundary == "success":
            return payload.get("learning_updated") is True and len(payload.get("learning_levels") or ()) > 1
        return boundary != "error" and any(
            (payload.get("measurement_availability") or {}).get(field)
            for field in ("score", "objective", "failure", "behaviour_progress"))
    if kind != "gcastarter.target_navigation":
        return False
    if boundary == "opportunity":
        return state == "movement_blocked" or payload.get("navigation_mode") in {"astar", "frontier"}
    if boundary == "error":
        return False
    if state != "move" or payload.get("navigation_mode") not in {"astar", "frontier"}:
        return False
    return boundary == "activation" or bool(payload.get("planned_control_keys") and
        payload.get("planned_control_keys") == payload.get("selected_control_keys"))


_VISUAL_BEHAVIOUR_IDS = {
    "visual_behaviour_strategy", "visual_behaviour_perception",
    "visual_behaviour_execution",
}


def _visual_behaviour_evidence(kind, payload, capability_id, boundary):
    state = payload.get("state")
    request = kind == "model.request.created" and payload.get("request_type") in {
        "strategic_v8", "strategic_v9"}
    accepted = kind == "gca_v4.strategy" and state == "completed"
    decision = kind == "gca_v4.behaviour" and state in {"guided", "exploring"}
    localized = decision and payload.get("player_located") and payload.get("target_located")
    selected_candidate = payload.get("selected_candidate")
    localized_detail = (kind == "gcav4.perception_stage_detail" and
        payload.get("accepted") is True and isinstance(selected_candidate, Mapping) and
        selected_candidate.get("candidate_id") is not None and
        bool(payload.get("source_observation_id")))
    localization_opportunity = (kind == "gcav4.perception_stage_detail" and
        payload.get("player_mode") == "visual" and
        isinstance(payload.get("candidates"), list))
    feedback = kind == "gca_v4.behaviour" and state == "outcome"
    action_feedback = (kind == "gcav4.behaviour_action_feedback" and state == "applied" and
        bool(payload.get("action_id")) and isinstance(payload.get("reward"), (int, float)) and
        not isinstance(payload.get("reward"), bool) and math.isfinite(float(payload["reward"])))
    progress_opportunity = (capability_id == "visual_behaviour_execution" and feedback and
        payload.get("input_execution_completed") is True and bool(payload.get("action_id")) and
        any(row.get("outcome") in {"distance_improved", "reached", "no_progress",
            "movement_away", "blocked_movement"}
            for row in payload.get("outcomes", ()) if isinstance(row, Mapping)))
    if boundary == "error":
        if capability_id == "visual_behaviour_strategy":
            return kind == "gca_v4.strategy" and state in {"failed", "invalid"}
        return capability_id == "visual_behaviour_execution" and feedback and bool(payload.get("blocked"))
    if capability_id == "visual_behaviour_strategy":
        return bool(accepted and payload.get("guidance_count", 0) > 0) if boundary == "success" else request
    if capability_id == "visual_behaviour_perception":
        if boundary == "success":
            return bool(localized or localized_detail)
        return bool(decision and "player_located" in payload or
            localization_opportunity)
    if boundary == "success":
        return bool(action_feedback or feedback and payload.get("guided_behaviours") and any(
            row.get("behaviour") in payload["guided_behaviours"] and
            row.get("outcome") in {"distance_improved", "temporary_detour",
                "disappeared_near_player", "target_disappeared_near", "reached",
                "collection_confirmed", "resource_increase_confirmed"}
            for row in payload.get("outcomes", ()) if isinstance(row, Mapping)))
    if capability_id == "visual_behaviour_execution":
        return bool((localized or progress_opportunity) if boundary == "opportunity" else
            progress_opportunity or decision and state == "guided")
    return bool(localized if boundary == "opportunity" else decision and state == "guided")


_CAPABILITY_BY_ID = {item.capability_id: item for item in CAPABILITY_CATALOGUE}


def _matches(event_type: str, patterns: Iterable[str]) -> bool:
    return any(event_type == item or (item.endswith(".*") and event_type.startswith(item[:-1]))
               for item in patterns)


def _payload(event: Mapping[str, Any]) -> Mapping[str, Any]:
    value = event.get("payload")
    return value if isinstance(value, Mapping) else {}


def _integer(value: Any, default: int = 0) -> int:
    try:
        return int(value or 0)
    except (TypeError, ValueError, OverflowError):
        return default


def _finite_number(value: Any, default: float = 0.0) -> float:
    try:
        number = float(value)
        return number if math.isfinite(number) else default
    except (TypeError, ValueError, OverflowError):
        return default


def _state(event: Mapping[str, Any]) -> str:
    payload = _payload(event)
    return str(payload.get("state") or payload.get("event") or
               payload.get("outcome") or payload.get("status") or "").casefold()


def _has_semantic_context(payload: Mapping[str, Any]) -> bool:
    context = str(payload.get("context_key") or "")
    if "roles=" not in context:
        return False
    roles = context.rsplit("roles=", 1)[-1].split("|", 1)[0]
    return bool(roles and roles.casefold() not in {"unknown", "none"})


def _event_identity(event: Mapping[str, Any], index: int) -> str:
    return str(event.get("event_id") or f"{event.get('event_type')}:{event.get('sequence', index)}:{index}")


def _enabled(definition: CapabilityDefinition, config: Mapping[str, Any]) -> bool:
    flags = config.get("capabilities")
    if not isinstance(flags, Mapping):
        enabled = config.get("enabled_capabilities")
        flags = enabled.get("capabilities", {}) if isinstance(enabled, Mapping) else {}
    features = config.get("v51_features")
    if not isinstance(features, Mapping):
        enabled = config.get("enabled_capabilities")
        features = enabled.get("v51_features", {}) if isinstance(enabled, Mapping) else {}
    key = definition.config_key
    agent = str(config.get("agent", "")).casefold()
    # The resolved capability map is the runtime source of truth. Agent modes
    # provide defaults only for older artifacts that do not record per-feature
    # flags; an explicit effective flag must always win.
    for effective in (config.get("runtime_capabilities"),
                      config.get("agent_capabilities"), flags):
        if isinstance(effective, Mapping):
            for name in (definition.capability_id, key):
                if name and name in effective and isinstance(effective[name], bool):
                    return effective[name]
    if agent == "lumine2":
        return definition.capability_id in {
            "runtime_initialization", "visual_capture_processing", "local_evaluator_scoring",
            "standalone_lumine_inference", "lumine_dynamic_prompt_composition",
            "lumine_action_execution", "lumine_cpu_visual_monitoring",
            "cpu_exploration_action_execution", "lumine_cpu_action_arbitration",
            "lumine_cpu_verified_recovery"}
    if agent == "lumine2-cpu":
        return definition.capability_id in {
            "runtime_initialization", "cpu_exploration_action_execution",
            "visual_capture_processing", "lifecycle_recognition_recovery",
            "local_evaluator_scoring", "standalone_lumine_inference",
            "lumine_dynamic_prompt_composition", "lumine_action_execution",
            "lumine_cpu_visual_monitoring", "lumine_cpu_action_arbitration",
            "verified_route_step_feedback",
            "lumine_cpu_verified_recovery", "productive_persistence"}
    if agent == "gcastarter":
        visual_behaviours = config.get("gcastarter_architecture") == "target_v4"
        strategic_enabled = config.get("gcastarter_backend") != "cpu"
        prompt_variant = str(config.get("gcav4_strategic_prompt", "v9")).casefold()
        if definition.capability_id in _V9_DIALOGUE_CAPABILITIES:
            return visual_behaviours and strategic_enabled and prompt_variant == "v9"
        if definition.capability_id in _V4_ARCHITECTURAL_CAPABILITIES:
            variant = config.get("gcav4_architecture_variant")
            if definition.capability_id == "gcav4_graph_navigation_recovery":
                return visual_behaviours and variant not in {"E02", "E03"}
            if definition.capability_id == "gcav4_hierarchical_action_learning":
                return visual_behaviours and variant != "E03"
            return visual_behaviours and strategic_enabled and prompt_variant == "v9"
        if definition.capability_id == "gcastarter_semantic_visual_grounding":
            return visual_behaviours and strategic_enabled and prompt_variant in {"v8", "v9"}
        if definition.capability_id == "gcastarter_named_native_actions":
            return visual_behaviours and strategic_enabled and prompt_variant in {"v8", "v9"}
        if definition.capability_id == "gcav4_objective_indicator_discovery":
            return visual_behaviours and strategic_enabled and prompt_variant == "v9"
        if definition.capability_id == "gcav4_tesseract_lifecycle":
            # Older V4 summaries omitted the backend recorded in the official
            # agent config. V4 uses Tesseract for both CPU and strategic modes.
            return visual_behaviours and config.get("gcav4_lifecycle_ocr", "tesseract") == "tesseract"
        if definition.capability_id in _VISUAL_BEHAVIOUR_IDS:
            return visual_behaviours and strategic_enabled
        if visual_behaviours:
            if definition.capability_id == "gcastarter_model_inference":
                return strategic_enabled
            if definition.capability_id in {"gcastarter_model_arbitration", "gcastarter_model_execution_history"}:
                return False
            if definition.capability_id in {"gcastarter_strategic_llm_measurements",
                    "gcastarter_objective_indicator_change_logging",
                    "gcastarter_objective_reward_learning", "gcastarter_gameplay_failure_feedback"}:
                return strategic_enabled
            if definition.capability_id == "gcastarter_ppocr_service":
                # V4 uses only asynchronous Tesseract for lifecycle OCR. Keep
                # the historical catalogue entry available to V3 profiles.
                return False
        strategic_scripts_enabled = config.get("gcastarter_architecture") in {
            "strategic_scripts", "script_v2"}
        if definition.capability_id == "gcastarter_strategic_script_queue":
            return strategic_scripts_enabled
        if definition.capability_id == "gcastarter_target_oriented_cpu_navigation":
            return visual_behaviours or strategic_scripts_enabled
        if definition.capability_id == "gcastarter_strategic_recovery_assistance":
            return (strategic_scripts_enabled and
                config.get("gcastarter_backend", "gamescaling") not in {None, "none"} and
                not bool(config.get("cpu_only", False)))
        if definition.capability_id == "gcastarter_training_memory_consolidation":
            if visual_behaviours:
                return config.get("gcastarter_training_memory") is True
            return bool(config.get("gcastarter_training_memory", False))
        if definition.capability_id in {"gcastarter_agent57_strategy_selection",
                "gcastarter_visible_score_feedback"}:
            return bool(config.get("use_agent57", False))
        if definition.capability_id in {"gcastarter_qwen_inference", "gcastarter_qwen_arbitration",
                "gcastarter_qwen_execution_history"}:
            return (config.get("backend") == "OpenAI-compatible vLLM Qwen JSON API" or
                    config.get("gcastarter_backend") == "qwen")
        if definition.capability_id in {"gcastarter_model_inference",
                "gcastarter_model_arbitration"}:
            return True
        if definition.capability_id == "gcastarter_model_execution_history":
            return config.get("gcastarter_backend", "gamescaling") != "codex_app_server"
        if definition.capability_id == "gcastarter_debug_evidence":
            return bool(config.get("gcastarter_debug", False))
        if definition.capability_id == "gcastarter_ppocr_service":
            return bool(strategic_scripts_enabled and
                config.get("gcastarter_ppocr_enabled", True))
        if definition.capability_id == "gcastarter_strategic_llm_measurements":
            return (strategic_scripts_enabled and
                str(config.get("gcastarter_strategic_prompt_variant", "v1")).lower() == "v6" and
                not bool(config.get("cpu_only", False)))
        if definition.capability_id == "gcastarter_objective_indicator_change_logging":
            return strategic_scripts_enabled
        if definition.capability_id == "gcastarter_objective_reward_learning":
            return strategic_scripts_enabled
        if definition.capability_id == "gcastarter_gameplay_failure_feedback":
            return strategic_scripts_enabled
        if definition.capability_id == "gcastarter_gameplay_outcome_assessment":
            return bool(config.get("gcastarter_debug", False) and
                strategic_scripts_enabled and
                not bool(config.get("cpu_only", False)))
        return definition.capability_id in {
            "runtime_initialization", "visual_capture_processing",
            "cpu_exploration_action_execution", "lifecycle_recognition_recovery",
            "local_evaluator_scoring",
            "gcastarter_model_inference", "gcastarter_model_arbitration",
            "gcastarter_model_execution_history"}
    if agent == "gamescaling":
        return definition.capability_id in {
            "runtime_initialization", "visual_capture_processing",
            "lifecycle_recognition_recovery", "cpu_exploration_action_execution",
            "local_evaluator_scoring", "gamescaling_async_proposals",
            "gamescaling_execution_history", "gamescaling_cpu_arbitration",
            "productive_persistence",
            "player_identification_input_movement", "camera_movement_estimation_compensation",
            "entity_velocity_trajectory_prediction", "spatial_world_model_resource_navigation",
            "spatial_frontier_exploration", "verified_route_step_feedback",
            "autonomous_cpu_object_discovery",
            "adaptive_spatial_motion_model", "visual_navigation_reconstruction"}
    if key == "lumine2":
        return agent in {"lumine2", "lumine2-cpu"}
    if key == "lumine2-cpu":
        return agent == "lumine2-cpu"
    if key == "gamescaling":
        return agent == "gamescaling"
    if definition.always_enabled:
        return True
    if key == "objective_understanding":
        return bool(config.get("objective_reward_mode", "disabled") != "disabled" and
                    flags.get("slow_llm", config.get("model") is not None))
    if key == "objective_indicator_extraction":
        return config.get("objective_reward_mode", "disabled") != "disabled"
    if key == "objective_reward_learning":
        return config.get("objective_reward_mode", "disabled") != "disabled"
    if key == "adaptive_visual_input":
        tactical = config.get("tactical_vlm")
        if not isinstance(tactical, Mapping):
            tactical = (config.get("enabled_capabilities") or {}).get("tactical_model", {})
        return bool(flags.get("tactical_vlm", False) and isinstance(tactical, Mapping)
                    and tactical.get("enabled", True) and tactical.get("adaptive_visual_input", False))
    if key == "local_evaluator":
        score_source = str(config.get("score_source", "local_evaluator")).casefold()
        return bool(config.get("local_evaluator_enabled", False) or
                    score_source in {"local", "local_evaluator", "evaluator", "official_local_evaluator"} or
                    "local evaluator" in score_source or "local_gga_reader" in score_source)
    if key == "temporal_memory":
        return bool(features.get("temporal_memory", config.get("history_images", 0) > 1))
    if key == "slow_llm":
        return bool(flags.get(key, config.get("model") is not None or config.get("backend") is not None))
    return bool(flags.get(key, False))


def _request_type(event: Mapping[str, Any]) -> str:
    payload = _payload(event)
    return str(payload.get("request_type") or "").casefold()


def _successful(event: Mapping[str, Any], capability_id: str) -> bool:
    kind = str(event.get("event_type") or "")
    payload = _payload(event)
    if capability_id in _V9_DIALOGUE_CAPABILITIES:
        return _v9_dialogue_evidence(kind, payload, capability_id, "success")
    if capability_id in _V4_ARCHITECTURAL_CAPABILITIES:
        return _v4_architecture_evidence(kind, payload, capability_id, "success")
    if capability_id == "gcastarter_named_native_actions":
        return (kind == "gca_v4.named_action_execution" and
                payload.get("state") == "completed" and bool(payload.get("names")))
    if capability_id == "gcastarter_semantic_visual_grounding":
        return (kind == "gca_v4.semantic_grounding" and payload.get("state") == "completed" and
            _integer(payload.get("identified_object_count")) > 0 and
            _integer(payload.get("learned_template_count")) > 0)
    if capability_id in _VISUAL_BEHAVIOUR_IDS:
        return _visual_behaviour_evidence(kind, payload, capability_id, "success")
    if capability_id == "gcav4_tesseract_lifecycle":
        return kind == "gcav4.lifecycle_ocr" and payload.get("state") == "completed" and payload.get(
            "recognized_state") in {"start", "restart", "active"}
    if capability_id == "strategic_llm_scheduling_guidance" and kind == "gca_v4.strategy":
        applied = payload.get("policy_output_applied")
        if applied is None:  # Historical traces report the installed policy size.
            applied = any(_integer(payload.get(field)) > 0 for field in
                ("guidance_count", "named_action_count", "policy_stage_count"))
        return payload.get("state") == "completed" and applied is True
    state = _state(event)
    if capability_id == "lifecycle_recognition_recovery" and kind == "gca_v4.lifecycle_recovery":
        return state == "completed"
    if (capability_id == "lifecycle_recognition_recovery" and
            kind == "gcastarter.start_restart"):
        return payload.get("phase") == "recovery_succeeded"
    if (capability_id == "gcastarter_strategic_recovery_assistance" and
            kind == "gcastarter.start_restart"):
        return (payload.get("phase") == "recovery_action_selected" and
                payload.get("recovery_action_source") == "strategic_llm")
    if (capability_id == "lifecycle_recognition_recovery" and
            kind == "gcastarter.script_arbitration"):
        return str(payload.get("lifecycle_state") or "").casefold() == "active"
    if capability_id == "standalone_lumine_inference":
        return kind == "lumine.inference_attempt" and state in {"completed", "completed_empty"}
    if capability_id == "gamescaling_async_proposals":
        return kind == "gamescaling.inference_attempt" and state in {"completed", "completed_empty"}
    if capability_id == "gamescaling_execution_history":
        indices = payload.get("history_observation_indices")
        return (kind == "gamescaling.inference_attempt" and state in {"completed", "completed_empty"}
            and isinstance(indices, (list, tuple)) and bool(indices))
    if capability_id == "gamescaling_cpu_arbitration":
        return kind == "gamescaling.arbitration" and payload.get("selected") is True
    if capability_id == "gcastarter_qwen_inference":
        return kind == "gcastarter.qwen.inference" and state == "completed"
    if capability_id == "gcastarter_qwen_execution_history":
        return (kind == "gcastarter.qwen.inference" and state == "completed" and
            isinstance(payload.get("history_observation_indices"), (list, tuple)) and
            bool(payload.get("history_observation_indices")))
    if capability_id == "gcastarter_qwen_arbitration":
        return (kind == "gamescaling.arbitration" and payload.get("selected") is True and
                payload.get("candidate_source") == "qwen")
    if capability_id == "gcastarter_model_inference":
        return ((kind == "gamescaling.inference_attempt" and state in {"completed", "completed_empty"}) or
                (kind == "gcastarter.codex.inference" and state == "completed") or
                (kind == "model.response" and
                 str(payload.get("request_type") or "") in {
                     "strategic_scripts", "strategic_v8", "strategic_v9"} and
                 state in {"valid", "completed"}))
    if capability_id == "gcastarter_strategic_script_queue":
        return (kind == "gcastarter.script_arbitration" and
                payload.get("selected_source") == "gcastarter_strategic_script" and
                bool(payload.get("script_id")))
    if capability_id == "gcastarter_target_oriented_cpu_navigation":
        return (kind == "gcastarter.target_navigation" and
            payload.get("state") == "transition_confirmed" and
            payload.get("movement_confirmed") is True)
    if capability_id == "gcastarter_training_memory_consolidation":
        return (kind == "gcastarter.strategic_memory" and
                str(payload.get("status") or "").casefold() in {
                    "updated", "no_new_knowledge"})
    if capability_id == "gcastarter_model_execution_history":
        indices = payload.get("history_observation_indices")
        return (kind == "gamescaling.inference_attempt" and state in {"completed", "completed_empty"}
            and isinstance(indices, (list, tuple)) and bool(indices))
    if capability_id == "gcastarter_model_arbitration":
        return (kind == "gamescaling.arbitration" and payload.get("selected") is True and
                payload.get("candidate_source") in {"gamescaling", "codex_app_server"})
    if capability_id == "gcastarter_agent57_strategy_selection":
        return (kind == "gcastarter.adaptive_strategy" and state == "selected" and
                payload.get("strategy") in {"cpu", "vlm", "hybrid", "repetition"})
    if capability_id == "gcastarter_visible_score_feedback":
        return (kind == "gcastarter.score_observation" and state == "completed" and
                isinstance(payload.get("score"), (int, float)) and
                _finite_number(payload.get("confidence")) >= 0.7 and
                payload.get("evidence_verified") is True)
    if capability_id == "gcastarter_debug_evidence":
        return (kind == "gcastarter.debug_evidence" and state == "completed" and
                _integer(payload.get("screenshot_count")) > 0 and
                _integer(payload.get("event_count")) > 0)
    if capability_id == "gcastarter_ppocr_service":
        return (kind == "gcastarter.ppocrv5" and state == "complete" and
                payload.get("inference_device") in {"gpu:0", "cpu"})
    if capability_id == "gcav4_objective_indicator_discovery":
        return (kind == "model.response" and state == "completed" and
            payload.get("object_registry_applied") is True and
            bool(payload.get("objective_indicators")) and bool(payload.get("source_observation_id")))
    if capability_id == "gcastarter_strategic_llm_measurements":
        return (kind == "gcastarter.strategic_measurement" and state == "completed" and
            (payload.get("score_present") is True or
             _integer(payload.get("indicator_value_count")) > 0 or
             _integer(payload.get("gameplay_failure_count")) > 0) and
            bool(payload.get("source_observation_id")) and
            isinstance(payload.get("source_timestamp_s"), (int, float)))
    if capability_id == "gcastarter_objective_indicator_change_logging":
        return (kind == "gcastarter.objective_indicator_change" and
                bool(payload.get("indicator_name")) and
                payload.get("direction") in {"positive", "negative", "unchanged"} and
                bool(payload.get("source_observation_id")))
    if capability_id == "gcastarter_objective_reward_learning":
        if kind == "gcav4.cpu_reward_update":
            availability = payload.get("measurement_availability") or {}
            return (bool(payload.get("learning_identity")) and bool(payload.get("execution_id"))
                and payload.get("learning_updated") is True and
                bool(availability.get("score") or availability.get("objective")))
        if kind == "gcastarter.cpu_reward_update":
            return (payload.get("learning_updated") is True and
                _integer(payload.get("reward_update_count")) > 0 and
                bool(payload.get("script_id")) and bool(payload.get("execution_id")))
        return (kind == "gcastarter.objective_reward_calculated" and
                payload.get("learning_eligible") is True and
                (_finite_number(payload.get("applied_reward")) != 0 or
                    payload.get("state") == "measured_zero") and
                bool(payload.get("credited_script_ids")))
    if capability_id == "gcastarter_gameplay_failure_feedback":
        allocations = payload.get("penalty_allocations")
        return (kind == "gcastarter.cpu_failure_feedback" and
                payload.get("penalty_applied") is True and
                bool(payload.get("message")) and
                bool(payload.get("source_observation_id")) and
                isinstance(allocations, (list, tuple)) and bool(allocations))
    if capability_id == "gcastarter_gameplay_outcome_assessment":
        return (kind == "gcastarter.gameplay_outcome_assessment" and
            payload.get("outcome") in {"effective", "ineffective", "neutral", "uncertain"} and
            bool(payload.get("script_id")) and bool(payload.get("execution_id")) and
            bool(payload.get("supporting_observation_ids")))
    if capability_id == "async_visual_semantic_observation":
        return (kind == "visual.semantic_observation" and state == "completed" and
            (_integer(payload.get("matched_track_count")) > 0 or
             _integer(payload.get("resource_reading_count")) > 0))
    if capability_id == "lumine_dynamic_prompt_composition":
        return (kind == "lumine.prompt_composition" and state == "completed" and
                bool(payload.get("prompt_sha256")))
    if capability_id == "lumine_cpu_visual_monitoring":
        return (kind == "lumine_cpu.assessment" and state in {
                    "assessed", "recovery_action_selected", "cpu_owns_lifecycle"} and
                bool(payload.get("source_observation_id")))
    if capability_id == "lumine_cpu_action_arbitration":
        return (kind == "lumine_cpu.arbitration" and
                (payload.get("selected") is True if payload.get("candidate_source") else
                 payload.get("selected") in {"cpu", "lumine2"}) and
                bool(payload.get("reason")))
    if capability_id == "lumine_cpu_verified_recovery":
        trigger = payload.get("recovery_trigger")
        try:
            inactive_s = float(payload.get("unproductive_duration_s", 0))
        except (TypeError, ValueError):
            inactive_s = 0.0
        inactivity_recovery = (trigger == "prolonged_unproductive_inactivity" and
                               math.isfinite(inactive_s) and inactive_s >= 10.0)
        return (kind == "lumine_cpu.assessment" and
                payload.get("state") == "recovery_action_selected" and
                ((payload.get("takeover_requires_failed_lumine_action") is True and
                  _integer(payload.get("lumine_failure_observations")) >= 3) or
                 inactivity_recovery) and
                payload.get("cpu_action_grounded") is True)
    if capability_id == "visual_capture_processing":
        return ((kind == "observation.available" and bool(
                    payload.get("screenshot_available") or payload.get("screenshot"))) or
                kind == "cpu.visual_assessment" and state == "assessed" and
                bool(payload.get("new_evidence")) and bool(payload.get("source_observation_id") or
                    payload.get("source_frame_id") is not None))
    if capability_id == "lumine_action_execution":
        return kind == "input.dispatched" and payload.get("controller_id") == "lumine2"
    if capability_id == "runtime_initialization":
        return kind == "observation.available"
    if capability_id == "cpu_exploration_action_execution":
        controller = str(payload.get("controller_id") or "")
        execution_completed = kind == "action.execution" and state == "completed"
        cpu_owner = controller in {"", "cpu", "lumine2-cpu"} or controller.startswith(("cpu-", "lumine2-cpu"))
        return ((kind == "input.dispatched" and controller != "lumine2") or
                (execution_completed and cpu_owner))
    if capability_id == "visual_capture_processing":
        return (kind == "cpu.visual_assessment" and state == "assessed" and
                bool(payload.get("new_evidence")) and
                bool(payload.get("source_observation_id") or payload.get("source_frame_id") is not None))
    if capability_id == "lifecycle_recognition_recovery":
        return ((kind == "lifecycle.source_recognition" and state not in {"", "unknown", "uncertain"}) or
                kind == "gcastarter.script_arbitration" and
                str(payload.get("lifecycle_state") or "").casefold() in {"start", "restart"})
    if capability_id == "strategic_llm_scheduling_guidance":
        return ((kind == "capability.request_outcome" and state in {
            "accepted", "applied", "committed", "actionable", "lifecycle_evidence_committed"}) or
            kind == "strategy.guidance_influence" and bool(payload.get("accepted") and payload.get("applicable")) or
            kind == "strategy.state_modified")
    if capability_id == "entity_discovery":
        registration = payload.get("registration")
        return ((kind == "visual.entities_discovered" and _integer(payload.get("accepted_count")) > 0) or
                kind == "capability.entity_discovery" and bool(payload.get("accepted")) or
                kind == "capability.request_outcome" and "entity" in _request_type(event) and state in {"accepted", "registered", "committed"} or
                kind == "visual.detector_definition" and bool(payload.get("accepted", True)))
    if capability_id == "entity_tracking":
        try:
            confidence = float(payload.get("confidence", 0.0))
        except (TypeError, ValueError, OverflowError):
            confidence = 0.0
        return (kind == "visual.entity_track" and bool(payload.get("track_id")) and
                math.isfinite(confidence) and confidence > 0)
    if capability_id == "dynamic_cpu_candidate_generation":
        return kind == "cpu.dynamic_candidate_evaluation" and _integer(payload.get("candidate_count")) > 0
    if capability_id == "objective_understanding":
        return kind == "objective.initialized" and bool(payload.get("primary_objective"))
    if capability_id == "objective_indicator_extraction":
        value = payload.get("value", payload.get("measurement"))
        valid = payload.get("valid", payload.get("measurement_valid", value is not None))
        return kind == "reward.indicator_measurement" and bool(valid) and value is not None
    if capability_id == "objective_reward_learning":
        return kind in {"learning.objective_reward", "reward.objective_event"} and bool(payload.get("learning_eligible", True))
    if capability_id == "semantic_learning":
        if kind == "learning.action_trial":
            return state in {"completed", "trial_completed"} and bool(payload.get("dispatch_confirmed")) and _has_semantic_context(payload)
        return kind in {"learning.semantic_update", "learning.context_update", "learning.action_effect"} and state not in {"", "failed", "error"}
    if capability_id == "reusable_behaviors":
        return (kind == "strategy.state_modified" and payload.get("component") == "reusable_behavior" or
                kind.startswith("behavior.") and state in {"activated", "completed", "success"})
    if capability_id == "productive_persistence":
        return ((kind == "learning.action_trial" and state in {
                    "completed", "continued", "repeated", "productive"}) or
                kind == "learning.persistent_memory" and state in {"saved", "revalidated"})
    if capability_id == "mechanics_discovery_experimentation":
        return kind == "learning.mechanics_experiment" and (
            bool(payload.get("terminal")) or state in {"confirmed", "rejected", "complete", "completed", "uncertain", "inconclusive"})
    if capability_id == "tactical_inference":
        return (kind == "tactical.recommendation" and bool(payload.get("valid", True)) and
                state not in {"abstained", "invalid", "expired", "failed"})
    if capability_id == "adaptive_tactical_visual_input":
        return kind == "tactical.request" and _integer(payload.get("crop_count")) > 0
    if capability_id == "local_evaluator_scoring":
        score = payload.get("score")
        return kind == "evaluator.score" and isinstance(score, (int, float)) and math.isfinite(float(score))
    if capability_id == "player_identification_input_movement":
        try:
            confidence = float(payload.get("player_identity_confidence", 0.0))
            position_age = float(payload.get("player_position_freshness_s", float("inf")))
            position = tuple(float(value) for value in payload.get("player_position", ()))
        except (TypeError, ValueError, OverflowError):
            confidence, position_age, position = 0.0, float("inf"), ()
        provenance = str(payload.get("player_identity_provenance") or "")
        source_observation = (payload.get("player_position_source_observation_id") or
                              payload.get("source_observation_id"))
        return (kind == "spatial.world_state" and math.isfinite(confidence) and confidence >= .6 and
                provenance in {"confirmed_input_motion_correlation",
                    "validated_semantic_player_identification",
                    "semantic_visual+confirmed_input_motion_correlation"} and
                bool(payload.get("player_position_available")) and len(position) == 2 and
                all(math.isfinite(value) for value in position) and
                math.isfinite(position_age) and 0 <= position_age <= .6 and
                bool(source_observation))
    if capability_id == "camera_movement_estimation_compensation":
        return (kind == "spatial.world_state" and bool(payload.get("camera_estimate_available")) and
                payload.get("camera_displacement") is not None)
    if capability_id == "entity_velocity_trajectory_prediction":
        return kind == "spatial.world_state" and _integer(payload.get("predicted_entity_count")) > 0
    if capability_id == "predictive_interception_collision_avoidance":
        return (((kind == "cpu.dynamic_candidate_evaluation" or kind == "spatial.world_state") and
                _integer(payload.get("prediction_action_count")) > 0) or
                (kind in {"lumine_cpu.arbitration", "gamescaling.arbitration"} and
                 payload.get("selected") is True and payload.get("grounded") is True and
                 _finite_number(payload.get("predicted_collision_penalty")) > 0 and
                 bool(payload.get("observation_id"))))
    if capability_id == "spatial_world_model_resource_navigation":
        resource_sources = payload.get("resource_budget_source_observation_ids")
        return kind == "spatial.world_state" and (
            bool(payload.get("navigation_suggestion_available")) or
            _integer(payload.get("movement_cost_sample_count")) > 0 or
            _integer(payload.get("resource_reading_count")) > 0 and
            (bool(payload.get("resource_budget_source_observation_id")) or
             isinstance(resource_sources, Mapping) and bool(resource_sources)))
    if capability_id == "spatial_frontier_exploration":
        return (kind in {"lumine_cpu.navigation_arbitration", "gamescaling.navigation_arbitration"} and
            payload.get("navigation_target_role") == "frontier" and
            bool(payload.get("route_action_selected")) and
            _integer(payload.get("navigation_path_cells")) >= 2)
    if capability_id == "verified_route_step_feedback":
        return (kind == "spatial.route_progress" and payload.get("verified") is True and
                payload.get("state") in {"reached", "blocked", "deviated"} and
                bool(payload.get("source_observation_id")) and
                bool(payload.get("result_observation_id")))
    if capability_id == "multi_frame_strategic_visual_context":
        return kind == "model.request" and _integer(payload.get("strategic_image_count",
            len(payload.get("screenshot_frame_ids", ()) or ()))) > 1
    if capability_id == "autonomous_cpu_object_discovery":
        return ((kind == "cpu.dynamic_candidate_evaluation" and
                 _integer(payload.get("provisional_entity_count")) > 0) or
                kind == "spatial.world_state" and _integer(payload.get("provisional_entity_count")) > 0)
    if capability_id == "adaptive_spatial_motion_model":
        movement_effect = payload.get("movement_effect")
        displacement = (movement_effect.get("displacement_px")
            if isinstance(movement_effect, Mapping) else None)
        measured_effect = (isinstance(movement_effect, Mapping) and
            movement_effect.get("outcome") in {
                "displacement_confirmed", "movement_blocked_or_unresponsive"} and
            bool(movement_effect.get("source_observation_id")) and
            isinstance(displacement, (int, float)) and not isinstance(displacement, bool) and
            math.isfinite(float(displacement)))
        return (kind == "spatial.world_state" and
            (_integer(payload.get("motion_profile_count")) > 0 or
             bool(payload.get("camera_following")) or measured_effect))
    if capability_id == "visual_navigation_reconstruction":
        grid = payload.get("navigation_grid")
        return (kind == "spatial.world_state" and isinstance(grid, Mapping) and
                _finite_number(grid.get("geometry_confidence")) >= .35 and
                _integer(grid.get("width")) > 0 and _integer(grid.get("height")) > 0)
    if capability_id == "short_horizon_spatial_control":
        return (kind == "cpu.dynamic_candidate_evaluation" and
                _integer(payload.get("spatial_control_candidate_count")) > 0)
    return False


def _activation(event: Mapping[str, Any], capability_id: str) -> bool:
    kind = str(event.get("event_type") or "")
    if capability_id in _V9_DIALOGUE_CAPABILITIES:
        return _v9_dialogue_evidence(kind, _payload(event), capability_id, "activation")
    payload = _payload(event)
    if capability_id in _V4_ARCHITECTURAL_CAPABILITIES:
        return _v4_architecture_evidence(kind, payload, capability_id, "activation")
    if capability_id == "gcastarter_training_memory_consolidation":
        return kind == "gcastarter.strategic_memory" and payload.get("status") == "review_started"
    if capability_id == "gcastarter_named_native_actions":
        return (kind == "gca_v4.named_action_dispatched" and
                payload.get("state") == "dispatched" and bool(payload.get("names")))
    if capability_id == "gcastarter_semantic_visual_grounding":
        return (kind == "gca_v4.semantic_grounding" and payload.get("state") == "applied" and
            _integer(payload.get("identified_object_count")) > 0)
    if capability_id in _VISUAL_BEHAVIOUR_IDS:
        return _visual_behaviour_evidence(kind, payload, capability_id, "activation")
    if capability_id == "gcav4_tesseract_lifecycle":
        return kind == "gcav4.lifecycle_ocr" and payload.get("state") in {"started", "completed"}
    state = str(payload.get("state") or payload.get("event") or "").casefold()
    if capability_id == "lifecycle_recognition_recovery":
        return ((kind == "gca_v4.lifecycle_recovery" and state == "selected") or
                (kind == "gcastarter.start_restart" and
                 payload.get("phase") == "recovery_action_selected") or
                kind == "gcastarter.script_arbitration")
    if capability_id == "gcastarter_strategic_recovery_assistance":
        return (kind == "model.request.created" and
            str(payload.get("request_type") or "") == "strategic_recovery")
    if capability_id == "gcav4_objective_indicator_discovery":
        return (kind == "model.response" and payload.get("prompt_variant") == "v9" and
            (bool(payload.get("objective_indicators")) or any(
                row.get("field") == "objective_indicators"
                for row in payload.get("object_rejections", ()) if isinstance(row, Mapping))))
    if capability_id == "gcastarter_strategic_llm_measurements":
        return (kind == "gcastarter.strategic_measurement" and
            str(payload.get("state") or "").casefold() == "completed")
    if capability_id == "async_visual_semantic_observation":
        return kind == "visual.semantic_observation" and state == "started"
    if capability_id == "standalone_lumine_inference":
        return kind == "lumine.inference_attempt"
    if capability_id == "gamescaling_async_proposals":
        return kind == "gamescaling.inference_attempt"
    if capability_id == "gamescaling_execution_history":
        return kind == "gamescaling.inference_attempt"
    if capability_id == "gamescaling_cpu_arbitration":
        return kind == "gamescaling.arbitration"
    if capability_id == "gcastarter_qwen_inference":
        return kind == "gcastarter.qwen.inference"
    if capability_id == "gcastarter_qwen_execution_history":
        return kind == "gcastarter.qwen.inference"
    if capability_id == "gcastarter_qwen_arbitration":
        return kind == "gamescaling.arbitration" and payload.get("candidate_source") == "qwen"
    if capability_id in {"gcastarter_model_inference", "gcastarter_model_execution_history"}:
        return (kind == "gamescaling.inference_attempt" or
                kind == "gcastarter.codex.inference" or
                capability_id == "gcastarter_model_inference" and
                kind == "model.request.created" and str(payload.get("request_type") or "") in {
                    "strategic_scripts", "strategic_v8", "strategic_v9"})
    if capability_id == "gcastarter_model_arbitration":
        return (kind == "gamescaling.arbitration" and payload.get("candidate_source") in
                {"gamescaling", "codex_app_server"})
    if capability_id == "gcastarter_agent57_strategy_selection":
        return kind == "gcastarter.adaptive_strategy"
    if capability_id == "gcastarter_visible_score_feedback":
        return kind == "gcastarter.score_observation" and state == "started"
    if capability_id == "gcastarter_debug_evidence":
        return kind == "gcastarter.debug_evidence" and str(payload.get("state")) == "started"
    if capability_id == "gcastarter_ppocr_service":
        return kind == "gcastarter.ppocrv5" and state == "started"
    if capability_id == "gcastarter_strategic_llm_measurements":
        return kind == "gcastarter.strategic_measurement" and state == "completed"
    if capability_id == "gcastarter_objective_indicator_change_logging":
        return (kind == "gcastarter.strategic_measurement" and
            _integer(payload.get("indicator_value_count")) > 0)
    if capability_id == "gcastarter_objective_reward_learning":
        return (kind == "gcav4.cpu_reward_update" and any(
            (payload.get("measurement_availability") or {}).get(field)
            for field in ("score", "objective"))) or kind in {
                "gcastarter.objective_reward_calculated", "gcastarter.cpu_reward_update"}
    if capability_id == "gcastarter_gameplay_failure_feedback":
        return (kind == "gcastarter.strategic_measurement" and
            _integer(payload.get("gameplay_failure_count")) > 0)
    if capability_id == "gcastarter_gameplay_outcome_assessment":
        return (kind == "gcastarter.gameplay_outcome_assessment" and
            bool(payload.get("script_id")) and bool(payload.get("execution_id")))
    if capability_id == "lumine_dynamic_prompt_composition":
        return kind == "lumine.prompt_composition"
    if capability_id == "lumine_cpu_visual_monitoring":
        return kind == "lumine_cpu.assessment"
    if capability_id == "lumine_cpu_action_arbitration":
        return kind == "lumine_cpu.arbitration"
    if capability_id == "lumine_cpu_verified_recovery":
        return (kind == "lumine_cpu.assessment" and
                (bool(payload.get("stagnated")) or bool(payload.get("recovery_trigger"))))
    if capability_id == "visual_capture_processing":
        return kind in {"observation.available", "cpu.visual_assessment"}
    if capability_id == "lumine_action_execution":
        action = payload.get("action") if isinstance(payload.get("action"), Mapping) else {}
        params = action.get("params") if isinstance(action.get("params"), Mapping) else {}
        steps = params.get("steps", ()) if isinstance(params, Mapping) else ()
        has_keys = any(step.get("keys") or step.get("buttons") for step in steps
                       if isinstance(step, Mapping))
        return (kind == "agent.decision" and payload.get("controller_id") == "lumine2" and
                (has_keys or action.get("tool") == "scroll"))
    if capability_id == "cpu_exploration_action_execution":
        return ((kind == "learning.action_trial" and state in {"started", "action_trial_started"}) or
                (kind == "input.dispatched" and
                 str(payload.get("controller_id") or "") not in {"", "lumine2"}))
    if capability_id == "runtime_initialization":
        return kind == "episode.started"
    if capability_id == "visual_capture_processing":
        return kind == "cpu.visual_assessment"
    if capability_id == "lifecycle_recognition_recovery":
        return (kind in {"lifecycle.source_recognition", "lifecycle.evidence", "lifecycle.transition"} or
                kind == "gcastarter.script_arbitration")
    if capability_id == "strategic_llm_scheduling_guidance":
        return (kind == "model.request" or
            kind == "model.request.created" and str(payload.get("request_type") or "") in {
                "strategic_v8", "strategic_v9"})
    if capability_id == "entity_discovery":
        return kind == "model.request" and "entity" in _request_type(event)
    if capability_id == "entity_tracking":
        return kind in {"visual.detector_search", "visual.entity_track"}
    if capability_id == "dynamic_cpu_candidate_generation":
        return (kind == "cpu.dynamic_candidate_evaluation" and bool(payload.get("dynamic_enabled")) and
                (_integer(payload.get("entity_count")) > 0 or _integer(payload.get("candidate_count")) > 0))
    if capability_id == "objective_understanding":
        return kind == "model.request" and "objective" in _request_type(event)
    if capability_id == "objective_indicator_extraction":
        return (kind in {"reward.indicator_measurement", "reward.measurement_skipped"} or
                kind == "capability.indicator_discovery" or
                (kind == "model.request" and "indicator" in _request_type(event)))
    if capability_id == "objective_reward_learning":
        return kind in {"reward.indicator_measurement", "reward.measurement_skipped", "learning.objective_reward", "reward.objective_event"}
    if capability_id == "semantic_learning":
        return ((kind == "learning.action_trial" and state in {"started", "action_trial_started"} and
                 _has_semantic_context(payload)) or
                kind in {"learning.semantic_update", "learning.context_update", "learning.action_effect"})
    if capability_id == "reusable_behaviors":
        return (kind == "strategy.state_modified" and payload.get("component") == "reusable_behavior" or
                kind.startswith("behavior."))
    if capability_id == "productive_persistence":
        return (kind == "learning.persistent_memory" or
                kind == "learning.action_trial" and state in {
                    "started", "action_trial_started", "continued", "repeated"})
    if capability_id == "mechanics_discovery_experimentation":
        return kind == "learning.mechanics_experiment"
    if capability_id == "tactical_inference":
        return kind in {"tactical.request", "tactical.request_failed"} or kind == "tactical.response" and state in {
            "completed", "failed"}
    if capability_id == "adaptive_tactical_visual_input":
        return kind == "tactical.request" and bool(payload.get("adaptive_visual_input"))
    if capability_id == "player_identification_input_movement":
        return kind == "spatial.world_state" and payload.get("player_track_id") is not None
    if capability_id == "camera_movement_estimation_compensation":
        return kind == "spatial.world_state"
    if capability_id == "entity_velocity_trajectory_prediction":
        return kind == "spatial.world_state" and _integer(payload.get("entity_count")) > 0
    if capability_id == "predictive_interception_collision_avoidance":
        return (kind in {"cpu.dynamic_candidate_evaluation", "spatial.world_state"} or
            kind in {"lumine_cpu.arbitration", "gamescaling.arbitration"} and
            _finite_number(payload.get("predicted_collision_penalty")) > 0)
    if capability_id == "spatial_world_model_resource_navigation":
        return kind == "spatial.world_state"
    if capability_id == "spatial_frontier_exploration":
        return (kind in {"lumine_cpu.navigation_arbitration", "gamescaling.navigation_arbitration"} and
            payload.get("navigation_target_role") == "frontier")
    if capability_id == "verified_route_step_feedback":
        return kind == "spatial.route_progress"
    if capability_id == "multi_frame_strategic_visual_context":
        return kind == "model.request"
    return _successful(event, capability_id)


def _opportunity(event: Mapping[str, Any], capability_id: str, active_indicators: set[str]) -> bool:
    kind = str(event.get("event_type") or "")
    payload = _payload(event)
    if capability_id in _V9_DIALOGUE_CAPABILITIES:
        return _v9_dialogue_evidence(kind, payload, capability_id, "opportunity")
    if capability_id in _V4_ARCHITECTURAL_CAPABILITIES:
        return _v4_architecture_evidence(kind, payload, capability_id, "opportunity")
    if capability_id == "gcastarter_named_native_actions":
        return (kind == "gca_v4.strategy" and payload.get("state") == "completed" and
                _integer(payload.get("named_action_count")) > 0)
    if capability_id == "gcastarter_semantic_visual_grounding":
        return (kind == "gca_v4.semantic_grounding" and payload.get("state") == "opportunity" and
            isinstance(payload.get("candidate_count"), int) and payload.get("candidate_count") >= 0)
    if capability_id in _VISUAL_BEHAVIOUR_IDS:
        return _visual_behaviour_evidence(kind, payload, capability_id, "opportunity")
    if capability_id == "gcav4_tesseract_lifecycle":
        return kind == "gcav4.lifecycle_ocr" and payload.get("state") in {"started", "completed"}
    if capability_id == "gcastarter_ppocr_service":
        return kind == "gcastarter.ppocrv5" and str(payload.get("state") or "").casefold() == "started"
    if capability_id == "gcav4_objective_indicator_discovery":
        return kind == "model.request.created" and payload.get("prompt_variant") == "v9"
    if capability_id == "gcastarter_strategic_llm_measurements":
        return (kind == "gcastarter.strategic_measurement" and
            str(payload.get("state") or "").casefold() == "completed")
    if capability_id == "gcastarter_objective_indicator_change_logging":
        return (kind == "gcastarter.strategic_measurement" and
            _integer(payload.get("indicator_value_count")) > 0)
    if capability_id == "gcastarter_objective_reward_learning":
        return (kind == "gcav4.cpu_reward_update" and any(
            (payload.get("measurement_availability") or {}).get(field)
            for field in ("score", "objective"))) or kind in {
                "gcastarter.objective_reward_calculated", "gcastarter.cpu_reward_update"}
    if capability_id == "gcastarter_gameplay_failure_feedback":
        return (kind == "gcastarter.strategic_measurement" and
            _integer(payload.get("gameplay_failure_count")) > 0)
    if capability_id == "gcastarter_gameplay_outcome_assessment":
        return (kind == "gcastarter.gameplay_execution_evidence" and
            bool(payload.get("script_id")) and bool(payload.get("execution_id")))
    if capability_id == "lifecycle_recognition_recovery":
        return (kind == "gca_v4.lifecycle_recovery" and payload.get("state") in {"selected", "handoff"} or
                kind == "gcav4.lifecycle_ocr" and payload.get("state") == "completed" and
                payload.get("recognized_state") in {"start", "restart"} or
                (kind == "gcastarter.start_restart" and
                 payload.get("phase") == "recovery_started") or
                kind == "gcastarter.script_arbitration")
    if capability_id == "gcastarter_strategic_recovery_assistance":
        return (kind == "model.request.created" and
            str(payload.get("request_type") or "") == "strategic_recovery")
    if capability_id == "async_visual_semantic_observation":
        return kind == "visual.semantic_observation"
    if capability_id == "standalone_lumine_inference":
        return kind == "lumine.inference_attempt"
    if capability_id == "gamescaling_async_proposals":
        return kind == "gamescaling.inference_attempt"
    if capability_id == "gamescaling_execution_history":
        return kind == "gamescaling.inference_attempt"
    if capability_id == "gcastarter_qwen_inference":
        return kind == "gcastarter.qwen.inference"
    if capability_id == "gcastarter_qwen_execution_history":
        return kind == "gcastarter.qwen.inference"
    if capability_id == "gcastarter_qwen_arbitration":
        return kind == "gamescaling.arbitration" and payload.get("candidate_source") == "qwen"
    if capability_id in {"gcastarter_model_inference", "gcastarter_model_execution_history"}:
        return (kind in {"gamescaling.inference_attempt", "gcastarter.codex.inference"} or
            capability_id == "gcastarter_model_inference" and kind == "model.request.created" and
            str(payload.get("request_type") or "") in {
                "strategic_scripts", "strategic_v8", "strategic_v9"})
    if capability_id == "gcastarter_strategic_script_queue":
        return ((kind == "model.request.created" and
                 str(payload.get("request_type") or "") == "strategic_scripts") or
                kind == "gcastarter.strategic_scripts")
    if capability_id == "gcastarter_target_oriented_cpu_navigation":
        return (kind == "gcastarter.target_navigation" and
                payload.get("state") == "target_available")
    if capability_id == "gcastarter_training_memory_consolidation":
        return (kind == "gcastarter.strategic_memory" and
                str(payload.get("status") or "").casefold() == "review_started")
    if capability_id == "gcastarter_model_arbitration":
        return kind == "gamescaling.arbitration" and payload.get("candidate_source") in {
            "gamescaling", "codex_app_server"}
    if capability_id == "gcastarter_agent57_strategy_selection":
        return kind == "gcastarter.adaptive_strategy"
    if capability_id == "gcastarter_visible_score_feedback":
        return kind == "gcastarter.score_observation"
    if capability_id == "gcastarter_debug_evidence":
        return kind == "gcastarter.debug_evidence" and str(payload.get("state")) == "started"
    if capability_id == "lumine_dynamic_prompt_composition":
        return kind == "lumine.prompt_composition"
    if capability_id == "lumine_cpu_visual_monitoring":
        return kind == "lumine_cpu.assessment"
    if capability_id == "lumine_cpu_action_arbitration":
        return kind in {"lumine_cpu.assessment", "lumine.inference_attempt"}
    if capability_id == "lumine_cpu_verified_recovery":
        return (kind == "lumine_cpu.assessment" and
                (bool(payload.get("stagnated")) or bool(payload.get("recovery_trigger"))))
    if capability_id == "lumine_action_execution":
        action = payload.get("action") if isinstance(payload.get("action"), Mapping) else {}
        params = action.get("params") if isinstance(action.get("params"), Mapping) else {}
        steps = params.get("steps", ()) if isinstance(params, Mapping) else ()
        has_keys = any(step.get("keys") or step.get("buttons") for step in steps
                       if isinstance(step, Mapping))
        return (kind == "agent.decision" and payload.get("controller_id") == "lumine2" and
                (has_keys or action.get("tool") == "scroll"))
    if capability_id == "runtime_initialization":
        return kind == "episode.started"
    if capability_id == "entity_discovery":
        return ((kind == "capability.request_routed" and "entity" in _request_type(event)) or
                kind == "strategy.event" and any(word in str(payload.get("kind", "")).casefold()
                    for word in ("entity", "target", "opportunity")))
    if capability_id == "objective_understanding":
        return kind == "capability.request_routed" and "objective" in _request_type(event)
    if capability_id == "cpu_exploration_action_execution":
        return ((kind == "agent.decision" and
                 str(payload.get("controller_id") or "") != "lumine2") or
                kind == "learning.action_trial")
    if capability_id in {"strategic_llm_scheduling_guidance",
                          "objective_understanding", "semantic_learning", "productive_persistence"}:
        return (kind == "agent.decision" or capability_id == "productive_persistence" and
            kind in {"learning.action_trial", "learning.persistent_memory"})
    if capability_id == "visual_capture_processing":
        return kind == "observation.available"
    if capability_id == "lifecycle_recognition_recovery":
        return kind in {"observation.available", "gcastarter.script_arbitration"}
    if capability_id == "entity_tracking":
        return kind in {"observation.available", "agent.decision"}
    if capability_id == "dynamic_cpu_candidate_generation":
        return kind == "cpu.dynamic_candidate_evaluation"
    if capability_id == "objective_indicator_extraction":
        return kind in {"objective.initialized", "capability.indicator_discovery",
                        "reward.indicator_measurement", "reward.measurement_skipped"}
    if capability_id == "objective_reward_learning":
        return kind == "observation.available" and bool(active_indicators)
    if capability_id == "reusable_behaviors":
        return kind == "strategy.event" or (kind == "agent.decision" and payload.get("selected_execution_mode") in {"behavior", "reusable_behavior"})
    if capability_id == "mechanics_discovery_experimentation":
        return kind == "strategy.event" and any(word in str(payload.get("kind", "")).casefold()
            for word in ("mechanic", "uncertain", "objective_unexplained"))
    if capability_id in {"tactical_inference", "adaptive_tactical_visual_input"}:
        return kind == "agent.decision"
    if capability_id == "local_evaluator_scoring":
        return kind == "evaluator.score"
    if capability_id == "player_identification_input_movement":
        return kind in {"spatial.world_state", "input.dispatched"}
    if capability_id in {"camera_movement_estimation_compensation", "entity_velocity_trajectory_prediction",
                          "spatial_world_model_resource_navigation"}:
        return kind == "observation.available"
    if capability_id == "spatial_frontier_exploration":
        return (kind == "spatial.world_state" and
            bool(payload.get("player_position_available")) and
            _integer(payload.get("navigation_semantic_target_count")) == 0)
    if capability_id == "verified_route_step_feedback":
        return (kind in {"lumine_cpu.navigation_arbitration", "gamescaling.navigation_arbitration"} and
                payload.get("route_action_selected") is True and
                payload.get("route_step_tracking_started") is True)
    if capability_id == "predictive_interception_collision_avoidance":
        return (kind in {"cpu.dynamic_candidate_evaluation", "spatial.world_state"} or
            kind in {"lumine_cpu.arbitration", "gamescaling.arbitration"} and
            _finite_number(payload.get("predicted_collision_penalty")) > 0)
    if capability_id == "multi_frame_strategic_visual_context":
        return kind == "model.request"
    if capability_id == "autonomous_cpu_object_discovery":
        return kind in {"observation.available", "cpu.dynamic_candidate_evaluation"}
    if capability_id in {"adaptive_spatial_motion_model", "visual_navigation_reconstruction"}:
        return kind in {"observation.available", "spatial.world_state"}
    if capability_id == "short_horizon_spatial_control":
        return kind in {"agent.decision", "cpu.dynamic_candidate_evaluation"}
    return False


def _is_error(event: Mapping[str, Any], capability_id: str) -> bool:
    kind = str(event.get("event_type") or "").casefold()
    payload = _payload(event)
    if capability_id in _V9_DIALOGUE_CAPABILITIES:
        return _v9_dialogue_evidence(kind, payload, capability_id, "error")
    if capability_id in _V4_ARCHITECTURAL_CAPABILITIES:
        return _v4_architecture_evidence(kind, payload, capability_id, "error")
    if capability_id == "gcastarter_training_memory_consolidation":
        return kind == "gcastarter.strategic_memory" and payload.get("status") == "failed"
    if capability_id == "gcastarter_named_native_actions":
        return (kind == "gca_v4.named_action_execution" and
                payload.get("state") in {"failed", "unavailable"})
    if capability_id == "gcastarter_semantic_visual_grounding":
        return kind == "gca_v4.semantic_grounding" and payload.get("state") == "failed"
    if capability_id in _VISUAL_BEHAVIOUR_IDS:
        return _visual_behaviour_evidence(kind, payload, capability_id, "error")
    if capability_id == "gcav4_tesseract_lifecycle":
        return kind == "gcav4.lifecycle_ocr" and payload.get("state") == "failed"
    if capability_id == "async_visual_semantic_observation":
        return kind == "visual.semantic_observation" and str(payload.get("state")) in {
            "invalid_response"}
    state = str(payload.get("state") or payload.get("status") or "").casefold()
    if capability_id == "gcav4_objective_indicator_discovery":
        return (kind == "model.response" and payload.get("prompt_variant") == "v9" and
            any(row.get("field") == "objective_indicators"
                for row in payload.get("object_rejections", ()) if isinstance(row, Mapping)))
    if capability_id == "gcastarter_strategic_llm_measurements":
        return (kind == "model.response" and state in {
            "failed", "invalid", "timeout", "timed_out"} and
            str(payload.get("request_type") or "") == "strategic_scripts" and
            str(payload.get("strategic_prompt_variant") or "").lower() == "v6")
    if capability_id == "gcastarter_gameplay_outcome_assessment":
        return (kind == "gcastarter.gameplay_outcome_assessment_rejected" or
            kind == "model.response" and state in {
                "failed", "invalid", "timeout", "timed_out"} and
            str(payload.get("request_type") or "") == "strategic_scripts")
    if capability_id == "gcastarter_strategic_recovery_assistance":
        return (kind == "model.response" and
            str(payload.get("request_type") or "") == "strategic_recovery" and
            state in {"failed", "timeout", "timed_out", "invalid"})
    if capability_id == "gcastarter_ppocr_service":
        return kind == "gcastarter.ppocrv5" and state in {
            "worker_error", "error", "failed", "timeout", "timed_out"}
    if capability_id == "standalone_lumine_inference":
        return kind == "lumine.inference_attempt" and state in {
            "failed", "timeout", "timed_out", "connection_failed", "parsing_failed", "translation_failed"}
    if capability_id == "gamescaling_async_proposals":
        return kind == "gamescaling.inference_attempt" and state in {
            "failed", "timeout", "timed_out", "connection_failed", "parsing_failed", "translation_failed"}
    if capability_id == "gamescaling_execution_history":
        return kind == "gamescaling.inference_attempt" and state in {
            "failed", "timeout", "timed_out", "connection_failed", "parsing_failed", "translation_failed"}
    if capability_id == "gcastarter_qwen_inference":
        return kind == "gcastarter.qwen.inference" and state in {"failed", "timeout", "timed_out", "invalid"}
    if capability_id == "gcastarter_qwen_execution_history":
        return kind == "gcastarter.qwen.inference" and state in {"failed", "timeout", "timed_out"}
    if capability_id == "gcastarter_qwen_arbitration":
        return (kind == "gamescaling.arbitration" and
                payload.get("candidate_source") == "qwen" and
                payload.get("selected") is not True)
    if capability_id == "gcastarter_model_inference":
        return ((kind == "gamescaling.inference_attempt" and state in {
            "failed", "timeout", "timed_out", "connection_failed", "parsing_failed", "translation_failed"}) or
            (kind == "gcastarter.codex.inference" and state in {"failed", "timeout", "timed_out"}) or
            (kind == "model.response" and
             str(payload.get("request_type") or "") == "strategic_scripts" and
             state in {"failed", "timeout", "timed_out", "invalid"}))
    if capability_id == "gcastarter_strategic_script_queue":
        return (kind == "model.response" and
            str(payload.get("request_type") or "") == "strategic_scripts" and
            state in {"failed", "timeout", "timed_out", "invalid"})
    if capability_id == "gcastarter_target_oriented_cpu_navigation":
        return (kind == "gcastarter.target_navigation" and payload.get("state") in {
            "player_unlocated", "target_unlocated", "movement_timeout",
            "movement_unreliable"})
    if capability_id == "gcastarter_model_execution_history":
        return (kind == "gamescaling.inference_attempt" and state in {
            "failed", "timeout", "timed_out", "connection_failed", "parsing_failed", "translation_failed"})
    if capability_id == "gcastarter_model_arbitration":
        return (kind == "gamescaling.arbitration" and
                payload.get("candidate_source") in {"gamescaling", "codex_app_server"} and
                payload.get("selected") is not True)
    if capability_id == "gcastarter_agent57_strategy_selection":
        return kind == "gcastarter.adaptive_strategy" and state in {"failed", "error"}
    if capability_id == "gcastarter_visible_score_feedback":
        return kind == "gcastarter.score_observation" and state == "failed"
    if capability_id == "gcastarter_debug_evidence":
        return kind == "gcastarter.debug_evidence" and state in {"failed", "error"}
    if capability_id == "lumine_dynamic_prompt_composition":
        return (kind == "lumine.prompt_composition" and
                (state in {"failed", "error"} or bool(payload.get("error_type"))))
    if capability_id == "lumine_action_execution":
        return (kind in {"action.execution", "action.execution_feedback", "runtime.execution_error"} and
                payload.get("controller_id") == "lumine2" and state in {"error", "failed", "failure"})
    if capability_id == "lumine_cpu_visual_monitoring":
        return (kind == "lumine_cpu.assessment" and
                (state in {"error", "failed", "failure"} or
                 bool(payload.get("error") or payload.get("exception"))))
    if capability_id == "lumine_cpu_action_arbitration":
        return kind == "lumine_cpu.arbitration" and state in {"error", "failed", "failure"}
    if capability_id == "spatial_frontier_exploration":
        return (kind in {"lumine_cpu.navigation_arbitration", "gamescaling.navigation_arbitration"} and
            payload.get("navigation_target_role") == "frontier" and
            payload.get("route_action_selected") is False)
    explicit_error = bool(payload.get("error") or payload.get("exception")) or state in {"error", "failed", "failure"}
    target = str(payload.get("capability_id") or payload.get("capability") or "").casefold()
    config_key = _CAPABILITY_BY_ID[capability_id].config_key
    identified_for_capability = bool(target) and (
        target == capability_id or
        bool(config_key) and target == str(config_key).casefold() or
        capability_id in target)
    if identified_for_capability and explicit_error:
        return True
    if capability_id == "cpu_exploration_action_execution":
        return kind == "action.execution" and state in {"error", "failed", "failure"} or kind == "runtime.execution_error"
    if capability_id == "runtime_initialization":
        return kind in {"runtime.initialization_error", "runtime.startup_failed", "episode.initialization_failed"}
    if capability_id == "visual_capture_processing":
        return (kind.startswith(("visual.error", "visual.frame_error", "frame.error", "observation.capture_failed")) or
                kind == "cpu.visual_assessment" and state in {"error", "failed"})
    if capability_id == "lifecycle_recognition_recovery":
        return ((kind == "gca_v4.lifecycle_recovery" and state in {"failed", "unavailable"}) or
                kind.startswith(("lifecycle.error", "lifecycle.recognition_failed")))
    if capability_id == "strategic_llm_scheduling_guidance":
        return (kind in {"model.request_failed", "model.inference_error", "strategic.request_failed"} or
                kind == "gca_v4.strategy" and state in {"failed", "invalid", "incomplete"} or
                kind == "capability.validation_failed" and "strategic" in str(payload.get("component", "")) or
                kind == "capability.request_outcome" and state == "failed")
    if capability_id == "entity_discovery":
        return (kind in {"capability.entity_discovery_error", "visual.detector_definition_error"} or
                kind == "capability.validation_failed" and
                    "entity" in str(payload.get("capability", "")).casefold() or
                kind == "capability.request_outcome" and "entity" in _request_type(event) and state == "failed")
    if capability_id == "entity_tracking":
        return kind in {"visual.detector_error", "visual.tracking_error", "visual.entity_track_error",
                        "runtime.entity_tracking_error"}
    if capability_id == "objective_understanding":
        return (kind == "capability.objective_understanding_error" or
                kind == "capability.validation_failed" and "objective" in _request_type(event) or
                kind == "capability.request_outcome" and "objective" in _request_type(event) and state == "failed")
    if capability_id == "objective_indicator_extraction":
        return (kind in {"reward.extraction_failed", "reward.processing_error", "capability.indicator_extraction_error"} or
                kind == "capability.validation_failed" and "indicator" in str(payload.get("capability", "")).casefold())
    if capability_id == "objective_reward_learning":
        return kind in {"reward.extraction_failed", "reward.processing_error", "learning.objective_reward_error"}
    if capability_id == "semantic_learning":
        return kind in {"learning.semantic_error", "learning.context_error", "learning.action_effect_error"}
    if capability_id == "reusable_behaviors":
        return kind in {"behavior.error", "behavior.execution_failed"}
    if capability_id == "productive_persistence":
        return (kind in {"execution.persistence_error", "learning.persistence_error"} or
                kind == "learning.persistent_memory" and state in {"failed", "error"})
    if capability_id == "tactical_inference":
        return (kind in {"tactical.error", "tactical.request_failed"} or
                kind == "tactical.response" and state == "failed")
    if capability_id == "local_evaluator_scoring":
        return kind in {"evaluator.error", "evaluator.score_failed"}
    if capability_id == "mechanics_discovery_experimentation":
        return kind == "learning.mechanics_experiment" and state == "error"
    if capability_id.startswith("spatial_") or capability_id in {
            "player_identification_input_movement", "camera_movement_estimation_compensation",
            "entity_velocity_trajectory_prediction", "predictive_interception_collision_avoidance"}:
        return kind in {"spatial.error", "spatial.processing_failed"}
    return identified_for_capability and (explicit_error or kind.endswith(".error") or kind.endswith(".failed"))


def _events_for_game(events_by_episode: Mapping[str, list[dict[str, Any]]], game: str,
                     configured_games: Iterable[str]) -> list[dict[str, Any]]:
    selected: list[dict[str, Any]] = []
    normalized_game = game.casefold().replace("-", "_")
    normalized_configured = tuple(str(item).casefold().replace("-", "_")
                                  for item in configured_games)
    for episode, events in events_by_episode.items():
        for event in events:
            event_game = str(event.get("game_id") or "").casefold().replace("-", "_")
            episode_game = next((str(item).casefold().replace("-", "_")
                for item in normalized_configured
                if episode.casefold().replace("-", "_").endswith(str(item).casefold().replace("-", "_"))), "")
            event_matches = (event_game == normalized_game or
                event_game.endswith("_" + normalized_game) or
                event_game.endswith(":" + normalized_game))
            event_names_known_game = any(event_game == item or event_game.endswith("_" + item) or
                                         event_game.endswith(":" + item)
                                         for item in normalized_configured)
            matches = event_matches or (not event_names_known_game and episode_game == normalized_game)
            if matches:
                selected.append(event)
    return selected


def _assess_rows(events: list[dict[str, Any]], config: Mapping[str, Any]) -> list[dict[str, Any]]:
    staged_actions = {payload["action_id"]: payload for event in events
        if event.get("event_type") == "gcav4.action_selection" and
        (payload := _payload(event)).get("stage_id") and payload.get("action_id")}
    physical_stage_actions = {payload["gca_action_id"] for event in events
        if event.get("event_type") == "action.execution_feedback" and
        (payload := _payload(event)).get("actual_input") is True and
        payload.get("gca_action_id") in staged_actions}
    physical_stage_actions.update(action_id for action_id, selection in staged_actions.items()
        if (selection.get("action_signature") or [None])[0] == "wait")
    output = []
    for definition in CAPABILITY_CATALOGUE:
        enabled = _enabled(definition, config)
        opportunities = activations = successes = errors = 0
        evidence_types: set[str] = set()
        seen: set[str] = set()
        active_indicators: set[str] = set()
        for index, event in enumerate(events):
            identity = _event_identity(event, index)
            if identity in seen:
                continue
            seen.add(identity)
            kind = str(event.get("event_type") or "")
            payload = _payload(event)
            if kind == "reward.indicators_discovered":
                registration = payload.get("registration")
                if isinstance(registration, Mapping) and _integer(registration.get("registered_count")) > 0:
                    active_indicators.update(str(item) for item in registration.get("indicator_ids", ()) if item)
                active_indicators.update(str(item) for item in payload.get("indicator_ids", ()) if item)
            if _opportunity(event, definition.capability_id, active_indicators):
                opportunities += 1
                evidence_types.add(kind)
            if _activation(event, definition.capability_id):
                activations += 1
                evidence_types.add(kind)
            stage_feedback = (definition.capability_id == "gcav4_policy_stage_execution" and
                kind == "action.execution_feedback" and payload.get("gca_action_id") in staged_actions)
            if _successful(event, definition.capability_id) or (
                    stage_feedback and payload.get("state") == "completed" and
                    payload.get("gca_action_id") in physical_stage_actions):
                successes += 1
                evidence_types.add(kind)
            if _is_error(event, definition.capability_id) or (
                    stage_feedback and payload.get("state") in {"failed", "unavailable"}):
                errors += 1
                evidence_types.add(kind)
        if not enabled:
            status = "DISABLED"
            reason = "Configuration disables this capability."
        elif activations == 0 and successes == 0 and errors == 0:
            status = "NOT_EXERCISED"
            reason = (f"Enabled with {opportunities} activation opportunities, but no matching activation "
                      "was recorded in the authoritative trace.")
        elif successes == 0:
            status = "FAIL"
            reason = (f"Activated {activations} times but produced no successful outputs; "
                      f"{errors} runtime errors were recorded.")
        else:
            status = "PASS"
            reason = (f"Produced {successes} successful outputs across {activations} activations; "
                      f"{errors} runtime errors were recorded.")
        if evidence_types:
            reason += " Evidence: " + ", ".join(sorted(evidence_types)[:5]) + "."
        output.append({
            "capability_id": definition.capability_id,
            "capability": definition.name,
            "enabled": enabled,
            "activation_opportunities": opportunities,
            "activations": activations,
            "successful_outputs": successes,
            "runtime_errors": errors,
            "evidence_event_types": sorted(evidence_types),
            "status": status,
            "explanation": reason,
        })
    return output


def _aggregate_rows(game_rows: Mapping[str, list[dict[str, Any]]]) -> list[dict[str, Any]]:
    """Sum already-scoped game results so context cannot leak across episodes."""
    output = []
    for definition in CAPABILITY_CATALOGUE:
        rows = [next(row for row in game_rows[game]
                     if row["capability_id"] == definition.capability_id)
                for game in game_rows]
        enabled = any(row["enabled"] for row in rows)
        opportunities = sum(row["activation_opportunities"] for row in rows)
        activations = sum(row["activations"] for row in rows)
        successes = sum(row["successful_outputs"] for row in rows)
        errors = sum(row["runtime_errors"] for row in rows)
        evidence_types = sorted({kind for row in rows for kind in row.get("evidence_event_types", ())})
        if not enabled:
            status, reason = "DISABLED", "Configuration disables this capability."
        elif activations == 0 and successes == 0 and errors == 0:
            status = "NOT_EXERCISED"
            reason = (f"Enabled with {opportunities} activation opportunities across configured games, "
                      "but no matching activation was recorded in the authoritative trace.")
        elif successes == 0:
            status = "FAIL"
            reason = (f"Activated {activations} times but produced no successful outputs; "
                      f"{errors} runtime errors were recorded.")
        else:
            status = "PASS"
            reason = (f"Produced {successes} successful outputs across {activations} activations; "
                      f"{errors} runtime errors were recorded.")
        if evidence_types:
            reason += " Evidence: " + ", ".join(evidence_types[:5]) + "."
        output.append({
            "capability_id": definition.capability_id,
            "capability": definition.name,
            "enabled": enabled,
            "activation_opportunities": opportunities,
            "activations": activations,
            "successful_outputs": successes,
            "runtime_errors": errors,
            "evidence_event_types": evidence_types,
            "status": status,
            "explanation": reason,
        })
    return output


def build_capability_health(events_by_episode: Mapping[str, list[dict[str, Any]]],
                            config: Mapping[str, Any], results: Mapping[str, Any] | None = None
                            ) -> dict[str, Any]:
    """Summarize capability operation per configured game and across all traces."""
    del results  # Trace evidence is authoritative; result snapshots can be bounded.
    games = [str(item) for item in (config.get("games") or ())]
    grouped = {game: _events_for_game(events_by_episode, game, games) for game in games}
    all_events = [event for rows in events_by_episode.values() for event in rows]
    game_health = {game: _assess_rows(rows, config) for game, rows in grouped.items()}
    return {
        "catalogue_version": 1,
        "episodes": len(events_by_episode),
        "trace_events": len(all_events),
        "games": game_health,
        "aggregate": _aggregate_rows(game_health),
    }


def render_capability_health(health: Mapping[str, Any]) -> str:
    """Render compact benchmark-wide and per-game capability health tables."""
    def table(rows: list[Mapping[str, Any]]) -> list[str]:
        lines = ["| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |",
                 "|---|:---:|---:|---:|---:|---:|---|---|"]
        for row in rows:
            explanation = str(row.get("explanation", "")).replace("|", "\\|").replace("\n", " ")
            lines.append(
                f"| {row.get('capability')} | {'Yes' if row.get('enabled') else 'No'} | "
                f"{row.get('activation_opportunities', 0)} | {row.get('activations', 0)} | "
                f"{row.get('successful_outputs', 0)} | {row.get('runtime_errors', 0)} | "
                f"**{row.get('status')}** | {explanation} |")
        return lines

    lines = ["## Capability Health Summary", "",
        f"Catalogue v{health.get('catalogue_version', 'unknown')}; "
        f"{health.get('episodes', 0)} episodes and {health.get('trace_events', 0)} trace events assessed.", "",
        "PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded "
        "activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation "
        "counts use the capability-specific trace events listed in each explanation; errors are counted "
        "only when attributable to that capability.", "",
        "### Entire benchmark", ""]
    lines.extend(table(list(health.get("aggregate", []))))
    for game, rows in health.get("games", {}).items():
        lines.extend(["", f"### {game}", ""])
        lines.extend(table(list(rows)))
    return "\n".join(lines) + "\n"
