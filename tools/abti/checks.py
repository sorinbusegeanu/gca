"""Small deterministic checks for completed GGA benchmark artifacts."""
from __future__ import annotations

import math
import statistics
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .artifact_checks import artifact_checks
from .priority_checks import priority_evidence
from .runtime_evidence import episode_runtime
from .scheduling import scheduling_attribution

from gca.gga import OFFICIAL_GAME_ORDER, aggregate_gga_scores, load_practice_games, normalize_gga_score


@dataclass(frozen=True)
class Check:
    check_id: str
    category: str
    description: str
    expected: str


CHECKS = (
    Check("B-01", "benchmark", "Benchmark configuration correctness", "Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override."),
    Check("B-02", "benchmark", "Benchmark completion and game coverage", "All four official games completed and have evaluator scores."),
    Check("B-03", "benchmark", "Score calculation correctness", "Normalized scores and the unweighted aggregate match the official calculation."),
    Check("B-04", "benchmark", "Reference benchmark compatibility", "Comparisons identify protocol-compatible references."),
    Check("T-01", "trace", "Trace schema integrity", "Trace events are valid JSON objects with required fields."),
    Check("T-02", "trace", "Trace event uniqueness and sequence integrity", "Event IDs are unique and sequence numbers increase."),
    Check("T-03", "trace", "Trace persistence errors and dropped events", "Trace writers report no drops or persistence errors."),
    Check("T-04", "tactical", "Tactical recommendation age and processing stages", "Tactical recommendations are fresh at arbitration and retain unique stage timing samples."),
    Check("T-05", "tactical", "Tactical decision influence and outcome evidence", "Agreement is distinct from changed decisions, dispatched actions and attributed outcomes."),
    Check("T-06", "trace", "Required trace artifact availability", "Each episode retains its authoritative trace and final runtime metrics artifact."),
    Check("R-01", "runtime", "Screenshot capture latency", "Capture latency stays within the configured threshold."),
    Check("R-02", "runtime", "Decision latency", "Decision latency stays within the configured threshold."),
    Check("R-03", "runtime", "Observation-to-action latency", "Observation-to-action latency stays within the configured threshold."),
    Check("R-04", "runtime", "Missed decision boundaries", "No decision boundaries are missed."),
    Check("R-05", "runtime", "Action execution errors and timeouts", "No action execution errors or decision timeouts occur."),
    Check("R-06", "model", "Model inference and response parsing failures", "Model inference and response parsing complete successfully."),
    Check("R-07", "lifecycle", "Request, proposal, macro and controller lifecycle reconciliation", "Recorded lifecycle starts resolve to completion, cancellation or explicit rejection."),
    Check("R-08", "runtime", "Input ownership and cleanup", "Input is owned by one executor and all held inputs are released at episode end."),
    Check("R-09", "runtime", "Action starvation", "Valid gameplay opportunities do not go unserved for prolonged intervals."),
    Check("R-10", "lifecycle", "Lifecycle ownership", "Unresolved lifecycle ownership yields to gameplay within the configured limit."),
    Check("R-11", "lifecycle", "Lifecycle telemetry completeness", "Lifecycle decisions record state and ownership consistently."),
    Check("R-12", "runtime", "Action accounting", "Completed high-level action counts reconcile to executor events."),
    Check("R-13", "runtime", "Action persistence and cancellation", "Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting."),
    Check("F2-02", "perception", "Screenshot freshness", "Decision starts within 200 ms after capture completion."),
    Check("F5-03", "strategy", "Proposal freshness", "Recorded acceptance age is within its configured budget."),
    Check("F6-03", "macro", "Macro horizon", "Adapted scheduled duration fits the configured macro horizon."),
    Check("F7-07", "runtime", "Dispatch reconciliation", "Supported completed commands have a matching physical dispatch."),
    Check("F9-04", "adaptation", "Rejection penalty attribution", "Attributed rejections have plausible preceding dispatch evidence."),
    Check("F9-05", "adaptation", "Contextual learning retention and trial interruption", "Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason."),
    Check("F6-04", "macro", "Macro rejection reasons", "Rejection and expiry records include a specific reason."),
    Check("M-05", "model", "Inference latency outliers", "Responses stay within their request deadline and any configured latency limit."),
    Check("F2-01", "perception", "Screenshot availability and integrity", "Referenced observation screenshots exist and decode."),
    Check("F1-01", "objective", "Primary objective initialization", "Each episode using structured objectives commits a primary objective."),
    Check("E-01", "F2", "Lifecycle uncertainty", "The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit."),
    Check("E-02", "F7", "Recovery exhaustion", "The fraction of observed lifecycle time spent exhausted stays below the configured limit."),
    Check("E-03", "F4", "Rejection attribution", "Recognized rejection cue onsets are attributed to actual actions when evidence supports it."),
    Check("E-04", "F1", "Objective initialization latency", "Primary objectives are committed within the configured time."),
    Check("E-05", "F1/F5", "Strategic initialization latency", "A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation."),
    Check("E-06", "F5/F8", "Strategic intervention effectiveness", "Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation."),
    Check("S-01", "F2/F3", "Spatial model latency and provenance", "V10 spatial updates remain below the decision budget and cite agent-visible sources."),
    Check("S-02", "F2/F3", "Validated player identity evidence", "Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures."),
    Check("V82-01", "reward", "Indicator discovery and objective association", "Discovered indicators have valid objective IDs, visible regions, and source observations."),
    Check("V82-02", "reward", "Indicator measurement integrity", "Measurements include finite values, confidence, timestamps, and source regions."),
    Check("V82-03", "reward", "Indicator temporal consistency", "Change events have ordered, scene-consistent source observations and stable identities."),
    Check("V82-04", "reward", "Objective reward semantics", "Reward classifications and normalized components are valid and bounded."),
    Check("V82-05", "reward", "Reward attribution", "Attributed outcomes reference eligible physical executions."),
    Check("V82-06", "learning", "Objective reward learning influence", "Only sufficiently attributed reward events alter CPU candidate estimates."),
    Check("V82-07", "learning", "Objective reward duplicate prevention", "Each reward event produces at most one learning update."),
    Check("V82-08", "isolation", "Evaluator isolation", "Reward inputs and events do not contain evaluator-side score data."),
    Check("V82-09", "runtime", "Objective extraction runtime budget", "Asynchronous extraction remains within its configured processing budget."),
    Check("V82-10", "evaluation", "Offline reward/progress alignment", "Agent reward events correlate directionally with evaluator progress only in offline analysis."),
)
CHECK_BY_ID = {check.check_id: check for check in CHECKS}
OFFICIAL_GAMES = OFFICIAL_GAME_ORDER
DEFAULT_THRESHOLDS = {"R-01": 0.5, "R-02": 2.0, "R-03": 2.0, "R-09": 8.0, "R-10": 8.0, "E-01": 0.5, "E-02": 0.25, "E-03": 0.5, "E-04": 60.0, "E-05-request-s": 2.0, "E-05-objective-s": 15.0, "E-05-guidance-s": 20.0, "E-06-horizon-s": 20.0, "E-02-min-attempts": 3, "E-02-min-success": 0.2, "V82-09": 0.02, "V82-10-min-pairs": 3, "V82-10-min-agreement": 0.5, "V82-10-horizon-s": 15.0}


def _all_events(events: Any) -> list[dict[str, Any]]:
    if isinstance(events, dict):
        # The enclosing trace artifact is the authoritative episode boundary.
        # Official GGA runtime events use an episode ID such as
        # ``gga-1:off_line`` while evaluator-only records use the run's episode
        # directory name. Preserve the container identity so checks can join
        # both streams without treating them as separate gameplay episodes.
        return [{**event, "_artifact_episode_id": str(episode_id)}
                for episode_id, group in events.items() for event in group]
    return list(events or [])


def _payload(event: dict[str, Any]) -> dict[str, Any]:
    value = event.get("payload")
    return value if isinstance(value, dict) else {}


def _episode_ref(event: dict[str, Any]) -> str:
    return str(event.get("_artifact_episode_id") or event.get("episode_id") or
               event.get("game_id") or "trace")


def _result(check: Check, status: str, explanation: str, *, occurrences: list[dict[str, Any]] = (),
            observed: Any = None, expected: str | None = None, severity: str = "medium") -> dict[str, Any]:
    games = sorted({str(e.get("game_id")) for e in occurrences if e.get("game_id")})
    episodes = sorted({_episode_ref(e) for e in occurrences})
    evidence = [{"event_id": e.get("event_id"), "timestamp": e.get("timestamp_utc") or e.get("timestamp_monotonic"),
                 "elapsed_gameplay_s": e.get("elapsed_gameplay_s"), "episode_id": e.get("episode_id"),
                 "artifact": (f"episodes/{e.get('episode_id')}/trace.jsonl" if e.get("episode_id") else None)}
                for e in occurrences[:12]]
    return {"check_id": check.check_id, "category": check.category, "description": check.description,
        "status": status, "severity": severity, "occurrence_count": len(occurrences),
        "affected_games": games, "affected_episodes": episodes, "observed": observed,
        "expected": expected or check.expected, "explanation": explanation, "evidence": evidence}


