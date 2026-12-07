# Improvements

**Counts by category**

CAPABILITY_GAP (2), DEFECT (3), INVESTIGATION (3)

**Counts by severity**

high (3), low (2), medium (3)

**Counts by target version**

Unresolved (2), V8.8.7 (4), V8.8.9 (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V887-01 — Objective indicator discovery has not produced measurements or reward learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

off_line

**Evidence**

The run has zero indicator discoveries (V82-01), zero indicator measurements and reward events (V82-02–V82-05), and zero learning updates (V82-06–V82-07). The evidence establishes absence of exercised outputs, not the cause of the absent discovery. This consolidates the registered objective-indicator and reward-pipeline history.

**Source**

Read-only inspection of `data/experiments/V10.2/20261207_0719/episodes/20261207_0719_r01_01_off_line_off_line/trace.jsonl`, its screenshot `screenshots/frame-000000208.jpg`, and the matching Off Line trace in `data/experiments/V9/20261206_local-score-validation2`. Relevant implementation: `harnesses/hybrid.py` strategic request scoring and indicator registration; `harnesses/rewards.py` indicator validation/extraction contract; authoritative roadmap `docs/roadmap.md` V8.2 scope and acceptance.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In V10.2, the screenshot at observation `gga-1:off_line:208` visibly contains a score (`11`), green line, blue square, and orange squares. The corresponding `strategy.objectives` event recorded those visual claims, but no `progress_indicators` registration followed. The objective was initialized at 32.2 s; coaching was routed at 32.4 s and completed at 37.6 s. At 42.6 s, the scheduler routed `entity_discovery` for a missing player definition. That request was cancelled at episode end around 60 s. No indicator discovery, measurement, reward, or learning event was recorded. The compatible V9 Off Line trace did discover `score` and `player_on_line` at 52.2 s, but that late discovery does not establish valid measurement, attributed reward, or applied learning. The supplied references therefore do not demonstrate the complete requested pipeline.

**Cause assessment**

The current trace supports a scheduling starvation explanation, not a failure to recognize visible indicators: the objective-understanding response noted the score and game objects, but did not register typed indicators. The scheduler then prioritized missing-player entity discovery (base priority 18) above indicator discovery (priority 8); indicator discovery was never routed before this short episode ended. The V9 reference shows this game can yield indicator definitions, but only near the end of its episode. Whether an indicator request would produce valid measurements and downstream learning under a compatible run remains unconfirmed.

**Confidence**

Medium-high for scheduler starvation in this artifact; low for end-to-end reward/learning capability because the available traces contain no valid measurements, attributed rewards, or applied updates.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F1", "F2", "F8", "F9"], "justification": "The supported roadmap association is V8.2 objective-aligned reward extraction and learning. The observed issue is an unexercised downstream capability caused in this episode by request scheduling; end-to-end acceptance remains pending. V8.2 is the roadmap’s explicit milestone, while no later target version is supported by the evidence.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The references do not show whether a timely discovery request in the V10.2 run would have registered a valid indicator or generated measurement, attribution, and learning outputs. The persistent issue register was not changed.

**Proposed change**

Protect an early indicator-discovery slot once an objective model is accepted, so missing entity enrichment cannot indefinitely outrank visible progress measurement. Preserve retries with fresh screenshots and ensure accepted indicator definitions retain their source observation. Then validate extraction, attribution, and application using a compatible recorded benchmark; this read-only investigation made no changes.

**Regression test**

No tests or gameplay were run, as requested. Measurable acceptance for a future compatible benchmark: register at least one visually supported indicator from a cited observation; record finite, source-backed measurements; record at least one reward attributed to an eligible physical dispatch; and record exactly one applied learning update for that reward event, with ABTI confirming event identity/provenance and no evaluator data in agent inputs.

**Acceptance criteria**

Investigation remains incomplete: the evidence explains why discovery did not occur in the supplied V10.2 episode, but cannot confirm the full measurement → attributed reward → applied learning chain. The V9 comparison confirms indicator discovery is possible in Off Line, not that the complete chain works.

### V887-04 — Strategic objective and actionable guidance initialization is too slow

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

off_line

**Evidence**

E-05 reports objective request delay 10.03 s, validated objective delay 32.01 s, and actionable guidance delay 32.01 s, against targets of 2, 15, and 20 seconds. First committed objective was at 32.21 s. The run is a single-game custom subset, so it does not establish broader frequency.

**Source**

E-04 and E-05; register entry V887-04; prior timing history in the supplied issue register.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**



**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

failed

**Confirmed evidence**

Unavailable

**Cause assessment**

Strategic request and validation/commitment took longer than the register's initialization targets. The supplied evidence does not isolate the contributing cause.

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

### V889-02 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

off_line

**Evidence**

E-01 reports uncertain/unknown for 58.2 of 59.4 seconds (97.98%). E-02 reports no recovery exhaustion branch, but the run does not establish active lifecycle confirmation. This matches the previously observed lifecycle-confirmation issue; the current run shows it persists in Off Line.

**Source**

V10.2 trace: `episodes/20261207_0719_r01_01_off_line_off_line/trace.jsonl`, especially lifecycle evidence at sequences 8 and 76 and `lifecycle.source_recognition` records. Screenshots: `screenshots/frame-000000008.jpg`, `frame-000000108.jpg`, and `frame-000000208.jpg`. Implementation: `harnesses/lifecycle.py`, feature validity and activity/baseline confirmation logic around lines 1400–1660. Recurrence check: lifecycle evidence events in each episode trace under `data/experiments/V9/20261206_local-score-validation2/episodes/`; none of the four contains an `active` lifecycle state.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**



**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In V10.2 episode `20261207_0719_r01_01_off_line`, frame 8 shows the title screen and the first lifecycle action is Space. At frame 108 the screenshot still shows the title and “press space to start”; by frame 208 it shows the active playfield. The evaluator score also advances during the episode. Yet lifecycle evidence at 1.6 seconds records `title->uncertain` with “no positive gameplay or lifecycle evidence,” and the reported lifecycle metrics contain 0 active seconds. A compatible four-game V9 run also contains no `active` lifecycle evidence in any of its four traces, including Off Line. This confirms recurrence of the lifecycle-confirmation outcome, but does not isolate the same cause across games.

**Cause assessment**

The runtime did not accept the visible transition into Off Line’s playfield as active-state evidence. The lifecycle classifier requires fresh, distinct visual feature frames, ordered after input and either showing gameplay activity above an input-free baseline or matching fresh gameplay HUD evidence (`harnesses/lifecycle.py`, around lines 1400–1660). The retained trace records the uncertainty and transitions, but not the per-frame feature values or the relevant activity/baseline comparisons. Therefore it cannot establish which gate rejected the post-input evidence. The initial screenshots also show that title text persisted after the start input, so title-text arbitration may have contributed; the evidence does not prove it was the decisive gate.

**Confidence**

High that active confirmation failed repeatedly; low on the precise rejecting condition. The V10.2 screenshots establish that playfield entry occurred, while trace evidence lacks the diagnostics needed to identify why confirmation was rejected.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The outcome recurs in a compatible four-game run, but available evidence cannot identify the rejecting confirmation gate. The authoritative roadmap provides no supported milestone association for this specific investigation; no roadmap or register update is implied.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

Per-frame lifecycle feature values, baseline comparisons, and the final arbitration reason are absent from the retained traces. The V9 run confirms the broad lifecycle-confirmation problem recurs, but its sparse lifecycle events do not establish the same specific mechanism. No files were modified and no gameplay was run.

**Proposed change**

Instrument the lifecycle decision boundary with bounded, per-observation reasons for rejecting active evidence: feature validity and timestamp/frame-order basis, post-dispatch eligibility, duplicate/order status, activity thresholds, idle-baseline comparison, OCR freshness and arbitration result. Then correct only the gate the evidence identifies. Preserve the requirement for agent-visible, post-input confirmation and do not use evaluator score as gameplay evidence.

**Regression test**

On a compatible four-game run, retain lifecycle diagnostics and screenshots around each start input and state transition. For Off Line, verify that the title-to-playfield transition is confirmed from permitted visual evidence; for the other games, record whether active confirmation occurs or a specific rejection reason is emitted. Compare the resulting state intervals with the prior run and ensure uncertain time is not silently counted as active.

**Acceptance criteria**

For each of the four games, the trace must account for every post-input lifecycle decision with a confirmed state or explicit evidence-rejection reason. Off Line must transition to `active` within 2 seconds of the first screenshot showing its playfield, with the source observation/frame and confirmation evidence recorded. The four-game run must show nonzero active lifecycle time wherever the retained screenshots demonstrate active play; otherwise the emitted rejection reason must identify the failing gate. Repeat once to assess recurrence.

### B-01 — Benchmark configuration differs from the declared standard profile

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F8

**Affected games**

off_line

**Evidence**

The run is a one-game, 60-second custom subset, while B-01 expects four games: asteroid_capitalist, blarglike, cavebots, and off_line. The profile is V10.2; that is not an authoritative roadmap milestone. No version acceptance or score comparison is supported by this run.

**Source**

Benchmark check B-01; run config benchmark_scope=custom_game_subset, duration_s_per_game=60, benchmark_version=V10.2.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

not_required

**Confirmed evidence**

Unavailable

**Cause assessment**

The benchmark used a custom subset and duration instead of the required standard four-game 300-second protocol.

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

### T-06 — Required per-episode trace metrics artifact is missing

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F8

**Affected games**

off_line

**Evidence**

T-06 reports a missing trace_metrics.json at the episode artifact path. The run has a lean artifact profile, but the required-artifact check fails; the supplied evidence does not state that this artifact was intentionally omitted under lean rules.

**Source**

Check T-06; missing path is listed in observed evidence.

**Roadmap milestone**

V8.8

**Candidate future roadmap associations**

V8.8

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The expected trace_metrics.json artifact was not present at the referenced location. The supplied evidence does not distinguish writer omission from a path or artifact-layout mismatch.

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

### V887-03 — Strategic guidance effectiveness remains unverified

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7, F8, F9

**Affected games**

off_line

**Evidence**

E-06 observed 138 applicable guidance events and zero guidance-followed-by-attributed-progress associations; 32 sampled associations contained no objective progress events. The check explicitly describes temporal association and makes no causal claim. The run also had zero objective reward events, so effectiveness cannot be determined.

**Source**

Raw trace: `data/experiments/V10.2/20261207_0719/episodes/20261207_0719_r01_01_off_line_off_line/trace.jsonl` (guidance influence events, tactical recommendation selections/dispatches, and no objective reward records); E-06 implementation in `tools/abti/checks.py`; roadmap V8.8.9 scope in `docs/roadmap.md`.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the `gga-1:off_line` trace, E-06 counts 138 applicable `strategy.guidance_influence` events over a 20-second horizon and finds no attributed beneficial objective reward after any of them. This means the run cannot answer whether guidance corresponded to beneficial objective progress. The trace does show persistent guidance and tactical recommendations being selected and dispatched, but the inspected evidence provides no agent-attributed objective reward outcomes to associate with either. Evaluator-only score changes cannot fill that gap because they are not agent-visible objective attribution. E-06 is explicitly a temporal-association check, not a causal test.

**Cause assessment**

Effectiveness is unverified because this episode recorded no attributable beneficial objective reward events. The E-06 implementation only recognizes beneficial `learning.objective_reward` and `reward.objective_event` records with attributed execution IDs; it does not use evaluator-only score changes. Thus zero associations establishes missing outcome evidence, not ineffective guidance. Whether guidance corresponds to beneficial progress, or tactical recommendations influence that relationship, remains unresolved.

**Confidence**

High that the existing E-06 result is inconclusive and that the check is limited to attributed reward events; low on actual guidance effectiveness because the required outcomes are absent.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F5", "F7", "F8", "F9"], "justification": "The authoritative roadmap assigns V8.8.9 tactical outcome exploration and evidence accounting across F7/F8/F9, which directly supports continued investigation of guidance and tactical outcomes. The current run has no attributed objective outcomes, so it does not establish effectiveness or resolve the investigation.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "V8.8.9"}

