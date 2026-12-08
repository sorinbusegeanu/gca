# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.24` / `20261208_1323`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `96909c3987064092683eba4cc54908c628ef6cac`
- Tactical inference: enabled; model `Qwen/Qwen3.5-0.8B`; backend `http_chat`; precision `bfloat16`; thinking `off`; timeout=2.5s; TTL=2.0s; response `numeric`; warm-up `pending`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 1 | 0.0 | 300.0 | 18 | 0 | 2 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"active": 201.7999999999999, "success": 24.400000000000052, "title": 1.2000000000000002, "uncertain": 72.00000000000006}`
- lifecycle_state_percent: `{"active": 67.4, "success": 8.15, "title": 0.4, "uncertain": 24.05}`
- lifecycle_transitions: `63`
- active_gameplay_s: `201.7999999999999`
- lifecycle_owned_s: `25.60000000000005`
- longest_lifecycle_without_input_s: `0.8000000000000114`
- cpu_suppressed_by_lifecycle: `124`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `5.6`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `20`
- score_resets: `[{"from": 1.0, "time_s": 14.2, "to": 0.0}, {"from": 1.0, "time_s": 29.2, "to": 0.0}, {"from": 1.0, "time_s": 43.2, "to": 0.0}, {"from": 1.0, "time_s": 57.2, "to": 0.0}, {"from": 1.0, "time_s": 72.2, "to": 0.0}, {"from": 1.0, "time_s": 86.2, "to": 0.0}, {"from": 1.0, "time_s": 100.2, "to": 0.0}, {"from": 1.0, "time_s": 115.6, "to": 0.0}, {"from": 1.0, "time_s": 131.4, "to": 0.0}, {"from": 1.0, "time_s": 144.8, "to": 0.0}, {"from": 1.0, "time_s": 160.4, "to": 0.0}, {"from": 1.0, "time_s": 175.0, "to": 0.0}, {"from": 1.0, "time_s": 189.6, "to": 0.0}, {"from": 1.0, "time_s": 204.6, "to": 0.0}, {"from": 1.0, "time_s": 218.6, "to": 0.0}, {"from": 1.0, "time_s": 232.6, "to": 0.0}, {"from": 1.0, "time_s": 246.6, "to": 0.0}, {"from": 1.0, "time_s": 263.2, "to": 0.0}, {"from": 1.0, "time_s": 277.4, "to": 0.0}, {"from": 1.0, "time_s": 294.8, "to": 0.0}]`
- score_gained_per_active_second: `0.004955401387512391`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1332`
- held_input_control_s: `1476.8`
- dispatch_rate_hz: `4.448897795591182`
- dispatched_actions: `1332`
- completed_actions: `1332`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 1439, "mean": 0.161743, "p95": 0.1908}, "decision_latency_s": {"count": 1439, "mean": 0.045553, "p95": 0.052}, "observation_to_action_latency_s": {"count": 1439, "mean": 0.122055, "p95": 0.1383}, "screenshot_capture_latency_s": {"count": 1439, "mean": 0.076502, "p95": 0.0896}}` |
| effective_actions | `1333` |
| effective_actions_per_s | `4.443333` |
| model_calls | `18` |
| tokens | `{"completion_tokens": 17768, "prompt_tokens": 518835, "total_tokens": 536603}` |
| execution_errors | `0` |
| decision_timeouts | `2` |
| episodes | `1` |
| duration_s | `300.0` |
| blarglike strategic request types | `{"entity_discovery": 1, "indicator_discovery": 10, "minimal_coaching": 5, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"entity_discovery": {"completed": 1}, "indicator_discovery": {"cancelled": 1, "completed": 10}, "minimal_coaching": {"completed": 5}, "objective_understanding": {"completed": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2 | 300.0 | 300.0 | historical_context | False | 0.7510210156138853 | -0.7510210156138853 |

## Capability Health Summary

Catalogue v1; 1 episodes and 39593 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1438 | 0 | **PASS** | Produced 1438 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1436 | 854 | 1332 | 0 | **PASS** | Produced 1332 successful outputs across 854 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 1438 | 1438 | 90 | 0 | **PASS** | Produced 90 successful outputs across 1438 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1438 | 529 | 41 | 0 | **PASS** | Produced 41 successful outputs across 529 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1436 | 17 | 387 | 0 | **PASS** | Produced 387 successful outputs across 17 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 16 | 1 | 2 | 0 | **PASS** | Produced 2 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 2874 | 1863 | 723 | 0 | **PASS** | Produced 723 successful outputs across 1863 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 1438 | 1399 | 25 | 0 | **PASS** | Produced 25 successful outputs across 1399 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 3831 | 3840 | 93 | 0 | **PASS** | Produced 93 successful outputs across 3840 activations; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.indicator_measurement, reward.measurement_skipped. |
| Objective reward learning | Yes | 1302 | 7024 | 0 | 0 | **FAIL** | Activated 7024 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement, reward.measurement_skipped, reward.objective_event. |
| Semantic learning | Yes | 1436 | 853 | 514 | 0 | **PASS** | Produced 514 successful outputs across 853 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 159 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 159 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 3143 | 854 | 514 | 0 | **PASS** | Produced 514 successful outputs across 854 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 21 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 21 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 1436 | 2872 | 1427 | 0 | **PASS** | Produced 1427 successful outputs across 2872 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 1436 | 1436 | 1303 | 0 | **PASS** | Produced 1303 successful outputs across 1436 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 289 | 289 | 289 | 0 | **PASS** | Produced 289 successful outputs across 289 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 2735 | 1028 | 12 | 0 | **PASS** | Produced 12 successful outputs across 1028 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1438 | 1403 | 1327 | 0 | **PASS** | Produced 1327 successful outputs across 1403 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1438 | 1379 | 1031 | 0 | **PASS** | Produced 1031 successful outputs across 1379 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 2841 | 2841 | 0 | 0 | **FAIL** | Activated 2841 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1438 | 1403 | 1400 | 0 | **PASS** | Produced 1400 successful outputs across 1403 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 17 | 17 | 0 | 0 | **FAIL** | Activated 17 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 2876 | 2798 | 2798 | 0 | **PASS** | Produced 2798 successful outputs across 2798 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2841 | 1378 | 1378 | 0 | **PASS** | Produced 1378 successful outputs across 1378 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 2841 | 1382 | 1382 | 0 | **PASS** | Produced 1382 successful outputs across 1382 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 2874 | 18 | 18 | 0 | **PASS** | Produced 18 successful outputs across 18 activations; 0 runtime errors were recorded. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 1436 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1436 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1438 | 0 | **PASS** | Produced 1438 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 1436 | 854 | 1332 | 0 | **PASS** | Produced 1332 successful outputs across 854 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched, learning.action_trial. |
| Visual capture and processing | Yes | 1438 | 1438 | 90 | 0 | **PASS** | Produced 90 successful outputs across 1438 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1438 | 529 | 41 | 0 | **PASS** | Produced 41 successful outputs across 529 activations; 0 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available. |
| Strategic LLM scheduling and guidance | Yes | 1436 | 17 | 387 | 0 | **PASS** | Produced 387 successful outputs across 17 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 16 | 1 | 2 | 0 | **PASS** | Produced 2 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, strategy.event, visual.detector_definition. |
| Entity tracking | Yes | 2874 | 1863 | 723 | 0 | **PASS** | Produced 723 successful outputs across 1863 activations; 0 runtime errors were recorded. Evidence: agent.decision, observation.available, visual.detector_search, visual.entity_track. |
| Dynamic CPU candidate generation | Yes | 1438 | 1399 | 25 | 0 | **PASS** | Produced 25 successful outputs across 1399 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 3831 | 3840 | 93 | 0 | **PASS** | Produced 93 successful outputs across 3840 activations; 0 runtime errors were recorded. Evidence: capability.indicator_discovery, model.request, objective.initialized, reward.indicator_measurement, reward.measurement_skipped. |
| Objective reward learning | Yes | 1302 | 7024 | 0 | 0 | **FAIL** | Activated 7024 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, reward.indicator_measurement, reward.measurement_skipped, reward.objective_event. |
| Semantic learning | Yes | 1436 | 853 | 514 | 0 | **PASS** | Produced 514 successful outputs across 853 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 159 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 159 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 3143 | 854 | 514 | 0 | **PASS** | Produced 514 successful outputs across 854 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 21 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 21 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 1436 | 2872 | 1427 | 0 | **PASS** | Produced 1427 successful outputs across 2872 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 1436 | 1436 | 1303 | 0 | **PASS** | Produced 1303 successful outputs across 1436 activations; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 289 | 289 | 289 | 0 | **PASS** | Produced 289 successful outputs across 289 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 2735 | 1028 | 12 | 0 | **PASS** | Produced 12 successful outputs across 1028 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 1438 | 1403 | 1327 | 0 | **PASS** | Produced 1327 successful outputs across 1403 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 1438 | 1379 | 1031 | 0 | **PASS** | Produced 1031 successful outputs across 1379 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 2841 | 2841 | 0 | 0 | **FAIL** | Activated 2841 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 1438 | 1403 | 1400 | 0 | **PASS** | Produced 1400 successful outputs across 1403 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 17 | 17 | 0 | 0 | **FAIL** | Activated 17 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | Yes | 2876 | 2798 | 2798 | 0 | **PASS** | Produced 2798 successful outputs across 2798 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 2841 | 1378 | 1378 | 0 | **PASS** | Produced 1378 successful outputs across 1378 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 2841 | 1382 | 1382 | 0 | **PASS** | Produced 1382 successful outputs across 1382 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 2874 | 18 | 18 | 0 | **PASS** | Produced 18 successful outputs across 18 activations; 0 runtime errors were recorded. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 1436 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1436 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
