# GCA Starter V4.0.5: benchmark sysout latency percentiles

## Change

The V4 console summary and saved `sysout.md` now include model-response latency
percentiles in the established two-line format:

```text
model_response_time_p50=…s
model_response_time_p95=…s
```

The values use the benchmark's successful model-response samples. If a run has
no samples, both values are `N/A`. The V4 benchmark's console summary continues
to include its combined P50/P95 line.

## Validation

Regressions verify both percentile lines in the saved sysout and V4 console
output. Existing V3 output tests confirm its sysout format is unchanged. The
focused output and registry tests pass (125 passed). The complete suite passes
(2,469 passed, 13 skipped).
No gameplay benchmark was run.
