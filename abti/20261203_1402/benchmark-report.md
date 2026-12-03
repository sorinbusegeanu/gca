# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.4` / `20261203_1402`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `aa840e90ca74f582e48637831a29201ff3bef0fb`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 140.0 | 0.024305555555555556 | 300.0 | 24 | 0 | 0 |
| blarglike | complete | 3.0 | 0.0022197558268590455 | 300.0 | 27 | 0 | 0 |
| cavebots | complete | 290.0 | 0.48333333333333334 | 300.0 | 25 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 22 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.135467 | 0.135467 | 0.135467 | 0.135467 | None |
| asteroid_capitalist | raw_score | 1 | 140.0 | 140.0 | 140.0 | 140.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.024306 | 0.024306 | 0.024306 | 0.024306 | None |
| blarglike | raw_score | 1 | 3.0 | 3.0 | 3.0 | 3.0 | None |
| blarglike | normalized_score | 1 | 0.00222 | 0.00222 | 0.00222 | 0.00222 | None |
| cavebots | raw_score | 1 | 290.0 | 290.0 | 290.0 | 290.0 | None |
| cavebots | normalized_score | 1 | 0.483333 | 0.483333 | 0.483333 | 0.483333 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201 | 0.03201 | 0.03201 | 0.03201 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"active": 192.0066, "uncertain": 107.62049999999999}`
- lifecycle_state_percent: `{"active": 64.08, "uncertain": 35.92}`
- lifecycle_transitions: `2`
- active_gameplay_s: `192.0066`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 2}`
- recognized_signatures: `12`
- action_rejections: `0`
- time_to_first_active_s: `107.8607`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `3`
- score_resets: `[{"from": 130.0, "time_s": 72.931, "to": 0.0}, {"from": 110.0, "time_s": 155.964, "to": 0.0}, {"from": 140.0, "time_s": 222.593, "to": 0.0}]`
- score_gained_per_active_second: `0.6249785163635`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `3388`
- dispatch_rate_hz: `11.307388417135833`
- dispatched_actions: `1311`
- completed_actions: `985`
- request_payload_bytes_median: `23484`
- request_component_bytes_median: `{"command": 1878, "prompt": 21581}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.8021999999999998, "uncertain": 297.97689999999994}`
- lifecycle_state_percent: `{"title": 0.6, "uncertain": 99.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.8021999999999998`
- longest_lifecycle_without_input_s: `1.0129`
- cpu_suppressed_by_lifecycle: `6`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}`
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
- physical_inputs: `1522`
- dispatch_rate_hz: `5.077071750498951`
- dispatched_actions: `760`
- completed_actions: `758`
- request_payload_bytes_median: `8879.5`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 6976.5}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.5399}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `544`
- action_rejections: `10`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `2200`
- dispatch_rate_hz: `7.3445974976956325`
- dispatched_actions: `719`
- completed_actions: `485`
- request_payload_bytes_median: `12778`
- request_component_bytes_median: `{"command": 1878, "prompt": 10875}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.4082, "title": 4.1904}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1904`
- longest_lifecycle_without_input_s: `1.2001`
- cpu_suppressed_by_lifecycle: `21`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0, "transitions": 2}`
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
- physical_inputs: `5751`
- dispatch_rate_hz: `19.19568382495779`
- dispatched_actions: `1204`
- completed_actions: `1204`
- request_payload_bytes_median: `23597`
- request_component_bytes_median: `{"command": 1878, "prompt": 21694}`


Official aggregate: **0.135467**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 3995, "mean": 0.093641, "p95": 0.293235}, "decision_latency_s": {"count": 4519, "mean": 0.050058, "p95": 0.0728}, "observation_to_action_latency_s": {"count": 3429, "mean": 0.430927, "p95": 0.741704}, "screenshot_capture_latency_s": {"count": 4519, "mean": 0.115195, "p95": 0.265649}}` |
| effective_actions | `3432` |
| effective_actions_per_s | `2.86` |
| model_calls | `98` |
| tokens | `{"completion_tokens": 18241, "prompt_tokens": 1212452, "total_tokens": 1230693}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.3 | controlled_comparison | True | 0.13045 | 0.005016999999999994 |
| V8.1b | controlled_comparison | True | 0.168956 | -0.03348899999999999 |
