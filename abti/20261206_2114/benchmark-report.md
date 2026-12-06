# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2` / `20261206_2114`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `c8d629c28ab54361d8ad8d98078c8547f2f56016`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 0 | 0.0 | 300.0 | 0 | 0 | 734 |
| blarglike | complete | 0 | 0.0 | 300.0 | 0 | 0 | 588 |
| cavebots | complete | 90 | 0.15 | 300.0 | 0 | 0 | 220 |
| off_line | complete | 47 | 0.06017925736235595 | 300.0 | 0 | 0 | 7 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.05254481434058898 | 0.05254481434058898 | 0.05254481434058898 | 0.05254481434058898 | None |
| asteroid_capitalist | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 90.0 | 90.0 | 90.0 | 90.0 | None |
| cavebots | normalized_score | 1 | 0.15 | 0.15 | 0.15 | 0.15 | None |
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
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `N/A`
- held_input_control_s: `N/A`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `N/A`
- completed_actions: `N/A`
- cancelled_actions: `N/A`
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
- completed_actions: `N/A`
- cancelled_actions: `N/A`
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
- physical_inputs: `874`
- held_input_control_s: `1985.0`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `874`
- completed_actions: `134`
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
- score_resets: `[{"from": 39.0, "time_s": 13.0, "to": 4.0}, {"from": 10.0, "time_s": 17.4, "to": 2.0}, {"from": 8.0, "time_s": 20.4, "to": 2.0}, {"from": 46.0, "time_s": 103.0, "to": 2.0}, {"from": 26.0, "time_s": 112.0, "to": 4.0}, {"from": 47.0, "time_s": 121.8, "to": 1.0}, {"from": 26.0, "time_s": 128.4, "to": 3.0}, {"from": 14.0, "time_s": 131.4, "to": 1.0}, {"from": 7.0, "time_s": 177.0, "to": 3.0}, {"from": 10.0, "time_s": 205.2, "to": 4.0}, {"from": 20.0, "time_s": 230.0, "to": 5.0}, {"from": 45.0, "time_s": 251.2, "to": 4.0}, {"from": 8.0, "time_s": 254.2, "to": 4.0}, {"from": 8.0, "time_s": 257.2, "to": 1.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `941`
- held_input_control_s: `1743.2`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `791`
- completed_actions: `224`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.05254481434058898**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 3845, "mean": 0.146562, "p95": 0.2948}, "decision_latency_s": {"count": 3845, "mean": 0.133501, "p95": 0.1795}, "observation_to_action_latency_s": {"count": 3845, "mean": 0.193255, "p95": 0.2666}, "screenshot_capture_latency_s": {"count": 3845, "mean": 0.059754, "p95": 0.0924}}` |
| effective_actions | `1577` |
| effective_actions_per_s | `1.314167` |
| model_calls | `0` |
| tokens | `{"completion_tokens": 0, "prompt_tokens": 0, "total_tokens": 0}` |
| execution_errors | `0` |
| decision_timeouts | `1549` |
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
| V8.8.9 | 300.0 | 300.0 | historical_context | False | 0.08756125055343891 | -0.03501643621284993 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.11641118565941101 |

## Capability Health Summary

