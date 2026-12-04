# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (2), INVESTIGATION (2)

**Counts by severity**

high (4), medium (1)

**Counts by target version**

Unresolved (1), V8.2 (1), V8.8.5 (3)

## Current-version corrections

### V81-05 — Lifecycle confirmation and exhausted recovery

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Blarglike, Cavebots, Off Line; previously all four games

**Evidence**

ABTI reports lifecycle uncertainty for 99.5% of Blarglike and 100% of Cavebots episode time. Off Line was recovery-exhausted for 98.6%; three start attempts produced one recovery failure and one exhaustion. The trace and retained frame indicate Off Line reached active play at some point, but do not establish when or prove that the current lifecycle corrections work live. The register keeps this issue open pending benchmark confirmation and bounded recovery.

**Source**

V8.8.5 artifact `data/experiments/V8.8.5/20261203_2048`: per-game lifecycle/recovery metrics; trace events for initial lifecycle decisions and dispatches in Blarglike, Cavebots and Off Line; retained screenshots listed in the issue evidence. Current implementation: `harnesses/lifecycle.py` lifecycle evidence arbitration and retry handling, `harnesses/hybrid.py` lifecycle observation and `_select_mandatory_capability_request()` scheduling. Authoritative scope: `docs/roadmap.md` V8.8.5 and blocker criteria in `docs/abti-issues.md` V81-05.

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**

V8.8.5

**Target version**

V8.8.5

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The live V8.8.5 run does not confirm active lifecycle state for the affected games: Blarglike remained uncertain for 99.53% of the episode and Cavebots for 100%; both report zero active_gameplay_s and no CPU suppression. Nevertheless, ordinary CPU actions were dispatched during uncertainty. Off Line reports three initial Space attempts, then recovery_exhausted at about 4.4 s, but additional Space inputs were dispatched at about 243, 253, 276, and 296 s. This shows that gameplay continued under exhaustion while recovery was not bounded to the initial retry limit. The retained Cavebots frame shows its title screen; the retained Blarglike frame shows Loading; the retained Off Line frame shows the title/start prompt with score 0. These frames do not confirm active play. Off Line evaluator score progression is consistent with active play at some point, but cannot establish its timing or agent-visible evidence.

**Cause assessment**

Live positive active evidence is not being recognized or retained: trace lifecycle evidence repeatedly says there is no positive gameplay or lifecycle evidence, with no active signature confirmation. The V8.8.5 capture-time correction is present in source, but this run does not demonstrate that it succeeds live. Separately, recovery exhaustion does not stop subsequent lifecycle inputs: recurring inspection/recovery scheduling continues to issue Space despite the retry limit having been reached. Meanwhile, the CPU path does allow ordinary decisions under uncertainty, as seen in dispatched gameplay actions.

**Confidence**

High that active confirmation failed in this run and that post-exhaustion recovery inputs continued; medium on the precise live source of missing positive evidence because the retained frames are sparse and do not expose the frame at the evaluator score transition.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative roadmap assigns lifecycle evidence correctness to V8.8.5, while docs/abti-issues.md explicitly preserves V81-05 as a progression blocker pending live active confirmation and bounded recovery. The run shows neither criterion completed, though CPU decisions under uncertainty are functioning.", "roadmap_milestone": "V8.8.5", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

The retained Off Line frame is a title screen, while evaluator-only scores show the game reached scoring activity at some point. The trace and retained frames available here do not identify when that occurred or provide the corresponding agent-visible frame/evidence. Therefore live active confirmation cannot be confirmed. This is an investigation proposal only; no persistent issue register was changed.

**Proposed change**

For live confirmation, trace the selected visual/OCR evidence with its capture timestamp, source observation/frame identity, confidence and reason it did or did not qualify as active; ensure fresh, applicable positive gameplay evidence transitions to active. For recovery, make the retry ceiling episode-scoped and terminal for automatic start/restart dispatches: after exhaustion allow bounded inspection only, while ordinary CPU decisions continue under uncertainty. Preserve the existing post-dispatch timestamp/freshness checks.

**Regression test**

No files were modified and no gameplay or tests were run. Offline evidence supports the observed findings only; it cannot verify a correction.

**Acceptance criteria**

On a subsequent authorized live benchmark, demonstrate for each affected game that fresh, applicable agent-visible active evidence yields active state after the corresponding capture; lifecycle actions stop after the configured retry ceiling with no later start/restart dispatches; uncertainty continues to produce ordinary CPU decisions; and trace timestamps/source IDs allow the transition and retry bound to be audited. Retain the per-game evidence and run ABTI. Keep V81-05 open until these criteria are met.

