# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.96-gamescaling-direct-fresh-proposals` / `20261217_0749`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `30.0s` / `1` / `67` / `True`
- Execution profile: `gamescaling` / `strategic`
- Artifact profile: `diagnostic`
- Model: `gamescaling` / `None`; backend `OpenAI-compatible vLLM GameScaling API`
- Source revision: `c8662e3150ec00fcdd0ef84e007e9f0cd4f13bd2`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 1 | 0.0 | 30.0 | 0 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"unknown": 29.599999999999998}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `29.599999999999998`
- longest_lifecycle_without_input_s: `0.20000000000000284`
- cpu_suppressed_by_lifecycle: `59`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 1.0, "time_s": 18.2, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `556`
- held_input_control_s: `125.60000000000001`
- dispatch_rate_hz: `18.783783783783786`
- dispatched_actions: `90`
- completed_actions: `114`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 149, "mean": 0.166062, "p95": 0.184}, "adapter_observation_materialization_latency_s": {"count": 149, "mean": 0.015302, "p95": 0.017388}, "browser_capture_latency_s": {"count": 0, "mean": null, "p95": null}, "browser_frame_age_s": {"count": 149, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 149, "mean": 0.021805, "p95": 0.025}, "lumine_image_preparation_latency_s": {"count": 0, "mean": null, "p95": null}, "observation_to_action_latency_s": {"count": 149, "mean": 0.09764, "p95": 0.1074}, "official_observation_delivery_latency_s": {"count": 149, "mean": 0.075835, "p95": 0.0852}, "screenshot_capture_latency_s": {"count": 149, "mean": 0.075835, "p95": 0.0852}, "screenshot_persistence_latency_s": {"count": 0, "mean": null, "p95": null}}` |
| effective_actions | `114` |
| effective_actions_per_s | `3.8` |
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
| V10.2 | 30.0 | 30.0 | historical_context | False | 0.0 | 0.0 |
| V10.2 | 30.0 | 30.0 | historical_context | False | 0.020833333333333332 | -0.020833333333333332 |

## Capability Health Summary

Catalogue v1; 1 episodes and 1549 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 149 | 0 | **PASS** | Produced 149 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 149 | 556 | 556 | 0 | **PASS** | Produced 556 successful outputs across 556 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 149 | 149 | 96 | 0 | **PASS** | Produced 96 successful outputs across 149 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 298 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 556 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 556 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched. |
| Camera movement estimation and compensation | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Spatial world modelling and resource-aware navigation | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Evidence-bounded frontier exploration | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 99 | 99 | 49 | 0 | **PASS** | Produced 49 successful outputs across 99 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 99 | 99 | 49 | 0 | **PASS** | Produced 49 successful outputs across 99 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 48 | 32 | 0 | **PASS** | Produced 32 successful outputs across 48 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 149 | 0 | **PASS** | Produced 149 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 149 | 556 | 556 | 0 | **PASS** | Produced 556 successful outputs across 556 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 149 | 149 | 96 | 0 | **PASS** | Produced 96 successful outputs across 149 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 298 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | Yes | 556 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 556 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched. |
| Camera movement estimation and compensation | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Entity velocity and trajectory prediction | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Spatial world modelling and resource-aware navigation | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Evidence-bounded frontier exploration | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 149 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 149 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 149 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | Yes | 99 | 99 | 49 | 0 | **PASS** | Produced 49 successful outputs across 99 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Confirmed screenshot and executed-action history sent to GameScaling | Yes | 99 | 99 | 49 | 0 | **PASS** | Produced 49 successful outputs across 99 activations; 0 runtime errors were recorded. Evidence: gamescaling.inference_attempt. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | Yes | 0 | 48 | 32 | 0 | **PASS** | Produced 32 successful outputs across 48 activations; 0 runtime errors were recorded. Evidence: gamescaling.arbitration. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