def _profile_mismatches(config: dict[str, Any]) -> list[dict[str, Any]]:
    extended_scope = config.get("benchmark_scope") == "extended_14_game"
    custom_subset = config.get("benchmark_scope") == "custom_game_subset"
    selected_games = list(config.get("games") or []) if custom_subset or extended_scope else list(OFFICIAL_GAMES)
    expected: dict[str, Any] = {"games": selected_games,
        "runs": 1, "seed": 67, "headless": True, "model": "gpt-6-luna"}
    if custom_subset:
        expected["benchmark_scope"] = "custom_game_subset"
    if extended_scope:
        expected["benchmark_scope"] = "extended_14_game"
    version = str(config.get("benchmark_version") or "")
    from gca.gga_benchmark import _version_execution_profile
    registered = _version_execution_profile(version)
    lumine_execution_profile = {}
    gamescaling_execution_profile = {}
    if version.startswith("V10.2."):
        if registered.get("agent") in {"lumine2", "lumine2-cpu"}:
            lumine_execution_profile = registered
        elif registered.get("agent") in {"gamescaling", "gcastarter"}:
            gamescaling_execution_profile = registered
    v82_modes = {"V8.2": "coach", "V8.2a": "observe", "V8.2b": "learn", "V8.2c": "coach"}
    v82_base = next((key for key in v82_modes if version == key or version.startswith(key + "-seed")), None)
    v888_variants = {"V8.8.8", "V8.8.8-A", "V8.8.8-B", "V8.8.8-C"}
    tactical_enabled_expected = version != "V8.8.8-A"
    capability_names = ["entity_discovery", "entity_tracking", "dynamic_cpu_candidates",
        "semantic_learning", "reusable_behaviors", "productive_persistence",
        "mechanics_experiments", "continuous_capture"]
    if tactical_enabled_expected:
        capability_names.append("tactical_vlm")
    experiment_profile = None
    if registered.get("starter_architecture") == "target_v4":
        backend = config.get("gcastarter_backend", "gamescaling")
        configured_model = (config.get("codex_app_server") if backend == "codex_app_server"
                            else config.get("gamescaling"))
        model = configured_model.get("model") if isinstance(configured_model, dict) else None
        expected.update({
            "agent": "gcastarter", "gcastarter_architecture": "target_v4",
            "gcastarter_strategic_prompt_variant": registered.get(
                "strategic_prompt_variant", "v8"), "runtime": "official-kaggle-gga",
            "duration_s_per_game": registered.get("duration_s_per_game", 300.0),
            "model": model or config.get("model"),
        })
    elif lumine_execution_profile:
        profile = lumine_execution_profile
        lumine_config = config.get("lumine2") if isinstance(config.get("lumine2"), dict) else {}
        expected.update({"agent": profile.get("agent", "lumine2"),
            "backend": "official Lumine 2 HTTP API",
            "runtime": "official-kaggle-gga",
            "runs": 1, "duration_s_per_game": profile.get("duration_s_per_game", 60.0),
            "model": lumine_config.get("model", config.get("model")), "seed": 67})
    elif gamescaling_execution_profile:
        profile = gamescaling_execution_profile
        gamescaling_config = config.get("gamescaling") if isinstance(
            config.get("gamescaling"), dict) else {}
        expected.update({"agent": registered.get("agent", "gamescaling"),
            "backend": "OpenAI-compatible vLLM GameScaling API",
            "runtime": "official-kaggle-gga", "runs": 1,
            "duration_s_per_game": profile.get("duration_s_per_game", 60.0),
            "model": gamescaling_config.get("model", config.get("model")), "seed": 67})
    elif version.startswith("V8.8.9-E"):
        from gca.gga_benchmark import _version_execution_profile
        experiment_profile = _version_execution_profile(version)
        expected.update({"agent": "hybrid", "hybrid_config": "V8.1",
            "hybrid_response_mode": "v8.1b-coaching",
            "response_contract_version": "gca-v8.1b-minimal-v1",
            "objective_reward_mode": experiment_profile.get("objective_reward_mode"),
            "backend": "codex_cli", "reasoning_effort": "medium", "model_thinking": "medium",
            "repeat_seed_policy": "same base seed for every repetition",
            "artifact_profile": "lean", "capabilities": experiment_profile.get("capabilities", {})})
        expected.update({"games": list(OFFICIAL_GAMES), "duration_s_per_game": 300.0,
            "runs": 1, "seed": 67})
    elif version in {"V10", "V10-A", "V10-B", "V10.1", "V10.2", "V10.2.0", "V10.2.1", "V10.3"}:
        from gca.gga_benchmark import _version_execution_profile
        profile = _version_execution_profile(version)
        expected.update({"agent": "hybrid", "hybrid_config": profile.get("hybrid_config"),
            "hybrid_response_mode": profile.get("response_mode"),
            "objective_reward_mode": profile.get("objective_reward_mode"),
            "backend": "codex_cli", "reasoning_effort": profile.get("reasoning_effort"),
            "model_thinking": profile.get("model_thinking"),
            "artifact_profile": profile.get("artifact_profile"),
            "runtime": "official-kaggle-gga",
            "capabilities": profile.get("capabilities", {}),
            "repeat_seed_policy": "same base seed for every repetition",
            "games": list(OFFICIAL_GAMES), "duration_s_per_game": 300.0})
    if version in {"V8.7", "V8.8", "V8.8.1", "V8.8.2", "V8.8.3", "V8.8.4", "V8.8.5", "V8.8.6", "V8.8.7", *v888_variants}:
        expected.update({"agent": "hybrid", "hybrid_config": "V8.1",
            "hybrid_response_mode": "v8.1b-coaching",
            "response_contract_version": "gca-v8.1b-minimal-v1",
            "objective_reward_mode": "coach", "backend": "codex_cli",
            "reasoning_effort": "medium", "model_thinking": "medium",
            "repeat_seed_policy": "same base seed for every repetition",
            "capabilities": {name: True for name in capability_names}})
        if version in {"V8.8", "V8.8.1", "V8.8.2", "V8.8.3", "V8.8.4", "V8.8.5", "V8.8.6", "V8.8.7", *v888_variants}:
            expected["artifact_profile"] = "lean"
    elif v82_base:
        expected.update({"runs": 1, "agent": "hybrid", "hybrid_config": "V8.1",
            "hybrid_response_mode": "v8.1b-coaching",
            "response_contract_version": "gca-v8.1b-minimal-v1",
            "objective_reward_mode": v82_modes[v82_base],
            "repeat_seed_policy": "same base seed for every repetition"})
        if v82_base == "V8.2":
            expected["capabilities"] = {
                "entity_discovery": True, "entity_tracking": True,
                "dynamic_cpu_candidates": True, "semantic_learning": True,
                "reusable_behaviors": True, "productive_persistence": True,
                "mechanics_experiments": True, "continuous_capture": True}
    elif version == "V8.1b-repeat":
        expected.update({"runs": 1, "agent": "hybrid", "hybrid_config": "V8.1",
            "hybrid_response_mode": "v8.1b-coaching",
            "response_contract_version": "gca-v8.1b-minimal-v1",
            "objective_reward_mode": "disabled", "repeat_seed_policy": "same base seed for every repetition"})
    if version in {"V7.1", "V8.0", "V8.0-corrected", "V8.1"}:
        contract_version = ("gca-v8.1-objectives-visual-v3" if version == "V8.1" else
                            "gca-v8.0-objectives-v2" if version == "V8.0-corrected" else
                            "gca-v8.0-objectives-v1" if version == "V8.0" else
                            "gca-v7.1-coaching-v1")
        expected.update({"agent": "hybrid", "hybrid_config": "V8.0" if version == "V8.0-corrected" else version,
            "hybrid_response_mode": "v8.1-coaching" if version == "V8.1" else
                "v8.0-coaching" if version in {"V8.0", "V8.0-corrected"} else "v7.1-coaching",
            "response_contract_version": contract_version,
            "backend": "codex_cli", "reasoning_effort": "medium", "model_thinking": "medium"})
        if version == "V8.1":
            expected["v81_features"] = {"visual_lifecycle": True,
                "action_rejection_feedback": True,
                "ocr_backend": "optional local tesseract"}
    if extended_scope:
        expected["games"] = selected_games
        expected["benchmark_scope"] = "extended_14_game"
    mismatches = []
    if extended_scope:
        from gca.benchmark import select_validated_ds01_cases
        expected_extended = list(OFFICIAL_GAMES) + [game for game, _task in select_validated_ds01_cases()]
        if (len(selected_games) != len(expected_extended) or
                set(selected_games) != set(expected_extended) or
                len(selected_games) != len(set(selected_games))):
            mismatches.append({"field": "games", "actual": selected_games,
                               "expected": "the four official and ten validated DS-01 games"})
    if custom_subset and (not selected_games or len(selected_games) != len(set(selected_games))
                          or not set(selected_games).issubset(OFFICIAL_GAMES)):
        mismatches.append({"field": "games", "actual": selected_games,
                           "expected": "a nonempty unique subset of official GGA games"})
    for key, value in expected.items():
        actual = config.get(key)
        if key == "games":
            same = sorted(actual or []) == sorted(value)
        elif key == "capabilities" and isinstance(actual, dict):
            same = all(actual.get(name) == item for name, item in value.items())
        elif key == "runtime" and isinstance(actual, dict):
            same = actual.get("name") == value
        elif key == "runs" and v82_base:
            # Older V8.2 ablation artifacts used three repetitions. Accept them
            # unchanged while allowing the current one-run standard protocol.
            same = isinstance(actual, int) and actual >= 1
        elif key == "runs" and version == "V8.1b-repeat":
            # Preserve prior repeated-control artifacts while the standard
            # profile now defaults to one run.
            same = isinstance(actual, int) and actual >= 1
        elif key == "duration_s_per_game":
            same = (actual == value or
                (isinstance(actual, (int, float)) and not isinstance(actual, bool) and
                 math.isfinite(float(actual)) and actual > 0 and
                 config.get("duration_override_s") == actual))
        elif key == "seed" and v82_base:
            same = isinstance(actual, int) and actual >= 0
        else:
            same = actual == value
        if not same:
            mismatches.append({"field": key, "actual": actual, "expected": value})
    artifact_profile = config.get("artifact_profile", "diagnostic")
    if artifact_profile not in {"lean", "diagnostic"}:
        mismatches.append({"field": "artifact_profile", "actual": artifact_profile,
                           "expected": "lean or diagnostic"})
    if version in {"V8.7", "V8.8", "V8.8.1", *v888_variants}:
        tactical = config.get("tactical_vlm") or {}
        expected_tactical = {"enabled": tactical_enabled_expected, "model": "Qwen/Qwen3.5-0.8B",
            "precision": "bfloat16", "thinking": "off"}
        if version in v888_variants:
            is_improved = version in {"V8.8.8", "V8.8.8-C"}
            is_baseline = version == "V8.8.8-A"
            expected_tactical.update({"response_mode": "structured" if is_improved else "numeric",
                "adaptive_visual_input": is_improved,
                "max_image_size": [768, 768] if is_improved else [384, 384]})
            if is_improved:
                expected_tactical["max_output_tokens"] = 128
            if is_baseline:
                expected_tactical["enabled"] = False
    if experiment_profile is not None:
        tactical = config.get("tactical_vlm") or {}
        expected_tactical = {"enabled": bool(experiment_profile.get("capabilities", {}).get("tactical_vlm")),
            "model": "Qwen/Qwen3.5-0.8B", "precision": "bfloat16", "thinking": "off",
            "response_mode": experiment_profile.get("tactical_response_mode"),
            "adaptive_visual_input": bool(experiment_profile.get("tactical_adaptive_visual_input")),
            "max_image_size": [int(experiment_profile.get("tactical_max_image", 384))] * 2}
        for name, expected_value in expected_tactical.items():
            if tactical.get(name) != expected_value:
                mismatches.append({"field": f"tactical_vlm.{name}",
                    "actual": tactical.get(name), "expected": expected_value})
        for name in ("max_visual_crops", "max_output_tokens"):
            expected_value = experiment_profile.get(
                "tactical_max_visual_crops" if name == "max_visual_crops" else "tactical_max_output_tokens")
            if expected_value is not None and tactical.get(name) != expected_value:
                mismatches.append({"field": f"tactical_vlm.{name}",
                    "actual": tactical.get(name), "expected": expected_value})
    actual_duration = config.get("duration_s_per_game")
    lumine_profile_duration = None
    gamescaling_profile_duration = None
    if lumine_execution_profile:
        lumine_profile_duration = lumine_execution_profile.get("duration_s_per_game")
    if gamescaling_execution_profile:
        gamescaling_profile_duration = gamescaling_execution_profile.get("duration_s_per_game")
    duration_valid = (isinstance(actual_duration, (int, float)) and
        not isinstance(actual_duration, bool) and math.isfinite(float(actual_duration)) and
        actual_duration > 0 and (actual_duration in {300, 600} or
            actual_duration == lumine_profile_duration or
            actual_duration == gamescaling_profile_duration or
            config.get("duration_override_s") == actual_duration))
    if not duration_valid:
        mismatches.append({"field": "duration_s_per_game", "actual": actual_duration,
            "duration_override_s": config.get("duration_override_s"),
            "expected": "positive 300/600 seconds, registered agent profile duration, or matching explicit duration_override_s"})
    return mismatches


