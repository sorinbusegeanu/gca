# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.1f` / `20261202_2001`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1f-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `3023191cbd4bbeb1637799582b2bf2b328707d20`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 240.0 | 0.041666666666666664 | 300.0 | 30 | 0 | 0 |
| blarglike | complete | 3.0 | 0.0022197558268590455 | 300.0 | 30 | 0 | 0 |
| cavebots | complete | 185.0 | 0.30833333333333335 | 300.0 | 30 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 31 | 0 | 0 |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.6457}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.7867999999999995`
- longest_lifecycle_without_input_s: `0.9966000000000008`
- cpu_suppressed_by_lifecycle: `22`
- recovery: `{"confirmed_lifecycle_dispatches": 6, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 3, "restart_attempts": 3, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2537`
- dispatch_rate_hz: `8.466665798975257`
- dispatched_actions: `1134`
- completed_actions: `879`
- request_payload_bytes_median: `16006.0`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 14103.0}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3567, "uncertain": 298.1852}`
- lifecycle_state_percent: `{"title": 0.45, "uncertain": 99.55}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `17.80610000000004`
- longest_lifecycle_without_input_s: `1.0093`
- cpu_suppressed_by_lifecycle: `89`
- recovery: `{"confirmed_lifecycle_dispatches": 56, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 10, "restart_attempts": 10, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2922`
- dispatch_rate_hz: `9.754895725773256`
- dispatched_actions: `1461`
- completed_actions: `1503`
- request_payload_bytes_median: `10129`
- request_component_bytes_median: `{"command": 1878, "prompt": 8226}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 298.57390000000004}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `5.581499999999971`
- longest_lifecycle_without_input_s: `0.9991000000000003`
- cpu_suppressed_by_lifecycle: `21`
- recovery: `{"confirmed_lifecycle_dispatches": 5, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 5, "restart_attempts": 5, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `3398`
- dispatch_rate_hz: `11.380767039583834`
- dispatched_actions: `1253`
- completed_actions: `638`
- request_payload_bytes_median: `12823`
- request_component_bytes_median: `{"command": 1878, "prompt": 10920}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 9.4018, "title": 6.596799999999999, "uncertain": 283.60540000000003}`
- lifecycle_state_percent: `{"recovery_exhausted": 3.14, "title": 2.2, "uncertain": 94.66}`
- lifecycle_transitions: `4`
- active_gameplay_s: `0`
- lifecycle_owned_s: `8.587600000000052`
- longest_lifecycle_without_input_s: `1.0002`
- cpu_suppressed_by_lifecycle: `43`
- recovery: `{"confirmed_lifecycle_dispatches": 7, "failed_lifecycle_dispatches": 1, "ownership_timeouts": 1, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 4, "restart_attempts": 4, "start_attempts": 3, "successful_transitions": 0, "transitions": 4}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2932`
- dispatch_rate_hz: `9.786251184897397`
- dispatched_actions: `914`
- completed_actions: `918`
- request_payload_bytes_median: `7926.5`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 6023.5}`


Official aggregate: **0.096057**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 4705, "mean": 0.006737, "p95": 0.019569}, "decision_latency_s": {"count": 5911, "mean": 0.045964, "p95": 0.066911}, "observation_to_action_latency_s": {"count": 3824, "mean": 0.203684, "p95": 0.215881}, "screenshot_capture_latency_s": {"count": 5911, "mean": 0.069105, "p95": 0.11943}}` |
| effective_actions | `3938` |
| effective_actions_per_s | `3.281667` |
| model_calls | `121` |
| tokens | `{"completion_tokens": 21906, "prompt_tokens": 1543325, "total_tokens": 1565231}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.1e | controlled_comparison | True | 0.093948 | 0.0021089999999999998 |
| V8.1b | controlled_comparison | True | 0.168956 | -0.07289899999999999 |
