# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2` / `20261206_2049`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `37defa602408a3df0a316425e1ff09b1e60bc158`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 280 | 0.04861111111111111 | 297.5 | 0 | 0 | 0 |
| blarglike | complete | 2 | 0.0011098779134295228 | 198.35 | 0 | 0 | 5 |
| cavebots | complete | 124 | 0.20666666666666667 | 262.7 | 0 | 0 | 0 |
| off_line | complete | 46 | 0.058898847631242 | 300.0 | 0 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.07882162583061232 | 0.07882162583061232 | 0.07882162583061232 | 0.07882162583061232 | None |
| asteroid_capitalist | raw_score | 1 | 280.0 | 280.0 | 280.0 | 280.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.04861111111111111 | 0.04861111111111111 | 0.04861111111111111 | 0.04861111111111111 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 124.0 | 124.0 | 124.0 | 124.0 | None |
| cavebots | normalized_score | 1 | 0.20666666666666667 | 0.20666666666666667 | 0.20666666666666667 | 0.20666666666666667 | None |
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
- score_reset_count: `2`
- score_resets: `[{"from": 280.0, "time_s": 101.0, "to": 0.0}, {"from": 220.0, "time_s": 199.2, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1236`
- held_input_control_s: `2628.3999999999996`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `1186`
- completed_actions: `235`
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
- score_reset_count: `5`
- score_resets: `[{"from": 1.0, "time_s": 43.2, "to": 0.0}, {"from": 1.0, "time_s": 77.8, "to": 0.0}, {"from": 2.0, "time_s": 149.2, "to": 0.0}, {"from": 1.0, "time_s": 185.6, "to": 0.0}, {"from": 1.0, "time_s": 187.6, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `671`
- held_input_control_s: `1138.0`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `584`
- completed_actions: `110`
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
- physical_inputs: `1104`
- held_input_control_s: `2568.4`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `1104`
- completed_actions: `127`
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
- score_reset_count: `15`
- score_resets: `[{"from": 40.0, "time_s": 12.2, "to": 5.0}, {"from": 10.0, "time_s": 16.2, "to": 2.0}, {"from": 8.0, "time_s": 19.2, "to": 2.0}, {"from": 46.0, "time_s": 90.2, "to": 2.0}, {"from": 44.0, "time_s": 98.2, "to": 1.0}, {"from": 6.0, "time_s": 129.2, "to": 3.0}, {"from": 8.0, "time_s": 132.2, "to": 4.0}, {"from": 7.0, "time_s": 142.2, "to": 2.0}, {"from": 2.0, "time_s": 165.2, "to": 1.0}, {"from": 20.0, "time_s": 172.2, "to": 1.0}, {"from": 8.0, "time_s": 175.2, "to": 2.0}, {"from": 3.0, "time_s": 181.2, "to": 1.0}, {"from": 19.0, "time_s": 185.2, "to": 1.0}, {"from": 26.0, "time_s": 213.2, "to": 4.0}, {"from": 45.0, "time_s": 258.2, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1397`
- held_input_control_s: `1746.2`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `1205`
- completed_actions: `243`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.07882162583061232**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5013, "mean": 0.190585, "p95": 0.5662}, "decision_latency_s": {"count": 5013, "mean": 0.077612, "p95": 0.1262}, "observation_to_action_latency_s": {"count": 5013, "mean": 0.162731, "p95": 0.269}, "screenshot_capture_latency_s": {"count": 5013, "mean": 0.085119, "p95": 0.1588}}` |
| effective_actions | `3936` |
| effective_actions_per_s | `3.718294` |
| model_calls | `0` |
| tokens | `{"completion_tokens": 0, "prompt_tokens": 0, "total_tokens": 0}` |
| execution_errors | `0` |
| decision_timeouts | `5` |
| episodes | `4` |
| duration_s | `1058.55` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9 | 300.0 | 300.0 | historical_context | False | 0.08756125055343891 | -0.008739624722826592 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.09013437416938767 |

## Capability Health Summary

Catalogue v1; 4 episodes and 35952 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 5007 | 1106 | **PASS** | Produced 5007 successful outputs across 4 activations; 1106 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 4816 | 1171 | 5123 | 1106 | **PASS** | Produced 5123 successful outputs across 1171 activations; 1106 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 5007 | 1743 | 1743 | 1106 | **PASS** | Produced 1743 successful outputs across 1743 activations; 1106 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 5007 | 510 | 505 | 1106 | **PASS** | Produced 505 successful outputs across 510 activations; 1106 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 4816 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 4816 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 9823 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 9823 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 712 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 712 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 4816 | 1171 | 877 | 0 | **PASS** | Produced 877 successful outputs across 1171 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 679 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 679 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 7147 | 1171 | 878 | 0 | **PASS** | Produced 878 successful outputs across 1171 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 157 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 157 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 4816 | 3260 | 0 | 1106 | **FAIL** | Activated 3260 times but produced no successful outputs; 1106 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 4816 | 1631 | 0 | 0 | **FAIL** | Activated 1631 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 1008 | 1008 | 1008 | 0 | **PASS** | Produced 1008 successful outputs across 1008 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 4408 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 4408 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched. |
| Camera movement estimation and compensation | Yes | 5007 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5007 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 5007 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5007 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 712 | 712 | 0 | 0 | **FAIL** | Activated 712 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | Yes | 5007 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5007 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | No | 5719 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 5007 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 5007 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 5528 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 4816 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1471 | 301 | **PASS** | Produced 1471 successful outputs across 1 activations; 301 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 1421 | 333 | 1471 | 301 | **PASS** | Produced 1471 successful outputs across 333 activations; 301 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 1471 | 478 | 478 | 301 | **PASS** | Produced 478 successful outputs across 478 activations; 301 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 1471 | 1 | 0 | 301 | **FAIL** | Activated 1 times but produced no successful outputs; 301 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 1421 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1421 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2892 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2892 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 207 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 207 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 1421 | 333 | 266 | 0 | **PASS** | Produced 266 successful outputs across 333 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 191 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 191 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 2085 | 333 | 267 | 0 | **PASS** | Produced 267 successful outputs across 333 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 44 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 44 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 1421 | 948 | 0 | 301 | **FAIL** | Activated 948 times but produced no successful outputs; 301 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 1421 | 475 | 0 | 0 | **FAIL** | Activated 475 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 296 | 296 | 296 | 0 | **PASS** | Produced 296 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 1236 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1236 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched. |
| Camera movement estimation and compensation | Yes | 1471 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1471 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 1471 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1471 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 207 | 207 | 0 | 0 | **FAIL** | Activated 207 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | Yes | 1471 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1471 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | No | 1678 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 1471 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1471 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1628 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 1421 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 756 | 303 | **PASS** | Produced 756 successful outputs across 1 activations; 303 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 705 | 190 | 781 | 303 | **PASS** | Produced 781 successful outputs across 190 activations; 303 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 756 | 265 | 265 | 303 | **PASS** | Produced 265 successful outputs across 265 activations; 303 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 756 | 2 | 0 | 303 | **FAIL** | Activated 2 times but produced no successful outputs; 303 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 705 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 705 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 1461 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1461 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 95 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 95 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 705 | 190 | 86 | 0 | **PASS** | Produced 86 successful outputs across 190 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 181 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 181 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 1082 | 190 | 86 | 0 | **PASS** | Produced 86 successful outputs across 190 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 44 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 44 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 705 | 766 | 0 | 303 | **FAIL** | Activated 766 times but produced no successful outputs; 303 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 705 | 383 | 0 | 0 | **FAIL** | Activated 383 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 153 | 153 | 153 | 0 | **PASS** | Produced 153 successful outputs across 153 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 671 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 671 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched. |
| Camera movement estimation and compensation | Yes | 756 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 756 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 756 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 756 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 95 | 95 | 0 | 0 | **FAIL** | Activated 95 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | Yes | 756 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 756 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | No | 851 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 756 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 756 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 800 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 705 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1282 | 328 | **PASS** | Produced 1282 successful outputs across 1 activations; 328 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 1233 | 295 | 1231 | 328 | **PASS** | Produced 1231 successful outputs across 295 activations; 328 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 1282 | 417 | 417 | 328 | **PASS** | Produced 417 successful outputs across 417 activations; 328 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 1282 | 202 | 201 | 328 | **PASS** | Produced 201 successful outputs across 202 activations; 328 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 1233 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1233 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2515 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2515 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 166 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 166 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 1233 | 295 | 243 | 0 | **PASS** | Produced 243 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 193 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 193 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 1819 | 295 | 243 | 0 | **PASS** | Produced 243 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 46 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 46 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 1233 | 888 | 0 | 328 | **FAIL** | Activated 888 times but produced no successful outputs; 328 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 1233 | 444 | 0 | 0 | **FAIL** | Activated 444 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 258 | 258 | 258 | 0 | **PASS** | Produced 258 successful outputs across 258 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 1104 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1104 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched. |
| Camera movement estimation and compensation | Yes | 1282 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1282 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 1282 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1282 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 166 | 166 | 0 | 0 | **FAIL** | Activated 166 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | Yes | 1282 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1282 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | No | 1448 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 1282 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1282 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1399 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 1233 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1498 | 174 | **PASS** | Produced 1498 successful outputs across 1 activations; 174 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 1457 | 353 | 1640 | 174 | **PASS** | Produced 1640 successful outputs across 353 activations; 174 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 1498 | 583 | 583 | 174 | **PASS** | Produced 583 successful outputs across 583 activations; 174 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 1498 | 305 | 304 | 174 | **PASS** | Produced 304 successful outputs across 305 activations; 174 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 1457 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1457 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2955 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2955 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 244 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 244 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 1457 | 353 | 282 | 0 | **PASS** | Produced 282 successful outputs across 353 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 114 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 114 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 2161 | 353 | 282 | 0 | **PASS** | Produced 282 successful outputs across 353 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 23 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 23 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 1457 | 658 | 0 | 174 | **FAIL** | Activated 658 times but produced no successful outputs; 174 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 1457 | 329 | 0 | 0 | **FAIL** | Activated 329 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 1397 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1397 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched. |
| Camera movement estimation and compensation | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 244 | 244 | 0 | 0 | **FAIL** | Activated 244 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | No | 1742 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1701 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 1457 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
