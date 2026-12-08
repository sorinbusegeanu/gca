# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.34` / `20261208_2058`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `37e8a3efc3fd3e9432e0554065e857ad03ca86e1`
- Tactical inference: enabled; model `Qwen/Qwen3.5-0.8B`; backend `http_chat`; precision `bfloat16`; thinking `off`; timeout=2.5s; TTL=2.0s; response `numeric`; warm-up `pending`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 2 | 0.0011098779134295228 | 60.0 | 5 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"active": 23.2, "success": 24.799999999999997, "title": 1.2000000000000002, "uncertain": 10.200000000000001}`
- lifecycle_state_percent: `{"active": 39.06, "success": 41.75, "title": 2.02, "uncertain": 17.17}`
- lifecycle_transitions: `10`
- active_gameplay_s: `23.2`
- lifecycle_owned_s: `25.999999999999996`
- longest_lifecycle_without_input_s: `22.199999999999996`
- cpu_suppressed_by_lifecycle: `131`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `4.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `2`
- score_resets: `[{"from": 1.0, "time_s": 13.2, "to": 0.0}, {"from": 1.0, "time_s": 25.2, "to": 0.0}]`
- score_gained_per_active_second: `0.08620689655172414`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `169`
- held_input_control_s: `278.79999999999995`
- dispatch_rate_hz: `2.845117845117845`
- dispatched_actions: `169`
- completed_actions: `169`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0011098779134295228**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 299, "mean": 0.156545, "p95": 0.183}, "decision_latency_s": {"count": 299, "mean": 0.035547, "p95": 0.0545}, "observation_to_action_latency_s": {"count": 299, "mean": 0.113003, "p95": 0.1397}, "screenshot_capture_latency_s": {"count": 299, "mean": 0.077456, "p95": 0.0885}}` |
| effective_actions | `170` |
| effective_actions_per_s | `2.833333` |
| model_calls | `5` |
| tokens | `{"completion_tokens": 3371, "prompt_tokens": 92101, "total_tokens": 95472}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |
| blarglike strategic request types | `{"entity_discovery": 1, "indicator_discovery": 1, "lifecycle_recovery": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"entity_discovery": {"completed": 1}, "indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"cancelled": 1}, "objective_understanding": {"completed": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.33 | 60.0 | 60.0 | controlled_comparison | True | 0.0011098779134295228 | 0.0 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.17538196008639645 |

## Capability Health Summary

Catalogue v1; 1 episodes and 5923 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 1 | **PASS** | Produced 298 successful outputs across 1 activations; 1 runtime errors were recorded. Evidence: episode.started, observation.available, runtime.failure. |
| CPU exploration and action execution | Yes | 297 | 124 | 169 | 1 | **PASS** | Produced 169 successful outputs across 124 activations; 1 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial, runtime.failure. |
| Visual capture and processing | Yes | 298 | 297 | 16 | 1 | **PASS** | Produced 16 successful outputs across 297 activations; 1 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, runtime.failure. |
| Lifecycle recognition and recovery | Yes | 298 | 227 | 42 | 1 | **PASS** | Produced 42 successful outputs across 227 activations; 1 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, runtime.failure. |
| Strategic LLM scheduling and guidance | Yes | 297 | 4 | 95 | 0 | **PASS** | Produced 95 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 4 | 1 | 4 | 0 | **PASS** | Produced 4 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 595 | 595 | 476 | 0 | **PASS** | Produced 476 successful outputs across 595 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 2 | 0 | **PASS** | Produced 2 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 151 | 151 | 148 | 1 | **PASS** | Produced 148 successful outputs across 151 activations; 1 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.indicator_measurement. |
| Objective reward learning | Yes | 37 | 148 | 0 | 0 | **FAIL** | Activated 148 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement. |
| Semantic learning | Yes | 297 | 123 | 74 | 0 | **PASS** | Produced 74 successful outputs across 123 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 25 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: behavior.lifecycle, strategy.event. |
| Productive persistence | Yes | 544 | 124 | 74 | 0 | **PASS** | Produced 74 successful outputs across 124 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 3 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 297 | 592 | 289 | 0 | **PASS** | Produced 289 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 297 | 296 | 64 | 0 | **PASS** | Produced 64 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 466 | 66 | 9 | 0 | **PASS** | Produced 9 successful outputs across 66 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 286 | 0 | **PASS** | Produced 286 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 282 | 0 | **PASS** | Produced 282 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 294 | 0 | **PASS** | Produced 294 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 294 | 294 | 0 | **PASS** | Produced 294 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 294 | 294 | 0 | **PASS** | Produced 294 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 595 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 297 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 297 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 1 | **PASS** | Produced 298 successful outputs across 1 activations; 1 runtime errors were recorded. Evidence: episode.started, observation.available, runtime.failure. |
| CPU exploration and action execution | Yes | 297 | 124 | 169 | 1 | **PASS** | Produced 169 successful outputs across 124 activations; 1 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial, runtime.failure. |
| Visual capture and processing | Yes | 298 | 297 | 16 | 1 | **PASS** | Produced 16 successful outputs across 297 activations; 1 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, runtime.failure. |
| Lifecycle recognition and recovery | Yes | 298 | 227 | 42 | 1 | **PASS** | Produced 42 successful outputs across 227 activations; 1 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, runtime.failure. |
| Strategic LLM scheduling and guidance | Yes | 297 | 4 | 95 | 0 | **PASS** | Produced 95 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 4 | 1 | 4 | 0 | **PASS** | Produced 4 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 595 | 595 | 476 | 0 | **PASS** | Produced 476 successful outputs across 595 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 2 | 0 | **PASS** | Produced 2 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 151 | 151 | 148 | 1 | **PASS** | Produced 148 successful outputs across 151 activations; 1 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.indicator_measurement. |
| Objective reward learning | Yes | 37 | 148 | 0 | 0 | **FAIL** | Activated 148 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement. |
| Semantic learning | Yes | 297 | 123 | 74 | 0 | **PASS** | Produced 74 successful outputs across 123 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 25 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: behavior.lifecycle, strategy.event. |
| Productive persistence | Yes | 544 | 124 | 74 | 0 | **PASS** | Produced 74 successful outputs across 124 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 3 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 297 | 592 | 289 | 0 | **PASS** | Produced 289 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 297 | 296 | 64 | 0 | **PASS** | Produced 64 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 466 | 66 | 9 | 0 | **PASS** | Produced 9 successful outputs across 66 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 286 | 0 | **PASS** | Produced 286 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 282 | 0 | **PASS** | Produced 282 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 294 | 0 | **PASS** | Produced 294 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 294 | 294 | 0 | **PASS** | Produced 294 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 294 | 294 | 0 | **PASS** | Produced 294 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 595 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 297 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 297 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
