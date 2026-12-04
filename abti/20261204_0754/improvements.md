# Improvements

**Counts by category**

CAPABILITY_GAP (2), DEFECT (1), INVESTIGATION (8)

**Counts by severity**

high (9), medium (2)

**Counts by target version**

Unresolved (1), V8.1 (3), V8.2 (1), V8.3 (1), V8.7 (1), V8.8.3 (2), V8.8.6 (2)

## Current-version corrections

### V886-01 — Objective progress can be masked by novelty or controllability

**Category**

DEFECT

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

All four games

**Evidence**

This run's objective reward checks show no measured indicators or reward events, and no learning updates. E-04 also records delayed objective initialization in Cavebots. The benchmark does not establish that the V8.8.6 correction reliably provides objective evidence during gameplay.

**Source**

Supplied issue register; benchmark checks E-04 and V82-02–V82-07.

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Objective reward evidence was unavailable to demonstrate the intended objective-first behavior; the cause of the missing measurements is unresolved.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation and recovery exhaustion

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

E-01 reports lifecycle uncertainty for nearly the entire Asteroid Capitalist, Blarglike, and Cavebots episodes. E-02 reports Off Line recovery exhaustion for 98.6% of its episode. Per-game records show no active gameplay time; Off Line had three start attempts and one recovery exhaustion.

**Source**

Read-only inspection of V8.8.6 episode traces and retained initial screenshots; lifecycle evaluation, dispatch confirmation, retry-limit, and request-routing logic in harnesses/lifecycle.py and harnesses/hybrid.py; authoritative association in docs/roadmap.md. No gameplay was run and no files were changed.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In V8.8.6 run 20261204_0754, the lifecycle trace reports capture=None for the initial observations in all four episodes. The retained screenshots show Asteroid Capitalist and Blarglike on loading screens, Cavebots on a visible PLAY menu, and Off Line on a title screen with “press space to start.” Cavebots nevertheless had no lifecycle signature IDs in its initial lifecycle evidence and received exploratory actions instead of a start action. Off Line dispatched Space, remained on the title screen in subsequent retained observations, and reached three start attempts before recovery exhaustion. The V8.8.6 trace reports 19 parsing failures only after episode time, so those did not cause the in-episode behavior.

**Cause assessment**

The common obstacle to confirmation is missing capture timestamps: lifecycle evidence records capture=None, and the manager requires certain, fresh evidence at or after the lifecycle input dispatch to confirm a transition. In Cavebots, the visible menu was not converted into applicable lifecycle evidence, so no bounded start intervention was selected. Off Line did receive a bounded intervention; the three Space dispatches did not produce a visibly confirmed transition, after which the configured attempt cap exhausted recovery. The available evidence does not establish why the screenshots lack capture timestamps, why Cavebots recognition missed the PLAY menu, or why Space did not leave the Off Line title screen.

**Confidence**

Moderate that missing capture provenance blocked transition confirmation; high that Cavebots lacked recognized lifecycle evidence in the initial decision and Off Line recovery exhausted after three unconfirmed starts. Low on the underlying cause of missing timestamps and game-specific non-transition. Confirmation is incomplete.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative roadmap identifies V8.1 lifecycle confirmation and recovery as unresolved progression blockers. This investigation supports retaining that association; it does not establish a new roadmap association or change the persistent register.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

Root cause remains unconfirmed for missing capture timestamps, Cavebots lifecycle-menu recognition, and Off Line’s failure to transition after Space. The classification is a proposal only; no persistent register was changed.

**Proposed change**

Ensure each observation carries a trustworthy capture timestamp from the authoritative visual frame through lifecycle evaluation. When capture provenance is unavailable, preserve uncertainty and allow ordinary CPU actions instead of treating stale or uncaptured evidence as transition confirmation. Add applicable visual or OCR lifecycle recognition for explicit menu controls such as Cavebots PLAY, and route the recognized control through bounded recovery. For Off Line, retain the retry bound but ensure attempts can be meaningfully varied or verified against a fresh post-dispatch screenshot before exhaustion.

**Regression test**

No tests or gameplay were run, per the read-only investigation scope.

**Acceptance criteria**

In a successful standard run, fresh certain post-dispatch visual evidence must confirm active state when active play is visible; Cavebots’ visible PLAY menu must select a valid bounded start action; Off Line must either confirm active play from a fresh post-dispatch observation or return to ordinary CPU decisions after the configured bounded retries. Report zero lifecycle time falsely attributed to confirmed active state and record each attempt, dispatch, source observation, capture timestamp, and resulting state. Require positive active evidence, bounded recovery, and CPU fallback under uncertainty, as already stated in the issue register.

### V886-03 — Visual changes do not establish causal action effects

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All four games

**Evidence**

