# ABTI: Lightweight benchmark analysis

ABTI is the post-benchmark workflow for GCA. It runs the existing GGA benchmark, performs deterministic trace and score checks, then performs bounded, staged, read-only Codex investigation to explain gameplay behaviour and recommend engineering changes. It never puts evaluator data in gameplay-agent observations.

## Run

From the repository root:

```bash
.venv/bin/python -m tools.abti.cli benchmark --version V8.6
.venv/bin/python -m tools.abti.cli benchmark --duration 600
.venv/bin/python -m tools.abti.cli analyse data/experiments/V8/<run-id> --reference data/experiments/V7-300s/<run-id>
```

The standard benchmark is the four public GGA games, 300 seconds per game, one run, seed 67, headless, GPT-6-Luna/medium, using the runner's profile for the requested version. Set `--run-id` or `--output` to choose the artifact destination. `analyse` reads an existing completed run and does not repeat gameplay. Both commands run deterministic checks followed by roadmap-aware classification and independently bounded issue investigations. ABTI reasoning defaults to GPT-6-Luna with medium reasoning; the gameplay benchmark model also remains GPT-6-Luna/medium. The benchmark uses `--analysis-model` and `--analysis-reasoning` for investigation overrides. The standalone `analyse` command uses `--model` and `--reasoning`.

Benchmark mode accepts `--duration SECONDS` as a positive integer (default 300).
The value is forwarded to the GGA runner as `--duration-s`, saved in benchmark
configuration and results, and shown for both sides of each comparison. Duration
is part of reference compatibility, so 300-second and 600-second results are
contextual rather than controlled comparisons against each other.

The run writes `benchmark-report.md`, `trace-analysis.md`, and `improvements.md` in both `data/experiments/<version>/<run-id>/abti/` and `abti/<run-id>/`. `analysis.json` beside the run reports stores compact comparisons, per-game summaries, check results, and investigation duration/token usage. Historical report files are archived once under each report directory's `legacy/` subfolder when a report set is regenerated.

ABTI also publishes raw benchmark evidence into the Git-tracked `abti/<run-id>/` directory whenever reports are written, including for incomplete gameplay runs. It copies the source `config.json`, `results.json`, and each episode's authoritative `trace.jsonl` and `trace_metrics.json` without rewriting their bytes. `raw-evidence-manifest.json` records hashes, source identities, publication status, sensitive-content scan results and any missing or blocked evidence. Publication is idempotent: existing evidence is verified and preserved if the source later changes; report labels do not alter the canonical raw-evidence location. If timestamp run IDs collide across versions, ABTI uses a version-suffixed directory while retaining the source run ID in the manifest.

Raw files are scanned for credential-bearing field names and common secret patterns before copying. A flagged file is withheld and listed in the manifest without exposing its value. Files larger than GitHub's 100 MiB per-file limit are losslessly gzip-compressed; if needed, the gzip stream is split into numbered parts, all listed in the manifest. Consumers reconstruct a compressed file by concatenating its parts in order and decompressing it. Missing source files and publication failures are listed explicitly and reflected in `benchmark-report.md`. This publication does not change the existing `.gitignore` exclusions for `data/` and `results/`; raw evidence is available in the tracked mirror instead.

The local evidence backfill covered all 40 retained runs with `config.json`. Of these, 34 had `results.json` and complete four-episode evidence; six incomplete attempts were published with explicit missing-file entries. The backfill published or verified 380 raw files, with no sensitive-content blocks. Priority run `20261203_1738` is complete with no missing evidence. Failed runs preserve whatever source evidence exists and carry an `incomplete` manifest status rather than being omitted.

## Deterministic checks

The registry contains 42 deterministic checks: `B-01`–`B-04` (benchmark configuration, coverage, score calculation and reference compatibility), `T-01`–`T-03` (trace schema, event integrity and persistence), `R-01`–`R-12` (runtime, model, lifecycle and action integrity), five targeted F/M/E checks for freshness, macro horizon, dispatch, rejection attribution and inference latency, plus `V82-01`–`V82-10` for objective reward discovery, extraction, temporal consistency, semantics, attribution, learning, isolation, runtime and offline score alignment. Checks distinguish correctness failures from anomalies and return insufficient evidence when deterministic verification is unavailable. Runtime thresholds can be overridden through the analysis API.

ABTI extracts official per-game scores and aggregate, evaluator score progression for diagnosis only, action counts/durations, model calls/tokens, latency metrics, errors and timeouts. Reference comparison checks protocol compatibility and labels incompatible runs as contextual. It does not estimate missing measurements.

