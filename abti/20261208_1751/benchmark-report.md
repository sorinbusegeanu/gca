# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.29` / `20261208_1751`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `1da47825aef9a227961d340de104c3716f6aff08`
- Tactical inference: enabled; model `Qwen/Qwen3.5-0.8B`; backend `http_chat`; precision `bfloat16`; thinking `off`; timeout=2.5s; TTL=2.0s; response `numeric`; warm-up `pending`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 2 | 0.0011098779134295228 | 60.0 | 5 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"active": 36.199999999999996, "success": 5.000000000000005, "title": 1.2000000000000002, "uncertain": 16.999999999999993}`
- lifecycle_state_percent: `{"active": 60.94, "success": 8.42, "title": 2.02, "uncertain": 28.62}`
- lifecycle_transitions: `15`
- active_gameplay_s: `36.199999999999996`
- lifecycle_owned_s: `6.2000000000000055`
- longest_lifecycle_without_input_s: `1.0`
- cpu_suppressed_by_lifecycle: `31`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `4.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `4`
- score_resets: `[{"from": 1.0, "time_s": 13.2, "to": 0.0}, {"from": 1.0, "time_s": 26.4, "to": 0.0}, {"from": 1.0, "time_s": 39.4, "to": 0.0}, {"from": 2.0, "time_s": 54.8, "to": 0.0}]`
- score_gained_per_active_second: `0.05524861878453039`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `268`
- held_input_control_s: `279.2`
- dispatch_rate_hz: `4.511784511784512`
- dispatched_actions: `268`
- completed_actions: `268`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0011098779134295228**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 296, "mean": 0.157313, "p95": 0.1772}, "decision_latency_s": {"count": 296, "mean": 0.036028, "p95": 0.0459}, "observation_to_action_latency_s": {"count": 296, "mean": 0.111306, "p95": 0.1264}, "screenshot_capture_latency_s": {"count": 296, "mean": 0.075278, "p95": 0.0866}}` |
| effective_actions | `269` |
| effective_actions_per_s | `4.483333` |
| model_calls | `5` |
| tokens | `{"completion_tokens": 2680, "prompt_tokens": 94080, "total_tokens": 96760}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |
| blarglike strategic request types | `{"entity_discovery": 1, "indicator_discovery": 1, "minimal_coaching": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"controller_development": {"cancelled": 1}, "entity_discovery": {"completed": 1}, "indicator_discovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.28 | 60.0 | 60.0 | controlled_comparison | True | 0.003329633740288568 | -0.002219755826859045 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.17538196008639645 |

## Capability Health Summary

Catalogue v1; 1 episodes and 6389 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 295 | 1 | **PASS** | Produced 295 successful outputs across 1 activations; 1 runtime errors were recorded. Evidence: episode.started, lifecycle.source_recognition, observation.available. |
| CPU exploration and action execution | Yes | 295 | 160 | 268 | 1 | **PASS** | Produced 268 successful outputs across 160 activations; 1 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial, lifecycle.source_recognition. |
| Visual capture and processing | Yes | 295 | 295 | 26 | 1 | **PASS** | Produced 26 successful outputs across 295 activations; 1 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.source_recognition, observation.available. |
| Lifecycle recognition and recovery | Yes | 295 | 131 | 10 | 1 | **PASS** | Produced 10 successful outputs across 131 activations; 1 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 295 | 4 | 153 | 0 | **PASS** | Produced 153 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 7 | 1 | 4 | 0 | **PASS** | Produced 4 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 590 | 422 | 198 | 0 | **PASS** | Produced 198 successful outputs across 422 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 295 | 294 | 0 | 0 | **FAIL** | Activated 294 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 241 | 241 | 226 | 0 | **PASS** | Produced 226 successful outputs across 241 activations; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.indicator_measurement, reward.measurement_skipped. |
| Objective reward learning | Yes | 80 | 293 | 0 | 0 | **FAIL** | Activated 293 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement, reward.measurement_skipped, reward.objective_event. |
| Semantic learning | Yes | 295 | 159 | 112 | 0 | **PASS** | Produced 112 successful outputs across 159 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 39 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 39 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 614 | 160 | 112 | 0 | **PASS** | Produced 112 successful outputs across 160 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 8 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 8 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 295 | 586 | 290 | 0 | **PASS** | Produced 290 successful outputs across 586 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 295 | 293 | 109 | 0 | **PASS** | Produced 109 successful outputs across 293 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 562 | 27 | 1 | 0 | **PASS** | Produced 1 successful outputs across 27 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 295 | 294 | 274 | 0 | **PASS** | Produced 274 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 295 | 293 | 276 | 0 | **PASS** | Produced 276 successful outputs across 293 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 589 | 589 | 0 | 0 | **FAIL** | Activated 589 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 295 | 294 | 291 | 0 | **PASS** | Produced 291 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 590 | 588 | 588 | 0 | **PASS** | Produced 588 successful outputs across 588 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 589 | 292 | 292 | 0 | **PASS** | Produced 292 successful outputs across 292 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 589 | 289 | 289 | 0 | **PASS** | Produced 289 successful outputs across 289 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 590 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 590 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 295 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 295 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 295 | 1 | **PASS** | Produced 295 successful outputs across 1 activations; 1 runtime errors were recorded. Evidence: episode.started, lifecycle.source_recognition, observation.available. |
| CPU exploration and action execution | Yes | 295 | 160 | 268 | 1 | **PASS** | Produced 268 successful outputs across 160 activations; 1 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial, lifecycle.source_recognition. |
| Visual capture and processing | Yes | 295 | 295 | 26 | 1 | **PASS** | Produced 26 successful outputs across 295 activations; 1 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.source_recognition, observation.available. |
| Lifecycle recognition and recovery | Yes | 295 | 131 | 10 | 1 | **PASS** | Produced 10 successful outputs across 131 activations; 1 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 295 | 4 | 153 | 0 | **PASS** | Produced 153 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 7 | 1 | 4 | 0 | **PASS** | Produced 4 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 590 | 422 | 198 | 0 | **PASS** | Produced 198 successful outputs across 422 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 295 | 294 | 0 | 0 | **FAIL** | Activated 294 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 241 | 241 | 226 | 0 | **PASS** | Produced 226 successful outputs across 241 activations; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.indicator_measurement, reward.measurement_skipped. |
| Objective reward learning | Yes | 80 | 293 | 0 | 0 | **FAIL** | Activated 293 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement, reward.measurement_skipped, reward.objective_event. |
| Semantic learning | Yes | 295 | 159 | 112 | 0 | **PASS** | Produced 112 successful outputs across 159 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 39 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 39 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 614 | 160 | 112 | 0 | **PASS** | Produced 112 successful outputs across 160 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 8 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 8 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 295 | 586 | 290 | 0 | **PASS** | Produced 290 successful outputs across 586 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 295 | 293 | 109 | 0 | **PASS** | Produced 109 successful outputs across 293 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 562 | 27 | 1 | 0 | **PASS** | Produced 1 successful outputs across 27 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 295 | 294 | 274 | 0 | **PASS** | Produced 274 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 295 | 293 | 276 | 0 | **PASS** | Produced 276 successful outputs across 293 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 589 | 589 | 0 | 0 | **FAIL** | Activated 589 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 295 | 294 | 291 | 0 | **PASS** | Produced 291 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 590 | 588 | 588 | 0 | **PASS** | Produced 588 successful outputs across 588 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 589 | 292 | 292 | 0 | **PASS** | Produced 292 successful outputs across 292 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 589 | 289 | 289 | 0 | **PASS** | Produced 289 successful outputs across 289 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 590 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 590 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 295 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 295 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