def _objective_reward_checks(flat: list[dict[str, Any]], config: dict[str, Any],
                             thresholds: dict[str, float]) -> list[dict[str, Any]]:
    mode = config.get("objective_reward_mode") or (config.get("enabled_capabilities") or {}).get("objective_reward_mode") or "disabled"
    applicable = mode != "disabled" or any(str(e.get("event_type", "")).startswith("reward.") or
        e.get("event_type") == "learning.objective_reward" for e in flat)
    if not applicable:
        return [_result(CHECK_BY_ID[f"V82-{i:02d}"], "NOT_APPLICABLE",
            "Objective reward capability is disabled for this run.") for i in range(1, 11)]
    by_type: dict[str, list[dict[str, Any]]] = {}
    for event in flat:
        by_type.setdefault(str(event.get("event_type")), []).append(event)
    discoveries = by_type.get("reward.indicators_discovered", [])
    measures = by_type.get("reward.indicator_measurement", [])
    rewards = by_type.get("reward.objective_event", []) + by_type.get("learning.objective_reward", [])
    learning = by_type.get("learning.objective_reward", [])
    physical_ids = set()
    for event in by_type.get("input.dispatched", []):
        p = _payload(event)
        if p.get("execution_id"):
            physical_ids.add(str(p["execution_id"]))
        for key in ("event_id", "physical_dispatch_id"):
            if p.get(key):
                physical_ids.add(str(p[key]))
        physical_ids.update(str(value) for value in (event.get("correlations") or {}).values() if value)
    invalid_discovery = []
    for event in discoveries:
        p = _payload(event)
        rows = p.get("indicators") or []
        if not rows or any(not row.get("objective_id") or not row.get("region") or not row.get("source_observation_id")
                           for row in rows if isinstance(row, dict)):
            invalid_discovery.append(event)
    statuses = []
    statuses.append(_result(CHECK_BY_ID["V82-01"],
        "FAIL" if invalid_discovery else "PASS" if discoveries else "WARNING",
        f"Valid objective-linked indicator discoveries: {len(discoveries)-len(invalid_discovery)}/{len(discoveries)}.",
        occurrences=invalid_discovery, observed={"discovery_events": len(discoveries), "invalid": len(invalid_discovery)}))
    def valid_measurement_payload(payload: dict[str, Any]) -> bool:
        confidence, captured = payload.get("confidence"), payload.get("captured_at_monotonic_s")
        region, value = payload.get("source_region"), payload.get("value")
        if (not isinstance(confidence, (int, float)) or not math.isfinite(confidence) or not 0 <= confidence <= 1 or
                not isinstance(captured, (int, float)) or not math.isfinite(captured) or
                not payload.get("observation_id") or not isinstance(region, (list, tuple)) or len(region) != 4 or
                any(not isinstance(item, (int, float)) or not math.isfinite(item) for item in region)):
            return False
        if isinstance(value, (int, float)):
            return math.isfinite(value)
        if isinstance(value, (list, tuple)):
            return all(isinstance(item, (int, float)) and math.isfinite(item) for item in value)
        return value is None or isinstance(value, (bool, str))
    invalid_measurements = [e for e in measures if not valid_measurement_payload(_payload(e))]
    statuses.append(_result(CHECK_BY_ID["V82-02"],
        "FAIL" if invalid_measurements else "PASS" if measures else "INSUFFICIENT_EVIDENCE",
        "Measurement records include confidence, original observation and source region.",
        occurrences=invalid_measurements, observed={"measurements": len(measures), "invalid": len(invalid_measurements)}))
    bad_temporal = [e for e in rewards if _payload(e).get("classification") != "uncertain" and
        (not _payload(e).get("source_observation_id") or not _payload(e).get("previous_observation_id") or
         _payload(e).get("source_observation_id") == _payload(e).get("previous_observation_id"))]
    semantic_rewards = by_type.get("reward.objective_event", [])
    reward_ids = [_payload(e).get("reward_event_id") for e in semantic_rewards]
    duplicate_events = [e for e in semantic_rewards if reward_ids.count(_payload(e).get("reward_event_id")) > 1]
    statuses.append(_result(CHECK_BY_ID["V82-03"],
        "FAIL" if bad_temporal or duplicate_events else "PASS" if rewards else "INSUFFICIENT_EVIDENCE",
        "Reward change IDs and source observation order are consistent.",
        occurrences=bad_temporal + duplicate_events, observed={"reward_events": len(rewards), "invalid": len(bad_temporal), "duplicate_ids": len(duplicate_events)}))
    invalid_semantics = [e for e in rewards if _payload(e).get("classification") not in {"beneficial", "detrimental", "neutral", "uncertain"} or
        not isinstance(_payload(e).get("reward"), (int, float)) or not -1 <= float(_payload(e).get("reward", 0)) <= 1]
    statuses.append(_result(CHECK_BY_ID["V82-04"],
        "FAIL" if invalid_semantics else "PASS" if rewards else "INSUFFICIENT_EVIDENCE",
        "Reward labels are recognized and components remain normalized to [-1, 1].",
        occurrences=invalid_semantics, observed={"events": len(rewards), "invalid": len(invalid_semantics)}))
    attributed = [e for e in rewards if _payload(e).get("attributed_execution_ids")]
    bad_attribution = [e for e in attributed if not set(map(str, _payload(e).get("attributed_execution_ids", ()))) & physical_ids]
    statuses.append(_result(CHECK_BY_ID["V82-05"],
        "FAIL" if bad_attribution else "PASS" if attributed else "INSUFFICIENT_EVIDENCE",
        "Attributed reward events reference a physical-dispatch trace record.",
        occurrences=bad_attribution, observed={"attributed": len(attributed), "unmatched": len(bad_attribution)}))
    bad_learning = [e for e in learning if not _payload(e).get("candidate_id") or
        not _payload(e).get("attributed_execution_ids") or not _payload(e).get("applied_to_learning")]
    statuses.append(_result(CHECK_BY_ID["V82-06"],
        "FAIL" if bad_learning else "PASS" if learning else "INSUFFICIENT_EVIDENCE",
        "CPU updates require attributed execution, candidate identity and applied learning evidence.",
        occurrences=bad_learning, observed={"learning_updates": len(learning), "invalid": len(bad_learning)}))
    learned_ids = [_payload(e).get("reward_event_id") for e in learning]
    duplicate_learning = [e for e in learning if learned_ids.count(_payload(e).get("reward_event_id")) > 1]
    statuses.append(_result(CHECK_BY_ID["V82-07"],
        "FAIL" if duplicate_learning else "PASS" if learning else "INSUFFICIENT_EVIDENCE",
        "Each reward event is applied no more than once.", occurrences=duplicate_learning,
        observed={"learning_updates": len(learning), "duplicate_updates": len(duplicate_learning)}))
    def contains_evaluator(value: Any) -> bool:
        if isinstance(value, dict):
            return any(str(key).lower() in {"evaluator", "evaluator_score", "score_progress", "raw_score"} or contains_evaluator(item)
                       for key, item in value.items())
        if isinstance(value, list):
            return any(contains_evaluator(item) for item in value)
        return False
    leaked = [e for e in discoveries + measures + rewards + learning if contains_evaluator(_payload(e))]
    statuses.append(_result(CHECK_BY_ID["V82-08"], "FAIL" if leaked else "PASS" if measures or discoveries else "INSUFFICIENT_EVIDENCE",
        "Reward pipeline payloads are checked for evaluator-only fields.", occurrences=leaked,
        observed={"reward_records": len(discoveries + measures + rewards + learning), "leaks": len(leaked)}))
    latencies = []
    for event in flat:
        if event.get("event_type") not in {"agent.decision", "cpu.decision"}:
            continue
        hybrid = _payload(event).get("hybrid") or {}
        metric = hybrid.get("objective_reward_metrics") or {}
        latencies.extend(v for v in metric.get("processing_latency_s", [])
                         if isinstance(v, (int, float)) and math.isfinite(v))
    p95 = sorted(latencies)[max(0, math.ceil(.95 * len(latencies)) - 1)] if latencies else None
    statuses.append(_result(CHECK_BY_ID["V82-09"],
        "WARNING" if p95 is not None and p95 > thresholds["V82-09"] else "PASS" if latencies else "INSUFFICIENT_EVIDENCE",
        f"Asynchronous processing latency p95 compared with {thresholds['V82-09']:.3f}s.",
        observed={"samples": len(latencies), "p95_s": p95, "threshold_s": thresholds["V82-09"]}))
    alignment = _reward_score_alignment(flat, min_pairs=int(thresholds["V82-10-min-pairs"]),
                                        horizon_s=float(thresholds["V82-10-horizon-s"]))
    alignment_status = ("INSUFFICIENT_EVIDENCE" if alignment["pairs"] < thresholds["V82-10-min-pairs"]
        else "PASS" if alignment["directional_agreement"] >= thresholds["V82-10-min-agreement"]
        else "WARNING")
    statuses.append(_result(CHECK_BY_ID["V82-10"], alignment_status,
        "Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.",
        observed=alignment | {"minimum_pairs": thresholds["V82-10-min-pairs"],
            "minimum_directional_agreement": thresholds["V82-10-min-agreement"]}))
    for row in statuses:
        row["roadmap_milestone"] = "V8.2"
    return statuses


def _strategic_effectiveness_checks(flat: list[dict[str, Any]],
                                   thresholds: dict[str, float]) -> list[dict[str, Any]]:
    by_episode: dict[str, list[dict[str, Any]]] = {}
    for event in flat:
        by_episode.setdefault(_episode_ref(event), []).append(event)
    startup: dict[str, Any] = {}
    startup_failures: list[dict[str, Any]] = []
    for episode, events in by_episode.items():
        events.sort(key=lambda row: (row.get("sequence", 0), row.get("timestamp_monotonic", 0)))
        decisions = [row for row in events if row.get("event_type") == "agent.decision"]
        provisional = next((row for row in events if row.get("event_type") == "objective.provisional"), None)
        first_decision = decisions[0] if decisions else None
        first_observation = next((row for row in events if row.get("event_type") == "observation.available"), None)
        first_info_event = first_observation or first_decision
        first_info_t = (first_info_event.get("timestamp_monotonic") if first_info_event else None)
        routed = [row for row in events if row.get("event_type") == "capability.request_routed"
            and _payload(row).get("request_type") == "objective_understanding"]
        initialized = next((row for row in events if row.get("event_type") == "objective.initialized"), None)
        guidance = next((row for row in events if row.get("event_type") == "strategy.state_modified"
            and _payload(row).get("component") == "tactical_guidance"), None)
        first_decision_time = float(first_info_t) if isinstance(first_info_t, (int, float)) else None
        request_delay = (float(routed[0].get("timestamp_monotonic", 0)) - first_decision_time
            if routed and first_decision_time is not None else None)
        objective_delay = _payload(initialized).get("latency_s") if initialized else None
        guidance_delay = (float(guidance.get("timestamp_monotonic", 0)) - first_decision_time
            if guidance and first_decision_time is not None else None)
        request_id = (((routed[0].get("correlations") or {}).get("request_id") or
            _payload(routed[0]).get("request_id")) if routed else None)
        correlated = [row for row in events if request_id and (
            (row.get("correlations") or {}).get("request_id") == request_id or
            _payload(row).get("request_id") == request_id)]
        created = next((row for row in correlated if row.get("event_type") == "model.request.created"), None)
        response = next((row for row in correlated if row.get("event_type") == "model.response"), None)
        request_record = next((row for row in correlated if row.get("event_type") == "model.request"), None)
        validation = next((row for row in correlated if row.get("event_type") ==
            "capability.objective_validation_completed"), None)
        validation_failure = next((row for row in correlated if row.get("event_type") in {
            "capability.validation_failed", "capability.component_validation_failed"} and
            _payload(row).get("capability") == "objective_model"), None)
        response_payload = _payload(response) if response else {}
        validation_payload = _payload(validation) if validation else {}
        response_state = str(response_payload.get("state", "")).casefold()
        request_failed = bool(response_payload.get("error") or response_state in {
            "failed", "error", "timeout", "timed_out", "cancelled"})
        objective_valid = validation_payload.get("valid_objective")
        if request_failed:
            initialization_outcome = "failed"
        elif validation_failure or objective_valid is False:
            initialization_outcome = "rejected"
        elif initialized:
            initialization_outcome = "complete"
        elif routed and response is None and any(row.get("event_type") in {
                "inference.error", "model.request.failed", "capability.request_failed"}
                for row in correlated):
            initialization_outcome = "failed"
        elif routed:
            initialization_outcome = "incomplete"
        elif provisional:
            initialization_outcome = "missing_request"
        else:
            initialization_outcome = "not_observed"
        explicit_stages = _payload(initialized).get("stage_timings_s", {}) if initialized else {}
        if not isinstance(explicit_stages, dict):
            explicit_stages = {}
        created_delta = (float(created.get("timestamp_monotonic", 0)) -
            float(routed[0].get("timestamp_monotonic", 0)) if created and routed else None)
        response_latency = response_payload.get("latency_s")
        validation_latency = validation_payload.get("validation_latency_s")
        request_preparation = _payload(request_record).get("context_assembly_s") if request_record else None
        validation_completed_at = validation_payload.get("validation_completed_at_monotonic_s")
        commit_latency = (float(initialized.get("timestamp_monotonic", 0)) -
            float(validation_completed_at) if initialized and isinstance(validation_completed_at, (int, float))
            else None)
        stage_timings = {
            "scheduling_s": explicit_stages.get("scheduling_s", request_delay),
            "eligible_wait_s": (_payload(routed[0]).get("eligible_wait_s") if routed else None),
            "request_preparation_s": explicit_stages.get("request_preparation_s",
                request_preparation if request_preparation is not None else created_delta),
            "route_to_request_created_s": created_delta,
            "inference_s": explicit_stages.get("inference_s", response_latency),
            "validation_s": explicit_stages.get("validation_s", validation_latency),
            "commit_s": explicit_stages.get("commit_s", commit_latency),
        }
        late = (request_delay is None or request_delay > thresholds["E-05-request-s"] or
            not isinstance(objective_delay, (int, float)) or
            objective_delay > thresholds["E-05-objective-s"] or
            not isinstance(guidance_delay, (int, float)) or
            guidance_delay > thresholds["E-05-guidance-s"])
        if initialized and late:
            initialization_outcome = "late"
        row = {"provisional_before_first_decision": bool(provisional and first_decision and
            provisional.get("sequence", 0) < first_decision.get("sequence", 0) and
            _payload(provisional).get("available_before_decision")),
            "objective_request_delay_s": request_delay,
            "validated_objective_delay_s": objective_delay,
            "actionable_guidance_delay_s": guidance_delay,
            "initialization_outcome": initialization_outcome,
            "request_id": request_id,
            "stage_timings_s": stage_timings,
            "first_observation_id": (_payload(provisional).get("first_observation_id") if provisional else None)}
        startup[episode] = row
        needs_initialization = bool(provisional or routed or initialized)
        if needs_initialization and (not row["provisional_before_first_decision"] or
                initialization_outcome in {"missing_request", "failed", "rejected", "incomplete", "late"} or late):
            startup_failures.append({"episode_id": episode, "game_id": events[0].get("game_id") if events else None,
                "event_id": (initialized or validation_failure or response or provisional or
                    (routed[0] if routed else {})).get("event_id"),
                "issue": initialization_outcome,
                "observed": row})
    startup_status = ("INSUFFICIENT_EVIDENCE" if not any(
            item.get("initialization_outcome") != "not_observed" for item in startup.values()) else
        "WARNING" if startup_failures else "PASS")

    horizon = float(thresholds["E-06-horizon-s"])
    guidance_events = [row for row in flat if row.get("event_type") == "strategy.guidance_influence"
        and (_payload(row).get("applicable") or _payload(row).get("candidate_scores_modified") or
             _payload(row).get("action_selection_changed"))]
    progress_events = [row for row in flat if row.get("event_type") in {
        "learning.objective_reward", "reward.objective_event"} and
        _payload(row).get("classification") == "beneficial" and
        _payload(row).get("attributed_execution_ids")]
    associations = []
    effectiveness_failures = []
    for guidance_event in guidance_events:
        ep = _episode_ref(guidance_event)
        start = guidance_event.get("elapsed_gameplay_s")
        subsequent = [event for event in progress_events if _episode_ref(event) == ep and
            isinstance(start, (int, float)) and isinstance(event.get("elapsed_gameplay_s"), (int, float)) and
            0 <= float(event["elapsed_gameplay_s"]) - float(start) <= horizon]
        associations.append({"episode_id": ep, "guidance_event_id": guidance_event.get("event_id"),
            "guidance_request_id": (guidance_event.get("correlations") or {}).get("request_id"),
            "objective_progress_events": [event.get("event_id") for event in subsequent]})
        if not subsequent:
            effectiveness_failures.append({"event_id": guidance_event.get("event_id"),
                "episode_id": guidance_event.get("episode_id"),
                "game_id": guidance_event.get("game_id"),
                "timestamp_monotonic": guidance_event.get("timestamp_monotonic"),
                "elapsed_gameplay_s": guidance_event.get("elapsed_gameplay_s")})
    positive = sum(bool(row["objective_progress_events"]) for row in associations)
    observed = {"applicable_guidance_events": len(guidance_events),
        "guidance_followed_by_attributed_progress": positive,
        "association_rate": positive / len(associations) if associations else None,
        "horizon_s": horizon, "associations": associations[:32],
        "interpretation": "temporal association only; no causal claim"}
    effectiveness_status = "INSUFFICIENT_EVIDENCE" if not guidance_events else "PASS" if positive else "WARNING"
    return [
        _result(CHECK_BY_ID["E-05"], startup_status,
            "Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.",
            occurrences=startup_failures, observed={"episodes": startup,
                "targets_s": {"request": thresholds["E-05-request-s"],
                    "objective": thresholds["E-05-objective-s"],
                    "guidance": thresholds["E-05-guidance-s"]}}),
        _result(CHECK_BY_ID["E-06"], effectiveness_status,
            "Applicable strategic guidance followed by attributable beneficial objective reward within the window.",
            occurrences=effectiveness_failures, observed=observed),
    ]


