# GCA Starter V1.1.1 — model response latency

V1.1.1 is a patch to the V1.1 M01 reasoning-memory Starter. Both supported
inference paths record per-call round-trip durations: GameScaling's HTTP request
and response parsing, and the Codex app-server turn. Completed and failed requests
are included. Episode results persist these samples as `model_response_latency_s`.

After the four per-game score lines, `tools.gcastarter` prints one nearest-rank
P99 over all model-call samples across the run:

```text
model_response_time_p99=1.234567s
```

If there were no recorded calls, the line is `model_response_time_p99=N/A`. The
existing benchmark stdout remains suppressed, and per-game score lines are
unchanged. Artifacts are stored under
`data/experiments/GCA-Starter/V1.1.1/`.

Targeted GameScaling success/failure, Codex success/failure, and runner output tests
cover the timing collection and summary. No gameplay benchmark was run for this
patch.