### V81-06 — Recognized rejection cues do not yield confirmed penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

Three rejection cues were observed and all three were unattributed. No evidence confirms a target-specific penalty or changed next eligible CPU selection. The supplied register requires a fresh runtime onset to validate attribution, penalty application, duplicate prevention, and selection effect.

**Source**

Read-only review of the V8.8.5 Cavebots trace (`episodes/20261203_2048_r01_cavebots/trace.jsonl`), rejection handling in `harnesses/lifecycle.py`, and V8.1 acceptance/status in `docs/roadmap.md`. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**

V8.8.5, V8.3

**Target version**

V8.8.5

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V8.8.5 Cavebots trace, the cue at 216.60 s says the battle ended in defeat and explicitly identifies no rejected action; attribution listed 50 candidate dispatches. The stronger cue at 289.00 s says “Error: can’t dig here,” identifies an unreachable block, and claims a click_hold at (800, 562.5) as the matching attempt. Its capture timestamp is marked uncertain, and the trace still lists 18 candidate physical dispatches and records `learning.rejection_unattributed`. No penalty event or confirmed change to the next eligible CPU choice is present. The supplied evidence records three cues, all unattributed.

**Cause assessment**

Not confirmed. The implementation abstains when preceding dispatch evidence is not unique. In the strongest cue, uncertain capture timing and many eligible dispatches prevent unique causal attribution despite the visual finding’s asserted match. The trace does not establish whether better timestamp/target matching would isolate one dispatch or whether a penalty would then affect CPU selection.

**Confidence**

High that this run does not demonstrate the requested penalty or selection effect; low on the underlying implementation root cause because no uniquely attributable onset reached the penalty path.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F4", "F8", "F9"], "justification": "The investigation question remains unanswered in runtime evidence. The authoritative roadmap assigns rejection feedback and contextual penalties to V8.1 and explicitly keeps V81-06 as a progression blocker. V8.8.5 is the supplied current correction target; this proposal does not change the persistent register.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

The three cue windows and retained images do not establish a unique causal dispatch, a runtime penalty, duplicate suppression under a persistent cue, or a subsequent CPU selection change. The strongest cue’s capture timestamp is uncertain. This investigation is therefore incomplete.

**Proposed change**

Retain conservative abstention for ambiguous cues. For a confirmed correction, use cue capture time, scene, target region and adapted action identity to narrow eligible dispatches; attribute only when exactly one physical dispatch remains. Then verify that the penalty applies once to that target/action and that unrelated candidates remain unchanged. The available trace is insufficient to determine whether this correlation refinement is needed or already works for a uniquely supported onset.

**Regression test**

No new test or gameplay run was performed. The existing trace shows no confirmed rejection penalty; the supplied register notes offline replay and focused regression coverage, but those do not establish the runtime chain.

**Acceptance criteria**

On a fresh Cavebots runtime onset, trace one uniquely supported dispatch from cue observation through physical dispatch and execution; apply exactly one target-specific 0.8 penalty; apply none to unrelated candidates; do not add another penalty while the cue persists; and show the next eligible CPU choice changes because of that penalty. Preserve an ambiguous competing-hints case as unattributed with zero penalties.

## Future roadmap capabilities

### V883-01 — Objective and indicator discovery starvation/validation

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F8, F9

**Affected games**

All four games

**Evidence**

The run registered zero indicators and had zero objective-reward events, attribution events, or learning updates, so downstream reward behavior is not demonstrated. Prior supplied investigation found that the minimal response adapter omitted progress_indicators; offline replay accepted 33 of 52 saved proposals, but could not show that those proposals would produce measured rewards. The field pass-through fix remains unvalidated in a benchmark.

**Source**

V8.8.5 run 20261203_2048, V82-01–V82-10; issue register V883-01 and supplied follow-up inspection

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

failed

**Confirmed evidence**

Unavailable

**Cause assessment**

A prior response-adapter omission prevented indicator proposals from reaching registration. The current run still provides no evidence that the corrected production path registers indicators, extracts rewards, attributes them, and learns from them.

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

### V81-02 — Decision boundary overruns (includes V81-04 and V883-04)

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots; previously Asteroid Capitalist

**Evidence**

