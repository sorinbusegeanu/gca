# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10-B` / `20261206_V10B_debug30`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `30.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `cabf95445889169061aa471a1fef33f068e08a6b`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 40 | 0.006944444444444444 | 30.0 | 6 | 0 | 3 |
| blarglike | complete | 2 | 0.0011098779134295228 | 30.0 | 5 | 0 | 1 |
| cavebots | complete | 13 | 0.021666666666666667 | 30.0 | 5 | 0 | 0 |
| off_line | complete | 46 | 0.058898847631242 | 30.0 | 3 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.022154959163945658 | 0.022154959163945658 | 0.022154959163945658 | 0.022154959163945658 | None |
| asteroid_capitalist | raw_score | 1 | 40.0 | 40.0 | 40.0 | 40.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.006944444444444444 | 0.006944444444444444 | 0.006944444444444444 | 0.006944444444444444 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 13.0 | 13.0 | 13.0 | 13.0 | None |
| cavebots | normalized_score | 1 | 0.021666666666666667 | 0.021666666666666667 | 0.021666666666666667 | 0.021666666666666667 | None |
| off_line | raw_score | 1 | 46.0 | 46.0 | 46.0 | 46.0 | None |
| off_line | normalized_score | 1 | 0.058898847631242 | 0.058898847631242 | 0.058898847631242 | 0.058898847631242 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `N/A`
- lifecycle_state_percent: `N/A`
- lifecycle_transitions: `N/A`
- active_gameplay_s: `N/A`
- lifecycle_owned_s: `N/A`
- longest_lifecycle_without_input_s: `N/A`
- cpu_suppressed_by_lifecycle: `N/A`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `N/A`
- time_to_first_active_s: `N/A`
- death_count: `N/A`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `88`
- held_input_control_s: `210.6`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `87`
- completed_actions: `22`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `N/A`
- lifecycle_state_percent: `N/A`
- lifecycle_transitions: `N/A`
- active_gameplay_s: `N/A`
- lifecycle_owned_s: `N/A`
- longest_lifecycle_without_input_s: `N/A`
- cpu_suppressed_by_lifecycle: `N/A`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `N/A`
- time_to_first_active_s: `N/A`
- death_count: `N/A`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 2.0, "time_s": 25.2, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `132`
- held_input_control_s: `152.4`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `114`
- completed_actions: `27`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `N/A`
- lifecycle_state_percent: `N/A`
- lifecycle_transitions: `N/A`
- active_gameplay_s: `N/A`
- lifecycle_owned_s: `N/A`
- longest_lifecycle_without_input_s: `N/A`
- cpu_suppressed_by_lifecycle: `N/A`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `N/A`
- time_to_first_active_s: `N/A`
- death_count: `N/A`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `125`
- held_input_control_s: `235.4`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `125`
- completed_actions: `18`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `N/A`
- lifecycle_state_percent: `N/A`
- lifecycle_transitions: `N/A`
- active_gameplay_s: `N/A`
- lifecycle_owned_s: `N/A`
- longest_lifecycle_without_input_s: `N/A`
- cpu_suppressed_by_lifecycle: `N/A`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `N/A`
- time_to_first_active_s: `N/A`
- death_count: `N/A`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `2`
- score_resets: `[{"from": 46.0, "time_s": 17.2, "to": 2.0}, {"from": 8.0, "time_s": 20.2, "to": 2.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `109`
- held_input_control_s: `140.6`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `88`
- completed_actions: `29`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.022154959163945658**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 558, "mean": 0.231692, "p95": 0.7266}, "decision_latency_s": {"count": 558, "mean": 0.068455, "p95": 0.1457}, "observation_to_action_latency_s": {"count": 558, "mean": 0.164088, "p95": 0.3026}, "screenshot_capture_latency_s": {"count": 558, "mean": 0.095633, "p95": 0.1765}}` |
| effective_actions | `403` |
| effective_actions_per_s | `3.358333` |
| model_calls | `19` |
| tokens | `{"completion_tokens": 5425, "prompt_tokens": 280071, "total_tokens": 285496}` |
| execution_errors | `0` |
| decision_timeouts | `4` |
| episodes | `4` |
| duration_s | `120.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 1, "mechanics_discovery": 1, "minimal_coaching": 2, "objective_understanding": 1}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 1}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 2}, "objective_understanding": {"completed": 1}}` |
| blarglike strategic request types | `{"lifecycle_recovery": 2, "minimal_coaching": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"lifecycle_recovery": {"completed": 2}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"lifecycle_recovery": 1, "mechanics_discovery": 1, "minimal_coaching": 1, "objective_understanding": 1}` |
| cavebots strategic request outcomes | `{"lifecycle_recovery": {"completed": 1}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"lifecycle_recovery": 2}` |
| off_line strategic request outcomes | `{"lifecycle_recovery": {"completed": 2}, "unknown": {"cancelled": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9 | 30.0 | 30.0 | incomplete_reference | False | 0.0 | 0.022154959163945658 |
| V8.8.9 | 30.0 | 30 | historical_context | False | 0.20807617066032558 | -0.1859212114963799 |

## Capability Health Summary

Catalogue v1; 4 episodes and 6061 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 554 | 153 | **PASS** | Produced 554 successful outputs across 4 activations; 153 runtime errors were recorded. Evidence: episode.started, model.response, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 550 | 226 | 550 | 153 | **PASS** | Produced 550 successful outputs across 226 activations; 153 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 554 | 554 | 554 | 153 | **PASS** | Produced 554 successful outputs across 554 activations; 153 runtime errors were recorded. Evidence: cpu.visual_assessment, model.response, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 554 | 62 | 57 | 153 | **PASS** | Produced 57 successful outputs across 62 activations; 153 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, model.response, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 550 | 16 | 193 | 0 | **PASS** | Produced 193 successful outputs across 16 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 1104 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1104 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 554 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 554 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 4 | 3 | 3 | 0 | **PASS** | Produced 3 successful outputs across 3 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 6 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 12 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 550 | 222 | 137 | 0 | **PASS** | Produced 137 successful outputs across 222 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 80 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 80 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 998 | 226 | 141 | 0 | **PASS** | Produced 141 successful outputs across 226 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 23 | 1 | 0 | 0 | **FAIL** | Activated 1 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.mechanics_experiment, strategy.event. |
| Tactical inference | Yes | 550 | 418 | 0 | 150 | **FAIL** | Activated 418 times but produced no successful outputs; 150 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 550 | 209 | 7 | 0 | **PASS** | Produced 7 successful outputs across 209 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 117 | 117 | 117 | 0 | **PASS** | Produced 117 successful outputs across 117 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 1008 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1008 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 554 | 554 | 530 | 0 | **PASS** | Produced 530 successful outputs across 554 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 554 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 554 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 1108 | 1108 | 0 | 0 | **FAIL** | Activated 1108 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 554 | 554 | 0 | 0 | **FAIL** | Activated 554 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 16 | 16 | 0 | 0 | **FAIL** | Activated 16 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 115 | 42 | **PASS** | Produced 115 successful outputs across 1 activations; 42 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 112 | 53 | 110 | 42 | **PASS** | Produced 110 successful outputs across 53 activations; 42 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 115 | 115 | 115 | 42 | **PASS** | Produced 115 successful outputs across 115 activations; 42 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 115 | 1 | 0 | 42 | **FAIL** | Activated 1 times but produced no successful outputs; 42 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 112 | 6 | 73 | 0 | **PASS** | Produced 73 successful outputs across 6 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 227 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 227 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 115 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 115 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 12 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 112 | 52 | 21 | 0 | **PASS** | Produced 21 successful outputs across 52 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 23 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 23 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 217 | 53 | 22 | 0 | **PASS** | Produced 22 successful outputs across 53 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 7 | 1 | 0 | 0 | **FAIL** | Activated 1 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.mechanics_experiment, strategy.event. |
| Tactical inference | Yes | 112 | 116 | 0 | 42 | **FAIL** | Activated 116 times but produced no successful outputs; 42 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 112 | 58 | 7 | 0 | **PASS** | Produced 7 successful outputs across 58 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 25 | 25 | 25 | 0 | **PASS** | Produced 25 successful outputs across 25 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 203 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 203 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 115 | 115 | 105 | 0 | **PASS** | Produced 105 successful outputs across 115 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 115 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 115 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 230 | 230 | 0 | 0 | **FAIL** | Activated 230 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 115 | 115 | 0 | 0 | **FAIL** | Activated 115 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 6 | 6 | 0 | 0 | **FAIL** | Activated 6 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 143 | 53 | **PASS** | Produced 143 successful outputs across 1 activations; 53 runtime errors were recorded. Evidence: episode.started, model.response, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 142 | 61 | 159 | 53 | **PASS** | Produced 159 successful outputs across 61 activations; 53 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 143 | 143 | 143 | 53 | **PASS** | Produced 143 successful outputs across 143 activations; 53 runtime errors were recorded. Evidence: cpu.visual_assessment, model.response, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 143 | 2 | 0 | 53 | **FAIL** | Activated 2 times but produced no successful outputs; 53 runtime errors were recorded. Evidence: lifecycle.evidence, model.response, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 142 | 4 | 26 | 0 | **PASS** | Produced 26 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 285 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 285 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 143 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 143 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 142 | 60 | 37 | 0 | **PASS** | Produced 37 successful outputs across 60 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 22 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 22 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 263 | 61 | 38 | 0 | **PASS** | Produced 38 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 7 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 7 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 142 | 112 | 0 | 52 | **FAIL** | Activated 112 times but produced no successful outputs; 52 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 142 | 56 | 0 | 0 | **FAIL** | Activated 56 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 30 | 30 | 30 | 0 | **PASS** | Produced 30 successful outputs across 30 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 275 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 275 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 143 | 143 | 139 | 0 | **PASS** | Produced 139 successful outputs across 143 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 143 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 143 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 286 | 286 | 0 | 0 | **FAIL** | Activated 286 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 143 | 143 | 0 | 0 | **FAIL** | Activated 143 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 148 | 36 | **PASS** | Produced 148 successful outputs across 1 activations; 36 runtime errors were recorded. Evidence: episode.started, model.response, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 148 | 67 | 143 | 36 | **PASS** | Produced 143 successful outputs across 67 activations; 36 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 148 | 148 | 148 | 36 | **PASS** | Produced 148 successful outputs across 148 activations; 36 runtime errors were recorded. Evidence: cpu.visual_assessment, model.response, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 148 | 30 | 29 | 36 | **PASS** | Produced 29 successful outputs across 30 activations; 36 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, model.response, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 148 | 4 | 91 | 0 | **PASS** | Produced 91 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 148 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 148 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 148 | 66 | 53 | 0 | **PASS** | Produced 53 successful outputs across 66 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 23 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 23 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 281 | 67 | 54 | 0 | **PASS** | Produced 54 successful outputs across 67 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 6 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 6 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 148 | 110 | 0 | 35 | **FAIL** | Activated 110 times but produced no successful outputs; 35 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 148 | 55 | 0 | 0 | **FAIL** | Activated 55 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 273 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 273 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 148 | 148 | 145 | 0 | **PASS** | Produced 145 successful outputs across 148 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 148 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 148 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 296 | 296 | 0 | 0 | **FAIL** | Activated 296 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 148 | 148 | 0 | 0 | **FAIL** | Activated 148 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 148 | 22 | **PASS** | Produced 148 successful outputs across 1 activations; 22 runtime errors were recorded. Evidence: episode.started, model.response, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 148 | 45 | 138 | 22 | **PASS** | Produced 138 successful outputs across 45 activations; 22 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 148 | 148 | 148 | 22 | **PASS** | Produced 148 successful outputs across 148 activations; 22 runtime errors were recorded. Evidence: cpu.visual_assessment, model.response, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 148 | 29 | 28 | 22 | **PASS** | Produced 28 successful outputs across 29 activations; 22 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, model.response, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 148 | 2 | 3 | 0 | **PASS** | Produced 3 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 148 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 148 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 148 | 44 | 26 | 0 | **PASS** | Produced 26 successful outputs across 44 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 12 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 12 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 237 | 45 | 27 | 0 | **PASS** | Produced 27 successful outputs across 45 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 3 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 148 | 80 | 0 | 21 | **FAIL** | Activated 80 times but produced no successful outputs; 21 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 148 | 40 | 0 | 0 | **FAIL** | Activated 40 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 257 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 257 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 148 | 148 | 141 | 0 | **PASS** | Produced 141 successful outputs across 148 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 148 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 148 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 296 | 296 | 0 | 0 | **FAIL** | Activated 296 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 148 | 148 | 0 | 0 | **FAIL** | Activated 148 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 2 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |

Raw evidence publication: `incomplete`; 9 files published; 1 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
