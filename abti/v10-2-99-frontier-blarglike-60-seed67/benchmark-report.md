# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.99-lumine2-cpu-frontier-navigation` / `v10-2-99-frontier-blarglike-60-seed67`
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
| blarglike | complete | 1 | 0.0 | 60.0 | 41 | 0 | 4 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"active": 41.39999999999999, "failure": 3.5999999999999996, "title": 1.0, "uncertain": 13.600000000000005}`
- lifecycle_state_percent: `{"active": 69.46, "failure": 6.04, "title": 1.68, "uncertain": 22.82}`
- lifecycle_transitions: `11`
- active_gameplay_s: `41.39999999999999`
- lifecycle_owned_s: `59.599999999999994`
- longest_lifecycle_without_input_s: `0.40000000000000013`
- cpu_suppressed_by_lifecycle: `194`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.2`
- death_count: `3`
- restart_latency_mean_s: `5.233333333333334`
- restart_count: `18`
- score_reset_count: `3`
- score_resets: `[{"from": 1.0, "time_s": 16.6, "to": 0.0}, {"from": 1.0, "time_s": 34.4, "to": 0.0}, {"from": 1.0, "time_s": 51.0, "to": 0.0}]`
- score_gained_per_active_second: `0.024154589371980683`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `197`
- held_input_control_s: `327.79999999999995`
- dispatch_rate_hz: `3.3053691275167787`
- dispatched_actions: `195`
- completed_actions: `286`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 289, "mean": 0.116247, "p95": 0.1372}, "adapter_observation_materialization_latency_s": {"count": 289, "mean": 0.01273, "p95": 0.015481}, "browser_capture_latency_s": {"count": 289, "mean": 0.044887, "p95": 0.052229}, "browser_frame_age_s": {"count": 289, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 289, "mean": 0.086888, "p95": 0.1282}, "lumine_image_preparation_latency_s": {"count": 41, "mean": 0.009652, "p95": 0.012106}, "observation_to_action_latency_s": {"count": 289, "mean": 0.155057, "p95": 0.1971}, "official_observation_delivery_latency_s": {"count": 289, "mean": 0.068169, "p95": 0.0763}, "screenshot_capture_latency_s": {"count": 289, "mean": 0.068169, "p95": 0.0763}, "screenshot_persistence_latency_s": {"count": 288, "mean": 0.00101, "p95": 0.002152}}` |
| effective_actions | `286` |
| effective_actions_per_s | `4.766667` |
| model_calls | `41` |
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
| V10.2.95-lumine2-cpu-quoted-restart-prompts | 60.0 | 60.0 | controlled_comparison | True | 0.0 | 0.0 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.17649183799982598 |

## Capability Health Summary

Catalogue v1; 1 episodes and 4118 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 289 | 9 | **PASS** | Produced 289 successful outputs across 1 activations; 9 runtime errors were recorded. Evidence: episode.started, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| CPU exploration and action execution | Yes | 285 | 193 | 193 | 9 | **PASS** | Produced 193 successful outputs across 193 activations; 9 runtime errors were recorded. Evidence: agent.decision, input.dispatched, lifecycle.source_recognition, lifecycle.transition. |
| Visual capture and processing | Yes | 289 | 578 | 493 | 9 | **PASS** | Produced 493 successful outputs across 578 activations; 9 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Lifecycle recognition and recovery | Yes | 289 | 18 | 6 | 9 | **PASS** | Produced 6 successful outputs across 18 activations; 9 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 289 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 578 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 289 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 289 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 289 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 289 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 59 | 59 | 59 | 0 | **PASS** | Produced 59 successful outputs across 59 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 391 | 170 | 117 | 0 | **PASS** | Produced 117 successful outputs across 170 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 289 | 194 | 186 | 0 | **PASS** | Produced 186 successful outputs across 194 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 289 | 194 | 181 | 0 | **PASS** | Produced 181 successful outputs across 194 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 194 | 194 | 0 | 0 | **FAIL** | Activated 194 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 289 | 194 | 182 | 0 | **PASS** | Produced 182 successful outputs across 194 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 117 | 117 | 117 | 0 | **PASS** | Produced 117 successful outputs across 117 activations; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 289 | 194 | 194 | 0 | **PASS** | Produced 194 successful outputs across 194 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 483 | 183 | 183 | 0 | **PASS** | Produced 183 successful outputs across 183 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 483 | 193 | 193 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 289 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 82 | 82 | 41 | 0 | **PASS** | Produced 41 successful outputs across 82 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 2 | 2 | 4 | 0 | **PASS** | Produced 4 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 289 | 289 | 289 | 0 | **PASS** | Produced 289 successful outputs across 289 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 371 | 1237 | 590 | 0 | **PASS** | Produced 590 successful outputs across 1237 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 226 | 226 | 0 | 0 | **FAIL** | Activated 226 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 289 | 9 | **PASS** | Produced 289 successful outputs across 1 activations; 9 runtime errors were recorded. Evidence: episode.started, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| CPU exploration and action execution | Yes | 285 | 193 | 193 | 9 | **PASS** | Produced 193 successful outputs across 193 activations; 9 runtime errors were recorded. Evidence: agent.decision, input.dispatched, lifecycle.source_recognition, lifecycle.transition. |
| Visual capture and processing | Yes | 289 | 578 | 493 | 9 | **PASS** | Produced 493 successful outputs across 578 activations; 9 runtime errors were recorded. Evidence: cpu.visual_assessment, lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Lifecycle recognition and recovery | Yes | 289 | 18 | 6 | 9 | **PASS** | Produced 6 successful outputs across 18 activations; 9 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 289 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 578 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 289 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 289 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 289 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 289 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 59 | 59 | 59 | 0 | **PASS** | Produced 59 successful outputs across 59 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 391 | 170 | 117 | 0 | **PASS** | Produced 117 successful outputs across 170 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 289 | 194 | 186 | 0 | **PASS** | Produced 186 successful outputs across 194 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 289 | 194 | 181 | 0 | **PASS** | Produced 181 successful outputs across 194 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 194 | 194 | 0 | 0 | **FAIL** | Activated 194 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 289 | 194 | 182 | 0 | **PASS** | Produced 182 successful outputs across 194 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Evidence-bounded frontier exploration | Yes | 117 | 117 | 117 | 0 | **PASS** | Produced 117 successful outputs across 117 activations; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 289 | 194 | 194 | 0 | **PASS** | Produced 194 successful outputs across 194 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 483 | 183 | 183 | 0 | **PASS** | Produced 183 successful outputs across 183 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 483 | 193 | 193 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 289 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 82 | 82 | 41 | 0 | **PASS** | Produced 41 successful outputs across 82 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 2 | 2 | 4 | 0 | **PASS** | Produced 4 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 289 | 289 | 289 | 0 | **PASS** | Produced 289 successful outputs across 289 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 371 | 1237 | 590 | 0 | **PASS** | Produced 590 successful outputs across 1237 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 226 | 226 | 0 | 0 | **FAIL** | Activated 226 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle and candidate arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
