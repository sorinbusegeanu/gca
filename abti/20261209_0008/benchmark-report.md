# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.39` / `20261209_0008`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `141298a98e1c95f4e11669124a480c00e75e5c03`
- Tactical inference: enabled; model `Qwen/Qwen3.5-0.8B`; backend `http_chat`; precision `bfloat16`; thinking `off`; timeout=2.5s; TTL=2.0s; response `numeric`; warm-up `pending`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 3 | 0.0022197558268590455 | 60.0 | 6 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0022197558268590455 | 0.0022197558268590455 | 0.0022197558268590455 | 0.0022197558268590455 | None |
| blarglike | raw_score | 1 | 3.0 | 3.0 | 3.0 | 3.0 | None |
| blarglike | normalized_score | 1 | 0.0022197558268590455 | 0.0022197558268590455 | 0.0022197558268590455 | 0.0022197558268590455 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"active": 30.4, "failure": 1.1999999999999993, "success": 16.400000000000002, "title": 1.2000000000000002, "uncertain": 10.199999999999996}`
- lifecycle_state_percent: `{"active": 51.18, "failure": 2.02, "success": 27.61, "title": 2.02, "uncertain": 17.17}`
- lifecycle_transitions: `11`
- active_gameplay_s: `30.4`
- lifecycle_owned_s: `18.8`
- longest_lifecycle_without_input_s: `13.799999999999997`
- cpu_suppressed_by_lifecycle: `95`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `4.6`
- death_count: `0`
- restart_latency_mean_s: `4.699999999999998`
- restart_count: `6`
- score_reset_count: `2`
- score_resets: `[{"from": 3.0, "time_s": 18.2, "to": 0.0}, {"from": 1.0, "time_s": 32.2, "to": 0.0}]`
- score_gained_per_active_second: `0.09868421052631579`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `199`
- held_input_control_s: `273.59999999999997`
- dispatch_rate_hz: `3.3501683501683504`
- dispatched_actions: `196`
- completed_actions: `196`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0022197558268590455**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 299, "mean": 0.156177, "p95": 0.1767}, "decision_latency_s": {"count": 299, "mean": 0.035051, "p95": 0.0461}, "observation_to_action_latency_s": {"count": 299, "mean": 0.112496, "p95": 0.1319}, "screenshot_capture_latency_s": {"count": 299, "mean": 0.077445, "p95": 0.0884}}` |
| effective_actions | `205` |
| effective_actions_per_s | `3.416667` |
| model_calls | `6` |
| tokens | `{"completion_tokens": 3288, "prompt_tokens": 102376, "total_tokens": 105664}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |
| blarglike strategic request types | `{"entity_discovery": 1, "indicator_discovery": 1, "lifecycle_recovery": 1, "objective_understanding": 2}` |
| blarglike strategic request outcomes | `{"entity_discovery": {"completed": 1}, "indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"cancelled": 1, "completed": 1}, "objective_understanding": {"completed": 2}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.38 | 60.0 | 60.0 | controlled_comparison | True | 0.0 | 0.0022197558268590455 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.17427208217296694 |

## Capability Health Summary

Catalogue v1; 1 episodes and 5745 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 7 | **PASS** | Produced 298 successful outputs across 1 activations; 7 runtime errors were recorded. Evidence: episode.started, lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| CPU exploration and action execution | Yes | 298 | 185 | 202 | 7 | **PASS** | Produced 202 successful outputs across 185 activations; 7 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, lifecycle.evidence. |
| Visual capture and processing | Yes | 298 | 298 | 10 | 7 | **PASS** | Produced 10 successful outputs across 298 activations; 7 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Lifecycle recognition and recovery | Yes | 298 | 178 | 29 | 7 | **PASS** | Produced 29 successful outputs across 178 activations; 7 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 298 | 5 | 97 | 0 | **PASS** | Produced 97 successful outputs across 5 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 5 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 596 | 356 | 193 | 0 | **PASS** | Produced 193 successful outputs across 356 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 26 | 0 | **PASS** | Produced 26 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 2 | 2 | 1 | 0 | **PASS** | Produced 1 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 8 | 8 | 0 | 0 | **FAIL** | Activated 8 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 38 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 298 | 184 | 51 | 0 | **PASS** | Produced 51 successful outputs across 184 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 23 | 80 | 0 | 0 | **FAIL** | Activated 80 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: behavior.lifecycle, strategy.event. |
| Productive persistence | Yes | 667 | 185 | 51 | 0 | **PASS** | Produced 51 successful outputs across 185 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 3 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 298 | 596 | 286 | 0 | **PASS** | Produced 286 successful outputs across 596 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 298 | 298 | 101 | 0 | **PASS** | Produced 101 successful outputs across 298 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 496 | 124 | 32 | 0 | **PASS** | Produced 32 successful outputs across 124 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 280 | 0 | **PASS** | Produced 280 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 272 | 0 | **PASS** | Produced 272 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 294 | 0 | **PASS** | Produced 294 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 5 | 5 | 0 | 0 | **FAIL** | Activated 5 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 293 | 293 | 0 | **PASS** | Produced 293 successful outputs across 293 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 288 | 288 | 0 | **PASS** | Produced 288 successful outputs across 288 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 596 | 18 | 18 | 0 | **PASS** | Produced 18 successful outputs across 18 activations; 0 runtime errors were recorded. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 7 | **PASS** | Produced 298 successful outputs across 1 activations; 7 runtime errors were recorded. Evidence: episode.started, lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| CPU exploration and action execution | Yes | 298 | 185 | 202 | 7 | **PASS** | Produced 202 successful outputs across 185 activations; 7 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, lifecycle.evidence. |
| Visual capture and processing | Yes | 298 | 298 | 10 | 7 | **PASS** | Produced 10 successful outputs across 298 activations; 7 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Lifecycle recognition and recovery | Yes | 298 | 178 | 29 | 7 | **PASS** | Produced 29 successful outputs across 178 activations; 7 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 298 | 5 | 97 | 0 | **PASS** | Produced 97 successful outputs across 5 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 5 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 596 | 356 | 193 | 0 | **PASS** | Produced 193 successful outputs across 356 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 26 | 0 | **PASS** | Produced 26 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 2 | 2 | 1 | 0 | **PASS** | Produced 1 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 8 | 8 | 0 | 0 | **FAIL** | Activated 8 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 38 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 298 | 184 | 51 | 0 | **PASS** | Produced 51 successful outputs across 184 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 23 | 80 | 0 | 0 | **FAIL** | Activated 80 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: behavior.lifecycle, strategy.event. |
| Productive persistence | Yes | 667 | 185 | 51 | 0 | **PASS** | Produced 51 successful outputs across 185 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 3 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 298 | 596 | 286 | 0 | **PASS** | Produced 286 successful outputs across 596 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 298 | 298 | 101 | 0 | **PASS** | Produced 101 successful outputs across 298 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 496 | 124 | 32 | 0 | **PASS** | Produced 32 successful outputs across 124 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 280 | 0 | **PASS** | Produced 280 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 272 | 0 | **PASS** | Produced 272 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 294 | 0 | **PASS** | Produced 294 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 5 | 5 | 0 | 0 | **FAIL** | Activated 5 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 293 | 293 | 0 | **PASS** | Produced 293 successful outputs across 293 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 288 | 288 | 0 | **PASS** | Produced 288 successful outputs across 288 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 596 | 18 | 18 | 0 | **PASS** | Produced 18 successful outputs across 18 activations; 0 runtime errors were recorded. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
