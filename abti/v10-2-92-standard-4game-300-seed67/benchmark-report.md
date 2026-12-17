# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.92-lumine2-cpu-preserved-action-coverage` / `v10-2-92-standard-4game-300-seed67`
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
| asteroid_capitalist | complete | 680 | 0.11805555555555555 | 300.0 | 78 | 0 | 3 |
| blarglike | complete | 1 | 0.0 | 300.0 | 23 | 0 | 0 |
| cavebots | complete | 89 | 0.14833333333333334 | 300.0 | 148 | 0 | 0 |
| off_line | complete | 30 | 0.03841229193341869 | 300.0 | 353 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.07620029520557689 | 0.07620029520557689 | 0.07620029520557689 | 0.07620029520557689 | None |
| asteroid_capitalist | raw_score | 1 | 680.0 | 680.0 | 680.0 | 680.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.11805555555555555 | 0.11805555555555555 | 0.11805555555555555 | 0.11805555555555555 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 89.0 | 89.0 | 89.0 | 89.0 | None |
| cavebots | normalized_score | 1 | 0.14833333333333334 | 0.14833333333333334 | 0.14833333333333334 | 0.14833333333333334 | None |
| off_line | raw_score | 1 | 30.0 | 30.0 | 30.0 | 30.0 | None |
| off_line | normalized_score | 1 | 0.03841229193341869 | 0.03841229193341869 | 0.03841229193341869 | 0.03841229193341869 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"active": 132.4, "title": 155.2, "uncertain": 12.0}`
- lifecycle_state_percent: `{"active": 44.19, "title": 51.8, "uncertain": 4.01}`
- lifecycle_transitions: `26`
- active_gameplay_s: `132.4`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.40000000000000036`
- cpu_suppressed_by_lifecycle: `650`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `2.8`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 680.0, "time_s": 80.4, "to": 0.0}]`
- score_gained_per_active_second: `5.135951661631419`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `650`
- held_input_control_s: `464.20000000000005`
- dispatch_rate_hz: `2.1695594125500666`
- dispatched_actions: `650`
- completed_actions: `1487`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"active": 14.399999999999999, "success": 284.2, "title": 1.0}`
- lifecycle_state_percent: `{"active": 4.81, "success": 94.86, "title": 0.33}`
- lifecycle_transitions: `3`
- active_gameplay_s: `14.399999999999999`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.40000000000000013`
- cpu_suppressed_by_lifecycle: `59`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.2`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `0.06944444444444445`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `72`
- held_input_control_s: `1484.2`
- dispatch_rate_hz: `0.2403204272363151`
- dispatched_actions: `65`
- completed_actions: `1490`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"active": 296.40000000000003, "uncertain": 3.1999999999999997}`
- lifecycle_state_percent: `{"active": 98.93, "uncertain": 1.07}`
- lifecycle_transitions: `2`
- active_gameplay_s: `296.40000000000003`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.4000000000000057`
- cpu_suppressed_by_lifecycle: `717`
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
- physical_inputs: `717`
- held_input_control_s: `296.0`
- dispatch_rate_hz: `2.393190921228304`
- dispatched_actions: `717`
- completed_actions: `731`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"active": 194.80000000000004, "title": 104.59999999999995}`
- lifecycle_state_percent: `{"active": 65.06, "title": 34.94}`
- lifecycle_transitions: `132`
- active_gameplay_s: `194.80000000000004`
- lifecycle_owned_s: `299.40000000000003`
- longest_lifecycle_without_input_s: `0.20000000000004547`
- cpu_suppressed_by_lifecycle: `849`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `65`
- score_resets: `[{"from": 16.0, "time_s": 5.2, "to": 1.0}, {"from": 8.0, "time_s": 9.2, "to": 1.0}, {"from": 9.0, "time_s": 14.2, "to": 5.0}, {"from": 30.0, "time_s": 21.2, "to": 3.0}, {"from": 9.0, "time_s": 25.2, "to": 2.0}, {"from": 9.0, "time_s": 29.2, "to": 1.0}, {"from": 9.0, "time_s": 34.2, "to": 5.0}, {"from": 9.0, "time_s": 38.2, "to": 4.0}, {"from": 9.0, "time_s": 42.2, "to": 3.0}, {"from": 9.0, "time_s": 46.2, "to": 2.0}, {"from": 9.0, "time_s": 50.2, "to": 1.0}, {"from": 9.0, "time_s": 55.2, "to": 5.0}, {"from": 24.0, "time_s": 60.2, "to": 1.0}, {"from": 9.0, "time_s": 65.2, "to": 5.0}, {"from": 9.0, "time_s": 69.2, "to": 4.0}, {"from": 9.0, "time_s": 73.2, "to": 3.0}, {"from": 9.0, "time_s": 77.2, "to": 2.0}, {"from": 9.0, "time_s": 81.2, "to": 1.0}, {"from": 9.0, "time_s": 86.2, "to": 5.0}, {"from": 9.0, "time_s": 90.2, "to": 4.0}, {"from": 9.0, "time_s": 94.2, "to": 3.0}, {"from": 9.0, "time_s": 98.2, "to": 2.0}, {"from": 9.0, "time_s": 102.2, "to": 1.0}, {"from": 9.0, "time_s": 107.2, "to": 5.0}, {"from": 9.0, "time_s": 111.2, "to": 4.0}, {"from": 9.0, "time_s": 115.2, "to": 3.0}, {"from": 9.0, "time_s": 119.2, "to": 2.0}, {"from": 9.0, "time_s": 123.2, "to": 1.0}, {"from": 9.0, "time_s": 128.2, "to": 5.0}, {"from": 9.0, "time_s": 132.2, "to": 4.0}, {"from": 9.0, "time_s": 136.2, "to": 3.0}, {"from": 9.0, "time_s": 140.2, "to": 2.0}, {"from": 9.0, "time_s": 144.2, "to": 1.0}, {"from": 9.0, "time_s": 149.2, "to": 5.0}, {"from": 9.0, "time_s": 153.2, "to": 4.0}, {"from": 9.0, "time_s": 157.2, "to": 3.0}, {"from": 9.0, "time_s": 161.2, "to": 2.0}, {"from": 9.0, "time_s": 165.2, "to": 1.0}, {"from": 24.0, "time_s": 171.2, "to": 2.0}, {"from": 9.0, "time_s": 175.2, "to": 1.0}, {"from": 22.0, "time_s": 181.2, "to": 3.0}, {"from": 9.0, "time_s": 185.2, "to": 2.0}, {"from": 24.0, "time_s": 191.2, "to": 3.0}, {"from": 22.0, "time_s": 197.2, "to": 5.0}, {"from": 9.0, "time_s": 201.2, "to": 4.0}, {"from": 9.0, "time_s": 205.2, "to": 3.0}, {"from": 9.0, "time_s": 209.2, "to": 2.0}, {"from": 9.0, "time_s": 213.2, "to": 1.0}, {"from": 9.0, "time_s": 218.2, "to": 5.0}, {"from": 9.0, "time_s": 222.2, "to": 3.0}, {"from": 8.0, "time_s": 228.2, "to": 5.0}, {"from": 9.0, "time_s": 232.2, "to": 3.0}, {"from": 9.0, "time_s": 236.2, "to": 2.0}, {"from": 9.0, "time_s": 240.2, "to": 1.0}, {"from": 24.0, "time_s": 246.2, "to": 2.0}, {"from": 9.0, "time_s": 250.2, "to": 1.0}, {"from": 24.0, "time_s": 256.2, "to": 2.0}, {"from": 9.0, "time_s": 260.2, "to": 1.0}, {"from": 24.0, "time_s": 266.2, "to": 2.0}, {"from": 9.0, "time_s": 270.2, "to": 1.0}, {"from": 22.0, "time_s": 276.2, "to": 3.0}, {"from": 24.0, "time_s": 282.2, "to": 3.0}, {"from": 9.0, "time_s": 286.2, "to": 2.0}, {"from": 9.0, "time_s": 290.2, "to": 1.0}, {"from": 24.0, "time_s": 296.2, "to": 2.0}]`
- score_gained_per_active_second: `0.15400410677618068`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `863`
- held_input_control_s: `1480.6000000000001`
- dispatch_rate_hz: `2.882431529726119`
- dispatched_actions: `848`
- completed_actions: `1282`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.07620029520557689**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5934, "mean": 0.106946, "p95": 0.1288}, "adapter_observation_materialization_latency_s": {"count": 5934, "mean": 0.008405, "p95": 0.014188}, "browser_capture_latency_s": {"count": 5934, "mean": 0.028808, "p95": 0.04908}, "browser_frame_age_s": {"count": 5934, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 5934, "mean": 0.056342, "p95": 0.0869}, "lumine_image_preparation_latency_s": {"count": 602, "mean": 0.002586, "p95": 0.009871}, "observation_to_action_latency_s": {"count": 5934, "mean": 0.110427, "p95": 0.154}, "official_observation_delivery_latency_s": {"count": 5934, "mean": 0.054085, "p95": 0.0708}, "screenshot_capture_latency_s": {"count": 5934, "mean": 0.054085, "p95": 0.0708}, "screenshot_persistence_latency_s": {"count": 5933, "mean": 0.001095, "p95": 0.001956}}` |
| effective_actions | `9045` |
| effective_actions_per_s | `7.5375` |
| model_calls | `602` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `3` |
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
| V10.2.85-lumine2-cpu-async-execution | 300.0 | 300.0 | historical_context | False | 0.07481151746336606 | 0.0013887777422108283 |
| V10.2 | 300.0 | 300.0 | historical_context | False | 0.7510210156138853 | -0.6748207204083084 |

