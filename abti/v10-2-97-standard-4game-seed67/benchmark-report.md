# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.97-lumine2-cpu-busy-reset-recovery` / `v10-2-97-standard-4game-seed67`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `lumine2-cpu` / `strategic`
- Artifact profile: `lean`
- Model: `Lumine2` / `None`; backend `official Lumine 2 HTTP API`
- Source revision: `931fade15d4043db2d703031c78dd0b639ec6b12`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 710 | 0.1232638888888889 | 300.0 | 59 | 0 | 15 |
| blarglike | complete | 1 | 0.0 | 300.0 | 306 | 0 | 7 |
| cavebots | complete | 89 | 0.14833333333333334 | 300.0 | 142 | 0 | 0 |
| off_line | complete | 24 | 0.030729833546734954 | 300.0 | 338 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0755817639422393 | 0.0755817639422393 | 0.0755817639422393 | 0.0755817639422393 | None |
| asteroid_capitalist | raw_score | 1 | 710.0 | 710.0 | 710.0 | 710.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.1232638888888889 | 0.1232638888888889 | 0.1232638888888889 | 0.1232638888888889 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 89.0 | 89.0 | 89.0 | 89.0 | None |
| cavebots | normalized_score | 1 | 0.14833333333333334 | 0.14833333333333334 | 0.14833333333333334 | 0.14833333333333334 | None |
| off_line | raw_score | 1 | 24.0 | 24.0 | 24.0 | 24.0 | None |
| off_line | normalized_score | 1 | 0.030729833546734954 | 0.030729833546734954 | 0.030729833546734954 | 0.030729833546734954 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"active": 163.6, "overlay": 0.7999999999999972, "title": 126.19999999999999, "uncertain": 6.400000000000006}`
- lifecycle_state_percent: `{"active": 55.08, "overlay": 0.27, "title": 42.49, "uncertain": 2.15}`
- lifecycle_transitions: `15`
- active_gameplay_s: `163.6`
- lifecycle_owned_s: `296.99999999999994`
- longest_lifecycle_without_input_s: `0.40000000000000036`
- cpu_suppressed_by_lifecycle: `632`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `2.8`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 710.0, "time_s": 197.4, "to": 0.0}]`
- score_gained_per_active_second: `4.3398533007334965`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `632`
- held_input_control_s: `294.8`
- dispatch_rate_hz: `2.127946127946128`
- dispatched_actions: `632`
- completed_actions: `1394`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"active": 251.6, "failure": 25.200000000000056, "title": 1.0, "uncertain": 21.79999999999997}`
- lifecycle_state_percent: `{"active": 83.98, "failure": 8.41, "title": 0.33, "uncertain": 7.28}`
- lifecycle_transitions: `64`
- active_gameplay_s: `251.6`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.40000000000000013`
- cpu_suppressed_by_lifecycle: `1211`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.2`
- death_count: `21`
- restart_latency_mean_s: `1.761344537815126`
- restart_count: `119`
- score_reset_count: `21`
- score_resets: `[{"from": 1.0, "time_s": 14.4, "to": 0.0}, {"from": 1.0, "time_s": 32.2, "to": 0.0}, {"from": 1.0, "time_s": 51.0, "to": 0.0}, {"from": 1.0, "time_s": 63.2, "to": 0.0}, {"from": 1.0, "time_s": 78.2, "to": 0.0}, {"from": 1.0, "time_s": 90.2, "to": 0.0}, {"from": 1.0, "time_s": 105.4, "to": 0.0}, {"from": 1.0, "time_s": 119.4, "to": 0.0}, {"from": 1.0, "time_s": 132.6, "to": 0.0}, {"from": 1.0, "time_s": 144.6, "to": 0.0}, {"from": 1.0, "time_s": 156.6, "to": 0.0}, {"from": 1.0, "time_s": 169.8, "to": 0.0}, {"from": 1.0, "time_s": 188.6, "to": 0.0}, {"from": 1.0, "time_s": 201.0, "to": 0.0}, {"from": 1.0, "time_s": 215.4, "to": 0.0}, {"from": 1.0, "time_s": 227.8, "to": 0.0}, {"from": 1.0, "time_s": 246.8, "to": 0.0}, {"from": 1.0, "time_s": 259.0, "to": 0.0}, {"from": 1.0, "time_s": 272.4, "to": 0.0}, {"from": 1.0, "time_s": 285.8, "to": 0.0}, {"from": 1.0, "time_s": 298.4, "to": 0.0}]`
- score_gained_per_active_second: `0.00397456279809221`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1236`
- held_input_control_s: `2000.0`
- dispatch_rate_hz: `4.125500667556742`
- dispatched_actions: `1223`
- completed_actions: `1447`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"active": 296.59999999999997, "uncertain": 3.0}`
- lifecycle_state_percent: `{"active": 99.0, "uncertain": 1.0}`
- lifecycle_transitions: `2`
- active_gameplay_s: `296.59999999999997`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.40000000000000036`
- cpu_suppressed_by_lifecycle: `1405`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `3.2`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `0.3000674308833446`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1404`
- held_input_control_s: `875.0`
- dispatch_rate_hz: `4.686248331108144`
- dispatched_actions: `1404`
- completed_actions: `1419`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"active": 197.39999999999992, "title": 102.00000000000009}`
- lifecycle_state_percent: `{"active": 65.93, "title": 34.07}`
- lifecycle_transitions: `136`
- active_gameplay_s: `197.39999999999992`
- lifecycle_owned_s: `299.40000000000003`
- longest_lifecycle_without_input_s: `0.20000000000004547`
- cpu_suppressed_by_lifecycle: `860`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `67`
- score_resets: `[{"from": 16.0, "time_s": 5.2, "to": 2.0}, {"from": 7.0, "time_s": 9.2, "to": 2.0}, {"from": 9.0, "time_s": 13.2, "to": 1.0}, {"from": 9.0, "time_s": 18.2, "to": 5.0}, {"from": 8.0, "time_s": 22.2, "to": 4.0}, {"from": 9.0, "time_s": 26.2, "to": 3.0}, {"from": 9.0, "time_s": 30.2, "to": 2.0}, {"from": 9.0, "time_s": 34.2, "to": 1.0}, {"from": 9.0, "time_s": 39.2, "to": 5.0}, {"from": 9.0, "time_s": 43.2, "to": 4.0}, {"from": 9.0, "time_s": 47.2, "to": 3.0}, {"from": 9.0, "time_s": 51.2, "to": 2.0}, {"from": 9.0, "time_s": 55.2, "to": 1.0}, {"from": 9.0, "time_s": 60.2, "to": 5.0}, {"from": 9.0, "time_s": 64.2, "to": 4.0}, {"from": 9.0, "time_s": 68.2, "to": 3.0}, {"from": 9.0, "time_s": 72.2, "to": 2.0}, {"from": 9.0, "time_s": 76.2, "to": 1.0}, {"from": 9.0, "time_s": 81.2, "to": 5.0}, {"from": 9.0, "time_s": 85.2, "to": 4.0}, {"from": 9.0, "time_s": 89.2, "to": 3.0}, {"from": 9.0, "time_s": 93.2, "to": 2.0}, {"from": 9.0, "time_s": 97.2, "to": 1.0}, {"from": 9.0, "time_s": 102.2, "to": 5.0}, {"from": 9.0, "time_s": 106.2, "to": 4.0}, {"from": 9.0, "time_s": 110.2, "to": 3.0}, {"from": 9.0, "time_s": 114.2, "to": 2.0}, {"from": 9.0, "time_s": 118.2, "to": 1.0}, {"from": 9.0, "time_s": 123.2, "to": 5.0}, {"from": 9.0, "time_s": 127.2, "to": 4.0}, {"from": 9.0, "time_s": 131.2, "to": 3.0}, {"from": 9.0, "time_s": 135.2, "to": 2.0}, {"from": 9.0, "time_s": 139.2, "to": 1.0}, {"from": 9.0, "time_s": 144.2, "to": 5.0}, {"from": 9.0, "time_s": 148.2, "to": 4.0}, {"from": 9.0, "time_s": 152.2, "to": 3.0}, {"from": 9.0, "time_s": 156.2, "to": 2.0}, {"from": 9.0, "time_s": 160.2, "to": 1.0}, {"from": 22.0, "time_s": 166.2, "to": 3.0}, {"from": 9.0, "time_s": 170.2, "to": 2.0}, {"from": 24.0, "time_s": 176.2, "to": 3.0}, {"from": 9.0, "time_s": 180.2, "to": 2.0}, {"from": 22.0, "time_s": 186.2, "to": 4.0}, {"from": 9.0, "time_s": 190.2, "to": 3.0}, {"from": 9.0, "time_s": 194.2, "to": 2.0}, {"from": 9.0, "time_s": 198.2, "to": 1.0}, {"from": 9.0, "time_s": 203.2, "to": 5.0}, {"from": 9.0, "time_s": 207.2, "to": 3.0}, {"from": 8.0, "time_s": 211.2, "to": 3.0}, {"from": 9.0, "time_s": 215.2, "to": 2.0}, {"from": 24.0, "time_s": 221.2, "to": 3.0}, {"from": 24.0, "time_s": 227.2, "to": 3.0}, {"from": 8.0, "time_s": 231.2, "to": 3.0}, {"from": 9.0, "time_s": 235.2, "to": 2.0}, {"from": 22.0, "time_s": 241.2, "to": 4.0}, {"from": 9.0, "time_s": 245.2, "to": 3.0}, {"from": 9.0, "time_s": 249.2, "to": 2.0}, {"from": 9.0, "time_s": 254.2, "to": 5.0}, {"from": 9.0, "time_s": 258.2, "to": 4.0}, {"from": 9.0, "time_s": 262.2, "to": 3.0}, {"from": 9.0, "time_s": 266.2, "to": 2.0}, {"from": 9.0, "time_s": 270.2, "to": 1.0}, {"from": 24.0, "time_s": 276.2, "to": 2.0}, {"from": 9.0, "time_s": 280.2, "to": 1.0}, {"from": 24.0, "time_s": 286.2, "to": 2.0}, {"from": 9.0, "time_s": 290.2, "to": 1.0}, {"from": 24.0, "time_s": 296.2, "to": 2.0}]`
- score_gained_per_active_second: `0.12158054711246205`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `875`
- held_input_control_s: `1479.4`
- dispatch_rate_hz: `2.9225116900467603`
- dispatched_actions: `859`
- completed_actions: `1281`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.0755817639422393**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5791, "mean": 0.105825, "p95": 0.1312}, "adapter_observation_materialization_latency_s": {"count": 5791, "mean": 0.008515, "p95": 0.014195}, "browser_capture_latency_s": {"count": 5791, "mean": 0.02847, "p95": 0.049639}, "browser_frame_age_s": {"count": 5791, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 5791, "mean": 0.062219, "p95": 0.1205}, "lumine_image_preparation_latency_s": {"count": 846, "mean": 0.005101, "p95": 0.01225}, "observation_to_action_latency_s": {"count": 5791, "mean": 0.116847, "p95": 0.1859}, "official_observation_delivery_latency_s": {"count": 5791, "mean": 0.054628, "p95": 0.0717}, "screenshot_capture_latency_s": {"count": 5791, "mean": 0.054628, "p95": 0.0717}, "screenshot_persistence_latency_s": {"count": 5702, "mean": 0.001259, "p95": 0.00206}}` |
| effective_actions | `5541` |
| effective_actions_per_s | `4.6175` |
| model_calls | `845` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `22` |
| episodes | `4` |
| duration_s | `1200.0` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.96-lumine2-cpu-canonical-action-metrics | 300.0 | 300.0 | incomplete_reference | False | 0.0755817639422393 | 0.0 |
| V10.2 | 300.0 | 300.0 | historical_context | False | 0.7510210156138853 | -0.6754392516716461 |

## Capability Health Summary

Catalogue v1; 4 episodes and 156481 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 5791 | 70 | **PASS** | Produced 5791 successful outputs across 4 activations; 70 runtime errors were recorded. Evidence: episode.started, lifecycle.source_recognition, lifecycle.transition, lumine.inference_attempt, observation.available. |
| CPU exploration and action execution | Yes | 5680 | 4122 | 4353 | 70 | **PASS** | Produced 4353 successful outputs across 4122 activations; 70 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, lifecycle.source_recognition, lifecycle.transition. |
| Visual capture and processing | Yes | 5791 | 11575 | 10027 | 70 | **PASS** | Produced 10027 successful outputs across 11575 activations; 70 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.source_recognition, lifecycle.transition, lumine.inference_attempt, observation.available. |
| Lifecycle recognition and recovery | Yes | 5791 | 740 | 520 | 70 | **PASS** | Produced 520 successful outputs across 740 activations; 70 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, lumine.inference_attempt, observation.available. |
| Strategic LLM scheduling and guidance | No | 5707 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 11498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 5707 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 5707 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 5707 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 5707 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 1163 | 1163 | 1163 | 0 | **PASS** | Produced 1163 successful outputs across 1163 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 8405 | 1441 | 512 | 0 | **PASS** | Produced 512 successful outputs across 1441 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 5791 | 4258 | 3984 | 0 | **PASS** | Produced 3984 successful outputs across 4258 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 5791 | 4258 | 2760 | 0 | **PASS** | Produced 2760 successful outputs across 4258 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 4258 | 4258 | 0 | 0 | **FAIL** | Activated 4258 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 5791 | 4258 | 3322 | 0 | **PASS** | Produced 3322 successful outputs across 4258 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 5791 | 4258 | 4258 | 0 | **PASS** | Produced 4258 successful outputs across 4258 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 10049 | 2801 | 2801 | 0 | **PASS** | Produced 2801 successful outputs across 2801 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 10049 | 1654 | 1654 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 5707 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 1691 | 1691 | 838 | 7 | **PASS** | Produced 838 successful outputs across 1691 activations; 7 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 4 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 12 | 12 | 25 | 0 | **PASS** | Produced 25 successful outputs across 12 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 5784 | 5784 | 5784 | 0 | **PASS** | Produced 5784 successful outputs across 5784 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 7475 | 97803 | 13058 | 0 | **PASS** | Produced 13058 successful outputs across 97803 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 5444 | 5444 | 0 | 0 | **FAIL** | Activated 5444 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1395 | 7 | **PASS** | Produced 1395 successful outputs across 1 activations; 7 runtime errors were recorded. Evidence: episode.started, lumine.inference_attempt, observation.available. |
| CPU exploration and action execution | Yes | 1312 | 632 | 632 | 7 | **PASS** | Produced 632 successful outputs across 632 activations; 7 runtime errors were recorded. Evidence: agent.decision, input.dispatched, lumine.inference_attempt. |
| Visual capture and processing | Yes | 1395 | 2784 | 2057 | 7 | **PASS** | Produced 2057 successful outputs across 2784 activations; 7 runtime errors were recorded. Evidence: cpu.visual_assessment, lumine.inference_attempt, observation.available. |
| Lifecycle recognition and recovery | Yes | 1395 | 185 | 168 | 7 | **PASS** | Produced 168 successful outputs across 185 activations; 7 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, lumine.inference_attempt, observation.available. |
| Strategic LLM scheduling and guidance | No | 1312 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2707 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1312 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1312 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1312 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1312 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 280 | 280 | 280 | 0 | **PASS** | Produced 280 successful outputs across 280 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 1350 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1350 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1395 | 718 | 716 | 0 | **PASS** | Produced 716 successful outputs across 718 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1395 | 718 | 716 | 0 | **PASS** | Produced 716 successful outputs across 718 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 718 | 718 | 0 | 0 | **FAIL** | Activated 718 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1395 | 718 | 0 | 0 | **FAIL** | Activated 718 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1395 | 718 | 718 | 0 | **PASS** | Produced 718 successful outputs across 718 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2113 | 716 | 716 | 0 | **PASS** | Produced 716 successful outputs across 716 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2113 | 132 | 132 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1312 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 119 | 119 | 52 | 7 | **PASS** | Produced 52 successful outputs across 119 activations; 7 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1389 | 1389 | 1389 | 0 | **PASS** | Produced 1389 successful outputs across 1389 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1508 | 25329 | 2173 | 0 | **PASS** | Produced 2173 successful outputs across 25329 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1353 | 1353 | 0 | 0 | **FAIL** | Activated 1353 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1463 | 63 | **PASS** | Produced 1463 successful outputs across 1 activations; 63 runtime errors were recorded. Evidence: episode.started, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| CPU exploration and action execution | Yes | 1436 | 1211 | 1211 | 63 | **PASS** | Produced 1211 successful outputs across 1211 activations; 63 runtime errors were recorded. Evidence: agent.decision, input.dispatched, lifecycle.source_recognition, lifecycle.transition. |
| Visual capture and processing | Yes | 1463 | 2926 | 2718 | 63 | **PASS** | Produced 2718 successful outputs across 2926 activations; 63 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Lifecycle recognition and recovery | Yes | 1463 | 107 | 42 | 63 | **PASS** | Produced 42 successful outputs across 107 activations; 63 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1463 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2926 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1463 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1463 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1463 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1463 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 294 | 294 | 294 | 0 | **PASS** | Produced 294 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 2438 | 738 | 392 | 0 | **PASS** | Produced 392 successful outputs across 738 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1463 | 1202 | 1129 | 0 | **PASS** | Produced 1129 successful outputs across 1202 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1463 | 1202 | 1140 | 0 | **PASS** | Produced 1140 successful outputs across 1202 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1202 | 1202 | 0 | 0 | **FAIL** | Activated 1202 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1463 | 1202 | 1139 | 0 | **PASS** | Produced 1139 successful outputs across 1202 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1463 | 1202 | 1202 | 0 | **PASS** | Produced 1202 successful outputs across 1202 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2665 | 1156 | 1156 | 0 | **PASS** | Produced 1156 successful outputs across 1156 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2665 | 1186 | 1186 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1463 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 612 | 612 | 306 | 0 | **PASS** | Produced 306 successful outputs across 612 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 12 | 12 | 25 | 0 | **PASS** | Produced 25 successful outputs across 12 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1463 | 1463 | 1463 | 0 | **PASS** | Produced 1463 successful outputs across 1463 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 2075 | 7757 | 3646 | 0 | **PASS** | Produced 3646 successful outputs across 7757 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1171 | 1171 | 0 | 0 | **FAIL** | Activated 1171 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1434 | 0 | **PASS** | Produced 1434 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1434 | 1404 | 1418 | 0 | **PASS** | Produced 1418 successful outputs across 1404 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1434 | 2868 | 2840 | 0 | **PASS** | Produced 2840 successful outputs across 2868 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1434 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1434 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2868 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1434 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1434 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1434 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1434 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 288 | 288 | 288 | 0 | **PASS** | Produced 288 successful outputs across 288 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 2822 | 77 | 54 | 0 | **PASS** | Produced 54 successful outputs across 77 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1434 | 1418 | 1416 | 0 | **PASS** | Produced 1416 successful outputs across 1418 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1434 | 1418 | 52 | 0 | **PASS** | Produced 52 successful outputs across 1418 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1418 | 1418 | 0 | 0 | **FAIL** | Activated 1418 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1434 | 1418 | 1416 | 0 | **PASS** | Produced 1416 successful outputs across 1418 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1434 | 1418 | 1418 | 0 | **PASS** | Produced 1418 successful outputs across 1418 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2852 | 77 | 77 | 0 | **PASS** | Produced 77 successful outputs across 77 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2852 | 336 | 336 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1434 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 284 | 284 | 142 | 0 | **PASS** | Produced 142 successful outputs across 284 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1434 | 1434 | 1434 | 0 | **PASS** | Produced 1434 successful outputs across 1434 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1718 | 48410 | 4257 | 0 | **PASS** | Produced 4257 successful outputs across 48410 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1424 | 1424 | 0 | 0 | **FAIL** | Activated 1424 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 0 | **PASS** | Produced 1499 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1498 | 875 | 1092 | 0 | **PASS** | Produced 1092 successful outputs across 875 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1499 | 2997 | 2412 | 0 | **PASS** | Produced 2412 successful outputs across 2997 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1499 | 446 | 310 | 0 | **PASS** | Produced 310 successful outputs across 446 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2997 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 1795 | 626 | 66 | 0 | **PASS** | Produced 66 successful outputs across 626 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1499 | 920 | 723 | 0 | **PASS** | Produced 723 successful outputs across 920 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1499 | 920 | 852 | 0 | **PASS** | Produced 852 successful outputs across 920 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 920 | 920 | 0 | 0 | **FAIL** | Activated 920 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1499 | 920 | 767 | 0 | **PASS** | Produced 767 successful outputs across 920 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1499 | 920 | 920 | 0 | **PASS** | Produced 920 successful outputs across 920 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2419 | 852 | 852 | 0 | **PASS** | Produced 852 successful outputs across 852 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2419 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 676 | 676 | 338 | 0 | **PASS** | Produced 338 successful outputs across 676 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1498 | 1498 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 2174 | 16307 | 2982 | 0 | **PASS** | Produced 2982 successful outputs across 16307 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1496 | 1496 | 0 | 0 | **FAIL** | Activated 1496 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
