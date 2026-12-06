# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10-A` / `20261206_V10A_debug30`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `30.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `cabf95445889169061aa471a1fef33f068e08a6b`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 80 | 0.013888888888888888 | 30.0 | 3 | 0 | 0 |
| blarglike | complete | 1 | 0.0 | 30.0 | 4 | 0 | 1 |
| cavebots | complete | None | 0.0 | 30.0 | 3 | 0 | 0 |
| off_line | complete | 16 | 0.020486555697823303 | 30.0 | 3 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.008593861146678048 | 0.008593861146678048 | 0.008593861146678048 | 0.008593861146678048 | None |
| asteroid_capitalist | raw_score | 1 | 80.0 | 80.0 | 80.0 | 80.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.013888888888888888 | 0.013888888888888888 | 0.013888888888888888 | 0.013888888888888888 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 0 | None | None | None | None | None |
| cavebots | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| off_line | raw_score | 1 | 16.0 | 16.0 | 16.0 | 16.0 | None |
| off_line | normalized_score | 1 | 0.020486555697823303 | 0.020486555697823303 | 0.020486555697823303 | 0.020486555697823303 | None |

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
- physical_inputs: `121`
- held_input_control_s: `218.4`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `119`
- completed_actions: `23`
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
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `132`
- held_input_control_s: `149.2`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `118`
- completed_actions: `26`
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
- physical_inputs: `122`
- held_input_control_s: `226.4`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `122`
- completed_actions: `24`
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
- score_resets: `[{"from": 16.0, "time_s": 11.2, "to": 1.0}, {"from": 8.0, "time_s": 14.2, "to": 1.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `137`
- held_input_control_s: `147.0`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `116`
- completed_actions: `28`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.008593861146678048**; scoring coverage `{'scored': 3, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 594, "mean": 0.140844, "p95": 0.1904}, "decision_latency_s": {"count": 594, "mean": 0.038271, "p95": 0.061}, "observation_to_action_latency_s": {"count": 594, "mean": 0.103117, "p95": 0.1457}, "screenshot_capture_latency_s": {"count": 594, "mean": 0.064847, "p95": 0.098}}` |
| effective_actions | `472` |
| effective_actions_per_s | `3.933333` |
| model_calls | `13` |
| tokens | `{"completion_tokens": 5223, "prompt_tokens": 145576, "total_tokens": 150799}` |
| execution_errors | `0` |
| decision_timeouts | `1` |
| episodes | `4` |
| duration_s | `120.0` |
| asteroid_capitalist strategic request types | `{"mechanics_discovery": 1, "minimal_coaching": 1, "objective_understanding": 1}` |
| asteroid_capitalist strategic request outcomes | `{"mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| blarglike strategic request types | `{"lifecycle_recovery": 1, "minimal_coaching": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"mechanics_discovery": 1, "objective_understanding": 1}` |
| cavebots strategic request outcomes | `{"mechanics_discovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| off_line strategic request types | `{"lifecycle_recovery": 1, "objective_understanding": 1}` |
| off_line strategic request outcomes | `{"lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}, "unknown": {"cancelled": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9 | 30.0 | 30.0 | incomplete_current_run | False | 0.017062707421165745 | -0.008468846274487697 |
| V8.8.9 | 30.0 | 30 | incomplete_current_run | False | 0.20807617066032558 | -0.19948230951364754 |

## Capability Health Summary

Catalogue v1; 4 episodes and 5893 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 590 | 64 | **PASS** | Produced 590 successful outputs across 4 activations; 64 runtime errors were recorded. Evidence: episode.started, model.response, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 589 | 237 | 613 | 64 | **PASS** | Produced 613 successful outputs across 237 activations; 64 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 590 | 590 | 589 | 64 | **PASS** | Produced 589 successful outputs across 590 activations; 64 runtime errors were recorded. Evidence: cpu.visual_assessment, model.response, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 590 | 99 | 94 | 64 | **PASS** | Produced 94 successful outputs across 99 activations; 64 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, model.response, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 589 | 10 | 225 | 0 | **PASS** | Produced 225 successful outputs across 10 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 1179 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1179 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 590 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 590 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 4 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 4 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 4 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 589 | 233 | 176 | 0 | **PASS** | Produced 176 successful outputs across 233 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 57 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 57 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 1059 | 237 | 180 | 0 | **PASS** | Produced 180 successful outputs across 237 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 16 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.mechanics_experiment, strategy.event. |
| Tactical inference | Yes | 589 | 478 | 0 | 62 | **FAIL** | Activated 478 times but produced no successful outputs; 62 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 589 | 239 | 0 | 0 | **FAIL** | Activated 239 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 123 | 123 | 123 | 0 | **PASS** | Produced 123 successful outputs across 123 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 512 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 590 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 590 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 590 | 590 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | No | 590 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 10 | 10 | 0 | 0 | **FAIL** | Activated 10 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 148 | 24 | **PASS** | Produced 148 successful outputs across 1 activations; 24 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 148 | 60 | 144 | 24 | **PASS** | Produced 144 successful outputs across 60 activations; 24 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 148 | 148 | 148 | 24 | **PASS** | Produced 148 successful outputs across 148 activations; 24 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 148 | 1 | 0 | 24 | **FAIL** | Activated 1 times but produced no successful outputs; 24 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 148 | 3 | 68 | 0 | **PASS** | Produced 68 successful outputs across 3 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 148 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 148 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 148 | 59 | 43 | 0 | **PASS** | Produced 43 successful outputs across 59 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 15 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 15 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 267 | 60 | 44 | 0 | **PASS** | Produced 44 successful outputs across 60 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 4 | 1 | 0 | 0 | **FAIL** | Activated 1 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.mechanics_experiment, strategy.event. |
| Tactical inference | Yes | 148 | 92 | 0 | 24 | **FAIL** | Activated 92 times but produced no successful outputs; 24 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 148 | 46 | 0 | 0 | **FAIL** | Activated 46 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 121 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 148 | 148 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 3 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 146 | 16 | **PASS** | Produced 146 successful outputs across 1 activations; 16 runtime errors were recorded. Evidence: episode.started, model.response, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 145 | 59 | 158 | 16 | **PASS** | Produced 158 successful outputs across 59 activations; 16 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 146 | 146 | 145 | 16 | **PASS** | Produced 145 successful outputs across 146 activations; 16 runtime errors were recorded. Evidence: cpu.visual_assessment, model.response, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 146 | 2 | 0 | 16 | **FAIL** | Activated 2 times but produced no successful outputs; 16 runtime errors were recorded. Evidence: lifecycle.evidence, model.response, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 145 | 3 | 58 | 0 | **PASS** | Produced 58 successful outputs across 3 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 291 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 291 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 146 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 146 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 145 | 58 | 42 | 0 | **PASS** | Produced 42 successful outputs across 58 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 16 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 16 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 262 | 59 | 43 | 0 | **PASS** | Produced 43 successful outputs across 59 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 5 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 145 | 158 | 0 | 15 | **FAIL** | Activated 158 times but produced no successful outputs; 15 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 145 | 79 | 0 | 0 | **FAIL** | Activated 79 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 132 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 146 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 146 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 146 | 146 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | No | 146 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 3 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 148 | 17 | **PASS** | Produced 148 successful outputs across 1 activations; 17 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 148 | 63 | 146 | 17 | **PASS** | Produced 146 successful outputs across 63 activations; 17 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 148 | 148 | 148 | 17 | **PASS** | Produced 148 successful outputs across 148 activations; 17 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 148 | 46 | 45 | 17 | **PASS** | Produced 45 successful outputs across 46 activations; 17 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 148 | 2 | 77 | 0 | **PASS** | Produced 77 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 148 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 148 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 148 | 62 | 51 | 0 | **PASS** | Produced 51 successful outputs across 62 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 14 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 14 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 273 | 63 | 52 | 0 | **PASS** | Produced 52 successful outputs across 63 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 4 | 1 | 0 | 0 | **FAIL** | Activated 1 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.mechanics_experiment, strategy.event. |
| Tactical inference | Yes | 148 | 94 | 0 | 17 | **FAIL** | Activated 94 times but produced no successful outputs; 17 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 148 | 47 | 0 | 0 | **FAIL** | Activated 47 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 30 | 30 | 30 | 0 | **PASS** | Produced 30 successful outputs across 30 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 122 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 148 | 148 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 2 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 148 | 7 | **PASS** | Produced 148 successful outputs across 1 activations; 7 runtime errors were recorded. Evidence: episode.started, model.response, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 148 | 55 | 165 | 7 | **PASS** | Produced 165 successful outputs across 55 activations; 7 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 148 | 148 | 148 | 7 | **PASS** | Produced 148 successful outputs across 148 activations; 7 runtime errors were recorded. Evidence: cpu.visual_assessment, model.response, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 148 | 50 | 49 | 7 | **PASS** | Produced 49 successful outputs across 50 activations; 7 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, model.response, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 148 | 2 | 22 | 0 | **PASS** | Produced 22 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 148 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 148 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 148 | 54 | 40 | 0 | **PASS** | Produced 40 successful outputs across 54 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 12 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 12 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 257 | 55 | 41 | 0 | **PASS** | Produced 41 successful outputs across 55 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 3 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 148 | 134 | 0 | 6 | **FAIL** | Activated 134 times but produced no successful outputs; 6 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 148 | 67 | 0 | 0 | **FAIL** | Activated 67 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 137 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 148 | 148 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 2 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |

Raw evidence publication: `incomplete`; 9 files published; 1 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
