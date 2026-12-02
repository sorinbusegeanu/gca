# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.1c` / `20261202_1248`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1c-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `5a3f321ef6b4afa1c4e4a4b1d9186b2d581b7b1b`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 630.0 | 0.109375 | 300.0 | 30 | 0 | 0 |
| blarglike | complete | 4.0 | 0.003329633740288568 | 300.0 | 30 | 0 | 0 |
| cavebots | complete | 147.0 | 0.245 | 300.0 | 27 | 0 | 0 |
| off_line | complete | 33.0 | 0.04225352112676056 | 300.0 | 30 | 0 | 0 |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.6228}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `9.564199999999964`
- longest_lifecycle_without_input_s: `0.9868999999999915`
- cpu_suppressed_by_lifecycle: `42`
- recovery: `{"confirmed_lifecycle_dispatches": 12, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 7, "restart_attempts": 7, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2824`
- dispatch_rate_hz: `9.425183931262909`
- dispatched_actions: `1255`
- completed_actions: `1010`
- request_payload_bytes_median: `9897`
- request_component_bytes_median: `{"command": 1878, "prompt": 7994}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3659000000000001, "uncertain": 298.1903}`
- lifecycle_state_percent: `{"title": 0.46, "uncertain": 99.54}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `3.557200000000009`
- longest_lifecycle_without_input_s: `1.0008`
- cpu_suppressed_by_lifecycle: `18`
- recovery: `{"confirmed_lifecycle_dispatches": 5, "failed_lifecycle_dispatches": 1, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 4, "restart_attempts": 4, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2968`
- dispatch_rate_hz: `9.907990554026256`
- dispatched_actions: `1484`
- completed_actions: `1480`
- request_payload_bytes_median: `6587`
- request_component_bytes_median: `{"command": 1878, "prompt": 4684}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 298.59029999999996}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.9885000000000161`
- longest_lifecycle_without_input_s: `0.9930000000000234`
- cpu_suppressed_by_lifecycle: `8`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 1, "restart_attempts": 1, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `3463`
- dispatch_rate_hz: `11.59783154375745`
- dispatched_actions: `1284`
- completed_actions: `734`
- request_payload_bytes_median: `10418`
- request_component_bytes_median: `{"command": 1878, "prompt": 8515}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 3.4027000000000003, "title": 5.3939, "uncertain": 290.791}`
- lifecycle_state_percent: `{"recovery_exhausted": 1.14, "title": 1.8, "uncertain": 97.06}`
- lifecycle_transitions: `4`
- active_gameplay_s: `0`
- lifecycle_owned_s: `7.190800000000009`
- longest_lifecycle_without_input_s: `0.9998`
- cpu_suppressed_by_lifecycle: `36`
- recovery: `{"confirmed_lifecycle_dispatches": 7, "failed_lifecycle_dispatches": 1, "ownership_timeouts": 1, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 4, "restart_attempts": 3, "start_attempts": 4, "successful_transitions": 0, "transitions": 4}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `3300`
- dispatch_rate_hz: `11.015142148740468`
- dispatched_actions: `1028`
- completed_actions: `1033`
- request_payload_bytes_median: `6693`
- request_component_bytes_median: `{"command": 1878, "prompt": 4790}`


Official aggregate: **0.09999**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5048, "mean": 0.006223, "p95": 0.019861}, "decision_latency_s": {"count": 5938, "mean": 0.045795, "p95": 0.066889}, "observation_to_action_latency_s": {"count": 4247, "mean": 0.202308, "p95": 0.211079}, "screenshot_capture_latency_s": {"count": 5938, "mean": 0.067504, "p95": 0.113437}}` |
| effective_actions | `4257` |
| effective_actions_per_s | `3.5475` |
| model_calls | `117` |
| tokens | `{"completion_tokens": 29897, "prompt_tokens": 1332581, "total_tokens": 1362478}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.1b | controlled_comparison | True | 0.168956 | -0.068966 |
