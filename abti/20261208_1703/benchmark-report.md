# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.27` / `20261208_1703`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `555e1ff76c69afb97ddd923e1c0a614d78b3f24a`
- Tactical inference: enabled; model `Qwen/Qwen3.5-0.8B`; backend `http_chat`; precision `bfloat16`; thinking `off`; timeout=2.5s; TTL=2.0s; response `numeric`; warm-up `pending`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 2 | 0.0011098779134295228 | 60.0 | 4 | 0 | 1 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"active": 26.6, "success": 21.999999999999993, "title": 1.2000000000000002, "uncertain": 9.600000000000001}`
- lifecycle_state_percent: `{"active": 44.78, "success": 37.04, "title": 2.02, "uncertain": 16.16}`
- lifecycle_transitions: `10`
- active_gameplay_s: `26.6`
- lifecycle_owned_s: `23.199999999999992`
- longest_lifecycle_without_input_s: `19.4`
- cpu_suppressed_by_lifecycle: `117`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `4.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `2`
- score_resets: `[{"from": 1.0, "time_s": 14.2, "to": 0.0}, {"from": 1.0, "time_s": 27.2, "to": 0.0}]`
- score_gained_per_active_second: `0.07518796992481203`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `182`
- held_input_control_s: `276.79999999999995`
- dispatch_rate_hz: `3.063973063973064`
- dispatched_actions: `182`
- completed_actions: `182`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0011098779134295228**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 298, "mean": 0.155738, "p95": 0.1774}, "decision_latency_s": {"count": 298, "mean": 0.034087, "p95": 0.0373}, "observation_to_action_latency_s": {"count": 298, "mean": 0.110433, "p95": 0.1235}, "screenshot_capture_latency_s": {"count": 298, "mean": 0.076346, "p95": 0.0868}}` |
| effective_actions | `183` |
| effective_actions_per_s | `3.05` |
| model_calls | `4` |
| tokens | `{"completion_tokens": 1769, "prompt_tokens": 68177, "total_tokens": 69946}` |
| execution_errors | `0` |
| decision_timeouts | `1` |
| episodes | `1` |
| duration_s | `60.0` |
| blarglike strategic request types | `{"entity_discovery": 1, "lifecycle_recovery": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"entity_discovery": {"completed": 1}, "indicator_discovery": {"cancelled": 1}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.26 | 60.0 | 60.0 | controlled_comparison | True | 0.0011098779134295228 | 0.0 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.17538196008639645 |

## Capability Health Summary

Catalogue v1; 1 episodes and 5221 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 297 | 0 | **PASS** | Produced 297 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 296 | 139 | 182 | 0 | **PASS** | Produced 182 successful outputs across 139 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 297 | 297 | 17 | 0 | **PASS** | Produced 17 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 297 | 206 | 38 | 0 | **PASS** | Produced 38 successful outputs across 206 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 296 | 3 | 53 | 0 | **PASS** | Produced 53 successful outputs across 3 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 3 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 593 | 84 | 30 | 0 | **PASS** | Produced 30 successful outputs across 84 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 297 | 296 | 0 | 0 | **FAIL** | Activated 296 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 2 | 1 | 0 | 0 | **FAIL** | Activated 1 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 296 | 138 | 73 | 0 | **PASS** | Produced 73 successful outputs across 138 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 22 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 22 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 573 | 139 | 73 | 0 | **PASS** | Produced 73 successful outputs across 139 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 3 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 296 | 590 | 289 | 0 | **PASS** | Produced 289 successful outputs across 590 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 296 | 295 | 21 | 0 | **PASS** | Produced 21 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 478 | 36 | 1 | 0 | **PASS** | Produced 1 successful outputs across 36 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 297 | 296 | 284 | 0 | **PASS** | Produced 284 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 297 | 295 | 282 | 0 | **PASS** | Produced 282 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 593 | 593 | 0 | 0 | **FAIL** | Activated 593 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 297 | 296 | 293 | 0 | **PASS** | Produced 293 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 3 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 594 | 592 | 592 | 0 | **PASS** | Produced 592 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 593 | 294 | 294 | 0 | **PASS** | Produced 294 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 593 | 293 | 293 | 0 | **PASS** | Produced 293 successful outputs across 293 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 593 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 593 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 297 | 0 | **PASS** | Produced 297 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 296 | 139 | 182 | 0 | **PASS** | Produced 182 successful outputs across 139 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 297 | 297 | 17 | 0 | **PASS** | Produced 17 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 297 | 206 | 38 | 0 | **PASS** | Produced 38 successful outputs across 206 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 296 | 3 | 53 | 0 | **PASS** | Produced 53 successful outputs across 3 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 3 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 593 | 84 | 30 | 0 | **PASS** | Produced 30 successful outputs across 84 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 297 | 296 | 0 | 0 | **FAIL** | Activated 296 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 2 | 1 | 0 | 0 | **FAIL** | Activated 1 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 296 | 138 | 73 | 0 | **PASS** | Produced 73 successful outputs across 138 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 22 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 22 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 573 | 139 | 73 | 0 | **PASS** | Produced 73 successful outputs across 139 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 3 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 296 | 590 | 289 | 0 | **PASS** | Produced 289 successful outputs across 590 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 296 | 295 | 21 | 0 | **PASS** | Produced 21 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 478 | 36 | 1 | 0 | **PASS** | Produced 1 successful outputs across 36 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 297 | 296 | 284 | 0 | **PASS** | Produced 284 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 297 | 295 | 282 | 0 | **PASS** | Produced 282 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 593 | 593 | 0 | 0 | **FAIL** | Activated 593 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 297 | 296 | 293 | 0 | **PASS** | Produced 293 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 3 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 594 | 592 | 592 | 0 | **PASS** | Produced 592 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 593 | 294 | 294 | 0 | **PASS** | Produced 294 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 593 | 293 | 293 | 0 | **PASS** | Produced 293 successful outputs across 293 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 593 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 593 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
