# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.91-lumine2-cpu-closed-loop-feedback` / `v10-2-91-closed-loop-blarglike-60-seed67`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `lumine2-cpu` / `strategic`
- Artifact profile: `diagnostic`
- Model: `Lumine2` / `None`; backend `official Lumine 2 HTTP API`
- Source revision: `931fade15d4043db2d703031c78dd0b639ec6b12`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 1 | 0.0 | 60.0 | 63 | 0 | 2 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"active": 48.99999999999999, "success": 4.800000000000008, "title": 1.0, "uncertain": 4.799999999999995}`
- lifecycle_state_percent: `{"active": 82.21, "success": 8.05, "title": 1.68, "uncertain": 8.05}`
- lifecycle_transitions: `14`
- active_gameplay_s: `48.99999999999999`
- lifecycle_owned_s: `59.599999999999994`
- longest_lifecycle_without_input_s: `0.4000000000000057`
- cpu_suppressed_by_lifecycle: `242`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.2`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `4`
- score_resets: `[{"from": 1.0, "time_s": 13.6, "to": 0.0}, {"from": 1.0, "time_s": 33.2, "to": 0.0}, {"from": 1.0, "time_s": 45.6, "to": 0.0}, {"from": 1.0, "time_s": 57.6, "to": 0.0}]`
- score_gained_per_active_second: `0.020408163265306124`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `241`
- held_input_control_s: `105.39999999999999`
- dispatch_rate_hz: `4.043624161073826`
- dispatched_actions: `241`
- completed_actions: `291`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 292, "mean": 0.112076, "p95": 0.1406}, "adapter_observation_materialization_latency_s": {"count": 292, "mean": 0.012935, "p95": 0.015433}, "browser_capture_latency_s": {"count": 292, "mean": 0.045183, "p95": 0.05334}, "browser_frame_age_s": {"count": 292, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 292, "mean": 0.088542, "p95": 0.1271}, "lumine_image_preparation_latency_s": {"count": 63, "mean": 0.009569, "p95": 0.012313}, "observation_to_action_latency_s": {"count": 292, "mean": 0.156439, "p95": 0.194}, "official_observation_delivery_latency_s": {"count": 292, "mean": 0.067896, "p95": 0.0767}, "screenshot_capture_latency_s": {"count": 292, "mean": 0.067896, "p95": 0.0767}, "screenshot_persistence_latency_s": {"count": 292, "mean": 0.001041, "p95": 0.002372}}` |
| effective_actions | `583` |
| effective_actions_per_s | `9.716667` |
| model_calls | `63` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `2` |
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
| V10.2.90-lumine2-cpu-rare-hue-proposals | 60.0 | 60.0 | controlled_comparison | True | 0.0 | 0.0 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.17649183799982598 |

## Capability Health Summary

Catalogue v1; 1 episodes and 4539 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 292 | 0 | **PASS** | Produced 292 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 292 | 241 | 241 | 0 | **PASS** | Produced 241 successful outputs across 241 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 292 | 584 | 539 | 0 | **PASS** | Produced 539 successful outputs across 584 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 292 | 22 | 8 | 0 | **PASS** | Produced 8 successful outputs across 22 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 292 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 584 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 292 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 292 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 292 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 292 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 60 | 60 | 60 | 0 | **PASS** | Produced 60 successful outputs across 60 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 475 | 156 | 8 | 0 | **PASS** | Produced 8 successful outputs across 156 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 292 | 234 | 216 | 0 | **PASS** | Produced 216 successful outputs across 234 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 292 | 234 | 207 | 0 | **PASS** | Produced 207 successful outputs across 234 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 234 | 234 | 0 | 0 | **FAIL** | Activated 234 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 292 | 234 | 226 | 0 | **PASS** | Produced 226 successful outputs across 234 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 292 | 234 | 234 | 0 | **PASS** | Produced 234 successful outputs across 234 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 526 | 208 | 208 | 0 | **PASS** | Produced 208 successful outputs across 208 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 526 | 231 | 231 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 292 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 125 | 125 | 62 | 0 | **PASS** | Produced 62 successful outputs across 125 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 292 | 292 | 292 | 0 | **PASS** | Produced 292 successful outputs across 292 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 417 | 1505 | 717 | 0 | **PASS** | Produced 717 successful outputs across 1505 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 221 | 221 | 0 | 0 | **FAIL** | Activated 221 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 292 | 0 | **PASS** | Produced 292 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 292 | 241 | 241 | 0 | **PASS** | Produced 241 successful outputs across 241 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 292 | 584 | 539 | 0 | **PASS** | Produced 539 successful outputs across 584 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 292 | 22 | 8 | 0 | **PASS** | Produced 8 successful outputs across 22 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 292 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 584 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 292 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 292 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 292 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 292 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 60 | 60 | 60 | 0 | **PASS** | Produced 60 successful outputs across 60 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 475 | 156 | 8 | 0 | **PASS** | Produced 8 successful outputs across 156 activations; 0 runtime errors were recorded. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 292 | 234 | 216 | 0 | **PASS** | Produced 216 successful outputs across 234 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 292 | 234 | 207 | 0 | **PASS** | Produced 207 successful outputs across 234 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 234 | 234 | 0 | 0 | **FAIL** | Activated 234 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 292 | 234 | 226 | 0 | **PASS** | Produced 226 successful outputs across 234 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 292 | 234 | 234 | 0 | **PASS** | Produced 234 successful outputs across 234 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 526 | 208 | 208 | 0 | **PASS** | Produced 208 successful outputs across 208 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | No | 526 | 231 | 231 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | No | 292 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 125 | 125 | 62 | 0 | **PASS** | Produced 62 successful outputs across 125 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 292 | 292 | 292 | 0 | **PASS** | Produced 292 successful outputs across 292 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| Continuous CPU proposals with asynchronous Lumine action arbitration | Yes | 417 | 1505 | 717 | 0 | **PASS** | Produced 717 successful outputs across 1505 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 221 | 221 | 0 | 0 | **FAIL** | Activated 221 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
