# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.100-lumine2-cpu-frontier-arbitration` / `v10-2-100-standard-4game-seed67`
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
| asteroid_capitalist | complete | 710 | 0.1232638888888889 | 300.0 | 111 | 0 | 58 |
| blarglike | complete | 1 | 0.0 | 300.0 | 258 | 0 | 12 |
| cavebots | complete | 89 | 0.14833333333333334 | 300.0 | 154 | 0 | 0 |
| off_line | complete | 24 | 0.030729833546734954 | 300.0 | 349 | 0 | 0 |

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
- lifecycle_state_seconds: `{"active": 238.6, "title": 54.59999999999999, "uncertain": 6.0}`
- lifecycle_state_percent: `{"active": 79.75, "title": 18.25, "uncertain": 2.01}`
- lifecycle_transitions: `17`
- active_gameplay_s: `238.6`
- lifecycle_owned_s: `299.19999999999993`
- longest_lifecycle_without_input_s: `0.4000000000000341`
- cpu_suppressed_by_lifecycle: `807`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `2.8`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `3`
- score_resets: `[{"from": 710.0, "time_s": 80.4, "to": 0.0}, {"from": 510.0, "time_s": 184.2, "to": 0.0}, {"from": 500.0, "time_s": 248.0, "to": 0.0}]`
- score_gained_per_active_second: `2.97569153394803`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `807`
- held_input_control_s: `391.59999999999997`
- dispatch_rate_hz: `2.697192513368984`
- dispatched_actions: `807`
- completed_actions: `1293`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"active": 244.0, "failure": 22.800000000000058, "title": 1.0, "uncertain": 31.799999999999947}`
- lifecycle_state_percent: `{"active": 81.44, "failure": 7.61, "title": 0.33, "uncertain": 10.61}`
- lifecycle_transitions: `59`
- active_gameplay_s: `244.0`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.4000000000000057`
- cpu_suppressed_by_lifecycle: `1156`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.2`
- death_count: `19`
- restart_latency_mean_s: `2.373684210526315`
- restart_count: `114`
- score_reset_count: `19`
- score_resets: `[{"from": 1.0, "time_s": 14.4, "to": 0.0}, {"from": 1.0, "time_s": 33.2, "to": 0.0}, {"from": 1.0, "time_s": 52.2, "to": 0.0}, {"from": 1.0, "time_s": 64.2, "to": 0.0}, {"from": 1.0, "time_s": 79.2, "to": 0.0}, {"from": 1.0, "time_s": 91.4, "to": 0.0}, {"from": 1.0, "time_s": 103.6, "to": 0.0}, {"from": 1.0, "time_s": 122.6, "to": 0.0}, {"from": 1.0, "time_s": 134.8, "to": 0.0}, {"from": 1.0, "time_s": 147.8, "to": 0.0}, {"from": 1.0, "time_s": 162.2, "to": 0.0}, {"from": 1.0, "time_s": 174.4, "to": 0.0}, {"from": 1.0, "time_s": 192.0, "to": 0.0}, {"from": 1.0, "time_s": 211.0, "to": 0.0}, {"from": 1.0, "time_s": 225.2, "to": 0.0}, {"from": 1.0, "time_s": 237.6, "to": 0.0}, {"from": 1.0, "time_s": 256.6, "to": 0.0}, {"from": 1.0, "time_s": 269.0, "to": 0.0}, {"from": 1.0, "time_s": 288.6, "to": 0.0}]`
- score_gained_per_active_second: `0.004098360655737705`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1182`
- held_input_control_s: `1918.8`
- dispatch_rate_hz: `3.945260347129506`
- dispatched_actions: `1168`
- completed_actions: `1437`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"active": 296.40000000000003, "uncertain": 3.1999999999999997}`
- lifecycle_state_percent: `{"active": 98.93, "uncertain": 1.07}`
- lifecycle_transitions: `2`
- active_gameplay_s: `296.40000000000003`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.4000000000000341`
- cpu_suppressed_by_lifecycle: `713`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `3.4`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `0.3002699055330634`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `713`
- held_input_control_s: `296.0`
- dispatch_rate_hz: `2.3798397863818423`
- dispatched_actions: `713`
- completed_actions: `727`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"active": 195.59999999999985, "recovery_exhausted": 0.19999999999998863, "title": 103.60000000000018}`
- lifecycle_state_percent: `{"active": 65.33, "recovery_exhausted": 0.07, "title": 34.6}`
- lifecycle_transitions: `137`
- active_gameplay_s: `195.59999999999985`
- lifecycle_owned_s: `299.40000000000003`
- longest_lifecycle_without_input_s: `0.20000000000004547`
- cpu_suppressed_by_lifecycle: `1030`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `67`
- score_resets: `[{"from": 16.0, "time_s": 5.2, "to": 2.0}, {"from": 7.0, "time_s": 9.2, "to": 2.0}, {"from": 9.0, "time_s": 13.2, "to": 1.0}, {"from": 9.0, "time_s": 18.2, "to": 5.0}, {"from": 8.0, "time_s": 22.2, "to": 4.0}, {"from": 9.0, "time_s": 26.2, "to": 3.0}, {"from": 9.0, "time_s": 30.2, "to": 2.0}, {"from": 22.0, "time_s": 36.2, "to": 4.0}, {"from": 22.0, "time_s": 41.2, "to": 1.0}, {"from": 8.0, "time_s": 46.2, "to": 5.0}, {"from": 8.0, "time_s": 50.2, "to": 4.0}, {"from": 8.0, "time_s": 54.2, "to": 3.0}, {"from": 8.0, "time_s": 58.2, "to": 2.0}, {"from": 8.0, "time_s": 62.2, "to": 1.0}, {"from": 8.0, "time_s": 67.2, "to": 4.0}, {"from": 7.0, "time_s": 71.2, "to": 4.0}, {"from": 8.0, "time_s": 75.2, "to": 3.0}, {"from": 8.0, "time_s": 79.2, "to": 2.0}, {"from": 8.0, "time_s": 83.2, "to": 1.0}, {"from": 8.0, "time_s": 88.2, "to": 5.0}, {"from": 8.0, "time_s": 92.2, "to": 4.0}, {"from": 8.0, "time_s": 96.2, "to": 3.0}, {"from": 8.0, "time_s": 100.2, "to": 2.0}, {"from": 8.0, "time_s": 104.2, "to": 1.0}, {"from": 8.0, "time_s": 109.2, "to": 5.0}, {"from": 8.0, "time_s": 113.2, "to": 4.0}, {"from": 8.0, "time_s": 117.2, "to": 3.0}, {"from": 8.0, "time_s": 121.2, "to": 2.0}, {"from": 8.0, "time_s": 125.2, "to": 1.0}, {"from": 22.0, "time_s": 131.2, "to": 2.0}, {"from": 8.0, "time_s": 135.2, "to": 1.0}, {"from": 21.0, "time_s": 141.2, "to": 3.0}, {"from": 8.0, "time_s": 145.2, "to": 2.0}, {"from": 8.0, "time_s": 149.2, "to": 1.0}, {"from": 8.0, "time_s": 154.2, "to": 5.0}, {"from": 8.0, "time_s": 158.2, "to": 4.0}, {"from": 8.0, "time_s": 162.2, "to": 3.0}, {"from": 21.0, "time_s": 168.2, "to": 5.0}, {"from": 8.0, "time_s": 172.2, "to": 3.0}, {"from": 7.0, "time_s": 176.2, "to": 3.0}, {"from": 8.0, "time_s": 180.2, "to": 1.0}, {"from": 8.0, "time_s": 185.2, "to": 5.0}, {"from": 8.0, "time_s": 189.2, "to": 4.0}, {"from": 8.0, "time_s": 193.2, "to": 3.0}, {"from": 8.0, "time_s": 197.2, "to": 2.0}, {"from": 8.0, "time_s": 202.2, "to": 5.0}, {"from": 7.0, "time_s": 206.2, "to": 5.0}, {"from": 8.0, "time_s": 210.2, "to": 4.0}, {"from": 8.0, "time_s": 214.2, "to": 3.0}, {"from": 8.0, "time_s": 218.2, "to": 2.0}, {"from": 22.0, "time_s": 224.2, "to": 3.0}, {"from": 8.0, "time_s": 228.2, "to": 2.0}, {"from": 8.0, "time_s": 232.2, "to": 1.0}, {"from": 8.0, "time_s": 237.2, "to": 5.0}, {"from": 8.0, "time_s": 241.2, "to": 4.0}, {"from": 8.0, "time_s": 245.2, "to": 3.0}, {"from": 8.0, "time_s": 249.2, "to": 1.0}, {"from": 8.0, "time_s": 254.2, "to": 5.0}, {"from": 8.0, "time_s": 258.2, "to": 4.0}, {"from": 8.0, "time_s": 262.2, "to": 3.0}, {"from": 8.0, "time_s": 266.2, "to": 2.0}, {"from": 8.0, "time_s": 270.2, "to": 1.0}, {"from": 24.0, "time_s": 276.2, "to": 4.0}, {"from": 22.0, "time_s": 282.2, "to": 4.0}, {"from": 7.0, "time_s": 286.2, "to": 4.0}, {"from": 22.0, "time_s": 292.2, "to": 4.0}, {"from": 7.0, "time_s": 296.2, "to": 4.0}]`
- score_gained_per_active_second: `0.12269938650306758`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1045`
- held_input_control_s: `1479.4`
- dispatch_rate_hz: `3.4903139612558447`
- dispatched_actions: `1029`
- completed_actions: `1458`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.0755817639422393**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5686, "mean": 0.106263, "p95": 0.1348}, "adapter_observation_materialization_latency_s": {"count": 5686, "mean": 0.00851, "p95": 0.014697}, "browser_capture_latency_s": {"count": 5686, "mean": 0.028797, "p95": 0.051311}, "browser_frame_age_s": {"count": 5686, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 5686, "mean": 0.0666, "p95": 0.1333}, "lumine_image_preparation_latency_s": {"count": 873, "mean": 0.004788, "p95": 0.011944}, "observation_to_action_latency_s": {"count": 5686, "mean": 0.120973, "p95": 0.1997}, "official_observation_delivery_latency_s": {"count": 5686, "mean": 0.054373, "p95": 0.0721}, "screenshot_capture_latency_s": {"count": 5686, "mean": 0.054373, "p95": 0.0721}, "screenshot_persistence_latency_s": {"count": 5524, "mean": 0.001274, "p95": 0.002262}}` |
| effective_actions | `4915` |
| effective_actions_per_s | `4.095833` |
| model_calls | `872` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `70` |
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
| V10.2.97-lumine2-cpu-busy-reset-recovery | 300.0 | 300.0 | controlled_comparison | True | 0.0755817639422393 | 0.0 |
| V10.2 | 300.0 | 300.0 | historical_context | False | 0.7510210156138853 | -0.6754392516716461 |

## Capability Health Summary

Catalogue v1; 4 episodes and 172117 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 5686 | 141 | **PASS** | Produced 5686 successful outputs across 4 activations; 141 runtime errors were recorded. Evidence: episode.started, lifecycle.source_recognition, lifecycle.transition, lumine.inference_attempt, observation.available. |
| CPU exploration and action execution | Yes | 5525 | 3720 | 4472 | 141 | **PASS** | Produced 4472 successful outputs across 3720 activations; 141 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, lifecycle.source_recognition, lifecycle.transition. |
| Visual capture and processing | Yes | 5686 | 11370 | 9578 | 141 | **PASS** | Produced 9578 successful outputs across 11370 activations; 141 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.source_recognition, lifecycle.transition, lumine.inference_attempt, observation.available. |
| Lifecycle recognition and recovery | Yes | 5686 | 650 | 434 | 141 | **PASS** | Produced 434 successful outputs across 650 activations; 141 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, lumine.inference_attempt, observation.available. |
| Strategic LLM scheduling and guidance | No | 5552 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 11238 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 5552 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 5552 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 5552 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 5552 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 1143 | 1143 | 1143 | 0 | **PASS** | Produced 1143 successful outputs across 1143 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 8225 | 1263 | 624 | 0 | **PASS** | Produced 624 successful outputs across 1263 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 5686 | 4478 | 4216 | 0 | **PASS** | Produced 4216 successful outputs across 4478 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 5686 | 4478 | 2946 | 0 | **PASS** | Produced 2946 successful outputs across 4478 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 4478 | 4478 | 0 | 0 | **FAIL** | Activated 4478 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 5686 | 4478 | 3423 | 0 | **PASS** | Produced 3423 successful outputs across 4478 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 624 | 378 | 13 | 365 | **PASS** | Produced 13 successful outputs across 378 activations; 365 runtime errors were recorded. Evidence: lumine_cpu.navigation_arbitration, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 5686 | 4478 | 4478 | 0 | **PASS** | Produced 4478 successful outputs across 4478 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 10164 | 2981 | 2981 | 0 | **PASS** | Produced 2981 successful outputs across 2981 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 10164 | 1661 | 1661 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 5552 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 1744 | 1744 | 822 | 84 | **PASS** | Produced 822 successful outputs across 1744 activations; 84 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 4 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 13 | 13 | 27 | 0 | **PASS** | Produced 27 successful outputs across 13 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 5684 | 5684 | 5684 | 0 | **PASS** | Produced 5684 successful outputs across 5684 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 7428 | 108689 | 13760 | 0 | **PASS** | Produced 13760 successful outputs across 108689 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 5341 | 5341 | 0 | 0 | **FAIL** | Activated 5341 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1294 | 84 | **PASS** | Produced 1294 successful outputs across 1 activations; 84 runtime errors were recorded. Evidence: episode.started, lumine.inference_attempt, observation.available. |
| CPU exploration and action execution | Yes | 1161 | 807 | 807 | 84 | **PASS** | Produced 807 successful outputs across 807 activations; 84 runtime errors were recorded. Evidence: agent.decision, input.dispatched, lumine.inference_attempt. |
| Visual capture and processing | Yes | 1294 | 2587 | 2134 | 84 | **PASS** | Produced 2134 successful outputs across 2587 activations; 84 runtime errors were recorded. Evidence: cpu.visual_assessment, lumine.inference_attempt, observation.available. |
| Lifecycle recognition and recovery | Yes | 1294 | 107 | 89 | 84 | **PASS** | Produced 89 successful outputs across 107 activations; 84 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, lumine.inference_attempt, observation.available. |
| Strategic LLM scheduling and guidance | No | 1161 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2455 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1161 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1161 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1161 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1161 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 260 | 260 | 260 | 0 | **PASS** | Produced 260 successful outputs across 260 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 1794 | 35 | 0 | 0 | **FAIL** | Activated 35 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1294 | 987 | 983 | 0 | **PASS** | Produced 983 successful outputs across 987 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1294 | 987 | 983 | 0 | **PASS** | Produced 983 successful outputs across 987 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 987 | 987 | 0 | 0 | **FAIL** | Activated 987 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1294 | 987 | 142 | 0 | **PASS** | Produced 142 successful outputs across 987 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1294 | 987 | 987 | 0 | **PASS** | Produced 987 successful outputs across 987 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2281 | 983 | 983 | 0 | **PASS** | Produced 983 successful outputs across 983 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2281 | 178 | 178 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1161 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 223 | 223 | 62 | 84 | **PASS** | Produced 62 successful outputs across 223 activations; 84 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1293 | 1293 | 1293 | 0 | **PASS** | Produced 1293 successful outputs across 1293 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1516 | 34797 | 3022 | 0 | **PASS** | Produced 3022 successful outputs across 34797 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1236 | 1236 | 0 | 0 | **FAIL** | Activated 1236 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1452 | 57 | **PASS** | Produced 1452 successful outputs across 1 activations; 57 runtime errors were recorded. Evidence: episode.started, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| CPU exploration and action execution | Yes | 1425 | 1155 | 1155 | 57 | **PASS** | Produced 1155 successful outputs across 1155 activations; 57 runtime errors were recorded. Evidence: agent.decision, input.dispatched, lifecycle.source_recognition, lifecycle.transition. |
| Visual capture and processing | Yes | 1452 | 2904 | 2653 | 57 | **PASS** | Produced 2653 successful outputs across 2904 activations; 57 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Lifecycle recognition and recovery | Yes | 1452 | 97 | 38 | 57 | **PASS** | Produced 38 successful outputs across 97 activations; 57 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1452 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2904 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1452 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1452 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1452 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1452 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 292 | 292 | 292 | 0 | **PASS** | Produced 292 successful outputs across 292 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 2337 | 662 | 378 | 0 | **PASS** | Produced 378 successful outputs across 662 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1452 | 1155 | 1095 | 0 | **PASS** | Produced 1095 successful outputs across 1155 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1452 | 1155 | 1068 | 0 | **PASS** | Produced 1068 successful outputs across 1155 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1155 | 1155 | 0 | 0 | **FAIL** | Activated 1155 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1452 | 1155 | 1101 | 0 | **PASS** | Produced 1101 successful outputs across 1155 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 378 | 378 | 13 | 365 | **PASS** | Produced 13 successful outputs across 378 activations; 365 runtime errors were recorded. Evidence: lumine_cpu.navigation_arbitration, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1452 | 1155 | 1155 | 0 | **PASS** | Produced 1155 successful outputs across 1155 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2607 | 1080 | 1080 | 0 | **PASS** | Produced 1080 successful outputs across 1080 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2607 | 1144 | 1144 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1452 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 516 | 516 | 258 | 0 | **PASS** | Produced 258 successful outputs across 516 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 13 | 13 | 27 | 0 | **PASS** | Produced 27 successful outputs across 13 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1452 | 1452 | 1452 | 0 | **PASS** | Produced 1452 successful outputs across 1452 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1968 | 8132 | 3501 | 0 | **PASS** | Produced 3501 successful outputs across 8132 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1178 | 1178 | 0 | 0 | **FAIL** | Activated 1178 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1441 | 0 | **PASS** | Produced 1441 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1441 | 713 | 1425 | 0 | **PASS** | Produced 1425 successful outputs across 713 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1441 | 2882 | 2213 | 0 | **PASS** | Produced 2213 successful outputs across 2882 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1441 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1441 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2882 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1441 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1441 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1441 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1441 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 290 | 290 | 290 | 0 | **PASS** | Produced 290 successful outputs across 290 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 2138 | 72 | 0 | 0 | **FAIL** | Activated 72 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1441 | 1425 | 1423 | 0 | **PASS** | Produced 1423 successful outputs across 1425 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1441 | 1425 | 52 | 0 | **PASS** | Produced 52 successful outputs across 1425 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1425 | 1425 | 0 | 0 | **FAIL** | Activated 1425 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1441 | 1425 | 1423 | 0 | **PASS** | Produced 1423 successful outputs across 1425 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1441 | 1425 | 1425 | 0 | **PASS** | Produced 1425 successful outputs across 1425 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2866 | 75 | 75 | 0 | **PASS** | Produced 75 successful outputs across 75 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2866 | 339 | 339 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1441 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 307 | 307 | 153 | 0 | **PASS** | Produced 153 successful outputs across 307 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1441 | 1441 | 1441 | 0 | **PASS** | Produced 1441 successful outputs across 1441 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1748 | 48638 | 4278 | 0 | **PASS** | Produced 4278 successful outputs across 48638 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1431 | 1431 | 0 | 0 | **FAIL** | Activated 1431 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 0 | **PASS** | Produced 1499 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1498 | 1045 | 1085 | 0 | **PASS** | Produced 1085 successful outputs across 1045 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1499 | 2997 | 2578 | 0 | **PASS** | Produced 2578 successful outputs across 2997 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1499 | 444 | 307 | 0 | **PASS** | Produced 307 successful outputs across 444 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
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
| Grounded player identity and fresh position | Yes | 1956 | 494 | 246 | 0 | **PASS** | Produced 246 successful outputs across 494 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1499 | 911 | 715 | 0 | **PASS** | Produced 715 successful outputs across 911 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1499 | 911 | 843 | 0 | **PASS** | Produced 843 successful outputs across 911 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 911 | 911 | 0 | 0 | **FAIL** | Activated 911 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1499 | 911 | 757 | 0 | **PASS** | Produced 757 successful outputs across 911 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 246 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 246 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1499 | 911 | 911 | 0 | **PASS** | Produced 911 successful outputs across 911 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2410 | 843 | 843 | 0 | **PASS** | Produced 843 successful outputs across 843 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2410 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 698 | 698 | 349 | 0 | **PASS** | Produced 349 successful outputs across 698 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1498 | 1498 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 2196 | 17122 | 2959 | 0 | **PASS** | Produced 2959 successful outputs across 17122 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1496 | 1496 | 0 | 0 | **FAIL** | Activated 1496 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
