# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E11` / `V889E11-20261205T000517Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | partial | 30.0 | 0.005208333333333333 | 34.608 | 2 | 1 | 0 |
| blarglike | partial | 2.0 | 0.0011098779134295228 | 60.406 | 3 | 1 | 0 |
| cavebots | partial | 53.0 | 0.08833333333333333 | 129.405 | 10 | 1 | 0 |
| off_line | partial | 25.0 | 0.03201024327784891 | 49.603 | 4 | 1 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.031665446964486275 | 0.031665446964486275 | 0.031665446964486275 | 0.031665446964486275 | None |
| asteroid_capitalist | raw_score | 1 | 30.0 | 30.0 | 30.0 | 30.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.005208333333333333 | 0.005208333333333333 | 0.005208333333333333 | 0.005208333333333333 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 53.0 | 53.0 | 53.0 | 53.0 | None |
| cavebots | normalized_score | 1 | 0.08833333333333333 | 0.08833333333333333 | 0.08833333333333333 | 0.08833333333333333 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 34.4008}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `210`
- held_input_control_s: `3.0081969999999982`
- dispatch_rate_hz: `6.104509197460525`
- dispatched_actions: `86`
- completed_actions: `73`
- cancelled_actions: `97`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 0.8003, "uncertain": 59.399100000000004}`
- lifecycle_state_percent: `{"title": 1.33, "uncertain": 98.67}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0.8003`
- longest_lifecycle_without_input_s: `0.40149999999999997`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `251`
- held_input_control_s: `7.047788999999991`
- dispatch_rate_hz: `4.169476772193742`
- dispatched_actions: `125`
- completed_actions: `124`
- cancelled_actions: `174`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 129.19969999999998}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `614`
- held_input_control_s: `58.61764100000005`
- dispatch_rate_hz: `4.752333016253134`
- dispatched_actions: `263`
- completed_actions: `187`
- cancelled_actions: `311`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 45.2003, "title": 4.200399999999999}`
- lifecycle_state_percent: `{"recovery_exhausted": 91.5, "title": 8.5}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.200399999999999`
- longest_lifecycle_without_input_s: `1.1998`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `225`
- held_input_control_s: `56.706819000000024`
- dispatch_rate_hz: `4.554591331701777`
- dispatched_actions: `49`
- completed_actions: `49`
- cancelled_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.031665446964486275**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 610, "mean": 0.013147, "p95": 0.028524}, "decision_latency_s": {"count": 1366, "mean": 0.008014, "p95": 0.017467}, "observation_to_action_latency_s": {"count": 433, "mean": 0.262263, "p95": 0.308566}, "screenshot_capture_latency_s": {"count": 1370, "mean": 0.055841, "p95": 0.102312}}` |
| effective_actions | `433` |
| effective_actions_per_s | `1.580165` |
| model_calls | `19` |
| tokens | `{"completion_tokens": 10804, "prompt_tokens": 265673, "total_tokens": 276477}` |
| execution_errors | `4` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `274.022` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 1, "objective_understanding": 1}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 4, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 4}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 4}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 4}}` |
| off_line strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 2, "objective_understanding": 1}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 2}, "objective_understanding": {"completed": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889E11-20261205T000517Z_r01/asteroid_capitalist | 9.99884 | 10.067459 | `{"rgb_color_analysis": 10.067574}` | 0.056645 | 0 | `{"rgb_color_analysis": 0}` |
| V889E11-20261205T000517Z_r01/blarglike | 11.269866 | 11.115984 | `{"rgb_color_analysis": 11.128626}` | 0.057168 | 0 | `{"rgb_color_analysis": 0}` |
| V889E11-20261205T000517Z_r01/cavebots | 11.86804 | 12.212525 | `{"rgb_color_analysis": 12.230263}` | 0.052272 | 0 | `{"rgb_color_analysis": 0}` |
| V889E11-20261205T000517Z_r01/off_line | 20.015416 | 20.005069 | `{"rgb_color_analysis": 19.176885}` | 0.033211 | 0 | `{"rgb_color_analysis": 37}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889E11-20261205T000517Z_r01/asteroid_capitalist | 0.057790608818836915 | 0.057790608818836915 | 0.0 | 0.0 |
| V889E11-20261205T000517Z_r01/blarglike | 0.049663879487360306 | 0.049663879487360306 | 0.0 | 0.0 |
| V889E11-20261205T000517Z_r01/cavebots | 0.07727706022688872 | 0.07727706022688872 | 0.0 | 0.0 |
| V889E11-20261205T000517Z_r01/off_line | 0.0806406851291206 | 0.0806406851291206 | 0.0 | 0.0 |

## Tactical VLM

Server `disabled`; warm-up `disabled`; model `Qwen/Qwen3.5-0.8B`; startup error `none`.
Requests `0`; valid / invalid / expired / abstained `0` / `0` / `0` / `0`; errors `0`.
Latency mean / p95 / p99 `None` / `None` / `None` seconds; recommendation age mean / p95 `None` / `None` seconds.
CPU agreement `0`; accepted / selected / dispatched `0` / `0` / `0`; text / image / output tokens `0` / `None` / `0`.
Proposal kinds `{}`; CPU decisions changed by tactical input `0` / `0` (authoritative trace when available); attributed outcomes `{}`.
Abstention reasons `{}`; visual views `{}`; validated visual findings `0`.
Processing latency (mean / p95 / p99 seconds): arbitration_to_dispatch_s None / None / None; capture_to_arbitration_s None / None / None; capture_to_completion_s None / None / None; inference_s None / None / None; preprocessing_s None / None / None; queue_wait_s None / None / None
GPU telemetry available: `False`.

## Artifact and instrumentation footprint

- Total: `69.445 MiB` (72818287 bytes)
- Bytes by category: `{"other": 2349, "recording": 0, "run_metadata": 3283575, "screenshots": 49822483, "trace": 19709880}`
- Instrumentation total / mean per decision: `0.449317 s` / `0.328929 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E10 | 300.0 | 300.0 | incomplete_reference | False | 0.0272872681694941 | 0.004378178794992176 |
| V8.1b | 300.0 | 300.0 | incomplete_current_run | False | 0.168956 | -0.1372905530355137 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
