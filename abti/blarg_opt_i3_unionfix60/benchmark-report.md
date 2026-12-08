# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.17` / `blarg_opt_i3_unionfix60`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `7b7a7f5c7c6bf7240786b172c2555e042ad8354e`
- Tactical inference: enabled; model `Qwen/Qwen3.5-0.8B`; backend `http_chat`; precision `bfloat16`; thinking `off`; timeout=2.5s; TTL=2.0s; response `structured`; warm-up `pending`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 2 | 0.0011098779134295228 | 60.0 | 6 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"active": 19.599999999999998, "success": 14.99999999999999, "title": 1.2000000000000002, "uncertain": 23.60000000000001}`
- lifecycle_state_percent: `{"active": 33.0, "success": 25.25, "title": 2.02, "uncertain": 39.73}`
- lifecycle_transitions: `46`
- active_gameplay_s: `19.599999999999998`
- lifecycle_owned_s: `5.000000000000008`
- longest_lifecycle_without_input_s: `0.8`
- cpu_suppressed_by_lifecycle: `25`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `4.4`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 1.0, "time_s": 15.2, "to": 0.0}]`
- score_gained_per_active_second: `0.10204081632653063`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `274`
- held_input_control_s: `276.79999999999995`
- dispatch_rate_hz: `4.612794612794613`
- dispatched_actions: `274`
- completed_actions: `274`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0011098779134295228**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 299, "mean": 0.156816, "p95": 0.1806}, "decision_latency_s": {"count": 299, "mean": 0.034421, "p95": 0.0494}, "observation_to_action_latency_s": {"count": 299, "mean": 0.11256, "p95": 0.1302}, "screenshot_capture_latency_s": {"count": 299, "mean": 0.078139, "p95": 0.0857}}` |
| effective_actions | `279` |
| effective_actions_per_s | `4.65` |
| model_calls | `6` |
| tokens | `{"completion_tokens": 2529, "prompt_tokens": 112005, "total_tokens": 114534}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |
| blarglike strategic request types | `{"entity_discovery": 1, "lifecycle_recovery": 2, "minimal_coaching": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"controller_development": {"cancelled": 1}, "entity_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 2}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.16 | 60.0 | 60.0 | controlled_comparison | True | 0.0011098779134295228 | 0.0 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.17538196008639645 |

## Capability Health Summary

Catalogue v1; 1 episodes and 5928 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 0 | **PASS** | Produced 298 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 298 | 143 | 274 | 0 | **PASS** | Produced 274 successful outputs across 143 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 298 | 298 | 9 | 0 | **PASS** | Produced 9 successful outputs across 298 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 298 | 224 | 22 | 0 | **PASS** | Produced 22 successful outputs across 224 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 298 | 5 | 84 | 0 | **PASS** | Produced 84 successful outputs across 5 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 1 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, visual.detector_definition. |
| Entity tracking | Yes | 596 | 103 | 0 | 0 | **FAIL** | Activated 103 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 0 | 0 | **FAIL** | Activated 297 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 98 | 97 | 14 | 2 | **PASS** | Produced 14 successful outputs across 97 activations; 2 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, objective.initialized, reward.indicator_measurement, reward.measurement_skipped. |
| Objective reward learning | Yes | 165 | 96 | 0 | 0 | **FAIL** | Activated 96 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement, reward.measurement_skipped. |
| Semantic learning | Yes | 298 | 142 | 131 | 0 | **PASS** | Produced 131 successful outputs across 142 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 19 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 19 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 583 | 143 | 131 | 0 | **PASS** | Produced 131 successful outputs across 143 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 2 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 298 | 382 | 187 | 0 | **PASS** | Produced 187 successful outputs across 382 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 298 | 191 | 106 | 0 | **PASS** | Produced 106 successful outputs across 191 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 571 | 47 | 0 | 0 | **FAIL** | Activated 47 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 289 | 0 | **PASS** | Produced 289 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 273 | 0 | **PASS** | Produced 273 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 294 | 0 | **PASS** | Produced 294 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 5 | 5 | 0 | 0 | **FAIL** | Activated 5 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 295 | 295 | 0 | **PASS** | Produced 295 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 295 | 295 | 0 | **PASS** | Produced 295 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 596 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 596 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 0 | **PASS** | Produced 298 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 298 | 143 | 274 | 0 | **PASS** | Produced 274 successful outputs across 143 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 298 | 298 | 9 | 0 | **PASS** | Produced 9 successful outputs across 298 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 298 | 224 | 22 | 0 | **PASS** | Produced 22 successful outputs across 224 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 298 | 5 | 84 | 0 | **PASS** | Produced 84 successful outputs across 5 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 1 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, visual.detector_definition. |
| Entity tracking | Yes | 596 | 103 | 0 | 0 | **FAIL** | Activated 103 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 0 | 0 | **FAIL** | Activated 297 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 98 | 97 | 14 | 2 | **PASS** | Produced 14 successful outputs across 97 activations; 2 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, objective.initialized, reward.indicator_measurement, reward.measurement_skipped. |
| Objective reward learning | Yes | 165 | 96 | 0 | 0 | **FAIL** | Activated 96 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement, reward.measurement_skipped. |
| Semantic learning | Yes | 298 | 142 | 131 | 0 | **PASS** | Produced 131 successful outputs across 142 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 19 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 19 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 583 | 143 | 131 | 0 | **PASS** | Produced 131 successful outputs across 143 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 2 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 298 | 382 | 187 | 0 | **PASS** | Produced 187 successful outputs across 382 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 298 | 191 | 106 | 0 | **PASS** | Produced 106 successful outputs across 191 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 571 | 47 | 0 | 0 | **FAIL** | Activated 47 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 289 | 0 | **PASS** | Produced 289 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 273 | 0 | **PASS** | Produced 273 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 294 | 0 | **PASS** | Produced 294 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 5 | 5 | 0 | 0 | **FAIL** | Activated 5 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 295 | 295 | 0 | **PASS** | Produced 295 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 295 | 295 | 0 | **PASS** | Produced 295 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 596 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 596 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
