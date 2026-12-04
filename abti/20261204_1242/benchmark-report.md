# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.8-B` / `20261204_1242`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `b84b7269f0fe5d61c9add3c19d53b38e2846a343`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 0.0 | 0.0 | 300.0 | 29 | 0 | 0 |
| blarglike | partial | 1.0 | 0.0 | 64.008 | 3 | 1 | 0 |
| cavebots | partial | 0.0 | 0.0 | 94.013 | 8 | 1 | 0 |
| off_line | partial | 25.0 | 0.03201024327784891 | 59.804 | 5 | 1 | 0 |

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
- lifecycle_state_seconds: `{"uncertain": 299.6004}`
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
- physical_inputs: `6`
- dispatch_rate_hz: `0.02002667553180837`
- dispatched_actions: `2`
- completed_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4005999999999998, "uncertain": 62.3997}`
- lifecycle_state_percent: `{"title": 2.2, "uncertain": 97.8}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4005999999999998`
- longest_lifecycle_without_input_s: `0.9991`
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
- physical_inputs: `11`
- dispatch_rate_hz: `0.17241298238409536`
- dispatched_actions: `5`
- completed_actions: `4`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 93.7998}`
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
- lifecycle_state_seconds: `{"recovery_exhausted": 55.3999, "title": 4.1998999999999995}`
- lifecycle_state_percent: `{"recovery_exhausted": 92.95, "title": 7.05}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1998999999999995`
- longest_lifecycle_without_input_s: `1.2005`
- cpu_suppressed_by_lifecycle: `0`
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
- physical_inputs: `7`
- dispatch_rate_hz: `0.11745005855724348`
- dispatched_actions: `4`
- completed_actions: `3`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.008002560819462228**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 12, "mean": 0.012526, "p95": 0.03745}, "decision_latency_s": {"count": 2585, "mean": 0.011286, "p95": 0.017082}, "observation_to_action_latency_s": {"count": 8, "mean": 0.250989, "p95": 0.33688}, "screenshot_capture_latency_s": {"count": 2588, "mean": 0.059265, "p95": 0.112389}}` |
| effective_actions | `8` |
| effective_actions_per_s | `0.015449` |
| model_calls | `45` |
| tokens | `{"completion_tokens": 13649, "prompt_tokens": 762565, "total_tokens": 776214}` |
| execution_errors | `3` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `517.825` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 5, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 21}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 21}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 3, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 3}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 3}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}}` |
| off_line strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 3, "objective_understanding": 1}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 3}, "objective_understanding": {"completed": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| 20261204_1242_r01/asteroid_capitalist | 9.494238 | 9.500792 | `{"rgb_color_analysis": 9.507956}` | 0.061652 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_1242_r01/blarglike | 11.287007 | 11.160132 | `{"rgb_color_analysis": 11.184889}` | 0.054926 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_1242_r01/cavebots | 12.785563 | 13.007273 | `{"rgb_color_analysis": 13.008044}` | 0.047754 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_1242_r01/off_line | 19.994521 | 19.984883 | `{"rgb_color_analysis": 19.157247}` | 0.017436 | 0 | `{"rgb_color_analysis": 46}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| 20261204_1242_r01/asteroid_capitalist | 0.09666666666666666 | 0.09666666666666666 | 4.996666666666667 | 4.996666666666667 |
| 20261204_1242_r01/blarglike | 0.046869024203827686 | 0.046869024203827686 | 4.983739573673677 | 4.983739573673677 |
| 20261204_1242_r01/cavebots | 0.08509420414418065 | 0.08509420414418065 | 4.98864771795259 | 4.98864771795259 |
| 20261204_1242_r01/off_line | 0.08360663683117173 | 0.08360663683117173 | 4.982955555137836 | 4.982955555137836 |

## Tactical VLM

Server `managed_local`; warm-up `complete`; model `Qwen/Qwen3.5-0.8B`; startup error `none`.
Requests `2585`; valid / invalid / expired / abstained `2585` / `3` / `0` / `1790`; errors `0`.
Latency mean / p95 / p99 `0.05973` / `0.071959` / `0.075306` seconds; recommendation age mean / p95 `0.263455` / `0.317442` seconds.
CPU agreement `277`; accepted / selected / dispatched `793` / `421` / `0`; text / image / output tokens `577418` / `256836` / `5965`.
Proposal kinds `{"abstain": 202, "candidate": 54}`; CPU decisions changed by tactical input `0` / `0`; attributed outcomes `{}`.
Abstention reasons `{"no_useful_intervention": 1790}`; visual views `{"overview": 2585}`; validated visual findings `0`.
Processing latency (mean / p95 / p99 seconds): arbitration_to_dispatch_s None / None / None; capture_to_arbitration_s 0.263455 / 0.317442 / 0.331006; capture_to_completion_s 0.130348 / 0.191462 / 0.20519; inference_s 0.046259 / 0.055955 / 0.059352; preprocessing_s 0.013306 / 0.018621 / 0.020141; queue_wait_s 0.002028 / 0.004127 / 0.005888
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `98.919 MiB` (103723912 bytes)
- Bytes by category: `{"other": 2343, "recording": 0, "run_metadata": 8772947, "screenshots": 42813432, "trace": 52135190}`
- Instrumentation total / mean per decision: `1.626825 s` / `0.629333 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.8-A | 300.0 | 300.0 | incomplete_current_run | False | 0.053835894152795556 | -0.04583333333333333 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.

## Post-run runtime finding

B ended early in three games after a tuple-form objective-indicator region caused tactical prompt construction to raise AttributeError. This was a harness bug, not a model/server failure. The fix accepts list/tuple/mapping region representations and is unit-tested after the run; no gameplay rerun was performed.

Follow-up code correction after this run: selected tactical recommendation provenance is now retained by CPU action trial ID so the authoritative executor can reconcile dispatches after a recommendation is consumed. This is covered by deterministic tests; the saved run metrics are unchanged and live validation remains open.
