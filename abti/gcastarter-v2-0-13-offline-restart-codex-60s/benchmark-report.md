# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V2.0.13-GCA-Starter` / `gcastarter-v2-0-13-offline-restart-codex-60s`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['off_line']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `gcastarter` / `strategic`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `None`; backend `codex_app_server`
- Source revision: `12f334a89437dc4d44122d136fa6ed1953f14338`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| off_line | complete | 15 | 0.019206145966709345 | 60.0 | 1 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.019206145966709345 | 0.019206145966709345 | 0.019206145966709345 | 0.019206145966709345 | None |
| off_line | raw_score | 1 | 15.0 | 15.0 | 15.0 | 15.0 | None |
| off_line | normalized_score | 1 | 0.019206145966709345 | 0.019206145966709345 | 0.019206145966709345 | 0.019206145966709345 | None |

## Visual lifecycle and action execution

### off_line
- lifecycle_state_seconds: `{"unknown": 58.4}`
- lifecycle_state_percent: `{"unknown": 100.0}`
- lifecycle_transitions: `0`
- active_gameplay_s: `0`
- lifecycle_owned_s: `58.4`
- longest_lifecycle_without_input_s: `0.20000000000000284`
- cpu_suppressed_by_lifecycle: `137`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `2`
- score_resets: `[{"from": 12.0, "time_s": 10.2, "to": 4.0}, {"from": 8.0, "time_s": 34.2, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1056`
- held_input_control_s: `284.2`
- dispatch_rate_hz: `18.08219178082192`
- dispatched_actions: `20`
- completed_actions: `155`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.019206145966709345**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 299, "mean": 0.140738, "p95": 0.145}, "adapter_observation_materialization_latency_s": {"count": 299, "mean": 0.00339, "p95": 0.003945}, "browser_capture_latency_s": {"count": 0, "mean": null, "p95": null}, "browser_frame_age_s": {"count": 299, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 299, "mean": 0.008364, "p95": 0.0109}, "lumine_image_preparation_latency_s": {"count": 0, "mean": null, "p95": null}, "observation_to_action_latency_s": {"count": 299, "mean": 0.059208, "p95": 0.0608}, "official_observation_delivery_latency_s": {"count": 299, "mean": 0.050844, "p95": 0.052}, "screenshot_capture_latency_s": {"count": 299, "mean": 0.050844, "p95": 0.052}, "screenshot_persistence_latency_s": {"count": 0, "mean": null, "p95": null}}` |
| effective_actions | `136` |
| effective_actions_per_s | `2.266667` |
| model_calls | `1` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |
| off_line strategic request types | `{"strategic_scripts": 1}` |
| off_line strategic request outcomes | `{"strategic_scripts": {"unknown": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V2.0.13-GCA-Starter | 60.0 | 60.0 | controlled_comparison | True | 0.019206145966709345 | 0.0 |
| V2.0.11-GCA-Starter | 60.0 | 60.0 | historical_context | False | 0.058898847631242 | -0.039692701664532655 |

## Capability Health Summary

Catalogue v1; 1 episodes and 3141 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 299 | 0 | **PASS** | Produced 299 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 293 | 1056 | 1056 | 0 | **PASS** | Produced 1056 successful outputs across 1056 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 299 | 299 | 32 | 0 | **PASS** | Produced 32 successful outputs across 299 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | No | 299 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | Yes | 293 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 293 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 592 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 592 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 293 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 293 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 293 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 293 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 293 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 293 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 1056 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 299 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 299 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 299 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Verified route-step execution feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 299 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion estimation and confirmed movement-effect learning | No | 299 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 299 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 293 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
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
| Asynchronous proposals from the configured GCA Starter inference backend | Yes | 1 | 0 | 1 | 0 | **PASS** | Produced 1 successful outputs across 0 activations; 0 runtime errors were recorded. Evidence: model.request.created, model.response. |
| Fresh grounded GCA Starter model proposals selected over the CPU explorer | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Confirmed screenshot and action history sent to the GCA Starter model backend | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Strategic recommendations and generated scripts queued for CPU execution | Yes | 2 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: gcastarter.strategic_scripts, model.request.created. |
| Opt-in score-driven GCA Starter strategy selection | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous visible-score extraction and strategy reward feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Optional correlated GCA Starter debug evidence capture | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 299 | 0 | **PASS** | Produced 299 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 293 | 1056 | 1056 | 0 | **PASS** | Produced 1056 successful outputs across 1056 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 299 | 299 | 32 | 0 | **PASS** | Produced 32 successful outputs across 299 activations; 0 runtime errors were recorded. Evidence: observation.available. |
| Lifecycle recognition and recovery | No | 299 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Strategic LLM scheduling and guidance | Yes | 293 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 293 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Asynchronous visual semantic observation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 592 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 592 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | Yes | 293 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 293 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 293 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 293 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | No | 293 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 293 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 1056 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 299 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 299 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 299 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Evidence-bounded frontier exploration | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Verified route-step execution feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 299 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion estimation and confirmed movement-effect learning | No | 299 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 299 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 293 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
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
| Asynchronous proposals from the configured GCA Starter inference backend | Yes | 1 | 0 | 1 | 0 | **PASS** | Produced 1 successful outputs across 0 activations; 0 runtime errors were recorded. Evidence: model.request.created, model.response. |
| Fresh grounded GCA Starter model proposals selected over the CPU explorer | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Confirmed screenshot and action history sent to the GCA Starter model backend | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Strategic recommendations and generated scripts queued for CPU execution | Yes | 2 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: gcastarter.strategic_scripts, model.request.created. |
| Opt-in score-driven GCA Starter strategy selection | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Asynchronous visible-score extraction and strategy reward feedback | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Optional correlated GCA Starter debug evidence capture | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
