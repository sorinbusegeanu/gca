# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.0-corrected` / `20261201_1927`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.0` / `v8.0-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `968a9d14893af8e5024183a995c8123aa2852d0c`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 640.0 | 0.1111111111111111 | 300.0 | 16 | 0 | 0 |
| blarglike | complete | 4.0 | 0.003329633740288568 | 300.0 | 14 | 0 | 0 |
| cavebots | complete | 223.0 | 0.37166666666666665 | 300.0 | 12 | 0 | 0 |
| off_line | complete | 10.0 | 0.012804097311139564 | 300.0 | 15 | 0 | 0 |

Official aggregate: **0.124728**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5348, "mean": 0.005868, "p95": 0.018965}, "decision_latency_s": {"count": 5983, "mean": 0.030564, "p95": 0.043052}, "observation_to_action_latency_s": {"count": 4484, "mean": 0.200771, "p95": 0.210076}, "screenshot_capture_latency_s": {"count": 5983, "mean": 0.068774, "p95": 0.121518}}` |
| effective_actions | `4484` |
| effective_actions_per_s | `3.736667` |
| model_calls | `57` |
| tokens | `{"completion_tokens": 56228, "prompt_tokens": 1894295, "total_tokens": 1950523}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.0 | controlled_comparison | True | 0.15006 | -0.025331999999999993 |
