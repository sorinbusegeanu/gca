# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.3` / `20261203_1324`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `e23a62bdbdef55d5007c94a5db24cf8082dc5196`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 210.0 | 0.036458333333333336 | 300.0 | 28 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 29 | 0 | 0 |
| cavebots | complete | 272.0 | 0.4533333333333333 | 300.0 | 27 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 21 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.13045 | 0.13045 | 0.13045 | 0.13045 | None |
| asteroid_capitalist | raw_score | 1 | 210.0 | 210.0 | 210.0 | 210.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.036458 | 0.036458 | 0.036458 | 0.036458 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 272.0 | 272.0 | 272.0 | 272.0 | None |
| cavebots | normalized_score | 1 | 0.453333 | 0.453333 | 0.453333 | 0.453333 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201 | 0.03201 | 0.03201 | 0.03201 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"active": 51.61390000000003, "uncertain": 248.02249999999998}`
- lifecycle_state_percent: `{"active": 17.23, "uncertain": 82.77}`
- lifecycle_transitions: `2`
- active_gameplay_s: `51.61390000000003`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 2}`
- recognized_signatures: `2`
- action_rejections: `0`
- time_to_first_active_s: `248.2583`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `3`
- score_resets: `[{"from": 70.0, "time_s": 85.995, "to": 0.0}, {"from": 130.0, "time_s": 150.158, "to": 0.0}, {"from": 210.0, "time_s": 238.121, "to": 0.0}]`
- score_gained_per_active_second: `3.293686390681578`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `3422`
- dispatch_rate_hz: `11.420508322753845`
- dispatched_actions: `1338`
- completed_actions: `977`
- request_payload_bytes_median: `10162`
- request_component_bytes_median: `{"command": 1878, "prompt": 8259}`

### blarglike
- lifecycle_state_seconds: `{"title": 0.7854000000000001, "uncertain": 298.99510000000004}`
- lifecycle_state_percent: `{"title": 0.26, "uncertain": 99.74}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0.7854000000000001`
- longest_lifecycle_without_input_s: `0.3808`
- cpu_suppressed_by_lifecycle: `2`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 2}`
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
- physical_inputs: `1544`
- dispatch_rate_hz: `5.150435068324991`
- dispatched_actions: `770`
- completed_actions: `766`
- request_payload_bytes_median: `6732.0`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 4829.0}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.5769}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `36`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 272.0, "time_s": 290.281, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `2294`
- dispatch_rate_hz: `7.657466246563069`
- dispatched_actions: `742`
- completed_actions: `544`
- request_payload_bytes_median: `10910.0`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 9007.0}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.4085, "title": 4.1912}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1912`
- longest_lifecycle_without_input_s: `1.2004000000000001`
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
- physical_inputs: `5778`
- dispatch_rate_hz: `19.285733597196526`
- dispatched_actions: `1209`
- completed_actions: `1209`
- request_payload_bytes_median: `21943`
- request_component_bytes_median: `{"command": 1878, "prompt": 20040}`


Official aggregate: **0.13045**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 4061, "mean": 0.092381, "p95": 0.293363}, "decision_latency_s": {"count": 4561, "mean": 0.046509, "p95": 0.071224}, "observation_to_action_latency_s": {"count": 3495, "mean": 0.440885, "p95": 0.737836}, "screenshot_capture_latency_s": {"count": 4561, "mean": 0.124996, "p95": 0.264381}}` |
| effective_actions | `3496` |
| effective_actions_per_s | `2.913333` |
| model_calls | `105` |
| tokens | `{"completion_tokens": 18616, "prompt_tokens": 1276706, "total_tokens": 1295322}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.2 | controlled_comparison | True | 0.0 | 0.13045 |
| V8.1b | controlled_comparison | True | 0.168956 | -0.038505999999999985 |
