# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.109-gcastarter-gamescaling` / `gcastarter-20261217T085315Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `gcastarter` / `strategic`
- Artifact profile: `lean`
- Model: `gamescaling` / `None`; backend `OpenAI-compatible vLLM GameScaling API`
- Source revision: `0950625c6f07fb71396d2e847ba06e8ff635932e`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 90 | 0.015625 | 300.0 | 408 | 0 | 0 |
| blarglike | complete | 2 | 0.0011098779134295228 | 300.0 | 650 | 0 | 0 |
| cavebots | complete | 129 | 0.215 | 300.0 | 706 | 0 | 0 |
| off_line | complete | 42 | 0.05377720870678617 | 300.0 | 1349 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.07137802165505393 | 0.07137802165505393 | 0.07137802165505393 | 0.07137802165505393 | None |
| asteroid_capitalist | raw_score | 1 | 90.0 | 90.0 | 90.0 | 90.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.015625 | 0.015625 | 0.015625 | 0.015625 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 129.0 | 129.0 | 129.0 | 129.0 | None |
| cavebots | normalized_score | 1 | 0.215 | 0.215 | 0.215 | 0.215 | None |
| off_line | raw_score | 1 | 42.0 | 42.0 | 42.0 | 42.0 | None |
| off_line | normalized_score | 1 | 0.05377720870678617 | 0.05377720870678617 | 0.05377720870678617 | 0.05377720870678617 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"unknown": 299.59999999999997}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.20000000000004547`
- cpu_suppressed_by_lifecycle: `493`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 70.0, "time_s": 248.2, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `4591`
- held_input_control_s: `2646.8`
- dispatch_rate_hz: `15.323765020026704`
- dispatched_actions: `439`
- completed_actions: `1037`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"unknown": 299.59999999999997}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.20000000000004547`
- cpu_suppressed_by_lifecycle: `591`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `8`
- score_resets: `[{"from": 1.0, "time_s": 34.2, "to": 0.0}, {"from": 1.0, "time_s": 62.2, "to": 0.0}, {"from": 1.0, "time_s": 93.2, "to": 0.0}, {"from": 2.0, "time_s": 135.2, "to": 0.0}, {"from": 1.0, "time_s": 162.2, "to": 0.0}, {"from": 1.0, "time_s": 212.2, "to": 0.0}, {"from": 1.0, "time_s": 253.2, "to": 0.0}, {"from": 1.0, "time_s": 282.2, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `8334`
- held_input_control_s: `2653.0`
- dispatch_rate_hz: `27.817089452603476`
- dispatched_actions: `556`
- completed_actions: `990`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"unknown": 299.59999999999997}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.4000000000000341`
- cpu_suppressed_by_lifecycle: `578`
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
- physical_inputs: `3750`
- held_input_control_s: `4440.8`
- dispatch_rate_hz: `12.51668891855808`
- dispatched_actions: `448`
- completed_actions: `1020`
- cancelled_actions: `2`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"unknown": 299.59999999999997}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `1.0`
- cpu_suppressed_by_lifecycle: `930`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `21`
- score_resets: `[{"from": 13.0, "time_s": 26.2, "to": 5.0}, {"from": 9.0, "time_s": 45.2, "to": 5.0}, {"from": 17.0, "time_s": 57.2, "to": 4.0}, {"from": 20.0, "time_s": 62.2, "to": 1.0}, {"from": 8.0, "time_s": 96.2, "to": 1.0}, {"from": 9.0, "time_s": 104.2, "to": 3.0}, {"from": 9.0, "time_s": 116.2, "to": 4.0}, {"from": 12.0, "time_s": 126.2, "to": 2.0}, {"from": 9.0, "time_s": 144.2, "to": 2.0}, {"from": 6.0, "time_s": 159.2, "to": 3.0}, {"from": 42.0, "time_s": 168.2, "to": 0.0}, {"from": 17.0, "time_s": 194.2, "to": 1.0}, {"from": 5.0, "time_s": 206.2, "to": 3.0}, {"from": 34.0, "time_s": 214.2, "to": 1.0}, {"from": 17.0, "time_s": 222.2, "to": 1.0}, {"from": 2.0, "time_s": 244.2, "to": 1.0}, {"from": 5.0, "time_s": 252.2, "to": 3.0}, {"from": 8.0, "time_s": 261.2, "to": 2.0}, {"from": 8.0, "time_s": 278.2, "to": 4.0}, {"from": 8.0, "time_s": 285.2, "to": 2.0}, {"from": 36.0, "time_s": 299.2, "to": 5.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `13546`
- held_input_control_s: `2342.4`
- dispatch_rate_hz: `45.213618157543394`
- dispatched_actions: `848`
- completed_actions: `636`
- cancelled_actions: `39`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.07137802165505393**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5996, "mean": 0.138314, "p95": 0.1662}, "adapter_observation_materialization_latency_s": {"count": 5996, "mean": 0.012937, "p95": 0.021127}, "browser_capture_latency_s": {"count": 0, "mean": null, "p95": null}, "browser_frame_age_s": {"count": 5996, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 5996, "mean": 0.022344, "p95": 0.0342}, "lumine_image_preparation_latency_s": {"count": 0, "mean": null, "p95": null}, "observation_to_action_latency_s": {"count": 5996, "mean": 0.079379, "p95": 0.1117}, "official_observation_delivery_latency_s": {"count": 5996, "mean": 0.057035, "p95": 0.0792}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.057035, "p95": 0.0792}, "screenshot_persistence_latency_s": {"count": 0, "mean": null, "p95": null}}` |
| effective_actions | `3683` |
| effective_actions_per_s | `3.069167` |
| model_calls | `3113` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"gamescaling": 408}` |
| asteroid_capitalist strategic request outcomes | `{"gamescaling": {"completed": 224, "completed_empty": 184}}` |
| blarglike strategic request types | `{"gamescaling": 650}` |
| blarglike strategic request outcomes | `{"gamescaling": {"completed": 433, "completed_empty": 217}}` |
| cavebots strategic request types | `{"gamescaling": 706}` |
| cavebots strategic request outcomes | `{"gamescaling": {"completed": 380, "completed_empty": 326}}` |
| off_line strategic request types | `{"gamescaling": 1349}` |
| off_line strategic request outcomes | `{"gamescaling": {"completed": 993, "completed_empty": 356}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.96-gamescaling-direct-fresh-proposals | 300.0 | 300.0 | historical_context | False | 0.04820165257173824 | 0.02317636908331569 |
| V10.2 | 300.0 | 300.0 | historical_context | False | 0.7510210156138853 | -0.6796429939588314 |

## Capability Health Summary

Catalogue v1; 4 episodes and 83386 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 5996 | 0 | **PASS** | Produced 5996 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 5996 | 30221 | 30221 | 0 | **PASS** | Produced 30221 successful outputs across 30221 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 5996 | 5996 | 2528 | 0 | **PASS** | Produced 2528 successful outputs across 5996 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 5996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5996 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | Yes | 5996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5996 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 11992 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 11992 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 5996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5996 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 5996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5996 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 5996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 5996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 1204 | 1204 | 1204 | 0 | **PASS** | Produced 1204 successful outputs across 1204 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 30221 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 5996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 5996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 5996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 5996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 5996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 5996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 5996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 6226 | 6226 | 3113 | 0 | **PASS** | Produced 3113 successful outputs across 6226 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 6226 | 6226 | 3109 | 0 | **PASS** | Produced 3109 successful outputs across 6226 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 5996 | 1689 | 0 | **PASS** | Produced 1689 successful outputs across 5996 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 0 | **PASS** | Produced 1499 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1499 | 4591 | 4591 | 0 | **PASS** | Produced 4591 successful outputs across 4591 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1499 | 1499 | 499 | 0 | **PASS** | Produced 499 successful outputs across 1499 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2998 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2998 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 4591 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 816 | 816 | 408 | 0 | **PASS** | Produced 408 successful outputs across 816 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 816 | 816 | 407 | 0 | **PASS** | Produced 407 successful outputs across 816 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 1499 | 207 | 0 | **PASS** | Produced 207 successful outputs across 1499 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 0 | **PASS** | Produced 1499 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1499 | 8334 | 8334 | 0 | **PASS** | Produced 8334 successful outputs across 8334 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1499 | 1499 | 615 | 0 | **PASS** | Produced 615 successful outputs across 1499 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2998 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2998 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 8334 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 1300 | 1300 | 650 | 0 | **PASS** | Produced 650 successful outputs across 1300 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 1300 | 1300 | 649 | 0 | **PASS** | Produced 649 successful outputs across 1300 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 1499 | 356 | 0 | **PASS** | Produced 356 successful outputs across 1499 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 0 | **PASS** | Produced 1499 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1499 | 3750 | 3750 | 0 | **PASS** | Produced 3750 successful outputs across 3750 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1499 | 1499 | 508 | 0 | **PASS** | Produced 508 successful outputs across 1499 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2998 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2998 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 3750 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 1412 | 1412 | 706 | 0 | **PASS** | Produced 706 successful outputs across 1412 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 1412 | 1412 | 705 | 0 | **PASS** | Produced 705 successful outputs across 1412 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 1499 | 326 | 0 | **PASS** | Produced 326 successful outputs across 1499 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 0 | **PASS** | Produced 1499 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1499 | 13546 | 13546 | 0 | **PASS** | Produced 13546 successful outputs across 13546 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1499 | 1499 | 906 | 0 | **PASS** | Produced 906 successful outputs across 1499 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2998 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2998 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 13546 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 2698 | 2698 | 1349 | 0 | **PASS** | Produced 1349 successful outputs across 2698 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 2698 | 2698 | 1348 | 0 | **PASS** | Produced 1348 successful outputs across 2698 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 1499 | 800 | 0 | **PASS** | Produced 800 successful outputs across 1499 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
