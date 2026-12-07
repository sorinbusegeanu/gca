# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2` / `20261206_2309`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `9a2288afe1ba13db8016d9182f20073a5e136caa`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 600 | 0.10416666666666667 | 300.0 | 27 | 0 | 0 |
| blarglike | complete | 1 | 0.0 | 274.7 | 41 | 0 | 0 |
| cavebots | complete | 125 | 0.20833333333333334 | 300.0 | 26 | 0 | 0 |
| off_line | complete | 47 | 0.06017925736235595 | 300.0 | 27 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.09316981434058899 | 0.09316981434058899 | 0.09316981434058899 | 0.09316981434058899 | None |
| asteroid_capitalist | raw_score | 1 | 600.0 | 600.0 | 600.0 | 600.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.10416666666666667 | 0.10416666666666667 | 0.10416666666666667 | 0.10416666666666667 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 125.0 | 125.0 | 125.0 | 125.0 | None |
| cavebots | normalized_score | 1 | 0.20833333333333334 | 0.20833333333333334 | 0.20833333333333334 | 0.20833333333333334 | None |
| off_line | raw_score | 1 | 47.0 | 47.0 | 47.0 | 47.0 | None |
| off_line | normalized_score | 1 | 0.06017925736235595 | 0.06017925736235595 | 0.06017925736235595 | 0.06017925736235595 | None |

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
- score_resets: `[{"from": 600.0, "time_s": 88.2, "to": 0.0}, {"from": 300.0, "time_s": 203.2, "to": 0.0}, {"from": 170.0, "time_s": 268.2, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1377`
- held_input_control_s: `2641.2000000000003`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `1334`
- completed_actions: `1307`
- cancelled_actions: `7`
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
- score_reset_count: `4`
- score_resets: `[{"from": 1.0, "time_s": 71.6, "to": 0.0}, {"from": 1.0, "time_s": 116.6, "to": 0.0}, {"from": 1.0, "time_s": 208.6, "to": 0.0}, {"from": 1.0, "time_s": 228.6, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1336`
- held_input_control_s: `1598.6000000000001`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `1317`
- completed_actions: `1316`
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
- score_reset_count: `1`
- score_resets: `[{"from": 125.0, "time_s": 190.2, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1448`
- held_input_control_s: `2926.2000000000003`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `1448`
- completed_actions: `1445`
- cancelled_actions: `1`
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
- score_reset_count: `25`
- score_resets: `[{"from": 40.0, "time_s": 11.2, "to": 1.0}, {"from": 10.0, "time_s": 16.2, "to": 4.0}, {"from": 8.0, "time_s": 19.2, "to": 2.0}, {"from": 2.0, "time_s": 27.2, "to": 1.0}, {"from": 43.0, "time_s": 35.2, "to": 1.0}, {"from": 43.0, "time_s": 43.2, "to": 1.0}, {"from": 43.0, "time_s": 51.2, "to": 1.0}, {"from": 37.0, "time_s": 69.2, "to": 2.0}, {"from": 44.0, "time_s": 77.2, "to": 2.0}, {"from": 44.0, "time_s": 85.2, "to": 2.0}, {"from": 44.0, "time_s": 93.2, "to": 2.0}, {"from": 44.0, "time_s": 101.2, "to": 2.0}, {"from": 14.0, "time_s": 129.2, "to": 5.0}, {"from": 46.0, "time_s": 137.2, "to": 5.0}, {"from": 37.0, "time_s": 165.2, "to": 1.0}, {"from": 43.0, "time_s": 173.2, "to": 1.0}, {"from": 43.0, "time_s": 181.2, "to": 1.0}, {"from": 46.0, "time_s": 204.2, "to": 5.0}, {"from": 46.0, "time_s": 212.2, "to": 5.0}, {"from": 46.0, "time_s": 220.2, "to": 5.0}, {"from": 46.0, "time_s": 228.2, "to": 5.0}, {"from": 46.0, "time_s": 240.2, "to": 2.0}, {"from": 47.0, "time_s": 260.2, "to": 3.0}, {"from": 45.0, "time_s": 268.2, "to": 3.0}, {"from": 46.0, "time_s": 283.2, "to": 5.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1407`
- held_input_control_s: `1747.8`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `1361`
- completed_actions: `1326`
- cancelled_actions: `3`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.09316981434058899**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5868, "mean": 0.145786, "p95": 0.1646}, "decision_latency_s": {"count": 5868, "mean": 0.029717, "p95": 0.0417}, "observation_to_action_latency_s": {"count": 5868, "mean": 0.092109, "p95": 0.1192}, "screenshot_capture_latency_s": {"count": 5868, "mean": 0.062392, "p95": 0.0815}}` |
| effective_actions | `5421` |
| effective_actions_per_s | `4.614795` |
| model_calls | `121` |
| tokens | `{"completion_tokens": 39595, "prompt_tokens": 3582958, "total_tokens": 3622553}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1174.7` |
| asteroid_capitalist strategic request types | `{"controller_development": 3, "indicator_discovery": 4, "lifecycle_recovery": 5, "mechanics_discovery": 1, "minimal_coaching": 9, "objective_understanding": 1, "strategy_reassessment": 4}` |
| asteroid_capitalist strategic request outcomes | `{"controller_development": {"completed": 3}, "indicator_discovery": {"completed": 4}, "lifecycle_recovery": {"completed": 5}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 9}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 4}}` |
| blarglike strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 10, "minimal_coaching": 22, "objective_understanding": 1, "strategy_reassessment": 2}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 10}, "minimal_coaching": {"completed": 22}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 2}}` |
| cavebots strategic request types | `{"controller_development": 4, "indicator_discovery": 4, "lifecycle_recovery": 3, "mechanics_discovery": 1, "minimal_coaching": 8, "objective_understanding": 1, "strategy_reassessment": 4}` |
| cavebots strategic request outcomes | `{"controller_development": {"completed": 4}, "indicator_discovery": {"completed": 4}, "lifecycle_recovery": {"completed": 3}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 8}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 4}}` |
| off_line strategic request types | `{"controller_development": 3, "indicator_discovery": 5, "lifecycle_recovery": 4, "minimal_coaching": 9, "objective_understanding": 1, "strategy_reassessment": 4}` |
| off_line strategic request outcomes | `{"controller_development": {"completed": 3}, "indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 4}, "minimal_coaching": {"completed": 9}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 4}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2 | 300.0 | 300.0 | controlled_comparison | True | 0.05254481434058898 | 0.04062500000000001 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.075786185659411 |

## Capability Health Summary

Catalogue v1; 4 episodes and 81680 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 5864 | 1 | **PASS** | Produced 5864 successful outputs across 4 activations; 1 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 5864 | 2766 | 5897 | 1 | **PASS** | Produced 5897 successful outputs across 2766 activations; 1 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 5864 | 5864 | 4462 | 1 | **PASS** | Produced 4462 successful outputs across 5864 activations; 1 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 5864 | 543 | 364 | 1 | **PASS** | Produced 364 successful outputs across 543 activations; 1 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 5864 | 118 | 4821 | 0 | **PASS** | Produced 4821 successful outputs across 118 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 11728 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 11728 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 5864 | 4927 | 0 | 0 | **FAIL** | Activated 4927 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 4 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 420 | 434 | 160 | 4 | **PASS** | Produced 160 successful outputs across 434 activations; 4 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.indicator_measurement. |
| Objective reward learning | Yes | 4559 | 591 | 0 | 0 | **FAIL** | Activated 591 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement, reward.measurement_skipped, reward.objective_event. |
| Semantic learning | Yes | 5864 | 2762 | 2451 | 0 | **PASS** | Produced 2451 successful outputs across 2762 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 461 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 461 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 11392 | 2766 | 2453 | 0 | **PASS** | Produced 2453 successful outputs across 2766 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 101 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 101 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 5864 | 5426 | 2667 | 1 | **PASS** | Produced 2667 successful outputs across 5426 activations; 1 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 5864 | 2714 | 2097 | 0 | **PASS** | Produced 2097 successful outputs across 2714 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 1179 | 1179 | 1179 | 0 | **PASS** | Produced 1179 successful outputs across 1179 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 11345 | 412 | 163 | 0 | **PASS** | Produced 163 successful outputs across 412 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 5864 | 5777 | 0 | 0 | **FAIL** | Activated 5777 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 5864 | 4918 | 3037 | 0 | **PASS** | Produced 3037 successful outputs across 4918 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 11641 | 11641 | 0 | 0 | **FAIL** | Activated 11641 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 5864 | 5777 | 5736 | 0 | **PASS** | Produced 5736 successful outputs across 5777 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 118 | 118 | 0 | 0 | **FAIL** | Activated 118 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 11728 | 9854 | 9854 | 0 | **PASS** | Produced 9854 successful outputs across 9854 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 11641 | 4128 | 4128 | 0 | **PASS** | Produced 4128 successful outputs across 4128 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 11641 | 2095 | 2095 | 0 | **PASS** | Produced 2095 successful outputs across 2095 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 11728 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 11728 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 5864 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5864 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1498 | 658 | 1524 | 0 | **PASS** | Produced 1524 successful outputs across 658 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 1498 | 1498 | 1497 | 0 | **PASS** | Produced 1497 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1498 | 1 | 0 | 0 | **FAIL** | Activated 1 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1498 | 27 | 1270 | 0 | **PASS** | Produced 1270 successful outputs across 27 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2996 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 1498 | 1497 | 0 | 0 | **FAIL** | Activated 1497 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 9 | 12 | 0 | 1 | **FAIL** | Activated 12 times but produced no successful outputs; 1 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 1199 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 1498 | 657 | 578 | 0 | **PASS** | Produced 578 successful outputs across 657 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 128 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 128 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 2813 | 658 | 579 | 0 | **PASS** | Produced 579 successful outputs across 658 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 30 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 30 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 1498 | 1203 | 599 | 0 | **PASS** | Produced 599 successful outputs across 1203 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 1498 | 602 | 480 | 0 | **PASS** | Produced 480 successful outputs across 602 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 2874 | 213 | 136 | 0 | **PASS** | Produced 136 successful outputs across 213 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1498 | 1497 | 0 | 0 | **FAIL** | Activated 1497 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1498 | 1496 | 1404 | 0 | **PASS** | Produced 1404 successful outputs across 1496 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 2995 | 2995 | 0 | 0 | **FAIL** | Activated 2995 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1498 | 1497 | 1489 | 0 | **PASS** | Produced 1489 successful outputs across 1497 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 27 | 27 | 0 | 0 | **FAIL** | Activated 27 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 2996 | 2994 | 2994 | 0 | **PASS** | Produced 2994 successful outputs across 2994 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2995 | 1404 | 1404 | 0 | **PASS** | Produced 1404 successful outputs across 1404 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 2995 | 236 | 236 | 0 | **PASS** | Produced 236 successful outputs across 236 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 2996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2996 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1370 | 0 | **PASS** | Produced 1370 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1370 | 672 | 1366 | 0 | **PASS** | Produced 1366 successful outputs across 672 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 1370 | 1370 | 7 | 0 | **PASS** | Produced 7 successful outputs across 1370 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1370 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1370 | 40 | 1112 | 0 | **PASS** | Produced 1112 successful outputs across 40 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2740 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2740 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 1370 | 1288 | 0 | 0 | **FAIL** | Activated 1288 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 12 | 16 | 0 | 1 | **FAIL** | Activated 16 times but produced no successful outputs; 1 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 1040 | 6 | 0 | 0 | **FAIL** | Activated 6 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 1370 | 671 | 631 | 0 | **PASS** | Produced 631 successful outputs across 671 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 59 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 59 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 2713 | 672 | 631 | 0 | **PASS** | Produced 631 successful outputs across 672 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | Yes | 1370 | 1642 | 786 | 0 | **PASS** | Produced 786 successful outputs across 1642 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 1370 | 821 | 628 | 0 | **PASS** | Produced 628 successful outputs across 821 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 276 | 276 | 276 | 0 | **PASS** | Produced 276 successful outputs across 276 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 2624 | 103 | 0 | 0 | **FAIL** | Activated 103 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1370 | 1288 | 0 | 0 | **FAIL** | Activated 1288 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1370 | 1282 | 240 | 0 | **PASS** | Produced 240 successful outputs across 1282 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 2658 | 2658 | 0 | 0 | **FAIL** | Activated 2658 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1370 | 1288 | 1285 | 0 | **PASS** | Produced 1285 successful outputs across 1288 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 40 | 40 | 0 | 0 | **FAIL** | Activated 40 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 2740 | 2576 | 2576 | 0 | **PASS** | Produced 2576 successful outputs across 2576 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2658 | 1275 | 1275 | 0 | **PASS** | Produced 1275 successful outputs across 1275 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 2658 | 1282 | 1282 | 0 | **PASS** | Produced 1282 successful outputs across 1282 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 2740 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2740 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 1370 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1370 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1498 | 1 | **PASS** | Produced 1498 successful outputs across 1 activations; 1 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 1498 | 723 | 1491 | 1 | **PASS** | Produced 1491 successful outputs across 723 activations; 1 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 1498 | 1498 | 1463 | 1 | **PASS** | Produced 1463 successful outputs across 1498 activations; 1 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 1498 | 73 | 72 | 1 | **PASS** | Produced 72 successful outputs across 73 activations; 1 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 1498 | 25 | 1104 | 0 | **PASS** | Produced 1104 successful outputs across 25 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2996 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 1498 | 646 | 0 | 0 | **FAIL** | Activated 646 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 8 | 11 | 0 | 1 | **FAIL** | Activated 11 times but produced no successful outputs; 1 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 1144 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 1498 | 722 | 688 | 0 | **PASS** | Produced 688 successful outputs across 722 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 136 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 136 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 2943 | 723 | 689 | 0 | **PASS** | Produced 689 successful outputs across 723 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 32 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 32 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 1498 | 1215 | 602 | 1 | **PASS** | Produced 602 successful outputs across 1215 activations; 1 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 1498 | 608 | 461 | 0 | **PASS** | Produced 461 successful outputs across 608 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 2943 | 48 | 12 | 0 | **PASS** | Produced 12 successful outputs across 48 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1498 | 1495 | 0 | 0 | **FAIL** | Activated 1495 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1498 | 645 | 450 | 0 | **PASS** | Produced 450 successful outputs across 645 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 2993 | 2993 | 0 | 0 | **FAIL** | Activated 2993 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1498 | 1495 | 1491 | 0 | **PASS** | Produced 1491 successful outputs across 1495 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 25 | 25 | 0 | 0 | **FAIL** | Activated 25 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 2996 | 1292 | 1292 | 0 | **PASS** | Produced 1292 successful outputs across 1292 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2993 | 506 | 506 | 0 | **PASS** | Produced 506 successful outputs across 506 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 2993 | 577 | 577 | 0 | **PASS** | Produced 577 successful outputs across 577 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 2996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2996 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1498 | 713 | 1516 | 0 | **PASS** | Produced 1516 successful outputs across 713 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 1498 | 1498 | 1495 | 0 | **PASS** | Produced 1495 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1498 | 467 | 292 | 0 | **PASS** | Produced 292 successful outputs across 467 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1498 | 26 | 1335 | 0 | **PASS** | Produced 1335 successful outputs across 26 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2996 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 1498 | 1496 | 0 | 0 | **FAIL** | Activated 1496 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 391 | 395 | 160 | 1 | **PASS** | Produced 160 successful outputs across 395 activations; 1 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.indicator_measurement. |
| Objective reward learning | Yes | 1176 | 578 | 0 | 0 | **FAIL** | Activated 578 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement, reward.measurement_skipped, reward.objective_event. |
| Semantic learning | Yes | 1498 | 712 | 554 | 0 | **PASS** | Produced 554 successful outputs across 712 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 138 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 138 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 2923 | 713 | 554 | 0 | **PASS** | Produced 554 successful outputs across 713 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 39 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 39 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 1498 | 1366 | 680 | 0 | **PASS** | Produced 680 successful outputs across 1366 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 1498 | 683 | 528 | 0 | **PASS** | Produced 528 successful outputs across 683 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 2904 | 48 | 15 | 0 | **PASS** | Produced 15 successful outputs across 48 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1498 | 1497 | 0 | 0 | **FAIL** | Activated 1497 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1498 | 1495 | 943 | 0 | **PASS** | Produced 943 successful outputs across 1495 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 2995 | 2995 | 0 | 0 | **FAIL** | Activated 2995 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1498 | 1497 | 1471 | 0 | **PASS** | Produced 1471 successful outputs across 1497 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 26 | 26 | 0 | 0 | **FAIL** | Activated 26 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 2996 | 2992 | 2992 | 0 | **PASS** | Produced 2992 successful outputs across 2992 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2995 | 943 | 943 | 0 | **PASS** | Produced 943 successful outputs across 943 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 2995 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2995 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 2996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2996 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `incomplete`; 9 files published; 1 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
