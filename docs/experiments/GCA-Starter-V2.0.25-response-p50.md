# GCA Starter V2.0.25 — P50 response latency

## Change

The GCA Starter evaluation CLI now prints median successful model response
latency as `model_response_time_p50` beside the existing P95 field. This applies
to standard and `--fasteval5` reports. Both fields show `N/A` when no successful
latency samples were retained. P50 is calculated over the available per-request
round-trip latency samples across the evaluated runs.

## Validation

- Added deterministic coverage for median calculation and empty samples.
- Updated standard and five-run CLI output regressions.
- Focused GCA Starter tests pass.
- No gameplay benchmark was run; this is a reporting-only change.
