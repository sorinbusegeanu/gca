# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.1b-control-run2` / `20261203_0540`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `193740973e0aee76395f072565e4f6162f12f220`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 490.0 | 0.08506944444444445 | 300.0 | 30 | 0 | 0 |
| blarglike | complete | 3.0 | 0.0022197558268590455 | 300.0 | 30 | 0 | 0 |
| cavebots | complete | 274.0 | 0.45666666666666667 | 300.0 | 30 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 31 | 0 | 0 |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.58889999999997}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `19.352499999999985`
- longest_lifecycle_without_input_s: `1.0263999999999953`
- cpu_suppressed_by_lifecycle: `94`
- recovery: `{"confirmed_lifecycle_dispatches": 13, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 7, "restart_attempts": 7, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2865`
- dispatch_rate_hz: `9.5631046410598`
- dispatched_actions: `1129`
- completed_actions: `731`
- request_payload_bytes_median: `9436.5`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 7533.5}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3696000000000002, "uncertain": 298.2006}`
- lifecycle_state_percent: `{"title": 0.46, "uncertain": 99.54}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `18.14199999999997`
- longest_lifecycle_without_input_s: `1.0070999999999999`
- cpu_suppressed_by_lifecycle: `91`
- recovery: `{"confirmed_lifecycle_dispatches": 52, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 13, "restart_attempts": 13, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2904`
- dispatch_rate_hz: `9.693888110366117`
- dispatched_actions: `1452`
- completed_actions: `1493`
- request_payload_bytes_median: `5979`
- request_component_bytes_median: `{"command": 1878, "prompt": 4076}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 298.5947}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `13.028200000000009`
- longest_lifecycle_without_input_s: `1.0029000000000003`
- cpu_suppressed_by_lifecycle: `46`
- recovery: `{"confirmed_lifecycle_dispatches": 13, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 12, "restart_attempts": 12, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `3596`
- dispatch_rate_hz: `12.04308046994806`
- dispatched_actions: `1291`
- completed_actions: `476`
- request_payload_bytes_median: `10117`
- request_component_bytes_median: `{"command": 1878, "prompt": 8214}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 8.2022, "title": 6.5977, "uncertain": 284.7882}`
- lifecycle_state_percent: `{"recovery_exhausted": 2.74, "title": 2.2, "uncertain": 95.06}`
- lifecycle_transitions: `4`
- active_gameplay_s: `0`
- lifecycle_owned_s: `7.193500000000013`
- longest_lifecycle_without_input_s: `1.0002999999999997`
- cpu_suppressed_by_lifecycle: `36`
- recovery: `{"confirmed_lifecycle_dispatches": 5, "failed_lifecycle_dispatches": 2, "ownership_timeouts": 1, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 2, "restart_attempts": 2, "start_attempts": 3, "successful_transitions": 0, "transitions": 4}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `3588`
- dispatch_rate_hz: `11.976443657141255`
- dispatched_actions: `1135`
- completed_actions: `1137`
- request_payload_bytes_median: `6112.5`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 4209.5}`


Official aggregate: **0.143992**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 4949, "mean": 0.007045, "p95": 0.019941}, "decision_latency_s": {"count": 5898, "mean": 0.045985, "p95": 0.06698}, "observation_to_action_latency_s": {"count": 3723, "mean": 0.203223, "p95": 0.213608}, "screenshot_capture_latency_s": {"count": 5898, "mean": 0.067702, "p95": 0.11537}}` |
| effective_actions | `3837` |
| effective_actions_per_s | `3.1975` |
| model_calls | `121` |
| tokens | `{"completion_tokens": 23410, "prompt_tokens": 1457959, "total_tokens": 1481369}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.1f | controlled_comparison | True | 0.096057 | 0.047935000000000005 |
| V8.1b | controlled_comparison | True | 0.168956 | -0.024963999999999986 |
