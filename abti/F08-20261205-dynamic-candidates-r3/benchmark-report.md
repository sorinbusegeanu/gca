# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9` / `F08-20261205-dynamic-candidates-r3`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['cavebots']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `241497c8804c39e1ec050f65d0ebb6614dee9089`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| cavebots | complete | 57.0 | 0.095 | 60.0 | 6 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.095 | 0.095 | 0.095 | 0.095 | None |
| cavebots | raw_score | 1 | 57.0 | 57.0 | 57.0 | 57.0 | None |
| cavebots | normalized_score | 1 | 0.095 | 0.095 | 0.095 | 0.095 | None |

## Visual lifecycle and action execution

### cavebots
- lifecycle_state_seconds: `{"active": 55.8002, "title": 1.3997000000000002, "uncertain": 2.4002}`
- lifecycle_state_percent: `{"active": 93.62, "title": 2.35, "uncertain": 4.03}`
- lifecycle_transitions: `4`
- active_gameplay_s: `55.8002`
- lifecycle_owned_s: `1.3997000000000002`
- longest_lifecycle_without_input_s: `0.7997000000000001`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [1.1261383285163902], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `4.0007`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `1.0215017150476164`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `259`
- held_input_control_s: `18.469981`
- dispatch_rate_hz: `4.345630292566623`
- dispatched_actions: `93`
- completed_actions: `93`
- cancelled_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.095**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 93, "mean": 0.022572, "p95": 0.036331}, "decision_latency_s": {"count": 295, "mean": 0.012045, "p95": 0.019884}, "observation_to_action_latency_s": {"count": 93, "mean": 0.247426, "p95": 0.282841}, "screenshot_capture_latency_s": {"count": 295, "mean": 0.040104, "p95": 0.085397}}` |
| effective_actions | `93` |
| effective_actions_per_s | `1.55` |
| model_calls | `6` |
| tokens | `{"completion_tokens": 2236, "prompt_tokens": 68521, "total_tokens": 70757}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |
| cavebots strategic request types | `{"entity_discovery": 4, "lifecycle_recovery": 1}` |
| cavebots strategic request outcomes | `{"entity_discovery": {"completed": 4}, "lifecycle_recovery": {"completed": 1}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| F08-20261205-dynamic-candidates-r3_r01/cavebots | 18.995454 | 18.792447 | `{"rgb_color_analysis": 16.36494}` | 0.039951 | 0 | `{"rgb_color_analysis": 145}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| F08-20261205-dynamic-candidates-r3_r01/cavebots | 0.1 | 0.1 | 0.0 | 0.0 |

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

- Total: `51.283 MiB` (53774231 bytes)
- Bytes by category: `{"other": 587, "recording": 0, "run_metadata": 1056483, "screenshots": 9549542, "trace": 43167619}`
- Instrumentation total / mean per decision: `0.640014 s` / `2.16954 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9 | 60.0 | 60.0 | controlled_comparison | True | 0.095 | 0.0 |
| experiments | 60.0 | 60.0 | historical_context | False | 0.1 | -0.0050000000000000044 |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
