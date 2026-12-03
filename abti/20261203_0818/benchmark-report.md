# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.1d-run2` / `20261203_0818`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1d-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `b32941e22def4e59923cc0471db9072b401430b7`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 160.0 | 0.027777777777777776 | 300.0 | 20 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 30 | 0 | 0 |
| cavebots | complete | 152.0 | 0.25333333333333335 | 300.0 | 28 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 31 | 0 | 0 |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"active": 173.3834, "uncertain": 126.2289}`
- lifecycle_state_percent: `{"active": 57.87, "uncertain": 42.13}`
- lifecycle_transitions: `2`
- active_gameplay_s: `173.3834`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 2}`
- recognized_signatures: `11`
- action_rejections: `0`
- physical_inputs: `2760`
- dispatch_rate_hz: `9.211904851703352`
- dispatched_actions: `1242`
- completed_actions: `1047`
- request_payload_bytes_median: `10172`
- request_component_bytes_median: `{"command": 1878, "prompt": 8269}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3614000000000002, "uncertain": 298.21059999999994}`
- lifecycle_state_percent: `{"title": 0.45, "uncertain": 99.55}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3614000000000002`
- longest_lifecycle_without_input_s: `0.9835`
- cpu_suppressed_by_lifecycle: `7`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2984`
- dispatch_rate_hz: `9.960877518593195`
- dispatched_actions: `1492`
- completed_actions: `1492`
- request_payload_bytes_median: `8635`
- request_component_bytes_median: `{"command": 1878, "prompt": 6732}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 298.5463}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `3331`
- dispatch_rate_hz: `11.157398366685504`
- dispatched_actions: `1257`
- completed_actions: `866`
- request_payload_bytes_median: `11159`
- request_component_bytes_median: `{"command": 1878, "prompt": 9256}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.408, "title": 4.196200000000001}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.196200000000001`
- longest_lifecycle_without_input_s: `1.0002`
- cpu_suppressed_by_lifecycle: `21`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0, "transitions": 2}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `1479`
- dispatch_rate_hz: `4.936512906027352`
- dispatched_actions: `467`
- completed_actions: `466`
- request_payload_bytes_median: `6647.0`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 4744.0}`


Official aggregate: **0.07828**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 4459, "mean": 0.007087, "p95": 0.020608}, "decision_latency_s": {"count": 5921, "mean": 0.04664, "p95": 0.06947}, "observation_to_action_latency_s": {"count": 3871, "mean": 0.202929, "p95": 0.217009}, "screenshot_capture_latency_s": {"count": 5921, "mean": 0.068733, "p95": 0.118259}}` |
| effective_actions | `3871` |
| effective_actions_per_s | `3.225833` |
| model_calls | `109` |
| tokens | `{"completion_tokens": 28351, "prompt_tokens": 1259635, "total_tokens": 1287986}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.1b | controlled_comparison | True | 0.00032 | 0.07796 |
| V8.1b | controlled_comparison | True | 0.168956 | -0.09067599999999999 |
