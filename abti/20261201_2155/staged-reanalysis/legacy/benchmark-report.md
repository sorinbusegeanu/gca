# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.1` / `20261201_2155`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `4a05b957e8f64bc098c5ff0277b4249af3984052`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 300.0 | 0.052083333333333336 | 300.0 | 12 | 0 | 0 |
| blarglike | complete | 6.0 | 0.005549389567147614 | 300.0 | 13 | 0 | 0 |
| cavebots | complete | 165.0 | 0.275 | 300.0 | 12 | 0 | 0 |
| off_line | complete | 10.0 | 0.012804097311139564 | 300.0 | 12 | 0 | 0 |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.6244}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2902`
- dispatch_rate_hz: `9.68545952866322`
- dispatched_actions: `1298`
- completed_actions: `989`
- request_payload_bytes_median: `36985`
- request_component_bytes_median: `{"command": 1951, "prompt": 35009}`

### blarglike
- lifecycle_state_seconds: `{"recovery_exhausted": 46.0035, "success": 35.713900000000024, "title": 0.3958, "uncertain": 217.4495}`
- lifecycle_state_percent: `{"recovery_exhausted": 15.36, "success": 11.92, "title": 0.13, "uncertain": 72.59}`
- lifecycle_transitions: `24`
- active_gameplay_s: `0`
- lifecycle_owned_s: `9.72740000000005`
- longest_lifecycle_without_input_s: `1.0211999999999932`
- cpu_suppressed_by_lifecycle: `49`
- recovery: `{"confirmed_lifecycle_dispatches": 2, "failed_lifecycle_dispatches": 11, "ownership_timeouts": 3, "recovery_exhaustions": 2, "recovery_failures": 2, "recovery_program_attempts": 2, "restart_attempts": 2, "start_attempts": 0, "successful_transitions": 0, "transitions": 24}`
- recognized_signatures: `393`
- action_rejections: `0`
- physical_inputs: `2926`
- dispatch_rate_hz: `9.767571196280445`
- dispatched_actions: `1463`
- completed_actions: `1447`
- request_payload_bytes_median: `38750.5`
- request_component_bytes_median: `{"command": 1951.0, "prompt": 36774.5}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 298.59499999999997}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `2.006399999999985`
- longest_lifecycle_without_input_s: `1.0033999999999992`
- cpu_suppressed_by_lifecycle: `8`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 1, "restart_attempts": 1, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `788`
- action_rejections: `0`
- physical_inputs: `3324`
- dispatch_rate_hz: `11.132135501264255`
- dispatched_actions: `1245`
- completed_actions: `799`
- request_payload_bytes_median: `42338`
- request_component_bytes_median: `{"command": 1951, "prompt": 40362}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 291.98619999999994, "title": 6.395599999999996, "uncertain": 1.2028999999999996}`
- lifecycle_state_percent: `{"recovery_exhausted": 97.46, "title": 2.13, "uncertain": 0.4}`
- lifecycle_transitions: `6`
- active_gameplay_s: `0`
- lifecycle_owned_s: `2.5991000000000186`
- longest_lifecycle_without_input_s: `0.9997999999999934`
- cpu_suppressed_by_lifecycle: `13`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 6, "recovery_exhaustions": 2, "recovery_failures": 2, "recovery_program_attempts": 1, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0, "transitions": 6}`
- recognized_signatures: `684`
- action_rejections: `0`
- physical_inputs: `2688`
- dispatch_rate_hz: `8.972420821223515`
- dispatched_actions: `843`
- completed_actions: `843`
- request_payload_bytes_median: `31219.5`
- request_component_bytes_median: `{"command": 1951.0, "prompt": 29243.5}`


Official aggregate: **0.086359**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 4852, "mean": 0.006462, "p95": 0.019818}, "decision_latency_s": {"count": 5931, "mean": 0.045732, "p95": 0.065949}, "observation_to_action_latency_s": {"count": 4078, "mean": 0.202471, "p95": 0.215043}, "screenshot_capture_latency_s": {"count": 5931, "mean": 0.068361, "p95": 0.117901}}` |
| effective_actions | `4078` |
| effective_actions_per_s | `3.398333` |
| model_calls | `49` |
| tokens | `{"completion_tokens": 51599, "prompt_tokens": 1056635, "total_tokens": 1108234}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.0-corrected | controlled_comparison | True | 0.124728 | -0.038369 |
| V8.0 | controlled_comparison | True | 0.15006 | -0.063701 |
