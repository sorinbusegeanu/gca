# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.1` / `20261203_1738`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `58a3e3dcfa6b7461071b128b5eb8e4bcfcc28ce3`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 250.0 | 0.043402777777777776 | 300.0 | 25 | 0 | 0 |
| blarglike | complete | 2.0 | 0.0011098779134295228 | 300.0 | 29 | 0 | 0 |
| cavebots | complete | 166.0 | 0.27666666666666667 | 300.0 | 28 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 24 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.088297 | 0.088297 | 0.088297 | 0.088297 | None |
| asteroid_capitalist | raw_score | 1 | 250.0 | 250.0 | 250.0 | 250.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.043403 | 0.043403 | 0.043403 | 0.043403 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.00111 | 0.00111 | 0.00111 | 0.00111 | None |
| cavebots | raw_score | 1 | 166.0 | 166.0 | 166.0 | 166.0 | None |
| cavebots | normalized_score | 1 | 0.276667 | 0.276667 | 0.276667 | 0.276667 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201 | 0.03201 | 0.03201 | 0.03201 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"active": 196.79999999999998, "uncertain": 102.80160000000001}`
- lifecycle_state_percent: `{"active": 65.69, "uncertain": 34.31}`
- lifecycle_transitions: `2`
- active_gameplay_s: `196.79999999999998`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `7`
- action_rejections: `0`
- time_to_first_active_s: `103.0026`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `4`
- score_resets: `[{"from": 250.0, "time_s": 85.637, "to": 0.0}, {"from": 240.0, "time_s": 163.139, "to": 0.0}, {"from": 190.0, "time_s": 215.441, "to": 0.0}, {"from": 110.0, "time_s": 282.899, "to": 0.0}]`
- score_gained_per_active_second: `0.0`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `3731`
- dispatch_rate_hz: `12.453204522272246`
- dispatched_actions: `1471`
- completed_actions: `1271`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3984999999999999, "uncertain": 298.2017}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3984999999999999`
- longest_lifecycle_without_input_s: `0.9997`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `507`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `2984`
- dispatch_rate_hz: `9.959939946635549`
- dispatched_actions: `1492`
- completed_actions: `1492`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.60139999999996}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `167`
- action_rejections: `4`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 166.0, "time_s": 224.776, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `4338`
- dispatch_rate_hz: `14.479238080996954`
- dispatched_actions: `1380`
- completed_actions: `864`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.40239999999994, "title": 4.1998}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1998`
- longest_lifecycle_without_input_s: `1.1999`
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
- physical_inputs: `5484`
- dispatch_rate_hz: `18.304271463961218`
- dispatched_actions: `1140`
- completed_actions: `1140`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.088297**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5485, "mean": 0.008257, "p95": 0.017525}, "decision_latency_s": {"count": 5923, "mean": 0.01265, "p95": 0.014188}, "observation_to_action_latency_s": {"count": 4766, "mean": 0.251737, "p95": 0.298462}, "screenshot_capture_latency_s": {"count": 5923, "mean": 0.04988, "p95": 0.097709}}` |
| effective_actions | `4767` |
| effective_actions_per_s | `3.9725` |
| model_calls | `106` |
| tokens | `{"completion_tokens": 28032, "prompt_tokens": 1416652, "total_tokens": 1444684}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation enqueue overhead mean: `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8 | 300.0 | 300.0 | controlled_comparison | True | 0.0 | 0.088297 |
| V8.1b | 300.0 | 300.0 | controlled_comparison | True | 0.168956 | -0.080659 |
