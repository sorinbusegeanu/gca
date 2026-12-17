# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.108-gamescaling-shared-spatial-feedback` / `v10-2-108-gamescaling-blarglike-30-seed67-retry1`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `30.0s` / `1` / `67` / `True`
- Execution profile: `gamescaling` / `strategic`
- Artifact profile: `lean`
- Model: `gamescaling` / `None`; backend `OpenAI-compatible vLLM GameScaling API`
- Source revision: `0950625c6f07fb71396d2e847ba06e8ff635932e`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 0 | 0.0 | 30.0 | 0 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |

## Visual lifecycle and action execution

### blarglike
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
| latency_s | `{"action_dispatch_latency_s": {"count": 149, "mean": 0.09784, "p95": 0.1103}, "adapter_observation_materialization_latency_s": {"count": 149, "mean": 0.01547, "p95": 0.019458}, "browser_capture_latency_s": {"count": 0, "mean": null, "p95": null}, "browser_frame_age_s": {"count": 149, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 149, "mean": 0.084628, "p95": 0.0905}, "lumine_image_preparation_latency_s": {"count": 0, "mean": null, "p95": null}, "observation_to_action_latency_s": {"count": 149, "mean": 0.162093, "p95": 0.1717}, "official_observation_delivery_latency_s": {"count": 149, "mean": 0.077464, "p95": 0.0857}, "screenshot_capture_latency_s": {"count": 149, "mean": 0.077464, "p95": 0.0857}, "screenshot_persistence_latency_s": {"count": 0, "mean": null, "p95": null}}` |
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
| V10.2.107-gamescaling-continuous-inference | 30.0 | 30.0 | controlled_comparison | True | 0.0 | 0.0 |
| V10.2 | 30.0 | 30.0 | historical_context | False | 0.020833333333333332 | -0.020833333333333332 |

## Capability Health Summary

Catalogue v1; 1 episodes and 482 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 149 | 298 | **PASS** | Produced 149 successful outputs across 1 activations; 298 runtime errors were recorded. Evidence: episode.started, observation.available, runtime.decision_timing, runtime.failure. |
| CPU exploration and action execution | Yes | 0 | 0 | 0 | 298 | **FAIL** | Activated 0 times but produced no successful outputs; 298 runtime errors were recorded. Evidence: runtime.decision_timing, runtime.failure. |
| Visual capture and processing | Yes | 149 | 149 | 6 | 298 | **PASS** | Produced 6 successful outputs across 149 activations; 298 runtime errors were recorded. Evidence: observation.available, runtime.decision_timing, runtime.failure. |
| Lifecycle recognition and recovery | Yes | 149 | 0 | 0 | 298 | **FAIL** | Activated 0 times but produced no successful outputs; 298 runtime errors were recorded. Evidence: observation.available, runtime.decision_timing, runtime.failure. |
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
| Grounded player identity and fresh position | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Camera movement estimation and compensation | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Spatial world modelling and resource-aware navigation | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Evidence-bounded frontier exploration | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 149 | 298 | **PASS** | Produced 149 successful outputs across 1 activations; 298 runtime errors were recorded. Evidence: episode.started, observation.available, runtime.decision_timing, runtime.failure. |
| CPU exploration and action execution | Yes | 0 | 0 | 0 | 298 | **FAIL** | Activated 0 times but produced no successful outputs; 298 runtime errors were recorded. Evidence: runtime.decision_timing, runtime.failure. |
| Visual capture and processing | Yes | 149 | 149 | 6 | 298 | **PASS** | Produced 6 successful outputs across 149 activations; 298 runtime errors were recorded. Evidence: observation.available, runtime.decision_timing, runtime.failure. |
| Lifecycle recognition and recovery | Yes | 149 | 0 | 0 | 298 | **FAIL** | Activated 0 times but produced no successful outputs; 298 runtime errors were recorded. Evidence: observation.available, runtime.decision_timing, runtime.failure. |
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
| Grounded player identity and fresh position | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Camera movement estimation and compensation | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Spatial world modelling and resource-aware navigation | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Evidence-bounded frontier exploration | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
