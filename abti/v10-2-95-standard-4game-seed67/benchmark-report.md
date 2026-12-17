# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.95-lumine2-cpu-quoted-restart-prompts` / `v10-2-95-standard-4game-seed67`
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
| asteroid_capitalist | complete | 690 | 0.11979166666666667 | 300.0 | 61 | 0 | 15 |
| blarglike | complete | 1 | 0.0 | 300.0 | 218 | 0 | 16 |
| cavebots | complete | 89 | 0.14833333333333334 | 300.0 | 151 | 0 | 0 |
| off_line | complete | 82 | 0.10499359795134443 | 300.0 | 493 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.09327964948783611 | 0.09327964948783611 | 0.09327964948783611 | 0.09327964948783611 | None |
| asteroid_capitalist | raw_score | 1 | 690.0 | 690.0 | 690.0 | 690.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.11979166666666667 | 0.11979166666666667 | 0.11979166666666667 | 0.11979166666666667 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 89.0 | 89.0 | 89.0 | 89.0 | None |
| cavebots | normalized_score | 1 | 0.14833333333333334 | 0.14833333333333334 | 0.14833333333333334 | 0.14833333333333334 | None |
| off_line | raw_score | 1 | 82.0 | 82.0 | 82.0 | 82.0 | None |
| off_line | normalized_score | 1 | 0.10499359795134443 | 0.10499359795134443 | 0.10499359795134443 | 0.10499359795134443 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"active": 164.00000000000003, "overlay": 0.7999999999999972, "title": 126.19999999999999, "uncertain": 6.400000000000006}`
- lifecycle_state_percent: `{"active": 55.14, "overlay": 0.27, "title": 42.43, "uncertain": 2.15}`
- lifecycle_transitions: `15`
- active_gameplay_s: `164.00000000000003`
- lifecycle_owned_s: `297.4`
- longest_lifecycle_without_input_s: `0.4000000000000341`
- cpu_suppressed_by_lifecycle: `632`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `2.8`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `2`
- score_resets: `[{"from": 690.0, "time_s": 197.4, "to": 0.0}, {"from": 600.0, "time_s": 298.0, "to": 0.0}]`
- score_gained_per_active_second: `4.207317073170731`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `632`
- held_input_control_s: `295.20000000000005`
- dispatch_rate_hz: `2.125084061869536`
- dispatched_actions: `632`
- completed_actions: `1394`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"active": 228.20000000000002, "failure": 31.199999999999974, "title": 1.0, "uncertain": 39.20000000000002}`
- lifecycle_state_percent: `{"active": 76.17, "failure": 10.41, "title": 0.33, "uncertain": 13.08}`
- lifecycle_transitions: `64`
- active_gameplay_s: `228.20000000000002`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.4000000000000057`
- cpu_suppressed_by_lifecycle: `1070`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.2`
- death_count: `22`
- restart_latency_mean_s: `2.392307692307692`
- restart_count: `156`
- score_reset_count: `18`
- score_resets: `[{"from": 1.0, "time_s": 14.2, "to": 0.0}, {"from": 1.0, "time_s": 26.6, "to": 0.0}, {"from": 1.0, "time_s": 45.4, "to": 0.0}, {"from": 1.0, "time_s": 60.6, "to": 0.0}, {"from": 1.0, "time_s": 78.2, "to": 0.0}, {"from": 1.0, "time_s": 96.8, "to": 0.0}, {"from": 1.0, "time_s": 112.4, "to": 0.0}, {"from": 1.0, "time_s": 131.2, "to": 0.0}, {"from": 1.0, "time_s": 144.2, "to": 0.0}, {"from": 1.0, "time_s": 162.8, "to": 0.0}, {"from": 1.0, "time_s": 177.4, "to": 0.0}, {"from": 1.0, "time_s": 196.4, "to": 0.0}, {"from": 1.0, "time_s": 212.2, "to": 0.0}, {"from": 1.0, "time_s": 228.8, "to": 0.0}, {"from": 1.0, "time_s": 248.6, "to": 0.0}, {"from": 1.0, "time_s": 261.0, "to": 0.0}, {"from": 1.0, "time_s": 279.8, "to": 0.0}, {"from": 1.0, "time_s": 292.2, "to": 0.0}]`
- score_gained_per_active_second: `0.0043821209465381246`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1103`
- held_input_control_s: `1986.4`
- dispatch_rate_hz: `3.681575433911882`
- dispatched_actions: `1085`
- completed_actions: `1431`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"active": 296.59999999999997, "uncertain": 3.0}`
- lifecycle_state_percent: `{"active": 99.0, "uncertain": 1.0}`
- lifecycle_transitions: `2`
- active_gameplay_s: `296.59999999999997`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.4000000000000057`
- cpu_suppressed_by_lifecycle: `717`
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
- physical_inputs: `716`
- held_input_control_s: `296.2`
- dispatch_rate_hz: `2.389853137516689`
- dispatched_actions: `716`
- completed_actions: `731`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"active": 248.19999999999993, "title": 51.20000000000009}`
- lifecycle_state_percent: `{"active": 82.9, "title": 17.1}`
- lifecycle_transitions: `61`
- active_gameplay_s: `248.19999999999993`
- lifecycle_owned_s: `299.40000000000003`
- longest_lifecycle_without_input_s: `0.20000000000004547`
- cpu_suppressed_by_lifecycle: `1078`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `30`
- score_resets: `[{"from": 16.0, "time_s": 6.2, "to": 5.0}, {"from": 9.0, "time_s": 10.2, "to": 4.0}, {"from": 9.0, "time_s": 14.2, "to": 3.0}, {"from": 30.0, "time_s": 21.2, "to": 1.0}, {"from": 15.0, "time_s": 26.2, "to": 5.0}, {"from": 47.0, "time_s": 35.2, "to": 5.0}, {"from": 53.0, "time_s": 44.2, "to": 1.0}, {"from": 82.0, "time_s": 59.2, "to": 3.0}, {"from": 82.0, "time_s": 74.2, "to": 5.0}, {"from": 82.0, "time_s": 88.2, "to": 2.0}, {"from": 57.0, "time_s": 99.2, "to": 4.0}, {"from": 56.0, "time_s": 110.2, "to": 1.0}, {"from": 43.0, "time_s": 119.2, "to": 1.0}, {"from": 82.0, "time_s": 135.2, "to": 1.0}, {"from": 41.0, "time_s": 144.2, "to": 5.0}, {"from": 82.0, "time_s": 159.2, "to": 4.0}, {"from": 82.0, "time_s": 173.2, "to": 1.0}, {"from": 42.0, "time_s": 182.2, "to": 4.0}, {"from": 82.0, "time_s": 198.2, "to": 2.0}, {"from": 64.0, "time_s": 210.2, "to": 2.0}, {"from": 47.0, "time_s": 219.2, "to": 3.0}, {"from": 47.0, "time_s": 228.2, "to": 3.0}, {"from": 47.0, "time_s": 237.2, "to": 2.0}, {"from": 47.0, "time_s": 246.2, "to": 3.0}, {"from": 47.0, "time_s": 255.2, "to": 4.0}, {"from": 47.0, "time_s": 264.2, "to": 4.0}, {"from": 47.0, "time_s": 273.2, "to": 4.0}, {"from": 47.0, "time_s": 282.4, "to": 4.0}, {"from": 47.0, "time_s": 291.6, "to": 5.0}, {"from": 47.0, "time_s": 299.6, "to": 1.0}]`
- score_gained_per_active_second: `0.33037872683319913`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1132`
- held_input_control_s: `1686.0`
- dispatch_rate_hz: `3.780895123580494`
- dispatched_actions: `1096`
- completed_actions: `1294`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.09327964948783611**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5788, "mean": 0.106963, "p95": 0.1302}, "adapter_observation_materialization_latency_s": {"count": 5788, "mean": 0.00848, "p95": 0.014196}, "browser_capture_latency_s": {"count": 5788, "mean": 0.02855, "p95": 0.050269}, "browser_frame_age_s": {"count": 5788, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 5788, "mean": 0.06193, "p95": 0.1209}, "lumine_image_preparation_latency_s": {"count": 924, "mean": 0.003736, "p95": 0.01143}, "observation_to_action_latency_s": {"count": 5788, "mean": 0.115988, "p95": 0.1832}, "official_observation_delivery_latency_s": {"count": 5788, "mean": 0.054058, "p95": 0.0716}, "screenshot_capture_latency_s": {"count": 5788, "mean": 0.054058, "p95": 0.0716}, "screenshot_persistence_latency_s": {"count": 5698, "mean": 0.001262, "p95": 0.002214}}` |
| effective_actions | `8774` |
| effective_actions_per_s | `7.311667` |
| model_calls | `923` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `31` |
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
| V10.2.94-lumine2-cpu-restartable-attempt-lifecycle | 300.0 | 300.0 | controlled_comparison | True | 0.07554611682175588 | 0.01773353266608023 |
| V10.2 | 300.0 | 300.0 | historical_context | False | 0.7510210156138853 | -0.6577413661260493 |