For repeated-run artifacts, B-03 validates each run's raw-to-normalized scores
and official aggregate independently, then validates the benchmark aggregate as
the mean of run aggregates. `benchmark-report.md` and `analysis.json` include
per-game raw/normalized and aggregate score distributions (n, mean, median, min,
max and sample standard deviation where defined).

The default starvation and ownership thresholds are eight seconds. Checks use consecutive decisions with a valid CPU action opportunity and compare their timestamps with physical dispatches. Recorded intentional waits, turns that are not ready, held inputs and running programs exclude an interval from starvation detection. Historical traces may lack these fields. Lifecycle state and ownership durations are sampled between decisions, with no extrapolation beyond the last sample. Executor completions count high-level actions, while physical dispatch counts count browser input events. A held-key update or wait can complete successfully without a new browser input.

Runtime traces also include `runtime.observation_timing` and `runtime.decision_timing` events. They record monotonic loop, screenshot capture, screenshot persistence, decision start/completion, scheduled boundary and lateness measurements. A missed-boundary event references adjacent observations so capture and decision phases can be compared to the gap. Rejection feedback emits cue detection, unattributed-cue and applied-penalty events; these expose whether a visible rejection reached action attribution and changed candidate scoring.

ABTI reports the number of checks by status and keeps unavailable counts distinct from measured zero. Historical reanalysis can write a separate report set through the analysis API's `report_label` argument. The `deterministic_only` argument skips model investigation for offline replay.

## Codex investigation

The staged pipeline sends the compact deterministic evidence package, roadmap,
F1–F9 mapping and issue register to a read-only classification call. Separate
calls investigate prioritized issues using relevant trace windows, screenshots,
source excerpts and accumulated prior findings. Codex addresses warnings,
failures and material regressions, consolidates recurring issues under stable
IDs, and separates confirmed root causes from hypotheses. Every proposed
correction includes source locations, regression tests and acceptance criteria.
The pipeline cannot edit gameplay source, the persistent issue register or the
roadmap. Failed and timed-out calls retain their evidence and do not prevent
deterministic reports from being generated.

## Extending ABTI

Add a deterministic predicate only when the trace or benchmark artifact makes its result reproducible; test valid, violating and missing evidence. Keep semantic gameplay diagnosis in Codex investigation. Prefer adding essential telemetry to the existing trace writer rather than building a second retrieval/indexing subsystem. Keep evaluator-side score events outside agent observations.

## V8.2 objective reward checks

The reward checks examine agent-side discovery and measurements, stable
observation-linked reward changes, bounded outcome labels, attribution to
physical dispatch records, and unique learning updates. `V82-08` recursively
checks reward payloads for evaluator-only fields. `V82-09` reports asynchronous
processing latency. `V82-10` aligns each beneficial/detrimental reward event to
its source observation and the next evaluator score sample within a configurable
15-second horizon. It reports directional agreement only when at least three
events can be paired; otherwise it returns insufficient evidence. This is an
offline correlation, not a causal claim, and evaluator samples never enter the
gameplay reward engine. Threshold defaults are defined in
`tools/abti/checks.py` and can be overridden through the analysis API.

The reward engine and its trace events never accept evaluator data. Labelled
screenshot/action fixtures are still required to establish extraction precision,
recall and value error. See `docs/experiments/V8.2.md` and its per-variant
records for the observe-only, CPU-learning and reward-aware coaching profiles.

ABTI also derives offline gameplay diagnostics from evaluator-side score samples
and agent-side lifecycle/reward traces: time to active play, active duration,
deaths, recovery latency, score resets, score gained per active second, and
objective rewards by execution type. These are diagnostic correlations; they do
not enter gameplay observations or reward learning.

## Additional runtime evidence

Targeted checks cover capture completion to decision start, proposal age budgets,
adapted macro command durations, command-to-input correlation, and rejection
evidence tied to preceding input. Dispatch checks do not fully compare pointer
coordinates, held states, or key sequences. Older artifacts may lack the required
timestamps or identifiers.

The registry also checks macro rejection reasons (F6-04), inference latency
(M-05), screenshot decoding (F2-01), and committed primary objective
initialization (F1-01). Inference latency is summarized per game and compared
with recorded deadlines or an optional M-05 threshold supplied to the Python
analyser. Screenshot checks decode each distinct referenced observation image.
Objective initialization checks for a committed primary objective per episode
using the structured response contract. Semantic correctness remains part of
the investigation.

## Roadmap and recurring issues