The register identifies visual difference as an insufficient action-effect signal. This run records no attributed objective rewards or learning updates. Cavebots has 203 recognized signatures, but no action rejections, and the evidence does not show repeated, uniquely dispatched trials with environmental-motion comparison.

**Source**

Supplied issue register; benchmark per-game signature/rejection summary and V82-05–V82-07.

**Roadmap milestone**

V8.3

**Candidate future roadmap associations**

V9, V10

**Target version**

V8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Visual change alone cannot distinguish an action effect from environmental motion; this run provides no qualifying causal trial evidence.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-06 — Rejection cues do not produce verified target penalties

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots (historically); one unattributed cue in this run

**Evidence**

E-03 records one cue, zero attributed cues, and one unattributed cue. No penalty attribution or effect on subsequent candidate selection is evidenced. The register says the issue remains open pending a fresh runtime onset and verified target-specific penalty.

**Source**

Read-only inspection of data/experiments/V8.8.6/20261204_0754/episodes/20261204_0754_r01_cavebots/trace.jsonl (sequences 11908–11909), harnesses/hybrid.py (cue attribution and penalty application), harnesses/cpu/adaptive_explorer.py (candidate penalty selection), and docs/roadmap.md (V8.1 scope and acceptance).

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.3

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In Cavebots trace sequence 11908, the only cue onset says the battle ended in defeat and explicitly states that this is not rejection of a specific action. The following unattributed event at sequence 11909 has an empty physical-dispatch candidate list. No attributed rejection or rejection-penalty event is evidenced, so the trace cannot show a target-specific penalty or changed subsequent selection. The cue screenshot reference points to an unavailable /dev/shm file; the trace metadata is available.

**Cause assessment**

The run's sole cue was an objective-failure finding treated as an action-rejection cue, rather than evidence that a particular action was rejected. With no eligible physical dispatches, the attribution path correctly left it unattributed and did not apply rejection feedback. This explains the run, but not the unresolved historical absence of penalties or behavior after a genuine rejection onset.

**Confidence**

High that this run does not confirm the requested behavior and that its cue is not a valid target-specific rejection. Low on the root cause of historical missing penalties; a genuine runtime rejection onset was not observed.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F4", "F8", "F9"], "justification": "The V8.1 roadmap explicitly covers rejection attribution and contextual penalties, and states that closing V81-06 is required for progression. The available evidence does not resolve the criterion because the sole onset is an objective-failure cue with no candidate dispatches. This investigation proposal does not update the persistent register.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

A valid action-specific rejection cue, its unique dispatch attribution, and the subsequent candidate-selection effect remain unobserved. The registered screenshot was unavailable locally, and the run cannot distinguish whether the cue was visually misread by the detector or supplied through an erroneous signature association.

**Proposed change**

Prevent objective-level defeat or lifecycle findings from entering action-rejection feedback unless the visual evidence explicitly identifies rejection of an action. Keep such findings available to lifecycle/objective handling. Then capture a fresh runtime onset with dispatch provenance and verify the full penalty-to-selection chain.

**Regression test**

No tests or gameplay were run, as requested. The saved trace was inspected read-only; the referenced cue screenshot was not present at its recorded /dev/shm path.

**Acceptance criteria**

On a fresh genuine cue onset, trace exactly one uniquely supported physical dispatch and its target candidate; apply one 0.8 penalty to that candidate only; apply none to unrelated candidates; do not add duplicate penalties while the cue persists; and show the target candidate suppressed or a different next eligible CPU candidate selected. Preserve event links from cue observation through dispatch, execution, penalty, and next selection.

### V883-01 — Objective and indicator discovery, validation, and reward pipeline remain unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F8, F9

**Affected games**

All four games

**Evidence**

The V82 checks report zero measurements, reward events, attributed rewards, learning updates, or extraction-latency samples. Eight reward records passed evaluator-isolation checks, but this does not establish extraction, attribution, or learning. Objective initialization took 24.5–71.6 seconds; the Cavebots objective first committed after the 60-second threshold. Tactical recommendation output and runtime parsing evidence do not demonstrate the V8.2 pipeline.

**Source**

Read-only inspection of `data/experiments/V8.8.6/20261204_0754/episodes/*/trace.jsonl`, the run’s supplied V82 checks and retained screenshots; implementation paths in `harnesses/hybrid.py` and `harnesses/rewards.py`; authoritative milestone scope and acceptance in `docs/roadmap.md` §V8.2. No gameplay was run and no files were changed.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**



**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V8.8.6 run, all four episodes emitted a `strategy.objectives` commit. `capability.indicator_discovery` was emitted in all four; accepted discoveries and `reward.indicators_discovered` registrations are present in asteroid_capitalist, cavebots, and off_line. Blarglike emitted discovery outcomes but no registration event. Cavebots also recorded two `capability.validation_failed` events. Across the run, no indicator measurements, reward events, or objective-reward learning updates were recorded. The provided retained screenshots and early trace excerpts do not establish what happened between indicator registration and measurement.

