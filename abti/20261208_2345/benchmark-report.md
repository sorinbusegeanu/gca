# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.38` / `20261208_2345`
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
| blarglike | complete | 1 | 0.0 | 60.0 | 5 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"active": 35.599999999999994, "success": 4.799999999999999, "title": 1.2000000000000002, "uncertain": 17.799999999999997}`
- lifecycle_state_percent: `{"active": 59.93, "success": 8.08, "title": 2.02, "uncertain": 29.97}`
- lifecycle_transitions: `15`
- active_gameplay_s: `35.599999999999994`
- lifecycle_owned_s: `5.999999999999999`
- longest_lifecycle_without_input_s: `0.8000000000000043`
- cpu_suppressed_by_lifecycle: `30`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `6.0`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `4`
- score_resets: `[{"from": 1.0, "time_s": 14.2, "to": 0.0}, {"from": 1.0, "time_s": 26.2, "to": 0.0}, {"from": 1.0, "time_s": 39.2, "to": 0.0}, {"from": 1.0, "time_s": 52.2, "to": 0.0}]`
- score_gained_per_active_second: `0.028089887640449444`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `272`
- held_input_control_s: `276.79999999999995`
- dispatch_rate_hz: `4.57912457912458`
- dispatched_actions: `272`
- completed_actions: `272`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 299, "mean": 0.152658, "p95": 0.1712}, "decision_latency_s": {"count": 299, "mean": 0.035698, "p95": 0.0461}, "observation_to_action_latency_s": {"count": 299, "mean": 0.111237, "p95": 0.1238}, "screenshot_capture_latency_s": {"count": 299, "mean": 0.075539, "p95": 0.0853}}` |
| effective_actions | `273` |
| effective_actions_per_s | `4.55` |
| model_calls | `5` |
| tokens | `{"completion_tokens": 2305, "prompt_tokens": 75255, "total_tokens": 77560}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |
| blarglike strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 1, "objective_understanding": 2}` |
| blarglike strategic request outcomes | `{"entity_discovery": {"cancelled": 1}, "indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 2}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.37 | 60.0 | 60.0 | controlled_comparison | True | 0.0011098779134295228 | -0.0011098779134295228 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.17649183799982598 |

## Capability Health Summary

Catalogue v1; 1 episodes and 6118 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 0 | **PASS** | Produced 298 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 298 | 215 | 272 | 0 | **PASS** | Produced 272 successful outputs across 215 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 298 | 298 | 28 | 0 | **PASS** | Produced 28 successful outputs across 298 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 298 | 132 | 8 | 0 | **PASS** | Produced 8 successful outputs across 132 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 298 | 4 | 100 | 0 | **PASS** | Produced 100 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Entity tracking | Yes | 596 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 596 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 0 | 0 | **FAIL** | Activated 297 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 2 | 2 | 1 | 0 | **PASS** | Produced 1 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 197 | 197 | 115 | 0 | **PASS** | Produced 115 successful outputs across 197 activations; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.indicator_measurement, reward.measurement_skipped. |
| Objective reward learning | Yes | 104 | 251 | 0 | 0 | **FAIL** | Activated 251 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement, reward.measurement_skipped, reward.objective_event. |
| Semantic learning | Yes | 298 | 214 | 66 | 0 | **PASS** | Produced 66 successful outputs across 214 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 26 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 26 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 727 | 215 | 66 | 0 | **PASS** | Produced 66 successful outputs across 215 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 5 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 298 | 596 | 294 | 0 | **PASS** | Produced 294 successful outputs across 596 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 298 | 298 | 105 | 0 | **PASS** | Produced 105 successful outputs across 298 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 569 | 66 | 2 | 0 | **PASS** | Produced 2 successful outputs across 66 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 277 | 0 | **PASS** | Produced 277 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 269 | 0 | **PASS** | Produced 269 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 294 | 0 | **PASS** | Produced 294 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 295 | 295 | 0 | **PASS** | Produced 295 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 291 | 291 | 0 | **PASS** | Produced 291 successful outputs across 291 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 596 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 596 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 0 | **PASS** | Produced 298 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 298 | 215 | 272 | 0 | **PASS** | Produced 272 successful outputs across 215 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 298 | 298 | 28 | 0 | **PASS** | Produced 28 successful outputs across 298 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 298 | 132 | 8 | 0 | **PASS** | Produced 8 successful outputs across 132 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 298 | 4 | 100 | 0 | **PASS** | Produced 100 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Entity tracking | Yes | 596 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 596 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 0 | 0 | **FAIL** | Activated 297 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 2 | 2 | 1 | 0 | **PASS** | Produced 1 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 197 | 197 | 115 | 0 | **PASS** | Produced 115 successful outputs across 197 activations; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.indicator_measurement, reward.measurement_skipped. |
| Objective reward learning | Yes | 104 | 251 | 0 | 0 | **FAIL** | Activated 251 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement, reward.measurement_skipped, reward.objective_event. |
| Semantic learning | Yes | 298 | 214 | 66 | 0 | **PASS** | Produced 66 successful outputs across 214 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 26 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 26 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 727 | 215 | 66 | 0 | **PASS** | Produced 66 successful outputs across 215 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 5 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 298 | 596 | 294 | 0 | **PASS** | Produced 294 successful outputs across 596 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 298 | 298 | 105 | 0 | **PASS** | Produced 105 successful outputs across 298 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 569 | 66 | 2 | 0 | **PASS** | Produced 2 successful outputs across 66 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 277 | 0 | **PASS** | Produced 277 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 269 | 0 | **PASS** | Produced 269 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 294 | 0 | **PASS** | Produced 294 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 295 | 295 | 0 | **PASS** | Produced 295 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 291 | 291 | 0 | **PASS** | Produced 291 successful outputs across 291 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 596 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 596 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
