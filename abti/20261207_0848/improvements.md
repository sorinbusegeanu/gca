# Improvements

**Counts by category**

CAPABILITY_GAP (4), DEFECT (4), INVESTIGATION (2)

**Counts by severity**

critical (2), high (7), medium (1)

**Counts by target version**

Unresolved (1), V8.1 (1), V8.8.3 (1), V8.8.6 (2), V8.8.7 (2), V8.8.9 (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Off Line in this run; previously observed across all four games

**Evidence**

Current run spent 46.2 of 59.4 lifecycle seconds uncertain (77.8%); lifecycle state was title 22.22% and uncertain 77.78%. The run had 238 physical input events and 212 effective actions, but this single-game run does not establish whether active-play confirmation or bounded recovery works across the affected games.

**Source**

data/experiments/V10.2/20261207_0848/episodes/20261207_0848_r01_01_off_line_off_line/trace.jsonl: lifecycle.evidence at 1.6s and agent.decision/input.dispatched records from 1.6s onward; screenshots 000000016.jpg and 000000040.jpg. Implementation: harnesses/lifecycle.py active-evidence freshness checks around lines 1885–1905; harnesses/hybrid.py CPU/lifecycle arbitration around lines 2321–2329. Roadmap: docs/roadmap.md V8.1 acceptance.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.3, V8.8.9

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the Off Line trace, Space was physically dispatched at 0.6s. Later screenshots show gameplay and a changing numeric indicator: screenshot 000000016 shows a playfield with score 1, and screenshot 000000040 shows active objects with score 8. At 1.6s the lifecycle state was uncertain, but an ordinary CPU ArrowDown action was selected and dispatched; subsequent decisions continued selecting CPU actions while state remained uncertain. The trace reports 66 decisions suppressed by lifecycle, but does not establish behavior across the other affected games.

**Cause assessment**

The lifecycle evaluator has positive visual cues available, but the associated capture timestamps are marked uncertain. In lifecycle.py, active evidence must be current relative to dispatch; absent qualifying official frame ordering, uncertain timestamps prevent confirmation and produce the evidence message that active evidence cannot verify the newer lifecycle dispatch. The separate CPU arbitration path permits ordinary CPU decisions while lifecycle state is uncertain, as observed in this run.

**Confidence**

High for the Off Line trace and implementation path; incomplete for cross-game behavior. The screenshots establish visible gameplay, but this run does not establish that active state is reliably confirmed across all four games.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The V8.1 lifecycle acceptance criteria explicitly require evidence-based active-state distinction and safe CPU play under uncertainty. CPU play is demonstrated for Off Line, but active confirmation and multi-game reliability remain unproven; the issue therefore remains blocking.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "V8.1"}

**Remaining uncertainties**

Only the Off Line episode was inspected for this question. Its screenshots and trace support visible gameplay and CPU fallback under uncertainty, but do not prove lifecycle confirmation works across the affected games. This is an investigation proposal only; no persistent register was changed.

**Proposed change**

Preserve source timestamp uncertainty, but allow active confirmation when a fresh post-dispatch observation is ordered after the dispatch by authoritative frame ordering and contains source-grounded gameplay evidence, such as a changing HUD indicator or gameplay activity. Keep the existing rule that uncertain lifecycle state allows ordinary CPU decisions. The present trace suggests the CPU fallback already operates; prioritize fixing and testing the active-confirmation evidence path.

**Regression test**

No tests or gameplay were run, per the read-only request. Existing trace evidence establishes CPU decision dispatch under uncertainty in Off Line only; cross-game confirmation remains unverified.

**Acceptance criteria**

On a standard four-game run, require trace-backed positive active evidence after physical input in each game where play begins, with source observation/frame identity and dispatch ordering; verify the lifecycle reaches active when evidence is sufficient. When evidence remains uncertain, verify ordinary CPU decisions continue without lifecycle suppression. Record the per-game results and retain a regression case for uncertain timestamps with authoritative post-dispatch frame ordering.

### V889-02 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Off Line; previously observed across all four games

**Evidence**

This run remains uncertain for 77.8% of lifecycle time despite 238 physical input events and 212 effective actions. The run does not establish whether the V8.8.9 generic post-input confirmation resolved the previously observed lifecycle problem.

**Source**

