# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V4.0.1-GCA-Starter` / `v401-blarglike-native-tesseract`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `gcastarter` / `strategic`
- Artifact profile: `diagnostic`
- Model: `qwen4-35b-a3b-compact` / `off`; backend `OpenAI-compatible vLLM GameScaling API`
- Source revision: `899ff2f8352d22a9b5995446eb4bbc473ace5a7f`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 1 | 0.0 | 300.0 | 30 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"unknown": 299.59999999999997}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.59999999999997`
- longest_lifecycle_without_input_s: `0.2`
- cpu_suppressed_by_lifecycle: `1499`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `24`
- score_resets: `[{"from": 1.0, "time_s": 14.2, "to": 0.0}, {"from": 1.0, "time_s": 26.2, "to": 0.0}, {"from": 1.0, "time_s": 38.2, "to": 0.0}, {"from": 1.0, "time_s": 50.2, "to": 0.0}, {"from": 1.0, "time_s": 62.2, "to": 0.0}, {"from": 1.0, "time_s": 74.2, "to": 0.0}, {"from": 1.0, "time_s": 86.2, "to": 0.0}, {"from": 1.0, "time_s": 98.2, "to": 0.0}, {"from": 1.0, "time_s": 110.2, "to": 0.0}, {"from": 1.0, "time_s": 122.2, "to": 0.0}, {"from": 1.0, "time_s": 134.2, "to": 0.0}, {"from": 1.0, "time_s": 146.2, "to": 0.0}, {"from": 1.0, "time_s": 158.2, "to": 0.0}, {"from": 1.0, "time_s": 170.2, "to": 0.0}, {"from": 1.0, "time_s": 182.2, "to": 0.0}, {"from": 1.0, "time_s": 194.2, "to": 0.0}, {"from": 1.0, "time_s": 206.2, "to": 0.0}, {"from": 1.0, "time_s": 218.2, "to": 0.0}, {"from": 1.0, "time_s": 230.2, "to": 0.0}, {"from": 1.0, "time_s": 242.2, "to": 0.0}, {"from": 1.0, "time_s": 254.2, "to": 0.0}, {"from": 1.0, "time_s": 266.2, "to": 0.0}, {"from": 1.0, "time_s": 277.2, "to": 0.0}, {"from": 1.0, "time_s": 290.2, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `2096`
- held_input_control_s: `1793.4`
- dispatch_rate_hz: `6.995994659546062`
- dispatched_actions: `1498`
- completed_actions: `0`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 1499, "mean": 0.145221, "p95": 0.1618}, "adapter_observation_materialization_latency_s": {"count": 1499, "mean": 0.014126, "p95": 0.017643}, "browser_capture_latency_s": {"count": 0, "mean": null, "p95": null}, "browser_frame_age_s": {"count": 1499, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 1499, "mean": 0.04162, "p95": 0.0474}, "lumine_image_preparation_latency_s": {"count": 0, "mean": null, "p95": null}, "observation_to_action_latency_s": {"count": 1499, "mean": 0.112467, "p95": 0.1257}, "official_observation_delivery_latency_s": {"count": 1499, "mean": 0.070848, "p95": 0.0818}, "screenshot_capture_latency_s": {"count": 1499, "mean": 0.070848, "p95": 0.0818}, "screenshot_persistence_latency_s": {"count": 0, "mean": null, "p95": null}}` |
| effective_actions | `0` |
| effective_actions_per_s | `0.0` |
| model_calls | `30` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `300.0` |
| blarglike strategic request types | `{"strategic_v8": 30}` |
| blarglike strategic request outcomes | `{"strategic_v8": {"failed": 30}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V4.0.0-GCA-Starter | 300.0 | 300.0 | controlled_comparison | True | 0.0022197558268590455 | -0.0022197558268590455 |
| V3.3.121-GCA-Starter | 300.0 | 300.0 | historical_context | False | 0.32666666666666666 | -0.32666666666666666 |

## Capability Health Summary

Catalogue v1; 1 episodes and 14739 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 163 | **PASS** | Produced 1499 successful outputs across 1 activations; 163 runtime errors were recorded. Evidence: episode.started, gca_v4.strategy, gcav4.lifecycle_ocr, model.response, observation.available. |
| CPU exploration and action execution | Yes | 1499 | 2096 | 2096 | 163 | **PASS** | Produced 2096 successful outputs across 2096 activations; 163 runtime errors were recorded. Evidence: agent.decision, gca_v4.strategy, gcav4.lifecycle_ocr, input.dispatched, model.response. |
| Visual capture and processing | Yes | 1499 | 1499 | 1499 | 163 | **PASS** | Produced 1499 successful outputs across 1499 activations; 163 runtime errors were recorded. Evidence: gca_v4.strategy, gcav4.lifecycle_ocr, model.response, observation.available. |
| Lifecycle recognition and recovery | Yes | 0 | 0 | 0 | 163 | **FAIL** | Activated 0 times but produced no successful outputs; 163 runtime errors were recorded. Evidence: gca_v4.strategy, gcav4.lifecycle_ocr, model.response. |
| Strategic LLM scheduling and guidance | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2998 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2998 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 2096 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Verified route-step execution feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion estimation and confirmed movement-effect learning | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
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
| Structured visual identity, controls and persistent behaviour guidance | Yes | 30 | 30 | 0 | 30 | **FAIL** | Activated 30 times but produced no successful outputs; 30 runtime errors were recorded. Evidence: gca_v4.strategy, model.request.created. |
| CPU localization of the player and matching behaviour targets | Yes | 1499 | 1499 | 0 | 0 | **FAIL** | Activated 1499 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: gca_v4.behaviour. |
| UCB selection influenced by current visual guidance, with verified execution feedback | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Asynchronous Tesseract recognition of current start and restart screens | No | 154 | 154 | 0 | 103 | **DISABLED** | Configuration disables this capability. Evidence: gcav4.lifecycle_ocr. |
| LLM selected targets with CPU localized one-step movement | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Strategic recovery actions grounded and executed by StartRestart | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Training-only consolidation of transferable strategic advice | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Opt-in score-driven GCA Starter strategy selection | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous visible-score extraction and strategy reward feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Optional correlated GCA Starter debug evidence capture | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous PP-OCRv5 extraction using CUDA when available, with CPU fallback | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Source-correlated V6 strategic LLM score, resource and visible failure measurements | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Source-correlated changes in valid strategic resource indicator values with overlapping executed scripts | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Normalized objective-indicator rewards credited to verified GCA Starter scripts | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Visible gameplay failure messages correlated with completed executions and applied to CPU action learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Debug-only strategic assessment of executed script outcomes against physical and visual evidence | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1499 | 163 | **PASS** | Produced 1499 successful outputs across 1 activations; 163 runtime errors were recorded. Evidence: episode.started, gca_v4.strategy, gcav4.lifecycle_ocr, model.response, observation.available. |
| CPU exploration and action execution | Yes | 1499 | 2096 | 2096 | 163 | **PASS** | Produced 2096 successful outputs across 2096 activations; 163 runtime errors were recorded. Evidence: agent.decision, gca_v4.strategy, gcav4.lifecycle_ocr, input.dispatched, model.response. |
| Visual capture and processing | Yes | 1499 | 1499 | 1499 | 163 | **PASS** | Produced 1499 successful outputs across 1499 activations; 163 runtime errors were recorded. Evidence: gca_v4.strategy, gcav4.lifecycle_ocr, model.response, observation.available. |
| Lifecycle recognition and recovery | Yes | 0 | 0 | 0 | 163 | **FAIL** | Activated 0 times but produced no successful outputs; 163 runtime errors were recorded. Evidence: gca_v4.strategy, gcav4.lifecycle_ocr, model.response. |
| Strategic LLM scheduling and guidance | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 2998 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 2998 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 1499 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1499 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 301 | 301 | 301 | 0 | **PASS** | Produced 301 successful outputs across 301 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 2096 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Verified route-step execution feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion estimation and confirmed movement-effect learning | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1499 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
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
| Structured visual identity, controls and persistent behaviour guidance | Yes | 30 | 30 | 0 | 30 | **FAIL** | Activated 30 times but produced no successful outputs; 30 runtime errors were recorded. Evidence: gca_v4.strategy, model.request.created. |
| CPU localization of the player and matching behaviour targets | Yes | 1499 | 1499 | 0 | 0 | **FAIL** | Activated 1499 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: gca_v4.behaviour. |
| UCB selection influenced by current visual guidance, with verified execution feedback | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Asynchronous Tesseract recognition of current start and restart screens | No | 154 | 154 | 0 | 103 | **DISABLED** | Configuration disables this capability. Evidence: gcav4.lifecycle_ocr. |
| LLM selected targets with CPU localized one-step movement | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Strategic recovery actions grounded and executed by StartRestart | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Training-only consolidation of transferable strategic advice | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Opt-in score-driven GCA Starter strategy selection | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous visible-score extraction and strategy reward feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Optional correlated GCA Starter debug evidence capture | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous PP-OCRv5 extraction using CUDA when available, with CPU fallback | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Source-correlated V6 strategic LLM score, resource and visible failure measurements | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Source-correlated changes in valid strategic resource indicator values with overlapping executed scripts | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Normalized objective-indicator rewards credited to verified GCA Starter scripts | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Visible gameplay failure messages correlated with completed executions and applied to CPU action learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Debug-only strategic assessment of executed script outcomes against physical and visual evidence | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
