# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.101-lumine2-cpu-persistent-frontier-routing` / `v10-2-101-persistent-frontier-blarglike-60-seed67`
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
| blarglike | complete | 1 | 0.0 | 60.0 | 45 | 0 | 4 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"active": 42.99999999999999, "failure": 2.3999999999999986, "success": 1.200000000000001, "title": 1.0, "uncertain": 12.000000000000004}`
- lifecycle_state_percent: `{"active": 72.15, "failure": 4.03, "success": 2.01, "title": 1.68, "uncertain": 20.13}`
- lifecycle_transitions: `11`
- active_gameplay_s: `42.99999999999999`
- lifecycle_owned_s: `59.599999999999994`
- longest_lifecycle_without_input_s: `0.40000000000000013`
- cpu_suppressed_by_lifecycle: `203`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.2`
- death_count: `2`
- restart_latency_mean_s: `4.600000000000001`
- restart_count: `12`
- score_reset_count: `3`
- score_resets: `[{"from": 1.0, "time_s": 16.4, "to": 0.0}, {"from": 1.0, "time_s": 33.0, "to": 0.0}, {"from": 1.0, "time_s": 49.6, "to": 0.0}]`
- score_gained_per_active_second: `0.023255813953488375`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `206`
- held_input_control_s: `330.2`
- dispatch_rate_hz: `3.4563758389261747`
- dispatched_actions: `204`
- completed_actions: `287`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 290, "mean": 0.114173, "p95": 0.1348}, "adapter_observation_materialization_latency_s": {"count": 290, "mean": 0.012564, "p95": 0.015012}, "browser_capture_latency_s": {"count": 290, "mean": 0.04501, "p95": 0.052263}, "browser_frame_age_s": {"count": 290, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 290, "mean": 0.088052, "p95": 0.1282}, "lumine_image_preparation_latency_s": {"count": 45, "mean": 0.009513, "p95": 0.011371}, "observation_to_action_latency_s": {"count": 290, "mean": 0.155974, "p95": 0.1989}, "official_observation_delivery_latency_s": {"count": 290, "mean": 0.067923, "p95": 0.0758}, "screenshot_capture_latency_s": {"count": 290, "mean": 0.067923, "p95": 0.0758}, "screenshot_persistence_latency_s": {"count": 288, "mean": 0.001029, "p95": 0.002037}}` |
| effective_actions | `287` |
| effective_actions_per_s | `4.783333` |
| model_calls | `45` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `4` |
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
| V10.2.100-lumine2-cpu-frontier-arbitration | 60.0 | 60.0 | controlled_comparison | True | 0.0 | 0.0 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.17649183799982598 |

## Capability Health Summary

Catalogue v1; 1 episodes and 4649 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 290 | 6 | **PASS** | Produced 290 successful outputs across 1 activations; 6 runtime errors were recorded. Evidence: episode.started, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| CPU exploration and action execution | Yes | 286 | 202 | 202 | 6 | **PASS** | Produced 202 successful outputs across 202 activations; 6 runtime errors were recorded. Evidence: agent.decision, input.dispatched, lifecycle.source_recognition, lifecycle.transition. |
| Visual capture and processing | Yes | 290 | 580 | 501 | 6 | **PASS** | Produced 501 successful outputs across 580 activations; 6 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Lifecycle recognition and recovery | Yes | 290 | 18 | 6 | 6 | **PASS** | Produced 6 successful outputs across 18 activations; 6 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 290 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 580 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 290 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 290 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 290 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 290 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 59 | 59 | 59 | 0 | **PASS** | Produced 59 successful outputs across 59 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 409 | 167 | 58 | 0 | **PASS** | Produced 58 successful outputs across 167 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 290 | 203 | 195 | 0 | **PASS** | Produced 195 successful outputs across 203 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 290 | 203 | 175 | 0 | **PASS** | Produced 175 successful outputs across 203 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 203 | 203 | 0 | 0 | **FAIL** | Activated 203 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 290 | 203 | 190 | 0 | **PASS** | Produced 190 successful outputs across 203 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 58 | 58 | 56 | 2 | **PASS** | Produced 56 successful outputs across 58 activations; 2 runtime errors were recorded. Evidence: lumine_cpu.navigation_arbitration, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 290 | 203 | 203 | 0 | **PASS** | Produced 203 successful outputs across 203 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 493 | 179 | 179 | 0 | **PASS** | Produced 179 successful outputs across 179 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 493 | 202 | 202 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 290 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 89 | 89 | 44 | 0 | **PASS** | Produced 44 successful outputs across 89 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 2 | 2 | 4 | 0 | **PASS** | Produced 4 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 290 | 290 | 290 | 0 | **PASS** | Produced 290 successful outputs across 290 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 379 | 1471 | 618 | 0 | **PASS** | Produced 618 successful outputs across 1471 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 227 | 227 | 0 | 0 | **FAIL** | Activated 227 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 290 | 6 | **PASS** | Produced 290 successful outputs across 1 activations; 6 runtime errors were recorded. Evidence: episode.started, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| CPU exploration and action execution | Yes | 286 | 202 | 202 | 6 | **PASS** | Produced 202 successful outputs across 202 activations; 6 runtime errors were recorded. Evidence: agent.decision, input.dispatched, lifecycle.source_recognition, lifecycle.transition. |
| Visual capture and processing | Yes | 290 | 580 | 501 | 6 | **PASS** | Produced 501 successful outputs across 580 activations; 6 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Lifecycle recognition and recovery | Yes | 290 | 18 | 6 | 6 | **PASS** | Produced 6 successful outputs across 18 activations; 6 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 290 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 580 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 290 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 290 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 290 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 290 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 59 | 59 | 59 | 0 | **PASS** | Produced 59 successful outputs across 59 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 409 | 167 | 58 | 0 | **PASS** | Produced 58 successful outputs across 167 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 290 | 203 | 195 | 0 | **PASS** | Produced 195 successful outputs across 203 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 290 | 203 | 175 | 0 | **PASS** | Produced 175 successful outputs across 203 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 203 | 203 | 0 | 0 | **FAIL** | Activated 203 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 290 | 203 | 190 | 0 | **PASS** | Produced 190 successful outputs across 203 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 58 | 58 | 56 | 2 | **PASS** | Produced 56 successful outputs across 58 activations; 2 runtime errors were recorded. Evidence: lumine_cpu.navigation_arbitration, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 290 | 203 | 203 | 0 | **PASS** | Produced 203 successful outputs across 203 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 493 | 179 | 179 | 0 | **PASS** | Produced 179 successful outputs across 179 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 493 | 202 | 202 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 290 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 89 | 89 | 44 | 0 | **PASS** | Produced 44 successful outputs across 89 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 2 | 2 | 4 | 0 | **PASS** | Produced 4 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 290 | 290 | 290 | 0 | **PASS** | Produced 290 successful outputs across 290 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 379 | 1471 | 618 | 0 | **PASS** | Produced 618 successful outputs across 1471 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 227 | 227 | 0 | 0 | **FAIL** | Activated 227 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
