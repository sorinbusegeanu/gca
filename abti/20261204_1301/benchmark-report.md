# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.8-C` / `20261204_1301`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `b84b7269f0fe5d61c9add3c19d53b38e2846a343`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | partial | 0.0 | 0.0 | 156.811 | 14 | 1 | 0 |
| blarglike | partial | 1.0 | 0.0 | 59.006 | 3 | 1 | 0 |
| cavebots | partial | 0.0 | 0.0 | 88.012 | 8 | 112 | 0 |
| off_line | partial | 25.0 | 0.03201024327784891 | 58.804 | 5 | 1 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.008002560819462228 | 0.008002560819462228 | 0.008002560819462228 | 0.008002560819462228 | None |
| asteroid_capitalist | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 156.5991}`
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
- physical_inputs: `9`
- dispatch_rate_hz: `0.057471594664337156`
- dispatched_actions: `3`
- completed_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4003, "uncertain": 57.400499999999994}`
- lifecycle_state_percent: `{"title": 2.38, "uncertain": 97.62}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4003`
- longest_lifecycle_without_input_s: `1.0001`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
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
- physical_inputs: `9`
- dispatch_rate_hz: `0.1530591420524891`
- dispatched_actions: `4`
- completed_actions: `3`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 87.7987}`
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
- physical_inputs: `N/A`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `N/A`
- completed_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 54.399800000000006, "title": 4.2008}`
- lifecycle_state_percent: `{"recovery_exhausted": 92.83, "title": 7.17}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.2008`
- longest_lifecycle_without_input_s: `1.2007999999999996`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 25.0, "time_s": 36.078, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `9`
- dispatch_rate_hz: `0.15358204523503172`
- dispatched_actions: `4`
- completed_actions: `3`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.008002560819462228**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 12, "mean": 0.012508, "p95": 0.040663}, "decision_latency_s": {"count": 1809, "mean": 0.009784, "p95": 0.015551}, "observation_to_action_latency_s": {"count": 7, "mean": 0.269099, "p95": 0.36156}, "screenshot_capture_latency_s": {"count": 1813, "mean": 0.0605, "p95": 0.115801}}` |
| effective_actions | `7` |
| effective_actions_per_s | `0.019303` |
| model_calls | `30` |
| tokens | `{"completion_tokens": 10327, "prompt_tokens": 471492, "total_tokens": 481819}` |
| execution_errors | `115` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `362.633` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 5, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 7}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 7}}` |
| blarglike strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 3, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 3}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 3}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}}` |
| off_line strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 3, "objective_understanding": 1}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 3}, "objective_understanding": {"completed": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| 20261204_1301_r01/asteroid_capitalist | 9.326484 | 9.325683 | `{"rgb_color_analysis": 9.325767}` | 0.064466 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_1301_r01/blarglike | 10.86793 | 10.684878 | `{"rgb_color_analysis": 10.685268}` | 0.058235 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_1301_r01/cavebots | 12.472069 | 12.739962 | `{"rgb_color_analysis": 12.740171}` | 0.048752 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_1301_r01/off_line | 20.009965 | 19.984846 | `{"rgb_color_analysis": 19.156318}` | 0.032344 | 0 | `{"rgb_color_analysis": 45}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| 20261204_1301_r01/asteroid_capitalist | 0.08927941253882749 | 0.08927941253882749 | 1.358322490769304 | 1.358322490769304 |
| 20261204_1301_r01/blarglike | 0.05084244767092438 | 0.05084244767092438 | 1.8642230812672274 | 1.8642230812672274 |
| 20261204_1301_r01/cavebots | 0.09089703244679341 | 0.09089703244679341 | 1.5225252934837896 | 1.5225252934837896 |
| 20261204_1301_r01/off_line | 0.08502752953763672 | 0.08502752953763672 | 2.720880945204375 | 2.720880945204375 |

## Tactical VLM

Server `managed_local`; warm-up `failed`; model `Qwen/Qwen3.5-0.8B`; startup error `ValueError: tactical structured warmup must safely abstain`.
Requests `617`; valid / invalid / expired / abstained `318` / `467` / `0` / `0`; errors `299`.
Latency mean / p95 / p99 `0.38811` / `0.437139` / `0.450113` seconds; recommendation age mean / p95 `0.636887` / `0.717722` seconds.
CPU agreement `0`; accepted / selected / dispatched `311` / `111` / `1`; text / image / output tokens `76642` / `37536` / `37750`.
Proposal kinds `{"action": 147}`; CPU decisions changed by tactical input `0` / `0`; attributed outcomes `{}`.
Abstention reasons `{}`; visual views `{"overview": 617}`; validated visual findings `284`.
Processing latency (mean / p95 / p99 seconds): arbitration_to_dispatch_s 0.200983 / 0.200983 / 0.200983; capture_to_arbitration_s 0.636887 / 0.717722 / 0.882979; capture_to_completion_s 0.533981 / 0.666283 / 0.703348; inference_s 0.375975 / 0.422461 / 0.426049; preprocessing_s 0.013662 / 0.025729 / 0.028083; queue_wait_s 0.09129 / 0.187567 / 0.193906
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `73.543 MiB` (77115392 bytes)
- Bytes by category: `{"other": 2345, "recording": 0, "run_metadata": 5814367, "screenshots": 42817950, "trace": 28480730}`
- Instrumentation total / mean per decision: `0.787486 s` / `0.435316 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.8-A | 300.0 | 300.0 | incomplete_current_run | False | 0.053835894152795556 | -0.04583333333333333 |
| V8.8.8-B | 300.0 | 300.0 | incomplete_reference | False | 0.008002560819462228 | 0.0 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.

## Post-run runtime finding

C ended early in all four games after a tuple-form objective-indicator region caused tactical prompt construction to raise AttributeError. This was a harness bug, not a model/server failure. The fix accepts list/tuple/mapping region representations and is unit-tested after the run; no gameplay rerun was performed.

Follow-up code correction after this run: selected tactical recommendation provenance is now retained by CPU action trial ID so the authoritative executor can reconcile dispatches after a recommendation is consumed. This is covered by deterministic tests; the saved run metrics are unchanged and live validation remains open.
