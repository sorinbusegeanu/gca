# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.0` / `20261201_1814`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.0` / `v8.0-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `85b4c3ed2220059fafc75ee8a0e8938ae85e13fd`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 640.0 | 0.1111111111111111 | 300.0 | 15 | 0 | 0 |
| blarglike | complete | 3.0 | 0.0022197558268590455 | 300.0 | 18 | 0 | 0 |
| cavebots | complete | 286.0 | 0.4766666666666667 | 300.0 | 11 | 0 | 0 |
| off_line | complete | 8.0 | 0.010243277848911651 | 300.0 | 18 | 0 | 0 |

Official aggregate: **0.15006**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5243, "mean": 0.005885, "p95": 0.018702}, "decision_latency_s": {"count": 5987, "mean": 0.030503, "p95": 0.042943}, "observation_to_action_latency_s": {"count": 4405, "mean": 0.200567, "p95": 0.210969}, "screenshot_capture_latency_s": {"count": 5987, "mean": 0.068348, "p95": 0.121876}}` |
| effective_actions | `4405` |
| effective_actions_per_s | `3.670833` |
| model_calls | `62` |
| tokens | `{"completion_tokens": 49325, "prompt_tokens": 1940159, "total_tokens": 1989484}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V7.1 | controlled_comparison | True | 0.063747 | 0.086313 |
| V7.1 | controlled_comparison | True | 0.12887 | 0.021189999999999987 |
