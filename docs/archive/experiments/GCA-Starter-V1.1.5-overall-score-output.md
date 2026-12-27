# GCA Starter V1.1.5 — Overall score output

## Change

The `tools.gcastarter` runner now prints one overall normalized score line after
its four per-game score lines and before the model response P99 line:

```text
overall normalized score=0.150000
```

It uses the official aggregate recorded in `results.json`. If that field is
unavailable or invalid, it reconstructs the official unweighted mean from the
four official game rows, treating missing game scores as zero, consistent with
the benchmark scorer.

## Validation

Targeted runner regressions cover the populated aggregate and zero-score cases,
including line ordering. No gameplay benchmark was run; gameplay performance is
unvalidated.
