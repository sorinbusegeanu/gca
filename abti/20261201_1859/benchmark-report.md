# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.0-corrected` / `20261201_1859`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.0` / `v8.0-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `c92f9df92a4fb4692918e8564f2d7fcf6bf61dd7`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 540.0 | 0.09375 | 300.0 | 14 | 0 | 0 |
| blarglike | complete | 3.0 | 0.0022197558268590455 | 300.0 | 15 | 0 | 0 |
| cavebots | complete | 260.0 | 0.43333333333333335 | 300.0 | 13 | 0 | 0 |
| off_line | complete | 9.0 | 0.011523687580025609 | 300.0 | 15 | 0 | 0 |

Official aggregate: **0.135207**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5402, "mean": 0.005911, "p95": 0.018768}, "decision_latency_s": {"count": 5988, "mean": 0.030622, "p95": 0.042971}, "observation_to_action_latency_s": {"count": 4612, "mean": 0.200739, "p95": 0.21341}, "screenshot_capture_latency_s": {"count": 5988, "mean": 0.068834, "p95": 0.117772}}` |
| effective_actions | `4612` |
| effective_actions_per_s | `3.843333` |
| model_calls | `57` |
| tokens | `{"completion_tokens": 57279, "prompt_tokens": 1909424, "total_tokens": 1966703}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.0 | controlled_comparison | True | 0.15006 | -0.014853000000000005 |
