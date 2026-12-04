# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.8-B` / `20261204_1309`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `a59a884505a78e94d021061784bc4862654be6d7`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 0.0 | 0.0 | 300.0 | 27 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 18 | 0 | 0 |
| cavebots | complete | 107.0 | 0.17833333333333334 | 300.0 | 28 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 30 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.05258589415279556 | 0.05258589415279556 | 0.05258589415279556 | 0.05258589415279556 | None |
| asteroid_capitalist | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 107.0 | 107.0 | 107.0 | 107.0 | None |
| cavebots | normalized_score | 1 | 0.17833333333333334 | 0.17833333333333334 | 0.17833333333333334 | 0.17833333333333334 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.6006}`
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
- dispatch_rate_hz: `0.0300399932443393`
- dispatched_actions: `3`
- completed_actions: `2`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3997, "uncertain": 298.2009}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3997`
- longest_lifecycle_without_input_s: `0.9996`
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
- physical_inputs: `24`
- dispatch_rate_hz: `0.08010664865157147`
- dispatched_actions: `12`
- completed_actions: `12`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.60049999999995}`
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
- physical_inputs: `12`
- dispatch_rate_hz: `0.04005333769469678`
- dispatched_actions: `4`
- completed_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.3999, "title": 4.2007}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.2007`
- longest_lifecycle_without_input_s: `1.2002`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 25.0, "time_s": 71.143, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `48`
- dispatch_rate_hz: `0.16021329730314293`
- dispatched_actions: `10`
- completed_actions: `10`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.05258589415279556**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 33, "mean": 0.012016, "p95": 0.027045}, "decision_latency_s": {"count": 5996, "mean": 0.00904, "p95": 0.015577}, "observation_to_action_latency_s": {"count": 24, "mean": 0.257287, "p95": 0.312059}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.052784, "p95": 0.106146}}` |
| effective_actions | `24` |
| effective_actions_per_s | `0.02` |
| model_calls | `103` |
| tokens | `{"completion_tokens": 36691, "prompt_tokens": 1569438, "total_tokens": 1606129}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 5, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 19}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 19}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 1, "mechanics_discovery": 1, "minimal_coaching": 2, "objective_understanding": 1, "strategy_reassessment": 7}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 1}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 2}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 7}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 5, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 21}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 21}}` |
| off_line strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 14, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 8}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 14}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 8}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| 20261204_1309_r01/asteroid_capitalist | 9.796197 | 9.782558 | `{"rgb_color_analysis": 9.782587}` | 0.060314 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_1309_r01/blarglike | 11.047531 | 11.02688 | `{"rgb_color_analysis": 11.028835}` | 0.055816 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_1309_r01/cavebots | 11.91807 | 12.067548 | `{"rgb_color_analysis": 12.068252}` | 0.054254 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_1309_r01/off_line | 19.998946 | 19.998301 | `{"rgb_color_analysis": 19.140824}` | 0.021697 | 0 | `{"rgb_color_analysis": 253}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| 20261204_1309_r01/asteroid_capitalist | 0.09 | 0.09 | 4.996666666666667 | 4.996666666666667 |
| 20261204_1309_r01/blarglike | 0.06 | 0.06 | 4.996666666666667 | 4.996666666666667 |
| 20261204_1309_r01/cavebots | 0.09333333333333334 | 0.09333333333333334 | 4.996666666666667 | 4.996666666666667 |
| 20261204_1309_r01/off_line | 0.1 | 0.1 | 4.996666666666667 | 4.996666666666667 |

## Tactical VLM

Server `preexisting_endpoint`; warm-up `complete`; model `Qwen/Qwen3.5-0.8B`; startup error `none`.
Requests `5996`; valid / invalid / expired / abstained `5996` / `5` / `0` / `3671`; errors `0`.
Latency mean / p95 / p99 `0.055943` / `0.071477` / `0.074681` seconds; recommendation age mean / p95 `0.256174` / `0.310287` seconds.
CPU agreement `1064`; accepted / selected / dispatched `2323` / `1148` / `6`; text / image / output tokens `1307445` / `629580` / `13897`.
Proposal kinds `{"abstain": 189, "candidate": 67}`; CPU decisions changed by tactical input `728` / `2323` (authoritative trace when available); attributed outcomes `{}`.
Abstention reasons `{"no_useful_intervention": 3671}`; visual views `{"overview": 5996}`; validated visual findings `0`.
Processing latency (mean / p95 / p99 seconds): arbitration_to_dispatch_s 0.001756 / 0.002882 / 0.002882; capture_to_arbitration_s 0.256174 / 0.310287 / 0.321357; capture_to_completion_s 0.117816 / 0.181364 / 0.19725; inference_s 0.041745 / 0.054166 / 0.057112; preprocessing_s 0.014046 / 0.019238 / 0.020929; queue_wait_s 0.001606 / 0.002903 / 0.004964
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `178.118 MiB` (186770273 bytes)
- Bytes by category: `{"other": 2348, "recording": 0, "run_metadata": 18808788, "screenshots": 48221116, "trace": 119738021}`
- Instrumentation total / mean per decision: `3.589492 s` / `0.598648 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.8-C | 300.0 | 300.0 | incomplete_reference | False | 0.008002560819462228 | 0.044583333333333336 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.11637010584720443 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