def _reward_score_alignment(flat: list[dict[str, Any]], *, min_pairs: int,
                            horizon_s: float) -> dict[str, Any]:
    """Compare reward signs with later evaluator changes using trace-local clocks."""
    observations: dict[tuple[str, str], float] = {}
    scores: dict[str, list[tuple[float, float]]] = {}
    reward_events = []
    objective_events_total = 0
    uncertain_measurements = 0
    attributed_reward_events = 0
    learning_eligible_reward_events = 0
    for event in flat:
        episode = str(event.get("episode_id") or "")
        kind, payload = event.get("event_type"), _payload(event)
        if kind == "observation.available":
            obs_id = str(payload.get("observation_id") or (event.get("correlations") or {}).get("observation_id") or "")
            elapsed = payload.get("elapsed_s")
            if obs_id and isinstance(elapsed, (int, float)) and math.isfinite(elapsed):
                observations[(episode, obs_id)] = float(elapsed)
        elif kind == "evaluator.score":
            reading = payload.get("reading")
            value = reading.get("value") if isinstance(reading, dict) else None
            elapsed = event.get("elapsed_gameplay_s", payload.get("t"))
            if isinstance(value, (int, float)) and math.isfinite(value) and isinstance(elapsed, (int, float)) and math.isfinite(elapsed):
                scores.setdefault(episode, []).append((float(elapsed), float(value)))
        elif kind == "reward.objective_event":
            objective_events_total += 1
            if payload.get("classification") == "uncertain":
                uncertain_measurements += 1
                continue
            if payload.get("classification") not in {"beneficial", "detrimental"}:
                continue
            reward_events.append((episode, payload))
            attributed_reward_events += bool(payload.get("attributed_execution_ids"))
            learning_eligible_reward_events += bool(payload.get("learning_eligible"))
    aligned = []
    for episode, payload in reward_events:
        classification, reward = payload.get("classification"), payload.get("reward")
        if classification not in {"beneficial", "detrimental"} or not isinstance(reward, (int, float)) or reward == 0:
            continue
        obs_id = str(payload.get("source_observation_id") or "")
        event_time = observations.get((episode, obs_id), payload.get("elapsed_s"))
        if not isinstance(event_time, (int, float)):
            continue
        samples = sorted(scores.get(episode, []))
        before = [sample for sample in samples if sample[0] <= float(event_time)]
        after = [sample for sample in samples if float(event_time) < sample[0] <= float(event_time) + horizon_s]
        if before and after:
            aligned.append({"classification": classification, "reward": float(reward),
                "evaluator_score_delta": after[0][1] - before[-1][1]})
    agreements = [((row["evaluator_score_delta"] > 0) if row["classification"] == "beneficial"
                  else (row["evaluator_score_delta"] < 0)) for row in aligned]
    return {"pairs": len(aligned), "objective_events_total": objective_events_total,
        "reward_events": len(reward_events), "uncertain_measurements": uncertain_measurements,
        "attributed_reward_events": attributed_reward_events,
        "learning_eligible_reward_events": learning_eligible_reward_events,
        "score_samples": sum(map(len, scores.values())),
        "directional_agreement": sum(agreements) / len(agreements) if agreements else None,
        "aligned": aligned, "horizon_s": horizon_s}