The read-only investigator receives AGENTS.md, the roadmap, architecture and
F1–F9 mapping, available documentation for the execution profile, and the
persistent issue register. It assigns DEFECT, CAPABILITY_GAP, ROADMAP,
OPTIMIZATION, or INVESTIGATION, and records functional areas, the target
milestone and whether an issue blocks progression. It reuses matching register
IDs and returns proposed updates in analysis.json. Reviewed updates belong in
docs/abti-issues.md. Implementation and benchmark validation are separate
status changes.

R-06 separates response parsing from inference failure and deduplicates parsing
records by episode and request. R-04 correlates skipped boundaries with recorded
monotonic phase spans, including startup and steady capture. Overlap identifies
work running at the boundary. It does not prove why that work ran long.
Historical traces can reconstruct the episode clock when multiple dispatch records agree. Gaps without a usable clock join yield unresolved attribution.

## Staged investigation and resume

Analysis writes an evidence package and a versioned manifest under
`abti/<report-label>/staged-investigation/` within the benchmark artifact
folder. It then runs a roadmap-aware classification call and separate calls for
selected issues. Each validated response and its duration, attempts, status and
error are recorded immediately. Completed compatible responses are reused on
resume. Changes in evidence, analysis code, model, roadmap, issue register or
relevant runtime source invalidate the cached results. When source references are unavailable, ABTI conservatively fingerprints all runtime source.

For saved artifacts, use `.venv/bin/python -m tools.abti.cli analyse ARTIFACTS
--report-label staged-reanalysis --timeout-s 180
--total-investigation-budget-s 900 --max-issues 4`. Repeat the command to
resume. Add `--refresh-classification` to request a new classification or
`--rerun-issue V81-05` to repeat a particular issue. The benchmark command
accepts the same options and uses `--analysis-timeout-s` for each call.
Codex calls use read-only sandbox access. The issue register and roadmap are
only updated following explicit review and authorization.

The version-1 manifest also records the benchmark and source fingerprints,
roadmap/register revisions, stage status, call attempts, per-call context bytes,
elapsed time, failures, and the configured and remaining budgets. A new issue
call consumes the issue limit; a schema-valid cached complete **or incomplete**
result does not. Incomplete results are retained as provenance when new evidence
requires a rerun. A failed classification refresh retains the last roadmap-valid
classification and marks it `retained_stale`; deterministic evidence is always
written before model calls. Reports reconcile all checks and distinguish
complete, incomplete, failed, timed-out, deferred, and unnecessary investigations.
Classification updates are schema- and roadmap-validated proposals; they do not
modify `docs/abti-issues.md` or `docs/roadmap.md`.

Per-issue calls receive only relevant checks, game metrics, trace windows,
referenced screenshots, source function excerpts, and the previous result for
that issue. The investigation limit counts actual calls, while total elapsed
budget includes classification time. A timed-out worker is terminated with its
process group. Repeating the same analysis command resumes valid persisted work.

For run `20261201_2155`, timing replay reconciles all 65 missed boundaries: five
overlap startup screenshot capture, 59 overlap a measured decision interval
(one Asteroid Capitalist and 58 Cavebots), and one remains unresolved. The
enclosing `runtime.decision_timing` span attributes boundaries left between
instrumented subphases; it does not claim which subphase caused the delay.

Effectiveness checks E-01 through E-04 report lifecycle uncertainty, exhausted
recovery, rejected-cue attribution and objective initialization latency. They
use configurable thresholds passed through the Python analysis interface or `--threshold E-01=0.5` and
report insufficient evidence when the relevant trace records are unavailable.

New runtime evidence records each learned visual signature, its source request
and observation, subsequent current-frame match, and resulting lifecycle
evaluation. `guidance_influence_events` separates coaching acceptance,
applicability, candidate-score modification, and an actual action-selection
change. Inference terminal events include a normalized failure class. Executor
cleanup emits one release outcome per held key or mouse button; R-08 treats a
failed release as an ownership fault. Screenshot capture records session
acquisition, CDP RPC, decode, normalization, and persistence durations. These
fields are additive; older traces remain analyzable with insufficient evidence
for unavailable fields.

E-02 reports the exact warning branch with game, observed numerator and
denominator, computed fraction, and configured threshold. It distinguishes
recovery duration/exhaustion from low recovery-program success. The V8.1d-run2
macro audit also corrected a historical metric interpretation: its 68 macro
proposals were rejected as stale or wrong-context before compiler execution,
which is not evidence of compiler failure. A separate typed-compilation event
is now recorded before later runtime admission.

The implementation tracker `docs/todo.md` records offline status for the
V8.1/V8.2 corrections and the visual/perception prototypes. These changes do
not start gameplay benchmarks or model inference.
