# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.4` / `blarg_v1024_ocr_provenance_60s`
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
- lifecycle_state_seconds: `{"title": 1.2000000000000002, "uncertain": 58.199999999999996}`
- lifecycle_state_percent: `{"title": 2.02, "uncertain": 97.98}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.2000000000000002`
- longest_lifecycle_without_input_s: `0.8`
- cpu_suppressed_by_lifecycle: `6`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `292`
- held_input_control_s: `231.2`
- dispatch_rate_hz: `4.915824915824916`
- dispatched_actions: `292`
- completed_actions: `292`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 299, "mean": 0.154668, "p95": 0.1694}, "decision_latency_s": {"count": 299, "mean": 0.034229, "p95": 0.0416}, "observation_to_action_latency_s": {"count": 299, "mean": 0.112764, "p95": 0.1259}, "screenshot_capture_latency_s": {"count": 299, "mean": 0.078535, "p95": 0.0869}}` |
| effective_actions | `293` |
| effective_actions_per_s | `4.883333` |
| model_calls | `5` |
| tokens | `{"completion_tokens": 2581, "prompt_tokens": 79797, "total_tokens": 82378}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |
| blarglike strategic request types | `{"entity_discovery": 2, "lifecycle_recovery": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"entity_discovery": {"completed": 2}, "indicator_discovery": {"cancelled": 1}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.3 | 60.0 | 60.0 | controlled_comparison | True | 0.0 | 0.0 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.17649183799982598 |

## Capability Health Summary

Catalogue v1; 1 episodes and 5779 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 0 | **PASS** | Produced 298 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 298 | 148 | 292 | 0 | **PASS** | Produced 292 successful outputs across 148 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 298 | 298 | 4 | 0 | **PASS** | Produced 4 successful outputs across 298 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 298 | 298 | 0 | 0 | **FAIL** | Activated 298 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 298 | 4 | 49 | 0 | **PASS** | Produced 49 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 4 | 2 | 3 | 0 | **PASS** | Produced 3 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 596 | 360 | 34 | 0 | **PASS** | Produced 34 successful outputs across 360 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 0 | 0 | **FAIL** | Activated 297 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 298 | 147 | 143 | 0 | **PASS** | Produced 143 successful outputs across 147 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 13 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 13 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 593 | 148 | 143 | 0 | **PASS** | Produced 143 successful outputs across 148 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 298 | 356 | 174 | 0 | **PASS** | Produced 174 successful outputs across 356 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 298 | 178 | 56 | 0 | **PASS** | Produced 56 successful outputs across 178 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 589 | 24 | 0 | 0 | **FAIL** | Activated 24 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 293 | 0 | **PASS** | Produced 293 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 157 | 0 | **PASS** | Produced 157 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 294 | 0 | **PASS** | Produced 294 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 295 | 295 | 0 | **PASS** | Produced 295 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 296 | 296 | 0 | **PASS** | Produced 296 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 596 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 596 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 0 | **PASS** | Produced 298 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 298 | 148 | 292 | 0 | **PASS** | Produced 292 successful outputs across 148 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 298 | 298 | 4 | 0 | **PASS** | Produced 4 successful outputs across 298 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 298 | 298 | 0 | 0 | **FAIL** | Activated 298 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 298 | 4 | 49 | 0 | **PASS** | Produced 49 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 4 | 2 | 3 | 0 | **PASS** | Produced 3 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 596 | 360 | 34 | 0 | **PASS** | Produced 34 successful outputs across 360 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 0 | 0 | **FAIL** | Activated 297 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 298 | 147 | 143 | 0 | **PASS** | Produced 143 successful outputs across 147 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 13 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 13 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 593 | 148 | 143 | 0 | **PASS** | Produced 143 successful outputs across 148 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 298 | 356 | 174 | 0 | **PASS** | Produced 174 successful outputs across 356 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 298 | 178 | 56 | 0 | **PASS** | Produced 56 successful outputs across 178 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 589 | 24 | 0 | 0 | **FAIL** | Activated 24 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 293 | 0 | **PASS** | Produced 293 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 157 | 0 | **PASS** | Produced 157 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 294 | 0 | **PASS** | Produced 294 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 295 | 295 | 0 | **PASS** | Produced 295 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 296 | 296 | 0 | **PASS** | Produced 296 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 596 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 596 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
