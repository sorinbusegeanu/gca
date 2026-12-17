# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.94-lumine2-cpu-restartable-attempt-lifecycle` / `v10-2-94-standard-4game-seed67`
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
| asteroid_capitalist | complete | 690 | 0.11979166666666667 | 300.0 | 52 | 0 | 0 |
| blarglike | complete | 4 | 0.003329633740288568 | 300.0 | 96 | 0 | 9 |
| cavebots | complete | 89 | 0.14833333333333334 | 300.0 | 120 | 0 | 3 |
| off_line | complete | 24 | 0.030729833546734954 | 300.0 | 364 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.07554611682175588 | 0.07554611682175588 | 0.07554611682175588 | 0.07554611682175588 | None |
| asteroid_capitalist | raw_score | 1 | 690.0 | 690.0 | 690.0 | 690.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.11979166666666667 | 0.11979166666666667 | 0.11979166666666667 | 0.11979166666666667 | None |
| blarglike | raw_score | 1 | 4.0 | 4.0 | 4.0 | 4.0 | None |
| blarglike | normalized_score | 1 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | None |
| cavebots | raw_score | 1 | 89.0 | 89.0 | 89.0 | 89.0 | None |
| cavebots | normalized_score | 1 | 0.14833333333333334 | 0.14833333333333334 | 0.14833333333333334 | 0.14833333333333334 | None |
| off_line | raw_score | 1 | 24.0 | 24.0 | 24.0 | 24.0 | None |
| off_line | normalized_score | 1 | 0.030729833546734954 | 0.030729833546734954 | 0.030729833546734954 | 0.030729833546734954 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"active": 66.0, "title": 216.6, "uncertain": 17.00000000000003}`
- lifecycle_state_percent: `{"active": 22.03, "title": 72.3, "uncertain": 5.67}`
- lifecycle_transitions: `31`
- active_gameplay_s: `66.0`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.40000000000000036`
- cpu_suppressed_by_lifecycle: `329`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `2.8`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 690.0, "time_s": 295.8, "to": 0.0}]`
- score_gained_per_active_second: `10.454545454545455`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `329`
- held_input_control_s: `297.40000000000003`
- dispatch_rate_hz: `1.0981308411214952`
- dispatched_actions: `329`
- completed_actions: `1495`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"active": 96.0, "failure": 6.599999999999978, "success": 175.60000000000002, "title": 1.0, "uncertain": 20.40000000000001}`
- lifecycle_state_percent: `{"active": 32.04, "failure": 2.2, "success": 58.61, "title": 0.33, "uncertain": 6.81}`
- lifecycle_transitions: `22`
- active_gameplay_s: `96.0`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.40000000000000013`
- cpu_suppressed_by_lifecycle: `439`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.2`
- death_count: `6`
- restart_latency_mean_s: `4.1090909090909085`
- restart_count: `33`
- score_reset_count: `6`
- score_resets: `[{"from": 1.0, "time_s": 14.6, "to": 0.0}, {"from": 1.0, "time_s": 33.2, "to": 0.0}, {"from": 1.0, "time_s": 51.8, "to": 0.0}, {"from": 1.0, "time_s": 70.8, "to": 0.0}, {"from": 1.0, "time_s": 85.0, "to": 0.0}, {"from": 4.0, "time_s": 105.8, "to": 0.0}]`
- score_gained_per_active_second: `0.041666666666666664`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `458`
- held_input_control_s: `1989.8`
- dispatch_rate_hz: `1.528704939919893`
- dispatched_actions: `448`
- completed_actions: `1467`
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
- cpu_suppressed_by_lifecycle: `708`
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
- physical_inputs: `708`
- held_input_control_s: `296.0`
- dispatch_rate_hz: `2.363150867823765`
- dispatched_actions: `708`
- completed_actions: `723`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"active": 199.2, "title": 100.20000000000002}`
- lifecycle_state_percent: `{"active": 66.53, "title": 33.47}`
- lifecycle_transitions: `138`
- active_gameplay_s: `199.2`
- lifecycle_owned_s: `299.40000000000003`
- longest_lifecycle_without_input_s: `0.20000000000004547`
- cpu_suppressed_by_lifecycle: `867`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `68`
- score_resets: `[{"from": 16.0, "time_s": 5.2, "to": 2.0}, {"from": 7.0, "time_s": 9.2, "to": 2.0}, {"from": 9.0, "time_s": 13.2, "to": 1.0}, {"from": 9.0, "time_s": 18.2, "to": 5.0}, {"from": 8.0, "time_s": 22.2, "to": 4.0}, {"from": 9.0, "time_s": 26.2, "to": 3.0}, {"from": 9.0, "time_s": 30.2, "to": 2.0}, {"from": 9.0, "time_s": 34.2, "to": 1.0}, {"from": 9.0, "time_s": 39.2, "to": 5.0}, {"from": 9.0, "time_s": 43.2, "to": 4.0}, {"from": 9.0, "time_s": 47.2, "to": 3.0}, {"from": 9.0, "time_s": 51.2, "to": 2.0}, {"from": 9.0, "time_s": 55.2, "to": 1.0}, {"from": 9.0, "time_s": 60.2, "to": 5.0}, {"from": 9.0, "time_s": 64.2, "to": 4.0}, {"from": 9.0, "time_s": 68.2, "to": 3.0}, {"from": 9.0, "time_s": 72.2, "to": 2.0}, {"from": 9.0, "time_s": 76.2, "to": 1.0}, {"from": 9.0, "time_s": 81.2, "to": 5.0}, {"from": 9.0, "time_s": 85.2, "to": 4.0}, {"from": 9.0, "time_s": 89.2, "to": 3.0}, {"from": 9.0, "time_s": 93.2, "to": 2.0}, {"from": 9.0, "time_s": 97.2, "to": 1.0}, {"from": 9.0, "time_s": 102.2, "to": 5.0}, {"from": 9.0, "time_s": 106.2, "to": 4.0}, {"from": 9.0, "time_s": 110.2, "to": 3.0}, {"from": 9.0, "time_s": 114.2, "to": 2.0}, {"from": 9.0, "time_s": 118.2, "to": 1.0}, {"from": 9.0, "time_s": 123.2, "to": 5.0}, {"from": 9.0, "time_s": 127.2, "to": 3.0}, {"from": 9.0, "time_s": 131.2, "to": 2.0}, {"from": 9.0, "time_s": 135.2, "to": 1.0}, {"from": 22.0, "time_s": 141.2, "to": 3.0}, {"from": 9.0, "time_s": 145.2, "to": 2.0}, {"from": 9.0, "time_s": 149.2, "to": 1.0}, {"from": 9.0, "time_s": 154.2, "to": 5.0}, {"from": 9.0, "time_s": 158.2, "to": 4.0}, {"from": 9.0, "time_s": 162.2, "to": 3.0}, {"from": 9.0, "time_s": 166.2, "to": 2.0}, {"from": 9.0, "time_s": 170.2, "to": 1.0}, {"from": 22.0, "time_s": 176.2, "to": 3.0}, {"from": 9.0, "time_s": 180.2, "to": 2.0}, {"from": 22.0, "time_s": 186.2, "to": 4.0}, {"from": 9.0, "time_s": 190.2, "to": 3.0}, {"from": 9.0, "time_s": 194.2, "to": 2.0}, {"from": 9.0, "time_s": 198.2, "to": 1.0}, {"from": 9.0, "time_s": 203.2, "to": 5.0}, {"from": 9.0, "time_s": 207.2, "to": 3.0}, {"from": 8.0, "time_s": 211.2, "to": 3.0}, {"from": 9.0, "time_s": 215.2, "to": 2.0}, {"from": 24.0, "time_s": 221.2, "to": 3.0}, {"from": 22.0, "time_s": 227.2, "to": 5.0}, {"from": 9.0, "time_s": 231.2, "to": 4.0}, {"from": 9.0, "time_s": 235.2, "to": 3.0}, {"from": 9.0, "time_s": 239.2, "to": 2.0}, {"from": 9.0, "time_s": 244.2, "to": 5.0}, {"from": 9.0, "time_s": 248.2, "to": 4.0}, {"from": 9.0, "time_s": 252.2, "to": 3.0}, {"from": 9.0, "time_s": 256.2, "to": 2.0}, {"from": 9.0, "time_s": 260.2, "to": 1.0}, {"from": 24.0, "time_s": 266.2, "to": 2.0}, {"from": 9.0, "time_s": 270.2, "to": 1.0}, {"from": 22.0, "time_s": 276.2, "to": 3.0}, {"from": 22.0, "time_s": 282.2, "to": 4.0}, {"from": 8.0, "time_s": 286.2, "to": 4.0}, {"from": 9.0, "time_s": 290.2, "to": 3.0}, {"from": 9.0, "time_s": 294.2, "to": 1.0}, {"from": 9.0, "time_s": 299.2, "to": 5.0}]`
- score_gained_per_active_second: `0.12048192771084339`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `882`
- held_input_control_s: `1479.4`
- dispatch_rate_hz: `2.9458917835671343`
- dispatched_actions: `866`
- completed_actions: `1280`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.07554611682175588**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5906, "mean": 0.108254, "p95": 0.1298}, "adapter_observation_materialization_latency_s": {"count": 5906, "mean": 0.008434, "p95": 0.014307}, "browser_capture_latency_s": {"count": 5906, "mean": 0.028733, "p95": 0.049979}, "browser_frame_age_s": {"count": 5906, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 5906, "mean": 0.056221, "p95": 0.0926}, "lumine_image_preparation_latency_s": {"count": 632, "mean": 0.003219, "p95": 0.011164}, "observation_to_action_latency_s": {"count": 5906, "mean": 0.110075, "p95": 0.1595}, "official_observation_delivery_latency_s": {"count": 5906, "mean": 0.053854, "p95": 0.071}, "screenshot_capture_latency_s": {"count": 5906, "mean": 0.053854, "p95": 0.071}, "screenshot_persistence_latency_s": {"count": 5901, "mean": 0.001055, "p95": 0.001953}}` |
| effective_actions | `8999` |
| effective_actions_per_s | `7.499167` |
| model_calls | `632` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `12` |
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
| V10.2.92-lumine2-cpu-preserved-action-coverage | 300.0 | 300.0 | controlled_comparison | True | 0.07620029520557689 | -0.000654178383821008 |
| V10.2 | 300.0 | 300.0 | historical_context | False | 0.7510210156138853 | -0.6754748987921295 |