**Cause assessment**

Unresolved. The traces confirm objective commits and partial indicator registration, but do not identify why measurement and downstream reward processing produced no records. The suspected response-adapter omission is not confirmed by the inspected evidence. The missing blarglike registration and cavebots validation failures are additional observable gaps, but do not explain the run-wide absence of measurements.

**Confidence**

High that the pipeline was not demonstrated end to end; low on the cause of the measurement gap.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The saved benchmark confirms the issue’s central end-to-end evidence gap and shows partial indicator registration, but does not isolate the cause of missing measurements or downstream events. V8.2 is the authoritative roadmap association for objective reward extraction and learning; no classification or register update is applied.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The investigation remains incomplete because the saved excerpts and retained screenshots do not expose the complete post-registration extraction interval or establish why no measurements were recorded. The response-adapter omission remains a hypothesis. Blarglike registration and cavebots validation failures need focused trace review before assigning a confirmed cause.

**Proposed change**

Keep this as an investigation until the measurement handoff is traced. Inspect the saved request/response and event interval after each accepted `reward.indicators_discovered` registration, especially the screenshot materialization and asynchronous scheduling/result path in `harnesses/hybrid.py` and extraction/measurement handling in `harnesses/rewards.py`. Determine whether extraction was never scheduled, its inputs were unavailable, or results were dropped; then correct that specific boundary. Also account for blarglike’s missing registration and cavebots’ validation failures without treating accepted discovery alone as proof of a working pipeline.

**Regression test**

On a saved-trace replay or subsequent authorized benchmark, verify per episode: a valid objective commit; at least one accepted and registered indicator or an explicit documented no-indicator outcome; finite measurement records with confidence, timestamp, source observation, and region; temporally valid reward events; attribution only to eligible physical dispatches; and learning updates only for eligible attributed rewards, with duplicate updates equal to zero. Keep evaluator values out of gameplay and use them only for offline alignment.

**Acceptance criteria**

V8.2 acceptance requires labelled screenshot/action fixtures reporting extraction precision, recall, and calibration; correct uncertainty and scene-reset handling; reward attribution tied to physical dispatch evidence; and objective rewards that measurably update applicable CPU estimates without duplicate credit. For this issue’s benchmark gate, all four episodes must have auditable objective and indicator outcomes, and every emitted measurement, reward, attribution, and learning update must pass the corresponding V82-02–V82-07 integrity checks. Record extraction-latency samples and report V82-09; retain V82-10 as offline-only evaluator alignment. A benchmark with zero measurements or unexplained missing registrations remains insufficient evidence.

### V883-02 — Lifecycle OCR and evidence do not establish current active state

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line; cross-game runtime

**Evidence**

This run shows lifecycle uncertainty for Asteroid Capitalist, Blarglike and Cavebots, and recovery exhaustion for Off Line. It does not identify whether stale OCR or cross-episode evidence caused these states. The register retains this issue pending live lifecycle confirmation and CPU fallback.

**Source**

Read-only inspection of the V8.8.6 run traces for Asteroid Capitalist, Blarglike, Cavebots and Off Line; Off Line run metrics; and `harnesses/lifecycle.py` OCR freshness and lifecycle arbitration paths. The supplied Off Line screenshot supports the initial screen only. The supplied excerpt and inspected trace evidence do not establish OCR source-frame/capture metadata for all later transitions.

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**



**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the inspected startup intervals, lifecycle evidence is episode-bound by observation ID, but its capture time is `None` (for example, Off Line observation `20261204_0754_r01_off_line:0`). Asteroid Capitalist and Cavebots are initially `uncertain`; Blarglike and Off Line are initially labeled `title` despite capture-time uncertainty being flagged on Blarglike. Off Line then repeatedly records CPU mode with no action while lifecycle owns execution, before later CPU decisions dispatch actions. The run summary reports 1,481 selected decisions, 684 physical inputs, 0 CPU opportunities and 0 seconds of active gameplay. The lifecycle implementation rejects OCR as transition-confirming unless it has a capture timestamp, a valid timestamp, matching episode (when supplied), and matching scene. It also requires post-dispatch capture evidence to confirm recovery. The available evidence therefore does not show stale or cross-episode OCR causing a transition; it shows missing capture-time provenance and prolonged unresolved lifecycle ownership.

**Cause assessment**

The investigated intervals do not establish an OCR freshness or episode-matching violation. The directly supported issue is that lifecycle classification lacks usable capture timestamps, leaving the state unresolved; in Off Line the lifecycle owner repeatedly withholds ordinary CPU actions while retrying recovery. Whether timestamp absence originates in OCR production, observation/frame metadata, or trace serialization cannot be determined from the inspected evidence.

