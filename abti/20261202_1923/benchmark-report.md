# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.1e` / `20261202_1923`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Model: `gpt-6-luna` / `low`; backend `codex_cli`
- Source revision: `3023191cbd4bbeb1637799582b2bf2b328707d20`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 340.0 | 0.059027777777777776 | 300.0 | 30 | 0 | 0 |
| blarglike | complete | 6.0 | 0.005549389567147614 | 300.0 | 30 | 0 | 0 |
| cavebots | complete | 156.0 | 0.26 | 300.0 | 30 | 0 | 0 |
| off_line | complete | 40.0 | 0.05121638924455826 | 300.0 | 31 | 0 | 0 |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.6112}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `9.991500000000038`
- longest_lifecycle_without_input_s: `0.9984000000000037`
- cpu_suppressed_by_lifecycle: `49`
- recovery: `{"confirmed_lifecycle_dispatches": 14, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 7, "restart_attempts": 7, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2624`
- dispatch_rate_hz: `8.758017056772244`
- dispatched_actions: `1105`
- completed_actions: `742`
- request_payload_bytes_median: `9442.0`
- request_component_bytes_median: `{"command": 1875.0, "prompt": 7542.0}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3670000000000002, "uncertain": 298.18}`
- lifecycle_state_percent: `{"title": 0.46, "uncertain": 99.54}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `9.327199999999966`
- longest_lifecycle_without_input_s: `1.0028000000000001`
- cpu_suppressed_by_lifecycle: `47`
- recovery: `{"confirmed_lifecycle_dispatches": 27, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 9, "restart_attempts": 9, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2956`
- dispatch_rate_hz: `9.868234367227847`
- dispatched_actions: `1478`
- completed_actions: `1486`
- request_payload_bytes_median: `5999.0`
- request_component_bytes_median: `{"command": 1875.0, "prompt": 4099.0}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 298.6105}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.006199999999993`
- longest_lifecycle_without_input_s: `1.0127000000000095`
- cpu_suppressed_by_lifecycle: `14`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 3, "restart_attempts": 3, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `3641`
- dispatch_rate_hz: `12.19314123247508`
- dispatched_actions: `1285`
- completed_actions: `406`
- request_payload_bytes_median: `10189`
- request_component_bytes_median: `{"command": 1875, "prompt": 8289}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 0.39970000000000017, "title": 5.3969, "uncertain": 293.807}`
- lifecycle_state_percent: `{"recovery_exhausted": 0.13, "title": 1.8, "uncertain": 98.07}`
- lifecycle_transitions: `4`
- active_gameplay_s: `0`
- lifecycle_owned_s: `5.597900000000007`
- longest_lifecycle_without_input_s: `1.0003`
- cpu_suppressed_by_lifecycle: `28`
- recovery: `{"confirmed_lifecycle_dispatches": 4, "failed_lifecycle_dispatches": 1, "ownership_timeouts": 1, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 1, "restart_attempts": 0, "start_attempts": 4, "successful_transitions": 0, "transitions": 4}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `3590`
- dispatch_rate_hz: `11.982499542729125`
- dispatched_actions: `1131`
- completed_actions: `1132`
- request_payload_bytes_median: `6177.5`
- request_component_bytes_median: `{"command": 1875.0, "prompt": 4277.5}`


Official aggregate: **0.093948**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 4974, "mean": 0.006238, "p95": 0.019723}, "decision_latency_s": {"count": 5870, "mean": 0.046104, "p95": 0.067042}, "observation_to_action_latency_s": {"count": 3720, "mean": 0.203167, "p95": 0.211047}, "screenshot_capture_latency_s": {"count": 5870, "mean": 0.06959, "p95": 0.122762}}` |
| effective_actions | `3766` |
| effective_actions_per_s | `3.138333` |
| model_calls | `121` |
| tokens | `{"completion_tokens": 16279, "prompt_tokens": 1542709, "total_tokens": 1558988}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.1d | controlled_comparison | True | 0.130574 | -0.03662599999999999 |
| V8.1b | controlled_comparison | True | 0.168956 | -0.07500799999999999 |
