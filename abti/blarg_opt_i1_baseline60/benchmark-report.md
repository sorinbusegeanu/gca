# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.16` / `blarg_opt_i1_baseline60`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `7b7a7f5c7c6bf7240786b172c2555e042ad8354e`
- Tactical inference: enabled; model `Qwen/Qwen3.5-0.8B`; backend `http_chat`; precision `bfloat16`; thinking `off`; timeout=2.5s; TTL=2.0s; response `structured`; warm-up `pending`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 2 | 0.0011098779134295228 | 60.0 | 6 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"active": 26.599999999999998, "success": 11.199999999999992, "title": 1.2000000000000002, "uncertain": 20.400000000000006}`
- lifecycle_state_percent: `{"active": 44.78, "success": 18.86, "title": 2.02, "uncertain": 34.34}`
- lifecycle_transitions: `32`
- active_gameplay_s: `26.599999999999998`
- lifecycle_owned_s: `6.200000000000004`
- longest_lifecycle_without_input_s: `0.8000000000000007`
- cpu_suppressed_by_lifecycle: `31`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `5.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `2`
- score_resets: `[{"from": 1.0, "time_s": 14.4, "to": 0.0}, {"from": 1.0, "time_s": 29.4, "to": 0.0}]`
- score_gained_per_active_second: `0.07518796992481204`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `268`
- held_input_control_s: `277.0`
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
| latency_s | `{"action_dispatch_latency_s": {"count": 298, "mean": 0.155332, "p95": 0.1735}, "decision_latency_s": {"count": 298, "mean": 0.034621, "p95": 0.0457}, "observation_to_action_latency_s": {"count": 298, "mean": 0.112494, "p95": 0.1263}, "screenshot_capture_latency_s": {"count": 298, "mean": 0.077872, "p95": 0.0882}}` |
| effective_actions | `273` |
| effective_actions_per_s | `4.55` |
| model_calls | `6` |
| tokens | `{"completion_tokens": 1215, "prompt_tokens": 57002, "total_tokens": 58217}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |
| blarglike strategic request types | `{"entity_discovery": 1, "minimal_coaching": 1}` |
| blarglike strategic request outcomes | `{"entity_discovery": {"completed": 1}, "lifecycle_recovery": {"failed": 2}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"cancelled": 1, "failed": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.15 | 60.0 | 60.0 | controlled_comparison | True | 0.0011098779134295228 | 0.0 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.17538196008639645 |

## Capability Health Summary

Catalogue v1; 1 episodes and 5817 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 297 | 3 | **PASS** | Produced 297 successful outputs across 1 activations; 3 runtime errors were recorded. Evidence: episode.started, model.response, observation.available. |
| CPU exploration and action execution | Yes | 297 | 157 | 268 | 3 | **PASS** | Produced 268 successful outputs across 157 activations; 3 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 297 | 297 | 15 | 3 | **PASS** | Produced 15 successful outputs across 297 activations; 3 runtime errors were recorded. Evidence: cpu.visual_assessment, model.response, observation.available. |
| Lifecycle recognition and recovery | Yes | 297 | 183 | 16 | 3 | **PASS** | Produced 16 successful outputs across 183 activations; 3 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, model.response, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 297 | 2 | 31 | 0 | **PASS** | Produced 31 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 3 | 1 | 4 | 0 | **PASS** | Produced 4 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 594 | 114 | 1 | 0 | **PASS** | Produced 1 successful outputs across 114 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 297 | 296 | 0 | 0 | **FAIL** | Activated 296 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 2 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 297 | 156 | 118 | 0 | **PASS** | Produced 118 successful outputs across 156 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 22 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 22 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 610 | 157 | 118 | 0 | **PASS** | Produced 118 successful outputs across 157 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 3 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 297 | 371 | 184 | 0 | **PASS** | Produced 184 successful outputs across 371 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 297 | 186 | 14 | 0 | **PASS** | Produced 14 successful outputs across 186 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 564 | 102 | 0 | 0 | **FAIL** | Activated 102 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 297 | 296 | 284 | 0 | **PASS** | Produced 284 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 297 | 295 | 248 | 0 | **PASS** | Produced 248 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 593 | 593 | 0 | 0 | **FAIL** | Activated 593 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 297 | 296 | 293 | 0 | **PASS** | Produced 293 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 2 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 594 | 592 | 592 | 0 | **PASS** | Produced 592 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 593 | 294 | 294 | 0 | **PASS** | Produced 294 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 593 | 293 | 293 | 0 | **PASS** | Produced 293 successful outputs across 293 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 594 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 594 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 297 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 297 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 297 | 3 | **PASS** | Produced 297 successful outputs across 1 activations; 3 runtime errors were recorded. Evidence: episode.started, model.response, observation.available. |
| CPU exploration and action execution | Yes | 297 | 157 | 268 | 3 | **PASS** | Produced 268 successful outputs across 157 activations; 3 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial, model.response. |
| Visual capture and processing | Yes | 297 | 297 | 15 | 3 | **PASS** | Produced 15 successful outputs across 297 activations; 3 runtime errors were recorded. Evidence: cpu.visual_assessment, model.response, observation.available. |
| Lifecycle recognition and recovery | Yes | 297 | 183 | 16 | 3 | **PASS** | Produced 16 successful outputs across 183 activations; 3 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, model.response, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 297 | 2 | 31 | 0 | **PASS** | Produced 31 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 3 | 1 | 4 | 0 | **PASS** | Produced 4 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 594 | 114 | 1 | 0 | **PASS** | Produced 1 successful outputs across 114 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 297 | 296 | 0 | 0 | **FAIL** | Activated 296 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 2 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: capability.request_routed. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 297 | 156 | 118 | 0 | **PASS** | Produced 118 successful outputs across 156 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 22 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 22 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 610 | 157 | 118 | 0 | **PASS** | Produced 118 successful outputs across 157 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 3 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 297 | 371 | 184 | 0 | **PASS** | Produced 184 successful outputs across 371 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 297 | 186 | 14 | 0 | **PASS** | Produced 14 successful outputs across 186 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 564 | 102 | 0 | 0 | **FAIL** | Activated 102 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 297 | 296 | 284 | 0 | **PASS** | Produced 284 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 297 | 295 | 248 | 0 | **PASS** | Produced 248 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 593 | 593 | 0 | 0 | **FAIL** | Activated 593 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 297 | 296 | 293 | 0 | **PASS** | Produced 293 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 2 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 594 | 592 | 592 | 0 | **PASS** | Produced 592 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 593 | 294 | 294 | 0 | **PASS** | Produced 294 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 593 | 293 | 293 | 0 | **PASS** | Produced 293 successful outputs across 293 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 594 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 594 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 297 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 297 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