def run_checks(events: Any, *, config: dict[str, Any], results: dict[str, Any],
               references: list[dict[str, Any]], malformed: list[str] | None = None,
               thresholds: dict[str, float] | None = None,
               episode_paths: dict[str, Path] | None = None,
               artifact_read_errors: list[str] | None = None) -> list[dict[str, Any]]:
    """Run the registered checks over one benchmark without model inference."""
    flat = _all_events(events)
    by_episode = events if isinstance(events, dict) else {}
    thresholds = {**DEFAULT_THRESHOLDS, **(thresholds or {})}
    run_rows = [run for run in results.get("runs", []) if isinstance(run, dict)]
    if not run_rows:
        fallback_games = results.get("games", {})
        run_rows = [{"aggregate_score": results.get("aggregate_score"),
                     "games": list(fallback_games.values()) if isinstance(fallback_games, dict) else fallback_games}]
    game_rows = [row for run in run_rows for row in run.get("games", []) if isinstance(row, dict)]
    games = {str(row.get("game_id")): row for row in game_rows}
    checks: list[dict[str, Any]] = []
    mismatches = _profile_mismatches(config)
    checks.append(_result(CHECK_BY_ID["B-01"], "FAIL" if mismatches else "PASS",
        "Benchmark configuration does not match the declared profile or its duration is invalid." if mismatches else "Configuration matches the declared profile and records its actual duration.",
        observed=mismatches if mismatches else {k: config.get(k) for k in ("benchmark_version", "games", "duration_s_per_game", "duration_override_s", "runs", "seed", "headless", "agent", "model", "reasoning_effort")}))

    spatial_enabled = bool((config.get("capabilities") or {}).get("spatial_world_model"))
    spatial_events = [event for event in flat if event.get("event_type") == "spatial.world_state"]
    if not spatial_enabled:
        checks.extend([
            _result(CHECK_BY_ID["S-01"], "NOT_APPLICABLE", "V10 spatial world modelling is disabled by the execution profile."),
            _result(CHECK_BY_ID["S-02"], "NOT_APPLICABLE", "V10 spatial world modelling is disabled by the execution profile.")])
    elif not spatial_events:
        checks.extend([
            _result(CHECK_BY_ID["S-01"], "INSUFFICIENT_EVIDENCE", "No spatial.world_state trace events were recorded."),
            _result(CHECK_BY_ID["S-02"], "INSUFFICIENT_EVIDENCE", "No input-grounded spatial identity events were recorded.")])
    else:
        spatial_payloads = [_payload(event) for event in spatial_events]
        latencies = [float(item["processing_ms"]) for item in spatial_payloads
            if isinstance(item.get("processing_ms"), (int, float)) and
            math.isfinite(float(item["processing_ms"]))]
        latency_p95 = (sorted(latencies)[min(len(latencies)-1, math.ceil(.95*len(latencies))-1)]
                       if latencies else None)
        provenance_ok = all(item.get("evaluator_data_used") is False and
            item.get("source_observation_id") for item in spatial_payloads)
        latency_ok = latency_p95 is not None and latency_p95 <= 200.0
        checks.append(_result(CHECK_BY_ID["S-01"], "FAIL" if not provenance_ok or
            (latency_p95 is not None and not latency_ok) else
            "PASS" if latency_ok else "INSUFFICIENT_EVIDENCE",
            "Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.",
            occurrences=spatial_events, observed={"updates": len(spatial_events),
                "processing_p95_ms": latency_p95, "decision_budget_ms": 200,
                "source_observations_complete": provenance_ok,
                "evaluator_data_excluded": provenance_ok}))
        confirmed_identity = [event for event, payload in zip(spatial_events, spatial_payloads)
            if payload.get("player_track_id") and
            isinstance(payload.get("player_identity_confidence"), (int, float)) and
            float(payload["player_identity_confidence"]) >= .6 and
            payload.get("player_identity_provenance") in {
                "confirmed_input_motion_correlation",
                "validated_semantic_player_identification",
                "semantic_visual+confirmed_input_motion_correlation"}]
        motion_identity = [event for event, payload in zip(spatial_events, spatial_payloads)
            if payload.get("player_track_id") and
            isinstance(payload.get("player_identity_confidence"), (int, float)) and
            float(payload["player_identity_confidence"]) >= .6 and
            "input_motion_correlation" in str(payload.get("player_identity_provenance", ""))]
        semantic_identity = [event for event, payload in zip(spatial_events, spatial_payloads)
            if payload.get("player_track_id") and
            isinstance(payload.get("player_identity_confidence"), (int, float)) and
            float(payload["player_identity_confidence"]) >= .6 and
            "semantic" in str(payload.get("player_identity_provenance", ""))]
        unconfirmed_semantic_tracks = [event for event in flat
            if event.get("event_type") == "visual.entity_track" and
               str(_payload(event).get("semantic_role", "")).casefold() in {"player", "avatar"}]
        physical_inputs = [event for event in flat if event.get("event_type") in {
            "input.dispatched", "action.input", "input.dispatch"}]
        accepted_semantic_claims = 0
        for payload in spatial_payloads:
            identity = payload.get("identity_diagnostics")
            claims = identity.get("semantic_claims") if isinstance(identity, dict) else None
            if isinstance(claims, dict):
                try:
                    accepted_semantic_claims += max(0, int(claims.get("accepted_count", 0) or 0))
                except (TypeError, ValueError, OverflowError):
                    pass
        status = ("PASS" if confirmed_identity else
                  "WARNING" if physical_inputs or unconfirmed_semantic_tracks else "INSUFFICIENT_EVIDENCE")
        checks.append(_result(CHECK_BY_ID["S-02"], status,
            "Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy." if confirmed_identity else
            "Player identity was not confirmed by semantic or input-motion evidence; visual role claims remain unverified.",
            occurrences=confirmed_identity or physical_inputs or unconfirmed_semantic_tracks,
            observed={"spatial_updates": len(spatial_events),
                "confirmed_identity_observations": len(confirmed_identity),
                "semantic_identity_observations": len(semantic_identity),
                "motion_identity_observations": len(motion_identity),
                "accepted_semantic_claims": accepted_semantic_claims,
                "physical_input_events": len(physical_inputs),
                "accuracy_requires_annotated_fixtures": True},
            severity="medium"))

    configured_games = [str(game) for game in (config.get("games") or OFFICIAL_GAMES)]
    expected_runs = int(config.get("runs", len(run_rows) or 1))
    coverage_rows = []
    for run_index, run in enumerate(run_rows, 1):
        run_id = str(run.get("run_id") or run_index)
        rows = [row for row in run.get("games", []) if isinstance(row, dict)]
        by_game: dict[str, list[dict[str, Any]]] = {}
        for row in rows:
            by_game.setdefault(str(row.get("game_id")), []).append(row)
        missing_games = []
        for game in configured_games:
            matching = by_game.get(game, [])
            if (len(matching) != 1 or matching[0].get("status") != "complete" or
                    not isinstance(matching[0].get("raw_score"), (int, float)) or
                    not math.isfinite(matching[0].get("raw_score"))):
                missing_games.append(game)
        coverage_rows.append({"run_id": run_id, "covered": len(configured_games) - len(missing_games),
            "expected": len(configured_games), "missing": missing_games})
    missing_runs = max(0, expected_runs - len(run_rows))
    bad_runs = [row for row in coverage_rows if row["missing"]]
    coverage_ok = len(run_rows) == expected_runs and not bad_runs
    checks.append(_result(CHECK_BY_ID["B-02"], "PASS" if coverage_ok else "FAIL",
        f"Completed/scored configured episodes: {sum(row['covered'] for row in coverage_rows)}/{expected_runs * len(configured_games)} across {len(run_rows)}/{expected_runs} repetitions.",
        observed={"configured_games": configured_games, "configured_runs": expected_runs,
            "observed_runs": len(run_rows), "missing_runs": missing_runs,
            "per_run_coverage": coverage_rows, "coverage_complete": coverage_ok}))

    score_errors = []
    game_metadata = load_practice_games()
    validated_aggregates = []
    score_games = [str(game) for game in (config.get("games") or OFFICIAL_GAMES)]
    expected_runs = int(config.get("runs", len(run_rows) or 1))
    if len(run_rows) != expected_runs:
        score_errors.append({"expected_runs": expected_runs, "observed_runs": len(run_rows),
                             "issue": "benchmark repetition count mismatch"})
    for run in run_rows:
        run_id = str(run.get("run_id") or "run")
        raw_rows = [row for row in run.get("games", []) if isinstance(row, dict)]
        run_games = {str(row.get("game_id")): row for row in raw_rows}
        if len(run_games) != len(raw_rows):
            score_errors.append({"run_id": run_id, "issue": "duplicate game episode in repetition"})
        normalized: dict[str, float | None] = {}
        for game in score_games:
            row = run_games.get(game, {})
            raw, claimed = row.get("raw_score"), row.get("normalized_score")
            normalized[game] = claimed if isinstance(claimed, (int, float)) and math.isfinite(claimed) else None
            if claimed is not None and (not isinstance(claimed, (int, float)) or not math.isfinite(claimed) or not 0 <= claimed <= 1):
                score_errors.append({"run_id": run_id, "game_id": game, "claimed": claimed, "issue": "normalized score outside [0,1] or non-finite"})
            if isinstance(raw, (int, float)) and math.isfinite(raw):
                try:
                    metadata = game_metadata.get(game)
                    if metadata is None:
                        raise ValueError("game is absent from official scoring metadata")
                    reference_score = row.get("reference", metadata.reference if metadata else None)
                    direction = row.get("direction", metadata.direction if metadata else "maximize")
                    floor = row.get("reference_floor", metadata.floor if metadata else 0.0)
                    expected_score = normalize_gga_score(float(raw), float(reference_score), str(direction), float(floor))
                    if claimed is None or not math.isclose(float(claimed), expected_score, rel_tol=1e-7, abs_tol=1e-7):
                        score_errors.append({"run_id": run_id, "game_id": game, "claimed": claimed, "expected": expected_score, "issue": "normalization mismatch"})
                except (TypeError, ValueError) as exc:
                    score_errors.append({"run_id": run_id, "game_id": game, "claimed": claimed, "issue": str(exc)})
        try:
            expected_run_aggregate = aggregate_gga_scores(normalized)
            claimed_run_aggregate = run.get("aggregate_score")
            if claimed_run_aggregate is None or not math.isclose(float(claimed_run_aggregate), expected_run_aggregate, rel_tol=1e-7, abs_tol=1e-7):
                score_errors.append({"run_id": run_id, "aggregate": claimed_run_aggregate,
                    "expected_aggregate": expected_run_aggregate, "issue": "run aggregate mismatch"})
            else:
                validated_aggregates.append(float(claimed_run_aggregate))
        except (TypeError, ValueError) as exc:
            score_errors.append({"run_id": run_id, "issue": f"aggregate invalid: {exc}"})
    aggregate = results.get("aggregate_score")
    expected_aggregate = statistics.fmean(validated_aggregates) if validated_aggregates else None
    # Historical results round aggregates to six decimal places. Allow only
    # that presentation rounding; new machine-readable values retain precision.
    if aggregate is None or expected_aggregate is None or not math.isclose(
            float(aggregate), expected_aggregate, rel_tol=0.0, abs_tol=5.00001e-7):
        score_errors.append({"aggregate": aggregate, "expected_aggregate": expected_aggregate, "issue": "benchmark aggregate mismatch"})
    checks.append(_result(CHECK_BY_ID["B-03"], "FAIL" if score_errors else "PASS",
        "Score normalization or aggregate does not match official calculation." if score_errors else "Scores and official unweighted aggregate are consistent.",
        observed={"errors": score_errors, "aggregate": aggregate, "expected_aggregate": expected_aggregate,
            "validated_runs": len(validated_aggregates), "runs": len(run_rows)}))

    bad_reference_classification = [r for r in references if r.get("expected_compatible") != r.get("compatible")]
    checks.append(_result(CHECK_BY_ID["B-04"], "FAIL" if bad_reference_classification else "PASS" if references else "INSUFFICIENT_EVIDENCE",
        "Reference compatibility was classified incorrectly." if bad_reference_classification else "Selected references are correctly marked compatible or contextual." if references else "No historical reference was selected.",
        occurrences=bad_reference_classification,
        observed=[{"reference": r.get("reference_label"), "classification": r.get("classification"), "compatible": r.get("compatible")} for r in references]))

    malformed = malformed or []
    missing_schema = [e for e in flat if any(k not in e for k in ("schema_version", "event_id", "event_type", "payload"))]
    checks.append(_result(CHECK_BY_ID["T-01"], "FAIL" if malformed or missing_schema else "PASS" if flat else "INSUFFICIENT_EVIDENCE",
        "Malformed JSONL lines or events missing required trace fields were found." if malformed or missing_schema else "All loaded trace events satisfy the basic schema." if flat else "No trace events were available.",
        occurrences=missing_schema, observed={"malformed_lines": malformed[:50], "event_count": len(flat)}))

    duplicate_events = []
    seen_ids: set[str] = set()
    sequence_errors = []
    for episode_id, episode_events in by_episode.items():
        seen_ids.clear()
        last = -1
        for event in episode_events:
            event_id = event.get("event_id")
            if not event_id or str(event_id) in seen_ids:
                duplicate_events.append(event)
            else:
                seen_ids.add(str(event_id))
            sequence = event.get("sequence")
            if not isinstance(sequence, int) or sequence <= last:
                sequence_errors.append(event)
            else:
                last = sequence
    bad_identity = duplicate_events + sequence_errors
    checks.append(_result(CHECK_BY_ID["T-02"], "FAIL" if bad_identity else "PASS" if flat else "INSUFFICIENT_EVIDENCE",
        "Missing/duplicate event IDs or non-increasing event sequences were found." if bad_identity else "Event identities and sequence order are valid." if flat else "No events to validate.",
        occurrences=bad_identity, observed={"identity_errors": len(duplicate_events), "sequence_errors": len(sequence_errors)}))

    persistence_events = [e for e in flat if e.get("event_type") == "runtime.trace_metrics"]
    incomplete_persistence = [e for e in persistence_events
        if _payload(e).get("persistence_status") not in (None, "complete") or
           _payload(e).get("finalized") is False]
    persistence_failure = [e for e in persistence_events
        if _payload(e).get("dropped", 0) or _payload(e).get("write_errors", 0) or
           (_payload(e).get("writer_terminated") is False and e not in incomplete_persistence)]
    checks.append(_result(CHECK_BY_ID["T-03"], "FAIL" if persistence_failure else
        "WARNING" if incomplete_persistence else "PASS" if persistence_events else "INSUFFICIENT_EVIDENCE",
        ("Trace persistence reported dropped events or write errors." if persistence_failure else
         "Only an in-progress metrics snapshot was available; final trace flush was not verified." if incomplete_persistence else
         "Trace writer reported clean shutdown and no drops." if persistence_events else
         "Trace writer metrics were not recorded."),
        occurrences=persistence_failure or incomplete_persistence,
        observed={"metrics": [_payload(e) for e in persistence_events],
                  "failure_count": len(persistence_failure),
                  "incomplete_count": len(incomplete_persistence)}))
    artifact_errors = list(artifact_read_errors or ())
    required_artifacts = ("trace.jsonl", "trace_metrics.json", "results.json", "config.json")
    missing_artifacts = [error for error in artifact_errors
        if ("missing artifact" in error.lower() or "source file is missing" in error.lower())
        and any(name in error for name in required_artifacts)]
    checks.append(_result(CHECK_BY_ID["T-06"], "FAIL" if missing_artifacts else
        "WARNING" if artifact_errors else "PASS" if flat else "INSUFFICIENT_EVIDENCE",
        ("Required trace artifacts are missing; see exact paths in observed evidence." if missing_artifacts else
         "Artifact reads reported errors; see observed evidence." if artifact_errors else
         "Episode trace and final runtime artifact reads completed." if flat else
         "No episode artifacts were available."),
        occurrences=[{"event_type": "artifact.read_error", "payload": {"error": error},
                      "episode_id": next((part for part in error.split("/") if part.startswith("gga-")), None)}
                     for error in artifact_errors],
        observed={"errors": artifact_errors, "missing": missing_artifacts}))

    runtime_events = {
        "R-01": [e for e in flat if e.get("event_type") == "observation.available" and isinstance(_payload(e).get("screenshot_capture_latency_s"), (int, float))],
        "R-02": [e for e in flat if e.get("event_type") == "agent.decision" and isinstance(_payload(e).get("decision_latency_s"), (int, float))],
        "R-03": [e for e in flat if e.get("event_type") == "action.execution" and isinstance(_payload(e).get("observation_to_action_latency_s"), (int, float))],
    }
    fields = {"R-01": "screenshot_capture_latency_s", "R-02": "decision_latency_s", "R-03": "observation_to_action_latency_s"}
    for cid in fields:
        metric_events = runtime_events[cid]
        threshold = float(thresholds[cid])
        values = [_payload(e)[fields[cid]] for e in metric_events
                  if math.isfinite(float(_payload(e)[fields[cid]])) and _payload(e)[fields[cid]] >= 0]
        bad = [e for e in metric_events if not math.isfinite(float(_payload(e)[fields[cid]]))
               or _payload(e)[fields[cid]] < 0 or _payload(e)[fields[cid]] > threshold]
        recorded = (((results.get("metrics") or {}).get("latency_s") or {}).get(fields[cid]) or {})
        summary_fallback = not values and isinstance(recorded.get("mean"), (int,float))
        summary_p95 = recorded.get("p95") if summary_fallback else None
        status = "WARNING" if bad or summary_fallback and isinstance(summary_p95,(int,float)) and summary_p95 > threshold else "PASS" if values or summary_fallback else "INSUFFICIENT_EVIDENCE"
        checks.append(_result(CHECK_BY_ID[cid], status,
            f"{len(bad)} latency samples are invalid or exceed {threshold:.3f}s." if bad else "Recorded p95 latency exceeds threshold." if summary_fallback and isinstance(summary_p95,(int,float)) and summary_p95 > threshold else "Measured latency is within threshold." if values or summary_fallback else "No matching trace or benchmark latency samples.",
            occurrences=bad, observed={"count": len(values) if values else recorded.get("count"), "mean_s": sum(values) / len(values) if values else recorded.get("mean"),
                "p95_s": sorted(values)[max(0, math.ceil(len(values)*.95)-1)] if values else summary_p95, "threshold_s": threshold}))

    boundary_events = [e for e in flat if "missed_decision_boundaries" in str(e.get("event_type", "")) and _payload(e).get("missed", 0)]
    boundary_count = sum(int(_payload(e).get("missed", 0) or 0) for e in boundary_events)
    boundary_attribution = scheduling_attribution(flat, boundary_events)
    phase_overlaps: dict[str, int] = {}
    attributed_boundaries = 0
    for finding in boundary_attribution:
        overlaps = finding.get("phase_overlap", {})
        if overlaps and "unresolved" not in overlaps:
            attributed_boundaries += int(finding.get("missed", 0) or 0)
        for phases, count in overlaps.items():
            phase_overlaps[phases] = phase_overlaps.get(phases, 0) + int(count or 0)
    checks.append(_result(CHECK_BY_ID["R-04"], "WARNING" if boundary_count else "PASS" if flat else "INSUFFICIENT_EVIDENCE",
        f"{boundary_count} decision boundaries were missed." if boundary_count else "No missed boundaries recorded." if flat else "No trace evidence.",
        occurrences=boundary_events, observed={"count": boundary_count,
            "attributed_boundaries": attributed_boundaries,
            "phase_boundary_overlaps": phase_overlaps,
            "attribution": boundary_attribution}))

    error_events = [e for e in flat if e.get("event_type") in {"action.error", "execution.error", "runtime.execution_error", "runtime.decision_timeout"}
        or e.get("event_type") == "action.execution" and str(_payload(e).get("state", _payload(e).get("status", ""))).lower() in {"failed", "error", "timeout"}]
    result_errors = sum(int(row.get("execution_errors", row.get("action_failures", 0)) or 0) + int(row.get("decision_timeouts", 0) or 0) for row in games.values())
    checks.append(_result(CHECK_BY_ID["R-05"], "FAIL" if error_events or result_errors else "PASS" if games else "INSUFFICIENT_EVIDENCE",
        "Action errors or decision timeouts occurred." if error_events or result_errors else "No action errors or decision timeouts recorded." if games else "No result data.",
        occurrences=error_events, observed={"trace_errors": len(error_events), "result_errors_and_timeouts": result_errors}))

    # The official GGA adapter records request and response as separate events;
    # older harness traces used a single model.inference_lifecycle record.
    inference_events = [e for e in flat if e.get("event_type") in {
        "model.inference_lifecycle", "model.request.created", "model.response",
        "lumine.inference_attempt"}]
    failed_inference = []
    parse_failures = {}
    post_episode_parse_failures = []
    duration_limit = config.get("duration_s_per_game", results.get("duration_s_per_game"))
    duration_limit = (float(duration_limit) if isinstance(duration_limit, (int, float)) and
                      not isinstance(duration_limit, bool) else None)
    latest: dict[tuple[str, str], dict[str, Any]] = {}
    for e in inference_events:
        request_id = _payload(e).get("request_id") or (e.get("correlations") or {}).get("request_id")
        identity = request_id or _payload(e).get("observation_id") or _payload(e).get("event_id")
        if identity:
            latest[(_episode_ref(e), str(identity))] = e
    terminal_states = {"completed", "completed_empty", "success", "succeeded", "parsed",
                       "accepted", "failed", "error", "timeout", "timed_out",
                       "connection_failed", "translation_failed", "parsing_failed",
                       "cancelled", "canceled"}
    terminal_latest = {key: event for key, event in latest.items()
        if str(_payload(event).get("state", "")).lower() in terminal_states}
    pending_latest = {key: event for key, event in latest.items()
        if str(_payload(event).get("state", "")).lower() in
        {"created", "queued", "submitted", "started", "pending", "in_flight", "running"}}
    for e in terminal_latest.values():
        state = str(_payload(e).get("state", "")).lower()
        reason = str(_payload(e).get("reason", "")).lower()
        if state == "parsing_failed":
            key = (_episode_ref(e), _payload(e).get("request_id"))
            parse_failures[key] = e
            elapsed = e.get("elapsed_gameplay_s")
            if (duration_limit is not None and isinstance(elapsed, (int, float)) and
                    not isinstance(elapsed, bool) and math.isfinite(elapsed) and elapsed > duration_limit):
                post_episode_parse_failures.append(e)
        elif state in {"failed", "error", "timeout", "timed_out", "connection_failed", "translation_failed"}:
            failed_inference.append(e)
        elif state in {"cancelled", "canceled"} and reason not in {
                "request cancelled by episode lifecycle", "episode_end", "episode ended", "episode end"}:
            failed_inference.append(e)
    for event in flat:
        row = _payload(event)
        validation = row.get("validation") or {}
        if event.get("event_type") == "model.response" and (
                row.get("parse_error") or isinstance(validation, dict) and validation.get("valid") is False):
            ident = row.get("request_id") or (event.get("correlations") or {}).get("request_id")
            parse_failures.setdefault((_episode_ref(event), ident or event.get("event_id")), event)
    bad_model = failed_inference + list(parse_failures.values())
    in_episode_parse_failures = len(parse_failures) - len(post_episode_parse_failures)
    submitted_requests = {(_episode_ref(e), str(
        _payload(e).get("request_id") or (e.get("correlations") or {}).get("request_id")))
        for e in flat if e.get("event_type") == "model.request.created" and
        (_payload(e).get("request_id") or (e.get("correlations") or {}).get("request_id"))}
    submitted_requests.update((_episode_ref(e), str(_payload(e).get("observation_id")))
        for e in inference_events if e.get("event_type") == "lumine.inference_attempt" and
        _payload(e).get("observation_id"))
    completed_requests = {key for key, event in terminal_latest.items()
        if str(_payload(event).get("state", "")).lower() in {
            "completed", "completed_empty", "success", "succeeded", "parsed", "accepted"}}
    successful_responses = {key for key, event in terminal_latest.items()
        if str(_payload(event).get("state", "")).lower() in {
            "completed", "success", "succeeded", "parsed", "accepted"}}
    valid_empty_requests = {key for key, event in terminal_latest.items()
        if str(_payload(event).get("state", "")).lower() == "completed_empty" and
        _payload(event).get("valid_empty_action", True) is True}
    has_terminal_evidence = bool(terminal_latest) or bool(parse_failures)
    explanation = ("Inference failure or response parsing failure occurred during gameplay." if
        failed_inference or in_episode_parse_failures else
        f"{len(pending_latest)} inference request(s) have explicit pending states and no terminal response yet." if
        pending_latest and not has_terminal_evidence else
        f"{len(post_episode_parse_failures)} response parsing failure(s) were recorded after the configured episode duration; "
        "they are retained for diagnostics and were not available to affect gameplay." if post_episode_parse_failures else
        "Recorded inference lifecycle completed without failures." if inference_events else
        "No inference lifecycle evidence.")
    checks.append(_result(CHECK_BY_ID["R-06"], "WARNING" if bad_model else "PASS" if has_terminal_evidence else "INSUFFICIENT_EVIDENCE",
        explanation, occurrences=bad_model, observed={"failed_requests": len(failed_inference),
            "parse_failures": len(parse_failures),
            "submitted_requests": len(submitted_requests),
            "pending_requests": len(pending_latest),
            "completed_requests": len(completed_requests),
            "successful_responses": len(successful_responses),
            "valid_empty_requests": len(valid_empty_requests),
            "actual_timeouts": sum(str(_payload(event).get("state", "")).lower()
                in {"timeout", "timed_out"} for event in terminal_latest.values()),
            "valid_empty_actions": sum(
                str(_payload(event).get("state", "")).lower() == "completed_empty"
                for event in inference_events if event.get("event_type") == "lumine.inference_attempt"),
            "in_episode_parse_failures": in_episode_parse_failures,
            "post_episode_parse_failures": len(post_episode_parse_failures)}))

    tactical_cfg = config.get("tactical_vlm") or {}
    tactical_metrics = ((results.get("hybrid_metrics") or {}).get("tactical_vlm") or {})
    if not tactical_cfg.get("enabled"):
        checks.append(_result(CHECK_BY_ID["T-04"], "NOT_APPLICABLE",
            "Tactical inference is explicitly disabled in this configuration."))
        checks.append(_result(CHECK_BY_ID["T-05"], "NOT_APPLICABLE",
            "Tactical inference is explicitly disabled in this configuration."))
    else:
        stage_rows = tactical_metrics.get("stage_latency_s") or {}
        age = stage_rows.get("capture_to_arbitration_s") or tactical_metrics.get("recommendation_age_s") or {}
        trace_responses = [_payload(e) for e in flat if e.get("event_type") == "tactical.response"]
        trace_recommendations = [_payload(e) for e in flat if e.get("event_type") == "tactical.recommendation"]
        if trace_responses:
            def measured(values):
                samples = sorted(float(value) for value in values
                    if isinstance(value, (int, float)) and not isinstance(value, bool)
                    and math.isfinite(float(value)) and value >= 0)
                if not samples:
                    return {}
                return {"count": len(samples), "mean": sum(samples) / len(samples),
                    "p95": samples[max(0, math.ceil(len(samples) * .95) - 1)]}

            def stage_delta(row, first_key, last_key):
                first, last = row.get(first_key), row.get(last_key)
                if (all(isinstance(value, (int, float)) and not isinstance(value, bool)
                        and math.isfinite(float(value)) for value in (first, last)) and last >= first):
                    return float(last - first)
                return None

            trace_age = [row.get("recommendation_age_s") for row in trace_recommendations]
            if not trace_age:
                trace_age = [stage_delta(row, "source_capture_s", "arbitrated_at_monotonic_s")
                    for row in trace_recommendations]
            stage_rows = {**stage_rows,
                "queue_s": measured([stage_delta(row, "queued_at_s", "inference_submitted_at_s")
                                     for row in trace_responses]),
                "preprocessing_s": measured([stage_delta(row, "preprocessing_started_at_s",
                    "preprocessing_completed_at_s") for row in trace_responses]),
                "inference_s": measured([stage_delta(row, "inference_started_at_s",
                    "inference_completed_at_s") for row in trace_responses]),
                "capture_to_arbitration_s": measured(trace_age)}
            age = stage_rows["capture_to_arbitration_s"]
        age_p95 = age.get("p95") if isinstance(age, dict) else None
        submitted = (len(trace_responses) if trace_responses else
                     int(tactical_metrics.get("submitted", 0) or 0))
        successful = (sum(str(row.get("state", "")).lower() == "completed" and
                          (row.get("validation") == "valid" or row.get("validation") is True)
                          for row in trace_responses)
                      if trace_responses else int(tactical_metrics.get("valid", 0) or 0))
        timing_present = bool(stage_rows and isinstance(age_p95, (int, float)))
        freshness_status = ("FAIL" if isinstance(age_p95, (int, float)) and age_p95 >= 1.0 else
            "WARNING" if submitted and successful < submitted else
            "PASS" if timing_present and successful else "INSUFFICIENT_EVIDENCE")
        checks.append(_result(CHECK_BY_ID["T-04"], freshness_status,
            f"Capture-to-arbitration p95 is {age_p95 if age_p95 is not None else 'unavailable'} s; "
            f"successful requests {successful}/{submitted}; stage samples "
            f"{sum(int((row or {}).get('count', 0) or 0) for row in stage_rows.values() if isinstance(row, dict))}.",
            observed={"stage_latency_s": stage_rows, "recommendation_age_s": age,
                "submitted": submitted, "successful": successful}))
        selections = tactical_metrics.get("selection_events") or []
        recommendations = tactical_metrics.get("recommendation_events") or []
        outcomes = tactical_metrics.get("outcome_events") or []
        trace_selections = [e.get("payload", {}) for e in flat
            if e.get("event_type") == "tactical.recommendation_selection"]
        trace_recommendations = [e.get("payload", {}) for e in flat
            if e.get("event_type") == "tactical.recommendation"]
        trace_outcomes = [e.get("payload", {}) for e in flat
            if e.get("event_type") == "tactical.outcome"]
        trace_dispatch_events = [e for e in flat if e.get("event_type") in {
            "tactical.action_dispatch", "tactical.recommendation_dispatch"}]
        # The official GGA adapter reports confirmed physical dispatches as
        # recommendation_dispatch. Older runtimes used action_dispatch. A
        # repeated lifecycle representation of the same execution is counted once.
        trace_dispatches_by_execution = {}
        for event in trace_dispatch_events:
            row = _payload(event)
            execution_id = row.get("execution_id")
            identity = (str(event.get("episode_id") or _episode_ref(event)),
                        str(execution_id) if execution_id else
                        str(event.get("event_id") or id(event)))
            trace_dispatches_by_execution.setdefault(identity, row)
        if trace_selections:
            selections = trace_selections
        if trace_recommendations:
            recommendations = trace_recommendations
        if trace_outcomes:
            outcomes = trace_outcomes
        changed = sum(bool(row.get("changed_cpu_decision")) for row in selections if isinstance(row, dict))
        dispatched = (len(trace_dispatches_by_execution) if trace_dispatches_by_execution else
                      int(tactical_metrics.get("dispatched", 0) or 0))
        cpu_agreement = (sum(row.get("candidate_id") == row.get("cpu_preferred_candidate_id")
            for row in recommendations if isinstance(row, dict) and row.get("candidate_id"))
            if trace_recommendations else int(tactical_metrics.get("cpu_agreement", 0) or 0))
        selected_count = (sum(bool(row.get("selected")) for row in selections if isinstance(row, dict))
            if trace_selections else int(tactical_metrics.get("selected", 0) or 0))
        result = {"recommendations": len(recommendations), "cpu_agreement": cpu_agreement,
            "selected": selected_count, "changed_cpu_decision": changed,
            "dispatched": dispatched, "outcomes": len(outcomes),
            "outcomes_by_class": {label: sum(row.get("classification") == label for row in outcomes
                if isinstance(row, dict)) for label in ("positive", "negative", "neutral", "unknown")},
            "abstention_reasons": tactical_metrics.get("abstention_reasons", {}),
            "visual_view_counts": tactical_metrics.get("visual_view_counts", {})}
        checks.append(_result(CHECK_BY_ID["T-05"], "PASS" if outcomes else
            "WARNING" if successful and dispatched else "INSUFFICIENT_EVIDENCE",
            "Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.",
            observed=result))

    requests = [e for e in flat if e.get("event_type") == "model.request.created"]
    responses = [e for e in flat if e.get("event_type") == "model.response"]
    response_ids = set()
    for event in responses:
        request_id = ((event.get("correlations") or {}).get("request_id") or
                      _payload(event).get("request_id"))
        if request_id:
            response_ids.add((_episode_ref(event), str(request_id)))
    request_terminal_states = {"completed", "completed_empty", "success", "succeeded",
        "failed", "timeout", "timed_out", "parsing_failed", "connection_failed",
        "translation_failed", "cancelled", "canceled"}
    for event in latest.values():
        if str(_payload(event).get("state", "")).lower() not in request_terminal_states:
            continue
        request_id = ((event.get("correlations") or {}).get("request_id") or
                      _payload(event).get("request_id"))
        if request_id:
            response_ids.add((_episode_ref(event), str(request_id)))
    orphaned_requests = []
    for event in requests:
        request_id = ((event.get("correlations") or {}).get("request_id") or
                      _payload(event).get("request_id"))
        if request_id and (_episode_ref(event), str(request_id)) not in response_ids:
            orphaned_requests.append(event)
    episode_end_pending = []
    pending_grace_s = max(1.0, float(config.get("inference_timeout_s", 2.5) or 2.5))
    unresolved_at_episode_end = []
    for event in orphaned_requests:
        game_id = str(event.get("game_id") or "")
        game_row = games.get(game_id, {})
        elapsed = event.get("elapsed_gameplay_s")
        duration = game_row.get("duration_s")
        if (game_row.get("status") == "complete" and
                isinstance(elapsed, (int, float)) and isinstance(duration, (int, float)) and
                0 <= duration - elapsed <= pending_grace_s):
            episode_end_pending.append(event)
        else:
            unresolved_at_episode_end.append(event)
    orphaned_requests = unresolved_at_episode_end
    proposal_rows = [e for e in flat if e.get("event_type") == "proposal.lifecycle"]
    proposals: dict[str, set[str]] = {}
    for e in proposal_rows:
        proposal_id = str(_payload(e).get("proposal_id") or (e.get("correlations") or {}).get("proposal_id") or "")
        if proposal_id:
            proposals.setdefault(proposal_id, set()).add(str(_payload(e).get("state", "")).lower())
    proposal_end_states = {"accepted", "rejected", "expired", "consumed", "used", "cancelled", "completed", "expired_or_invalid", "cross_episode_rejected"}
    orphaned_proposals = [e for e in proposal_rows if str(_payload(e).get("state", "")).lower() == "produced"
        and not proposals.get(str(_payload(e).get("proposal_id") or (e.get("correlations") or {}).get("proposal_id") or ""), set()) & proposal_end_states]
    controller_macro_rows = [e for e in flat if e.get("event_type") in {"macro.lifecycle", "controller.lifecycle"}]
    lifecycle_states: dict[tuple[str, str], set[str]] = {}
    lifecycle_start_rows = []
    terminal_states = {"completed", "complete", "rejected", "failed", "interrupted", "cancelled", "canceled", "terminated", "expired", "stopped", "validation_failed", "compilation_failed", "execution_failed", "horizon_exhausted"}
    start_states = {"generated", "compiled", "activated", "started", "running", "accepted"}
    for e in controller_macro_rows:
        p = _payload(e)
        kind = str(e.get("event_type"))
        identifier = str(p.get("macro_id") or p.get("controller_id") or (e.get("correlations") or {}).get("macro_id") or (e.get("correlations") or {}).get("controller_id") or "")
        state = str(p.get("state", p.get("status", ""))).lower()
        if identifier:
            lifecycle_states.setdefault((kind, identifier), set()).add(state)
        if state in start_states:
            lifecycle_start_rows.append((e, kind, identifier))
    orphaned_macro_controller = [e for e, kind, ident in lifecycle_start_rows
        if ident and not lifecycle_states.get((kind, ident), set()) & terminal_states]
    missing = {}
    for rows, identity, terminal in (
            (orphaned_requests, "request_id", "response or inference terminal"),
            (orphaned_proposals, "proposal_id", "acceptance, rejection or expiry"),
            (orphaned_macro_controller, "macro_id", "execution completion, interruption, rejection or failure")):
        for event in rows:
            payload = _payload(event)
            identifier = payload.get(identity) or payload.get("controller_id") or (event.get("correlations") or {}).get(identity)
            missing.setdefault((_episode_ref(event), identifier, terminal), event)
    orphaned = list(missing.values())
    lifecycle_evidence = bool(requests or proposal_rows or controller_macro_rows)
    checks.append(_result(CHECK_BY_ID["R-07"], "WARNING" if orphaned else "PASS" if lifecycle_evidence else "INSUFFICIENT_EVIDENCE",
        "Requests or produced proposals lack a matching response or terminal state." if orphaned else
        "Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations." if lifecycle_evidence else "Lifecycle evidence not available.",
        occurrences=orphaned, observed={"requests": len(requests), "responses": len(responses), "proposals": len(proposals), "unmatched": len(orphaned),
            "expected_episode_end_pending": len(episode_end_pending),
            "episode_end_grace_s": pending_grace_s,
            "missing_terminals": [{"episode_id": episode, "id": ident, "expected": terminal}
                                  for episode, ident, terminal in missing]}))

    input_events = [e for e in flat if e.get("event_type") == "input.dispatched"]
    owners: dict[str, set[str]] = {}
    held: dict[str, set[str]] = {}
    release_failures = []
    legacy_cleanup_unverified = []
    for e in input_events:
        payload = _payload(e)
        corr = e.get("correlations") or {}
        owner = str(corr.get("controller_id") or corr.get("owner") or payload.get("controller_id") or "unknown")
        execution_id = str(payload.get("execution_id") or (corr.get("execution_id") or ""))
        owners.setdefault(execution_id or _episode_ref(e), set()).add(owner)
        input_event = str(payload.get("event", "")).lower()
        key = payload.get("key") or (f"mouse:{payload.get('button')}"
            if input_event in {"mousedown", "mouseup"} else
            f"mouse:{payload.get('button')}" if payload.get("input_type") == "mouse" else None)
        bucket = held.setdefault(_episode_ref(e), set())
        if key and input_event in {"keydown", "mousedown"}:
            bucket.add(str(key))
        elif input_event == "input_release":
            release_key = payload.get("key") or (f"mouse:{payload.get('button')}"
                if payload.get("input_type") == "mouse" else None)
            if payload.get("success") is True and release_key:
                bucket.discard(str(release_key))
            elif payload.get("success") is False:
                release_failures.append(e)
        elif key and input_event in {"keyup", "mouseup", "release"}:
            bucket.discard(str(key))
    for cleanup in (event for event in flat if event.get("event_type") == "runtime.input_cleanup"):
        row = _payload(cleanup)
        episode = _episode_ref(cleanup)
        if row.get("status") == "complete" and row.get("executor_shutdown_verified") is True:
            held.setdefault(episode, set()).clear()
            continue
        outcomes = row.get("released")
        if row.get("status") == "complete" and isinstance(outcomes, list):
            remaining = list(row.get("remaining_keys", []) or [])
            remaining += [f"mouse:{button}" for button in (row.get("remaining_buttons", []) or [])]
            if (all(isinstance(item, dict) and item.get("success") is True for item in outcomes)
                    and not remaining):
                held.setdefault(episode, set()).clear()
            else:
                release_failures.append(cleanup)
                held.setdefault(episode, set()).update(str(item) for item in remaining)
        elif row.get("status") == "complete" and held.get(episode):
            # Older traces marked cleanup complete even though the executor's
            # release_all_inputs() result was discarded. Do not call the input
            # stuck, but do not treat this legacy status as proof of release.
            legacy_cleanup_unverified.append(cleanup)
    owner_conflicts = [e for e in input_events if len(owners.get(str(_payload(e).get("execution_id") or ((e.get("correlations") or {}).get("execution_id") or _episode_ref(e))), set())) > 1]
    inferred_official_teardown = []
    if (config.get("runtime") or {}).get("name") == "official-kaggle-gga":
        for episode, held_inputs in held.items():
            if not held_inputs:
                continue
            game_id = next((str(event.get("game_id")) for event in input_events
                if _episode_ref(event) == episode and event.get("game_id")), "")
            if games.get(game_id, {}).get("status") == "complete":
                inferred_official_teardown.append({"episode_id": episode, "game_id": game_id,
                    "held_before_stop": sorted(held_inputs),
                    "evidence": "complete official episode result; GGA /stop releases inputs and closes browser context"})
                held_inputs.clear()
    held_at_end = {episode: sorted(keys) for episode, keys in held.items() if keys}
    ownership_faults = owner_conflicts + release_failures + [e for e in flat if e.get("event_type") == "runtime.input_cleanup"
                                           and _payload(e).get("status") == "failed"]
    ownership_telemetry = (any(e.get("event_type") in {"execution.ownership", "input.ownership", "runtime.input_cleanup"} for e in flat)
                          or bool(inferred_official_teardown))
    r08_status = ("FAIL" if ownership_faults else "INSUFFICIENT_EVIDENCE" if legacy_cleanup_unverified
        else "WARNING" if held_at_end else "PASS" if ownership_telemetry and input_events
        else "INSUFFICIENT_EVIDENCE")
    r08_description = ("Input ownership conflict or explicit executor cleanup failure." if ownership_faults else
        "Legacy cleanup was marked complete without per-input release outcomes; final held-input state is unverified." if legacy_cleanup_unverified else
        "Inputs remained held after verified cleanup." if held_at_end else
        "Ownership and cleanup evidence is internally consistent." if ownership_telemetry and input_events else
        "Input events exist, but explicit ownership/cleanup evidence is incomplete." if input_events else
        "Input ownership evidence unavailable.")
    checks.append(_result(CHECK_BY_ID["R-08"], r08_status, r08_description,
        occurrences=ownership_faults or legacy_cleanup_unverified,
        observed={"owner_conflicts": len(owner_conflicts), "release_failures": len(release_failures),
            "held_at_end": held_at_end, "legacy_cleanup_unverified": len(legacy_cleanup_unverified),
            "official_executor_teardown": inferred_official_teardown}))
    evidence = {}
    for episode, group in by_episode.items():
        game = next((e.get("game_id") for e in group if e.get("game_id")), episode)
        evidence[game] = episode_runtime(group, minimum_gap_s=min(thresholds["R-09"], thresholds["R-10"]))
    for check_id in ("R-09", "R-10"):
        gaps = [gap for row in evidence.values() for gap in row["starvation_intervals"]
                if gap["duration_s"] >= thresholds[check_id] and
                (check_id != "R-10" or gap["lifecycle_owned"])]
        available = any(row["cpu_opportunities"] for row in evidence.values())
        checks.append(_result(CHECK_BY_ID[check_id], "FAIL" if gaps else "PASS" if available else "INSUFFICIENT_EVIDENCE",
            "Prolonged gaps with valid action proposals." if gaps else "No qualifying gaps in available decision evidence.",
            observed=[{key: value for key, value in gap.items() if key != "event"} for gap in gaps],
            occurrences=[gap["event"] for gap in gaps], severity="high"))
    lifecycle_rows = [row for row in evidence.values() if row["lifecycle_samples"]]
    complete = lifecycle_rows and len(lifecycle_rows) == len(evidence) and all(
        row["decision_count"] == row["lifecycle_samples"] == row["lifecycle_owner_samples"]
        for row in lifecycle_rows)
    checks.append(_result(CHECK_BY_ID["R-11"], "PASS" if complete else "WARNING" if lifecycle_rows else "INSUFFICIENT_EVIDENCE",
        "Lifecycle state coverage across recorded decisions.", observed={
            game: {key: row[key] for key in ("lifecycle_samples", "lifecycle_owner_samples",
                "decision_count", "recovery")}
            for game, row in evidence.items()}))
    accounting = {game: {key: row[key] for key in ("cpu_opportunities", "selected_decisions",
        "cpu_suppressed_by_lifecycle", "dispatched_actions", "completed_actions", "physical_inputs",
        "completed_without_physical_dispatch", "completed_programs", "selected_action_decisions",
        "selected_execution_ids", "completed_execution_ids", "physical_execution_ids",
        "unmatched_completed_execution_ids", "completed_without_physical_dispatch_ids")}
        | {"effective_actions": games.get(game, {}).get("effective_actions")}
        for game, row in evidence.items()}
    accounting_faults = []
    for game, row in accounting.items():
        effective = row["effective_actions"]
        completed_count = row["completed_actions"]
        row["effective_minus_traced_completed"] = (
            effective - completed_count if isinstance(effective, (int, float)) and
            isinstance(completed_count, (int, float)) else None)
        if (row["effective_minus_traced_completed"] is not None and
                abs(row["effective_minus_traced_completed"]) > 1e-9):
            accounting_faults.append({"game": game,
                "issue": "effective action total differs from traced completed actions",
                "effective_actions": effective, "completed_actions": completed_count,
                "delta": row["effective_minus_traced_completed"]})
        selected = row["selected_action_decisions"]
        if (isinstance(row["effective_actions"], (int, float)) and isinstance(selected, int)
                and row["effective_actions"] > selected):
            accounting_faults.append({"game": game,
                "issue": "effective actions exceed selected non-skip decisions",
                "effective_actions": row["effective_actions"], "selected_action_decisions": selected})
        if (isinstance(row["completed_actions"], int) and isinstance(selected, int)
                and row["completed_actions"] > selected):
            accounting_faults.append({"game": game,
                "issue": "completed action feedback exceeds selected non-skip decisions",
                "completed_actions": row["completed_actions"], "selected_action_decisions": selected})
        if row["selected_execution_ids"] and row["unmatched_completed_execution_ids"]:
            accounting_faults.append({"game": game,
                "issue": "completed execution has no matching selected decision",
                "execution_ids": row["unmatched_completed_execution_ids"]})
    accounting_available = any(row["effective_actions"] is not None or
                               isinstance(row["selected_action_decisions"], int)
                               for row in accounting.values())
    checks.append(_result(CHECK_BY_ID["R-12"], "FAIL" if accounting_faults else
        "PASS" if accounting_available else "INSUFFICIENT_EVIDENCE",
        "An action count exceeds the observed selected non-skip decision count." if accounting_faults else
        "Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands." if accounting_available else
        "Action accounting evidence is unavailable.",
        occurrences=[{"game_id": row["game"], "payload": row} for row in accounting_faults],
        observed=accounting | {"accounting_faults": accounting_faults}))
    action_executions = [e for e in flat if e.get("event_type") == "action.execution"]
    execution_states = {}
    for event in action_executions:
        state = str(_payload(event).get("state") or _payload(event).get("status") or "unknown")
        execution_states[state] = execution_states.get(state, 0) + 1
    terminal_count = sum(execution_states.get(state, 0) for state in ("completed", "complete", "cancelled", "failed", "error"))
    cancelled_count = execution_states.get("cancelled", 0)
    cancellation_fraction = cancelled_count / terminal_count if terminal_count else None
    persistence_failure = terminal_count >= 20 and cancellation_fraction is not None and cancellation_fraction >= .9
    checks.append(_result(CHECK_BY_ID["R-13"], "FAIL" if persistence_failure else
        "PASS" if terminal_count else "INSUFFICIENT_EVIDENCE",
        ("At least 90% of terminal action executions were cancelled; inspect trial expiry, replacement and held-input continuity." if persistence_failure else
         "Terminal action execution records do not show excessive cancellation." if terminal_count else
         "No terminal action execution evidence was available."),
        occurrences=[e for e in action_executions if _payload(e).get("state") == "cancelled"],
        observed={"execution_states": execution_states, "terminal_executions": terminal_count,
            "cancelled_fraction": cancellation_fraction}, severity="high"))
    evidence_by_check = {}
    for ident, event, valid in priority_evidence(flat):
        evidence_by_check.setdefault(ident, []).append((event, valid))
    for ident in ("F2-02", "F5-03", "F6-03", "F7-07", "F9-04"):
        check = CHECK_BY_ID[ident]
        samples = evidence_by_check.get(check.check_id, [])
        bad = [event for event, valid in samples if valid is False]
        verified = sum(valid is not None for _, valid in samples)
        status = ("NOT_APPLICABLE" if not samples else "FAIL" if bad else
                  "PASS" if verified == len(samples) else "INSUFFICIENT_EVIDENCE")
        checks.append(_result(check, status,
            ("No qualifying failure opportunities were observed." if not samples else
             f"Verified {verified} of {len(samples)} eligible samples. {len(bad)} violated the rule."),
            occurrences=bad, observed={"verified": verified, "eligible": len(samples)}))
    checks.extend(artifact_checks(flat, config, episode_paths, thresholds,
                                  lambda ident, *args, **kwargs: _result(CHECK_BY_ID[ident], *args, **kwargs)))
    for ident, states in (("E-01", {"uncertain", "unknown"}), ("E-02", {"recovery_exhausted"})):
        observations = {}
        for game, item in evidence.items():
            times = item.get("lifecycle_state_seconds") or {}
            total = sum(times.values())
            if total > 0:
                observed = sum(times.get(state, 0) for state in states)
                observations[game] = {"observed_s": observed, "lifecycle_s": total, "fraction": observed / total}
                if ident == "E-02" and isinstance(item.get("recovery"), dict):
                    recovery = item["recovery"]
                    attempts = recovery.get("recovery_program_attempts")
                    successes = recovery.get("successful_transitions")
                    observations[game]["attempts"] = attempts
                    observations[game]["successful_transitions"] = successes
                    if isinstance(attempts, int) and attempts > 0 and isinstance(successes, int):
                        observations[game]["success_fraction"] = successes / attempts
        if ident == "E-02":
            for row in observations.values():
                row["exhaustion_duration_warning"] = row["fraction"] > thresholds[ident]
                attempts = row.get("attempts")
                successes = row.get("successful_transitions")
                row["program_success_warning"] = bool(
                    isinstance(attempts, int) and attempts >= thresholds["E-02-min-attempts"] and
                    isinstance(successes, int) and successes / max(1, attempts) < thresholds["E-02-min-success"])
        bad = [game for game, row in observations.items() if
               row.get("exhaustion_duration_warning", row["fraction"] > thresholds[ident]) or
               row.get("program_success_warning", False)]
        branches = []
        for game in bad:
            row = observations[game]
            if ident == "E-01":
                branches.append(f"{game}: uncertain/unknown {row['observed_s']:.3f}/"
                    f"{row['lifecycle_s']:.3f}s={row['fraction']:.3f} > "
                    f"{thresholds[ident]:.3f} (uncertainty branch)")
            else:
                if row.get("exhaustion_duration_warning"):
                    branches.append(f"{game}: exhausted {row['observed_s']:.3f}/{row['lifecycle_s']:.3f}s="
                        f"{row['fraction']:.3f} > {thresholds[ident]:.3f} (duration branch)")
                if row.get("program_success_warning"):
                    branches.append(f"{game}: {row['successful_transitions']}/{row['attempts']} successful recovery programs < "
                        f"{thresholds['E-02-min-success']:.3f} (success branch)")
        checks.append(_result(CHECK_BY_ID[ident], "WARNING" if bad else "PASS" if observations else "INSUFFICIENT_EVIDENCE",
            "; ".join(branches) if branches else
            (f"No lifecycle uncertainty branch exceeded configured threshold "
             f"({thresholds[ident]:.3f})." if ident == "E-01" else
             f"No recovery exhaustion branch exceeded configured thresholds (duration <= {thresholds[ident]:.3f}; "
             f"success >= {thresholds['E-02-min-success']:.3f} after {thresholds['E-02-min-attempts']} attempts)."),
            observed=observations, occurrences=[{"game": game, **observations[game]} for game in bad]))
    cues = [e for e in flat if e.get("event_type") == "perception.action_rejection_cue"]
    unattributed = [e for e in flat if e.get("event_type") == "learning.rejection_unattributed"]
    cue_ids = {(_episode_ref(e), _payload(e).get("observation_id")) for e in cues}
    unresolved = {(_episode_ref(e), _payload(e).get("observation_id")) for e in unattributed} & cue_ids
    attributed = set()
    for event in flat:
        if event.get("event_type") != "agent.decision":
            continue
        hybrid = _payload(event).get("hybrid") or {}
        for record in hybrid.get("action_rejections", ()):
            if record.get("confirmed") and record.get("execution_id"):
                attributed.add((_episode_ref(event), record.get("observation_id")))
    attributed &= cue_ids
    covered = len(unresolved | attributed)
    fraction = len(unresolved) / covered if covered else None
    status = ("WARNING" if fraction is not None and fraction > thresholds["E-03"] else
              "PASS" if cue_ids and covered == len(cue_ids) else "INSUFFICIENT_EVIDENCE")
    checks.append(_result(CHECK_BY_ID["E-03"], status,
        "Cue onset outcomes with confirmed attribution or explicit unattributed evidence.",
        observed={"cues": len(cue_ids), "attributed": len(attributed), "unattributed": len(unresolved),
                  "covered": covered, "unattributed_fraction": fraction}))
    objective = next(row for row in checks if row["check_id"] == "F1-01")
    first = (objective.get("observed") or {}).get("first_recorded_s_by_episode", {})
    valid = {k: v for k, v in first.items() if isinstance(v, (int, float)) and not isinstance(v, bool)}
    checks.append(_result(CHECK_BY_ID["E-04"], "WARNING" if any(v > thresholds["E-04"] for v in valid.values()) else
        "PASS" if valid and len(valid) == (objective.get("observed") or {}).get("episodes_with_decisions") else "INSUFFICIENT_EVIDENCE",
        f"First committed objective per episode, threshold {thresholds['E-04']} seconds.", observed=valid))
    checks.extend(_strategic_effectiveness_checks(flat, thresholds))
    for row in checks[-4:]:
        row["roadmap_milestone"] = "V8.0" if row["check_id"] == "E-04" else "V8.1"
    checks.extend(_objective_reward_checks(flat, config, thresholds))
    context_rows = [row for row in flat if row.get("event_type") in {
        "learning.scene_transition", "learning.context_reused", "learning.context_invalidated",
        "learning.action_trial"}]
    malformed_context_rows = []
    for row in context_rows:
        payload = _payload(row)
        event_type = row.get("event_type")
        if event_type == "learning.scene_transition" and payload.get("learning_preserved") is not True:
            malformed_context_rows.append(row)
        elif event_type == "learning.context_reused" and (
                not payload.get("source_context") or not payload.get("requested_context") or
                not isinstance(payload.get("similarity_confidence"), (int, float))):
            malformed_context_rows.append(row)
        elif event_type == "learning.context_invalidated" and (
                not payload.get("candidate_id") or not payload.get("reward_event_id") or
                not payload.get("reason")):
            malformed_context_rows.append(row)
        elif event_type == "learning.action_trial" and payload.get("event") == "ended" and (
                not payload.get("interruption_reason") or
                not isinstance(payload.get("actual_duration_s"), (int, float))):
            malformed_context_rows.append(row)
    checks.append(_result(CHECK_BY_ID["F9-05"],
        "FAIL" if malformed_context_rows else "PASS" if context_rows else "INSUFFICIENT_EVIDENCE",
        "Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.",
        occurrences=malformed_context_rows, observed={"events": len(context_rows),
            "malformed": len(malformed_context_rows),
            "scene_transitions": sum(row.get("event_type") == "learning.scene_transition" for row in context_rows),
            "context_reuses": sum(row.get("event_type") == "learning.context_reused" for row in context_rows),
            "trial_events": sum(row.get("event_type") == "learning.action_trial" for row in context_rows)}))
    return checks