## Capability Health Summary

Catalogue v1; 4 episodes and 161957 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 5788 | 69 | **PASS** | Produced 5788 successful outputs across 4 activations; 69 runtime errors were recorded. Evidence: episode.started, lifecycle.source_recognition, lifecycle.transition, lumine.inference_attempt, observation.available. |
| CPU exploration and action execution | Yes | 5638 | 3513 | 4411 | 69 | **PASS** | Produced 4411 successful outputs across 3513 activations; 69 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, lifecycle.source_recognition, lifecycle.transition. |
| Visual capture and processing | Yes | 5788 | 11570 | 9483 | 69 | **PASS** | Produced 9483 successful outputs across 11570 activations; 69 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.source_recognition, lifecycle.transition, lumine.inference_attempt, observation.available. |
| Lifecycle recognition and recovery | Yes | 5788 | 704 | 560 | 69 | **PASS** | Produced 560 successful outputs across 704 activations; 69 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, lumine.inference_attempt, observation.available. |
| Strategic LLM scheduling and guidance | No | 5704 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 11492 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 5704 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 5704 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 5704 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 5704 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 1163 | 1163 | 1163 | 0 | **PASS** | Produced 1163 successful outputs across 1163 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 8012 | 1740 | 1077 | 0 | **PASS** | Produced 1077 successful outputs across 1740 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 5788 | 4429 | 4287 | 0 | **PASS** | Produced 4287 successful outputs across 4429 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 5788 | 4429 | 2953 | 0 | **PASS** | Produced 2953 successful outputs across 4429 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 4429 | 4429 | 0 | 0 | **FAIL** | Activated 4429 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 5788 | 4429 | 3564 | 0 | **PASS** | Produced 3564 successful outputs across 4429 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 5788 | 4429 | 4429 | 0 | **PASS** | Produced 4429 successful outputs across 4429 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 10217 | 2975 | 2975 | 0 | **PASS** | Produced 2975 successful outputs across 2975 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 10217 | 1533 | 1533 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 5704 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 1847 | 1847 | 916 | 7 | **PASS** | Produced 916 successful outputs across 1847 activations; 7 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 4 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 34 | 34 | 70 | 0 | **PASS** | Produced 70 successful outputs across 34 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 5782 | 5782 | 5782 | 0 | **PASS** | Produced 5782 successful outputs across 5782 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 7629 | 102258 | 13440 | 0 | **PASS** | Produced 13440 successful outputs across 102258 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 5468 | 5468 | 0 | 0 | **FAIL** | Activated 5468 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1395 | 7 | **PASS** | Produced 1395 successful outputs across 1 activations; 7 runtime errors were recorded. Evidence: episode.started, lumine.inference_attempt, observation.available. |
| CPU exploration and action execution | Yes | 1312 | 632 | 632 | 7 | **PASS** | Produced 632 successful outputs across 632 activations; 7 runtime errors were recorded. Evidence: agent.decision, input.dispatched, lumine.inference_attempt. |
| Visual capture and processing | Yes | 1395 | 2785 | 2058 | 7 | **PASS** | Produced 2058 successful outputs across 2785 activations; 7 runtime errors were recorded. Evidence: cpu.visual_assessment, lumine.inference_attempt, observation.available. |
| Lifecycle recognition and recovery | Yes | 1395 | 180 | 163 | 7 | **PASS** | Produced 163 successful outputs across 180 activations; 7 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, lumine.inference_attempt, observation.available. |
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
| Grounded player identity and fresh position | Yes | 1351 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1351 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1395 | 719 | 717 | 0 | **PASS** | Produced 717 successful outputs across 719 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1395 | 719 | 717 | 0 | **PASS** | Produced 717 successful outputs across 719 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 719 | 719 | 0 | 0 | **FAIL** | Activated 719 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1395 | 719 | 0 | 0 | **FAIL** | Activated 719 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1395 | 719 | 719 | 0 | **PASS** | Produced 719 successful outputs across 719 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2114 | 717 | 717 | 0 | **PASS** | Produced 717 successful outputs across 717 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2114 | 134 | 134 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1312 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 123 | 123 | 54 | 7 | **PASS** | Produced 54 successful outputs across 123 activations; 7 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1390 | 1390 | 1390 | 0 | **PASS** | Produced 1390 successful outputs across 1390 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1513 | 25366 | 2176 | 0 | **PASS** | Produced 2176 successful outputs across 25366 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1358 | 1358 | 0 | 0 | **FAIL** | Activated 1358 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1448 | 62 | **PASS** | Produced 1448 successful outputs across 1 activations; 62 runtime errors were recorded. Evidence: episode.started, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| CPU exploration and action execution | Yes | 1416 | 1069 | 1069 | 62 | **PASS** | Produced 1069 successful outputs across 1069 activations; 62 runtime errors were recorded. Evidence: agent.decision, input.dispatched, lifecycle.source_recognition, lifecycle.transition. |
| Visual capture and processing | Yes | 1448 | 2896 | 2570 | 62 | **PASS** | Produced 2570 successful outputs across 2896 activations; 62 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Lifecycle recognition and recovery | Yes | 1448 | 104 | 40 | 62 | **PASS** | Produced 40 successful outputs across 104 activations; 62 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1448 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2896 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1448 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1448 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1448 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1448 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 291 | 291 | 291 | 0 | **PASS** | Produced 291 successful outputs across 291 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 2171 | 913 | 743 | 0 | **PASS** | Produced 743 successful outputs across 913 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1448 | 1068 | 1013 | 0 | **PASS** | Produced 1013 successful outputs across 1068 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1448 | 1068 | 1007 | 0 | **PASS** | Produced 1007 successful outputs across 1068 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1068 | 1068 | 0 | 0 | **FAIL** | Activated 1068 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1448 | 1068 | 990 | 0 | **PASS** | Produced 990 successful outputs across 1068 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1448 | 1068 | 1068 | 0 | **PASS** | Produced 1068 successful outputs across 1068 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2516 | 1007 | 1007 | 0 | **PASS** | Produced 1007 successful outputs across 1007 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2516 | 1060 | 1060 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1448 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 436 | 436 | 218 | 0 | **PASS** | Produced 218 successful outputs across 436 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 16 | 16 | 34 | 0 | **PASS** | Produced 34 successful outputs across 16 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1448 | 1448 | 1448 | 0 | **PASS** | Produced 1448 successful outputs across 1448 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1884 | 6890 | 3250 | 0 | **PASS** | Produced 3250 successful outputs across 6890 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1178 | 1178 | 0 | 0 | **FAIL** | Activated 1178 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1448 | 0 | **PASS** | Produced 1448 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1448 | 716 | 1432 | 0 | **PASS** | Produced 1432 successful outputs across 716 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1448 | 2896 | 2223 | 0 | **PASS** | Produced 2223 successful outputs across 2896 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1448 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1448 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2896 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1448 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1448 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1448 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1448 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 291 | 291 | 291 | 0 | **PASS** | Produced 291 successful outputs across 291 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 2148 | 72 | 0 | 0 | **FAIL** | Activated 72 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1448 | 1432 | 1430 | 0 | **PASS** | Produced 1430 successful outputs across 1432 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1448 | 1432 | 52 | 0 | **PASS** | Produced 52 successful outputs across 1432 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1432 | 1432 | 0 | 0 | **FAIL** | Activated 1432 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1448 | 1432 | 1430 | 0 | **PASS** | Produced 1430 successful outputs across 1432 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1448 | 1432 | 1432 | 0 | **PASS** | Produced 1432 successful outputs across 1432 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2880 | 74 | 74 | 0 | **PASS** | Produced 74 successful outputs across 74 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2880 | 339 | 339 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1448 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 302 | 302 | 151 | 0 | **PASS** | Produced 151 successful outputs across 302 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1448 | 1448 | 1448 | 0 | **PASS** | Produced 1448 successful outputs across 1448 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 1750 | 48873 | 4299 | 0 | **PASS** | Produced 4299 successful outputs across 48873 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1438 | 1438 | 0 | 0 | **FAIL** | Activated 1438 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1497 | 0 | **PASS** | Produced 1497 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1462 | 1096 | 1278 | 0 | **PASS** | Produced 1278 successful outputs across 1096 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1497 | 2993 | 2632 | 0 | **PASS** | Produced 2632 successful outputs across 2993 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1497 | 418 | 357 | 0 | **PASS** | Produced 357 successful outputs across 418 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1496 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2993 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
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
| Grounded player identity and fresh position | Yes | 2342 | 755 | 334 | 0 | **PASS** | Produced 334 successful outputs across 755 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1497 | 1210 | 1127 | 0 | **PASS** | Produced 1127 successful outputs across 1210 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1497 | 1210 | 1177 | 0 | **PASS** | Produced 1177 successful outputs across 1210 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1210 | 1210 | 0 | 0 | **FAIL** | Activated 1210 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1497 | 1210 | 1144 | 0 | **PASS** | Produced 1144 successful outputs across 1210 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1497 | 1210 | 1210 | 0 | **PASS** | Produced 1210 successful outputs across 1210 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2707 | 1177 | 1177 | 0 | **PASS** | Produced 1177 successful outputs across 1177 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2707 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1496 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 986 | 986 | 493 | 0 | **PASS** | Produced 493 successful outputs across 986 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 18 | 18 | 36 | 0 | **PASS** | Produced 36 successful outputs across 18 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1496 | 1496 | 1496 | 0 | **PASS** | Produced 1496 successful outputs across 1496 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 2482 | 21129 | 3715 | 0 | **PASS** | Produced 3715 successful outputs across 21129 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1494 | 1494 | 0 | 0 | **FAIL** | Activated 1494 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
