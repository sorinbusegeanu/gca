# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.6.2` / `20261203_1620`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `120.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `c6c6cf42ac40a21107571d97c36da6f1228628a8`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 90.0 | 0.015625 | 120.0 | 12 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 120.0 | 12 | 0 | 0 |
| cavebots | complete | 107.0 | 0.17833333333333334 | 120.0 | 12 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 120.0 | 9 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.056492 | 0.056492 | 0.056492 | 0.056492 | None |
| asteroid_capitalist | raw_score | 1 | 90.0 | 90.0 | 90.0 | 90.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.015625 | 0.015625 | 0.015625 | 0.015625 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 107.0 | 107.0 | 107.0 | 107.0 | None |
| cavebots | normalized_score | 1 | 0.178333 | 0.178333 | 0.178333 | 0.178333 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201 | 0.03201 | 0.03201 | 0.03201 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 119.6006}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 80.0, "time_s": 88.257, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1442`
- dispatch_rate_hz: `12.056795701693805`
- dispatched_actions: `583`
- completed_actions: `513`
- request_payload_bytes_median: `12215.5`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 10312.5}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3997, "uncertain": 118.2003}`
- lifecycle_state_percent: `{"title": 1.17, "uncertain": 98.83}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3997`
- longest_lifecycle_without_input_s: `0.999`
- cpu_suppressed_by_lifecycle: `7`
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
- physical_inputs: `1187`
- dispatch_rate_hz: `9.9247491638796`
- dispatched_actions: `593`
- completed_actions: `592`
- request_payload_bytes_median: `8859.5`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 6956.5}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 119.40010000000001}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `20`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1381`
- dispatch_rate_hz: `11.566154467207314`
- dispatched_actions: `451`
- completed_actions: `296`
- request_payload_bytes_median: `16683.0`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 14780.0}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 115.4004, "title": 4.2002999999999995}`
- lifecycle_state_percent: `{"recovery_exhausted": 96.49, "title": 3.51}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.2002999999999995`
- longest_lifecycle_without_input_s: `1.2003`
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
- physical_inputs: `2298`
- dispatch_rate_hz: `19.213934366604878`
- dispatched_actions: `481`
- completed_actions: `481`
- request_payload_bytes_median: `8226`
- request_component_bytes_median: `{"command": 1878, "prompt": 6323}`


Official aggregate: **0.056492**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2118, "mean": 0.0157, "p95": 0.032662}, "decision_latency_s": {"count": 2273, "mean": 0.019898, "p95": 0.195973}, "observation_to_action_latency_s": {"count": 1881, "mean": 0.286763, "p95": 0.360965}, "screenshot_capture_latency_s": {"count": 2273, "mean": 0.062281, "p95": 0.125922}}` |
| effective_actions | `1882` |
| effective_actions_per_s | `3.920833` |
| model_calls | `45` |
| tokens | `{"completion_tokens": 10860, "prompt_tokens": 618759, "total_tokens": 629619}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `480.0` |

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| None selected | N/A | N/A | N/A | N/A | N/A | N/A |
