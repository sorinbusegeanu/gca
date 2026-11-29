# GCA standard benchmark results

This table is the cumulative comparison record for the official four-game GGA
practice suite. Scores are `raw / normalized`; normalized scores use the public GGA
reference/floor and official unweighted mean. An unscored game contributes zero to
the aggregate, while scoring coverage reports how many games have a trusted raw
score. Latencies are seconds except screenshot capture, which is milliseconds;
latency cells are `mean / p95`. Actions/s counts successfully completed high-level
action commands per episode second. Errors/timeouts counts execution errors and
90-second decision deadline expirations; duration-budget completion is expected.

| Version | Agent / model configuration | Asteroid Capitalist (raw / norm) | Blarglike (raw / norm) | Cavebots (raw / norm) | Off Line (raw / norm) | Aggregate normalized | Scoring coverage | Screenshot latency mean/p95 (ms) | Decision latency mean/p95 (s) | Observation-to-action mean/p95 (s) | Actions/s | Model calls | Total tokens | Errors/timeouts |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| V1 | GPT-6-Luna / medium | 300 / 0.052083 | 5 / 0.004440 | N/A / 0.000000 | 46 / 0.058899 | 0.028855 | 3/4 | 64.639 / N/A | 9.339 / 14.489 | N/A / N/A | N/A | 250 | 12342363 | 0 errors / 0 timeouts; Cavebots unscored |

The V1.1 standard run started on 2026-11-29 but was stopped during Blarglike at the
user's request. It is not a completed benchmark and is therefore not entered as a
comparison row. Its retained partial artifacts and status are documented in
`docs/experiments/V1.1.md`.

## Metric definitions and historical availability

- Screenshot latency is the time from requesting the visual observation until the
  screenshot is persisted and available to the agent, including the agent-owned copy.
- Decision latency is the agent's decision operation: model request/response for a
  VLM, or the corresponding policy/controller decision interval for CPU and hybrid
  agents.
- Observation-to-action latency runs from screenshot capture start to scheduling the
  first successfully returned high-level action for that observation. Skips have no
  observation-to-action sample.
- Actions/s is completed, successful high-level action commands divided by active
  episode seconds. Low-level keydown/up and mouse events are not counted separately.
- A score is covered only when a finite evaluator raw score is available. Missing
  normalized scores contribute zero to the official aggregate, but remain uncovered.
- CPU-only agents report zero model calls/tokens. If a backend does not expose token
  accounting, record tokens as N/A rather than estimating them.
- The V1 historical artifact contains per-game screenshot means and per-decision
  inference traces, so its weighted screenshot mean and decision mean/p95 are
  recoverable. It did not persist screenshot p95, observation-to-action samples or
  effective action counts; those cells are N/A rather than reconstructed estimates.

## Update protocol

Run the standard benchmark once for each version with the configuration in
`AGENTS.md`. Supply `--benchmark-version <label>` to the GGA benchmark runner; after
it writes the run artifacts, the runner appends one row here. The append refuses a
duplicate version label to protect historical results. Retain detailed raw scores,
metric samples, traces, screenshots and recordings under the run's
`data/experiments/V1/<run-id>/` directory. Compare the new row with the prior version
and document configuration/scoring changes and limitations in the version's
experiment record.
