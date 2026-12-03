# ABTI: Lightweight benchmark analysis

ABTI is the post-benchmark workflow for GCA. It runs the existing GGA benchmark, performs deterministic trace and score checks, then performs bounded, staged, read-only Codex investigation to explain gameplay behaviour and recommend engineering changes. It never puts evaluator data in gameplay-agent observations.

## Run

From the repository root:

```bash
.venv/bin/python -m tools.abti.cli benchmark --version V8
.venv/bin/python -m tools.abti.cli analyse data/experiments/V8/<run-id> --reference data/experiments/V7-300s/<run-id>
```

The standard benchmark is the four public GGA games, 300 seconds per game, one run, seed 67, headless, GPT-6-Luna/medium, using the runner's profile for the requested version. Set `--run-id` or `--output` to choose the artifact destination. `analyse` reads an existing completed run and does not repeat gameplay. Both commands run deterministic checks followed by roadmap-aware classification and independently bounded issue investigations. ABTI reasoning defaults to GPT-6-Luna with medium reasoning; the gameplay benchmark model also remains GPT-6-Luna/medium. The benchmark uses `--analysis-model` and `--analysis-reasoning` for investigation overrides. The standalone `analyse` command uses `--model` and `--reasoning`.

The run writes `benchmark-report.md`, `trace-analysis.md`, and `improvements.md` in both `data/experiments/<version>/<run-id>/abti/` and `abti/<run-id>/`. `analysis.json` beside the run reports stores compact comparisons, per-game summaries, check results, and investigation duration/token usage. Historical report files are archived once under each report directory's `legacy/` subfolder when a report set is regenerated. Benchmark configuration, scores, traces, screenshots and recordings are not changed by analysis.

## Deterministic checks

The 19 checks are `B-01`–`B-04` (configuration, game coverage, scoring and reference compatibility), `T-01`–`T-03` (trace schema, event identity/order and persistence), and `R-01`–`R-12` (capture/decision/action latency, missed boundaries, execution errors/timeouts, inference/parsing, lifecycle reconciliation, input ownership and cleanup, starvation, lifecycle ownership, telemetry coverage, and action accounting). Checks distinguish correctness failures from latency or runtime warnings and return insufficient evidence when the artifacts cannot support a conclusion. Latency thresholds default to 0.5 seconds for screenshot capture and 2 seconds for decision and observation-to-action latency; configuration can override them through the analysis API.

ABTI extracts official per-game scores and aggregate, evaluator score progression for diagnosis only, action counts/durations, model calls/tokens, latency metrics, errors and timeouts. Reference comparison checks protocol compatibility and labels incompatible runs as contextual. It does not estimate missing measurements.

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

## Original checklist coverage

The trace analysis report and its JSON artifact map all 100 original requirements
to current checks where available. Partial coverage means the check evaluates a
narrower rule. Missing evidence means the run could not establish the rule.
Unimplemented requirements do not contribute to the deterministic check count.

Five checks cover capture completion to decision start, recorded proposal age
budgets, adapted macro command durations, command to physical input correlation
for supported commands, and rejection evidence tied to preceding input. Dispatch
checks verify matching input types and keyboard keys. They do not fully compare
pointer coordinates, held states, or key sequences. Rejection checks verify logged
causal evidence and do not independently interpret the visual cue. Older artifacts
may lack the necessary timestamps or identifiers.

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