## Capability Health Summary

Catalogue v1; 4 episodes and 146659 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 5934 | 0 | **PASS** | Produced 5934 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 5920 | 2289 | 3221 | 0 | **PASS** | Produced 3221 successful outputs across 2289 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 5934 | 11867 | 8423 | 0 | **PASS** | Produced 8423 successful outputs across 11867 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 5934 | 1125 | 961 | 0 | **PASS** | Produced 961 successful outputs across 1125 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 5933 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 11867 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 5933 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 5933 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 5933 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 5933 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 1192 | 1192 | 1192 | 0 | **PASS** | Produced 1192 successful outputs across 1192 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 5363 | 728 | 379 | 0 | **PASS** | Produced 379 successful outputs across 728 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 5934 | 3061 | 2864 | 0 | **PASS** | Produced 2864 successful outputs across 3061 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 5934 | 3061 | 1611 | 0 | **PASS** | Produced 1611 successful outputs across 3061 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 3061 | 3061 | 0 | 0 | **FAIL** | Activated 3061 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 5934 | 3061 | 2324 | 0 | **PASS** | Produced 2324 successful outputs across 3061 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 5934 | 3061 | 3061 | 0 | **PASS** | Produced 3061 successful outputs across 3061 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 8995 | 1635 | 1635 | 0 | **PASS** | Produced 1635 successful outputs across 1635 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 8995 | 533 | 533 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 5933 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 1203 | 1203 | 601 | 0 | **PASS** | Produced 601 successful outputs across 1203 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 4 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 6 | 6 | 13 | 0 | **PASS** | Produced 13 successful outputs across 6 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 5933 | 5933 | 5933 | 0 | **PASS** | Produced 5933 successful outputs across 5933 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 7136 | 88271 | 9391 | 0 | **PASS** | Produced 9391 successful outputs across 88271 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 5863 | 5863 | 0 | 0 | **FAIL** | Activated 5863 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1488 | 0 | **PASS** | Produced 1488 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1488 | 650 | 650 | 0 | **PASS** | Produced 650 successful outputs across 650 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1488 | 2976 | 2175 | 0 | **PASS** | Produced 2175 successful outputs across 2976 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1488 | 206 | 179 | 0 | **PASS** | Produced 179 successful outputs across 206 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1488 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2976 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1488 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1488 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1488 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1488 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 299 | 299 | 299 | 0 | **PASS** | Produced 299 successful outputs across 299 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 1299 | 50 | 23 | 0 | **PASS** | Produced 23 successful outputs across 50 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1488 | 649 | 647 | 0 | **PASS** | Produced 647 successful outputs across 649 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1488 | 649 | 647 | 0 | **PASS** | Produced 647 successful outputs across 649 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 649 | 649 | 0 | 0 | **FAIL** | Activated 649 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1488 | 649 | 63 | 0 | **PASS** | Produced 63 successful outputs across 649 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1488 | 649 | 649 | 0 | **PASS** | Produced 649 successful outputs across 649 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2137 | 647 | 647 | 0 | **PASS** | Produced 647 successful outputs across 647 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2137 | 124 | 124 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1488 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 156 | 156 | 78 | 0 | **PASS** | Produced 78 successful outputs across 156 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1488 | 1488 | 1488 | 0 | **PASS** | Produced 1488 successful outputs across 1488 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1644 | 22865 | 1953 | 0 | **PASS** | Produced 1953 successful outputs across 22865 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1451 | 1451 | 0 | 0 | **FAIL** | Activated 1451 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1485 | 59 | 59 | 0 | **PASS** | Produced 59 successful outputs across 59 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1498 | 2996 | 1622 | 0 | **PASS** | Produced 1622 successful outputs across 2996 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1498 | 473 | 470 | 0 | **PASS** | Produced 470 successful outputs across 473 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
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
| Grounded player identity and fresh position | Yes | 142 | 60 | 48 | 0 | **PASS** | Produced 48 successful outputs across 60 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1498 | 70 | 65 | 0 | **PASS** | Produced 65 successful outputs across 70 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1498 | 70 | 69 | 0 | **PASS** | Produced 69 successful outputs across 70 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 70 | 70 | 0 | 0 | **FAIL** | Activated 70 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1498 | 70 | 69 | 0 | **PASS** | Produced 69 successful outputs across 70 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1498 | 70 | 70 | 0 | **PASS** | Produced 70 successful outputs across 70 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 1568 | 69 | 69 | 0 | **PASS** | Produced 69 successful outputs across 69 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 1568 | 69 | 69 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 46 | 46 | 23 | 0 | **PASS** | Produced 23 successful outputs across 46 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 6 | 6 | 13 | 0 | **PASS** | Produced 13 successful outputs across 6 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1498 | 1498 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1544 | 442 | 201 | 0 | **PASS** | Produced 201 successful outputs across 442 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1477 | 1477 | 0 | 0 | **FAIL** | Activated 1477 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1449 | 0 | **PASS** | Produced 1449 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1449 | 717 | 1433 | 0 | **PASS** | Produced 1433 successful outputs across 717 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1449 | 2898 | 2224 | 0 | **PASS** | Produced 2224 successful outputs across 2898 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1449 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1449 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2898 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1449 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1449 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1449 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1449 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 291 | 291 | 291 | 0 | **PASS** | Produced 291 successful outputs across 291 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 2150 | 75 | 0 | 0 | **FAIL** | Activated 75 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1449 | 1433 | 1431 | 0 | **PASS** | Produced 1431 successful outputs across 1433 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1449 | 1433 | 52 | 0 | **PASS** | Produced 52 successful outputs across 1433 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1433 | 1433 | 0 | 0 | **FAIL** | Activated 1433 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1449 | 1433 | 1431 | 0 | **PASS** | Produced 1431 successful outputs across 1433 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1449 | 1433 | 1433 | 0 | **PASS** | Produced 1433 successful outputs across 1433 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2882 | 76 | 76 | 0 | **PASS** | Produced 76 successful outputs across 76 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2882 | 340 | 340 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1449 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 295 | 295 | 147 | 0 | **PASS** | Produced 147 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1449 | 1449 | 1449 | 0 | **PASS** | Produced 1449 successful outputs across 1449 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1744 | 48904 | 4302 | 0 | **PASS** | Produced 4302 successful outputs across 48904 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1439 | 1439 | 0 | 0 | **FAIL** | Activated 1439 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 0 | **PASS** | Produced 1499 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1498 | 863 | 1079 | 0 | **PASS** | Produced 1079 successful outputs across 863 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1499 | 2997 | 2402 | 0 | **PASS** | Produced 2402 successful outputs across 2997 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1499 | 444 | 312 | 0 | **PASS** | Produced 312 successful outputs across 444 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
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
| Grounded player identity and fresh position | Yes | 1772 | 543 | 308 | 0 | **PASS** | Produced 308 successful outputs across 543 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1499 | 909 | 721 | 0 | **PASS** | Produced 721 successful outputs across 909 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1499 | 909 | 843 | 0 | **PASS** | Produced 843 successful outputs across 909 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 909 | 909 | 0 | 0 | **FAIL** | Activated 909 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1499 | 909 | 761 | 0 | **PASS** | Produced 761 successful outputs across 909 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1499 | 909 | 909 | 0 | **PASS** | Produced 909 successful outputs across 909 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2408 | 843 | 843 | 0 | **PASS** | Produced 843 successful outputs across 843 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2408 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 706 | 706 | 353 | 0 | **PASS** | Produced 353 successful outputs across 706 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1498 | 1498 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 2204 | 16060 | 2935 | 0 | **PASS** | Produced 2935 successful outputs across 16060 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1496 | 1496 | 0 | 0 | **FAIL** | Activated 1496 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