Read-only inspection of `data/experiments/V10.2/20261207_0848/episodes/20261207_0848_r01_01_off_line_off_line/trace.jsonl`, its retained screenshots, `harnesses/lifecycle.py` activity/freshness gates, and `docs/roadmap.md` V8.1/V8.8.9 acceptance and status. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.1

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the Off Line trace, 238 physical inputs produced no `active` lifecycle state: all 22 lifecycle transitions were between `title` and `uncertain`. The initial screenshot clearly shows the title and public Space start instruction. After Space was dispatched at 0.6s, the trace records uncertain capture timestamps; later source recognition is delayed and marked `applied_to_current_state: false`. Near the end, decisions explicitly say “active evidence cannot verify the newer lifecycle dispatch.” The run is one game for 60 seconds, so it cannot answer whether confirmation is timely across a compatible multi-game benchmark.

**Cause assessment**

The correction requires two distinct changing post-input frames with valid, current evidence. In this trace, capture timestamps are marked uncertain, and numeric indicator recognition is either stale or insufficient to confirm active play. Consequently, the confirmation path never produces an active transition. This identifies why confirmation did not occur in this episode, but does not establish the behavior across games.

**Confidence**

High that this episode did not confirm active play; moderate that uncertain capture freshness prevented the generic confirmation path. Multi-game timing remains unverified.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative roadmap retains lifecycle confirmation as the V8.1 progression blocker (V81-05). V8.8.9 documents the corrective implementation but explicitly leaves live validation pending. This run does not close that acceptance gap.", "roadmap_milestone": "V8.1", "severity": "critical", "target_version": "V8.1"}

**Remaining uncertainties**

The artifact’s one-game, 60-second profile does not match the expected four-game benchmark. It cannot determine multi-game confirmation timing or whether the correction works when capture timestamps are reliable. This is an investigation proposal only; the persistent issue register was not changed.

**Proposed change**

Preserve trustworthy capture timestamps through observation delivery and lifecycle evaluation, or explicitly handle uncertain timestamps using independently verifiable post-dispatch frame identity and ordering. Keep the requirement for two distinct post-input frames and precedence for stronger title or terminal evidence; do not promote a state from stale OCR or evaluator-only score data.

**Regression test**

To resolve the question, inspect a compatible four-game benchmark trace and screenshots for each game. Record dispatch-to-confirmation time and verify that active transitions follow two distinct agent-visible post-input frames, with current title/terminal evidence retaining precedence. The supplied single-game diagnostic cannot serve as this validation.

**Acceptance criteria**

A compatible multi-game benchmark must show an `uncertain/title` to `active` transition in each game where post-input visual activity is present, within two distinct changing observations and no more than 1 second after the second qualifying observation; transitions must cite current post-dispatch evidence, and no transition may override current explicit title, loading, failure, success, or overlay evidence. Report per-game results and the fraction of eligible episodes confirmed.

### V883-01 — Objective indicator discovery does not reach healthy measurement and reward learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Off Line in this run; previously observed across all four games

**Evidence**

One objective-linked indicator discovery passed, but the run recorded zero indicator measurements, reward events, attributed rewards, learning updates, or offline reward/progress pairs. Objective initialization took 32.0 seconds to commit. Evaluator isolation passed; the evidence does not identify which downstream stage prevented measurements.

**Source**

data/experiments/V10.2/20261207_0848/episodes/20261207_0848_r01_01_off_line_off_line/trace.jsonl and retained screenshots; supplied ABTI V82-01–V82-10, E-04/E-05 evidence; harnesses/hybrid.py objective reward processing and attribution paths; docs/roadmap.md V8.2 and V8.8.9.

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.2, V8.8.9

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the current Off Line episode, the strategic indicator_discovery request completed, and ABTI recorded one objective-linked discovery pass. From that point through the episode end, the supplied checks report zero indicator measurements, reward events, attributed rewards, learning updates, and offline reward/progress pairs. The trace also contains physical inputs and completed CPU executions, so the absence of downstream reward evidence cannot be explained simply by no actions being dispatched. The run spent 46.2 of 59.4 observed lifecycle seconds uncertain; the first actionable guidance was delayed about 31.8 seconds. The retained benchmark has screenshots, but the discovery-to-measurement trace path and its screenshot references have not been correlated here to establish whether the registered indicator had a usable current visual anchor.

**Cause assessment**

Not confirmed. The evidence localizes the gap to the segment after indicator discovery and before a valid measurement is emitted, but does not establish whether registration/anchor matching, measurement scheduling or emission, reward-change extraction, attribution eligibility, or learning application is the first failing stage. Later stages naturally have no input when no measurements/rewards exist, so zero learning is downstream evidence rather than proof of a separate learning defect.

**Confidence**

