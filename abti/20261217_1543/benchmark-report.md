# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.114-ordered-collision-path` / `20261217_1543`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `gamescaling` / `strategic`
- Artifact profile: `lean`
- Model: `gamescaling` / `None`; backend `OpenAI-compatible vLLM GameScaling API`
- Source revision: `af2652049960aac435404abef72ddfeac9236071`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 0 | 0.0 | 300.0 | 546 | 0 | 0 |
| blarglike | complete | 3 | 0.0022197558268590455 | 300.0 | 896 | 0 | 0 |
| cavebots | complete | 89 | 0.14833333333333334 | 300.0 | 1130 | 0 | 0 |
| off_line | complete | 27 | 0.034571062740076826 | 300.0 | 2316 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0462810379750673 | 0.0462810379750673 | 0.0462810379750673 | 0.0462810379750673 | None |
| asteroid_capitalist | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 3.0 | 3.0 | 3.0 | 3.0 | None |
| blarglike | normalized_score | 1 | 0.0022197558268590455 | 0.0022197558268590455 | 0.0022197558268590455 | 0.0022197558268590455 | None |
| cavebots | raw_score | 1 | 89.0 | 89.0 | 89.0 | 89.0 | None |
| cavebots | normalized_score | 1 | 0.14833333333333334 | 0.14833333333333334 | 0.14833333333333334 | 0.14833333333333334 | None |
| off_line | raw_score | 1 | 27.0 | 27.0 | 27.0 | 27.0 | None |
| off_line | normalized_score | 1 | 0.034571062740076826 | 0.034571062740076826 | 0.034571062740076826 | 0.034571062740076826 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"unknown": 299.59999999999997}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.20000000000004547`
- cpu_suppressed_by_lifecycle: `138`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `138`
- held_input_control_s: `854.2000000000002`
- dispatch_rate_hz: `0.4606141522029373`
- dispatched_actions: `138`
- completed_actions: `1490`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"unknown": 299.59999999999997}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.4000000000000057`
- cpu_suppressed_by_lifecycle: `346`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `13`
- score_resets: `[{"from": 3.0, "time_s": 26.2, "to": 0.0}, {"from": 2.0, "time_s": 45.8, "to": 0.0}, {"from": 2.0, "time_s": 73.8, "to": 0.0}, {"from": 1.0, "time_s": 91.8, "to": 0.0}, {"from": 2.0, "time_s": 113.8, "to": 0.0}, {"from": 1.0, "time_s": 137.2, "to": 0.0}, {"from": 1.0, "time_s": 153.4, "to": 0.0}, {"from": 1.0, "time_s": 174.8, "to": 0.0}, {"from": 1.0, "time_s": 202.2, "to": 0.0}, {"from": 1.0, "time_s": 219.4, "to": 0.0}, {"from": 1.0, "time_s": 240.6, "to": 0.0}, {"from": 1.0, "time_s": 258.6, "to": 0.0}, {"from": 1.0, "time_s": 282.6, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `9375`
- held_input_control_s: `1466.2`
- dispatch_rate_hz: `31.291722296395196`
- dispatched_actions: `820`
- completed_actions: `987`
- cancelled_actions: `5`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"unknown": 299.59999999999997}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.4000000000000057`
- cpu_suppressed_by_lifecycle: `33`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `8850`
- held_input_control_s: `2319.8`
- dispatch_rate_hz: `29.539385847797067`
- dispatched_actions: `1057`
- completed_actions: `719`
- cancelled_actions: `25`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"unknown": 299.59999999999997}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.20000000000000284`
- cpu_suppressed_by_lifecycle: `31`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `4`
- score_resets: `[{"from": 25.0, "time_s": 6.2, "to": 0.0}, {"from": 24.0, "time_s": 16.2, "to": 3.0}, {"from": 27.0, "time_s": 22.2, "to": 1.0}, {"from": 25.0, "time_s": 29.2, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1328`
- held_input_control_s: `1466.0`
- dispatch_rate_hz: `4.432576769025368`
- dispatched_actions: `94`
- completed_actions: `1425`
- cancelled_actions: `2`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.0462810379750673**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5961, "mean": 0.100999, "p95": 0.1189}, "adapter_observation_materialization_latency_s": {"count": 5961, "mean": 0.01166, "p95": 0.020781}, "browser_capture_latency_s": {"count": 0, "mean": null, "p95": null}, "browser_frame_age_s": {"count": 5961, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 5961, "mean": 0.060255, "p95": 0.0988}, "lumine_image_preparation_latency_s": {"count": 0, "mean": null, "p95": null}, "observation_to_action_latency_s": {"count": 5961, "mean": 0.117794, "p95": 0.1782}, "official_observation_delivery_latency_s": {"count": 5961, "mean": 0.057539, "p95": 0.082}, "screenshot_capture_latency_s": {"count": 5961, "mean": 0.057539, "p95": 0.082}, "screenshot_persistence_latency_s": {"count": 0, "mean": null, "p95": null}}` |
| effective_actions | `4621` |
| effective_actions_per_s | `3.850833` |
| model_calls | `4888` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"gamescaling": 508, "visual_semantic_observation": 38}` |
| asteroid_capitalist strategic request outcomes | `{"gamescaling": {"completed": 87, "completed_empty": 420}, "visual_semantic_observation": {"completed": 38}}` |
| blarglike strategic request types | `{"gamescaling": 858, "visual_semantic_observation": 38}` |
| blarglike strategic request outcomes | `{"gamescaling": {"completed": 617, "completed_empty": 240}, "visual_semantic_observation": {"completed": 38}}` |
| cavebots strategic request types | `{"gamescaling": 1092, "visual_semantic_observation": 38}` |
| cavebots strategic request outcomes | `{"gamescaling": {"completed": 827, "completed_empty": 264}, "visual_semantic_observation": {"completed": 38}}` |
| off_line strategic request types | `{"gamescaling": 2278, "visual_semantic_observation": 38}` |
| off_line strategic request outcomes | `{"gamescaling": {"completed": 2143, "completed_empty": 134}, "visual_semantic_observation": {"completed": 38}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.112-gcastarter-notebook-parity | 300.0 | 300.0 | historical_context | False | 0.07244033937450192 | -0.02615930139943462 |
| V10.2 | 300.0 | 300.0 | historical_context | False | 0.7510210156138853 | -0.704739977638818 |

## Capability Health Summary

Catalogue v1; 4 episodes and 83800 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 5961 | 0 | **PASS** | Produced 5961 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 5961 | 19691 | 19691 | 0 | **PASS** | Produced 19691 successful outputs across 19691 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 5961 | 5961 | 2345 | 0 | **PASS** | Produced 2345 successful outputs across 5961 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 5961 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5961 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | No | 5961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 304 | 152 | 0 | 61 | **FAIL** | Activated 152 times but produced no successful outputs; 61 runtime errors were recorded. Evidence: visual.semantic_observation. |
| Entity tracking | No | 11922 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 5961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 6610 | 649 | 649 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, learning.persistent_memory. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 5961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 5961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 1197 | 1197 | 1197 | 0 | **PASS** | Produced 1197 successful outputs across 1197 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 25648 | 1721 | 21 | 0 | **PASS** | Produced 21 successful outputs across 1721 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 5961 | 5957 | 5957 | 0 | **PASS** | Produced 5957 successful outputs across 5957 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 5961 | 5957 | 5957 | 0 | **PASS** | Produced 5957 successful outputs across 5957 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 5957 | 5957 | 0 | 0 | **FAIL** | Activated 5957 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 5961 | 5957 | 5276 | 0 | **PASS** | Produced 5276 successful outputs across 5957 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 21 | 39 | 27 | 12 | **PASS** | Produced 27 successful outputs across 39 activations; 12 runtime errors were recorded. Evidence: gamescaling.navigation_arbitration, spatial.world_state. |
| Verified route-step execution feedback | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 5961 | 5957 | 5957 | 0 | **PASS** | Produced 5957 successful outputs across 5957 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 11918 | 4925 | 4925 | 0 | **PASS** | Produced 4925 successful outputs across 4925 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 11918 | 1854 | 1854 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 5961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 9468 | 9468 | 4732 | 0 | **PASS** | Produced 4732 successful outputs across 9468 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 9468 | 9468 | 4727 | 0 | **PASS** | Produced 4727 successful outputs across 9468 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 4723 | 1238 | 0 | **PASS** | Produced 1238 successful outputs across 4723 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 0 | **PASS** | Produced 1499 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1499 | 138 | 138 | 0 | **PASS** | Produced 138 successful outputs across 138 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1499 | 1499 | 198 | 0 | **PASS** | Produced 198 successful outputs across 1499 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 76 | 38 | 0 | 0 | **FAIL** | Activated 38 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: visual.semantic_observation. |
| Entity tracking | No | 2998 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 1636 | 643 | 1 | 0 | **PASS** | Produced 1 successful outputs across 643 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1499 | 1498 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1499 | 1498 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1498 | 1498 | 0 | 0 | **FAIL** | Activated 1498 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1499 | 1498 | 844 | 0 | **PASS** | Produced 844 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: spatial.world_state. |
| Verified route-step execution feedback | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1499 | 1498 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2997 | 1497 | 1497 | 0 | **PASS** | Produced 1497 successful outputs across 1497 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2997 | 201 | 201 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 1015 | 1015 | 507 | 0 | **PASS** | Produced 507 successful outputs across 1015 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 1015 | 1015 | 506 | 0 | **PASS** | Produced 506 successful outputs across 1015 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 507 | 0 | 0 | **FAIL** | Activated 507 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1478 | 0 | **PASS** | Produced 1478 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1478 | 9375 | 9375 | 0 | **PASS** | Produced 9375 successful outputs across 9375 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1478 | 1478 | 878 | 0 | **PASS** | Produced 878 successful outputs across 1478 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 1478 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1478 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | No | 1478 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 76 | 38 | 0 | 33 | **FAIL** | Activated 38 times but produced no successful outputs; 33 runtime errors were recorded. Evidence: visual.semantic_observation. |
| Entity tracking | No | 2956 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1478 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1803 | 325 | 325 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, learning.persistent_memory. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1478 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1478 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 297 | 297 | 297 | 0 | **PASS** | Produced 297 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 10852 | 907 | 19 | 0 | **PASS** | Produced 19 successful outputs across 907 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1478 | 1477 | 1477 | 0 | **PASS** | Produced 1477 successful outputs across 1477 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1478 | 1477 | 1477 | 0 | **PASS** | Produced 1477 successful outputs across 1477 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1477 | 1477 | 0 | 0 | **FAIL** | Activated 1477 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1478 | 1477 | 1474 | 0 | **PASS** | Produced 1474 successful outputs across 1477 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 19 | 37 | 26 | 11 | **PASS** | Produced 26 successful outputs across 37 activations; 11 runtime errors were recorded. Evidence: gamescaling.navigation_arbitration, spatial.world_state. |
| Verified route-step execution feedback | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1478 | 1477 | 1477 | 0 | **PASS** | Produced 1477 successful outputs across 1477 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2955 | 1475 | 1475 | 0 | **PASS** | Produced 1475 successful outputs across 1475 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2955 | 1462 | 1462 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1478 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 1715 | 1715 | 857 | 0 | **PASS** | Produced 857 successful outputs across 1715 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 1715 | 1715 | 856 | 0 | **PASS** | Produced 856 successful outputs across 1715 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 853 | 475 | 0 | **PASS** | Produced 475 successful outputs across 853 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1485 | 0 | **PASS** | Produced 1485 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1485 | 8850 | 8850 | 0 | **PASS** | Produced 8850 successful outputs across 8850 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1485 | 1485 | 1115 | 0 | **PASS** | Produced 1115 successful outputs across 1485 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 1485 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1485 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | No | 1485 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 76 | 38 | 0 | 28 | **FAIL** | Activated 38 times but produced no successful outputs; 28 runtime errors were recorded. Evidence: visual.semantic_observation. |
| Entity tracking | No | 2970 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1485 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1772 | 287 | 287 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, learning.persistent_memory. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1485 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1485 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 298 | 298 | 298 | 0 | **PASS** | Produced 298 successful outputs across 298 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 10334 | 84 | 1 | 0 | **PASS** | Produced 1 successful outputs across 84 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1485 | 1484 | 1484 | 0 | **PASS** | Produced 1484 successful outputs across 1484 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1485 | 1484 | 1484 | 0 | **PASS** | Produced 1484 successful outputs across 1484 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1484 | 1484 | 0 | 0 | **FAIL** | Activated 1484 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1485 | 1484 | 1467 | 0 | **PASS** | Produced 1467 successful outputs across 1484 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 1 | 2 | 1 | 1 | **PASS** | Produced 1 successful outputs across 2 activations; 1 runtime errors were recorded. Evidence: gamescaling.navigation_arbitration, spatial.world_state. |
| Verified route-step execution feedback | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1485 | 1484 | 1484 | 0 | **PASS** | Produced 1484 successful outputs across 1484 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2969 | 459 | 459 | 0 | **PASS** | Produced 459 successful outputs across 459 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2969 | 191 | 191 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1485 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 2183 | 2183 | 1091 | 0 | **PASS** | Produced 1091 successful outputs across 2183 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 2183 | 2183 | 1090 | 0 | **PASS** | Produced 1090 successful outputs across 2183 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 1086 | 700 | 0 | **PASS** | Produced 700 successful outputs across 1086 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 0 | **PASS** | Produced 1499 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1499 | 1328 | 1328 | 0 | **PASS** | Produced 1328 successful outputs across 1328 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1499 | 1499 | 154 | 0 | **PASS** | Produced 154 successful outputs across 1499 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 76 | 38 | 0 | 0 | **FAIL** | Activated 38 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: visual.semantic_observation. |
| Entity tracking | No | 2998 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1536 | 37 | 37 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, learning.persistent_memory. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 2826 | 87 | 0 | 0 | **FAIL** | Activated 87 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1499 | 1498 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1499 | 1498 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1498 | 1498 | 0 | 0 | **FAIL** | Activated 1498 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1499 | 1498 | 1491 | 0 | **PASS** | Produced 1491 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Verified route-step execution feedback | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1499 | 1498 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2997 | 1494 | 1494 | 0 | **PASS** | Produced 1494 successful outputs across 1494 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 2997 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 4555 | 4555 | 2277 | 0 | **PASS** | Produced 2277 successful outputs across 4555 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 4555 | 4555 | 2275 | 0 | **PASS** | Produced 2275 successful outputs across 4555 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 2277 | 63 | 0 | **PASS** | Produced 63 successful outputs across 2277 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
