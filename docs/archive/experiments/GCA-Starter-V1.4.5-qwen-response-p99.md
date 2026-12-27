# GCA Starter V1.4.5: Qwen response latency reporting

## Change

Qwen requests emit canonical `model.response` events with request type
`gcastarter_qwen`. The official benchmark result extractor now includes these
events, alongside GameScaling and Codex responses, in per-game latency samples.
Those samples reach the runner's P99 summary instead of being discarded.

## Validation

Targeted regressions verify successful and failed Qwen response samples are
collected and exposed in official result rows. Runner tests verify P99 output from
latency samples. No gameplay benchmark was run.

## Profile

- Benchmark identifier: `V1.4.5-GCA-Starter`
- Default model: `Qwen/Qwen3.5-0.8B`
