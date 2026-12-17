# GCA Starter V1.1.3 — timestamped game-start output

The Starter runner now prints one local-time ISO timestamp line to stdout before
launching each game:

```text
2026-12-17T18:20:10+01:00 starting Asteroid Capitalist
```

The human-readable game title is used, with the game ID as a fallback. Benchmark
internal stdout and stderr remain suppressed; score lines and the final model
response P99 summary retain their previous end-of-run behavior. The benchmark
identifier is `V1.1.3-GCA-Starter`, with artifacts under
`data/experiments/GCA-Starter/V1.1.3/`.

Targeted runner tests verify timestamp parsing, game ordering and that all four
start lines precede the score lines. No gameplay benchmark was run.
