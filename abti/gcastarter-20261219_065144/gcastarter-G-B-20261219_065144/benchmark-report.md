# Benchmark Report

## Configuration

- Validity: **invalid**
- Version / run: `V1.2.6-GCA-Starter` / `gcastarter-20261219_065144`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `gcastarter` / `strategic`
- Artifact profile: `lean`
- Model: `Qwen/Qwen3.5-0.8B` / `None`; backend `OpenAI-compatible vLLM GameScaling API`
- Source revision: `fcc6f7da89e4f10699084ad2f3691f5aa1259abe`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 820 | 0.1423611111111111 | 300.0 | 381 | 0 | 0 |
| blarglike | complete | 2 | 0.0011098779134295228 | 300.0 | 692 | 0 | 0 |
| cavebots | complete | 95 | 0.15833333333333333 | 300.0 | 640 | 0 | 0 |
| off_line | complete | 82 | 0.10499359795134443 | 300.0 | 757 | 0 | 1 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.1016994800773046 | 0.1016994800773046 | 0.1016994800773046 | 0.1016994800773046 | None |
| asteroid_capitalist | raw_score | 1 | 820.0 | 820.0 | 820.0 | 820.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.1423611111111111 | 0.1423611111111111 | 0.1423611111111111 | 0.1423611111111111 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 95.0 | 95.0 | 95.0 | 95.0 | None |
| cavebots | normalized_score | 1 | 0.15833333333333333 | 0.15833333333333333 | 0.15833333333333333 | 0.15833333333333333 | None |
| off_line | raw_score | 1 | 82.0 | 82.0 | 82.0 | 82.0 | None |
| off_line | normalized_score | 1 | 0.10499359795134443 | 0.10499359795134443 | 0.10499359795134443 | 0.10499359795134443 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"unknown": 299.40000000000003}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.40000000000003`
- longest_lifecycle_without_input_s: `0.20000000000004547`
- cpu_suppressed_by_lifecycle: `377`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 350.0, "time_s": 234.2, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `21437`
- held_input_control_s: `2512.6`
- dispatch_rate_hz: `71.59986639946558`
- dispatched_actions: `377`
- completed_actions: `1158`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"unknown": 299.59999999999997}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.39999999999999947`
- cpu_suppressed_by_lifecycle: `547`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `3`
- score_resets: `[{"from": 2.0, "time_s": 100.4, "to": 0.0}, {"from": 2.0, "time_s": 197.4, "to": 0.0}, {"from": 2.0, "time_s": 297.4, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `7000`
- held_input_control_s: `2649.6`
- dispatch_rate_hz: `23.364485981308412`
- dispatched_actions: `546`
- completed_actions: `1175`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"unknown": 299.40000000000003}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.40000000000003`
- longest_lifecycle_without_input_s: `0.20000000000004547`
- cpu_suppressed_by_lifecycle: `570`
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
- physical_inputs: `5771`
- held_input_control_s: `3719.6`
- dispatch_rate_hz: `19.275217100868403`
- dispatched_actions: `569`
- completed_actions: `1155`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"unknown": 299.40000000000003}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.40000000000003`
- longest_lifecycle_without_input_s: `0.20000000000004547`
- cpu_suppressed_by_lifecycle: `594`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `28`
- score_resets: `[{"from": 47.0, "time_s": 16.4, "to": 3.0}, {"from": 17.0, "time_s": 21.4, "to": 5.0}, {"from": 35.0, "time_s": 30.4, "to": 2.0}, {"from": 15.0, "time_s": 36.4, "to": 2.0}, {"from": 21.0, "time_s": 43.4, "to": 2.0}, {"from": 3.0, "time_s": 49.4, "to": 2.0}, {"from": 26.0, "time_s": 73.4, "to": 3.0}, {"from": 23.0, "time_s": 80.4, "to": 0.0}, {"from": 12.0, "time_s": 94.4, "to": 2.0}, {"from": 7.0, "time_s": 108.4, "to": 5.0}, {"from": 82.0, "time_s": 126.4, "to": 2.0}, {"from": 3.0, "time_s": 131.4, "to": 1.0}, {"from": 1.0, "time_s": 135.4, "to": 0.0}, {"from": 7.0, "time_s": 159.4, "to": 2.0}, {"from": 2.0, "time_s": 164.4, "to": 1.0}, {"from": 7.0, "time_s": 191.4, "to": 2.0}, {"from": 2.0, "time_s": 196.4, "to": 1.0}, {"from": 13.0, "time_s": 216.4, "to": 1.0}, {"from": 7.0, "time_s": 234.4, "to": 2.0}, {"from": 4.0, "time_s": 247.4, "to": 2.0}, {"from": 7.0, "time_s": 261.4, "to": 1.0}, {"from": 23.0, "time_s": 266.4, "to": 1.0}, {"from": 2.0, "time_s": 270.4, "to": 1.0}, {"from": 7.0, "time_s": 274.4, "to": 5.0}, {"from": 7.0, "time_s": 277.4, "to": 5.0}, {"from": 7.0, "time_s": 280.4, "to": 4.0}, {"from": 7.0, "time_s": 283.4, "to": 3.0}, {"from": 7.0, "time_s": 288.4, "to": 1.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `12293`
- held_input_control_s: `2347.6`
- dispatch_rate_hz: `41.05878423513693`
- dispatched_actions: `594`
- completed_actions: `963`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.1016994800773046**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5993, "mean": 0.151791, "p95": 0.1749}, "adapter_observation_materialization_latency_s": {"count": 5993, "mean": 0.009482, "p95": 0.015461}, "browser_capture_latency_s": {"count": 0, "mean": null, "p95": null}, "browser_frame_age_s": {"count": 5993, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 5993, "mean": 0.015077, "p95": 0.0246}, "lumine_image_preparation_latency_s": {"count": 0, "mean": null, "p95": null}, "observation_to_action_latency_s": {"count": 5993, "mean": 0.073457, "p95": 0.1021}, "official_observation_delivery_latency_s": {"count": 5993, "mean": 0.05838, "p95": 0.0786}, "screenshot_capture_latency_s": {"count": 5993, "mean": 0.05838, "p95": 0.0786}, "screenshot_persistence_latency_s": {"count": 0, "mean": null, "p95": null}}` |
| effective_actions | `2027` |
| effective_actions_per_s | `1.689167` |
| model_calls | `2470` |
| tokens | `{"completion_tokens": 183017, "prompt_tokens": 18904382, "total_tokens": 19087399}` |
| execution_errors | `0` |
| decision_timeouts | `1` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"gamescaling": 381}` |
| asteroid_capitalist strategic request outcomes | `{"gamescaling": {"completed": 362, "completed_empty": 19}}` |
| blarglike strategic request types | `{"gamescaling": 692}` |
| blarglike strategic request outcomes | `{"gamescaling": {"completed": 415, "completed_empty": 276, "failed": 1}}` |
| cavebots strategic request types | `{"gamescaling": 640}` |
| cavebots strategic request outcomes | `{"gamescaling": {"completed": 458, "completed_empty": 182}}` |
| off_line strategic request types | `{"gamescaling": 757}` |
| off_line strategic request outcomes | `{"gamescaling": {"completed": 714, "completed_empty": 43}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V1.2.6-GCA-Starter | 300.0 | 300.0 | invalid_current_configuration | False | 0.1785444897922891 | -0.0768450097149845 |
| V10.2 | 300.0 | 300.0 | invalid_current_configuration | False | 0.7510210156138853 | -0.6493215355365808 |

This benchmark is preserved as historical diagnostic evidence and excluded from controlled comparisons.

## Capability Health Summary

Catalogue v1; 4 episodes and 94645 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 5993 | 2 | **PASS** | Produced 5993 successful outputs across 4 activations; 2 runtime errors were recorded. Evidence: episode.started, gamescaling.inference_attempt, model.response, observation.available. |
| CPU exploration and action execution | Yes | 5989 | 46501 | 46501 | 2 | **PASS** | Produced 46501 successful outputs across 46501 activations; 2 runtime errors were recorded. Evidence: agent.decision, gamescaling.inference_attempt, input.dispatched, model.response. |
| Visual capture and processing | Yes | 5993 | 5993 | 2323 | 2 | **PASS** | Produced 2323 successful outputs across 5993 activations; 2 runtime errors were recorded. Evidence: gamescaling.inference_attempt, model.response, observation.available. |
| Lifecycle recognition and recovery | No | 5993 | 0 | 0 | 2 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.inference_attempt, model.response, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 5989 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5989 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 11982 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 11982 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 5989 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5989 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 5989 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5989 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 5989 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 5989 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 1204 | 1204 | 1204 | 0 | **PASS** | Produced 1204 successful outputs across 1204 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 46501 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 5993 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 5993 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 5993 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Verified route-step execution feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 5993 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion estimation and confirmed movement-effect learning | No | 5993 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 5993 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 5989 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | No | 4940 | 4940 | 2469 | 1 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | No | 4940 | 4940 | 2469 | 1 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | No | 0 | 5989 | 1086 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.arbitration. |
| Structured JSON actions from the Qwen Starter inference endpoint | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Fresh grounded Qwen actions selected over the GCA Starter explorer | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Confirmed screenshot and executed-action history sent to Qwen | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous proposals from the configured GCA Starter inference backend | Yes | 4940 | 4940 | 2469 | 1 | **PASS** | Produced 2469 successful outputs across 4940 activations; 1 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Fresh grounded GCA Starter model proposals selected over the CPU explorer | Yes | 1086 | 1086 | 1086 | 0 | **PASS** | Produced 1086 successful outputs across 1086 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |
| Confirmed screenshot and action history sent to the GCA Starter model backend | Yes | 4940 | 4940 | 2469 | 1 | **PASS** | Produced 2469 successful outputs across 4940 activations; 1 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Opt-in score-driven GCA Starter strategy selection | Yes | 240 | 240 | 240 | 0 | **PASS** | Produced 240 successful outputs across 240 activations; 0 runtime errors were recorded. Evidence: gcastarter.adaptive_strategy. |
| Asynchronous visible-score extraction and strategy reward feedback | Yes | 1504 | 752 | 675 | 0 | **PASS** | Produced 675 successful outputs across 752 activations; 0 runtime errors were recorded. Evidence: gcastarter.score_observation. |
| Optional correlated GCA Starter debug evidence capture | No | 4 | 4 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gcastarter.debug_evidence. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 0 | **PASS** | Produced 1499 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1498 | 21437 | 21437 | 0 | **PASS** | Produced 21437 successful outputs across 21437 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1499 | 1499 | 437 | 0 | **PASS** | Produced 437 successful outputs across 1499 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2997 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2997 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 21437 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Verified route-step execution feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion estimation and confirmed movement-effect learning | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | No | 762 | 762 | 381 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | No | 762 | 762 | 381 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | No | 0 | 1498 | 188 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.arbitration. |
| Structured JSON actions from the Qwen Starter inference endpoint | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Fresh grounded Qwen actions selected over the GCA Starter explorer | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Confirmed screenshot and executed-action history sent to Qwen | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous proposals from the configured GCA Starter inference backend | Yes | 762 | 762 | 381 | 0 | **PASS** | Produced 381 successful outputs across 762 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Fresh grounded GCA Starter model proposals selected over the CPU explorer | Yes | 188 | 188 | 188 | 0 | **PASS** | Produced 188 successful outputs across 188 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |
| Confirmed screenshot and action history sent to the GCA Starter model backend | Yes | 762 | 762 | 381 | 0 | **PASS** | Produced 381 successful outputs across 762 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Opt-in score-driven GCA Starter strategy selection | Yes | 60 | 60 | 60 | 0 | **PASS** | Produced 60 successful outputs across 60 activations; 0 runtime errors were recorded. Evidence: gcastarter.adaptive_strategy. |
| Asynchronous visible-score extraction and strategy reward feedback | Yes | 376 | 188 | 169 | 0 | **PASS** | Produced 169 successful outputs across 188 activations; 0 runtime errors were recorded. Evidence: gcastarter.score_observation. |
| Optional correlated GCA Starter debug evidence capture | No | 1 | 1 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gcastarter.debug_evidence. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1498 | 2 | **PASS** | Produced 1498 successful outputs across 1 activations; 2 runtime errors were recorded. Evidence: episode.started, gamescaling.inference_attempt, model.response, observation.available. |
| CPU exploration and action execution | Yes | 1498 | 7000 | 7000 | 2 | **PASS** | Produced 7000 successful outputs across 7000 activations; 2 runtime errors were recorded. Evidence: agent.decision, gamescaling.inference_attempt, input.dispatched, model.response. |
| Visual capture and processing | Yes | 1498 | 1498 | 605 | 2 | **PASS** | Produced 605 successful outputs across 1498 activations; 2 runtime errors were recorded. Evidence: gamescaling.inference_attempt, model.response, observation.available. |
| Lifecycle recognition and recovery | No | 1498 | 0 | 0 | 2 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.inference_attempt, model.response, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2996 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 7000 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Verified route-step execution feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion estimation and confirmed movement-effect learning | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | No | 1384 | 1384 | 691 | 1 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | No | 1384 | 1384 | 691 | 1 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | No | 0 | 1498 | 232 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.arbitration. |
| Structured JSON actions from the Qwen Starter inference endpoint | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Fresh grounded Qwen actions selected over the GCA Starter explorer | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Confirmed screenshot and executed-action history sent to Qwen | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous proposals from the configured GCA Starter inference backend | Yes | 1384 | 1384 | 691 | 1 | **PASS** | Produced 691 successful outputs across 1384 activations; 1 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Fresh grounded GCA Starter model proposals selected over the CPU explorer | Yes | 232 | 232 | 232 | 0 | **PASS** | Produced 232 successful outputs across 232 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |
| Confirmed screenshot and action history sent to the GCA Starter model backend | Yes | 1384 | 1384 | 691 | 1 | **PASS** | Produced 691 successful outputs across 1384 activations; 1 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Opt-in score-driven GCA Starter strategy selection | Yes | 60 | 60 | 60 | 0 | **PASS** | Produced 60 successful outputs across 60 activations; 0 runtime errors were recorded. Evidence: gcastarter.adaptive_strategy. |
| Asynchronous visible-score extraction and strategy reward feedback | Yes | 376 | 188 | 184 | 0 | **PASS** | Produced 184 successful outputs across 188 activations; 0 runtime errors were recorded. Evidence: gcastarter.score_observation. |
| Optional correlated GCA Starter debug evidence capture | No | 1 | 1 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gcastarter.debug_evidence. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1497 | 5771 | 5771 | 0 | **PASS** | Produced 5771 successful outputs across 5771 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1498 | 1498 | 628 | 0 | **PASS** | Produced 628 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1497 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1497 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2995 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2995 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 1497 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1497 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 1497 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1497 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 1497 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1497 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 5771 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Verified route-step execution feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion estimation and confirmed movement-effect learning | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1497 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | No | 1280 | 1280 | 640 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | No | 1280 | 1280 | 640 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | No | 0 | 1497 | 280 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.arbitration. |
| Structured JSON actions from the Qwen Starter inference endpoint | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Fresh grounded Qwen actions selected over the GCA Starter explorer | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Confirmed screenshot and executed-action history sent to Qwen | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous proposals from the configured GCA Starter inference backend | Yes | 1280 | 1280 | 640 | 0 | **PASS** | Produced 640 successful outputs across 1280 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Fresh grounded GCA Starter model proposals selected over the CPU explorer | Yes | 280 | 280 | 280 | 0 | **PASS** | Produced 280 successful outputs across 280 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |
| Confirmed screenshot and action history sent to the GCA Starter model backend | Yes | 1280 | 1280 | 640 | 0 | **PASS** | Produced 640 successful outputs across 1280 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Opt-in score-driven GCA Starter strategy selection | Yes | 60 | 60 | 60 | 0 | **PASS** | Produced 60 successful outputs across 60 activations; 0 runtime errors were recorded. Evidence: gcastarter.adaptive_strategy. |
| Asynchronous visible-score extraction and strategy reward feedback | Yes | 376 | 188 | 137 | 0 | **PASS** | Produced 137 successful outputs across 188 activations; 0 runtime errors were recorded. Evidence: gcastarter.score_observation. |
| Optional correlated GCA Starter debug evidence capture | No | 1 | 1 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gcastarter.debug_evidence. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1496 | 12293 | 12293 | 0 | **PASS** | Produced 12293 successful outputs across 12293 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1498 | 1498 | 653 | 0 | **PASS** | Produced 653 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1496 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1496 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2994 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2994 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 1496 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1496 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 1496 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1496 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 1496 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1496 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 12293 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Verified route-step execution feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion estimation and confirmed movement-effect learning | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1496 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | No | 1514 | 1514 | 757 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | No | 1514 | 1514 | 757 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | No | 0 | 1496 | 386 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gamescaling.arbitration. |
| Structured JSON actions from the Qwen Starter inference endpoint | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Fresh grounded Qwen actions selected over the GCA Starter explorer | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Confirmed screenshot and executed-action history sent to Qwen | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous proposals from the configured GCA Starter inference backend | Yes | 1514 | 1514 | 757 | 0 | **PASS** | Produced 757 successful outputs across 1514 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Fresh grounded GCA Starter model proposals selected over the CPU explorer | Yes | 386 | 386 | 386 | 0 | **PASS** | Produced 386 successful outputs across 386 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |
| Confirmed screenshot and action history sent to the GCA Starter model backend | Yes | 1514 | 1514 | 757 | 0 | **PASS** | Produced 757 successful outputs across 1514 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Opt-in score-driven GCA Starter strategy selection | Yes | 60 | 60 | 60 | 0 | **PASS** | Produced 60 successful outputs across 60 activations; 0 runtime errors were recorded. Evidence: gcastarter.adaptive_strategy. |
| Asynchronous visible-score extraction and strategy reward feedback | Yes | 376 | 188 | 185 | 0 | **PASS** | Produced 185 successful outputs across 188 activations; 0 runtime errors were recorded. Evidence: gcastarter.score_observation. |
| Optional correlated GCA Starter debug evidence capture | No | 1 | 1 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gcastarter.debug_evidence. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
