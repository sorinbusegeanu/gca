# ABTI: Automated Benchmark, Trace Analyser and Improver

ABTI evaluates completed GCA runs independently of gameplay policy execution. The
benchmark runner produces gameplay artifacts; deterministic checks and optional model
investigation read those artifacts afterward. Evaluator-side scores remain in the
recording and analysis path and are never added to agent observations.

## Standard workflow

Starting after V7.1, run four official GGA practice games for 300 seconds each, once,
seed 67, headless. GPT-6-Luna/medium is the reference development configuration, with
agent and model settings overridable. The historical 600-second benchmark table is
preserved; 300-second rows are recorded in its separate section.

```bash
.venv/bin/python -m tools.abti.cli benchmark --version V8
.venv/bin/python -m tools.abti.cli analyse data/experiments/V8/<run-id> --deterministic-only
.venv/bin/python -m tools.abti.cli analyse data/experiments/V8/<run-id> --reference data/experiments/V7-300s/<run-id>
```

`benchmark` runs gameplay then analysis. `analyse` processes existing artifacts without
repeating gameplay. Use `--checks F7,T-02` to select IDs or functional categories such
as `F1`; use repeated `--reference` arguments to choose comparison runs. Analysis
artifacts are saved under the run's `abti/` directory, so failed model investigation
does not remove gameplay or deterministic results. Re-run `analyse` to resume with the
same artifacts. The four main Markdown reports (`abti-summary.md`,
`benchmark-report.md`, `trace-analysis.md`, and `improvements.md`) are also mirrored to
`abti/<run-id>/` at the repository root for Git tracking. Both copies are refreshed
together whenever reports are generated or regenerated. The `reports` command regenerates
the reports from saved run data.
When `--run-id` is omitted, `benchmark` uses the current UTC time formatted as
`YYYYMMDD_HHMM` for both the artifact directory and recorded run ID. Supply `--run-id`
to choose a stable custom name; `--output` still overrides the artifact directory.

## Trace and check registry

The analyser reads native `trace.jsonl`, trace metrics, benchmark results, and legacy
V3–V7 JSONL files. Legacy events are explicitly reconstructed and retain source file
references. Each registry entry has a stable ID, category, expected behavior and
evidence requirement. The 100 IDs are F1-01–F1-06, F2-01–F2-08, F3-01–F3-07,
F4-01–F4-07, F5-01–F5-10, F6-01–F6-10, F7-01–F7-12, F8-01–F8-10, F9-01–F9-08,
M-01–M-08, T-01–T-08, and B-01–B-06.

Each result is PASS, WARNING, FAIL, NOT_APPLICABLE, or INSUFFICIENT_EVIDENCE. The
first implementation makes deterministic trace integrity checks actionable and keeps
unsupported semantic assertions insufficient rather than inferring correctness from
event presence. It detects malformed lifecycle evidence, duplicate IDs, sequence/time
faults, trace-writer loss, output truncation, and rejected/failed macros when those
fields are recorded. Thresholds and supported predicates are extended check by check;
the registry is not a claim that every semantic check is already instrumented.

Initial configurable warning thresholds are 0.5 seconds for screenshot capture latency,
2 seconds for decision computation and observation-to-action latency, and a 0.5
strategy replacement ratio after at least four strategy lifecycle events. Set a
`thresholds` object in the saved run configuration to override check-specific warning
or churn values. Other checks return insufficient evidence until their deterministic
predicate and required telemetry are implemented.

## Investigation and improvement generation

The optional post-run investigation uses the existing `CodexSession` interface with an
independently configurable model, reasoning effort, and time budget. ABTI constructs
bounded evidence packages from indexed trace events, correlation links, adjacent
events, screenshots, evaluator score samples, input sequences, model request/response
artifacts, and relevant source excerpts. It supplies those packages directly to the
investigator; analysis does not depend on shell access or loading an entire trace into
the model context. The investigator can request further bounded evidence and returns
classified findings with evidence, confidence, and reproduction steps. Investigation
failure is recorded in `investigation.json`; it does not discard prior outputs.

Improvement reports combine deterministic findings and investigator recommendations.
The issue registry uses stable IDs to track recurrence across versions. Proposals are
recommendations only: ABTI does not edit gameplay code. Reports and machine-readable
analysis are `benchmark-report.md`, `trace-analysis.md`, `improvements.md`,
`abti-summary.md`, `analysis.json`, and `improvements.json`.

## Comparisons and dashboard

Comparisons report aggregate and per-game normalized score differences and mark
duration compatibility. Historical 600-second artifacts remain useful for qualitative
diagnosis but are not treated as equivalent 300-second performance references. These
comparisons report observed associations and do not establish causality. The
read-only trace dashboard displays attached check results and findings, with the trace
timeline available for detailed event and screenshot inspection.

## Extension interfaces and limitations

Add checks to `tools/abti/checks.py` with a stable ID and deterministic evaluator;
add tests for valid, violating, malformed, and absent evidence. Keep semantic
interpretation in the investigation layer. Add event producers through the existing
`TraceWriter` or JSONL artifact conventions, and preserve correlation IDs. Comparison
adapters belong in `tools/abti/analysis.py`; do not normalize missing scores or
latencies by estimation. Findings identify source locations only when the evidence
establishes them.

Current limitations are explicit: most F1–F9 semantic checks need richer event-specific
predicates and telemetry before they can return more than INSUFFICIENT_EVIDENCE;
comparative score trends do not prove causality; and full-prompt retention depends on
the existing model-request artifact containing the prompt. These gaps appear in the
analysis output instead of being silently treated as passes.