This run records 79 missed Cavebots decision boundaries: 46 overlapped recognition, 31 CPU assessment/selection, and 2 both. Score-impacting runtime attribution remains unestablished. The register identifies V883-04 as the same Cavebots missed-boundary investigation; consolidate it here.

**Source**

Read-only inspection of data/experiments/V8.8.5/20261203_2048/abti/proposed-issue-register-updates.json (persisted per-phase summary), the Cavebots trace interval for decisions 1330–1395 and R-04 miss records, harnesses/hybrid.py (phase boundaries and timing fields), harnesses/lifecycle.py (visual signature recognition), harnesses/cpu/adaptive_explorer.py (CPU candidate selection), and docs/roadmap.md (V8.8.3/V8.8.5 scope). No gameplay was run and no files were changed.

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**

V8.8.5, V8.8

**Target version**

V8.8.5

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The V8.8.5 Cavebots trace records 79 missed 0.2-second decision boundaries: 46 overlap visual-signature recognition, 31 CPU assessment/selection, and 2 both. For decisions 1330–1395, CPU assessment/selection averaged 0.1557 s (p95 0.2061 s; 11 decisions exceeded 0.2 s); visual recognition averaged 0.1442 s (p95 0.1910 s; one exceeded 0.2 s); combined hybrid processing averaged 0.3009 s (p95 0.3964 s; max 0.4094 s). At step 1340, the recorded total was 0.20404 s, comprising 0.184732 s recognition and 0.018626 s CPU selection. The supplied screenshot reference is an initial-state frame and does not depict this interval.

**Cause assessment**

The repeated misses coincide with CPU selection and visual-signature recognition whose combined duration regularly exceeds the 0.2-second cadence. Recognition has more boundary overlaps, but the trace does not isolate either phase's counterfactual contribution. Code inspection shows recognition loads color and grayscale images, iterates eligible signatures and computes similarity, including bounded spatial searches for rejection signatures. CPU selection reuses assessed features and signal, selects a candidate, and may repeat selection for guidance and penalty counterfactuals. No sub-operation timings establish which of those specific operations dominates within each phase.

**Confidence**

High that combined CPU-selection and visual-recognition duration explains the recurring misses; moderate that recognition is the leading phase by overlap count. Low confidence about the dominant sub-operation within either phase because no internal timings or controlled comparison are recorded.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7"], "justification": "V8.8.3 explicitly records measured Cavebots latency as awaiting benchmark evidence and introduced the phase spans used here, supporting that milestone association. V8.8.5 covers lifecycle correctness and ABTI evidence reliability, not performance correction. The issue remains unresolved at sub-operation level and requires measured follow-up.", "roadmap_milestone": "V8.8.3", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The current trace supports repeated phase overlap and combined duration, not causal contribution isolated by phase or sub-operation. The retained screenshot does not show the flagged interval. No persistent issue register was changed.

**Proposed change**

Measure internal durations for image-cache loading, signature similarity checks and rejection spatial searches; separately time CPU candidate selection, guidance counterfactual selection and penalty counterfactual selection. Then target the measured dominant work while preserving the current decision behavior, and retain per-decision phase spans against the 0.2-second cadence.

**Regression test**

In a subsequent authorized matched Cavebots benchmark, record those sub-operation timings and phase durations for every decision, report mean/p95/max and missed-boundary overlaps, and compare against this run's 79 misses. No missed boundaries is the acceptance target; any remaining misses must have a per-boundary timing attribution.

**Acceptance criteria**

A matched run records complete per-decision CPU and recognition phase spans plus internal timings for the listed work, and reports missed boundaries by phase. Accept the performance correction when Cavebots has zero missed boundaries at the 0.2-second cadence; otherwise account for each remaining miss with its timing record. The current trace confirms phase association but does not confirm the dominant sub-operation.

### V81-03 — Score regressions

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Cavebots; Asteroid Capitalist

**Evidence**

Against the compatible V8.8.4 run, the aggregate fell from 0.0709691546 to 0.0638227595. Cavebots fell by 0.0716667 and Asteroid Capitalist improved by 0.0086806. This is a single-run comparison and does not establish cause or significance. V8.1b is historical context only and is incompatible.

**Source**

V8.8.5 run 20261203_2048, controlled reference V8.8.4 and regressions; issue register V81-03

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.5, V8.8

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. The Cavebots drop requires trace-level behavioral analysis; the evidence does not establish that missed boundaries or a specific action pattern caused it.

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
