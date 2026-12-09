# ABTI: Lightweight benchmark analysis

ABTI is the post-benchmark workflow for GCA. It runs the existing GGA benchmark, performs deterministic trace and score checks, then performs bounded, staged, read-only Codex investigation to explain gameplay behaviour and recommend engineering changes. It never puts evaluator data in gameplay-agent observations.

## Component contribution and decision effectiveness

Post-benchmark deterministic analysis emits a `component_effectiveness` section in
`deterministic-evidence.json` and `analysis.json`, then renders the same evidence
in `trace-analysis.md`. It reports CPU, tactical LLM and strategic LLM invocation
rate, latency, validation, recommendation acceptance, influence, decision
changes, confirmed execution ownership, action duration, objective rewards and
decision-quality counts. Per-game reports include 30-second intervals, evaluator
score progression, representative low-quality decisions, failure patterns and
exact event IDs.

`cpu.action_selection` records the CPU candidate table before arbitration,
including candidate IDs, actions, scores, expected effects and the selected CPU
candidate. `agent.decision` records the final result with its observation, frame,
optional retained screenshot, lifecycle state and current accepted objective.
Tactical and strategic response events are correlated with recommendations,
selection, trials and executions where those IDs are available. Confirmed
physical execution owners are summarized separately from LLM influence; an LLM
recommendation is not described as directly executing an action merely because it
changed CPU arbitration.

Decision quality is conservative. `effective` and `ineffective` require an
explicitly correlated action-trial effect or objective-reward event.
`erroneous` requires a recorded execution/dispatch error or correlated response
validation failure. Other outcomes are `inconclusive`; an evaluator score change
by itself is not causal evidence. Raw and normalized evaluator progression is
reported separately and appended after gameplay, preserving evaluator isolation.
Percentages use the classified records for that component as their denominator.
Missing trace fields remain unavailable rather than inferred.

Lean artifact runs retain selected screenshots only, so most decision rows have
an observation/frame ID but no screenshot file. Codex investigation receives
bounded excerpts around representative weak decisions, model request/response
evidence and relevant source paths; it may inspect original artifacts read-only.
Ambiguous or unlinked outcomes remain inconclusive. Quality labels describe
supported trace evidence, not fully observable causal results for every action.

## Run

From the repository root:

```bash
.venv/bin/python -m tools.abti.cli benchmark --version V8.6
.venv/bin/python -m tools.abti.cli benchmark --duration 600
.venv/bin/python -m tools.abti.cli benchmark --games off_line
.venv/bin/python -m tools.abti.cli benchmark --extended --threads 2 --duration 15
.venv/bin/python -m tools.abti.cli benchmark --list-games
.venv/bin/python -m tools.abti.cli analyse data/experiments/V8/<run-id> --reference data/experiments/V7-300s/<run-id>
```

The standard benchmark is the four public GGA games, 300 seconds per game, one run, seed 67, headless, GPT-6-Luna/medium, using the runner's profile for the requested version. Set `--run-id` or `--output` to choose the artifact destination. `analyse` reads an existing completed run and does not repeat gameplay. Both commands run deterministic checks followed by roadmap-aware classification and independently bounded issue investigations. ABTI reasoning defaults to GPT-6-Luna with medium reasoning; the gameplay benchmark model also remains GPT-6-Luna/medium. The benchmark uses `--analysis-model` and `--analysis-reasoning` for investigation overrides. The standalone `analyse` command uses `--model` and `--reasoning`.

Benchmark mode accepts `--duration SECONDS` as a positive integer (default 300).
The value is forwarded to the GGA runner as `--duration-s`, saved in benchmark
configuration and results, and shown for both sides of each comparison. Duration
is part of reference compatibility, so 300-second and 600-second results are
contextual rather than controlled comparisons against each other.

Use `--list-games` to print the official game IDs and names. `--games` accepts a
comma-separated subset, for example `--games asteroid_capitalist,off_line`.
Subset runs keep the selected version's execution profile but are marked
`custom_game_subset`; they are excluded from the cumulative four-game benchmark
table and only compare compatibly against the same game subset.

