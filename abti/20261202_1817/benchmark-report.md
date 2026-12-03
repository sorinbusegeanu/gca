# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.1b-control` / `20261202_1817`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `3023191cbd4bbeb1637799582b2bf2b328707d20`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 340.0 | 0.059027777777777776 | 300.0 | 30 | 0 | 0 |
| blarglike | complete | 2.0 | 0.0011098779134295228 | 300.0 | 30 | 0 | 0 |
| cavebots | complete | 189.0 | 0.315 | 300.0 | 30 | 0 | 0 |
| off_line | complete | 31.0 | 0.03969270166453265 | 300.0 | 31 | 0 | 0 |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.6346}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `8.348900000000022`
- longest_lifecycle_without_input_s: `1.1903999999999968`
- cpu_suppressed_by_lifecycle: `38`
- recovery: `{"confirmed_lifecycle_dispatches": 8, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 7, "restart_attempts": 7, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2750`
- dispatch_rate_hz: `9.177845282220412`
- dispatched_actions: `1112`
- completed_actions: `725`
- request_payload_bytes_median: `9430`
- request_component_bytes_median: `{"command": 1878, "prompt": 7527}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3595, "uncertain": 298.192}`
- lifecycle_state_percent: `{"title": 0.45, "uncertain": 99.55}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `15.354099999999985`
- longest_lifecycle_without_input_s: `0.9869`
- cpu_suppressed_by_lifecycle: `77`
- recovery: `{"confirmed_lifecycle_dispatches": 45, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 11, "restart_attempts": 11, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2932`
- dispatch_rate_hz: `9.78796634301614`
- dispatched_actions: `1466`
- completed_actions: `1485`
- request_payload_bytes_median: `5985.0`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 4082.0}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 298.5921}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `10.894999999999982`
- longest_lifecycle_without_input_s: `0.8352000000000004`
- cpu_suppressed_by_lifecycle: `41`
- recovery: `{"confirmed_lifecycle_dispatches": 9, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 9, "restart_attempts": 9, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `3512`
- dispatch_rate_hz: `11.76186509957899`
- dispatched_actions: `1273`
- completed_actions: `531`
- request_payload_bytes_median: `10120`
- request_component_bytes_median: `{"command": 1878, "prompt": 8217}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 0.21729999999999983, "title": 5.3796, "uncertain": 293.99029999999993}`
- lifecycle_state_percent: `{"recovery_exhausted": 0.07, "title": 1.8, "uncertain": 98.13}`
- lifecycle_transitions: `4`
- active_gameplay_s: `0`
- lifecycle_owned_s: `5.580199999999999`
- longest_lifecycle_without_input_s: `0.9998999999999999`
- cpu_suppressed_by_lifecycle: `28`
- recovery: `{"confirmed_lifecycle_dispatches": 5, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 2, "restart_attempts": 1, "start_attempts": 4, "successful_transitions": 0, "transitions": 4}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `3684`
- dispatch_rate_hz: `12.29692056269427`
- dispatched_actions: `1155`
- completed_actions: `1155`
- request_payload_bytes_median: `6151.0`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 4248.0}`


Official aggregate: **0.103708**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 4973, "mean": 0.006394, "p95": 0.019358}, "decision_latency_s": {"count": 5887, "mean": 0.045884, "p95": 0.066588}, "observation_to_action_latency_s": {"count": 3829, "mean": 0.203809, "p95": 0.213947}, "screenshot_capture_latency_s": {"count": 5887, "mean": 0.068507, "p95": 0.11815}}` |
| effective_actions | `3896` |
| effective_actions_per_s | `3.246667` |
| model_calls | `121` |
| tokens | `{"completion_tokens": 24703, "prompt_tokens": 1535578, "total_tokens": 1560281}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.1c | controlled_comparison | True | 0.09999 | 0.003717999999999999 |
| V8.1b | controlled_comparison | True | 0.168956 | -0.065248 |
