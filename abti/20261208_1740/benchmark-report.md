# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.28` / `20261208_1740`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `51b309663edb3291d82245fcf5ba4838e2d44224`
- Tactical inference: enabled; model `Qwen/Qwen3.5-0.8B`; backend `http_chat`; precision `bfloat16`; thinking `off`; timeout=2.5s; TTL=2.0s; response `numeric`; warm-up `pending`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 4 | 0.003329633740288568 | 60.0 | 4 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | None |
| blarglike | raw_score | 1 | 4.0 | 4.0 | 4.0 | 4.0 | None |
| blarglike | normalized_score | 1 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"active": 38.39999999999999, "success": 6.000000000000007, "title": 1.2000000000000002, "uncertain": 13.799999999999994}`
- lifecycle_state_percent: `{"active": 64.65, "success": 10.1, "title": 2.02, "uncertain": 23.23}`
- lifecycle_transitions: `14`
- active_gameplay_s: `38.39999999999999`
- lifecycle_owned_s: `7.200000000000007`
- longest_lifecycle_without_input_s: `1.0`
- cpu_suppressed_by_lifecycle: `36`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `4.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `4`
- score_resets: `[{"from": 2.0, "time_s": 17.2, "to": 0.0}, {"from": 1.0, "time_s": 30.4, "to": 0.0}, {"from": 4.0, "time_s": 46.4, "to": 0.0}, {"from": 1.0, "time_s": 58.4, "to": 0.0}]`
- score_gained_per_active_second: `0.10416666666666669`
- objective_rewards_by_execution_type: `{"cpu_action": {"beneficial": 0, "detrimental": 0, "events": 13, "mean_reward": 0.0}}`
- physical_inputs: `266`
- held_input_control_s: `275.4`
- dispatch_rate_hz: `4.478114478114478`
- dispatched_actions: `266`
- completed_actions: `266`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.003329633740288568**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 298, "mean": 0.155647, "p95": 0.1804}, "decision_latency_s": {"count": 298, "mean": 0.034345, "p95": 0.0458}, "observation_to_action_latency_s": {"count": 298, "mean": 0.109991, "p95": 0.1264}, "screenshot_capture_latency_s": {"count": 298, "mean": 0.075646, "p95": 0.0856}}` |
| effective_actions | `267` |
| effective_actions_per_s | `4.45` |
| model_calls | `4` |
| tokens | `{"completion_tokens": 3217, "prompt_tokens": 67453, "total_tokens": 70670}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |
| blarglike strategic request types | `{"entity_discovery": 1, "indicator_discovery": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"entity_discovery": {"cancelled": 1, "completed": 1}, "indicator_discovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.27 | 60.0 | 60.0 | controlled_comparison | True | 0.0011098779134295228 | 0.002219755826859045 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.1731622042595374 |

## Capability Health Summary

Catalogue v1; 1 episodes and 5851 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 297 | 0 | **PASS** | Produced 297 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 297 | 152 | 266 | 0 | **PASS** | Produced 266 successful outputs across 152 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 297 | 297 | 24 | 0 | **PASS** | Produced 24 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 297 | 118 | 8 | 0 | **PASS** | Produced 8 successful outputs across 118 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 297 | 3 | 52 | 0 | **PASS** | Produced 52 successful outputs across 3 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 2 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, visual.detector_definition. |
| Entity tracking | Yes | 594 | 18 | 0 | 0 | **FAIL** | Activated 18 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search. |
| Dynamic CPU candidate generation | Yes | 297 | 296 | 0 | 0 | **FAIL** | Activated 296 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 145 | 145 | 66 | 1 | **PASS** | Produced 66 successful outputs across 145 activations; 1 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.indicator_measurement. |
| Objective reward learning | Yes | 42 | 234 | 13 | 0 | **PASS** | Produced 13 successful outputs across 234 activations; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement, reward.measurement_skipped, reward.objective_event. |
| Semantic learning | Yes | 297 | 151 | 116 | 0 | **PASS** | Produced 116 successful outputs across 151 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 23 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 23 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 600 | 152 | 116 | 0 | **PASS** | Produced 116 successful outputs across 152 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 6 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 6 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 297 | 590 | 292 | 0 | **PASS** | Produced 292 successful outputs across 590 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 297 | 295 | 43 | 0 | **PASS** | Produced 43 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 562 | 60 | 1 | 0 | **PASS** | Produced 1 successful outputs across 60 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 297 | 296 | 279 | 0 | **PASS** | Produced 279 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 297 | 295 | 258 | 0 | **PASS** | Produced 258 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 593 | 593 | 0 | 0 | **FAIL** | Activated 593 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 297 | 296 | 293 | 0 | **PASS** | Produced 293 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 3 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 594 | 592 | 592 | 0 | **PASS** | Produced 592 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 593 | 294 | 294 | 0 | **PASS** | Produced 294 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 593 | 291 | 291 | 0 | **PASS** | Produced 291 successful outputs across 291 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 594 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 594 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 297 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 297 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 297 | 0 | **PASS** | Produced 297 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 297 | 152 | 266 | 0 | **PASS** | Produced 266 successful outputs across 152 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 297 | 297 | 24 | 0 | **PASS** | Produced 24 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 297 | 118 | 8 | 0 | **PASS** | Produced 8 successful outputs across 118 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 297 | 3 | 52 | 0 | **PASS** | Produced 52 successful outputs across 3 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 2 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, visual.detector_definition. |
| Entity tracking | Yes | 594 | 18 | 0 | 0 | **FAIL** | Activated 18 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search. |
| Dynamic CPU candidate generation | Yes | 297 | 296 | 0 | 0 | **FAIL** | Activated 296 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 145 | 145 | 66 | 1 | **PASS** | Produced 66 successful outputs across 145 activations; 1 runtime errors were recorded. Evidence: capability.indicator_discovery, capability.validation_failed, model.request, objective.initialized, reward.indicator_measurement. |
| Objective reward learning | Yes | 42 | 234 | 13 | 0 | **PASS** | Produced 13 successful outputs across 234 activations; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement, reward.measurement_skipped, reward.objective_event. |
| Semantic learning | Yes | 297 | 151 | 116 | 0 | **PASS** | Produced 116 successful outputs across 151 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 23 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 23 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 600 | 152 | 116 | 0 | **PASS** | Produced 116 successful outputs across 152 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 6 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 6 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 297 | 590 | 292 | 0 | **PASS** | Produced 292 successful outputs across 590 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 297 | 295 | 43 | 0 | **PASS** | Produced 43 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 562 | 60 | 1 | 0 | **PASS** | Produced 1 successful outputs across 60 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 297 | 296 | 279 | 0 | **PASS** | Produced 279 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 297 | 295 | 258 | 0 | **PASS** | Produced 258 successful outputs across 295 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 593 | 593 | 0 | 0 | **FAIL** | Activated 593 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 297 | 296 | 293 | 0 | **PASS** | Produced 293 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 3 | 3 | 0 | 0 | **FAIL** | Activated 3 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 594 | 592 | 592 | 0 | **PASS** | Produced 592 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 593 | 294 | 294 | 0 | **PASS** | Produced 294 successful outputs across 294 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 593 | 291 | 291 | 0 | **PASS** | Produced 291 successful outputs across 291 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 594 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 594 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 297 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 297 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