High that the end-to-end path was not exercised successfully in this episode; low on which specific downstream stage caused the failure. The available evidence is from one Off Line episode, with prior cross-game recurrence noted but not re-investigated here.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F2", "F8", "F9"], "justification": "V8.2 is the authoritative roadmap association for objective-aligned reward extraction, measurements, attribution and learning. V8.8.9 includes corrective scope for lifecycle-uncertain anchored measurements, but the supplied evidence does not isolate that as the cause. The roadmap does not establish an approved target version for this newly isolated investigation; the issue's current-version target must not be treated as roadmap approval.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

I have not established the first failing downstream transition: the supplied ABTI summary lacks trace event IDs for discovery, registration, measurement attempts and rewards, and the narrow trace/screenshot correlation was not completed. The specific correction therefore remains a measurable diagnostic and corrective proposal, not a confirmed code-level root cause. This proposal does not change the persistent register.

**Proposed change**

Instrument and correct the earliest missing transition in the chain: preserve the discovered indicator’s validation/registration result and rejection reason; record each eligible observation, anchor/region match, measurement attempt and skip reason; then trace measurement identity through reward extraction, eligible physical execution attribution and exactly-once learning application. Ensure independently anchored objective indicators can be measured during lifecycle uncertainty, and reduce initialization delay so fresh informative observations reach the measurement path earlier. Do not infer a specific code fix until the indicator registration and measurement attempt in this episode are correlated.

**Regression test**

Read-only investigation only; no tests or gameplay were run. To resolve the stage, inspect a narrow trace/screenshot window for the discovery response and following eligible observations, correlate indicator ID/objective ID/region/observation IDs with registration and measurement events, and inspect code branches at the earliest missing event. Then validate with deterministic synthetic trace cases for each transition and an authorized complete benchmark episode; preserve evaluator isolation.

**Acceptance criteria**

For a complete episode with at least one valid objective-linked indicator discovery and eligible anchored observations, trace evidence shows a valid registered indicator, at least two fresh finite measurements when the visible value changes, a semantically valid reward event, attribution to an eligible physical execution, and exactly one corresponding learning update. Invalid or unanchored indicators must emit a specific rejection/skip reason. Offline reward/progress analysis must produce at least three eligible pairs where the episode provides enough score samples; otherwise report that metric as insufficient evidence. Evaluator-only values remain unavailable to gameplay.

### V886-03 — Visual difference does not establish causal action/entity effects

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

Off Line in this run; previously observed across all games

**Evidence**

Spatial updates ran 297 times and input-grounded identity evidence was confirmed once. Those checks do not establish visual accuracy or repeated causal action/entity relationships. The run reports no objective reward attribution; no causal action-effect evidence is supplied.

**Source**

ABTI S-01, S-02, V82-05, V82-10; prior issue register

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V10

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Observed visual changes and sparse identity confirmation do not provide repeated, uniquely dispatched evidence that an action caused an entity or objective change.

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

### V887-04 — Strategic objective and guidance initialization is too slow

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Off Line

**Evidence**

The first recorded objective was committed at 32.0 seconds. Objective request delay was 10.0 seconds, validated objective delay 31.8 seconds, and actionable guidance delay 31.8 seconds, exceeding the 15-second objective and 20-second guidance targets. The 60-second custom episode limits generalization.

**Source**

ABTI E-04 and E-05

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V12

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Strategic initialization requests and validation take too long to provide actionable objectives early in the episode.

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

### V889-03 — Discovered objective indicators receive no measurements or rewards

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Off Line; previously observed across all four games

**Evidence**

The run had one valid objective-linked indicator discovery but zero measurements, reward events, attributed rewards, or learning updates. This is consistent with the prior issue, whose indicator extraction and reward attribution correction still required live end-to-end verification.

**Source**

ABTI V82-01 through V82-10; prior issue register

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Live indicator measurement and downstream reward attribution remain unverified despite successful discovery.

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

### V889-05 — Tactical recommendations lack outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

Off Line

**Evidence**

Tactical requests succeeded 136/136, recommendations changed CPU decisions 35 times, and 85 recommendations were dispatched. No outcomes were attributed. The run therefore demonstrates influence and dispatch, but not beneficial or harmful outcome evidence.

**Source**

ABTI T-04 and T-05; prior issue register

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.7, V8.8.8

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Tactical recommendation outcomes are not yet attributed to establish whether recommendations improve gameplay.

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

### UNRESOLVED-BENCHMARK-CONFIG — Benchmark configuration does not match the standard four-game profile

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F8

**Affected games**

Off Line

**Evidence**

