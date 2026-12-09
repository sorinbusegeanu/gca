# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.37` / `20261208_2120`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `6c09fc39d6c55fc8ba716c3f0ef76953d0bb6afd`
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
- lifecycle_state_seconds: `{"active": 19.0, "success": 32.599999999999994, "title": 1.2000000000000002, "uncertain": 6.600000000000001}`
- lifecycle_state_percent: `{"active": 31.99, "success": 54.88, "title": 2.02, "uncertain": 11.11}`
- lifecycle_transitions: `7`
- active_gameplay_s: `19.0`
- lifecycle_owned_s: `33.8`
- longest_lifecycle_without_input_s: `31.199999999999996`
- cpu_suppressed_by_lifecycle: `169`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `4.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 2.0, "time_s": 16.4, "to": 0.0}]`
- score_gained_per_active_second: `0.10526315789473684`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `130`
- held_input_control_s: `274.59999999999997`
- dispatch_rate_hz: `2.1885521885521886`
- dispatched_actions: `127`
- completed_actions: `126`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0011098779134295228**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 297, "mean": 0.157014, "p95": 0.1817}, "decision_latency_s": {"count": 297, "mean": 0.034805, "p95": 0.0461}, "observation_to_action_latency_s": {"count": 297, "mean": 0.111598, "p95": 0.1269}, "screenshot_capture_latency_s": {"count": 297, "mean": 0.076793, "p95": 0.0872}}` |
| effective_actions | `127` |
| effective_actions_per_s | `2.116667` |
| model_calls | `5` |
| tokens | `{"completion_tokens": 3353, "prompt_tokens": 91975, "total_tokens": 95328}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |
| blarglike strategic request types | `{"entity_discovery": 1, "indicator_discovery": 1, "lifecycle_recovery": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"entity_discovery": {"completed": 1}, "indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"cancelled": 1}, "objective_understanding": {"completed": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.36 | 60.0 | 60.0 | controlled_comparison | True | 0.0 | 0.0011098779134295228 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.17538196008639645 |

## Capability Health Summary

Catalogue v1; 1 episodes and 5090 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 296 | 0 | **PASS** | Produced 296 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 296 | 108 | 132 | 0 | **PASS** | Produced 132 successful outputs across 108 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 296 | 296 | 9 | 0 | **PASS** | Produced 9 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 296 | 258 | 55 | 0 | **PASS** | Produced 55 successful outputs across 258 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 296 | 4 | 91 | 0 | **PASS** | Produced 91 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 3 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 592 | 135 | 60 | 0 | **PASS** | Produced 60 successful outputs across 135 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 296 | 295 | 5 | 0 | **PASS** | Produced 5 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 7 | 7 | 0 | 1 | **FAIL** | Activated 7 times but produced no successful outputs; 1 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 45 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 296 | 107 | 58 | 0 | **PASS** | Produced 58 successful outputs across 107 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 20 | 19 | 0 | 0 | **FAIL** | Activated 19 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: behavior.lifecycle, strategy.event. |
| Productive persistence | Yes | 511 | 108 | 58 | 0 | **PASS** | Produced 58 successful outputs across 108 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 2 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 296 | 592 | 294 | 0 | **PASS** | Produced 294 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 296 | 296 | 76 | 0 | **PASS** | Produced 76 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 425 | 33 | 4 | 0 | **PASS** | Produced 4 successful outputs across 33 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 296 | 295 | 287 | 0 | **PASS** | Produced 287 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 296 | 294 | 136 | 0 | **PASS** | Produced 136 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 591 | 591 | 0 | 0 | **FAIL** | Activated 591 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 296 | 295 | 292 | 0 | **PASS** | Produced 292 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 592 | 590 | 590 | 0 | **PASS** | Produced 590 successful outputs across 590 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 591 | 293 | 293 | 0 | **PASS** | Produced 293 successful outputs across 293 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 591 | 293 | 293 | 0 | **PASS** | Produced 293 successful outputs across 293 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 592 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 296 | 0 | **PASS** | Produced 296 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 296 | 108 | 132 | 0 | **PASS** | Produced 132 successful outputs across 108 activations; 0 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 296 | 296 | 9 | 0 | **PASS** | Produced 9 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 296 | 258 | 55 | 0 | **PASS** | Produced 55 successful outputs across 258 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 296 | 4 | 91 | 0 | **PASS** | Produced 91 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 3 | 1 | 3 | 0 | **PASS** | Produced 3 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 592 | 135 | 60 | 0 | **PASS** | Produced 60 successful outputs across 135 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 296 | 295 | 5 | 0 | **PASS** | Produced 5 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 7 | 7 | 0 | 1 | **FAIL** | Activated 7 times but produced no successful outputs; 1 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.measurement_skipped. |
| Objective reward learning | Yes | 45 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.measurement_skipped. |
| Semantic learning | Yes | 296 | 107 | 58 | 0 | **PASS** | Produced 58 successful outputs across 107 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 20 | 19 | 0 | 0 | **FAIL** | Activated 19 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: behavior.lifecycle, strategy.event. |
| Productive persistence | Yes | 511 | 108 | 58 | 0 | **PASS** | Produced 58 successful outputs across 108 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 2 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 296 | 592 | 294 | 0 | **PASS** | Produced 294 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 296 | 296 | 76 | 0 | **PASS** | Produced 76 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 425 | 33 | 4 | 0 | **PASS** | Produced 4 successful outputs across 33 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 296 | 295 | 287 | 0 | **PASS** | Produced 287 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 296 | 294 | 136 | 0 | **PASS** | Produced 136 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 591 | 591 | 0 | 0 | **FAIL** | Activated 591 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 296 | 295 | 292 | 0 | **PASS** | Produced 292 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 592 | 590 | 590 | 0 | **PASS** | Produced 590 successful outputs across 590 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 591 | 293 | 293 | 0 | **PASS** | Produced 293 successful outputs across 293 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 591 | 293 | 293 | 0 | **PASS** | Produced 293 successful outputs across 293 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 592 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
