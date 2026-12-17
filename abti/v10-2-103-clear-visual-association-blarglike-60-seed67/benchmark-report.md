# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.103-lumine2-cpu-clear-visual-association` / `v10-2-103-clear-visual-association-blarglike-60-seed67`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `lumine2-cpu` / `strategic`
- Artifact profile: `lean`
- Model: `Lumine2` / `None`; backend `official Lumine 2 HTTP API`
- Source revision: `931fade15d4043db2d703031c78dd0b639ec6b12`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 1 | 0.0 | 60.0 | 25 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"active": 14.399999999999999, "success": 44.199999999999996, "title": 1.0}`
- lifecycle_state_percent: `{"active": 24.16, "success": 74.16, "title": 1.68}`
- lifecycle_transitions: `3`
- active_gameplay_s: `14.399999999999999`
- lifecycle_owned_s: `59.599999999999994`
- longest_lifecycle_without_input_s: `0.40000000000000013`
- cpu_suppressed_by_lifecycle: `66`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.2`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `0.06944444444444445`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `70`
- held_input_control_s: `286.4`
- dispatch_rate_hz: `1.1744966442953022`
- dispatched_actions: `68`
- completed_actions: `293`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 296, "mean": 0.117948, "p95": 0.1319}, "adapter_observation_materialization_latency_s": {"count": 296, "mean": 0.012634, "p95": 0.014804}, "browser_capture_latency_s": {"count": 296, "mean": 0.045631, "p95": 0.051818}, "browser_frame_age_s": {"count": 296, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 296, "mean": 0.079358, "p95": 0.1081}, "lumine_image_preparation_latency_s": {"count": 25, "mean": 0.009647, "p95": 0.012549}, "observation_to_action_latency_s": {"count": 296, "mean": 0.146433, "p95": 0.176}, "official_observation_delivery_latency_s": {"count": 296, "mean": 0.067075, "p95": 0.0756}, "screenshot_capture_latency_s": {"count": 296, "mean": 0.067075, "p95": 0.0756}, "screenshot_persistence_latency_s": {"count": 296, "mean": 0.00083, "p95": 0.001542}}` |
| effective_actions | `293` |
| effective_actions_per_s | `4.883333` |
| model_calls | `25` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.102-lumine2-cpu-success-banner-precedence | 60.0 | 60.0 | controlled_comparison | True | 0.0 | 0.0 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.17649183799982598 |

## Capability Health Summary

Catalogue v1; 1 episodes and 3394 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 296 | 0 | **PASS** | Produced 296 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 292 | 66 | 66 | 0 | **PASS** | Produced 66 successful outputs across 66 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 296 | 592 | 375 | 0 | **PASS** | Produced 375 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 296 | 76 | 73 | 0 | **PASS** | Produced 73 successful outputs across 76 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 592 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 138 | 65 | 55 | 0 | **PASS** | Produced 55 successful outputs across 65 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 296 | 68 | 63 | 0 | **PASS** | Produced 63 successful outputs across 68 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 296 | 68 | 67 | 0 | **PASS** | Produced 67 successful outputs across 68 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 68 | 68 | 0 | 0 | **FAIL** | Activated 68 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 296 | 68 | 67 | 0 | **PASS** | Produced 67 successful outputs across 68 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 55 | 55 | 55 | 0 | **PASS** | Produced 55 successful outputs across 55 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.navigation_arbitration, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 296 | 68 | 68 | 0 | **PASS** | Produced 68 successful outputs across 68 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 364 | 67 | 67 | 0 | **PASS** | Produced 67 successful outputs across 67 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 364 | 67 | 67 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 50 | 50 | 25 | 0 | **PASS** | Produced 25 successful outputs across 50 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 2 | 2 | 4 | 0 | **PASS** | Produced 4 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 296 | 296 | 296 | 0 | **PASS** | Produced 296 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 346 | 566 | 204 | 0 | **PASS** | Produced 204 successful outputs across 566 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 278 | 278 | 0 | 0 | **FAIL** | Activated 278 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 296 | 0 | **PASS** | Produced 296 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 292 | 66 | 66 | 0 | **PASS** | Produced 66 successful outputs across 66 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 296 | 592 | 375 | 0 | **PASS** | Produced 375 successful outputs across 592 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 296 | 76 | 73 | 0 | **PASS** | Produced 73 successful outputs across 76 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 592 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 138 | 65 | 55 | 0 | **PASS** | Produced 55 successful outputs across 65 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 296 | 68 | 63 | 0 | **PASS** | Produced 63 successful outputs across 68 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 296 | 68 | 67 | 0 | **PASS** | Produced 67 successful outputs across 68 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 68 | 68 | 0 | 0 | **FAIL** | Activated 68 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 296 | 68 | 67 | 0 | **PASS** | Produced 67 successful outputs across 68 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 55 | 55 | 55 | 0 | **PASS** | Produced 55 successful outputs across 55 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.navigation_arbitration, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 296 | 68 | 68 | 0 | **PASS** | Produced 68 successful outputs across 68 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 364 | 67 | 67 | 0 | **PASS** | Produced 67 successful outputs across 67 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 364 | 67 | 67 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 50 | 50 | 25 | 0 | **PASS** | Produced 25 successful outputs across 50 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 2 | 2 | 4 | 0 | **PASS** | Produced 4 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 296 | 296 | 296 | 0 | **PASS** | Produced 296 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 346 | 566 | 204 | 0 | **PASS** | Produced 204 successful outputs across 566 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 278 | 278 | 0 | 0 | **FAIL** | Activated 278 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