**Remaining uncertainties**

The available evidence does not establish whether guidance improved progress or whether tactical recommendations influenced it. Controlled causal attribution and future outcome coverage remain unavailable. This is a proposed classification only and does not change the persistent register.

**Proposed change**

For a compatible future evaluation, produce agent-visible objective progress measurements and beneficial reward events attributed to eligible physical executions, then associate them with applicable guidance within the configured horizon. To assess influence attributable to tactical recommendations, preserve recommendation provenance through selection and dispatch and compare attributed outcomes for recommendation-influenced decisions against an appropriate baseline. Report temporal association separately from causal attribution; do not treat evaluator-only scores as agent-visible rewards.

**Regression test**

Read-only inspection only; no gameplay or tests were run. Measurable follow-up acceptance: record at least three valid guidance-to-beneficial-progress associations with attributed execution IDs and report the association rate over all applicable guidance events; separately report tactical-influenced and comparison outcomes with provenance. Claim causal influence only if a controlled comparison supports it.

**Acceptance criteria**

This investigation confirms that the supplied run cannot resolve the effectiveness question. Revisit after a compatible artifact contains valid objective progress attribution; preserve the distinction between temporal correspondence and causal influence.

### V887-02 — Focused strategic request scheduling may crowd out routine coaching

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F5, F7

