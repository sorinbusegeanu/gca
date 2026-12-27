# Benchmark Report

## Configuration

- Validity: **invalid**
- Version / run: `V4.0.0-GCA-Starter` / `v400-blarglike-final`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `gcastarter` / `strategic`
- Artifact profile: `diagnostic`
- Model: `qwen4-35b-a3b-compact` / `None`; backend `OpenAI-compatible vLLM GameScaling API`
- Source revision: `bf4e1ea516a9e19d10249fe28c2a62ccb0a1f3f6`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 1 | 0.0 | 237.8 | 21 | 0 | 113 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"unknown": 230.8}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `230.8`
- longest_lifecycle_without_input_s: `0.20000000000001705`
- cpu_suppressed_by_lifecycle: `76`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 1.0, "time_s": 60.0, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `224`
- held_input_control_s: `102.80000000000007`
- dispatch_rate_hz: `0.9705372616984401`
- dispatched_actions: `76`
- completed_actions: `76`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 1057, "mean": 0.28926, "p95": 0.5859}, "adapter_observation_materialization_latency_s": {"count": 1057, "mean": 0.026263, "p95": 0.043295}, "browser_capture_latency_s": {"count": 0, "mean": null, "p95": null}, "browser_frame_age_s": {"count": 1057, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 1057, "mean": 0.053234, "p95": 0.1769}, "lumine_image_preparation_latency_s": {"count": 0, "mean": null, "p95": null}, "observation_to_action_latency_s": {"count": 1057, "mean": 0.175296, "p95": 0.3018}, "official_observation_delivery_latency_s": {"count": 1057, "mean": 0.122062, "p95": 0.1907}, "screenshot_capture_latency_s": {"count": 1057, "mean": 0.122062, "p95": 0.1907}, "screenshot_persistence_latency_s": {"count": 0, "mean": null, "p95": null}}` |
| effective_actions | `76` |
| effective_actions_per_s | `0.319596` |
| model_calls | `21` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `113` |
| episodes | `1` |
| duration_s | `237.8` |
| blarglike strategic request types | `{"strategic_v8": 21}` |
| blarglike strategic request outcomes | `{"strategic_v8": {"invalid": 20}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V3.7.6-GCA-Starter | 300.0 | 300.0 | invalid_current_configuration | False | 0.0011098779134295228 | -0.0011098779134295228 |
| V3.3.121-GCA-Starter | 300.0 | 300.0 | invalid_current_configuration | False | 0.32666666666666666 | -0.32666666666666666 |

This benchmark is preserved as historical diagnostic evidence and excluded from controlled comparisons.

## Capability Health Summary

Catalogue v1; 1 episodes and 3369 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 0 | 0 | 1057 | 40 | **PASS** | Produced 1057 successful outputs across 0 activations; 40 runtime errors were recorded. Evidence: gca_v4.strategy, model.response, observation.available. |
| CPU exploration and action execution | Yes | 152 | 224 | 224 | 40 | **PASS** | Produced 224 successful outputs across 224 activations; 40 runtime errors were recorded. Evidence: agent.decision, gca_v4.strategy, input.dispatched, model.response. |
| Visual capture and processing | Yes | 1057 | 1057 | 154 | 40 | **PASS** | Produced 154 successful outputs across 1057 activations; 40 runtime errors were recorded. Evidence: gca_v4.strategy, model.response, observation.available. |
| Lifecycle recognition and recovery | Yes | 153 | 157 | 87 | 40 | **PASS** | Produced 87 successful outputs across 157 activations; 40 runtime errors were recorded. Evidence: gca_v4.strategy, gcastarter.script_arbitration, gcastarter.start_restart, model.response. |
| Strategic LLM scheduling and guidance | Yes | 152 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 152 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 1209 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1209 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 152 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 152 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 152 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 152 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 152 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 152 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 213 | 213 | 213 | 0 | **PASS** | Produced 213 successful outputs across 213 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 224 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1057 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1057 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1057 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Verified route-step execution feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1057 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion estimation and confirmed movement-effect learning | No | 1057 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1057 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 152 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Confirmed screenshot and executed-action history sent to GameScaling | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Structured JSON actions from the Qwen Starter inference endpoint | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Fresh grounded Qwen actions selected over the GCA Starter explorer | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Confirmed screenshot and executed-action history sent to Qwen | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous proposals from the configured GCA Starter inference backend | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Fresh grounded GCA Starter model proposals selected over the CPU explorer | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Confirmed screenshot and action history sent to the GCA Starter model backend | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Strategic recommendations integrated into CPU explorer arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Structured visual identity, controls and persistent behaviour guidance | Yes | 21 | 21 | 0 | 20 | **FAIL** | Activated 21 times but produced no successful outputs; 20 runtime errors were recorded. Evidence: gca_v4.strategy, model.request.created. |
| CPU localization of the player and matching behaviour targets | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| UCB selection influenced by current visual guidance, with verified execution feedback | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| LLM selected targets with CPU localized one-step movement | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Strategic recovery actions grounded and executed by StartRestart | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Training-only consolidation of transferable strategic advice | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Opt-in score-driven GCA Starter strategy selection | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous visible-score extraction and strategy reward feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Optional correlated GCA Starter debug evidence capture | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous PP-OCRv5 extraction using CUDA when available, with CPU fallback | Yes | 153 | 153 | 128 | 0 | **PASS** | Produced 128 successful outputs across 153 activations; 0 runtime errors were recorded. Evidence: gcastarter.ppocrv5. |
| Source-correlated V6 strategic LLM score, resource and visible failure measurements | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Source-correlated changes in valid strategic resource indicator values with overlapping executed scripts | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Normalized objective-indicator rewards credited to verified GCA Starter scripts | Yes | 55 | 55 | 0 | 0 | **FAIL** | Activated 55 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: gcastarter.cpu_reward_update. |
| Visible gameplay failure messages correlated with completed executions and applied to CPU action learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Debug-only strategic assessment of executed script outcomes against physical and visual evidence | No | 151 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gcastarter.gameplay_execution_evidence. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 0 | 0 | 1057 | 40 | **PASS** | Produced 1057 successful outputs across 0 activations; 40 runtime errors were recorded. Evidence: gca_v4.strategy, model.response, observation.available. |
| CPU exploration and action execution | Yes | 152 | 224 | 224 | 40 | **PASS** | Produced 224 successful outputs across 224 activations; 40 runtime errors were recorded. Evidence: agent.decision, gca_v4.strategy, input.dispatched, model.response. |
| Visual capture and processing | Yes | 1057 | 1057 | 154 | 40 | **PASS** | Produced 154 successful outputs across 1057 activations; 40 runtime errors were recorded. Evidence: gca_v4.strategy, model.response, observation.available. |
| Lifecycle recognition and recovery | Yes | 153 | 157 | 87 | 40 | **PASS** | Produced 87 successful outputs across 157 activations; 40 runtime errors were recorded. Evidence: gca_v4.strategy, gcastarter.script_arbitration, gcastarter.start_restart, model.response. |
| Strategic LLM scheduling and guidance | Yes | 152 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 152 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 1209 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1209 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 152 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 152 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 152 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 152 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 152 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 152 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 213 | 213 | 213 | 0 | **PASS** | Produced 213 successful outputs across 213 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 224 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1057 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1057 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1057 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Verified route-step execution feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1057 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion estimation and confirmed movement-effect learning | No | 1057 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1057 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 152 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine dynamic public-metadata prompt composition | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Lumine validated physical input execution | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| CPU visual monitoring alongside Lumine gameplay | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Continuous CPU selection with direct execution of fresh grounded Lumine proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Evidence-gated CPU recovery takeover | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous GameScaling vLLM action proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Confirmed screenshot and executed-action history sent to GameScaling | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Independent GameScaling CPU lifecycle with direct execution of fresh grounded proposals | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Structured JSON actions from the Qwen Starter inference endpoint | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Fresh grounded Qwen actions selected over the GCA Starter explorer | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Confirmed screenshot and executed-action history sent to Qwen | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous proposals from the configured GCA Starter inference backend | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Fresh grounded GCA Starter model proposals selected over the CPU explorer | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Confirmed screenshot and action history sent to the GCA Starter model backend | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Strategic recommendations integrated into CPU explorer arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Structured visual identity, controls and persistent behaviour guidance | Yes | 21 | 21 | 0 | 20 | **FAIL** | Activated 21 times but produced no successful outputs; 20 runtime errors were recorded. Evidence: gca_v4.strategy, model.request.created. |
| CPU localization of the player and matching behaviour targets | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| UCB selection influenced by current visual guidance, with verified execution feedback | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| LLM selected targets with CPU localized one-step movement | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Strategic recovery actions grounded and executed by StartRestart | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Training-only consolidation of transferable strategic advice | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Opt-in score-driven GCA Starter strategy selection | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous visible-score extraction and strategy reward feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Optional correlated GCA Starter debug evidence capture | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous PP-OCRv5 extraction using CUDA when available, with CPU fallback | Yes | 153 | 153 | 128 | 0 | **PASS** | Produced 128 successful outputs across 153 activations; 0 runtime errors were recorded. Evidence: gcastarter.ppocrv5. |
| Source-correlated V6 strategic LLM score, resource and visible failure measurements | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Source-correlated changes in valid strategic resource indicator values with overlapping executed scripts | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Normalized objective-indicator rewards credited to verified GCA Starter scripts | Yes | 55 | 55 | 0 | 0 | **FAIL** | Activated 55 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: gcastarter.cpu_reward_update. |
| Visible gameplay failure messages correlated with completed executions and applied to CPU action learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Debug-only strategic assessment of executed script outcomes against physical and visual evidence | No | 151 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gcastarter.gameplay_execution_evidence. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