`--extended` selects the four official games plus all ten `validated` entries in
`datasets/browser_games_v1/manifest.json`; it cannot be combined with `--games`.
Each selected game runs through the same official GGA runner and GCA adapter.
The local runtime overlay registers DS-01 bundles and their manifest-selected
task URL and score fields. SHA-pinned `gameAPI` readers obtain evaluator state
inside the gateway, outside agent observations. `--threads` is a positive
integer (default 1) and controls one worker pool across the selected games. Each
worker owns a runner, browser, gateway, agent process and episode artifacts;
all workers receive the same serialized agent configuration and inference
endpoints. `--threads 1` keeps execution sequential. The run root contains the
combined results, per-game runner logs and a common progress stream.

The run writes `benchmark-report.md`, `trace-analysis.md`, and `improvements.md` in both `data/experiments/<version>/<run-id>/abti/` and `abti/<run-id>/`. `analysis.json` beside the run reports stores compact comparisons, per-game summaries, check results, and investigation duration/token usage. Historical report files are archived once under each report directory's `legacy/` subfolder when a report set is regenerated.

The Git-tracked `abti/<run-id>/` directory normally contains Markdown reports only. This initiative explicitly publishes raw traces, config and results for its new V8.8.7 run; historical report mirrors remain unchanged. ABTI's artifact reader still supports plain JSON/JSONL, gzip, and ordered multipart gzip when reading a benchmark artifact source, and validates published SHA-256 manifests when one is present. Missing, corrupt, or incomplete source evidence is reported during analysis.

Credential scanning remains available for explicit raw-evidence publication workflows. Empty, null, boolean, environment-reference and recognized redacted values in credential-named fields are allowed; actual credential values are reported by field location and detection category without exposing the value. Corrupt gzip streams, missing chunks, incomplete sets and checksum mismatches are explicit analysis errors.

Raw benchmark evidence remains available under `data/experiments/`. Runs `20261204_0754` and `20261204_0917` are explicit, run-specific raw-publication exceptions: their Git mirrors include original config/results and authoritative episode JSONL traces with SHA-256 manifests. The original `.gitignore` exclusions for `data/` and `results/` remain unchanged.

## Deterministic checks

The strategic startup extension adds **E-05** (provisional objective before the
first decision; objective request within 2 s; validated objective within 15 s;
actionable guidance within 20 s of the first informative observation) and **E-06**
(applicable guidance followed by attributed beneficial objective progress within
a configurable 20 s window). E-06 reports temporal association, not causality.
Each strategic route records the intended deliverable and later validation
criterion, while correlated outcome events distinguish committed findings from
empty, invalid, timed-out and cancelled requests.

The registry contains 48 deterministic checks: `B-01`–`B-04` (benchmark configuration, coverage, score calculation and reference compatibility), `T-01`–`T-05` (trace integrity, persistence, tactical processing-stage freshness, and tactical decision/outcome reconciliation), `R-01`–`R-13` (runtime, model, lifecycle, action integrity and excessive action cancellation), targeted F/M/E checks including freshness, macro horizon, dispatch, rejection attribution, context retention and trial interruption, inference latency, strategic startup and intervention effectiveness, plus `V82-01`–`V82-10` for objective reward discovery, extraction, temporal consistency, semantics, attribution, learning, isolation, runtime and offline score alignment. `F9-05` validates scene-transition retention, hierarchical context reuse and action-trial lifecycle evidence when those events are present. Checks distinguish correctness failures from anomalies and return insufficient evidence when deterministic verification is unavailable. Runtime thresholds can be overridden through the analysis API.

`T-04` reports unique queue, image preprocessing, inference, capture-to-completion,
capture-to-arbitration and arbitration-to-physical-dispatch latency samples. Its
initial tactical freshness target is p95 capture-to-arbitration below 200 ms.
`T-05` keeps model/CPU agreement distinct from a changed CPU choice, actual
physical dispatch and attributed outcome. It also records outcome classes,
abstention reason codes, candidate/view coverage and validated visual findings.
The A/B/C V8.8.8 profiles are compared as a controlled tactical ablation only
when common capabilities and benchmark protocol match and enabled tactical
profiles have ready, successful gameplay inference. A fallback run remains
valuable gameplay evidence but is not classified as an operational tactical
treatment.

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

### V8.8.9 execution evidence reconciliation

