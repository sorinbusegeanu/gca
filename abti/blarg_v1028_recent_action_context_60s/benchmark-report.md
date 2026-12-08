# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.8` / `blarg_v1028_recent_action_context_60s`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `3fbd0ff3174c5ac4b97be1d70e8bb6f85d960365`
- Tactical inference: enabled; model `Qwen/Qwen3.5-0.8B`; backend `http_chat`; precision `bfloat16`; thinking `off`; timeout=2.5s; TTL=2.0s; response `structured`; warm-up `pending`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 2 | 0.0011098779134295228 | 60.0 | 4 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"active": 41.599999999999994, "success": 4.0000000000000036, "title": 1.2000000000000002, "uncertain": 12.599999999999998}`
- lifecycle_state_percent: `{"active": 70.03, "success": 6.73, "title": 2.02, "uncertain": 21.21}`
- lifecycle_transitions: `13`
- active_gameplay_s: `41.599999999999994`
- lifecycle_owned_s: `5.200000000000004`
- longest_lifecycle_without_input_s: `0.8000000000000007`
- cpu_suppressed_by_lifecycle: `27`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `4.4`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `3`
- score_resets: `[{"from": 1.0, "time_s": 15.2, "to": 0.0}, {"from": 2.0, "time_s": 31.2, "to": 0.0}, {"from": 1.0, "time_s": 45.2, "to": 0.0}]`
- score_gained_per_active_second: `0.04807692307692309`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `273`
- held_input_control_s: `275.59999999999997`
- dispatch_rate_hz: `4.595959595959596`
- dispatched_actions: `273`
- completed_actions: `273`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0011098779134295228**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 299, "mean": 0.153747, "p95": 0.1721}, "decision_latency_s": {"count": 299, "mean": 0.034111, "p95": 0.0423}, "observation_to_action_latency_s": {"count": 299, "mean": 0.111735, "p95": 0.1254}, "screenshot_capture_latency_s": {"count": 299, "mean": 0.077623, "p95": 0.0875}}` |
| effective_actions | `276` |
| effective_actions_per_s | `4.6` |
| model_calls | `4` |
| tokens | `{"completion_tokens": 1961, "prompt_tokens": 52770, "total_tokens": 54731}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |
| blarglike strategic request types | `{"entity_discovery": 1, "lifecycle_recovery": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"entity_discovery": {"completed": 1}, "indicator_discovery": {"cancelled": 1}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.7 | 60.0 | 60.0 | controlled_comparison | True | 0.0 | 0.0011098779134295228 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.17538196008639645 |

## Capability Health Summary

Catalogue v1; 1 episodes and 5427 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 4 | **PASS** | Produced 298 successful outputs across 1 activations; 4 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 298 | 144 | 273 | 4 | **PASS** | Produced 273 successful outputs across 144 activations; 4 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 298 | 298 | 21 | 4 | **PASS** | Produced 21 successful outputs across 298 activations; 4 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 298 | 101 | 7 | 4 | **PASS** | Produced 7 successful outputs across 101 activations; 4 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 298 | 3 | 50 | 0 | **PASS** | Produced 50 successful outputs across 3 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 5 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 596 | 363 | 150 | 0 | **PASS** | Produced 150 successful outputs across 363 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 29 | 0 | **PASS** | Produced 29 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 298 | 143 | 130 | 0 | **PASS** | Produced 130 successful outputs across 143 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 20 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 20 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 585 | 144 | 130 | 0 | **PASS** | Produced 130 successful outputs across 144 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 4 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 4 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 298 | 329 | 158 | 4 | **PASS** | Produced 158 successful outputs across 329 activations; 4 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 298 | 165 | 31 | 0 | **PASS** | Produced 31 successful outputs across 165 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 570 | 121 | 30 | 0 | **PASS** | Produced 30 successful outputs across 121 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 281 | 0 | **PASS** | Produced 281 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 240 | 0 | **PASS** | Produced 240 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 27 | 0 | **PASS** | Produced 27 successful outputs across 595 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 294 | 0 | **PASS** | Produced 294 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 3 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 295 | 295 | 0 | **PASS** | Produced 295 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 292 | 292 | 0 | **PASS** | Produced 292 successful outputs across 292 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 596 | 27 | 27 | 0 | **PASS** | Produced 27 successful outputs across 27 activations; 0 runtime errors were recorded. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 4 | **PASS** | Produced 298 successful outputs across 1 activations; 4 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 298 | 144 | 273 | 4 | **PASS** | Produced 273 successful outputs across 144 activations; 4 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 298 | 298 | 21 | 4 | **PASS** | Produced 21 successful outputs across 298 activations; 4 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 298 | 101 | 7 | 4 | **PASS** | Produced 7 successful outputs across 101 activations; 4 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 298 | 3 | 50 | 0 | **PASS** | Produced 50 successful outputs across 3 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 5 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 596 | 363 | 150 | 0 | **PASS** | Produced 150 successful outputs across 363 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 29 | 0 | **PASS** | Produced 29 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 298 | 143 | 130 | 0 | **PASS** | Produced 130 successful outputs across 143 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 20 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 20 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 585 | 144 | 130 | 0 | **PASS** | Produced 130 successful outputs across 144 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 4 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 4 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 298 | 329 | 158 | 4 | **PASS** | Produced 158 successful outputs across 329 activations; 4 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 298 | 165 | 31 | 0 | **PASS** | Produced 31 successful outputs across 165 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 570 | 121 | 30 | 0 | **PASS** | Produced 30 successful outputs across 121 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 281 | 0 | **PASS** | Produced 281 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 240 | 0 | **PASS** | Produced 240 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 27 | 0 | **PASS** | Produced 27 successful outputs across 595 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 294 | 0 | **PASS** | Produced 294 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 3 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 295 | 295 | 0 | **PASS** | Produced 295 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 292 | 292 | 0 | **PASS** | Produced 292 successful outputs across 292 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 596 | 27 | 27 | 0 | **PASS** | Produced 27 successful outputs across 27 activations; 0 runtime errors were recorded. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