**Affected games**

off_line

**Evidence**

The run recorded four model calls, but supplied checks do not break those calls down by request purpose or quantify routine coaching opportunities. T-04 reports 138 successful tactical recommendations, which does not establish strategic request fairness. Prior register evidence records this issue; the current run neither confirms nor resolves it.

**Source**

Register entry V887-02; current run's model-call total and T-04; supplied issue-register history.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**



**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The current evidence lacks request-purpose and opportunity accounting needed to assess scheduling fairness.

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

### V889-04 — ABTI action opportunity, tactical influence, and cancellation accounting requires evidence coverage

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F7, F8

**Affected games**

off_line

**Evidence**

T-05 reports 136 tactical recommendations, 34 changed CPU decisions, 71 dispatches, and zero attributed outcomes. R-13 reports 32 started and 28 completed executions, with zero cancelled fraction among terminal executions. These metrics do not demonstrate cancellation failure; they leave recommendation outcome attribution absent. E-06 also has no attributed objective progress.

**Source**

T-05, R-13, E-06; register entry V889-04 and prior tactical influence/action accounting history supplied in the issue register.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**



**Target version**

V8.8.9

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The run records tactical selection and dispatch but no attributed outcomes; started executions without terminal records are not classified as cancellations by the supplied metric.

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
