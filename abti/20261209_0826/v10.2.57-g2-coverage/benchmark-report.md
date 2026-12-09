# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.56` / `20261209_0826`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `bde694e4b926ada862730b05fcd7a386323f8f20`
- Tactical inference: enabled; model `Qwen/Qwen3.5-0.8B`; backend `http_chat`; precision `bfloat16`; thinking `off`; timeout=2.5s; TTL=2.0s; response `numeric`; warm-up `pending`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 4 | 0.003329633740288568 | 60.0 | 5 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | None |
| blarglike | raw_score | 1 | 4.0 | 4.0 | 4.0 | 4.0 | None |
| blarglike | normalized_score | 1 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"active": 37.2, "failure": 1.1999999999999957, "success": 3.600000000000003, "title": 1.2000000000000002, "uncertain": 16.199999999999996}`
- lifecycle_state_percent: `{"active": 62.63, "failure": 2.02, "success": 6.06, "title": 2.02, "uncertain": 27.27}`
- lifecycle_transitions: `15`
- active_gameplay_s: `37.2`
- lifecycle_owned_s: `5.999999999999999`
- longest_lifecycle_without_input_s: `0.8000000000000043`
- cpu_suppressed_by_lifecycle: `30`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `6.0`
- death_count: `1`
- restart_latency_mean_s: `4.099999999999997`
- restart_count: `6`
- score_reset_count: `4`
- score_resets: `[{"from": 1.0, "time_s": 14.2, "to": 0.0}, {"from": 1.0, "time_s": 26.4, "to": 0.0}, {"from": 1.0, "time_s": 39.4, "to": 0.0}, {"from": 4.0, "time_s": 54.4, "to": 0.0}]`
- score_gained_per_active_second: `0.1075268817204301`
- objective_rewards_by_execution_type: `{"cpu_action": {"beneficial": 2, "detrimental": 29, "events": 31, "mean_reward": -0.20569808821216626}}`
- physical_inputs: `271`
- held_input_control_s: `277.2`
- dispatch_rate_hz: `4.562289562289562`
- dispatched_actions: `271`
- completed_actions: `271`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.003329633740288568**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 298, "mean": 0.156359, "p95": 0.1815}, "decision_latency_s": {"count": 298, "mean": 0.038029, "p95": 0.0462}, "observation_to_action_latency_s": {"count": 298, "mean": 0.113282, "p95": 0.1291}, "screenshot_capture_latency_s": {"count": 298, "mean": 0.075254, "p95": 0.0866}}` |
| effective_actions | `272` |
| effective_actions_per_s | `4.533333` |
| model_calls | `5` |
| tokens | `{"completion_tokens": 2957, "prompt_tokens": 98117, "total_tokens": 101074}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |
| blarglike strategic request types | `{"entity_discovery": 1, "indicator_discovery": 1, "minimal_coaching": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"entity_discovery": {"completed": 1}, "indicator_discovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.54 | 60.0 | 60.0 | controlled_comparison | True | 0.0011098779134295228 | 0.002219755826859045 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.1731622042595374 |

## Capability Health Summary

Catalogue v1; 1 episodes and 7440 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 297 | 8 | **PASS** | Produced 297 successful outputs across 1 activations; 8 runtime errors were recorded. Evidence: episode.started, lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| CPU exploration and action execution | Yes | 297 | 182 | 271 | 8 | **PASS** | Produced 271 successful outputs across 182 activations; 8 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial, lifecycle.evidence, lifecycle.source_recognition. |
| Visual capture and processing | Yes | 297 | 297 | 26 | 8 | **PASS** | Produced 26 successful outputs across 297 activations; 8 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Lifecycle recognition and recovery | Yes | 297 | 124 | 8 | 8 | **PASS** | Produced 8 successful outputs across 124 activations; 8 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 297 | 4 | 178 | 0 | **PASS** | Produced 178 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 8 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 594 | 390 | 155 | 0 | **PASS** | Produced 155 successful outputs across 390 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 297 | 296 | 12 | 0 | **PASS** | Produced 12 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 520 | 520 | 410 | 1 | **PASS** | Produced 410 successful outputs across 520 activations; 1 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.indicator_measurement. |
| Objective reward learning | Yes | 256 | 690 | 31 | 0 | **PASS** | Produced 31 successful outputs across 690 activations; 0 runtime errors were recorded. Evidence: learning.objective_reward, observation.available, reward.indicator_measurement, reward.measurement_skipped, reward.objective_event. |
| Semantic learning | Yes | 297 | 181 | 89 | 0 | **PASS** | Produced 89 successful outputs across 181 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 46 | 24 | 0 | 0 | **FAIL** | Activated 24 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: behavior.lifecycle, strategy.event. |
| Productive persistence | Yes | 660 | 182 | 89 | 0 | **PASS** | Produced 89 successful outputs across 182 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 10 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 10 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 297 | 590 | 293 | 0 | **PASS** | Produced 293 successful outputs across 590 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 297 | 295 | 257 | 0 | **PASS** | Produced 257 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 567 | 134 | 50 | 0 | **PASS** | Produced 50 successful outputs across 134 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 297 | 296 | 276 | 0 | **PASS** | Produced 276 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 297 | 295 | 291 | 0 | **PASS** | Produced 291 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 593 | 593 | 0 | 0 | **FAIL** | Activated 593 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 297 | 296 | 293 | 0 | **PASS** | Produced 293 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 594 | 592 | 592 | 0 | **PASS** | Produced 592 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 593 | 294 | 294 | 0 | **PASS** | Produced 294 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 593 | 291 | 291 | 0 | **PASS** | Produced 291 successful outputs across 291 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 594 | 5 | 5 | 0 | **PASS** | Produced 5 successful outputs across 5 activations; 0 runtime errors were recorded. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 297 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 297 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 297 | 8 | **PASS** | Produced 297 successful outputs across 1 activations; 8 runtime errors were recorded. Evidence: episode.started, lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| CPU exploration and action execution | Yes | 297 | 182 | 271 | 8 | **PASS** | Produced 271 successful outputs across 182 activations; 8 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial, lifecycle.evidence, lifecycle.source_recognition. |
| Visual capture and processing | Yes | 297 | 297 | 26 | 8 | **PASS** | Produced 26 successful outputs across 297 activations; 8 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Lifecycle recognition and recovery | Yes | 297 | 124 | 8 | 8 | **PASS** | Produced 8 successful outputs across 124 activations; 8 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 297 | 4 | 178 | 0 | **PASS** | Produced 178 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 8 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 594 | 390 | 155 | 0 | **PASS** | Produced 155 successful outputs across 390 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 297 | 296 | 12 | 0 | **PASS** | Produced 12 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 520 | 520 | 410 | 1 | **PASS** | Produced 410 successful outputs across 520 activations; 1 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.indicator_measurement. |
| Objective reward learning | Yes | 256 | 690 | 31 | 0 | **PASS** | Produced 31 successful outputs across 690 activations; 0 runtime errors were recorded. Evidence: learning.objective_reward, observation.available, reward.indicator_measurement, reward.measurement_skipped, reward.objective_event. |
| Semantic learning | Yes | 297 | 181 | 89 | 0 | **PASS** | Produced 89 successful outputs across 181 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 46 | 24 | 0 | 0 | **FAIL** | Activated 24 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: behavior.lifecycle, strategy.event. |
| Productive persistence | Yes | 660 | 182 | 89 | 0 | **PASS** | Produced 89 successful outputs across 182 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 10 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 10 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 297 | 590 | 293 | 0 | **PASS** | Produced 293 successful outputs across 590 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 297 | 295 | 257 | 0 | **PASS** | Produced 257 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 567 | 134 | 50 | 0 | **PASS** | Produced 50 successful outputs across 134 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 297 | 296 | 276 | 0 | **PASS** | Produced 276 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 297 | 295 | 291 | 0 | **PASS** | Produced 291 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 593 | 593 | 0 | 0 | **FAIL** | Activated 593 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 297 | 296 | 293 | 0 | **PASS** | Produced 293 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 594 | 592 | 592 | 0 | **PASS** | Produced 592 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 593 | 294 | 294 | 0 | **PASS** | Produced 294 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 593 | 291 | 291 | 0 | **PASS** | Produced 291 successful outputs across 291 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 594 | 5 | 5 | 0 | **PASS** | Produced 5 successful outputs across 5 activations; 0 runtime errors were recorded. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 297 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 297 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
