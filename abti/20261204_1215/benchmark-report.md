# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.8-A` / `20261204_1215`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `b84b7269f0fe5d61c9add3c19d53b38e2846a343`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 0.0 | 0.0 | 300.0 | 25 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 18 | 0 | 0 |
| cavebots | complete | 110.0 | 0.18333333333333332 | 300.0 | 27 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 30 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.053835894152795556 | 0.053835894152795556 | 0.053835894152795556 | 0.053835894152795556 | None |
| asteroid_capitalist | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 110.0 | 110.0 | 110.0 | 110.0 | None |
| cavebots | normalized_score | 1 | 0.18333333333333332 | 0.18333333333333332 | 0.18333333333333332 | 0.18333333333333332 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.601}`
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
- physical_inputs: `13`
- dispatch_rate_hz: `0.043391043421083374`
- dispatched_actions: `4`
- completed_actions: `3`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3996, "uncertain": 298.2001}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3996`
- longest_lifecycle_without_input_s: `0.9986`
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
- physical_inputs: `6`
- dispatch_rate_hz: `0.020026722323153192`
- dispatched_actions: `3`
- completed_actions: `3`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.5994}`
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
- physical_inputs: `3`
- dispatch_rate_hz: `0.010013371188326813`
- dispatched_actions: `1`
- completed_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.4002, "title": 4.199300000000001}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.199300000000001`
- longest_lifecycle_without_input_s: `1.2005`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 25.0, "time_s": 69.144, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `48`
- dispatch_rate_hz: `0.16021388553719215`
- dispatched_actions: `10`
- completed_actions: `10`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.053835894152795556**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 19, "mean": 0.010496, "p95": 0.03364}, "decision_latency_s": {"count": 5996, "mean": 0.008179, "p95": 0.014436}, "observation_to_action_latency_s": {"count": 16, "mean": 0.263248, "p95": 0.355789}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.056489, "p95": 0.103256}}` |
| effective_actions | `16` |
| effective_actions_per_s | `0.013333` |
| model_calls | `100` |
| tokens | `{"completion_tokens": 35930, "prompt_tokens": 1511524, "total_tokens": 1547454}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 7, "minimal_coaching": 1, "objective_understanding": 2, "strategy_reassessment": 14}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 7}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 2}, "strategy_reassessment": {"completed": 14}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 6, "lifecycle_recovery": 1, "mechanics_discovery": 1, "minimal_coaching": 2, "objective_understanding": 1, "strategy_reassessment": 7}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 6}, "lifecycle_recovery": {"completed": 1}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 2}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 7}}` |
| cavebots strategic request types | `{"indicator_discovery": 6, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 18}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 6}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 18}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 15, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 7}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 15}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 7}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| 20261204_1215_r01/asteroid_capitalist | 9.948987 | 9.946743 | `{"rgb_color_analysis": 9.946869}` | 0.064718 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_1215_r01/blarglike | 11.486729 | 11.482142 | `{"rgb_color_analysis": 11.486831}` | 0.054376 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_1215_r01/cavebots | 12.563482 | 12.644586 | `{"rgb_color_analysis": 12.644896}` | 0.050233 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_1215_r01/off_line | 20.001964 | 19.997523 | `{"rgb_color_analysis": 19.166646}` | 0.036889 | 0 | `{"rgb_color_analysis": 246}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| 20261204_1215_r01/asteroid_capitalist | 0.08333333333333333 | 0.08333333333333333 | 0.0 | 0.0 |
| 20261204_1215_r01/blarglike | 0.06 | 0.06 | 0.0 | 0.0 |
| 20261204_1215_r01/cavebots | 0.09 | 0.09 | 0.0 | 0.0 |
| 20261204_1215_r01/off_line | 0.1 | 0.1 | 0.0 | 0.0 |

## Tactical VLM

Server `disabled`; warm-up `disabled`; model `Qwen/Qwen3.5-0.8B`; startup error `none`.
Requests `0`; valid / invalid / expired / abstained `0` / `0` / `0` / `0`; errors `0`.
Latency mean / p95 / p99 `None` / `None` / `None` seconds; recommendation age mean / p95 `None` / `None` seconds.
CPU agreement `0`; accepted / selected / dispatched `0` / `0` / `0`; text / image / output tokens `0` / `None` / `0`.
Proposal kinds `{}`; CPU decisions changed by tactical input `0` / `0`; attributed outcomes `{}`.
Abstention reasons `{}`; visual views `{}`; validated visual findings `0`.
Processing latency (mean / p95 / p99 seconds): arbitration_to_dispatch_s None / None / None; capture_to_arbitration_s None / None / None; capture_to_completion_s None / None / None; inference_s None / None / None; preprocessing_s None / None / None; queue_wait_s None / None / None
GPU telemetry available: `False`.

## Artifact and instrumentation footprint

- Total: `126.421 MiB` (132561522 bytes)
- Bytes by category: `{"other": 2346, "recording": 0, "run_metadata": 18750817, "screenshots": 42294981, "trace": 71513378}`
- Instrumentation total / mean per decision: `1.82583 s` / `0.304508 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.7 | 300.0 | 300.0 | historical_context | False | 0.089981038376725 | -0.03614514422392944 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.11512010584720445 |

Raw evidence publication: `complete`; 10 files published; no missing artifacts. See `raw-evidence-manifest.json` for checksums, compression and omissions.

## Post-run runtime finding

A completed all games; raw publication backfilled after its ABTI report had already been generated.

Follow-up code correction after this run: selected tactical recommendation provenance is now retained by CPU action trial ID so the authoritative executor can reconcile dispatches after a recommendation is consumed. This is covered by deterministic tests; the saved run metrics are unchanged and live validation remains open.
