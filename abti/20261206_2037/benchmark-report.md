# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9` / `20261206_2037`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `92796d398389771e8c185344feaed56b76d81028`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 490 | 0.08506944444444445 | 300.0 | 43 | 0 | 2 |
| blarglike | complete | 4 | 0.003329633740288568 | 195.25 | 27 | 0 | 0 |
| cavebots | complete | 121 | 0.20166666666666666 | 241.4 | 38 | 0 | 0 |
| off_line | complete | 47 | 0.06017925736235595 | 300.0 | 25 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.08756125055343891 | 0.08756125055343891 | 0.08756125055343891 | 0.08756125055343891 | None |
| asteroid_capitalist | raw_score | 1 | 490.0 | 490.0 | 490.0 | 490.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.08506944444444445 | 0.08506944444444445 | 0.08506944444444445 | 0.08506944444444445 | None |
| blarglike | raw_score | 1 | 4.0 | 4.0 | 4.0 | 4.0 | None |
| blarglike | normalized_score | 1 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | None |
| cavebots | raw_score | 1 | 121.0 | 121.0 | 121.0 | 121.0 | None |
| cavebots | normalized_score | 1 | 0.20166666666666666 | 0.20166666666666666 | 0.20166666666666666 | 0.20166666666666666 | None |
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
- score_resets: `[{"from": 310.0, "time_s": 82.6, "to": 0.0}, {"from": 490.0, "time_s": 168.6, "to": 0.0}, {"from": 360.0, "time_s": 255.8, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1352`
- held_input_control_s: `2650.8`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `1279`
- completed_actions: `211`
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
- score_reset_count: `7`
- score_resets: `[{"from": 1.0, "time_s": 33.8, "to": 0.0}, {"from": 4.0, "time_s": 55.0, "to": 0.0}, {"from": 2.0, "time_s": 83.6, "to": 0.0}, {"from": 2.0, "time_s": 111.4, "to": 0.0}, {"from": 1.0, "time_s": 113.4, "to": 0.0}, {"from": 2.0, "time_s": 137.4, "to": 0.0}, {"from": 1.0, "time_s": 158.4, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `956`
- held_input_control_s: `1145.6`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `843`
- completed_actions: `123`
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
- score_resets: `[{"from": 95.0, "time_s": 119.8, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1145`
- held_input_control_s: `2357.7999999999997`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `1145`
- completed_actions: `54`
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
- score_reset_count: `25`
- score_resets: `[{"from": 18.0, "time_s": 12.2, "to": 4.0}, {"from": 8.0, "time_s": 15.2, "to": 2.0}, {"from": 41.0, "time_s": 34.2, "to": 0.0}, {"from": 46.0, "time_s": 43.2, "to": 5.0}, {"from": 18.0, "time_s": 69.2, "to": 4.0}, {"from": 45.0, "time_s": 81.2, "to": 2.0}, {"from": 44.0, "time_s": 89.2, "to": 2.0}, {"from": 46.0, "time_s": 105.2, "to": 5.0}, {"from": 27.0, "time_s": 111.2, "to": 3.0}, {"from": 26.0, "time_s": 117.2, "to": 3.0}, {"from": 3.0, "time_s": 119.2, "to": 1.0}, {"from": 26.0, "time_s": 125.2, "to": 2.0}, {"from": 12.0, "time_s": 143.2, "to": 3.0}, {"from": 10.0, "time_s": 158.2, "to": 2.0}, {"from": 46.0, "time_s": 170.2, "to": 4.0}, {"from": 46.0, "time_s": 178.2, "to": 4.0}, {"from": 45.0, "time_s": 186.2, "to": 3.0}, {"from": 47.0, "time_s": 216.2, "to": 1.0}, {"from": 10.0, "time_s": 220.2, "to": 5.0}, {"from": 27.0, "time_s": 226.2, "to": 5.0}, {"from": 40.0, "time_s": 233.2, "to": 1.0}, {"from": 11.0, "time_s": 252.2, "to": 2.0}, {"from": 27.0, "time_s": 258.2, "to": 1.0}, {"from": 8.0, "time_s": 278.2, "to": 2.0}, {"from": 44.0, "time_s": 286.2, "to": 2.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1382`
- held_input_control_s: `1765.6`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `1265`
- completed_actions: `224`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.08756125055343891**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5160, "mean": 0.193049, "p95": 0.3087}, "decision_latency_s": {"count": 5160, "mean": 0.061193, "p95": 0.0957}, "observation_to_action_latency_s": {"count": 5160, "mean": 0.150072, "p95": 0.2369}, "screenshot_capture_latency_s": {"count": 5160, "mean": 0.088879, "p95": 0.1565}}` |
| effective_actions | `4391` |
| effective_actions_per_s | `4.235759` |
| model_calls | `133` |
| tokens | `{"completion_tokens": 64279, "prompt_tokens": 2181452, "total_tokens": 2245731}` |
| execution_errors | `0` |
| decision_timeouts | `2` |
| episodes | `4` |
| duration_s | `1036.65` |
| asteroid_capitalist strategic request types | `{"controller_development": 1, "indicator_discovery": 5, "lifecycle_recovery": 8, "mechanics_discovery": 4, "minimal_coaching": 15, "objective_understanding": 1, "strategy_reassessment": 8}` |
| asteroid_capitalist strategic request outcomes | `{"controller_development": {"completed": 1}, "indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 8}, "mechanics_discovery": {"completed": 4}, "minimal_coaching": {"completed": 15}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 8}}` |
| blarglike strategic request types | `{"indicator_discovery": 7, "lifecycle_recovery": 4, "mechanics_discovery": 1, "minimal_coaching": 9, "objective_understanding": 1, "strategy_reassessment": 5}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 7}, "lifecycle_recovery": {"completed": 4}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 9}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 5}}` |
| cavebots strategic request types | `{"controller_development": 4, "indicator_discovery": 8, "lifecycle_recovery": 3, "mechanics_discovery": 1, "minimal_coaching": 13, "objective_understanding": 1, "strategy_reassessment": 7}` |
| cavebots strategic request outcomes | `{"controller_development": {"completed": 4}, "indicator_discovery": {"completed": 8}, "lifecycle_recovery": {"completed": 3}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 13}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 7}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"controller_development": 1, "indicator_discovery": 5, "lifecycle_recovery": 1, "mechanics_discovery": 2, "minimal_coaching": 9, "objective_understanding": 1, "strategy_reassessment": 5}` |
| off_line strategic request outcomes | `{"controller_development": {"completed": 1}, "indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 1}, "mechanics_discovery": {"completed": 2}, "minimal_coaching": {"completed": 9}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 5}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10 | 300.0 | 300.0 | historical_context | False | 0.0577803786100441 | 0.029780871943394814 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.08139474944656108 |

## Capability Health Summary

Catalogue v1; 4 episodes and 53057 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 5156 | 1261 | **PASS** | Produced 5156 successful outputs across 4 activations; 1261 runtime errors were recorded. Evidence: episode.started, model.response, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 5154 | 2241 | 5447 | 1261 | **PASS** | Produced 5447 successful outputs across 2241 activations; 1261 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 5156 | 5156 | 5156 | 1261 | **PASS** | Produced 5156 successful outputs across 5156 activations; 1261 runtime errors were recorded. Evidence: cpu.visual_assessment, model.response, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 5156 | 231 | 224 | 1261 | **PASS** | Produced 224 successful outputs across 231 activations; 1261 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, model.response, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 5154 | 130 | 3960 | 0 | **PASS** | Produced 3960 successful outputs across 130 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 10310 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 10310 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 5156 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5156 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 4 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 52 | 73 | 0 | 3 | **FAIL** | Activated 73 times but produced no successful outputs; 3 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 4291 | 23 | 0 | 0 | **FAIL** | Activated 23 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 5154 | 2237 | 1789 | 0 | **PASS** | Produced 1789 successful outputs across 2237 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 724 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 724 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 9632 | 2241 | 1793 | 0 | **PASS** | Produced 1793 successful outputs across 2241 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 176 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.mechanics_experiment, strategy.event. |
| Tactical inference | Yes | 5154 | 2972 | 0 | 1260 | **FAIL** | Activated 2972 times but produced no successful outputs; 1260 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 5154 | 1486 | 1171 | 0 | **PASS** | Produced 1171 successful outputs across 1486 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 1038 | 1038 | 1038 | 0 | **PASS** | Produced 1038 successful outputs across 1038 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 4835 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 5156 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 5156 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 5156 | 5156 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | No | 5156 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 130 | 130 | 0 | 0 | **FAIL** | Activated 130 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | No | 10312 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 5156 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 5156 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 10310 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 5154 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1495 | 360 | **PASS** | Produced 1495 successful outputs across 1 activations; 360 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 1493 | 650 | 1563 | 360 | **PASS** | Produced 1563 successful outputs across 650 activations; 360 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 1495 | 1495 | 1495 | 360 | **PASS** | Produced 1495 successful outputs across 1495 activations; 360 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 1495 | 1 | 0 | 360 | **FAIL** | Activated 1 times but produced no successful outputs; 360 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 1493 | 42 | 1287 | 0 | **PASS** | Produced 1287 successful outputs across 42 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2988 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2988 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 1495 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1495 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 8 | 12 | 0 | 0 | **FAIL** | Activated 12 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 1311 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 1493 | 649 | 504 | 0 | **PASS** | Produced 504 successful outputs across 649 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 202 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 202 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 2792 | 650 | 505 | 0 | **PASS** | Produced 505 successful outputs across 650 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 49 | 1 | 0 | 0 | **FAIL** | Activated 1 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.mechanics_experiment, strategy.event. |
| Tactical inference | Yes | 1493 | 810 | 0 | 360 | **FAIL** | Activated 810 times but produced no successful outputs; 360 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 1493 | 405 | 343 | 0 | **PASS** | Produced 343 successful outputs across 405 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 1352 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1495 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1495 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 1495 | 1495 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | No | 1495 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 42 | 42 | 0 | 0 | **FAIL** | Activated 42 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | No | 2990 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 1495 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1495 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 2988 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 1493 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 961 | 314 | **PASS** | Produced 961 successful outputs across 1 activations; 314 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 961 | 446 | 1079 | 314 | **PASS** | Produced 1079 successful outputs across 446 activations; 314 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 961 | 961 | 961 | 314 | **PASS** | Produced 961 successful outputs across 961 activations; 314 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 961 | 4 | 0 | 314 | **FAIL** | Activated 4 times but produced no successful outputs; 314 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 961 | 27 | 426 | 0 | **PASS** | Produced 426 successful outputs across 27 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 1922 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1922 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 961 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 961 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 23 | 29 | 0 | 1 | **FAIL** | Activated 29 times but produced no successful outputs; 1 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 775 | 15 | 0 | 0 | **FAIL** | Activated 15 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 961 | 445 | 322 | 0 | **PASS** | Produced 322 successful outputs across 445 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 192 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 192 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 1852 | 446 | 323 | 0 | **PASS** | Produced 323 successful outputs across 446 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 48 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 48 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 961 | 808 | 0 | 314 | **FAIL** | Activated 808 times but produced no successful outputs; 314 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 961 | 404 | 297 | 0 | **PASS** | Produced 297 successful outputs across 404 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 194 | 194 | 194 | 0 | **PASS** | Produced 194 successful outputs across 194 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 956 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 961 | 961 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | No | 961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 27 | 27 | 0 | 0 | **FAIL** | Activated 27 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | No | 1922 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1922 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1202 | 381 | **PASS** | Produced 1202 successful outputs across 1 activations; 381 runtime errors were recorded. Evidence: episode.started, model.response, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 1202 | 585 | 1199 | 381 | **PASS** | Produced 1199 successful outputs across 585 activations; 381 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 1202 | 1202 | 1202 | 381 | **PASS** | Produced 1202 successful outputs across 1202 activations; 381 runtime errors were recorded. Evidence: cpu.visual_assessment, model.response, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 1202 | 21 | 20 | 381 | **PASS** | Produced 20 successful outputs across 21 activations; 381 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, model.response, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 1202 | 37 | 895 | 0 | **PASS** | Produced 895 successful outputs across 37 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2404 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2404 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 1202 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1202 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 12 | 19 | 0 | 1 | **FAIL** | Activated 19 times but produced no successful outputs; 1 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 1023 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 1202 | 584 | 517 | 0 | **PASS** | Produced 517 successful outputs across 584 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 202 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 202 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 2371 | 585 | 518 | 0 | **PASS** | Produced 518 successful outputs across 585 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 49 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.mechanics_experiment, strategy.event. |
| Tactical inference | Yes | 1202 | 820 | 0 | 380 | **FAIL** | Activated 820 times but produced no successful outputs; 380 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 1202 | 410 | 338 | 0 | **PASS** | Produced 338 successful outputs across 410 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 242 | 242 | 242 | 0 | **PASS** | Produced 242 successful outputs across 242 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 1145 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1202 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1202 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 1202 | 1202 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | No | 1202 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 37 | 37 | 0 | 0 | **FAIL** | Activated 37 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | No | 2404 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 1202 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1202 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 2404 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 1202 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1498 | 206 | **PASS** | Produced 1498 successful outputs across 1 activations; 206 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 1498 | 560 | 1606 | 206 | **PASS** | Produced 1606 successful outputs across 560 activations; 206 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 1498 | 1498 | 1498 | 206 | **PASS** | Produced 1498 successful outputs across 1498 activations; 206 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 1498 | 205 | 204 | 206 | **PASS** | Produced 204 successful outputs across 205 activations; 206 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 1498 | 24 | 1352 | 0 | **PASS** | Produced 1352 successful outputs across 24 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2996 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 9 | 13 | 0 | 1 | **FAIL** | Activated 13 times but produced no successful outputs; 1 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 1182 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 1498 | 559 | 446 | 0 | **PASS** | Produced 446 successful outputs across 559 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 128 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 128 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 2617 | 560 | 447 | 0 | **PASS** | Produced 447 successful outputs across 560 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 30 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 30 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 1498 | 534 | 0 | 206 | **FAIL** | Activated 534 times but produced no successful outputs; 206 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 1498 | 267 | 193 | 0 | **PASS** | Produced 193 successful outputs across 267 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 1382 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 1498 | 1498 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 24 | 24 | 0 | 0 | **FAIL** | Activated 24 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | No | 2996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 2996 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 1498 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |

Raw evidence publication: `incomplete`; 8 files published; 2 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
