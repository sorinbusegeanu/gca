# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.104-lumine2-cpu-smart-quote-restart-dispatch` / `v10-2-104-smart-quote-restart-blarglike-60-seed67`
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
| blarglike | complete | 4 | 0.003329633740288568 | 60.0 | 53 | 0 | 3 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | None |
| blarglike | raw_score | 1 | 4.0 | 4.0 | 4.0 | 4.0 | None |
| blarglike | normalized_score | 1 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | 0.003329633740288568 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"active": 45.99999999999999, "success": 3.6000000000000068, "title": 1.0, "uncertain": 8.999999999999996}`
- lifecycle_state_percent: `{"active": 77.18, "success": 6.04, "title": 1.68, "uncertain": 15.1}`
- lifecycle_transitions: `10`
- active_gameplay_s: `45.99999999999999`
- lifecycle_owned_s: `59.599999999999994`
- longest_lifecycle_without_input_s: `0.40000000000000013`
- cpu_suppressed_by_lifecycle: `212`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.2`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `3`
- score_resets: `[{"from": 2.0, "time_s": 16.6, "to": 0.0}, {"from": 4.0, "time_s": 37.6, "to": 0.0}, {"from": 4.0, "time_s": 58.4, "to": 0.0}]`
- score_gained_per_active_second: `0.08695652173913045`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `221`
- held_input_control_s: `331.0`
- dispatch_rate_hz: `3.7080536912751683`
- dispatched_actions: `216`
- completed_actions: `283`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.003329633740288568**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 288, "mean": 0.115502, "p95": 0.1482}, "adapter_observation_materialization_latency_s": {"count": 288, "mean": 0.012875, "p95": 0.015472}, "browser_capture_latency_s": {"count": 288, "mean": 0.045037, "p95": 0.052195}, "browser_frame_age_s": {"count": 288, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 288, "mean": 0.089167, "p95": 0.1297}, "lumine_image_preparation_latency_s": {"count": 53, "mean": 0.009562, "p95": 0.011918}, "observation_to_action_latency_s": {"count": 288, "mean": 0.157453, "p95": 0.196}, "official_observation_delivery_latency_s": {"count": 288, "mean": 0.068286, "p95": 0.0771}, "screenshot_capture_latency_s": {"count": 288, "mean": 0.068286, "p95": 0.0771}, "screenshot_persistence_latency_s": {"count": 287, "mean": 0.001028, "p95": 0.002163}}` |
| effective_actions | `283` |
| effective_actions_per_s | `4.716667` |
| model_calls | `53` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `3` |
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
| V10.2.103-lumine2-cpu-clear-visual-association | 60.0 | 60.0 | controlled_comparison | True | 0.0 | 0.003329633740288568 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.1731622042595374 |

## Capability Health Summary

Catalogue v1; 1 episodes and 4838 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 288 | 0 | **PASS** | Produced 288 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 280 | 212 | 212 | 0 | **PASS** | Produced 212 successful outputs across 212 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 288 | 576 | 510 | 0 | **PASS** | Produced 510 successful outputs across 576 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 288 | 18 | 6 | 0 | **PASS** | Produced 6 successful outputs across 18 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 288 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 576 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 288 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 288 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 288 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 288 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 59 | 59 | 59 | 0 | **PASS** | Produced 59 successful outputs across 59 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 437 | 53 | 38 | 0 | **PASS** | Produced 38 successful outputs across 53 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 288 | 216 | 209 | 0 | **PASS** | Produced 209 successful outputs across 216 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 288 | 216 | 207 | 0 | **PASS** | Produced 207 successful outputs across 216 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 216 | 216 | 0 | 0 | **FAIL** | Activated 216 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 288 | 216 | 210 | 0 | **PASS** | Produced 210 successful outputs across 216 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 38 | 38 | 35 | 3 | **PASS** | Produced 35 successful outputs across 38 activations; 3 runtime errors were recorded. Evidence: lumine_cpu.navigation_arbitration, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 288 | 216 | 216 | 0 | **PASS** | Produced 216 successful outputs across 216 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 504 | 207 | 207 | 0 | **PASS** | Produced 207 successful outputs across 207 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 504 | 215 | 215 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 288 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 106 | 106 | 53 | 0 | **PASS** | Produced 53 successful outputs across 106 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 4 | 4 | 9 | 0 | **PASS** | Produced 9 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 288 | 288 | 288 | 0 | **PASS** | Produced 288 successful outputs across 288 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 394 | 1636 | 649 | 0 | **PASS** | Produced 649 successful outputs across 1636 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 223 | 223 | 0 | 0 | **FAIL** | Activated 223 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 288 | 0 | **PASS** | Produced 288 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 280 | 212 | 212 | 0 | **PASS** | Produced 212 successful outputs across 212 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 288 | 576 | 510 | 0 | **PASS** | Produced 510 successful outputs across 576 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 288 | 18 | 6 | 0 | **PASS** | Produced 6 successful outputs across 18 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 288 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 576 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 288 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 288 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 288 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 288 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 59 | 59 | 59 | 0 | **PASS** | Produced 59 successful outputs across 59 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 437 | 53 | 38 | 0 | **PASS** | Produced 38 successful outputs across 53 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 288 | 216 | 209 | 0 | **PASS** | Produced 209 successful outputs across 216 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 288 | 216 | 207 | 0 | **PASS** | Produced 207 successful outputs across 216 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 216 | 216 | 0 | 0 | **FAIL** | Activated 216 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 288 | 216 | 210 | 0 | **PASS** | Produced 210 successful outputs across 216 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 38 | 38 | 35 | 3 | **PASS** | Produced 35 successful outputs across 38 activations; 3 runtime errors were recorded. Evidence: lumine_cpu.navigation_arbitration, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 288 | 216 | 216 | 0 | **PASS** | Produced 216 successful outputs across 216 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 504 | 207 | 207 | 0 | **PASS** | Produced 207 successful outputs across 207 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 504 | 215 | 215 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 288 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 106 | 106 | 53 | 0 | **PASS** | Produced 53 successful outputs across 106 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 4 | 4 | 9 | 0 | **PASS** | Produced 9 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 288 | 288 | 288 | 0 | **PASS** | Produced 288 successful outputs across 288 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 394 | 1636 | 649 | 0 | **PASS** | Produced 649 successful outputs across 1636 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 223 | 223 | 0 | 0 | **FAIL** | Activated 223 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
