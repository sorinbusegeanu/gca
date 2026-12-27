# Benchmark Report

## Configuration

- Validity: **invalid**
- Version / run: `V4.0.0-GCA-Starter` / `v400-blarglike-verified`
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
| blarglike | complete | 3 | 0.0022197558268590455 | 249.45 | 22 | 0 | 129 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0022197558268590455 | 0.0022197558268590455 | 0.0022197558268590455 | 0.0022197558268590455 | None |
| blarglike | raw_score | 1 | 3.0 | 3.0 | 3.0 | 3.0 | None |
| blarglike | normalized_score | 1 | 0.0022197558268590455 | 0.0022197558268590455 | 0.0022197558268590455 | 0.0022197558268590455 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"unknown": 244.8}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `244.8`
- longest_lifecycle_without_input_s: `0.3999999999999999`
- cpu_suppressed_by_lifecycle: `76`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 3.0, "time_s": 128.4, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `220`
- held_input_control_s: `108.60000000000002`
- dispatch_rate_hz: `0.8986928104575163`
- dispatched_actions: `76`
- completed_actions: `77`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0022197558268590455**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 1111, "mean": 0.27836, "p95": 0.6071}, "adapter_observation_materialization_latency_s": {"count": 1111, "mean": 0.023772, "p95": 0.038452}, "browser_capture_latency_s": {"count": 0, "mean": null, "p95": null}, "browser_frame_age_s": {"count": 1111, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 1111, "mean": 0.049137, "p95": 0.1778}, "lumine_image_preparation_latency_s": {"count": 0, "mean": null, "p95": null}, "observation_to_action_latency_s": {"count": 1111, "mean": 0.1627, "p95": 0.3084}, "official_observation_delivery_latency_s": {"count": 1111, "mean": 0.113563, "p95": 0.19}, "screenshot_capture_latency_s": {"count": 1111, "mean": 0.113563, "p95": 0.19}, "screenshot_persistence_latency_s": {"count": 0, "mean": null, "p95": null}}` |
| effective_actions | `76` |
| effective_actions_per_s | `0.30467` |
| model_calls | `22` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `129` |
| episodes | `1` |
| duration_s | `249.45` |
| blarglike strategic request types | `{"strategic_v8": 22}` |
| blarglike strategic request outcomes | `{"strategic_v8": {"completed": 19, "invalid": 2}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V3.7.6-GCA-Starter | 300.0 | 300.0 | invalid_current_configuration | False | 0.0011098779134295228 | 0.0011098779134295228 |
| V3.3.121-GCA-Starter | 300.0 | 300.0 | invalid_current_configuration | False | 0.32666666666666666 | -0.3244469108398076 |

This benchmark is preserved as historical diagnostic evidence and excluded from controlled comparisons.

## Capability Health Summary

Catalogue v1; 1 episodes and 3566 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 0 | 0 | 1111 | 4 | **PASS** | Produced 1111 successful outputs across 0 activations; 4 runtime errors were recorded. Evidence: gca_v4.strategy, model.response, observation.available. |
| CPU exploration and action execution | Yes | 153 | 220 | 220 | 4 | **PASS** | Produced 220 successful outputs across 220 activations; 4 runtime errors were recorded. Evidence: agent.decision, gca_v4.strategy, input.dispatched, model.response. |
| Visual capture and processing | Yes | 1111 | 1111 | 142 | 4 | **PASS** | Produced 142 successful outputs across 1111 activations; 4 runtime errors were recorded. Evidence: gca_v4.strategy, model.response, observation.available. |
| Lifecycle recognition and recovery | Yes | 154 | 157 | 63 | 4 | **PASS** | Produced 63 successful outputs across 157 activations; 4 runtime errors were recorded. Evidence: gca_v4.strategy, gcastarter.script_arbitration, gcastarter.start_restart, model.response. |
| Strategic LLM scheduling and guidance | Yes | 153 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 153 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 1264 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1264 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 153 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 153 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 153 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 153 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 153 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 153 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 224 | 224 | 224 | 0 | **PASS** | Produced 224 successful outputs across 224 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 220 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1111 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1111 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1111 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Verified route-step execution feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1111 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion estimation and confirmed movement-effect learning | No | 1111 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1111 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 153 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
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
| Asynchronous proposals from the configured GCA Starter inference backend | Yes | 0 | 0 | 19 | 0 | **PASS** | Produced 19 successful outputs across 0 activations; 0 runtime errors were recorded. Evidence: model.response. |
| Fresh grounded GCA Starter model proposals selected over the CPU explorer | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Confirmed screenshot and action history sent to the GCA Starter model backend | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Strategic recommendations integrated into CPU explorer arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Structured visual identity, controls and persistent behaviour guidance | Yes | 22 | 22 | 19 | 2 | **PASS** | Produced 19 successful outputs across 22 activations; 2 runtime errors were recorded. Evidence: gca_v4.strategy, model.request.created. |
| CPU localization of the player and matching behaviour targets | Yes | 52 | 52 | 50 | 0 | **PASS** | Produced 50 successful outputs across 52 activations; 0 runtime errors were recorded. Evidence: gca_v4.behaviour. |
| UCB selection influenced by current visual guidance, with verified execution feedback | Yes | 50 | 39 | 2 | 0 | **PASS** | Produced 2 successful outputs across 39 activations; 0 runtime errors were recorded. Evidence: gca_v4.behaviour. |
| LLM selected targets with CPU localized one-step movement | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Strategic recovery actions grounded and executed by StartRestart | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Training-only consolidation of transferable strategic advice | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Opt-in score-driven GCA Starter strategy selection | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous visible-score extraction and strategy reward feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Optional correlated GCA Starter debug evidence capture | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous PP-OCRv5 extraction using CUDA when available, with CPU fallback | Yes | 153 | 153 | 126 | 0 | **PASS** | Produced 126 successful outputs across 153 activations; 0 runtime errors were recorded. Evidence: gcastarter.ppocrv5. |
| Source-correlated V6 strategic LLM score, resource and visible failure measurements | Yes | 19 | 19 | 19 | 0 | **PASS** | Produced 19 successful outputs across 19 activations; 0 runtime errors were recorded. Evidence: gcastarter.strategic_measurement. |
| Source-correlated changes in valid strategic resource indicator values with overlapping executed scripts | Yes | 19 | 19 | 16 | 0 | **PASS** | Produced 16 successful outputs across 19 activations; 0 runtime errors were recorded. Evidence: gcastarter.objective_indicator_change, gcastarter.strategic_measurement. |
| Normalized objective-indicator rewards credited to verified GCA Starter scripts | Yes | 96 | 96 | 2 | 0 | **PASS** | Produced 2 successful outputs across 96 activations; 0 runtime errors were recorded. Evidence: gcastarter.cpu_reward_update, gcastarter.objective_reward_calculated. |
| Visible gameplay failure messages correlated with completed executions and applied to CPU action learning | Yes | 1 | 1 | 0 | 0 | **FAIL** | Activated 1 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: gcastarter.strategic_measurement. |
| Debug-only strategic assessment of executed script outcomes against physical and visual evidence | No | 151 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gcastarter.gameplay_execution_evidence. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 0 | 0 | 1111 | 4 | **PASS** | Produced 1111 successful outputs across 0 activations; 4 runtime errors were recorded. Evidence: gca_v4.strategy, model.response, observation.available. |
| CPU exploration and action execution | Yes | 153 | 220 | 220 | 4 | **PASS** | Produced 220 successful outputs across 220 activations; 4 runtime errors were recorded. Evidence: agent.decision, gca_v4.strategy, input.dispatched, model.response. |
| Visual capture and processing | Yes | 1111 | 1111 | 142 | 4 | **PASS** | Produced 142 successful outputs across 1111 activations; 4 runtime errors were recorded. Evidence: gca_v4.strategy, model.response, observation.available. |
| Lifecycle recognition and recovery | Yes | 154 | 157 | 63 | 4 | **PASS** | Produced 63 successful outputs across 157 activations; 4 runtime errors were recorded. Evidence: gca_v4.strategy, gcastarter.script_arbitration, gcastarter.start_restart, model.response. |
| Strategic LLM scheduling and guidance | Yes | 153 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 153 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 1264 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1264 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 153 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 153 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 153 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 153 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 153 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 153 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 224 | 224 | 224 | 0 | **PASS** | Produced 224 successful outputs across 224 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 220 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1111 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1111 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1111 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Verified route-step execution feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1111 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion estimation and confirmed movement-effect learning | No | 1111 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1111 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 153 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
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
| Asynchronous proposals from the configured GCA Starter inference backend | Yes | 0 | 0 | 19 | 0 | **PASS** | Produced 19 successful outputs across 0 activations; 0 runtime errors were recorded. Evidence: model.response. |
| Fresh grounded GCA Starter model proposals selected over the CPU explorer | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Confirmed screenshot and action history sent to the GCA Starter model backend | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Strategic recommendations integrated into CPU explorer arbitration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Structured visual identity, controls and persistent behaviour guidance | Yes | 22 | 22 | 19 | 2 | **PASS** | Produced 19 successful outputs across 22 activations; 2 runtime errors were recorded. Evidence: gca_v4.strategy, model.request.created. |
| CPU localization of the player and matching behaviour targets | Yes | 52 | 52 | 50 | 0 | **PASS** | Produced 50 successful outputs across 52 activations; 0 runtime errors were recorded. Evidence: gca_v4.behaviour. |
| UCB selection influenced by current visual guidance, with verified execution feedback | Yes | 50 | 39 | 2 | 0 | **PASS** | Produced 2 successful outputs across 39 activations; 0 runtime errors were recorded. Evidence: gca_v4.behaviour. |
| LLM selected targets with CPU localized one-step movement | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Strategic recovery actions grounded and executed by StartRestart | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Training-only consolidation of transferable strategic advice | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Opt-in score-driven GCA Starter strategy selection | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous visible-score extraction and strategy reward feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Optional correlated GCA Starter debug evidence capture | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous PP-OCRv5 extraction using CUDA when available, with CPU fallback | Yes | 153 | 153 | 126 | 0 | **PASS** | Produced 126 successful outputs across 153 activations; 0 runtime errors were recorded. Evidence: gcastarter.ppocrv5. |
| Source-correlated V6 strategic LLM score, resource and visible failure measurements | Yes | 19 | 19 | 19 | 0 | **PASS** | Produced 19 successful outputs across 19 activations; 0 runtime errors were recorded. Evidence: gcastarter.strategic_measurement. |
| Source-correlated changes in valid strategic resource indicator values with overlapping executed scripts | Yes | 19 | 19 | 16 | 0 | **PASS** | Produced 16 successful outputs across 19 activations; 0 runtime errors were recorded. Evidence: gcastarter.objective_indicator_change, gcastarter.strategic_measurement. |
| Normalized objective-indicator rewards credited to verified GCA Starter scripts | Yes | 96 | 96 | 2 | 0 | **PASS** | Produced 2 successful outputs across 96 activations; 0 runtime errors were recorded. Evidence: gcastarter.cpu_reward_update, gcastarter.objective_reward_calculated. |
| Visible gameplay failure messages correlated with completed executions and applied to CPU action learning | Yes | 1 | 1 | 0 | 0 | **FAIL** | Activated 1 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: gcastarter.strategic_measurement. |
| Debug-only strategic assessment of executed script outcomes against physical and visual evidence | No | 151 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gcastarter.gameplay_execution_evidence. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
