# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10` / `20261206_1618`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `a084042d1ca62ca306e559b68eb6db74cd0be468`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 10 | 0.001736111111111111 | 300.0 | 27 | 0 | 0 |
| blarglike | complete | 1 | 0.0 | 300.0 | 20 | 0 | 0 |
| cavebots | complete | 90 | 0.15 | 300.0 | 21 | 0 | 0 |
| off_line | complete | 62 | 0.0793854033290653 | 300.0 | 28 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0577803786100441 | 0.0577803786100441 | 0.0577803786100441 | 0.0577803786100441 | None |
| asteroid_capitalist | raw_score | 1 | 10.0 | 10.0 | 10.0 | 10.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.001736111111111111 | 0.001736111111111111 | 0.001736111111111111 | 0.001736111111111111 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 90.0 | 90.0 | 90.0 | 90.0 | None |
| cavebots | normalized_score | 1 | 0.15 | 0.15 | 0.15 | 0.15 | None |
| off_line | raw_score | 1 | 62.0 | 62.0 | 62.0 | 62.0 | None |
| off_line | normalized_score | 1 | 0.0793854033290653 | 0.0793854033290653 | 0.0793854033290653 | 0.0793854033290653 | None |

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
- score_resets: `[{"from": 10.0, "time_s": 284.6, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `N/A`
- held_input_control_s: `N/A`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `N/A`
- completed_actions: `0`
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
- physical_inputs: `N/A`
- held_input_control_s: `N/A`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `N/A`
- completed_actions: `0`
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
- score_reset_count: `2`
- score_resets: `[{"from": 90.0, "time_s": 182.2, "to": 0.0}, {"from": 89.0, "time_s": 293.2, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `N/A`
- held_input_control_s: `N/A`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `N/A`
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
- score_reset_count: `18`
- score_resets: `[{"from": 40.0, "time_s": 11.2, "to": 1.0}, {"from": 10.0, "time_s": 16.2, "to": 4.0}, {"from": 8.0, "time_s": 19.2, "to": 2.0}, {"from": 46.0, "time_s": 37.2, "to": 4.0}, {"from": 46.0, "time_s": 45.2, "to": 4.0}, {"from": 46.0, "time_s": 53.2, "to": 4.0}, {"from": 62.0, "time_s": 97.2, "to": 1.0}, {"from": 43.0, "time_s": 105.2, "to": 1.0}, {"from": 42.0, "time_s": 150.2, "to": 4.0}, {"from": 46.0, "time_s": 158.2, "to": 4.0}, {"from": 47.0, "time_s": 178.2, "to": 1.0}, {"from": 43.0, "time_s": 186.2, "to": 1.0}, {"from": 42.0, "time_s": 194.2, "to": 2.0}, {"from": 30.0, "time_s": 225.2, "to": 1.0}, {"from": 44.0, "time_s": 250.2, "to": 2.0}, {"from": 44.0, "time_s": 258.2, "to": 2.0}, {"from": 44.0, "time_s": 266.2, "to": 2.0}, {"from": 46.0, "time_s": 295.2, "to": 2.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `N/A`
- held_input_control_s: `N/A`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `N/A`
- completed_actions: `105`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.0577803786100441**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5992, "mean": 0.123925, "p95": 0.1536}, "decision_latency_s": {"count": 5992, "mean": 0.035273, "p95": 0.0486}, "observation_to_action_latency_s": {"count": 5992, "mean": 0.092533, "p95": 0.1241}, "screenshot_capture_latency_s": {"count": 5992, "mean": 0.05726, "p95": 0.0813}}` |
| effective_actions | `5796` |
| effective_actions_per_s | `4.83` |
| model_calls | `96` |
| tokens | `{"completion_tokens": 45978, "prompt_tokens": 1772725, "total_tokens": 1818703}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 6, "mechanics_discovery": 4, "minimal_coaching": 9, "objective_understanding": 1, "strategy_reassessment": 2}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 6}, "mechanics_discovery": {"completed": 4}, "minimal_coaching": {"completed": 9}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 2}}` |
| blarglike strategic request types | `{"indicator_discovery": 6, "lifecycle_recovery": 3, "minimal_coaching": 6, "objective_understanding": 1, "strategy_reassessment": 4}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 6}, "lifecycle_recovery": {"completed": 3}, "minimal_coaching": {"completed": 6}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 4}}` |
| cavebots strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 3, "mechanics_discovery": 1, "minimal_coaching": 7, "objective_understanding": 1, "strategy_reassessment": 3}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 3}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 7}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"controller_development": 5, "indicator_discovery": 6, "lifecycle_recovery": 1, "mechanics_discovery": 2, "minimal_coaching": 9, "objective_understanding": 1, "strategy_reassessment": 3}` |
| off_line strategic request outcomes | `{"controller_development": {"completed": 5}, "indicator_discovery": {"completed": 6}, "lifecycle_recovery": {"completed": 1}, "mechanics_discovery": {"completed": 2}, "minimal_coaching": {"completed": 9}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V9 | 300.0 | 300.0 | historical_context | False | 0.06198279004837104 | -0.00420241143832694 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.1111756213899559 |

## Capability Health Summary

Catalogue v1; 4 episodes and 41170 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 11976 | 1 | **PASS** | Produced 11976 successful outputs across 4 activations; 1 runtime errors were recorded. Evidence: agent.decision, episode.started, model.response, observation.available. |
| CPU exploration and action execution | Yes | 5988 | 2982 | 105 | 1 | **PASS** | Produced 105 successful outputs across 2982 activations; 1 runtime errors were recorded. Evidence: action.execution, agent.decision, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 5988 | 11976 | 5988 | 1 | **PASS** | Produced 5988 successful outputs across 11976 activations; 1 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, model.response, observation.available. |
| Lifecycle recognition and recovery | Yes | 5988 | 500 | 495 | 1 | **PASS** | Produced 495 successful outputs across 500 activations; 1 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, model.response, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 5988 | 94 | 3732 | 0 | **PASS** | Produced 3732 successful outputs across 94 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 4 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: capability.validation_failed. |
| Entity tracking | Yes | 11976 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 11976 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 5988 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5988 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 4 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 44 | 62 | 0 | 0 | **FAIL** | Activated 62 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 5744 | 18 | 0 | 0 | **FAIL** | Activated 18 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 5988 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5988 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 362 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 362 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 11953 | 2982 | 2621 | 0 | **PASS** | Produced 2621 successful outputs across 2982 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 53 | 13 | 0 | 0 | **FAIL** | Activated 13 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.mechanics_experiment, strategy.event. |
| Tactical inference | Yes | 5988 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5988 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Adaptive tactical visual input | Yes | 5988 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5988 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Local evaluator scoring | No | 1204 | 1204 | 1204 | 0 | **DISABLED** | Configuration disables this capability. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 5988 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5988 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: spatial.world_state. |
| Camera movement estimation and compensation | Yes | 5988 | 5988 | 5749 | 0 | **PASS** | Produced 5749 successful outputs across 5988 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 5988 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5988 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 11976 | 11976 | 0 | 0 | **FAIL** | Activated 11976 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 5988 | 5988 | 0 | 0 | **FAIL** | Activated 5988 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 94 | 94 | 0 | 0 | **FAIL** | Activated 94 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 2992 | 0 | **PASS** | Produced 2992 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: agent.decision, episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1496 | 734 | 0 | 0 | **FAIL** | Activated 734 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Visual capture and processing | Yes | 1496 | 2992 | 1496 | 0 | **PASS** | Produced 1496 successful outputs across 2992 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Lifecycle recognition and recovery | Yes | 1496 | 1 | 0 | 0 | **FAIL** | Activated 1 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1496 | 27 | 1220 | 0 | **PASS** | Produced 1220 successful outputs across 27 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2992 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2992 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 1496 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1496 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 8 | 12 | 0 | 0 | **FAIL** | Activated 12 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 1252 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 1496 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1496 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 77 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 77 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 2963 | 734 | 704 | 0 | **PASS** | Produced 704 successful outputs across 734 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 8 | 1 | 0 | 0 | **FAIL** | Activated 1 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.mechanics_experiment, strategy.event. |
| Tactical inference | Yes | 1496 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1496 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Adaptive tactical visual input | Yes | 1496 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1496 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Local evaluator scoring | No | 301 | 301 | 301 | 0 | **DISABLED** | Configuration disables this capability. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 1496 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1496 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1496 | 1496 | 1324 | 0 | **PASS** | Produced 1324 successful outputs across 1496 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1496 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1496 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 2992 | 2992 | 0 | 0 | **FAIL** | Activated 2992 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1496 | 1496 | 0 | 0 | **FAIL** | Activated 1496 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 27 | 27 | 0 | 0 | **FAIL** | Activated 27 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 2992 | 0 | **PASS** | Produced 2992 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: agent.decision, episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1496 | 764 | 0 | 0 | **FAIL** | Activated 764 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Visual capture and processing | Yes | 1496 | 2992 | 1496 | 0 | **PASS** | Produced 1496 successful outputs across 2992 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Lifecycle recognition and recovery | Yes | 1496 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1496 | 20 | 567 | 0 | **PASS** | Produced 567 successful outputs across 20 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2992 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2992 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 1496 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1496 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 12 | 17 | 0 | 0 | **FAIL** | Activated 17 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 1133 | 5 | 0 | 0 | **FAIL** | Activated 5 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 1496 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1496 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 97 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 97 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 3023 | 764 | 650 | 0 | **PASS** | Produced 650 successful outputs across 764 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 7 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 7 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 1496 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1496 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Adaptive tactical visual input | Yes | 1496 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1496 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Local evaluator scoring | No | 301 | 301 | 301 | 0 | **DISABLED** | Configuration disables this capability. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 1496 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1496 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1496 | 1496 | 1494 | 0 | **PASS** | Produced 1494 successful outputs across 1496 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1496 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1496 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 2992 | 2992 | 0 | 0 | **FAIL** | Activated 2992 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1496 | 1496 | 0 | 0 | **FAIL** | Activated 1496 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 20 | 20 | 0 | 0 | **FAIL** | Activated 20 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 2996 | 1 | **PASS** | Produced 2996 successful outputs across 1 activations; 1 runtime errors were recorded. Evidence: agent.decision, episode.started, model.response, observation.available. |
| CPU exploration and action execution | Yes | 1498 | 749 | 0 | 1 | **FAIL** | Activated 749 times but produced no successful outputs; 1 runtime errors were recorded. Evidence: agent.decision, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 1498 | 2996 | 1498 | 1 | **PASS** | Produced 1498 successful outputs across 2996 activations; 1 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, model.response, observation.available. |
| Lifecycle recognition and recovery | Yes | 1498 | 93 | 92 | 1 | **PASS** | Produced 92 successful outputs across 93 activations; 1 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, model.response, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1498 | 20 | 596 | 0 | **PASS** | Produced 596 successful outputs across 20 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 4 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: capability.validation_failed. |
| Entity tracking | Yes | 2996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2996 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 13 | 17 | 0 | 0 | **FAIL** | Activated 17 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 689 | 7 | 0 | 0 | **FAIL** | Activated 7 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 88 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 88 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 2998 | 749 | 722 | 0 | **PASS** | Produced 722 successful outputs across 749 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 8 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.mechanics_experiment, strategy.event. |
| Tactical inference | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Adaptive tactical visual input | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Local evaluator scoring | No | 301 | 301 | 301 | 0 | **DISABLED** | Configuration disables this capability. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1498 | 1498 | 1485 | 0 | **PASS** | Produced 1485 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 2996 | 2996 | 0 | 0 | **FAIL** | Activated 2996 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1498 | 1498 | 0 | 0 | **FAIL** | Activated 1498 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 20 | 20 | 0 | 0 | **FAIL** | Activated 20 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 2996 | 0 | **PASS** | Produced 2996 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: agent.decision, episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1498 | 735 | 105 | 0 | **PASS** | Produced 105 successful outputs across 735 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, learning.action_trial. |
| Visual capture and processing | Yes | 1498 | 2996 | 1498 | 0 | **PASS** | Produced 1498 successful outputs across 2996 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Lifecycle recognition and recovery | Yes | 1498 | 404 | 403 | 0 | **PASS** | Produced 403 successful outputs across 404 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1498 | 27 | 1349 | 0 | **PASS** | Produced 1349 successful outputs across 27 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2996 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2996 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 11 | 16 | 0 | 0 | **FAIL** | Activated 16 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 1250 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 100 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 100 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 2969 | 735 | 545 | 0 | **PASS** | Produced 545 successful outputs across 735 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 30 | 9 | 0 | 0 | **FAIL** | Activated 9 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.mechanics_experiment, strategy.event. |
| Tactical inference | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Adaptive tactical visual input | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Local evaluator scoring | No | 301 | 301 | 301 | 0 | **DISABLED** | Configuration disables this capability. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1498 | 1498 | 1446 | 0 | **PASS** | Produced 1446 successful outputs across 1498 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1498 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1498 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 2996 | 2996 | 0 | 0 | **FAIL** | Activated 2996 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1498 | 1498 | 0 | 0 | **FAIL** | Activated 1498 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 27 | 27 | 0 | 0 | **FAIL** | Activated 27 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |

Raw evidence publication: `incomplete`; 9 files published; 1 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
