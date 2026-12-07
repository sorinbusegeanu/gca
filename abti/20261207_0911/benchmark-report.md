# Benchmark Report

## Configuration

- Validity: **invalid**
- Version / run: `V10.2` / `20261207_0911`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['off_line']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `354d95f096dc1dfa4575057a6d23e787043bac2a`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| off_line | complete | 46 | 0.058898847631242 | 60.0 | 5 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.058898847631242 | 0.058898847631242 | 0.058898847631242 | 0.058898847631242 | None |
| off_line | raw_score | 1 | 46.0 | 46.0 | 46.0 | 46.0 | None |
| off_line | normalized_score | 1 | 0.058898847631242 | 0.058898847631242 | 0.058898847631242 | 0.058898847631242 | None |

## Visual lifecycle and action execution

### off_line
- lifecycle_state_seconds: `{"active": 44.8, "title": 14.599999999999998}`
- lifecycle_state_percent: `{"active": 75.42, "title": 24.58}`
- lifecycle_transitions: `22`
- active_gameplay_s: `44.8`
- lifecycle_owned_s: `14.599999999999998`
- longest_lifecycle_without_input_s: `1.6000000000000005`
- cpu_suppressed_by_lifecycle: `73`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `10`
- score_resets: `[{"from": 15.0, "time_s": 6.2, "to": 1.0}, {"from": 9.0, "time_s": 10.2, "to": 2.0}, {"from": 15.0, "time_s": 14.2, "to": 2.0}, {"from": 17.0, "time_s": 18.2, "to": 3.0}, {"from": 13.0, "time_s": 22.2, "to": 4.0}, {"from": 46.0, "time_s": 30.2, "to": 1.0}, {"from": 46.0, "time_s": 39.2, "to": 3.0}, {"from": 19.0, "time_s": 44.2, "to": 5.0}, {"from": 12.0, "time_s": 48.2, "to": 2.0}, {"from": 14.0, "time_s": 53.2, "to": 4.0}]`
- score_gained_per_active_second: `1.0267857142857144`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `223`
- held_input_control_s: `319.79999999999995`
- dispatch_rate_hz: `3.7542087542087548`
- dispatched_actions: `206`
- completed_actions: `195`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.058898847631242**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 299, "mean": 0.138806, "p95": 0.1467}, "decision_latency_s": {"count": 299, "mean": 0.012364, "p95": 0.018}, "observation_to_action_latency_s": {"count": 299, "mean": 0.061261, "p95": 0.0688}, "screenshot_capture_latency_s": {"count": 299, "mean": 0.048897, "p95": 0.0512}}` |
| effective_actions | `205` |
| effective_actions_per_s | `3.416667` |
| model_calls | `5` |
| tokens | `{"completion_tokens": 2212, "prompt_tokens": 75520, "total_tokens": 77732}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |
| off_line strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 2, "objective_understanding": 1}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 2}, "objective_understanding": {"completed": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V9-score-validation | 60.0 | 60.0 | invalid_current_configuration | False | 0.025141378574477166 | 0.033757469056764834 |
| experiments | 60.0 | 60.0 | invalid_current_configuration | False | 0.1 | -0.041101152368758005 |

This benchmark is preserved as historical diagnostic evidence and excluded from controlled comparisons.

## Capability Health Summary

Catalogue v1; 1 episodes and 3957 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 0 | **PASS** | Produced 298 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 298 | 117 | 260 | 0 | **PASS** | Produced 260 successful outputs across 117 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 298 | 298 | 296 | 0 | **PASS** | Produced 296 successful outputs across 298 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 298 | 104 | 24 | 0 | **PASS** | Produced 24 successful outputs across 104 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 298 | 4 | 53 | 0 | **PASS** | Produced 53 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Entity tracking | Yes | 596 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 596 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 0 | 0 | **FAIL** | Activated 297 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 4 | 4 | 1 | 0 | **PASS** | Produced 1 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.indicator_measurement. |
| Objective reward learning | Yes | 1 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement, reward.objective_event. |
| Semantic learning | Yes | 298 | 116 | 57 | 0 | **PASS** | Produced 57 successful outputs across 116 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 24 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 24 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 531 | 117 | 57 | 0 | **PASS** | Produced 57 successful outputs across 117 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 6 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 6 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 298 | 281 | 139 | 0 | **PASS** | Produced 139 successful outputs across 281 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 298 | 141 | 1 | 0 | **PASS** | Produced 1 successful outputs across 141 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 520 | 34 | 17 | 0 | **PASS** | Produced 17 successful outputs across 34 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 295 | 0 | **PASS** | Produced 295 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 246 | 0 | **PASS** | Produced 246 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 290 | 0 | **PASS** | Produced 290 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 246 | 246 | 0 | **PASS** | Produced 246 successful outputs across 246 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 595 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 596 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 596 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 0 | **PASS** | Produced 298 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 298 | 117 | 260 | 0 | **PASS** | Produced 260 successful outputs across 117 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 298 | 298 | 296 | 0 | **PASS** | Produced 296 successful outputs across 298 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 298 | 104 | 24 | 0 | **PASS** | Produced 24 successful outputs across 104 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 298 | 4 | 53 | 0 | **PASS** | Produced 53 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Entity tracking | Yes | 596 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 596 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 0 | 0 | **FAIL** | Activated 297 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 4 | 4 | 1 | 0 | **PASS** | Produced 1 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.indicator_measurement. |
| Objective reward learning | Yes | 1 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement, reward.objective_event. |
| Semantic learning | Yes | 298 | 116 | 57 | 0 | **PASS** | Produced 57 successful outputs across 116 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 24 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 24 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 531 | 117 | 57 | 0 | **PASS** | Produced 57 successful outputs across 117 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 6 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 6 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 298 | 281 | 139 | 0 | **PASS** | Produced 139 successful outputs across 281 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 298 | 141 | 1 | 0 | **PASS** | Produced 1 successful outputs across 141 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 520 | 34 | 17 | 0 | **PASS** | Produced 17 successful outputs across 34 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 295 | 0 | **PASS** | Produced 295 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 246 | 0 | **PASS** | Produced 246 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 290 | 0 | **PASS** | Produced 290 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 246 | 246 | 0 | **PASS** | Produced 246 successful outputs across 246 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 595 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 596 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 596 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