## Capability Health Summary

Catalogue v1; 4 episodes and 137411 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 5906 | 17 | **PASS** | Produced 5906 successful outputs across 4 activations; 17 runtime errors were recorded. Evidence: episode.started, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| CPU exploration and action execution | Yes | 5886 | 2358 | 3283 | 17 | **PASS** | Produced 3283 successful outputs across 2358 activations; 17 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, lifecycle.source_recognition, lifecycle.transition. |
| Visual capture and processing | Yes | 5906 | 11809 | 8467 | 17 | **PASS** | Produced 8467 successful outputs across 11809 activations; 17 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Lifecycle recognition and recovery | Yes | 5906 | 1041 | 843 | 17 | **PASS** | Produced 843 successful outputs across 1041 activations; 17 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 5903 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 11809 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 5903 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 5903 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 5903 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 5903 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 1187 | 1187 | 1187 | 0 | **PASS** | Produced 1187 successful outputs across 1187 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 5498 | 997 | 235 | 0 | **PASS** | Produced 235 successful outputs across 997 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 5906 | 3121 | 2904 | 0 | **PASS** | Produced 2904 successful outputs across 3121 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 5906 | 3121 | 1624 | 0 | **PASS** | Produced 1624 successful outputs across 3121 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 3121 | 3121 | 0 | 0 | **FAIL** | Activated 3121 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 5906 | 3121 | 2614 | 0 | **PASS** | Produced 2614 successful outputs across 3121 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 5906 | 3121 | 3121 | 0 | **PASS** | Produced 3121 successful outputs across 3121 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 9027 | 1647 | 1647 | 0 | **PASS** | Produced 1647 successful outputs across 1647 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 9027 | 868 | 868 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 5903 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 1263 | 1263 | 631 | 0 | **PASS** | Produced 631 successful outputs across 1263 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 4 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 9 | 9 | 19 | 0 | **PASS** | Produced 19 successful outputs across 9 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 5903 | 5903 | 5903 | 0 | **PASS** | Produced 5903 successful outputs across 5903 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 7166 | 79139 | 9605 | 0 | **PASS** | Produced 9605 successful outputs across 79139 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 5757 | 5757 | 0 | 0 | **FAIL** | Activated 5757 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1496 | 0 | **PASS** | Produced 1496 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1496 | 329 | 329 | 0 | **PASS** | Produced 329 successful outputs across 329 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1496 | 2992 | 1873 | 0 | **PASS** | Produced 1873 successful outputs across 2992 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1496 | 266 | 232 | 0 | **PASS** | Produced 232 successful outputs across 266 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1496 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2992 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1496 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1496 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1496 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1496 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 655 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 655 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1496 | 326 | 325 | 0 | **PASS** | Produced 325 successful outputs across 326 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1496 | 326 | 325 | 0 | **PASS** | Produced 325 successful outputs across 326 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 326 | 326 | 0 | 0 | **FAIL** | Activated 326 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1496 | 326 | 0 | 0 | **FAIL** | Activated 326 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1496 | 326 | 326 | 0 | **PASS** | Produced 326 successful outputs across 326 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 1822 | 325 | 325 | 0 | **PASS** | Produced 325 successful outputs across 325 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 1822 | 80 | 80 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1496 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 104 | 104 | 52 | 0 | **PASS** | Produced 52 successful outputs across 104 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1496 | 1496 | 1496 | 0 | **PASS** | Produced 1496 successful outputs across 1496 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1600 | 11496 | 981 | 0 | **PASS** | Produced 981 successful outputs across 11496 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1467 | 1467 | 0 | 0 | **FAIL** | Activated 1467 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1477 | 17 | **PASS** | Produced 1477 successful outputs across 1 activations; 17 runtime errors were recorded. Evidence: episode.started, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| CPU exploration and action execution | Yes | 1460 | 439 | 439 | 17 | **PASS** | Produced 439 successful outputs across 439 activations; 17 runtime errors were recorded. Evidence: agent.decision, input.dispatched, lifecycle.source_recognition, lifecycle.transition. |
| Visual capture and processing | Yes | 1477 | 2954 | 1976 | 17 | **PASS** | Produced 1976 successful outputs across 2954 activations; 17 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Lifecycle recognition and recovery | Yes | 1477 | 324 | 300 | 17 | **PASS** | Produced 300 successful outputs across 324 activations; 17 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1477 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2954 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1477 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1477 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1477 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1477 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 297 | 297 | 297 | 0 | **PASS** | Produced 297 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 909 | 272 | 161 | 0 | **PASS** | Produced 161 successful outputs across 272 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1477 | 451 | 437 | 0 | **PASS** | Produced 437 successful outputs across 451 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1477 | 451 | 388 | 0 | **PASS** | Produced 388 successful outputs across 451 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 451 | 451 | 0 | 0 | **FAIL** | Activated 451 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1477 | 451 | 430 | 0 | **PASS** | Produced 430 successful outputs across 451 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1477 | 451 | 451 | 0 | **PASS** | Produced 451 successful outputs across 451 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 1928 | 389 | 389 | 0 | **PASS** | Produced 389 successful outputs across 389 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 1928 | 449 | 449 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1477 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 192 | 192 | 96 | 0 | **PASS** | Produced 96 successful outputs across 192 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 9 | 9 | 19 | 0 | **PASS** | Produced 19 successful outputs across 9 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1477 | 1477 | 1477 | 0 | **PASS** | Produced 1477 successful outputs across 1477 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1669 | 2869 | 1359 | 0 | **PASS** | Produced 1359 successful outputs across 2869 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1372 | 1372 | 0 | 0 | **FAIL** | Activated 1372 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1434 | 0 | **PASS** | Produced 1434 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1432 | 708 | 1415 | 0 | **PASS** | Produced 1415 successful outputs across 708 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1434 | 2866 | 2199 | 0 | **PASS** | Produced 2199 successful outputs across 2866 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1434 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1432 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2866 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1432 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1432 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1432 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1432 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 288 | 288 | 288 | 0 | **PASS** | Produced 288 successful outputs across 288 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 2124 | 71 | 0 | 0 | **FAIL** | Activated 71 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1434 | 1416 | 1414 | 0 | **PASS** | Produced 1414 successful outputs across 1416 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1434 | 1416 | 52 | 0 | **PASS** | Produced 52 successful outputs across 1416 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1416 | 1416 | 0 | 0 | **FAIL** | Activated 1416 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1434 | 1416 | 1414 | 0 | **PASS** | Produced 1414 successful outputs across 1416 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1434 | 1416 | 1416 | 0 | **PASS** | Produced 1416 successful outputs across 1416 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2850 | 74 | 74 | 0 | **PASS** | Produced 74 successful outputs across 74 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2850 | 339 | 339 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1432 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 239 | 239 | 119 | 0 | **PASS** | Produced 119 successful outputs across 239 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1432 | 1432 | 1432 | 0 | **PASS** | Produced 1432 successful outputs across 1432 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1671 | 48298 | 4251 | 0 | **PASS** | Produced 4251 successful outputs across 48298 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1422 | 1422 | 0 | 0 | **FAIL** | Activated 1422 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 0 | **PASS** | Produced 1499 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1498 | 882 | 1100 | 0 | **PASS** | Produced 1100 successful outputs across 882 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1499 | 2997 | 2419 | 0 | **PASS** | Produced 2419 successful outputs across 2997 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1499 | 449 | 311 | 0 | **PASS** | Produced 311 successful outputs across 449 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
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
| Grounded player identity and fresh position | Yes | 1810 | 654 | 74 | 0 | **PASS** | Produced 74 successful outputs across 654 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1499 | 928 | 728 | 0 | **PASS** | Produced 728 successful outputs across 928 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1499 | 928 | 859 | 0 | **PASS** | Produced 859 successful outputs across 928 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 928 | 928 | 0 | 0 | **FAIL** | Activated 928 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1499 | 928 | 770 | 0 | **PASS** | Produced 770 successful outputs across 928 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1499 | 928 | 928 | 0 | **PASS** | Produced 928 successful outputs across 928 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2427 | 859 | 859 | 0 | **PASS** | Produced 859 successful outputs across 859 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2427 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 728 | 728 | 364 | 0 | **PASS** | Produced 364 successful outputs across 728 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1498 | 1498 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 2226 | 16476 | 3014 | 0 | **PASS** | Produced 3014 successful outputs across 16476 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1496 | 1496 | 0 | 0 | **FAIL** | Activated 1496 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