R-09 derives CPU opportunities from the selected action recorded on each
`agent.decision`. It accepts both the historical nested `hybrid.cpu_action` field
and the authoritative top-level `action` / `executed_actions` fields. T-05 uses
complete `tactical.recommendation` and `tactical.recommendation_selection` trace
events when available, since bounded in-memory metric histories are not
cumulative. R-13 reports terminal action execution states and fails when at least
20 actions are recorded and 90% or more are cancellations. Per-game runtime
summaries include `held_input_control_s` from paired key/button down/up events;
this measures control duration, not objective effectiveness. Missing release
edges are closed at the last recorded decision and should be read as a lower
bound when a trace ends while input is held.


## Current ABTI diagnostic improvements (V10.2.x)

The implementation in `tools/abti/analysis.py` includes objective reward pipeline analysis, lifecycle confirmation-gate analysis, component trace windows and sampled visual decision assessments. The trace report also includes action-sequence assessment, recurring failure patterns and component failure categories. The V10.2.2 corrections retain selected exact pre-action frames and correlated post-action frames, including between ordinary screenshot samples. Screenshot coverage remains incomplete where evidence was unavailable or evicted. Reusable-behaviour reporting separates candidate generation, CPU ranking, final arbitration, confirmed dispatch and linked progress; it does not infer execution from CPU selection. `cpu.dynamic_candidate_pool` snapshots are emitted at every observation with a nonempty dynamic pool, including unchanged pools, and on removals to make candidate counts correlate with CPU selection scores.

`tools/abti/staged.py` allocates investigation timeouts according to issue complexity and available budget and supports parallel investigation jobs. Classification attaches a bounded set of retained screenshots as image inputs to the Codex request and stores an ordered mapping from each image to its role, game, episode, observation, event and execution IDs. Exact pre/post pairs are prioritized while source-only frames remain available for selected candidates without dispatch. Missing frames are excluded from attachments and reported as unavailable; retry attempts preserve supported assessments from earlier valid responses. Independent visual assessments distinguish action appropriateness from execution success and causal outcome. Classification distinguishes shipped capability defects from planned capabilities; issue-register changes remain proposals.

The V10.2.8 Blarglike reports illustrate the remaining limitations: recognized active gameplay improved from zero in the V10.2.2 baseline to 70.03% and 49.83% in two runs, with raw scores 1, 2 and 1 respectively. Objective initialization remained slow, and attributed tactical outcomes and objective-driven learning were not demonstrated. These are diagnostic observations, not proof of a score improvement. See [V10.2.8 run](../../abti/blarg_v1028_recent_action_context_60s/trace-analysis.md) and [repeat](../../abti/blarg_v1028_recent_action_context_run2_60s/benchmark-report.md).

## Functional diagnostics (G1–G6)

