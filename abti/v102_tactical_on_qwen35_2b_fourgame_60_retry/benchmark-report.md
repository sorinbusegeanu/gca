# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2` / `v102_tactical_on_qwen35_2b_fourgame_60_retry`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `33bd6e7799088c1c6d4d1dca10e8b128cdcb5b26`
- Tactical inference: enabled; model `Qwen/Qwen3.5-2B`; backend `http_chat`; precision `bfloat16`; thinking `off`; timeout=2.5s; TTL=2.0s; response `structured`; warm-up `pending`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 500 | 0.08680555555555555 | 60.0 | 5 | 0 | 0 |
| blarglike | complete | 2 | 0.0011098779134295228 | 60.0 | 5 | 0 | 0 |
| cavebots | complete | 59 | 0.09833333333333333 | 60.0 | 4 | 0 | 1 |
| off_line | complete | 53 | 0.0678617157490397 | 60.0 | 5 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.06352762063783952 | 0.06352762063783952 | 0.06352762063783952 | 0.06352762063783952 | None |
| asteroid_capitalist | raw_score | 1 | 500.0 | 500.0 | 500.0 | 500.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.08680555555555555 | 0.08680555555555555 | 0.08680555555555555 | 0.08680555555555555 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 59.0 | 59.0 | 59.0 | 59.0 | None |
| cavebots | normalized_score | 1 | 0.09833333333333333 | 0.09833333333333333 | 0.09833333333333333 | 0.09833333333333333 | None |
| off_line | raw_score | 1 | 53.0 | 53.0 | 53.0 | 53.0 | None |
| off_line | normalized_score | 1 | 0.0678617157490397 | 0.0678617157490397 | 0.0678617157490397 | 0.0678617157490397 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"active": 42.8, "uncertain": 16.6}`
- lifecycle_state_percent: `{"active": 72.05, "uncertain": 27.95}`
- lifecycle_transitions: `2`
- active_gameplay_s: `42.8`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `17.0`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `11.682242990654206`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `270`
- held_input_control_s: `481.2`
- dispatch_rate_hz: `4.545454545454546`
- dispatched_actions: `263`
- completed_actions: `261`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.2000000000000002, "uncertain": 58.199999999999996}`
- lifecycle_state_percent: `{"title": 2.02, "uncertain": 97.98}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.2000000000000002`
- longest_lifecycle_without_input_s: `0.8`
- cpu_suppressed_by_lifecycle: `6`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `204`
- held_input_control_s: `231.39999999999998`
- dispatch_rate_hz: `3.4343434343434343`
- dispatched_actions: `204`
- completed_actions: `204`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"active": 56.0, "uncertain": 3.4}`
- lifecycle_state_percent: `{"active": 94.28, "uncertain": 5.72}`
- lifecycle_transitions: `2`
- active_gameplay_s: `56.0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `3.8`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `1.0535714285714286`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `270`
- held_input_control_s: `526.1999999999999`
- dispatch_rate_hz: `4.545454545454546`
- dispatched_actions: `270`
- completed_actions: `270`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"active": 46.199999999999996, "title": 13.2}`
- lifecycle_state_percent: `{"active": 77.78, "title": 22.22}`
- lifecycle_transitions: `23`
- active_gameplay_s: `46.199999999999996`
- lifecycle_owned_s: `13.2`
- longest_lifecycle_without_input_s: `0.8000000000000043`
- cpu_suppressed_by_lifecycle: `67`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `10`
- score_resets: `[{"from": 18.0, "time_s": 5.2, "to": 2.0}, {"from": 9.0, "time_s": 9.2, "to": 2.0}, {"from": 9.0, "time_s": 13.2, "to": 3.0}, {"from": 27.0, "time_s": 20.2, "to": 3.0}, {"from": 18.0, "time_s": 25.2, "to": 5.0}, {"from": 8.0, "time_s": 28.2, "to": 1.0}, {"from": 8.0, "time_s": 32.2, "to": 2.0}, {"from": 53.0, "time_s": 42.2, "to": 1.0}, {"from": 18.0, "time_s": 47.2, "to": 3.0}, {"from": 8.0, "time_s": 51.2, "to": 4.0}]`
- score_gained_per_active_second: `1.1471861471861473`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `229`
- held_input_control_s: `281.59999999999997`
- dispatch_rate_hz: `3.855218855218856`
- dispatched_actions: `200`
- completed_actions: `191`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.06352762063783952**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 1194, "mean": 0.133299, "p95": 0.1692}, "decision_latency_s": {"count": 1194, "mean": 0.030063, "p95": 0.0458}, "observation_to_action_latency_s": {"count": 1194, "mean": 0.088927, "p95": 0.1187}, "screenshot_capture_latency_s": {"count": 1194, "mean": 0.058864, "p95": 0.0826}}` |
| effective_actions | `1023` |
| effective_actions_per_s | `4.2625` |
| model_calls | `19` |
| tokens | `{"completion_tokens": 7782, "prompt_tokens": 340912, "total_tokens": 348694}` |
| execution_errors | `0` |
| decision_timeouts | `1` |
| episodes | `4` |
| duration_s | `240.0` |
| asteroid_capitalist strategic request types | `{"entity_discovery": 2, "minimal_coaching": 1, "objective_understanding": 1}` |
| asteroid_capitalist strategic request outcomes | `{"entity_discovery": {"completed": 2}, "indicator_discovery": {"cancelled": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| blarglike strategic request types | `{"entity_discovery": 1, "lifecycle_recovery": 1, "minimal_coaching": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"entity_discovery": {"completed": 1}, "indicator_discovery": {"cancelled": 1}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| cavebots strategic request types | `{"entity_discovery": 1, "minimal_coaching": 1, "objective_understanding": 1}` |
| cavebots strategic request outcomes | `{"entity_discovery": {"completed": 1}, "indicator_discovery": {"cancelled": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| off_line strategic request types | `{"lifecycle_recovery": 3, "objective_understanding": 1}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"cancelled": 1}, "lifecycle_recovery": {"completed": 3}, "objective_understanding": {"completed": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2 | 60.0 | 60.0 | controlled_comparison | True | 0.056507040718932144 | 0.00702057991890738 |
| V10.2 | 60.0 | 60.0 | controlled_comparison | True | 0.17649183799982598 | -0.11296421736198646 |

## Capability Health Summary

Catalogue v1; 4 episodes and 18487 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 1190 | 46 | **PASS** | Produced 1190 successful outputs across 4 activations; 46 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 1189 | 532 | 1074 | 46 | **PASS** | Produced 1074 successful outputs across 532 activations; 46 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 1190 | 1190 | 836 | 46 | **PASS** | Produced 836 successful outputs across 1190 activations; 46 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 1190 | 126 | 22 | 46 | **PASS** | Produced 22 successful outputs across 126 activations; 46 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 1189 | 15 | 507 | 0 | **PASS** | Produced 507 successful outputs across 15 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 13 | 4 | 10 | 0 | **PASS** | Produced 10 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 2379 | 1799 | 1199 | 0 | **PASS** | Produced 1199 successful outputs across 1799 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 1190 | 1186 | 44 | 0 | **PASS** | Produced 44 successful outputs across 1186 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 4 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 4 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 4 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 1189 | 528 | 426 | 0 | **PASS** | Produced 426 successful outputs across 528 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 85 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 85 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 2249 | 532 | 428 | 0 | **PASS** | Produced 428 successful outputs across 532 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 20 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 20 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 1189 | 525 | 119 | 46 | **PASS** | Produced 119 successful outputs across 525 activations; 46 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 1189 | 264 | 43 | 0 | **PASS** | Produced 43 successful outputs across 264 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 244 | 244 | 244 | 0 | **PASS** | Produced 244 successful outputs across 244 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 2159 | 337 | 182 | 0 | **PASS** | Produced 182 successful outputs across 337 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1190 | 1186 | 1178 | 0 | **PASS** | Produced 1178 successful outputs across 1186 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1190 | 1182 | 960 | 0 | **PASS** | Produced 960 successful outputs across 1182 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 2376 | 2376 | 4 | 0 | **PASS** | Produced 4 successful outputs across 2376 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1190 | 1186 | 1170 | 0 | **PASS** | Produced 1170 successful outputs across 1186 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 15 | 15 | 0 | 0 | **FAIL** | Activated 15 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 2380 | 2372 | 2372 | 0 | **PASS** | Produced 2372 successful outputs across 2372 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2376 | 1040 | 1040 | 0 | **PASS** | Produced 1040 successful outputs across 1040 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 2376 | 544 | 544 | 0 | **PASS** | Produced 544 successful outputs across 544 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 2379 | 5 | 5 | 0 | **PASS** | Produced 5 successful outputs across 5 activations; 0 runtime errors were recorded. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 1189 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1189 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 10 | **PASS** | Produced 298 successful outputs across 1 activations; 10 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 298 | 146 | 303 | 10 | **PASS** | Produced 303 successful outputs across 146 activations; 10 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 298 | 298 | 295 | 10 | **PASS** | Produced 295 successful outputs across 298 activations; 10 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 298 | 21 | 0 | 10 | **FAIL** | Activated 21 times but produced no successful outputs; 10 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 298 | 4 | 181 | 0 | **PASS** | Produced 181 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 7 | 2 | 4 | 0 | **PASS** | Produced 4 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 596 | 1150 | 981 | 0 | **PASS** | Produced 981 successful outputs across 1150 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 44 | 0 | **PASS** | Produced 44 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 298 | 145 | 97 | 0 | **PASS** | Produced 97 successful outputs across 145 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 25 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 25 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 589 | 146 | 98 | 0 | **PASS** | Produced 98 successful outputs across 146 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 6 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 6 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 298 | 104 | 28 | 10 | **PASS** | Produced 28 successful outputs across 104 activations; 10 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 298 | 52 | 12 | 0 | **PASS** | Produced 12 successful outputs across 52 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 567 | 145 | 96 | 0 | **PASS** | Produced 96 successful outputs across 145 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 296 | 0 | **PASS** | Produced 296 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 269 | 0 | **PASS** | Produced 269 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 4 | 0 | **PASS** | Produced 4 successful outputs across 595 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 295 | 0 | **PASS** | Produced 295 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 269 | 269 | 0 | **PASS** | Produced 269 successful outputs across 269 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 53 | 53 | 0 | **PASS** | Produced 53 successful outputs across 53 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 596 | 5 | 5 | 0 | **PASS** | Produced 5 successful outputs across 5 activations; 0 runtime errors were recorded. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 297 | 14 | **PASS** | Produced 297 successful outputs across 1 activations; 14 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 297 | 148 | 204 | 14 | **PASS** | Produced 204 successful outputs across 148 activations; 14 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 297 | 297 | 3 | 14 | **PASS** | Produced 3 successful outputs across 297 activations; 14 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 297 | 2 | 0 | 14 | **FAIL** | Activated 2 times but produced no successful outputs; 14 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 297 | 4 | 114 | 0 | **PASS** | Produced 114 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 3 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 594 | 231 | 2 | 0 | **PASS** | Produced 2 successful outputs across 231 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 297 | 296 | 0 | 0 | **FAIL** | Activated 296 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 297 | 147 | 138 | 0 | **PASS** | Produced 138 successful outputs across 147 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 13 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 13 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 592 | 148 | 138 | 0 | **PASS** | Produced 138 successful outputs across 148 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 297 | 173 | 52 | 14 | **PASS** | Produced 52 successful outputs across 173 activations; 14 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 297 | 87 | 24 | 0 | **PASS** | Produced 24 successful outputs across 87 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 500 | 82 | 0 | 0 | **FAIL** | Activated 82 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 297 | 296 | 292 | 0 | **PASS** | Produced 292 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 297 | 295 | 216 | 0 | **PASS** | Produced 216 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 593 | 593 | 0 | 0 | **FAIL** | Activated 593 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 297 | 296 | 293 | 0 | **PASS** | Produced 293 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 594 | 592 | 592 | 0 | **PASS** | Produced 592 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 593 | 294 | 294 | 0 | **PASS** | Produced 294 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 593 | 295 | 295 | 0 | **PASS** | Produced 295 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 594 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 594 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 297 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 297 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 297 | 21 | **PASS** | Produced 297 successful outputs across 1 activations; 21 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 296 | 136 | 294 | 21 | **PASS** | Produced 294 successful outputs across 136 activations; 21 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 297 | 297 | 242 | 21 | **PASS** | Produced 242 successful outputs across 297 activations; 21 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 297 | 2 | 0 | 21 | **FAIL** | Activated 2 times but produced no successful outputs; 21 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 296 | 3 | 154 | 0 | **PASS** | Produced 154 successful outputs across 3 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 3 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 593 | 418 | 216 | 0 | **PASS** | Produced 216 successful outputs across 418 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 297 | 296 | 0 | 0 | **FAIL** | Activated 296 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 296 | 135 | 121 | 0 | **PASS** | Produced 121 successful outputs across 135 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 24 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 24 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 567 | 136 | 122 | 0 | **PASS** | Produced 122 successful outputs across 136 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 7 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 7 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 296 | 87 | 17 | 21 | **PASS** | Produced 17 successful outputs across 87 activations; 21 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 296 | 44 | 7 | 0 | **PASS** | Produced 7 successful outputs across 44 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 566 | 34 | 20 | 0 | **PASS** | Produced 20 successful outputs across 34 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 297 | 296 | 295 | 0 | **PASS** | Produced 295 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 297 | 295 | 218 | 0 | **PASS** | Produced 218 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 593 | 593 | 0 | 0 | **FAIL** | Activated 593 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 297 | 296 | 292 | 0 | **PASS** | Produced 292 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 3 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 594 | 592 | 592 | 0 | **PASS** | Produced 592 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 593 | 220 | 220 | 0 | **PASS** | Produced 220 successful outputs across 220 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 593 | 196 | 196 | 0 | **PASS** | Produced 196 successful outputs across 196 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 593 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 593 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 1 | **PASS** | Produced 298 successful outputs across 1 activations; 1 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 298 | 102 | 273 | 1 | **PASS** | Produced 273 successful outputs across 102 activations; 1 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 298 | 298 | 296 | 1 | **PASS** | Produced 296 successful outputs across 298 activations; 1 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 298 | 101 | 22 | 1 | **PASS** | Produced 22 successful outputs across 101 activations; 1 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 298 | 4 | 58 | 0 | **PASS** | Produced 58 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 596 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 596 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 0 | 0 | **FAIL** | Activated 297 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 298 | 101 | 70 | 0 | **PASS** | Produced 70 successful outputs across 101 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 23 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 23 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 501 | 102 | 70 | 0 | **PASS** | Produced 70 successful outputs across 102 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 6 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 6 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 298 | 161 | 22 | 1 | **PASS** | Produced 22 successful outputs across 161 activations; 1 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 298 | 81 | 0 | 0 | **FAIL** | Activated 81 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 526 | 76 | 66 | 0 | **PASS** | Produced 66 successful outputs across 76 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 295 | 0 | **PASS** | Produced 295 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 257 | 0 | **PASS** | Produced 257 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 290 | 0 | **PASS** | Produced 290 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 257 | 257 | 0 | **PASS** | Produced 257 successful outputs across 257 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 595 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 596 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 596 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