**Confidence**

High that inspected evidence lacks usable capture timestamps and that Off Line entered prolonged recovery exhaustion; low on the upstream cause of missing timestamps and whether every transition in all four episodes was fresh and episode-matched.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "V8.8.5 is the authoritative milestone covering lifecycle evidence timestamps and transition correctness. The run confirms missing capture-time evidence and Off Line recovery exhaustion, but does not establish the upstream cause or a stale/cross-episode OCR defect. Keep the investigation classification and progression block pending complete transition-provenance and CPU-yield evidence; this proposal does not modify the persistent register.", "roadmap_milestone": "V8.8.5", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

Only directly relevant initial intervals and the Off Line trace summary were inspected. Capture metadata and associated screenshots for every later transition across all four episodes were not available in the supplied issue evidence, so the full question cannot be conclusively resolved.

**Proposed change**

Preserve and propagate capture timestamp, uncertainty, episode ID and scene ID from each OCR result through lifecycle evidence and trace records; reject or mark unverified any OCR result missing those fields. Ensure unresolved or exhausted lifecycle ownership returns control to ordinary CPU decisions within a bounded interval, while retaining recovery evidence and exclusive dispatch safety. Root-cause confirmation requires a trace containing the OCR source metadata and the corresponding captured frame for each disputed transition.

**Regression test**

Read-only investigation only; no files were changed and no gameplay or tests were run. A future validation should replay recorded lifecycle intervals and assert every transition references an OCR result whose capture time is no older than the configured freshness limit, whose episode and scene match, and whose capture is after the relevant lifecycle dispatch when used as confirmation. Assert that uncertain/exhausted ownership yields an ordinary CPU decision within the configured ownership limit.

**Acceptance criteria**

For every lifecycle transition in the four cited episodes, the trace must identify the source OCR observation, capture timestamp, episode and scene; freshness and post-dispatch ordering must be verifiable, with no cross-episode evidence accepted. When lifecycle evidence remains uncertain or recovery is exhausted, an ordinary CPU decision must be selected within the ownership limit. Report per-episode transition provenance coverage and CPU-yield latency; require 100% provenance coverage for transitions and zero ownership intervals exceeding the configured limit.

### V883-04 — Cavebots missed-boundary cause remains unmeasured

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

The register records earlier missed-boundary investigation as unresolved. This run records zero missed boundaries in R-04 and has no qualifying gaps in R-09; it therefore supplies no new cause attribution or resolution evidence.

**Source**

Supplied issue register; benchmark checks R-04 and R-09.

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**



**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Earlier cause was not established; this run did not reproduce the qualifying failure.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V886-02 — Candidate scoring and rejection eligibility lack live validation

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All four games

**Evidence**

The register says the centralized candidate scoring and rejection eligibility changes remain open pending benchmark evidence. This run has one unattributed rejection cue and no verified rejection penalty. It does not show whether rejected candidates bypassed eligibility filtering or whether the selector applied inconsistent scores.

**Source**

Supplied issue register; benchmark check E-03 and V8.8.6 run record.

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.3

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; the single cue was unattributed and does not reveal candidate-scoring behavior.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V883-03 — Managed Qwen tactical server fails to start in this benchmark

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

All four games; tactical VLM was configured for the run

**Evidence**

The run config records tactical warm-up failure because the SGLang server exited with code 2. The enabled-capabilities record still shows warm-up pending, and the benchmark says current tactical operation was false. The register records an earlier fix and successful local smoke, so this run shows a new runtime failure but does not establish that the earlier missing-ninja cause recurred.

**Source**

Supplied issue register; run tactical_vlm configuration and V8.8.5 reference compatibility fields.

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**



**Target version**

V8.7

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unknown from supplied evidence; the server exit code and RuntimeError do not identify the startup cause.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V81-02 — Decision boundary overruns

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots, Asteroid Capitalist (previously observed); this run recorded no missed boundaries.

**Evidence**

The issue register records missed boundaries in earlier runs. This run's R-04 check passed with zero missed boundaries. The current evidence does not establish that the earlier issue is resolved across runs.

**Source**

Supplied issue register; benchmark checks R-04 and R-09.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Earlier boundary overruns were attributed to runtime phases, but their cause is not established as resolved across runs.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V81-03 — Score regressions

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

Current normalized scores are below both supplied historical references for Asteroid Capitalist, Blarglike and Off Line; Cavebots is above V8.8.5 and below V8.1b. Both references are explicitly classified as incompatible historical context, so these comparisons do not establish a regression against a compatible baseline or its cause.

**Source**

Supplied issue register; benchmark references and per-game scores.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unestablished; the supplied score comparisons are not protocol-compatible for causal attribution.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable
