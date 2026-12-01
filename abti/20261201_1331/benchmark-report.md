# Benchmark Report

## Configuration

- Validity: **invalid**
- Version / run: `V7.1` / `20261201_1331`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `hybrid` / `strategic`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `ada35286e6e4e5ccd00baf7e05a1cce1486700ad`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 860.0 | 0.14930555555555555 | 300.0 | 24 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 26 | 0 | 0 |
| cavebots | complete | 196.0 | 0.32666666666666666 | 300.0 | 19 | 0 | 0 |
| off_line | complete | 0.0 | 0.0 | 300.0 | 29 | 0 | 0 |

Official aggregate: **0.118993**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5226, "mean": 0.006101, "p95": 0.018864}, "decision_latency_s": {"count": 5982, "mean": 0.030758, "p95": 0.043452}, "observation_to_action_latency_s": {"count": 3796, "mean": 0.20091, "p95": 0.204605}, "screenshot_capture_latency_s": {"count": 5982, "mean": 0.075247, "p95": 0.126619}}` |
| effective_actions | `3796` |
| effective_actions_per_s | `3.163333` |
| model_calls | `98` |
| tokens | `{"completion_tokens": 39851, "prompt_tokens": 6330417, "total_tokens": 6370268}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V7-300s | invalid_current_configuration | False | 0.07875 | 0.040243 |

This benchmark is preserved as historical diagnostic evidence and excluded from controlled comparisons.