The [functional architecture](../gca-architecture.md#functional-diagnostic-groups-g1g6) defines six groups for actionable gameplay diagnosis. The implementation reuses existing traces, component assessments, reward and lifecycle analyses, screenshot evidence, and staged investigations. It adds runtime events only for debug-mode state transitions.

| Group | Diagnostic focus | Evidence and limits |
|---|---|---|
| G1 Objective | What objective is pursued, when and why it changes | Provisional and validated objectives, refinements and initialization timing; absent reasons remain explicit. |
| G2 State | What the agent understands and how fresh it is | Lifecycle, player/entity relationships and spatial-update freshness are summarized; missing identity or position remains visible. |
| G3 Behaviour | What the agent attempts and why | Candidate scores, guidance, selection, alternatives and sampled independent visual assessments are correlated where available. |
| G4 Execution | Whether intended behaviour is executed | Physical input, ownership, persistence, failures and inter-dispatch gaps are linked to selected behaviour where identifiers permit. |
| G5 Progress | Which behaviours advance the objective | Indicator measurements and attributable outcomes are summarized; zero valid measurements are distinct from failed attribution. |
| G6 Learning | Whether experience changes subsequent behaviour | Learning updates and learned mechanics are linked to later decisions as temporal association, not presumed causation. |

Availability describes instrumentation, not guaranteed valid evidence in every episode. Add collection only for essential gaps. Use existing identifiers to connect objective, state, behaviour, execution, progress and learning; preserve uncertainty when attribution cannot be established.

G3 reports the selected behaviour, target, action, selection rationale, expected effect and observed outcome as separate fields. A tactical suggestion is recorded separately from the executed behaviour unless arbitration changed the CPU choice. G6 does not count unrelated action changes as objective-driven learning: valid measurements and action-attributed rewards remain G5 evidence, while applied updates and subsequent decision changes remain G6 evidence. Temporal association is reported without causal wording unless the trace provides an explicit causal link.

Each episode's G1–G6 summary classifies functional effectiveness as **Effective**, **Degraded**, **Ineffective**, **Blocked**, or **Unproven**, with a concise evidence-based justification. A blocked group names upstream functional dependencies. These labels describe the available functional evidence, not a normalized-score claim or causal attribution. The chronological view aggregates short, minor positional changes while retaining significant transitions and references to contributing trace events.

### Reporting integration

| Existing report | Functional view |
|---|---|
| `benchmark-report.md` | Existing score and performance comparisons. |
| `abti-summary.md` | One compact assessment per group: observed result, significant weakness and actionable finding. |
| `trace-analysis.md` | Timestamped objective refinements, meaningful state changes, behaviour transitions, execution exceptions, progress and learning updates, with evidence references. |
| `improvements.md` | Functional group associations and corrections prioritized by expected normalized-score impact. |
| `analysis.json` | Structured functional summaries and timeline data. |

Aggregate repetitive events and link to detailed trace evidence. Existing deterministic checks, component assessments and staged investigations support the functional view. Visual appropriateness, causal attribution and measured score improvement remain distinct.

The G1–G6 summary leads `abti-summary.md`. `trace-analysis.md` groups repeated trial and action events, retaining first/last event references and counts; the 100-requirement coverage mapping remains in `analysis.json`. `improvements.md` consolidates shared root causes, uses validated proposed classifications for section placement while marking them as proposals, and retains the specific trace evidence, source functions, correction, test and measurable acceptance criteria. Staged issue investigations default to 200 seconds per issue and a 1,500-second total investigation budget; cached results do not consume new-call limits. Set `--issue-timeout-s` and `--total-investigation-budget-s` to override these limits.

Each investigation receives a compact issue-specific evidence index rather than
the full deterministic JSON. The index selects related G1-G6 findings and
check families, summarizes repeated values, includes representative trace
events, screenshot paths, and relevant source-file/function references, and
retains paths to the complete deterministic analysis and episode JSONL traces.
Investigators may retrieve additional records by event ID or trace line and
open listed screenshots as needed; prompts must not embed entire traces or
repetitive event dumps.

Before submission, ABTI estimates prompt tokens conservatively from UTF-8 size
and applies a model-specific budget from the Codex model cache's effective
context window and truncation policy. If the compact package exceeds that
budget, ABTI trims optional trace samples, windows, checks, and excerpts while
preserving artifact references. The manifest records the selected token
budget, estimated prompt tokens, and serialized bytes for each issue. Missing
model metadata uses a conservative fallback budget. This preflight does not
change the 200-second per-issue timeout or parallel worker limit.

### Debug mode

```bash
.venv/bin/python -m tools.abti.cli benchmark --games blarglike --duration 60 --debug
```

Ordinary analysis produces the compact functional summary. `benchmark --debug` enables richer chronological inspection and bounded targeted screenshot retention around functional transitions, linking relevant pre/post images to behaviour and execution when available. Debug mode does not change gameplay decisions. Missing images, causal uncertainty and absent telemetry remain explicit evidence gaps.

### Model context diagnostics

Strategic and tactical inference events may include a `context_management` record. It captures the model, effective context capacity and its source, message count, estimated text/image/schema input tokens, completion reserve, total utilization, provider token usage when returned, deterministic compaction stages, overflow/truncation recovery attempts, latency and outcome. ABTI associates these events with the affected functional group (strategic requests with G1/G3/G5/G6; tactical requests with G3/G4). A compaction is reported as an intervention, not a failure; failed overflow recovery is actionable because it can remove that capability's contribution for the decision. Missing provider token counts remain unavailable rather than estimated. The benchmark summary aggregates compactions and overflow failures while detailed per-request evidence remains in the trace.
