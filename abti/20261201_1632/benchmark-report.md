# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V7.1` / `20261201_1632`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V7.1` / `v7.1-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `bb84a601ca2cc191199147f5edb556b5636a8ca0`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 210.0 | 0.036458333333333336 | 300.0 | 26 | 0 | 0 |
| blarglike | complete | 2.0 | 0.0011098779134295228 | 300.0 | 28 | 0 | 0 |
| cavebots | complete | 122.0 | 0.20333333333333334 | 300.0 | 25 | 0 | 0 |
| off_line | complete | 11.0 | 0.014084507042253521 | 300.0 | 30 | 0 | 0 |

Official aggregate: **0.063747**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 4479, "mean": 0.006768, "p95": 0.019746}, "decision_latency_s": {"count": 5990, "mean": 0.030464, "p95": 0.042903}, "observation_to_action_latency_s": {"count": 3274, "mean": 0.200711, "p95": 0.206772}, "screenshot_capture_latency_s": {"count": 5990, "mean": 0.065573, "p95": 0.11659}}` |
| effective_actions | `3274` |
| effective_actions_per_s | `2.728333` |
| model_calls | `109` |
| tokens | `{"completion_tokens": 41930, "prompt_tokens": 3660120, "total_tokens": 3702050}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.0 | controlled_comparison | True | 0.080851 | -0.017104000000000008 |
| V7.1 | controlled_comparison | True | 0.12887 | -0.06512300000000001 |
