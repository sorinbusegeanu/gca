# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.67-lumine2` / `lumine2_four_games_180_seed67_gameprompts_01`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `180.0s` / `1` / `67` / `True`
- Execution profile: `lumine2` / `strategic`
- Artifact profile: `diagnostic`
- Model: `Lumine2-EN` / `None`; backend `official Lumine 2 HTTP API`
- Source revision: `0c83c3ab296790764c43e7ddd7b5257d5e20090e`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 140 | 0.024305555555555556 | 180.0 | 362 | 0 | 168 |
| blarglike | complete | 1 | 0.0 | 180.0 | 422 | 0 | 48 |
| cavebots | complete | 90 | 0.15 | 180.0 | 406 | 0 | 84 |
| off_line | complete | 61 | 0.07810499359795134 | 180.0 | 822 | 0 | 22 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.06310263728837673 | 0.06310263728837673 | 0.06310263728837673 | 0.06310263728837673 | None |
| asteroid_capitalist | raw_score | 1 | 140.0 | 140.0 | 140.0 | 140.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.024305555555555556 | 0.024305555555555556 | 0.024305555555555556 | 0.024305555555555556 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 90.0 | 90.0 | 90.0 | 90.0 | None |
| cavebots | normalized_score | 1 | 0.15 | 0.15 | 0.15 | 0.15 | None |
| off_line | raw_score | 1 | 61.0 | 61.0 | 61.0 | 61.0 | None |
| off_line | normalized_score | 1 | 0.07810499359795134 | 0.07810499359795134 | 0.07810499359795134 | 0.07810499359795134 | None |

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
- score_reset_count: `1`
- score_resets: `[{"from": 140.0, "time_s": 146.0, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `10968`
- held_input_control_s: `810.4`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `409`
- completed_actions: `154`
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
- physical_inputs: `559`
- held_input_control_s: `622.4000000000001`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `41`
- completed_actions: `10`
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
- physical_inputs: `123`
- held_input_control_s: `58.400000000000006`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `15`
- completed_actions: `0`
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
- score_reset_count: `14`
- score_resets: `[{"from": 46.0, "time_s": 25.2, "to": 5.0}, {"from": 46.0, "time_s": 38.6, "to": 5.0}, {"from": 46.0, "time_s": 50.0, "to": 2.0}, {"from": 46.0, "time_s": 62.8, "to": 2.0}, {"from": 46.0, "time_s": 74.4, "to": 6.0}, {"from": 46.0, "time_s": 88.8, "to": 1.0}, {"from": 46.0, "time_s": 99.2, "to": 3.0}, {"from": 46.0, "time_s": 110.6, "to": 2.0}, {"from": 46.0, "time_s": 120.8, "to": 1.0}, {"from": 46.0, "time_s": 132.0, "to": 3.0}, {"from": 46.0, "time_s": 142.2, "to": 5.0}, {"from": 46.0, "time_s": 150.4, "to": 0.0}, {"from": 46.0, "time_s": 161.6, "to": 5.0}, {"from": 61.0, "time_s": 174.0, "to": 1.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `7870`
- held_input_control_s: `534.0000000000001`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `251`
- completed_actions: `6`
- cancelled_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.06310263728837673**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2359, "mean": 0.141143, "p95": 0.2962}, "adapter_observation_materialization_latency_s": {"count": 2285, "mean": 0.000156, "p95": 0.000327}, "browser_capture_latency_s": {"count": 2285, "mean": 0.024819, "p95": 0.048519}, "browser_frame_age_s": {"count": 2285, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 2359, "mean": 0.137144, "p95": 0.2044}, "lumine_image_preparation_latency_s": {"count": 2012, "mean": 0.004776, "p95": 0.012191}, "observation_to_action_latency_s": {"count": 2359, "mean": 0.191271, "p95": 0.264}, "official_observation_delivery_latency_s": {"count": 2359, "mean": 0.054127, "p95": 0.0708}, "screenshot_capture_latency_s": {"count": 2359, "mean": 0.054127, "p95": 0.0708}, "screenshot_persistence_latency_s": {"count": 2152, "mean": 0.001426, "p95": 0.004176}}` |
| effective_actions | `175` |
| effective_actions_per_s | `0.243056` |
| model_calls | `2012` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `322` |
| episodes | `4` |
| duration_s | `720.0` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| None selected | N/A | N/A | N/A | N/A | N/A | N/A |

## Capability Health Summary

Catalogue v1; 4 episodes and 37326 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 2285 | 0 | **PASS** | Produced 2285 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | No | 1963 | 0 | 19522 | 0 | **DISABLED** | Configuration disables this capability. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 2285 | 2285 | 685 | 0 | **PASS** | Produced 685 successful outputs across 2285 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | No | 2285 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | No | 1963 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 4248 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1963 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1963 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1963 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1963 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 477 | 477 | 477 | 0 | **PASS** | Produced 477 successful outputs across 477 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 19520 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 2285 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 2285 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 2285 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 2285 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 2285 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 2285 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1963 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 2012 | 2012 | 2012 | 0 | **PASS** | Produced 2012 successful outputs across 2012 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine validated physical input execution | Yes | 549 | 549 | 19520 | 0 | **PASS** | Produced 19520 successful outputs across 549 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 520 | 0 | **PASS** | Produced 520 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | No | 352 | 0 | 10968 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 520 | 520 | 289 | 0 | **PASS** | Produced 289 successful outputs across 520 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | No | 520 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | No | 352 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 872 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 352 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 352 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 352 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 352 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 109 | 109 | 109 | 0 | **PASS** | Produced 109 successful outputs across 109 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 10968 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 520 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 520 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 520 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 520 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 520 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 520 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 352 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 362 | 362 | 362 | 0 | **PASS** | Produced 362 successful outputs across 362 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine validated physical input execution | Yes | 255 | 255 | 10968 | 0 | **PASS** | Produced 10968 successful outputs across 255 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 457 | 0 | **PASS** | Produced 457 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | No | 409 | 0 | 561 | 0 | **DISABLED** | Configuration disables this capability. Evidence: action.execution, agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 457 | 457 | 69 | 0 | **PASS** | Produced 69 successful outputs across 457 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | No | 457 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | No | 409 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 866 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 409 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 409 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 409 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 409 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 97 | 97 | 97 | 0 | **PASS** | Produced 97 successful outputs across 97 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 559 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 457 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 457 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 457 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 457 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 457 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 457 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 409 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 422 | 422 | 422 | 0 | **PASS** | Produced 422 successful outputs across 422 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine validated physical input execution | Yes | 34 | 34 | 559 | 0 | **PASS** | Produced 559 successful outputs across 34 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 481 | 0 | **PASS** | Produced 481 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | No | 397 | 0 | 123 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 481 | 481 | 50 | 0 | **PASS** | Produced 50 successful outputs across 481 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | No | 481 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | No | 397 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 878 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 397 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 397 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 397 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 397 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 100 | 100 | 100 | 0 | **PASS** | Produced 100 successful outputs across 100 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 123 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 481 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 481 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 481 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 481 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 481 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 481 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 397 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 406 | 406 | 406 | 0 | **PASS** | Produced 406 successful outputs across 406 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine validated physical input execution | Yes | 15 | 15 | 123 | 0 | **PASS** | Produced 123 successful outputs across 15 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 827 | 0 | **PASS** | Produced 827 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | No | 805 | 0 | 7870 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 827 | 827 | 277 | 0 | **PASS** | Produced 277 successful outputs across 827 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | No | 827 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | No | 805 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 1632 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 805 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 805 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 805 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 805 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 171 | 171 | 171 | 0 | **PASS** | Produced 171 successful outputs across 171 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 7870 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 827 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 827 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 827 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 827 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 827 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 827 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 805 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 822 | 822 | 822 | 0 | **PASS** | Produced 822 successful outputs across 822 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine validated physical input execution | Yes | 245 | 245 | 7870 | 0 | **PASS** | Produced 7870 successful outputs across 245 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
