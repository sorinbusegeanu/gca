# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.96-gamescaling-direct-fresh-proposals` / `20261217_0753`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `gamescaling` / `strategic`
- Artifact profile: `diagnostic`
- Model: `gamescaling` / `None`; backend `OpenAI-compatible vLLM GameScaling API`
- Source revision: `30f41fc385dca301f4249afe9e273484255425dc`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 0 | 0.0 | 300.0 | 0 | 0 | 0 |
| blarglike | complete | 3 | 0.0022197558268590455 | 300.0 | 0 | 0 | 0 |
| cavebots | complete | 89 | 0.14833333333333334 | 300.0 | 0 | 0 | 0 |
| off_line | complete | 33 | 0.04225352112676056 | 300.0 | 0 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.04820165257173824 | 0.04820165257173824 | 0.04820165257173824 | 0.04820165257173824 | None |
| asteroid_capitalist | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 3.0 | 3.0 | 3.0 | 3.0 | None |
| blarglike | normalized_score | 1 | 0.0022197558268590455 | 0.0022197558268590455 | 0.0022197558268590455 | 0.0022197558268590455 | None |
| cavebots | raw_score | 1 | 89.0 | 89.0 | 89.0 | 89.0 | None |
| cavebots | normalized_score | 1 | 0.14833333333333334 | 0.14833333333333334 | 0.14833333333333334 | 0.14833333333333334 | None |
| off_line | raw_score | 1 | 33.0 | 33.0 | 33.0 | 33.0 | None |
| off_line | normalized_score | 1 | 0.04225352112676056 | 0.04225352112676056 | 0.04225352112676056 | 0.04225352112676056 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"unknown": 299.59999999999997}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.20000000000004547`
- cpu_suppressed_by_lifecycle: `140`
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
- physical_inputs: `140`
- held_input_control_s: `646.6`
- dispatch_rate_hz: `0.4672897196261683`
- dispatched_actions: `140`
- completed_actions: `1496`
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
- cpu_suppressed_by_lifecycle: `393`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `13`
- score_resets: `[{"from": 1.0, "time_s": 18.2, "to": 0.0}, {"from": 1.0, "time_s": 42.2, "to": 0.0}, {"from": 2.0, "time_s": 65.2, "to": 0.0}, {"from": 1.0, "time_s": 89.2, "to": 0.0}, {"from": 1.0, "time_s": 110.2, "to": 0.0}, {"from": 3.0, "time_s": 144.2, "to": 0.0}, {"from": 1.0, "time_s": 165.2, "to": 0.0}, {"from": 1.0, "time_s": 183.2, "to": 0.0}, {"from": 1.0, "time_s": 202.2, "to": 0.0}, {"from": 1.0, "time_s": 225.2, "to": 0.0}, {"from": 1.0, "time_s": 248.2, "to": 0.0}, {"from": 2.0, "time_s": 269.2, "to": 0.0}, {"from": 1.0, "time_s": 292.2, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `9251`
- held_input_control_s: `1475.4`
- dispatch_rate_hz: `30.877837116154875`
- dispatched_actions: `815`
- completed_actions: `1060`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"unknown": 299.59999999999997}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.20000000000004547`
- cpu_suppressed_by_lifecycle: `45`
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
- physical_inputs: `8180`
- held_input_control_s: `2325.0`
- dispatch_rate_hz: `27.303070761014688`
- dispatched_actions: `966`
- completed_actions: `814`
- cancelled_actions: `7`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"unknown": 299.59999999999997}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.20000000000004547`
- cpu_suppressed_by_lifecycle: `421`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `56`
- score_resets: `[{"from": 18.0, "time_s": 5.2, "to": 2.0}, {"from": 7.0, "time_s": 10.2, "to": 3.0}, {"from": 9.0, "time_s": 16.2, "to": 0.0}, {"from": 11.0, "time_s": 29.2, "to": 0.0}, {"from": 13.0, "time_s": 38.2, "to": 1.0}, {"from": 33.0, "time_s": 46.2, "to": 4.0}, {"from": 12.0, "time_s": 51.2, "to": 4.0}, {"from": 32.0, "time_s": 58.2, "to": 2.0}, {"from": 13.0, "time_s": 62.2, "to": 5.0}, {"from": 9.0, "time_s": 66.2, "to": 4.0}, {"from": 17.0, "time_s": 70.2, "to": 3.0}, {"from": 10.0, "time_s": 75.2, "to": 3.0}, {"from": 11.0, "time_s": 80.2, "to": 3.0}, {"from": 10.0, "time_s": 84.2, "to": 0.0}, {"from": 33.0, "time_s": 97.2, "to": 0.0}, {"from": 17.0, "time_s": 107.2, "to": 0.0}, {"from": 33.0, "time_s": 122.2, "to": 5.0}, {"from": 10.0, "time_s": 127.2, "to": 5.0}, {"from": 15.0, "time_s": 131.2, "to": 0.0}, {"from": 12.0, "time_s": 139.2, "to": 2.0}, {"from": 18.0, "time_s": 144.2, "to": 2.0}, {"from": 9.0, "time_s": 148.2, "to": 1.0}, {"from": 10.0, "time_s": 153.2, "to": 5.0}, {"from": 9.0, "time_s": 157.2, "to": 4.0}, {"from": 18.0, "time_s": 162.2, "to": 4.0}, {"from": 9.0, "time_s": 166.2, "to": 3.0}, {"from": 18.0, "time_s": 171.2, "to": 3.0}, {"from": 9.0, "time_s": 175.2, "to": 2.0}, {"from": 10.0, "time_s": 179.2, "to": 1.0}, {"from": 16.0, "time_s": 184.2, "to": 5.0}, {"from": 10.0, "time_s": 188.2, "to": 4.0}, {"from": 9.0, "time_s": 192.2, "to": 3.0}, {"from": 10.0, "time_s": 196.2, "to": 2.0}, {"from": 9.0, "time_s": 200.2, "to": 1.0}, {"from": 10.0, "time_s": 205.2, "to": 5.0}, {"from": 16.0, "time_s": 209.2, "to": 4.0}, {"from": 10.0, "time_s": 213.2, "to": 3.0}, {"from": 16.0, "time_s": 217.2, "to": 2.0}, {"from": 10.0, "time_s": 221.2, "to": 1.0}, {"from": 9.0, "time_s": 226.2, "to": 5.0}, {"from": 18.0, "time_s": 231.2, "to": 5.0}, {"from": 9.0, "time_s": 235.2, "to": 4.0}, {"from": 18.0, "time_s": 240.2, "to": 4.0}, {"from": 16.0, "time_s": 244.2, "to": 3.0}, {"from": 18.0, "time_s": 249.2, "to": 3.0}, {"from": 9.0, "time_s": 253.2, "to": 2.0}, {"from": 18.0, "time_s": 258.2, "to": 2.0}, {"from": 9.0, "time_s": 262.2, "to": 1.0}, {"from": 10.0, "time_s": 267.2, "to": 5.0}, {"from": 9.0, "time_s": 271.2, "to": 4.0}, {"from": 18.0, "time_s": 276.2, "to": 4.0}, {"from": 9.0, "time_s": 280.2, "to": 3.0}, {"from": 18.0, "time_s": 285.2, "to": 3.0}, {"from": 9.0, "time_s": 289.2, "to": 2.0}, {"from": 10.0, "time_s": 293.2, "to": 1.0}, {"from": 16.0, "time_s": 298.2, "to": 5.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `8330`
- held_input_control_s: `1483.8`
- dispatch_rate_hz: `27.803738317757013`
- dispatched_actions: `750`
- completed_actions: `819`
- cancelled_actions: `3`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.04820165257173824**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5996, "mean": 0.141626, "p95": 0.1741}, "adapter_observation_materialization_latency_s": {"count": 5996, "mean": 0.010442, "p95": 0.017186}, "browser_capture_latency_s": {"count": 0, "mean": null, "p95": null}, "browser_frame_age_s": {"count": 5996, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 5996, "mean": 0.016441, "p95": 0.0245}, "lumine_image_preparation_latency_s": {"count": 0, "mean": null, "p95": null}, "observation_to_action_latency_s": {"count": 5996, "mean": 0.07364, "p95": 0.103}, "official_observation_delivery_latency_s": {"count": 5996, "mean": 0.057198, "p95": 0.0807}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.057198, "p95": 0.0807}, "screenshot_persistence_latency_s": {"count": 0, "mean": null, "p95": null}}` |
| effective_actions | `4189` |
| effective_actions_per_s | `3.490833` |
| model_calls | `0` |
| tokens | `{"completion_tokens": 0, "prompt_tokens": 0, "total_tokens": 0}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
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
| V10.2.104-lumine2-cpu-smart-quote-restart-dispatch | 300.0 | 300.0 | controlled_comparison | True | 0.06903570015508921 | -0.020834047583350973 |
| V10.2 | 300.0 | 300.0 | historical_context | False | 0.7510210156138853 | -0.7028193630421471 |

## Capability Health Summary

Catalogue v1; 4 episodes and 66136 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 5996 | 91 | **PASS** | Produced 5996 successful outputs across 4 activations; 91 runtime errors were recorded. Evidence: episode.started, gamescaling.arbitration, gamescaling.inference_attempt, observation.available. |
| CPU exploration and action execution | Yes | 5996 | 25901 | 25901 | 91 | **PASS** | Produced 25901 successful outputs across 25901 activations; 91 runtime errors were recorded. Evidence: agent.decision, gamescaling.arbitration, gamescaling.inference_attempt, input.dispatched. |
| Visual capture and processing | Yes | 5996 | 5996 | 2904 | 91 | **PASS** | Produced 2904 successful outputs across 5996 activations; 91 runtime errors were recorded. Evidence: gamescaling.arbitration, gamescaling.inference_attempt, observation.available. |
| Lifecycle recognition and recovery | Yes | 5996 | 0 | 0 | 91 | **FAIL** | Activated 0 times but produced no successful outputs; 91 runtime errors were recorded. Evidence: gamescaling.arbitration, gamescaling.inference_attempt, observation.available. |
| Strategic LLM scheduling and guidance | No | 5996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 11992 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 5996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 5996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 5996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 5996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 1204 | 1204 | 1204 | 0 | **PASS** | Produced 1204 successful outputs across 1204 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 25901 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 25901 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched. |
| Camera movement estimation and compensation | Yes | 5996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5996 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 5996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5996 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Spatial world modelling and resource-aware navigation | Yes | 5996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5996 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Evidence-bounded frontier exploration | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 5996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5996 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 5996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5996 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 5996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 5996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 3870 | 3870 | 1865 | 46 | **PASS** | Produced 1865 successful outputs across 3870 activations; 46 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 3870 | 3870 | 1865 | 46 | **PASS** | Produced 1865 successful outputs across 3870 activations; 46 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 1876 | 1333 | 0 | **PASS** | Produced 1333 successful outputs across 1876 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 0 | **PASS** | Produced 1499 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1499 | 140 | 140 | 0 | **PASS** | Produced 140 successful outputs across 140 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1499 | 1499 | 200 | 0 | **PASS** | Produced 200 successful outputs across 1499 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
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
| Grounded player identity and fresh position | Yes | 140 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 140 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched. |
| Camera movement estimation and compensation | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Spatial world modelling and resource-aware navigation | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Evidence-bounded frontier exploration | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 4 | 4 | 1 | 0 | **PASS** | Produced 1 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 4 | 4 | 1 | 0 | **PASS** | Produced 1 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 0 | **PASS** | Produced 1499 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1499 | 9251 | 9251 | 0 | **PASS** | Produced 9251 successful outputs across 9251 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1499 | 1499 | 873 | 0 | **PASS** | Produced 873 successful outputs across 1499 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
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
| Grounded player identity and fresh position | Yes | 9251 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 9251 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched. |
| Camera movement estimation and compensation | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Spatial world modelling and resource-aware navigation | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Evidence-bounded frontier exploration | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 1103 | 1103 | 548 | 0 | **PASS** | Produced 548 successful outputs across 1103 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 1103 | 1103 | 548 | 0 | **PASS** | Produced 548 successful outputs across 1103 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 541 | 423 | 0 | **PASS** | Produced 423 successful outputs across 541 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 0 | **PASS** | Produced 1499 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1499 | 8180 | 8180 | 0 | **PASS** | Produced 8180 successful outputs across 8180 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1499 | 1499 | 1023 | 0 | **PASS** | Produced 1023 successful outputs across 1499 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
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
| Grounded player identity and fresh position | Yes | 8180 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 8180 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched. |
| Camera movement estimation and compensation | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Spatial world modelling and resource-aware navigation | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Evidence-bounded frontier exploration | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 1676 | 1676 | 838 | 0 | **PASS** | Produced 838 successful outputs across 1676 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 1676 | 1676 | 838 | 0 | **PASS** | Produced 838 successful outputs across 1676 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 837 | 580 | 0 | **PASS** | Produced 580 successful outputs across 837 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 91 | **PASS** | Produced 1499 successful outputs across 1 activations; 91 runtime errors were recorded. Evidence: episode.started, gamescaling.arbitration, gamescaling.inference_attempt, observation.available. |
| CPU exploration and action execution | Yes | 1499 | 8330 | 8330 | 91 | **PASS** | Produced 8330 successful outputs across 8330 activations; 91 runtime errors were recorded. Evidence: agent.decision, gamescaling.arbitration, gamescaling.inference_attempt, input.dispatched. |
| Visual capture and processing | Yes | 1499 | 1499 | 808 | 91 | **PASS** | Produced 808 successful outputs across 1499 activations; 91 runtime errors were recorded. Evidence: gamescaling.arbitration, gamescaling.inference_attempt, observation.available. |
| Lifecycle recognition and recovery | Yes | 1499 | 0 | 0 | 91 | **FAIL** | Activated 0 times but produced no successful outputs; 91 runtime errors were recorded. Evidence: gamescaling.arbitration, gamescaling.inference_attempt, observation.available. |
| Strategic LLM scheduling and guidance | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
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
| Grounded player identity and fresh position | Yes | 8330 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 8330 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched. |
| Camera movement estimation and compensation | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Spatial world modelling and resource-aware navigation | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Evidence-bounded frontier exploration | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 1087 | 1087 | 478 | 46 | **PASS** | Produced 478 successful outputs across 1087 activations; 46 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 1087 | 1087 | 478 | 46 | **PASS** | Produced 478 successful outputs across 1087 activations; 46 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 498 | 330 | 0 | **PASS** | Produced 330 successful outputs across 498 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
