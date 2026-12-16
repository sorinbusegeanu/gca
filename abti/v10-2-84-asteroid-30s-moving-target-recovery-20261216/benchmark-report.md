# Benchmark Report

## Configuration

- Validity: **invalid**
- Version / run: `V10.2.84-lumine2-gameplay-recovery` / `v10-2-84-asteroid-30s-moving-target-recovery-20261216`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['asteroid_capitalist']` / `30.0s` / `1` / `67` / `True`
- Execution profile: `lumine2` / `strategic`
- Artifact profile: `diagnostic`
- Model: `Lumine2-EN` / `None`; backend `official Lumine 2 HTTP API`
- Source revision: `768c541d20edb892fdc3002bd80dc37600c70dc9`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 0 | 0.0 | 30.0 | 0 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| asteroid_capitalist | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `N/A`
- lifecycle_state_percent: `N/A`
- lifecycle_transitions: `N/A`
- active_gameplay_s: `N/A`
- lifecycle_owned_s: `N/A`
- longest_lifecycle_without_input_s: `N/A`
- cpu_suppressed_by_lifecycle: `N/A`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `N/A`
- time_to_first_active_s: `N/A`
- death_count: `N/A`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `N/A`
- held_input_control_s: `N/A`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `N/A`
- completed_actions: `N/A`
- cancelled_actions: `N/A`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 149, "mean": 0.111313, "p95": 0.1159}, "adapter_observation_materialization_latency_s": {"count": 149, "mean": 0.009725, "p95": 0.011277}, "browser_capture_latency_s": {"count": 149, "mean": 0.033404, "p95": 0.035138}, "browser_frame_age_s": {"count": 149, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 149, "mean": 0.038035, "p95": 0.0431}, "lumine_image_preparation_latency_s": {"count": 0, "mean": null, "p95": null}, "observation_to_action_latency_s": {"count": 149, "mean": 0.089316, "p95": 0.0936}, "official_observation_delivery_latency_s": {"count": 149, "mean": 0.051281, "p95": 0.0531}, "screenshot_capture_latency_s": {"count": 149, "mean": 0.051281, "p95": 0.0531}, "screenshot_persistence_latency_s": {"count": 6, "mean": 0.000769, "p95": 0.001376}}` |
| effective_actions | `0` |
| effective_actions_per_s | `0.0` |
| model_calls | `0` |
| tokens | `{"completion_tokens": 0, "prompt_tokens": 0, "total_tokens": 0}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `30.0` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.83-lumine2-lifecycle-candidate-fix | 30.0 | 30.0 | invalid_current_configuration | False | 0.0 | 0.0 |
| V1 | 30.0 | 30.0 | invalid_current_configuration | False | 0.034463650590411156 | -0.034463650590411156 |

This benchmark is preserved as historical diagnostic evidence and excluded from controlled comparisons.

## Capability Health Summary

Catalogue v1; 1 episodes and 638 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 149 | 447 | **PASS** | Produced 149 successful outputs across 1 activations; 447 runtime errors were recorded. Evidence: episode.started, lumine_cpu.assessment, observation.available, runtime.decision_timing, runtime.failure. |
| CPU exploration and action execution | No | 0 | 0 | 0 | 447 | **DISABLED** | Configuration disables this capability. Evidence: lumine_cpu.assessment, runtime.decision_timing, runtime.failure. |
| Visual capture and processing | Yes | 149 | 149 | 6 | 447 | **PASS** | Produced 6 successful outputs across 149 activations; 447 runtime errors were recorded. Evidence: lumine_cpu.assessment, observation.available, runtime.decision_timing, runtime.failure. |
| Lifecycle recognition and recovery | No | 149 | 0 | 0 | 447 | **DISABLED** | Configuration disables this capability. Evidence: lumine_cpu.assessment, observation.available, runtime.decision_timing, runtime.failure. |
| Strategic LLM scheduling and guidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Adaptive tactical visual input | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Camera movement estimation and compensation | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Standalone Lumine inference | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Lumine dynamic public-metadata prompt composition | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | No | 149 | 149 | 0 | 149 | **DISABLED** | Configuration disables this capability. Evidence: lumine_cpu.assessment. |
| CPU and Lumine action arbitration | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 149 | 447 | **PASS** | Produced 149 successful outputs across 1 activations; 447 runtime errors were recorded. Evidence: episode.started, lumine_cpu.assessment, observation.available, runtime.decision_timing, runtime.failure. |
| CPU exploration and action execution | No | 0 | 0 | 0 | 447 | **DISABLED** | Configuration disables this capability. Evidence: lumine_cpu.assessment, runtime.decision_timing, runtime.failure. |
| Visual capture and processing | Yes | 149 | 149 | 6 | 447 | **PASS** | Produced 6 successful outputs across 149 activations; 447 runtime errors were recorded. Evidence: lumine_cpu.assessment, observation.available, runtime.decision_timing, runtime.failure. |
| Lifecycle recognition and recovery | No | 149 | 0 | 0 | 447 | **DISABLED** | Configuration disables this capability. Evidence: lumine_cpu.assessment, observation.available, runtime.decision_timing, runtime.failure. |
| Strategic LLM scheduling and guidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Adaptive tactical visual input | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Camera movement estimation and compensation | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Standalone Lumine inference | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Lumine dynamic public-metadata prompt composition | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Lumine validated physical input execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU visual monitoring alongside Lumine gameplay | No | 149 | 149 | 0 | 149 | **DISABLED** | Configuration disables this capability. Evidence: lumine_cpu.assessment. |
| CPU and Lumine action arbitration | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