Catalogue v1; 4 episodes and 21125 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 3637 | 914 | **PASS** | Produced 3637 successful outputs across 4 activations; 914 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 2040 | 90 | 2173 | 914 | **PASS** | Produced 2173 successful outputs across 90 activations; 914 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 3637 | 139 | 138 | 914 | **PASS** | Produced 138 successful outputs across 139 activations; 914 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 3637 | 608 | 585 | 914 | **PASS** | Produced 585 successful outputs across 608 activations; 914 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 2040 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2040 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 5677 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5677 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 53 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 53 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 2040 | 90 | 33 | 0 | **PASS** | Produced 33 successful outputs across 90 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 378 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 378 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 2218 | 90 | 33 | 0 | **PASS** | Produced 33 successful outputs across 90 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 50 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 50 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 2040 | 3465 | 0 | 914 | **FAIL** | Activated 3465 times but produced no successful outputs; 914 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 2040 | 1733 | 0 | 0 | **FAIL** | Activated 1733 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 774 | 774 | 774 | 0 | **PASS** | Produced 774 successful outputs across 774 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 1815 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1815 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched. |
| Camera movement estimation and compensation | Yes | 3637 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3637 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 3637 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3637 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 53 | 53 | 0 | 0 | **FAIL** | Activated 53 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | Yes | 3637 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3637 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | Yes | 3690 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3690 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 3637 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3637 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | Yes | 3637 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3637 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | Yes | 2093 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2093 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 2040 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2040 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 734 | 92 | **PASS** | Produced 734 successful outputs across 1 activations; 92 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 0 | 22 | 0 | 92 | **FAIL** | Activated 22 times but produced no successful outputs; 92 runtime errors were recorded. Evidence: learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 734 | 35 | 35 | 92 | **PASS** | Produced 35 successful outputs across 35 activations; 92 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 734 | 1 | 0 | 92 | **FAIL** | Activated 1 times but produced no successful outputs; 92 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 734 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 734 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Dynamic CPU candidate generation | Yes | 16 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 16 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 0 | 22 | 0 | 0 | **FAIL** | Activated 22 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.action_trial. |
| Reusable behaviours | Yes | 64 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 64 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 42 | 22 | 0 | 0 | **FAIL** | Activated 22 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | Yes | 0 | 1065 | 0 | 92 | **FAIL** | Activated 1065 times but produced no successful outputs; 92 runtime errors were recorded. Evidence: tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 0 | 533 | 0 | 0 | **FAIL** | Activated 533 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: tactical.request. |
| Local evaluator scoring | Yes | 154 | 154 | 154 | 0 | **PASS** | Produced 154 successful outputs across 154 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Camera movement estimation and compensation | Yes | 734 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 734 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 734 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 734 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 16 | 16 | 0 | 0 | **FAIL** | Activated 16 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | Yes | 734 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 734 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | Yes | 750 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 750 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 734 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 734 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | Yes | 734 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 734 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | Yes | 16 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 16 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 588 | 295 | **PASS** | Produced 588 successful outputs across 1 activations; 295 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 0 | 16 | 0 | 295 | **FAIL** | Activated 16 times but produced no successful outputs; 295 runtime errors were recorded. Evidence: learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 588 | 21 | 20 | 295 | **PASS** | Produced 20 successful outputs across 21 activations; 295 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 588 | 20 | 0 | 295 | **FAIL** | Activated 20 times but produced no successful outputs; 295 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 588 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 588 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Dynamic CPU candidate generation | Yes | 7 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 7 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 0 | 16 | 0 | 0 | **FAIL** | Activated 16 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.action_trial. |
| Reusable behaviours | Yes | 84 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 84 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 32 | 16 | 0 | 0 | **FAIL** | Activated 16 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | Yes | 0 | 594 | 0 | 295 | **FAIL** | Activated 594 times but produced no successful outputs; 295 runtime errors were recorded. Evidence: tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 0 | 297 | 0 | 0 | **FAIL** | Activated 297 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: tactical.request. |
| Local evaluator scoring | Yes | 148 | 148 | 148 | 0 | **PASS** | Produced 148 successful outputs across 148 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Camera movement estimation and compensation | Yes | 588 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 588 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 588 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 588 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 7 | 7 | 0 | 0 | **FAIL** | Activated 7 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | Yes | 588 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 588 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | Yes | 595 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 595 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 588 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 588 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | Yes | 588 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 588 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | Yes | 7 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 7 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1244 | 303 | **PASS** | Produced 1244 successful outputs across 1 activations; 303 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 1004 | 41 | 1008 | 303 | **PASS** | Produced 1008 successful outputs across 41 activations; 303 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 1244 | 68 | 68 | 303 | **PASS** | Produced 68 successful outputs across 68 activations; 303 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 1244 | 244 | 243 | 303 | **PASS** | Produced 243 successful outputs across 244 activations; 303 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 1004 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1004 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2248 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2248 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 28 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 28 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 1004 | 41 | 25 | 0 | **PASS** | Produced 25 successful outputs across 41 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 108 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 108 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 1086 | 41 | 25 | 0 | **PASS** | Produced 25 successful outputs across 41 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 21 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 21 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 1004 | 792 | 0 | 303 | **FAIL** | Activated 792 times but produced no successful outputs; 303 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 1004 | 396 | 0 | 0 | **FAIL** | Activated 396 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 256 | 256 | 256 | 0 | **PASS** | Produced 256 successful outputs across 256 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 874 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 874 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched. |
| Camera movement estimation and compensation | Yes | 1244 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1244 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 1244 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1244 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 28 | 28 | 0 | 0 | **FAIL** | Activated 28 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | Yes | 1244 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1244 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | Yes | 1272 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1272 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 1244 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1244 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | Yes | 1244 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1244 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | Yes | 1032 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1032 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 1004 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1004 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1071 | 224 | **PASS** | Produced 1071 successful outputs across 1 activations; 224 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 1036 | 11 | 1165 | 224 | **PASS** | Produced 1165 successful outputs across 11 activations; 224 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 1071 | 15 | 15 | 224 | **PASS** | Produced 15 successful outputs across 15 activations; 224 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 1071 | 343 | 342 | 224 | **PASS** | Produced 342 successful outputs across 343 activations; 224 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 1036 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1036 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2107 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2107 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 2 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 1036 | 11 | 8 | 0 | **PASS** | Produced 8 successful outputs across 11 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 122 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 122 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 1058 | 11 | 8 | 0 | **PASS** | Produced 8 successful outputs across 11 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 29 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 29 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 1036 | 1014 | 0 | 224 | **FAIL** | Activated 1014 times but produced no successful outputs; 224 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 1036 | 507 | 0 | 0 | **FAIL** | Activated 507 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 216 | 216 | 216 | 0 | **PASS** | Produced 216 successful outputs across 216 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 941 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 941 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched. |
| Camera movement estimation and compensation | Yes | 1071 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1071 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 1071 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1071 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 2 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | Yes | 1071 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1071 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | Yes | 1073 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1073 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 1071 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1071 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | Yes | 1071 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1071 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | Yes | 1038 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1038 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 1036 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1036 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
