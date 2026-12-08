# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.12` / `blarg_v10212_compact_objective_indicators_60s`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `a44a181be4ce5ff2eb8ee2f5006a5a9a78d1560e`
- Tactical inference: enabled; model `Qwen/Qwen3.5-0.8B`; backend `http_chat`; precision `bfloat16`; thinking `off`; timeout=2.5s; TTL=2.0s; response `structured`; warm-up `pending`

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
- lifecycle_state_seconds: `{"active": 39.6, "success": 4.800000000000001, "title": 1.2000000000000002, "uncertain": 13.799999999999995}`
- lifecycle_state_percent: `{"active": 66.67, "success": 8.08, "title": 2.02, "uncertain": 23.23}`
- lifecycle_transitions: `14`
- active_gameplay_s: `39.6`
- lifecycle_owned_s: `6.000000000000001`
- longest_lifecycle_without_input_s: `0.8000000000000007`
- cpu_suppressed_by_lifecycle: `30`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `4.4`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `4`
- score_resets: `[{"from": 1.0, "time_s": 15.4, "to": 0.0}, {"from": 1.0, "time_s": 29.4, "to": 0.0}, {"from": 1.0, "time_s": 43.4, "to": 0.0}, {"from": 1.0, "time_s": 57.4, "to": 0.0}]`
- score_gained_per_active_second: `0.025252525252525252`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `271`
- held_input_control_s: `277.0`
- dispatch_rate_hz: `4.562289562289562`
- dispatched_actions: `271`
- completed_actions: `271`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 298, "mean": 0.156805, "p95": 0.1784}, "decision_latency_s": {"count": 298, "mean": 0.034668, "p95": 0.0428}, "observation_to_action_latency_s": {"count": 298, "mean": 0.110962, "p95": 0.1282}, "screenshot_capture_latency_s": {"count": 298, "mean": 0.076294, "p95": 0.0885}}` |
| effective_actions | `272` |
| effective_actions_per_s | `4.533333` |
| model_calls | `5` |
| tokens | `{"completion_tokens": 2551, "prompt_tokens": 94762, "total_tokens": 97313}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |
| blarglike strategic request types | `{"entity_discovery": 1, "lifecycle_recovery": 2, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"entity_discovery": {"completed": 1}, "indicator_discovery": {"cancelled": 1}, "lifecycle_recovery": {"completed": 2}, "objective_understanding": {"completed": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.11 | 60.0 | 60.0 | controlled_comparison | True | 0.0 | 0.0 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.17649183799982598 |

## Capability Health Summary

Catalogue v1; 1 episodes and 6192 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 297 | 2 | **PASS** | Produced 297 successful outputs across 1 activations; 2 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 297 | 141 | 271 | 2 | **PASS** | Produced 271 successful outputs across 141 activations; 2 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 297 | 297 | 26 | 2 | **PASS** | Produced 26 successful outputs across 297 activations; 2 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 297 | 111 | 8 | 2 | **PASS** | Produced 8 successful outputs across 111 activations; 2 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 297 | 4 | 15 | 0 | **PASS** | Produced 15 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.state_modified. |
| Entity discovery | Yes | 3 | 1 | 2 | 0 | **PASS** | Produced 2 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 594 | 85 | 40 | 0 | **PASS** | Produced 40 successful outputs across 85 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 297 | 296 | 0 | 0 | **FAIL** | Activated 296 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 420 | 419 | 0 | 0 | **FAIL** | Activated 419 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, objective.initialized, reward.indicator_measurement, reward.measurement_skipped. |
| Objective reward learning | Yes | 136 | 806 | 0 | 0 | **FAIL** | Activated 806 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement, reward.measurement_skipped, reward.objective_event. |
| Semantic learning | Yes | 297 | 140 | 134 | 0 | **PASS** | Produced 134 successful outputs across 140 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 25 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 25 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 578 | 141 | 134 | 0 | **PASS** | Produced 134 successful outputs across 141 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 5 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 297 | 355 | 172 | 2 | **PASS** | Produced 172 successful outputs across 355 activations; 2 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 297 | 178 | 76 | 0 | **PASS** | Produced 76 successful outputs across 178 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 567 | 93 | 0 | 0 | **FAIL** | Activated 93 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 297 | 296 | 278 | 0 | **PASS** | Produced 278 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 297 | 295 | 211 | 0 | **PASS** | Produced 211 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 593 | 593 | 0 | 0 | **FAIL** | Activated 593 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 297 | 296 | 293 | 0 | **PASS** | Produced 293 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 594 | 592 | 592 | 0 | **PASS** | Produced 592 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 593 | 294 | 294 | 0 | **PASS** | Produced 294 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 593 | 291 | 291 | 0 | **PASS** | Produced 291 successful outputs across 291 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 594 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 594 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 297 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 297 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 297 | 2 | **PASS** | Produced 297 successful outputs across 1 activations; 2 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 297 | 141 | 271 | 2 | **PASS** | Produced 271 successful outputs across 141 activations; 2 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 297 | 297 | 26 | 2 | **PASS** | Produced 26 successful outputs across 297 activations; 2 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 297 | 111 | 8 | 2 | **PASS** | Produced 8 successful outputs across 111 activations; 2 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 297 | 4 | 15 | 0 | **PASS** | Produced 15 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.state_modified. |
| Entity discovery | Yes | 3 | 1 | 2 | 0 | **PASS** | Produced 2 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 594 | 85 | 40 | 0 | **PASS** | Produced 40 successful outputs across 85 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 297 | 296 | 0 | 0 | **FAIL** | Activated 296 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 420 | 419 | 0 | 0 | **FAIL** | Activated 419 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, objective.initialized, reward.indicator_measurement, reward.measurement_skipped. |
| Objective reward learning | Yes | 136 | 806 | 0 | 0 | **FAIL** | Activated 806 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement, reward.measurement_skipped, reward.objective_event. |
| Semantic learning | Yes | 297 | 140 | 134 | 0 | **PASS** | Produced 134 successful outputs across 140 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 25 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 25 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 578 | 141 | 134 | 0 | **PASS** | Produced 134 successful outputs across 141 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 5 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 297 | 355 | 172 | 2 | **PASS** | Produced 172 successful outputs across 355 activations; 2 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 297 | 178 | 76 | 0 | **PASS** | Produced 76 successful outputs across 178 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 567 | 93 | 0 | 0 | **FAIL** | Activated 93 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 297 | 296 | 278 | 0 | **PASS** | Produced 278 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 297 | 295 | 211 | 0 | **PASS** | Produced 211 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 593 | 593 | 0 | 0 | **FAIL** | Activated 593 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 297 | 296 | 293 | 0 | **PASS** | Produced 293 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 594 | 592 | 592 | 0 | **PASS** | Produced 592 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 593 | 294 | 294 | 0 | **PASS** | Produced 294 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 593 | 291 | 291 | 0 | **PASS** | Produced 291 successful outputs across 291 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 594 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 594 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 297 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 297 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
