# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2` / `20261207_gca_aggregate_regression60`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `e1cd004b19b34578e9b58f996891a238f8fd766d`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 340 | 0.059027777777777776 | 60.0 | 4 | 0 | 0 |
| blarglike | complete | 1 | 0.0 | 60.0 | 5 | 0 | 0 |
| cavebots | complete | 59 | 0.09833333333333333 | 60.0 | 4 | 0 | 0 |
| off_line | complete | 36 | 0.046094750320102434 | 60.0 | 5 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.05086396535780338 | 0.05086396535780338 | 0.05086396535780338 | 0.05086396535780338 | None |
| asteroid_capitalist | raw_score | 1 | 340.0 | 340.0 | 340.0 | 340.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.059027777777777776 | 0.059027777777777776 | 0.059027777777777776 | 0.059027777777777776 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 59.0 | 59.0 | 59.0 | 59.0 | None |
| cavebots | normalized_score | 1 | 0.09833333333333333 | 0.09833333333333333 | 0.09833333333333333 | 0.09833333333333333 | None |
| off_line | raw_score | 1 | 36.0 | 36.0 | 36.0 | 36.0 | None |
| off_line | normalized_score | 1 | 0.046094750320102434 | 0.046094750320102434 | 0.046094750320102434 | 0.046094750320102434 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"active": 43.4, "uncertain": 15.999999999999998}`
- lifecycle_state_percent: `{"active": 73.06, "uncertain": 26.94}`
- lifecycle_transitions: `2`
- active_gameplay_s: `43.4`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `16.4`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `7.8341013824884795`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `268`
- held_input_control_s: `490.79999999999995`
- dispatch_rate_hz: `4.511784511784512`
- dispatched_actions: `265`
- completed_actions: `262`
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
- physical_inputs: `220`
- held_input_control_s: `231.79999999999998`
- dispatch_rate_hz: `3.7037037037037037`
- dispatched_actions: `220`
- completed_actions: `220`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"active": 57.4, "uncertain": 2.0}`
- lifecycle_state_percent: `{"active": 96.63, "uncertain": 3.37}`
- lifecycle_transitions: `2`
- active_gameplay_s: `57.4`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `2.4`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `1.0278745644599303`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `276`
- held_input_control_s: `526.6`
- dispatch_rate_hz: `4.646464646464646`
- dispatched_actions: `276`
- completed_actions: `275`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"active": 43.800000000000004, "title": 15.599999999999998}`
- lifecycle_state_percent: `{"active": 73.74, "title": 26.26}`
- lifecycle_transitions: `26`
- active_gameplay_s: `43.800000000000004`
- lifecycle_owned_s: `15.599999999999998`
- longest_lifecycle_without_input_s: `0.8000000000000043`
- cpu_suppressed_by_lifecycle: `78`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `12`
- score_resets: `[{"from": 18.0, "time_s": 5.2, "to": 2.0}, {"from": 9.0, "time_s": 9.2, "to": 2.0}, {"from": 9.0, "time_s": 13.2, "to": 3.0}, {"from": 27.0, "time_s": 20.2, "to": 3.0}, {"from": 9.0, "time_s": 24.2, "to": 4.0}, {"from": 9.0, "time_s": 28.2, "to": 5.0}, {"from": 12.0, "time_s": 31.2, "to": 1.0}, {"from": 27.0, "time_s": 38.2, "to": 5.0}, {"from": 15.0, "time_s": 41.2, "to": 1.0}, {"from": 36.0, "time_s": 49.2, "to": 2.0}, {"from": 15.0, "time_s": 53.2, "to": 3.0}, {"from": 18.0, "time_s": 58.2, "to": 5.0}]`
- score_gained_per_active_second: `0.821917808219178`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `199`
- held_input_control_s: `281.59999999999997`
- dispatch_rate_hz: `3.35016835016835`
- dispatched_actions: `153`
- completed_actions: `124`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.05086396535780338**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 1195, "mean": 0.132755, "p95": 0.1638}, "decision_latency_s": {"count": 1195, "mean": 0.028844, "p95": 0.0416}, "observation_to_action_latency_s": {"count": 1195, "mean": 0.087348, "p95": 0.1164}, "screenshot_capture_latency_s": {"count": 1195, "mean": 0.058505, "p95": 0.0828}}` |
| effective_actions | `967` |
| effective_actions_per_s | `4.029167` |
| model_calls | `18` |
| tokens | `{"completion_tokens": 8457, "prompt_tokens": 338268, "total_tokens": 346725}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `240.0` |
| asteroid_capitalist strategic request types | `{"entity_discovery": 1, "minimal_coaching": 1, "objective_understanding": 1}` |
| asteroid_capitalist strategic request outcomes | `{"entity_discovery": {"completed": 1}, "indicator_discovery": {"cancelled": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| blarglike strategic request types | `{"entity_discovery": 1, "lifecycle_recovery": 1, "minimal_coaching": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"entity_discovery": {"completed": 1}, "indicator_discovery": {"cancelled": 1}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| cavebots strategic request types | `{"entity_discovery": 2, "objective_understanding": 1}` |
| cavebots strategic request outcomes | `{"entity_discovery": {"completed": 2}, "indicator_discovery": {"cancelled": 1}, "objective_understanding": {"completed": 1}}` |
| off_line strategic request types | `{"entity_discovery": 1, "lifecycle_recovery": 1, "minimal_coaching": 1, "objective_understanding": 1}` |
| off_line strategic request outcomes | `{"entity_discovery": {"completed": 1}, "indicator_discovery": {"cancelled": 1}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V9-score-validation | 60.0 | 60.0 | historical_context | False | 0.025141378574477166 | 0.025722586783326215 |
| experiments | 60.0 | 60.0 | historical_context | False | 0.1 | -0.049136034642196624 |

## Capability Health Summary

Catalogue v1; 4 episodes and 17718 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 1191 | 0 | **PASS** | Produced 1191 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1190 | 506 | 1102 | 0 | **PASS** | Produced 1102 successful outputs across 506 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 1191 | 1191 | 875 | 0 | **PASS** | Produced 875 successful outputs across 1191 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1191 | 124 | 25 | 0 | **PASS** | Produced 25 successful outputs across 124 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1190 | 14 | 455 | 0 | **PASS** | Produced 455 successful outputs across 14 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 17 | 5 | 10 | 0 | **PASS** | Produced 10 successful outputs across 5 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 2381 | 2132 | 1413 | 0 | **PASS** | Produced 1413 successful outputs across 2132 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 1191 | 1187 | 37 | 0 | **PASS** | Produced 37 successful outputs across 1187 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 4 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 4 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 4 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 1190 | 502 | 366 | 0 | **PASS** | Produced 366 successful outputs across 502 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 92 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 92 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 2198 | 506 | 368 | 0 | **PASS** | Produced 368 successful outputs across 506 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 20 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 20 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 1190 | 1061 | 241 | 0 | **PASS** | Produced 241 successful outputs across 1061 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 1190 | 531 | 89 | 0 | **PASS** | Produced 89 successful outputs across 531 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 244 | 244 | 244 | 0 | **PASS** | Produced 244 successful outputs across 244 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 2150 | 206 | 120 | 0 | **PASS** | Produced 120 successful outputs across 206 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1191 | 1187 | 1175 | 0 | **PASS** | Produced 1175 successful outputs across 1187 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1191 | 1183 | 900 | 0 | **PASS** | Produced 900 successful outputs across 1183 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 2378 | 2378 | 0 | 0 | **FAIL** | Activated 2378 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1191 | 1187 | 1171 | 0 | **PASS** | Produced 1171 successful outputs across 1187 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 14 | 14 | 0 | 0 | **FAIL** | Activated 14 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 2382 | 2374 | 2374 | 0 | **PASS** | Produced 2374 successful outputs across 2374 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2378 | 1036 | 1036 | 0 | **PASS** | Produced 1036 successful outputs across 1036 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 2378 | 421 | 421 | 0 | **PASS** | Produced 421 successful outputs across 421 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 2381 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 1190 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1190 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 0 | **PASS** | Produced 298 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 297 | 146 | 301 | 0 | **PASS** | Produced 301 successful outputs across 146 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 298 | 298 | 297 | 0 | **PASS** | Produced 297 successful outputs across 298 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 298 | 15 | 0 | 0 | **FAIL** | Activated 15 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 297 | 3 | 149 | 0 | **PASS** | Produced 149 successful outputs across 3 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 7 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 595 | 1380 | 1207 | 0 | **PASS** | Produced 1207 successful outputs across 1380 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 37 | 0 | **PASS** | Produced 37 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 297 | 145 | 92 | 0 | **PASS** | Produced 92 successful outputs across 145 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 26 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 26 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 588 | 146 | 93 | 0 | **PASS** | Produced 93 successful outputs across 146 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 6 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 6 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 297 | 228 | 112 | 0 | **PASS** | Produced 112 successful outputs across 228 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 297 | 114 | 23 | 0 | **PASS** | Produced 23 successful outputs across 114 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 565 | 90 | 84 | 0 | **PASS** | Produced 84 successful outputs across 90 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 296 | 0 | **PASS** | Produced 296 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 274 | 0 | **PASS** | Produced 274 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 295 | 0 | **PASS** | Produced 295 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 3 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 274 | 274 | 0 | **PASS** | Produced 274 successful outputs across 274 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 62 | 62 | 0 | **PASS** | Produced 62 successful outputs across 62 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 595 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 297 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 297 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 297 | 0 | **PASS** | Produced 297 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 297 | 148 | 220 | 0 | **PASS** | Produced 220 successful outputs across 148 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 297 | 297 | 3 | 0 | **PASS** | Produced 3 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 297 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 297 | 4 | 139 | 0 | **PASS** | Produced 139 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 3 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 594 | 292 | 6 | 0 | **PASS** | Produced 6 successful outputs across 292 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 297 | 296 | 0 | 0 | **FAIL** | Activated 296 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 297 | 147 | 142 | 0 | **PASS** | Produced 142 successful outputs across 147 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 14 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 14 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 592 | 148 | 142 | 0 | **PASS** | Produced 142 successful outputs across 148 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 297 | 312 | 0 | 0 | **FAIL** | Activated 312 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 297 | 156 | 47 | 0 | **PASS** | Produced 47 successful outputs across 156 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 516 | 23 | 0 | 0 | **FAIL** | Activated 23 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 297 | 296 | 292 | 0 | **PASS** | Produced 292 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 297 | 295 | 163 | 0 | **PASS** | Produced 163 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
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
| Runtime initialization | Yes | 1 | 1 | 298 | 0 | **PASS** | Produced 298 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 298 | 146 | 297 | 0 | **PASS** | Produced 297 successful outputs across 146 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 298 | 298 | 279 | 0 | **PASS** | Produced 279 successful outputs across 298 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 298 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 298 | 3 | 42 | 0 | **PASS** | Produced 42 successful outputs across 3 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 2 | 2 | 1 | 0 | **PASS** | Produced 1 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, visual.detector_definition. |
| Entity tracking | Yes | 596 | 123 | 0 | 0 | **FAIL** | Activated 123 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 0 | 0 | **FAIL** | Activated 297 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 298 | 145 | 112 | 0 | **PASS** | Produced 112 successful outputs across 145 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 21 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 21 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 589 | 146 | 113 | 0 | **PASS** | Produced 113 successful outputs across 146 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 7 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 7 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 298 | 260 | 128 | 0 | **PASS** | Produced 128 successful outputs across 260 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 298 | 130 | 0 | 0 | **FAIL** | Activated 130 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 573 | 49 | 0 | 0 | **FAIL** | Activated 49 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 292 | 0 | **PASS** | Produced 292 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 207 | 0 | **PASS** | Produced 207 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 293 | 0 | **PASS** | Produced 293 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 3 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 212 | 212 | 0 | **PASS** | Produced 212 successful outputs across 212 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 64 | 64 | 0 | **PASS** | Produced 64 successful outputs across 64 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 596 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 596 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 0 | **PASS** | Produced 298 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 298 | 66 | 284 | 0 | **PASS** | Produced 284 successful outputs across 66 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 298 | 298 | 296 | 0 | **PASS** | Produced 296 successful outputs across 298 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 298 | 105 | 25 | 0 | **PASS** | Produced 25 successful outputs across 105 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 298 | 4 | 125 | 0 | **PASS** | Produced 125 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 5 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 596 | 337 | 200 | 0 | **PASS** | Produced 200 successful outputs across 337 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 0 | 0 | **FAIL** | Activated 297 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 298 | 65 | 20 | 0 | **PASS** | Produced 20 successful outputs across 65 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 31 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 31 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 429 | 66 | 20 | 0 | **PASS** | Produced 20 successful outputs across 66 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 6 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 6 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 298 | 261 | 1 | 0 | **PASS** | Produced 1 successful outputs across 261 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 298 | 131 | 19 | 0 | **PASS** | Produced 19 successful outputs across 131 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 496 | 44 | 36 | 0 | **PASS** | Produced 36 successful outputs across 44 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 295 | 0 | **PASS** | Produced 295 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 256 | 0 | **PASS** | Produced 256 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 290 | 0 | **PASS** | Produced 290 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 256 | 256 | 0 | **PASS** | Produced 256 successful outputs across 256 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 595 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 596 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 596 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
