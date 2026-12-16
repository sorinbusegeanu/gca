# Benchmark Report

## Configuration

- Validity: **invalid**
- Version / run: `V10.2.74-lumine2-cpu-force15` / `lumine2-cpu_four_games_300_seed67_force15_matched_01`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `lumine2-cpu` / `strategic`
- Artifact profile: `lean`
- Model: `Lumine2-EN` / `None`; backend `official Lumine 2 HTTP API`
- Source revision: `36efcb19076bce8618f3e400bfc3aed6c6815b60`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 670 | 0.11631944444444445 | 300.0 | 342 | 0 | 183 |
| blarglike | complete | 2 | 0.0011098779134295228 | 300.0 | 281 | 0 | 47 |
| cavebots | complete | 120 | 0.2 | 300.0 | 416 | 0 | 112 |
| off_line | complete | 57 | 0.07298335467349552 | 300.0 | 527 | 0 | 38 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.09760316925784238 | 0.09760316925784238 | 0.09760316925784238 | 0.09760316925784238 | None |
| asteroid_capitalist | raw_score | 1 | 670.0 | 670.0 | 670.0 | 670.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.11631944444444445 | 0.11631944444444445 | 0.11631944444444445 | 0.11631944444444445 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 120.0 | 120.0 | 120.0 | 120.0 | None |
| cavebots | normalized_score | 1 | 0.2 | 0.2 | 0.2 | 0.2 | None |
| off_line | raw_score | 1 | 57.0 | 57.0 | 57.0 | 57.0 | None |
| off_line | normalized_score | 1 | 0.07298335467349552 | 0.07298335467349552 | 0.07298335467349552 | 0.07298335467349552 | None |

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
- score_reset_count: `3`
- score_resets: `[{"from": 180.0, "time_s": 89.4, "to": 0.0}, {"from": 540.0, "time_s": 158.0, "to": 0.0}, {"from": 670.0, "time_s": 269.8, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `10692`
- held_input_control_s: `2478.0`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `922`
- completed_actions: `739`
- cancelled_actions: `6`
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
- score_reset_count: `7`
- score_resets: `[{"from": 1.0, "time_s": 27.8, "to": 0.0}, {"from": 1.0, "time_s": 50.2, "to": 0.0}, {"from": 2.0, "time_s": 77.2, "to": 0.0}, {"from": 1.0, "time_s": 109.6, "to": 0.0}, {"from": 1.0, "time_s": 138.6, "to": 0.0}, {"from": 1.0, "time_s": 170.2, "to": 0.0}, {"from": 1.0, "time_s": 199.4, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `946`
- held_input_control_s: `2624.6000000000004`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `483`
- completed_actions: `478`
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
- physical_inputs: `1084`
- held_input_control_s: `2977.6000000000004`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `335`
- completed_actions: `289`
- cancelled_actions: `4`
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
- score_reset_count: `43`
- score_resets: `[{"from": 16.0, "time_s": 5.4, "to": 2.0}, {"from": 7.0, "time_s": 9.4, "to": 2.0}, {"from": 36.0, "time_s": 17.6, "to": 2.0}, {"from": 30.0, "time_s": 24.2, "to": 2.0}, {"from": 17.0, "time_s": 28.2, "to": 1.0}, {"from": 26.0, "time_s": 34.6, "to": 4.0}, {"from": 57.0, "time_s": 46.0, "to": 3.0}, {"from": 8.0, "time_s": 50.2, "to": 3.0}, {"from": 16.0, "time_s": 54.2, "to": 2.0}, {"from": 9.0, "time_s": 58.2, "to": 1.0}, {"from": 30.0, "time_s": 66.4, "to": 5.0}, {"from": 8.0, "time_s": 70.6, "to": 5.0}, {"from": 57.0, "time_s": 81.0, "to": 4.0}, {"from": 47.0, "time_s": 90.2, "to": 5.0}, {"from": 19.0, "time_s": 94.4, "to": 1.0}, {"from": 47.0, "time_s": 103.6, "to": 2.0}, {"from": 16.0, "time_s": 107.8, "to": 1.0}, {"from": 43.0, "time_s": 116.0, "to": 1.0}, {"from": 45.0, "time_s": 125.2, "to": 2.0}, {"from": 46.0, "time_s": 134.2, "to": 3.0}, {"from": 9.0, "time_s": 138.6, "to": 3.0}, {"from": 33.0, "time_s": 147.0, "to": 5.0}, {"from": 47.0, "time_s": 155.4, "to": 2.0}, {"from": 9.0, "time_s": 159.8, "to": 4.0}, {"from": 21.0, "time_s": 164.8, "to": 2.0}, {"from": 9.0, "time_s": 169.0, "to": 1.0}, {"from": 45.0, "time_s": 178.2, "to": 1.0}, {"from": 36.0, "time_s": 186.4, "to": 1.0}, {"from": 45.0, "time_s": 195.6, "to": 5.0}, {"from": 33.0, "time_s": 201.8, "to": 2.0}, {"from": 47.0, "time_s": 211.4, "to": 3.0}, {"from": 13.0, "time_s": 216.4, "to": 3.0}, {"from": 9.0, "time_s": 220.6, "to": 2.0}, {"from": 47.0, "time_s": 229.6, "to": 2.0}, {"from": 45.0, "time_s": 239.0, "to": 3.0}, {"from": 27.0, "time_s": 246.2, "to": 5.0}, {"from": 45.0, "time_s": 254.8, "to": 2.0}, {"from": 47.0, "time_s": 264.0, "to": 3.0}, {"from": 9.0, "time_s": 268.0, "to": 2.0}, {"from": 45.0, "time_s": 277.6, "to": 5.0}, {"from": 9.0, "time_s": 281.8, "to": 4.0}, {"from": 43.0, "time_s": 290.8, "to": 5.0}, {"from": 27.0, "time_s": 297.0, "to": 3.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `5131`
- held_input_control_s: `2411.6000000000004`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `675`
- completed_actions: `540`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.09760316925784238**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 4904, "mean": 0.147056, "p95": 0.2408}, "adapter_observation_materialization_latency_s": {"count": 4904, "mean": 0.008135, "p95": 0.014056}, "browser_capture_latency_s": {"count": 4904, "mean": 0.027513, "p95": 0.049399}, "browser_frame_age_s": {"count": 4904, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 4904, "mean": 0.064754, "p95": 0.2113}, "lumine_image_preparation_latency_s": {"count": 1566, "mean": 0.004688, "p95": 0.010711}, "observation_to_action_latency_s": {"count": 4904, "mean": 0.119555, "p95": 0.2714}, "official_observation_delivery_latency_s": {"count": 4904, "mean": 0.0548, "p95": 0.072}, "screenshot_capture_latency_s": {"count": 4904, "mean": 0.0548, "p95": 0.072}, "screenshot_persistence_latency_s": {"count": 3807, "mean": 0.00135, "p95": 0.00402}}` |
| effective_actions | `3589` |
| effective_actions_per_s | `2.990833` |
| model_calls | `1566` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `380` |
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
| V10.2.73-lumine2-force15 | 300.0 | 300.0 | invalid_current_configuration | False | 0.14314927443448572 | -0.04554610517664334 |
| V10.2 | 300.0 | 300.0 | invalid_current_configuration | False | 0.7510210156138853 | -0.6534178463560429 |

This benchmark is preserved as historical diagnostic evidence and excluded from controlled comparisons.

## Capability Health Summary

Catalogue v1; 4 episodes and 60727 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 4904 | 2 | **PASS** | Produced 4904 successful outputs across 4 activations; 2 runtime errors were recorded. Evidence: episode.started, observation.available, runtime.failure. |
| CPU exploration and action execution | Yes | 2830 | 1884 | 2110 | 2 | **PASS** | Produced 2110 successful outputs across 1884 activations; 2 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, runtime.failure. |
| Visual capture and processing | Yes | 4904 | 9537 | 7035 | 2 | **PASS** | Produced 7035 successful outputs across 9537 activations; 2 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, runtime.failure. |
| Lifecycle recognition and recovery | Yes | 4904 | 950 | 827 | 2 | **PASS** | Produced 827 successful outputs across 950 activations; 2 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available, runtime.failure. |
| Strategic LLM scheduling and guidance | No | 4353 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 9257 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 4353 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 4353 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 4353 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 4353 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 986 | 986 | 986 | 0 | **PASS** | Produced 986 successful outputs across 986 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 17853 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 4904 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 4904 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 4904 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 4904 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 4904 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 4904 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 4353 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 1566 | 1566 | 1566 | 0 | **PASS** | Produced 1566 successful outputs across 1566 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 4 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 417 | 417 | 15969 | 0 | **PASS** | Produced 15969 successful outputs across 417 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 4633 | 4633 | 4633 | 0 | **PASS** | Produced 4633 successful outputs across 4633 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1157 | 2 | **PASS** | Produced 1157 successful outputs across 1 activations; 2 runtime errors were recorded. Evidence: episode.started, observation.available, runtime.failure. |
| CPU exploration and action execution | Yes | 613 | 576 | 616 | 2 | **PASS** | Produced 616 successful outputs across 576 activations; 2 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, runtime.failure. |
| Visual capture and processing | Yes | 1157 | 2155 | 1801 | 2 | **PASS** | Produced 1801 successful outputs across 2155 activations; 2 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, runtime.failure. |
| Lifecycle recognition and recovery | Yes | 1157 | 89 | 81 | 2 | **PASS** | Produced 81 successful outputs across 89 activations; 2 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available, runtime.failure. |
| Strategic LLM scheduling and guidance | No | 938 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2095 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 938 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 938 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 938 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 938 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 233 | 233 | 233 | 0 | **PASS** | Produced 233 successful outputs across 233 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 10692 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1157 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1157 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1157 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1157 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 1157 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1157 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 938 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 342 | 342 | 342 | 0 | **PASS** | Produced 342 successful outputs across 342 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 182 | 182 | 10116 | 0 | **PASS** | Produced 10116 successful outputs across 182 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 998 | 998 | 998 | 0 | **PASS** | Produced 998 successful outputs across 998 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1218 | 0 | **PASS** | Produced 1218 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 855 | 444 | 444 | 0 | **PASS** | Produced 444 successful outputs across 444 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1218 | 2412 | 1716 | 0 | **PASS** | Produced 1716 successful outputs across 2412 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1218 | 157 | 133 | 0 | **PASS** | Produced 133 successful outputs across 157 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1133 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2351 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1133 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1133 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1133 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1133 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 245 | 245 | 245 | 0 | **PASS** | Produced 245 successful outputs across 245 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 946 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1218 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1218 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1218 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1218 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 1218 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1218 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1133 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 281 | 281 | 281 | 0 | **PASS** | Produced 281 successful outputs across 281 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 25 | 25 | 502 | 0 | **PASS** | Produced 502 successful outputs across 25 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1194 | 1194 | 1194 | 0 | **PASS** | Produced 1194 successful outputs across 1194 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1084 | 0 | **PASS** | Produced 1084 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 517 | 262 | 287 | 0 | **PASS** | Produced 287 successful outputs across 262 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1084 | 2090 | 1375 | 0 | **PASS** | Produced 1375 successful outputs across 2090 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1084 | 248 | 245 | 0 | **PASS** | Produced 245 successful outputs across 248 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 908 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 1992 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 908 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 908 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 908 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 908 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 218 | 218 | 218 | 0 | **PASS** | Produced 218 successful outputs across 218 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 1084 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1084 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1084 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1084 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1084 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 1084 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1084 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 908 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 416 | 416 | 416 | 0 | **PASS** | Produced 416 successful outputs across 416 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 52 | 52 | 822 | 0 | **PASS** | Produced 822 successful outputs across 52 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1006 | 1006 | 1006 | 0 | **PASS** | Produced 1006 successful outputs across 1006 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1445 | 0 | **PASS** | Produced 1445 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 845 | 602 | 763 | 0 | **PASS** | Produced 763 successful outputs across 602 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1445 | 2880 | 2143 | 0 | **PASS** | Produced 2143 successful outputs across 2880 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1445 | 456 | 368 | 0 | **PASS** | Produced 368 successful outputs across 456 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1374 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2819 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1374 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1374 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1374 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1374 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 290 | 290 | 290 | 0 | **PASS** | Produced 290 successful outputs across 290 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 5131 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1445 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1445 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1445 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1445 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 1445 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1445 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1374 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 527 | 527 | 527 | 0 | **PASS** | Produced 527 successful outputs across 527 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 158 | 158 | 4529 | 0 | **PASS** | Produced 4529 successful outputs across 158 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1435 | 1435 | 1435 | 0 | **PASS** | Produced 1435 successful outputs across 1435 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
