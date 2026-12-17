# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.104-lumine2-cpu-smart-quote-restart-dispatch` / `20261217_0620`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `lumine2-cpu` / `strategic`
- Artifact profile: `diagnostic`
- Model: `Lumine2-EN` / `None`; backend `official Lumine 2 HTTP API`
- Source revision: `931fade15d4043db2d703031c78dd0b639ec6b12`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 540 | 0.09375 | 300.0 | 29 | 0 | 1 |
| blarglike | complete | 4 | 0.003329633740288568 | 300.0 | 195 | 0 | 19 |
| cavebots | complete | 89 | 0.14833333333333334 | 300.0 | 68 | 0 | 10 |
| off_line | complete | 24 | 0.030729833546734954 | 300.0 | 343 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.06903570015508921 | 0.06903570015508921 | 0.06903570015508921 | 0.06903570015508921 | None |
| asteroid_capitalist | raw_score | 1 | 540.0 | 540.0 | 540.0 | 540.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.09375 | 0.09375 | 0.09375 | 0.09375 | None |
| blarglike | raw_score | 1 | 4.0 | 4.0 | 4.0 | 4.0 | None |
| blarglike | normalized_score | 1 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | None |
| cavebots | raw_score | 1 | 89.0 | 89.0 | 89.0 | 89.0 | None |
| cavebots | normalized_score | 1 | 0.14833333333333334 | 0.14833333333333334 | 0.14833333333333334 | 0.14833333333333334 | None |
| off_line | raw_score | 1 | 24.0 | 24.0 | 24.0 | 24.0 | None |
| off_line | normalized_score | 1 | 0.030729833546734954 | 0.030729833546734954 | 0.030729833546734954 | 0.030729833546734954 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"active": 72.4, "title": 212.2, "uncertain": 12.400000000000006}`
- lifecycle_state_percent: `{"active": 24.38, "title": 71.45, "uncertain": 4.18}`
- lifecycle_transitions: `27`
- active_gameplay_s: `72.4`
- lifecycle_owned_s: `296.99999999999994`
- longest_lifecycle_without_input_s: `0.40000000000000036`
- cpu_suppressed_by_lifecycle: `348`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `2.8`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 540.0, "time_s": 296.0, "to": 0.0}]`
- score_gained_per_active_second: `7.458563535911602`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `348`
- held_input_control_s: `567.0`
- dispatch_rate_hz: `1.1717171717171717`
- dispatched_actions: `348`
- completed_actions: `1474`
- cancelled_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"active": 247.60000000000002, "success": 21.600000000000037, "title": 1.0, "uncertain": 29.39999999999995}`
- lifecycle_state_percent: `{"active": 82.64, "success": 7.21, "title": 0.33, "uncertain": 9.81}`
- lifecycle_transitions: `56`
- active_gameplay_s: `247.60000000000002`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.40000000000000013`
- cpu_suppressed_by_lifecycle: `1159`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.2`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `18`
- score_resets: `[{"from": 1.0, "time_s": 14.4, "to": 0.0}, {"from": 1.0, "time_s": 26.4, "to": 0.0}, {"from": 1.0, "time_s": 41.0, "to": 0.0}, {"from": 1.0, "time_s": 53.0, "to": 0.0}, {"from": 1.0, "time_s": 67.4, "to": 0.0}, {"from": 2.0, "time_s": 84.0, "to": 0.0}, {"from": 1.0, "time_s": 101.6, "to": 0.0}, {"from": 4.0, "time_s": 123.6, "to": 0.0}, {"from": 1.0, "time_s": 137.8, "to": 0.0}, {"from": 4.0, "time_s": 158.8, "to": 0.0}, {"from": 1.0, "time_s": 171.8, "to": 0.0}, {"from": 1.0, "time_s": 186.6, "to": 0.0}, {"from": 1.0, "time_s": 201.4, "to": 0.0}, {"from": 1.0, "time_s": 214.4, "to": 0.0}, {"from": 4.0, "time_s": 233.8, "to": 0.0}, {"from": 4.0, "time_s": 254.8, "to": 0.0}, {"from": 4.0, "time_s": 275.0, "to": 0.0}, {"from": 4.0, "time_s": 295.4, "to": 0.0}]`
- score_gained_per_active_second: `0.01615508885298869`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1178`
- held_input_control_s: `1950.0`
- dispatch_rate_hz: `3.9319092122830437`
- dispatched_actions: `1167`
- completed_actions: `1427`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"active": 296.59999999999997, "uncertain": 3.0}`
- lifecycle_state_percent: `{"active": 99.0, "uncertain": 1.0}`
- lifecycle_transitions: `2`
- active_gameplay_s: `296.59999999999997`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.4000000000000341`
- cpu_suppressed_by_lifecycle: `707`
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
- physical_inputs: `706`
- held_input_control_s: `296.2`
- dispatch_rate_hz: `2.3564753004005343`
- dispatched_actions: `706`
- completed_actions: `726`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"active": 191.60000000000005, "recovery_exhausted": 0.39999999999997726, "title": 107.39999999999998}`
- lifecycle_state_percent: `{"active": 63.99, "recovery_exhausted": 0.13, "title": 35.87}`
- lifecycle_transitions: `137`
- active_gameplay_s: `191.60000000000005`
- lifecycle_owned_s: `299.40000000000003`
- longest_lifecycle_without_input_s: `0.20000000000004547`
- cpu_suppressed_by_lifecycle: `1023`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `66`
- score_resets: `[{"from": 16.0, "time_s": 5.2, "to": 2.0}, {"from": 7.0, "time_s": 9.2, "to": 2.0}, {"from": 9.0, "time_s": 13.2, "to": 1.0}, {"from": 9.0, "time_s": 18.2, "to": 5.0}, {"from": 8.0, "time_s": 22.2, "to": 4.0}, {"from": 8.0, "time_s": 26.2, "to": 3.0}, {"from": 8.0, "time_s": 30.2, "to": 2.0}, {"from": 8.0, "time_s": 34.2, "to": 1.0}, {"from": 8.0, "time_s": 39.2, "to": 5.0}, {"from": 8.0, "time_s": 43.2, "to": 4.0}, {"from": 8.0, "time_s": 47.2, "to": 3.0}, {"from": 8.0, "time_s": 51.2, "to": 2.0}, {"from": 8.0, "time_s": 55.2, "to": 1.0}, {"from": 8.0, "time_s": 60.2, "to": 5.0}, {"from": 22.0, "time_s": 65.2, "to": 1.0}, {"from": 8.0, "time_s": 70.2, "to": 5.0}, {"from": 8.0, "time_s": 74.2, "to": 4.0}, {"from": 8.0, "time_s": 78.2, "to": 3.0}, {"from": 8.0, "time_s": 82.2, "to": 2.0}, {"from": 21.0, "time_s": 88.2, "to": 4.0}, {"from": 8.0, "time_s": 92.2, "to": 3.0}, {"from": 8.0, "time_s": 96.2, "to": 2.0}, {"from": 8.0, "time_s": 100.2, "to": 1.0}, {"from": 21.0, "time_s": 106.2, "to": 3.0}, {"from": 8.0, "time_s": 110.2, "to": 2.0}, {"from": 8.0, "time_s": 114.2, "to": 1.0}, {"from": 8.0, "time_s": 119.2, "to": 5.0}, {"from": 8.0, "time_s": 123.2, "to": 4.0}, {"from": 8.0, "time_s": 127.2, "to": 3.0}, {"from": 8.0, "time_s": 131.2, "to": 2.0}, {"from": 8.0, "time_s": 135.2, "to": 1.0}, {"from": 21.0, "time_s": 141.2, "to": 3.0}, {"from": 8.0, "time_s": 145.2, "to": 2.0}, {"from": 8.0, "time_s": 149.2, "to": 1.0}, {"from": 8.0, "time_s": 154.2, "to": 5.0}, {"from": 8.0, "time_s": 158.2, "to": 4.0}, {"from": 8.0, "time_s": 162.2, "to": 3.0}, {"from": 8.0, "time_s": 166.2, "to": 2.0}, {"from": 8.0, "time_s": 170.2, "to": 1.0}, {"from": 22.0, "time_s": 176.2, "to": 2.0}, {"from": 8.0, "time_s": 180.2, "to": 1.0}, {"from": 21.0, "time_s": 186.2, "to": 3.0}, {"from": 8.0, "time_s": 190.2, "to": 2.0}, {"from": 21.0, "time_s": 196.2, "to": 4.0}, {"from": 8.0, "time_s": 200.2, "to": 3.0}, {"from": 8.0, "time_s": 204.2, "to": 2.0}, {"from": 8.0, "time_s": 209.2, "to": 5.0}, {"from": 7.0, "time_s": 213.2, "to": 5.0}, {"from": 8.0, "time_s": 217.2, "to": 3.0}, {"from": 7.0, "time_s": 221.2, "to": 2.0}, {"from": 24.0, "time_s": 227.2, "to": 4.0}, {"from": 7.0, "time_s": 231.2, "to": 4.0}, {"from": 22.0, "time_s": 237.2, "to": 5.0}, {"from": 8.0, "time_s": 241.2, "to": 4.0}, {"from": 8.0, "time_s": 245.2, "to": 3.0}, {"from": 8.0, "time_s": 249.2, "to": 1.0}, {"from": 8.0, "time_s": 254.2, "to": 5.0}, {"from": 22.0, "time_s": 259.2, "to": 1.0}, {"from": 8.0, "time_s": 264.2, "to": 5.0}, {"from": 8.0, "time_s": 268.2, "to": 4.0}, {"from": 8.0, "time_s": 272.2, "to": 3.0}, {"from": 8.0, "time_s": 276.2, "to": 2.0}, {"from": 8.0, "time_s": 280.2, "to": 1.0}, {"from": 21.0, "time_s": 286.2, "to": 3.0}, {"from": 24.0, "time_s": 292.2, "to": 5.0}, {"from": 7.0, "time_s": 296.2, "to": 5.0}]`
- score_gained_per_active_second: `0.1252609603340292`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1043`
- held_input_control_s: `1771.2`
- dispatch_rate_hz: `3.4836339345357383`
- dispatched_actions: `1025`
- completed_actions: `1470`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.06903570015508921**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5852, "mean": 0.109223, "p95": 0.131}, "adapter_observation_materialization_latency_s": {"count": 5852, "mean": 0.008451, "p95": 0.01454}, "browser_capture_latency_s": {"count": 5852, "mean": 0.028563, "p95": 0.050319}, "browser_frame_age_s": {"count": 5852, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 5852, "mean": 0.057499, "p95": 0.1109}, "lumine_image_preparation_latency_s": {"count": 636, "mean": 0.003875, "p95": 0.011234}, "observation_to_action_latency_s": {"count": 5852, "mean": 0.111428, "p95": 0.1714}, "official_observation_delivery_latency_s": {"count": 5852, "mean": 0.05393, "p95": 0.072}, "screenshot_capture_latency_s": {"count": 5852, "mean": 0.05393, "p95": 0.072}, "screenshot_persistence_latency_s": {"count": 5833, "mean": 0.001113, "p95": 0.001962}}` |
| effective_actions | `5097` |
| effective_actions_per_s | `4.2475` |
| model_calls | `635` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `30` |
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
| V10.2.100-lumine2-cpu-frontier-arbitration | 300.0 | 300.0 | controlled_comparison | True | 0.0755817639422393 | -0.006546063787150086 |
| V10.2 | 300.0 | 300.0 | historical_context | False | 0.7510210156138853 | -0.6819853154587961 |

## Capability Health Summary

Catalogue v1; 4 episodes and 148853 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 5852 | 0 | **PASS** | Produced 5852 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 5819 | 3251 | 3985 | 0 | **PASS** | Produced 3985 successful outputs across 3251 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 5852 | 11692 | 9274 | 0 | **PASS** | Produced 9274 successful outputs across 11692 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 5852 | 812 | 579 | 0 | **PASS** | Produced 579 successful outputs across 812 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 5840 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 11692 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 5840 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 5840 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 5840 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 5840 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 1176 | 1176 | 1176 | 0 | **PASS** | Produced 1176 successful outputs across 1176 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 7085 | 1311 | 841 | 0 | **PASS** | Produced 841 successful outputs across 1311 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 5852 | 3810 | 3561 | 0 | **PASS** | Produced 3561 successful outputs across 3810 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 5852 | 3810 | 2342 | 0 | **PASS** | Produced 2342 successful outputs across 3810 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 3810 | 3810 | 0 | 0 | **FAIL** | Activated 3810 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 5852 | 3810 | 3508 | 0 | **PASS** | Produced 3508 successful outputs across 3810 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 841 | 437 | 415 | 22 | **PASS** | Produced 415 successful outputs across 437 activations; 22 runtime errors were recorded. Evidence: lumine_cpu.navigation_arbitration, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 5852 | 3810 | 3810 | 0 | **PASS** | Produced 3810 successful outputs across 3810 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 9662 | 2366 | 2366 | 0 | **PASS** | Produced 2366 successful outputs across 2366 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 9662 | 1577 | 1577 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 5840 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 1269 | 1269 | 633 | 0 | **PASS** | Produced 633 successful outputs across 1269 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 4 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 11 | 11 | 24 | 0 | **PASS** | Produced 24 successful outputs across 11 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 5840 | 5840 | 5840 | 0 | **PASS** | Produced 5840 successful outputs across 5840 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 7109 | 85724 | 11701 | 0 | **PASS** | Produced 11701 successful outputs across 85724 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 5507 | 5507 | 0 | 0 | **FAIL** | Activated 5507 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1478 | 0 | **PASS** | Produced 1478 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1472 | 348 | 350 | 0 | **PASS** | Produced 350 successful outputs across 348 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1478 | 2950 | 1867 | 0 | **PASS** | Produced 1867 successful outputs across 2950 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1478 | 264 | 234 | 0 | **PASS** | Produced 234 successful outputs across 264 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1472 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2950 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1472 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1472 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1472 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1472 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 297 | 297 | 297 | 0 | **PASS** | Produced 297 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 695 | 121 | 45 | 0 | **PASS** | Produced 45 successful outputs across 121 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1478 | 347 | 346 | 0 | **PASS** | Produced 346 successful outputs across 347 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1478 | 347 | 346 | 0 | **PASS** | Produced 346 successful outputs across 347 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 347 | 347 | 0 | 0 | **FAIL** | Activated 347 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1478 | 347 | 237 | 0 | **PASS** | Produced 237 successful outputs across 347 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 45 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 45 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1478 | 347 | 347 | 0 | **PASS** | Produced 347 successful outputs across 347 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 1825 | 346 | 346 | 0 | **PASS** | Produced 346 successful outputs across 346 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 1825 | 83 | 83 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1472 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 59 | 59 | 29 | 0 | **PASS** | Produced 29 successful outputs across 59 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1472 | 1472 | 1472 | 0 | **PASS** | Produced 1472 successful outputs across 1472 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1531 | 12251 | 1047 | 0 | **PASS** | Produced 1047 successful outputs across 12251 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1440 | 1440 | 0 | 0 | **FAIL** | Activated 1440 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1437 | 0 | **PASS** | Produced 1437 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1419 | 1158 | 1158 | 0 | **PASS** | Produced 1158 successful outputs across 1158 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1437 | 2874 | 2635 | 0 | **PASS** | Produced 2635 successful outputs across 2874 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1437 | 100 | 36 | 0 | **PASS** | Produced 36 successful outputs across 100 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1437 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2874 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1437 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1437 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1437 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1437 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 289 | 289 | 289 | 0 | **PASS** | Produced 289 successful outputs across 289 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 2336 | 652 | 437 | 0 | **PASS** | Produced 437 successful outputs across 652 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1437 | 1158 | 1104 | 0 | **PASS** | Produced 1104 successful outputs across 1158 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1437 | 1158 | 1120 | 0 | **PASS** | Produced 1120 successful outputs across 1158 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1158 | 1158 | 0 | 0 | **FAIL** | Activated 1158 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1437 | 1158 | 1117 | 0 | **PASS** | Produced 1117 successful outputs across 1158 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 437 | 437 | 415 | 22 | **PASS** | Produced 415 successful outputs across 437 activations; 22 runtime errors were recorded. Evidence: lumine_cpu.navigation_arbitration, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1437 | 1158 | 1158 | 0 | **PASS** | Produced 1158 successful outputs across 1158 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2595 | 1120 | 1120 | 0 | **PASS** | Produced 1120 successful outputs across 1120 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2595 | 1146 | 1146 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1437 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 389 | 389 | 194 | 0 | **PASS** | Produced 194 successful outputs across 389 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 9 | 9 | 20 | 0 | **PASS** | Produced 20 successful outputs across 9 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1437 | 1437 | 1437 | 0 | **PASS** | Produced 1437 successful outputs across 1437 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1826 | 8546 | 3519 | 0 | **PASS** | Produced 3519 successful outputs across 8546 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1148 | 1148 | 0 | 0 | **FAIL** | Activated 1148 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1438 | 0 | **PASS** | Produced 1438 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1433 | 706 | 1412 | 0 | **PASS** | Produced 1412 successful outputs across 706 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1438 | 2871 | 2198 | 0 | **PASS** | Produced 2198 successful outputs across 2871 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1438 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1433 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2871 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1433 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1433 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1433 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1433 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 289 | 289 | 289 | 0 | **PASS** | Produced 289 successful outputs across 289 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 2120 | 66 | 4 | 0 | **PASS** | Produced 4 successful outputs across 66 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1438 | 1414 | 1412 | 0 | **PASS** | Produced 1412 successful outputs across 1414 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1438 | 1414 | 52 | 0 | **PASS** | Produced 52 successful outputs across 1414 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1414 | 1414 | 0 | 0 | **FAIL** | Activated 1414 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1438 | 1414 | 1412 | 0 | **PASS** | Produced 1412 successful outputs across 1414 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 4 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 4 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1438 | 1414 | 1414 | 0 | **PASS** | Produced 1414 successful outputs across 1414 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2852 | 76 | 76 | 0 | **PASS** | Produced 76 successful outputs across 76 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2852 | 348 | 348 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1433 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 135 | 135 | 67 | 0 | **PASS** | Produced 67 successful outputs across 135 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1433 | 1433 | 1433 | 0 | **PASS** | Produced 1433 successful outputs across 1433 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1568 | 48280 | 4254 | 0 | **PASS** | Produced 4254 successful outputs across 48280 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1423 | 1423 | 0 | 0 | **FAIL** | Activated 1423 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 0 | **PASS** | Produced 1499 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1495 | 1039 | 1065 | 0 | **PASS** | Produced 1065 successful outputs across 1039 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1499 | 2997 | 2574 | 0 | **PASS** | Produced 2574 successful outputs across 2997 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1499 | 446 | 309 | 0 | **PASS** | Produced 309 successful outputs across 446 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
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
| Grounded player identity and fresh position | Yes | 1934 | 472 | 355 | 0 | **PASS** | Produced 355 successful outputs across 472 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1499 | 891 | 699 | 0 | **PASS** | Produced 699 successful outputs across 891 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1499 | 891 | 824 | 0 | **PASS** | Produced 824 successful outputs across 891 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 891 | 891 | 0 | 0 | **FAIL** | Activated 891 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1499 | 891 | 742 | 0 | **PASS** | Produced 742 successful outputs across 891 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 355 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 355 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1499 | 891 | 891 | 0 | **PASS** | Produced 891 successful outputs across 891 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2390 | 824 | 824 | 0 | **PASS** | Produced 824 successful outputs across 824 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2390 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 686 | 686 | 343 | 0 | **PASS** | Produced 343 successful outputs across 686 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 2 | 2 | 4 | 0 | **PASS** | Produced 4 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1498 | 1498 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 2184 | 16647 | 2881 | 0 | **PASS** | Produced 2881 successful outputs across 16647 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1496 | 1496 | 0 | 0 | **FAIL** | Activated 1496 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
