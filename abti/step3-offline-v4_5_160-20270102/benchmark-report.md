# Benchmark Report

## Configuration

- Validity: **invalid**
- Version / run: `V4.5.160-GCA-Starter` / `step3-offline-v4_5_160-20270102`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['off_line']` / `120.0s` / `1` / `67` / `True`
- Execution profile: `gcastarter` / `strategic`
- Artifact profile: `diagnostic`
- Model: `qwen4-35b-a3b-compact` / `None`; backend `OpenAI-compatible vLLM GameScaling API`
- Source revision: `255d4ec42bdd99ed923f1dbb20826b6d8e6779ab`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| off_line | complete | 26 | 0.03329065300896287 | 120.0 | 0 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.03329065300896287 | 0.03329065300896287 | 0.03329065300896287 | 0.03329065300896287 | None |
| off_line | raw_score | 1 | 26.0 | 26.0 | 26.0 | 26.0 | None |
| off_line | normalized_score | 1 | 0.03329065300896287 | 0.03329065300896287 | 0.03329065300896287 | 0.03329065300896287 | None |

## Visual lifecycle and action execution

### off_line
- lifecycle_state_seconds: `{"active": 105.79999999999998, "restart": 13.000000000000009, "start": 0.6, "unknown": 0.2}`
- lifecycle_state_percent: `{"active": 88.46, "restart": 10.87, "start": 0.5, "unknown": 0.17}`
- lifecycle_transitions: `52`
- active_gameplay_s: `105.79999999999998`
- lifecycle_owned_s: `119.6`
- longest_lifecycle_without_input_s: `0.20000000000000284`
- cpu_suppressed_by_lifecycle: `284`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `1.0`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `24`
- score_resets: `[{"from": 15.0, "time_s": 6.2, "to": 3.0}, {"from": 7.0, "time_s": 10.2, "to": 2.0}, {"from": 8.0, "time_s": 14.2, "to": 2.0}, {"from": 8.0, "time_s": 18.2, "to": 2.0}, {"from": 2.0, "time_s": 22.2, "to": 1.0}, {"from": 21.0, "time_s": 28.2, "to": 1.0}, {"from": 25.0, "time_s": 35.2, "to": 2.0}, {"from": 13.0, "time_s": 39.2, "to": 1.0}, {"from": 8.0, "time_s": 43.2, "to": 2.0}, {"from": 8.0, "time_s": 47.2, "to": 1.0}, {"from": 5.0, "time_s": 52.2, "to": 1.0}, {"from": 8.0, "time_s": 56.2, "to": 2.0}, {"from": 8.0, "time_s": 60.2, "to": 2.0}, {"from": 7.0, "time_s": 64.2, "to": 1.0}, {"from": 7.0, "time_s": 69.2, "to": 3.0}, {"from": 10.0, "time_s": 72.2, "to": 1.0}, {"from": 10.0, "time_s": 77.2, "to": 3.0}, {"from": 4.0, "time_s": 80.2, "to": 1.0}, {"from": 4.0, "time_s": 88.2, "to": 1.0}, {"from": 20.0, "time_s": 94.2, "to": 4.0}, {"from": 10.0, "time_s": 98.2, "to": 5.0}, {"from": 19.0, "time_s": 104.2, "to": 1.0}, {"from": 26.0, "time_s": 113.2, "to": 5.0}, {"from": 17.0, "time_s": 118.2, "to": 3.0}]`
- score_gained_per_active_second: `0.24574669187145562`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `412`
- held_input_control_s: `593.0`
- dispatch_rate_hz: `3.444816053511706`
- dispatched_actions: `283`
- completed_actions: `315`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.03329065300896287**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 599, "mean": 0.131439, "p95": 0.1365}, "adapter_observation_materialization_latency_s": {"count": 599, "mean": 0.003649, "p95": 0.004339}, "browser_capture_latency_s": {"count": 0, "mean": null, "p95": null}, "browser_frame_age_s": {"count": 599, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 599, "mean": 0.020005, "p95": 0.0368}, "lumine_image_preparation_latency_s": {"count": 0, "mean": null, "p95": null}, "observation_to_action_latency_s": {"count": 599, "mean": 0.068219, "p95": 0.0881}, "official_observation_delivery_latency_s": {"count": 599, "mean": 0.048215, "p95": 0.0501}, "screenshot_capture_latency_s": {"count": 599, "mean": 0.048215, "p95": 0.0501}, "screenshot_persistence_latency_s": {"count": 0, "mean": null, "p95": null}}` |
| effective_actions | `315` |
| effective_actions_per_s | `2.625` |
| model_calls | `0` |
| tokens | `{"completion_tokens": 0, "prompt_tokens": 0, "total_tokens": 0}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `120.0` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V4.5.159-GCA-Starter | 120.0 | 120.0 | invalid_current_configuration | False | 0.10718749999999999 | -0.07389684699103713 |
| V4.5.155-GCA-Starter | 120.0 | 120.0 | invalid_current_configuration | False | 0.11045138888888889 | -0.07716073587992603 |

This benchmark is preserved as historical diagnostic evidence and excluded from controlled comparisons.

## Capability Health Summary

Catalogue v1; 1 episodes and 10144 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 599 | 0 | **PASS** | Produced 599 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 599 | 412 | 412 | 0 | **PASS** | Produced 412 successful outputs across 412 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 599 | 599 | 307 | 0 | **PASS** | Produced 307 successful outputs across 599 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 82 | 26 | 26 | 0 | **PASS** | Produced 26 successful outputs across 26 activations; 0 runtime errors were recorded. Evidence: gca_v4.lifecycle_recovery, gcav4.lifecycle_ocr. |
| Strategic LLM scheduling and guidance | Yes | 599 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 599 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 1198 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1198 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 599 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 599 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 599 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 599 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 121 | 121 | 121 | 0 | **PASS** | Produced 121 successful outputs across 121 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 412 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Verified route-step execution feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion estimation and confirmed movement-effect learning | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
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
| Structured visual identity, controls and persistent behaviour guidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| CPU localization of the player and matching behaviour targets | Yes | 290 | 290 | 0 | 0 | **FAIL** | Activated 290 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: gca_v4.behaviour. |
| UCB selection influenced by current visual guidance, with verified execution feedback | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Screenshot-bound visual candidate annotation, semantic identification and learned appearance tracking | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Strategic named actions validated and dispatched through native CPU controls | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Asynchronous Tesseract recognition of current start and restart screens | Yes | 239 | 239 | 30 | 0 | **PASS** | Produced 30 successful outputs across 239 activations; 0 runtime errors were recorded. Evidence: gcav4.lifecycle_ocr. |
| V4 reactive, graph-routed, and frontier target navigation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Strategic recovery actions grounded and executed by StartRestart | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Training-only consolidation of transferable strategic advice | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Opt-in score-driven GCA Starter strategy selection | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous visible-score extraction and strategy reward feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Optional correlated GCA Starter debug evidence capture | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous PP-OCRv5 extraction using CUDA when available, with CPU fallback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Source-correlated V6 strategic LLM score, resource and visible failure measurements | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| V4 native execution of a strategic policy stage | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| V4 descriptor processing for active gameplay requirements | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| V4 reuse of verified action rewards across learning contexts | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| V4 graph construction and route output for blocked spatial behaviour | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| V9 discovers and registers objective indicators | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| V9 strategic exchange during prolonged recovery | No | 26 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gca_v4.lifecycle_recovery. |
| V9 prompt compaction retains strategic memory | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| V9 source-bound native execution feedback | No | 290 | 202 | 202 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gca_v4.action_proposed, gcav4.strategic_execution_feedback. |
| V9 requests reassessment of stalled tactics | No | 202 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gcav4.strategic_execution_feedback. |
| V9 retains observed failed tactics | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| V9 delivers structured policy rejections after applying valid updates | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| V9 grounds objective semantics in public gameplay evidence | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| V9 localizes a player with current executable visual evidence | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Source-correlated changes in valid strategic resource indicator values with overlapping executed scripts | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Normalized objective rewards credited to verified GCA Starter executions | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Visible gameplay failure messages correlated with completed executions and applied to CPU action learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Debug-only strategic assessment of executed script outcomes against physical and visual evidence | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 599 | 0 | **PASS** | Produced 599 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 599 | 412 | 412 | 0 | **PASS** | Produced 412 successful outputs across 412 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 599 | 599 | 307 | 0 | **PASS** | Produced 307 successful outputs across 599 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | Yes | 82 | 26 | 26 | 0 | **PASS** | Produced 26 successful outputs across 26 activations; 0 runtime errors were recorded. Evidence: gca_v4.lifecycle_recovery, gcav4.lifecycle_ocr. |
| Strategic LLM scheduling and guidance | Yes | 599 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 599 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 1198 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1198 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 599 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 599 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 599 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 599 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 121 | 121 | 121 | 0 | **PASS** | Produced 121 successful outputs across 121 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 412 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Verified route-step execution feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion estimation and confirmed movement-effect learning | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 599 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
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
| Structured visual identity, controls and persistent behaviour guidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU localization of the player and matching behaviour targets | Yes | 290 | 290 | 0 | 0 | **FAIL** | Activated 290 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: gca_v4.behaviour. |
| UCB selection influenced by current visual guidance, with verified execution feedback | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Screenshot-bound visual candidate annotation, semantic identification and learned appearance tracking | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Strategic named actions validated and dispatched through native CPU controls | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Asynchronous Tesseract recognition of current start and restart screens | Yes | 239 | 239 | 30 | 0 | **PASS** | Produced 30 successful outputs across 239 activations; 0 runtime errors were recorded. Evidence: gcav4.lifecycle_ocr. |
| V4 reactive, graph-routed, and frontier target navigation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Strategic recovery actions grounded and executed by StartRestart | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Training-only consolidation of transferable strategic advice | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Opt-in score-driven GCA Starter strategy selection | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous visible-score extraction and strategy reward feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Optional correlated GCA Starter debug evidence capture | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous PP-OCRv5 extraction using CUDA when available, with CPU fallback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Source-correlated V6 strategic LLM score, resource and visible failure measurements | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| V4 native execution of a strategic policy stage | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| V4 descriptor processing for active gameplay requirements | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| V4 reuse of verified action rewards across learning contexts | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| V4 graph construction and route output for blocked spatial behaviour | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| V9 discovers and registers objective indicators | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| V9 strategic exchange during prolonged recovery | No | 26 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gca_v4.lifecycle_recovery. |
| V9 prompt compaction retains strategic memory | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| V9 source-bound native execution feedback | No | 290 | 202 | 202 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gca_v4.action_proposed, gcav4.strategic_execution_feedback. |
| V9 requests reassessment of stalled tactics | No | 202 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: gcav4.strategic_execution_feedback. |
| V9 retains observed failed tactics | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| V9 delivers structured policy rejections after applying valid updates | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| V9 grounds objective semantics in public gameplay evidence | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| V9 localizes a player with current executable visual evidence | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Source-correlated changes in valid strategic resource indicator values with overlapping executed scripts | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Normalized objective rewards credited to verified GCA Starter executions | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Visible gameplay failure messages correlated with completed executions and applied to CPU action learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Debug-only strategic assessment of executed script outcomes against physical and visual evidence | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
