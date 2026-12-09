# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.60` / `20261209_1038`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `120.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `c600027563c4d40bc56c9a8be61e29740460e6ca`
- Tactical inference: enabled; model `Qwen/Qwen3.5-0.8B`; backend `http_chat`; precision `bfloat16`; thinking `off`; timeout=2.5s; TTL=2.0s; response `numeric`; warm-up `pending`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 240 | 0.041666666666666664 | 120.0 | 12 | 0 | 0 |
| blarglike | complete | 2 | 0.0011098779134295228 | 120.0 | 16 | 0 | 0 |
| cavebots | complete | 105 | 0.175 | 120.0 | 13 | 0 | 0 |
| off_line | complete | 33 | 0.04225352112676056 | 120.0 | 12 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.06500751642671418 | 0.06500751642671418 | 0.06500751642671418 | 0.06500751642671418 | None |
| asteroid_capitalist | raw_score | 1 | 240.0 | 240.0 | 240.0 | 240.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.041666666666666664 | 0.041666666666666664 | 0.041666666666666664 | 0.041666666666666664 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 105.0 | 105.0 | 105.0 | 105.0 | None |
| cavebots | normalized_score | 1 | 0.175 | 0.175 | 0.175 | 0.175 | None |
| off_line | raw_score | 1 | 33.0 | 33.0 | 33.0 | 33.0 | None |
| off_line | normalized_score | 1 | 0.04225352112676056 | 0.04225352112676056 | 0.04225352112676056 | 0.04225352112676056 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"active": 105.19999999999999, "uncertain": 14.2}`
- lifecycle_state_percent: `{"active": 88.11, "uncertain": 11.89}`
- lifecycle_transitions: `2`
- active_gameplay_s: `105.19999999999999`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `14.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 130.0, "time_s": 87.2, "to": 0.0}]`
- score_gained_per_active_second: `2.281368821292776`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `473`
- held_input_control_s: `1024.0`
- dispatch_rate_hz: `3.9614740368509214`
- dispatched_actions: `459`
- completed_actions: `441`
- cancelled_actions: `2`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"active": 79.2, "success": 10.99999999999999, "title": 1.2000000000000002, "uncertain": 28.000000000000007}`
- lifecycle_state_percent: `{"active": 66.33, "success": 9.21, "title": 1.01, "uncertain": 23.45}`
- lifecycle_transitions: `29`
- active_gameplay_s: `79.2`
- lifecycle_owned_s: `12.199999999999989`
- longest_lifecycle_without_input_s: `1.0`
- cpu_suppressed_by_lifecycle: `60`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `4.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `9`
- score_resets: `[{"from": 2.0, "time_s": 17.2, "to": 0.0}, {"from": 1.0, "time_s": 29.2, "to": 0.0}, {"from": 1.0, "time_s": 42.2, "to": 0.0}, {"from": 1.0, "time_s": 55.2, "to": 0.0}, {"from": 1.0, "time_s": 67.4, "to": 0.0}, {"from": 1.0, "time_s": 79.8, "to": 0.0}, {"from": 1.0, "time_s": 93.0, "to": 0.0}, {"from": 1.0, "time_s": 105.4, "to": 0.0}, {"from": 1.0, "time_s": 117.6, "to": 0.0}]`
- score_gained_per_active_second: `0.025252525252525252`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `540`
- held_input_control_s: `574.4`
- dispatch_rate_hz: `4.522613065326633`
- dispatched_actions: `540`
- completed_actions: `540`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"active": 116.0, "uncertain": 3.4}`
- lifecycle_state_percent: `{"active": 97.15, "uncertain": 2.85}`
- lifecycle_transitions: `2`
- active_gameplay_s: `116.0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `3.8`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `0.9051724137931034`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `475`
- held_input_control_s: `1120.8`
- dispatch_rate_hz: `3.97822445561139`
- dispatched_actions: `475`
- completed_actions: `458`
- cancelled_actions: `2`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"active": 68.59999999999997, "title": 47.00000000000001, "uncertain": 3.8000000000000362}`
- lifecycle_state_percent: `{"active": 57.45, "title": 39.36, "uncertain": 3.18}`
- lifecycle_transitions: `64`
- active_gameplay_s: `68.59999999999997`
- lifecycle_owned_s: `47.00000000000001`
- longest_lifecycle_without_input_s: `1.0`
- cpu_suppressed_by_lifecycle: `236`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `23`
- score_resets: `[{"from": 18.0, "time_s": 5.2, "to": 1.0}, {"from": 18.0, "time_s": 10.2, "to": 1.0}, {"from": 9.0, "time_s": 15.2, "to": 5.0}, {"from": 24.0, "time_s": 20.2, "to": 1.0}, {"from": 9.0, "time_s": 25.2, "to": 5.0}, {"from": 9.0, "time_s": 29.2, "to": 4.0}, {"from": 16.0, "time_s": 34.2, "to": 5.0}, {"from": 9.0, "time_s": 38.2, "to": 4.0}, {"from": 15.0, "time_s": 43.2, "to": 5.0}, {"from": 15.0, "time_s": 47.2, "to": 3.0}, {"from": 20.0, "time_s": 52.2, "to": 3.0}, {"from": 19.0, "time_s": 57.2, "to": 4.0}, {"from": 28.0, "time_s": 63.2, "to": 2.0}, {"from": 15.0, "time_s": 68.2, "to": 2.0}, {"from": 16.0, "time_s": 73.2, "to": 3.0}, {"from": 16.0, "time_s": 78.2, "to": 3.0}, {"from": 18.0, "time_s": 83.2, "to": 3.0}, {"from": 33.0, "time_s": 91.2, "to": 2.0}, {"from": 22.0, "time_s": 97.2, "to": 3.0}, {"from": 16.0, "time_s": 101.2, "to": 3.0}, {"from": 22.0, "time_s": 107.2, "to": 5.0}, {"from": 16.0, "time_s": 111.2, "to": 4.0}, {"from": 16.0, "time_s": 116.2, "to": 4.0}]`
- score_gained_per_active_second: `0.481049562682216`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `356`
- held_input_control_s: `582.4`
- dispatch_rate_hz: `2.981574539363484`
- dispatched_actions: `275`
- completed_actions: `226`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.06500751642671418**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2384, "mean": 0.129638, "p95": 0.1619}, "decision_latency_s": {"count": 2384, "mean": 0.031718, "p95": 0.0555}, "observation_to_action_latency_s": {"count": 2384, "mean": 0.088846, "p95": 0.1181}, "screenshot_capture_latency_s": {"count": 2384, "mean": 0.057128, "p95": 0.0797}}` |
| effective_actions | `1683` |
| effective_actions_per_s | `3.50625` |
| model_calls | `53` |
| tokens | `{"completion_tokens": 0, "prompt_tokens": 0, "total_tokens": 0}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `480.0` |
| asteroid_capitalist strategic request types | `{}` |
| asteroid_capitalist strategic request outcomes | `{"entity_discovery": {"failed": 7}, "mechanics_discovery": {"failed": 1}, "minimal_coaching": {"failed": 2}, "objective_understanding": {"failed": 2}}` |
| blarglike strategic request types | `{}` |
| blarglike strategic request outcomes | `{"entity_discovery": {"failed": 7}, "lifecycle_recovery": {"failed": 2}, "minimal_coaching": {"failed": 3}, "objective_understanding": {"failed": 3}, "strategy_reassessment": {"failed": 1}}` |
| cavebots strategic request types | `{}` |
| cavebots strategic request outcomes | `{"entity_discovery": {"failed": 7}, "minimal_coaching": {"failed": 3}, "objective_understanding": {"failed": 2}, "rejection_investigation": {"failed": 1}}` |
| off_line strategic request types | `{}` |
| off_line strategic request outcomes | `{"entity_discovery": {"failed": 4}, "lifecycle_recovery": {"failed": 5}, "minimal_coaching": {"failed": 1}, "objective_understanding": {"failed": 2}}` |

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

