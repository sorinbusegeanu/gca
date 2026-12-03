# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.1` / `20261201_2119`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `269a936362daaefbf70bae9b8a4ff48f770e9eeb`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 0.0 | 0.0 | 300.0 | 15 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 13 | 0 | 0 |
| cavebots | complete | 97.0 | 0.16166666666666665 | 300.0 | 11 | 0 | 0 |
| off_line | complete | 46.0 | 0.058898847631242 | 300.0 | 15 | 0 | 0 |

## Visual lifecycle and rejection feedback

- Lifecycle state time (decision-sampled): `{}` s
- Lifecycle transitions: `0`
- Confirmed action rejections: `0`
- Repeated rejected-target actions: `0`

Official aggregate: **0.055141**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 32, "mean": 0.010178, "p95": 0.032621}, "decision_latency_s": {"count": 5948, "mean": 0.045226, "p95": 0.065968}, "observation_to_action_latency_s": {"count": 5, "mean": 0.256771, "p95": 0.483915}, "screenshot_capture_latency_s": {"count": 5948, "mean": 0.066972, "p95": 0.124933}}` |
| effective_actions | `5` |
| effective_actions_per_s | `0.004167` |
| model_calls | `54` |
| tokens | `{"completion_tokens": 55977, "prompt_tokens": 1529455, "total_tokens": 1585432}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.0-corrected | controlled_comparison | True | 0.124728 | -0.06958700000000001 |
| V8.0 | controlled_comparison | True | 0.15006 | -0.094919 |
