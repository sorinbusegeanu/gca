# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9` / `F08-20261205-dynamic-candidates`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['cavebots']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `241497c8804c39e1ec050f65d0ebb6614dee9089`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| cavebots | complete | 58.0 | 0.09666666666666666 | 60.0 | 6 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.09666666666666666 | 0.09666666666666666 | 0.09666666666666666 | 0.09666666666666666 | None |
| cavebots | raw_score | 1 | 58.0 | 58.0 | 58.0 | 58.0 | None |
| cavebots | normalized_score | 1 | 0.09666666666666666 | 0.09666666666666666 | 0.09666666666666666 | 0.09666666666666666 | None |

## Visual lifecycle and action execution

### cavebots
- lifecycle_state_seconds: `{"active": 57.601000000000006, "title": 1.3995, "uncertain": 0.6004000000000002}`
- lifecycle_state_percent: `{"active": 96.64, "title": 2.35, "uncertain": 1.01}`
- lifecycle_transitions: `4`
- active_gameplay_s: `57.601000000000006`
- lifecycle_owned_s: `1.3995`
- longest_lifecycle_without_input_s: `0.7984`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [0.49070976313669235], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `2.2004`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `1.0069269630735576`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `237`
- held_input_control_s: `39.55965200000003`
- dispatch_rate_hz: `3.9764500200500326`
- dispatched_actions: `82`
- completed_actions: `83`
- cancelled_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.09666666666666666**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 84, "mean": 0.015273, "p95": 0.021012}, "decision_latency_s": {"count": 299, "mean": 0.008587, "p95": 0.01364}, "observation_to_action_latency_s": {"count": 83, "mean": 0.247155, "p95": 0.289572}, "screenshot_capture_latency_s": {"count": 299, "mean": 0.039922, "p95": 0.080055}}` |
| effective_actions | `83` |
| effective_actions_per_s | `1.383333` |
| model_calls | `6` |
| tokens | `{"completion_tokens": 1987, "prompt_tokens": 69033, "total_tokens": 71020}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |
| cavebots strategic request types | `{"entity_discovery": 3, "lifecycle_recovery": 1, "minimal_coaching": 1}` |
| cavebots strategic request outcomes | `{"entity_discovery": {"completed": 3}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| F08-20261205-dynamic-candidates_r01/cavebots | 19.945823 | 19.94762 | `{"rgb_color_analysis": 17.79169}` | 0.039746 | 0 | `{"rgb_color_analysis": 126}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| F08-20261205-dynamic-candidates_r01/cavebots | 0.1 | 0.1 | 0.0 | 0.0 |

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

- Total: `24.634 MiB` (25830350 bytes)
- Bytes by category: `{"other": 585, "recording": 0, "run_metadata": 1032028, "screenshots": 9523130, "trace": 15274607}`
- Instrumentation total / mean per decision: `0.356799 s` / `1.193309 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9 | 60.0 | 60.0 | controlled_comparison | True | 0.09666666666666666 | 0.0 |
| experiments | 60.0 | 60.0 | historical_context | False | 0.1 | -0.003333333333333341 |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
