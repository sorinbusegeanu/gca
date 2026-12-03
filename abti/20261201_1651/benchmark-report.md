# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.0` / `20261201_1651`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.0` / `v8.0-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `c99426d4dde3cd87422dd691fac3249f833550a7`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 320.0 | 0.05555555555555555 | 300.0 | 14 | 0 | 0 |
| blarglike | complete | 3.0 | 0.0022197558268590455 | 300.0 | 17 | 0 | 0 |
| cavebots | complete | 154.0 | 0.25666666666666665 | 300.0 | 14 | 0 | 0 |
| off_line | complete | 7.0 | 0.008962868117797696 | 300.0 | 18 | 0 | 0 |

Official aggregate: **0.080851**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5361, "mean": 0.006003, "p95": 0.018965}, "decision_latency_s": {"count": 5989, "mean": 0.030751, "p95": 0.04325}, "observation_to_action_latency_s": {"count": 4503, "mean": 0.200536, "p95": 0.210997}, "screenshot_capture_latency_s": {"count": 5989, "mean": 0.068108, "p95": 0.119503}}` |
| effective_actions | `4503` |
| effective_actions_per_s | `3.7525` |
| model_calls | `63` |
| tokens | `{"completion_tokens": 50683, "prompt_tokens": 2054004, "total_tokens": 2104687}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V7.1 | controlled_comparison | True | 0.12887 | -0.048019000000000006 |