Catalogue v1; 4 episodes and 41776 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 2380 | 53 | **PASS** | Produced 2380 successful outputs across 4 activations; 53 runtime errors were recorded. Evidence: episode.started, model.response, observation.available. |
| CPU exploration and action execution | Yes | 2380 | 935 | 2238 | 53 | **PASS** | Produced 2238 successful outputs across 935 activations; 53 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 2380 | 2380 | 1798 | 53 | **PASS** | Produced 1798 successful outputs across 2380 activations; 53 runtime errors were recorded. Evidence: cpu.visual_assessment, model.response, observation.available. |
| Lifecycle recognition and recovery | Yes | 2380 | 776 | 76 | 53 | **PASS** | Produced 76 successful outputs across 776 activations; 53 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, model.response, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 2380 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2380 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 25 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 25 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Entity tracking | Yes | 4760 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 4760 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 2380 | 2184 | 0 | 0 | **FAIL** | Activated 2184 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 9 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 9 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 2380 | 931 | 599 | 0 | **PASS** | Produced 599 successful outputs across 931 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 173 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 173 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 4246 | 935 | 601 | 0 | **PASS** | Produced 601 successful outputs across 935 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 48 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 48 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 2380 | 4752 | 2369 | 0 | **PASS** | Produced 2369 successful outputs across 4752 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 2380 | 2376 | 0 | 0 | **FAIL** | Activated 2376 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 482 | 482 | 482 | 0 | **PASS** | Produced 482 successful outputs across 482 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 4217 | 1057 | 62 | 0 | **PASS** | Produced 62 successful outputs across 1057 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 2380 | 2373 | 2314 | 0 | **PASS** | Produced 2314 successful outputs across 2373 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 2380 | 2179 | 2124 | 0 | **PASS** | Produced 2124 successful outputs across 2179 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 4753 | 4753 | 0 | 0 | **FAIL** | Activated 4753 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 2380 | 2373 | 2357 | 0 | **PASS** | Produced 2357 successful outputs across 2373 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | Yes | 4760 | 4368 | 4368 | 0 | **PASS** | Produced 4368 successful outputs across 4368 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 4753 | 2147 | 2147 | 0 | **PASS** | Produced 2147 successful outputs across 2147 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 4753 | 920 | 920 | 0 | **PASS** | Produced 920 successful outputs across 920 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 4760 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 4760 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 598 | 12 | **PASS** | Produced 598 successful outputs across 1 activations; 12 runtime errors were recorded. Evidence: episode.started, model.response, observation.available. |
| CPU exploration and action execution | Yes | 598 | 236 | 612 | 12 | **PASS** | Produced 612 successful outputs across 236 activations; 12 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 598 | 598 | 592 | 12 | **PASS** | Produced 592 successful outputs across 598 activations; 12 runtime errors were recorded. Evidence: cpu.visual_assessment, model.response, observation.available. |
| Lifecycle recognition and recovery | Yes | 598 | 100 | 0 | 12 | **FAIL** | Activated 100 times but produced no successful outputs; 12 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, model.response, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 598 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 598 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 7 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 7 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Entity tracking | Yes | 1196 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1196 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 598 | 597 | 0 | 0 | **FAIL** | Activated 597 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 2 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 598 | 235 | 167 | 0 | **PASS** | Produced 167 successful outputs across 235 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 38 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 38 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 1069 | 236 | 168 | 0 | **PASS** | Produced 168 successful outputs across 236 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 12 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 12 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 598 | 1188 | 592 | 0 | **PASS** | Produced 592 successful outputs across 1188 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 598 | 594 | 0 | 0 | **FAIL** | Activated 594 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 121 | 121 | 121 | 0 | **PASS** | Produced 121 successful outputs across 121 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 1070 | 444 | 43 | 0 | **PASS** | Produced 43 successful outputs across 444 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 598 | 597 | 596 | 0 | **PASS** | Produced 596 successful outputs across 597 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 598 | 596 | 587 | 0 | **PASS** | Produced 587 successful outputs across 596 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1195 | 1195 | 0 | 0 | **FAIL** | Activated 1195 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 598 | 597 | 595 | 0 | **PASS** | Produced 595 successful outputs across 597 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | Yes | 1196 | 1194 | 1194 | 0 | **PASS** | Produced 1194 successful outputs across 1194 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 1195 | 587 | 587 | 0 | **PASS** | Produced 587 successful outputs across 587 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 1195 | 129 | 129 | 0 | **PASS** | Produced 129 successful outputs across 129 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 1196 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1196 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 591 | 16 | **PASS** | Produced 591 successful outputs across 1 activations; 16 runtime errors were recorded. Evidence: episode.started, model.response, observation.available. |
| CPU exploration and action execution | Yes | 591 | 333 | 540 | 16 | **PASS** | Produced 540 successful outputs across 333 activations; 16 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 591 | 591 | 55 | 16 | **PASS** | Produced 55 successful outputs across 591 activations; 16 runtime errors were recorded. Evidence: cpu.visual_assessment, model.response, observation.available. |
| Lifecycle recognition and recovery | Yes | 591 | 226 | 18 | 16 | **PASS** | Produced 18 successful outputs across 226 activations; 16 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, model.response, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 591 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 591 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 7 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 7 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Entity tracking | Yes | 1182 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1182 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 591 | 588 | 0 | 0 | **FAIL** | Activated 588 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 3 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 591 | 332 | 220 | 0 | **PASS** | Produced 220 successful outputs across 332 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 44 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 44 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 1256 | 333 | 220 | 0 | **PASS** | Produced 220 successful outputs across 333 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 10 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 10 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 591 | 1182 | 590 | 0 | **PASS** | Produced 590 successful outputs across 1182 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 591 | 591 | 0 | 0 | **FAIL** | Activated 591 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 120 | 120 | 120 | 0 | **PASS** | Produced 120 successful outputs across 120 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 1128 | 143 | 4 | 0 | **PASS** | Produced 4 successful outputs across 143 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 591 | 588 | 549 | 0 | **PASS** | Produced 549 successful outputs across 588 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 591 | 585 | 561 | 0 | **PASS** | Produced 561 successful outputs across 585 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1179 | 1179 | 0 | 0 | **FAIL** | Activated 1179 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 591 | 588 | 585 | 0 | **PASS** | Produced 585 successful outputs across 588 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | Yes | 1182 | 1176 | 1176 | 0 | **PASS** | Produced 1176 successful outputs across 1176 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 1179 | 584 | 584 | 0 | **PASS** | Produced 584 successful outputs across 584 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 1179 | 578 | 578 | 0 | **PASS** | Produced 578 successful outputs across 578 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 1182 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1182 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 593 | 13 | **PASS** | Produced 593 successful outputs across 1 activations; 13 runtime errors were recorded. Evidence: episode.started, model.response, observation.available. |
| CPU exploration and action execution | Yes | 593 | 239 | 592 | 13 | **PASS** | Produced 592 successful outputs across 239 activations; 13 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 593 | 593 | 555 | 13 | **PASS** | Produced 555 successful outputs across 593 activations; 13 runtime errors were recorded. Evidence: cpu.visual_assessment, model.response, observation.available. |
| Lifecycle recognition and recovery | Yes | 593 | 29 | 10 | 13 | **PASS** | Produced 10 successful outputs across 29 activations; 13 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, model.response, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 593 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 593 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 7 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 7 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Entity tracking | Yes | 1186 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1186 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 593 | 402 | 0 | 0 | **FAIL** | Activated 402 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 2 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 593 | 238 | 177 | 0 | **PASS** | Produced 177 successful outputs across 238 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 43 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 43 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 1070 | 239 | 178 | 0 | **PASS** | Produced 178 successful outputs across 239 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 14 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 14 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 593 | 1186 | 590 | 0 | **PASS** | Produced 590 successful outputs across 1186 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 593 | 593 | 0 | 0 | **FAIL** | Activated 593 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 120 | 120 | 120 | 0 | **PASS** | Produced 120 successful outputs across 120 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 1066 | 217 | 5 | 0 | **PASS** | Produced 5 successful outputs across 217 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 593 | 591 | 574 | 0 | **PASS** | Produced 574 successful outputs across 591 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 593 | 402 | 401 | 0 | **PASS** | Produced 401 successful outputs across 402 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1184 | 1184 | 0 | 0 | **FAIL** | Activated 1184 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 593 | 591 | 587 | 0 | **PASS** | Produced 587 successful outputs across 591 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | Yes | 1186 | 804 | 804 | 0 | **PASS** | Produced 804 successful outputs across 804 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 1184 | 401 | 401 | 0 | **PASS** | Produced 401 successful outputs across 401 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 1184 | 213 | 213 | 0 | **PASS** | Produced 213 successful outputs across 213 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 1186 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1186 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 598 | 12 | **PASS** | Produced 598 successful outputs across 1 activations; 12 runtime errors were recorded. Evidence: episode.started, model.response, observation.available. |
| CPU exploration and action execution | Yes | 598 | 127 | 494 | 12 | **PASS** | Produced 494 successful outputs across 127 activations; 12 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 598 | 598 | 596 | 12 | **PASS** | Produced 596 successful outputs across 598 activations; 12 runtime errors were recorded. Evidence: cpu.visual_assessment, model.response, observation.available. |
| Lifecycle recognition and recovery | Yes | 598 | 421 | 48 | 12 | **PASS** | Produced 48 successful outputs across 421 activations; 12 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, model.response, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 598 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 598 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 4 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 4 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Entity tracking | Yes | 1196 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1196 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 598 | 597 | 0 | 0 | **FAIL** | Activated 597 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 2 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 598 | 126 | 35 | 0 | **PASS** | Produced 35 successful outputs across 126 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 48 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 48 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 851 | 127 | 35 | 0 | **PASS** | Produced 35 successful outputs across 127 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 12 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 12 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 598 | 1196 | 597 | 0 | **PASS** | Produced 597 successful outputs across 1196 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 598 | 598 | 0 | 0 | **FAIL** | Activated 598 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 121 | 121 | 121 | 0 | **PASS** | Produced 121 successful outputs across 121 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 953 | 253 | 10 | 0 | **PASS** | Produced 10 successful outputs across 253 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 598 | 597 | 595 | 0 | **PASS** | Produced 595 successful outputs across 597 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 598 | 596 | 575 | 0 | **PASS** | Produced 575 successful outputs across 596 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 1195 | 1195 | 0 | 0 | **FAIL** | Activated 1195 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 598 | 597 | 590 | 0 | **PASS** | Produced 590 successful outputs across 597 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | Yes | 1196 | 1194 | 1194 | 0 | **PASS** | Produced 1194 successful outputs across 1194 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 1195 | 575 | 575 | 0 | **PASS** | Produced 575 successful outputs across 575 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 1195 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1195 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 1196 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1196 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