B-01 failed because this custom subset contains one game instead of the expected four: asteroid_capitalist, blarglike, cavebots, and off_line. The run completed and scored its configured episode, but it cannot serve as a standard version benchmark. The V10.2 profile label is not a roadmap milestone.

**Source**

ABTI B-01 and run configuration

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

The run used a one-game custom subset rather than the standard four-game benchmark configuration.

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

### V886-01 — Objective reward influence remains unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

Off Line in this run; previously observed across all games

**Evidence**

There were no objective reward events or learning updates in the run. The CPU selector therefore has no live objective-reward influence evidence. Evaluator isolation passed, but this does not establish reward extraction or gameplay benefit.

**Source**

data/experiments/V10.2/20261207_0848/episodes/20261207_0848_r01_01_off_line_off_line/trace.jsonl (sequences 3117, 3122–3123, 3411–3412, 3478–3479); reference traces under data/experiments/V9/20261206_local-score-validation2; harnesses/rewards.py (reward attribution and learning eligibility); harnesses/hybrid.py (reward application and trace emission); harnesses/cpu/adaptive_explorer.py (apply_objective_reward and candidate scoring); docs/roadmap.md, V8.2 acceptance.

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.2, V8.8.9

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V10.2 trace, indicator discovery occurred at sequence 3117, but all six subsequent measurement attempts were skipped because lifecycle state was uncertain or title (sequences 3122–3123, 3411–3412, 3478–3479). There are no objective reward events or learning updates in this run. The reference V9 traces also show indicator discovery and skipped measurements, but no reward application. Source inspection confirms a guarded path: reward application requires a candidate, context, trial and physical dispatch IDs, sufficient confidence on all four evidence dimensions, a nonzero finite reward, and a new event ID. Accepted rewards update candidate-specific estimates; the selector includes those estimates in objective exploitation. No observed trace establishes that an accepted reward changed a later selection.

**Cause assessment**

The available traces contain no valid objective measurement to exercise attribution and learning. In this run, extraction was explicitly skipped when lifecycle state was uncertain or title. The implementation path is present, but its end-to-end behavior and selection effect remain unverified.

**Confidence**

High that the run lacks reward evidence and that the inspected code gates and connects attribution, learning, and scoring. Low on whether the full path works in live execution or changes subsequent selection, because no qualifying reward event was observed.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F8", "F9"], "justification": "The V8.2 roadmap explicitly covers objective reward extraction, dispatch attribution, CPU contextual learning, and acceptance requiring measurable influence on applicable estimates without duplicate credit. The association is supported, but runtime influence remains unverified; keep progression blocked pending qualifying evidence.", "roadmap_milestone": "V8.2", "severity": "medium", "target_version": "V8.2"}

**Remaining uncertainties**

No qualifying objective measurement exists in the inspected run or reference traces, so live action attribution and subsequent candidate-selection influence cannot be confirmed. This is an investigation result and proposal only; it does not change the persistent register.

**Proposed change**

No code defect is confirmed from the available evidence, so this remains an investigation. To resolve it, capture an agent-visible, valid objective indicator change after a uniquely attributable physical dispatch, verify the emitted reward event carries the dispatched candidate/trial IDs and passes learning eligibility, then verify its applied update contributes a nonzero objective score for that candidate at a later selection. If measurements continue to be skipped during uncertain lifecycle, investigate the relevant extraction applicability gate separately; do not infer reward influence from evaluator-only scores.

**Regression test**

Read-only trace inspection and implementation review only. No files were modified and no gameplay was run. Confirmation requires a retained trace containing a valid measurement, attributed reward and learning update, plus a later candidate-scoring/selection record showing the reward-derived objective estimate affected the decision. Check duplicate event handling and verify evaluator-only values never enter gameplay learning.

**Acceptance criteria**

With at least one valid objective measurement: (1) its reward event identifies the eligible physical dispatch, candidate and trial; (2) exactly one learning update is recorded for that reward event; (3) a later selector record for that candidate has a nonzero reward-derived objective estimate/component and the recorded final score reflects it; and (4) a controlled comparison demonstrates a changed candidate ranking or selection when that reward component is included. Preserve trace evidence and retain evaluator isolation.

### V887-03 — Persistent guidance effectiveness remains unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

Off Line

**Evidence**

There were 68 applicable strategic guidance events and zero followed by attributable progress within the 20-second window. ABTI explicitly interprets these as temporal associations, not causal evidence. Objective initialization and actionable guidance were delayed by approximately 31.8 seconds.

**Source**

ABTI E-05, E-06; prior issue register

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.7

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The run provides no attributable objective-progress outcome with which to verify that persistent guidance affects gameplay.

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
