# Improvements

**Counts by category**

CAPABILITY_GAP (6), DEFECT (12), INVESTIGATION (5)

**Counts by severity**

critical (3), high (15), medium (5)

**Counts by target version**

Unresolved (6), V10 (1), V8.1 (3), V8.2 (4), V8.3 (2), V8.7 (3), V8.8.3 (1), V8.8.9 (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation remains uncertain during interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games historically; current evidence is Off Line

**Evidence**

Current Off Line lifecycle evidence is 77.78% uncertain, with 22.22% title and no active gameplay time. Earlier register evidence also records absent active confirmation and prolonged recovery exhaustion. Recovery exhaustion is absent in this run, but active confirmation remains missing.

**Source**

Read-only inspection of the Off Line episode trace and retained screenshots in data/experiments/V10.2/20261207_0855, the Cavebots trace in data/experiments/F02-20261205-startup-repaired-r2, and lifecycle handling in harnesses/lifecycle.py and harnesses/hybrid.py. No gameplay was run and no files were changed.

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

In the V10.2 Off Line trace, a Space input was dispatched at 0.6s from a title observation. A retained screenshot at frame 56 (~2.8s) visibly shows the gameplay field and score 13, while lifecycle evidence at 1.6s remained uncertain despite post-dispatch numeric OCR samples (1, 3, 5). The run reports 0 active-gameplay seconds and 66 CPU decisions suppressed by lifecycle control among 297 CPU opportunities; ordinary input dispatch also continued. In the Cavebots reference trace, input at 0.8s was followed by an active classification at 0.95s using fresh HUD text. This supports success in Cavebots and a missed confirmation in Off Line, but not a conclusion across all affected games.

**Cause assessment**

Off Line's visible post-input gameplay was not converted into active lifecycle evidence. The numeric HUD path has multiple freshness, dispatch-order, region, change, and competing-state gates; its recorded gate at 1.6s reports active=false even though it had two increasing post-dispatch numeric samples. The available trace does not expose which remaining predicate prevented confirmation, so the precise failing gate is unresolved. The implementation does permit ordinary CPU decisions in uncertainty, but lifecycle ownership suppresses some CPU actions.

**Confidence**

High that Off Line entered visible gameplay without lifecycle confirmation in the sampled run; high that Cavebots can confirm active play from fresh post-input HUD text; low on the exact Off Line predicate and whether this generalizes to the other games.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative roadmap assigns visual lifecycle management to V8.1 and requires uncertainty to permit safe CPU play; it makes closure of V81-05 a progression condition. This evidence confirms a current Off Line failure and a Cavebots success, but does not establish resolution across the affected games.", "roadmap_milestone": "V8.1", "severity": "critical", "target_version": "V8.1"}

**Remaining uncertainties**

The Off Line trace lacks enough gate detail to identify the exact failed predicate, and current relevant evidence does not cover Asteroid Capitalist or Blarglike. This is an investigation proposal only; the persistent issue register was not changed.

**Proposed change**

Inspect the numeric-HUD evidence path for Off Line and make the active-state decision auditable by recording each gating predicate and its input values. Correct the failing predicate so fresh, post-dispatch, ordered HUD progression can confirm active play despite the official capture timestamp uncertainty flag, while preserving title/terminal-state vetoes. Keep CPU decisions available during uncertainty and bound any lifecycle suppression to justified transition handling.

**Regression test**

Use retained or synthetic trace cases to reproduce Off Line's post-Space sequence with increasing score samples and the visible active scene, then verify active classification and CPU decisions while uncertain. Validate Cavebots as a positive control and title/terminal scenes as veto controls. Confirm with a valid four-game benchmark before claiming cross-game acceptance; this investigation did not run tests or gameplay.

**Acceptance criteria**

For each affected game, fresh post-input visual evidence must produce active lifecycle state when gameplay is visible, with ordered source observation/frame references and no evaluator-only inputs. In uncertainty, ordinary CPU decisions must remain selectable and dispatchable; report the lifecycle-suppressed CPU decision count. Acceptance requires successful evidence across all four games, no false active classifications on title/terminal controls, and lifecycle uncertainty below the configured 50% limit.

### V889-01 — Stagnation-driven trial endings repeatedly cancel CPU actions

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

All four games historically; current evidence is Off Line

**Evidence**

Earlier traces recorded 5,984 stagnation-driven trial ends and 5,955 of 5,971 cancellations. The supplied current run records no excessive cancellation by R-13 (one interrupted among 31 started executions; cancelled fraction 0.0), which is evidence of improvement for this run but not four-game validation.

**Source**

Read-only inspection of harnesses/cpu/adaptive_explorer.py around _select_from_assessment and _end_active_trial; four episode traces under data/experiments/V8.8.9-E13/V889R13-20261205T051632Z and V8.8.9-E14/V889R14-20261205T053838Z; current Off Line traces under data/experiments/V10.2/20261207_0848 and 20261207_0855; and docs/roadmap.md V8.8.9 scope. No gameplay was run and no files were changed.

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

The question is not confirmed. Two four-game V8.8.9 follow-up runs show recurring CPU trial endings tagged sustained_stagnation: R13 has 45 in Asteroid Capitalist, 26 in Cavebots, and 268 in Off Line; R14 has 107, 108, and 256 respectively. Blarglike has none in either run. Off Line-only V10.2 runs show 7 such trial endings in 0855 and 11 in 0848. Execution cancellation records use reasons such as controller_handoff; they do not attribute those cancellations to stagnation. The supplied R-13 check (one interruption among 31 starts) and the current run’s zero canceled actions are positive single-run evidence, not four-game confirmation.

**Cause assessment**

The implementation still sets sustained_stagnation as an interruption reason once recovery is active and at least 0.8 seconds have elapsed, then ends the active trial and selects another action. This conflicts with the V8.8.9 roadmap direction to defer stagnation-driven trial termination to unified action arbitration. The traces establish repeated trial interruption, but do not establish that these interruptions caused the separately recorded action cancellations.

**Confidence**

High that stagnation-driven trial interruptions recur in the inspected four-game traces and that the implementation permits them; low that they caused execution cancellations, because cancellation reasons do not make that link.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F9"], "justification": "The authoritative roadmap explicitly associates stagnation-driven trial termination and action cancellation with V8.8.9. Four-game traces show the interruption behavior still recurs, while available execution records do not prove stagnation caused the action cancellations; retain the issue as blocking pending linked evidence and four-game validation.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "V8.8.9"}

**Remaining uncertainties**

The retained traces do not link stagnation-ended trials to cancellation records, so whether CPU actions were actually canceled by stagnation remains unresolved. This investigation proposes a classification only; it does not update the persistent register.

**Proposed change**

Preserve the minimum 0.8-second evidence window, but route stagnation through the unified action arbitration rather than ending the active CPU trial solely because recovery is active. Keep the trial and held input through the evidence window unless a distinct higher-priority condition requires interruption; record that condition and its execution outcome with the same trial identifier.

**Regression test**

Use compatible four-game traces and reconcile each started CPU trial with its terminal event and linked action.execution by trial/execution identifiers. Confirm that no execution cancellation is attributed to stagnation and that action holds reach the planned evidence window unless a separately recorded higher-priority interruption occurs. Retain the current single-run R-13 and V10.2 observations as partial evidence.

**Acceptance criteria**

On a four-game validation run, zero dispatched CPU executions are canceled due to stagnation, and each game’s trace shows no recurring stagnation-only trial termination before the 0.8-second evidence window. Every exception must link to a distinct higher-priority interruption and matching execution outcome. This would close the current attribution gap while testing the stated behavior.

### V889-02 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games historically; current evidence is Off Line

**Evidence**

Current lifecycle metrics show 77.78% uncertain and zero active gameplay time. Earlier register evidence records a generic post-input visual activity confirmation correction, but live validation remained pending.

**Source**

Previously established: Read-only inspection of `data/experiments/V10.2/20261207_0855/episodes/20261207_0855_r01_01_off_line_off_line/trace.jsonl` around 1.2–7.8 s and `harnesses/lifecycle.py` numeric-HUD and post-dispatch verification paths (approximately lines 1620–1735 and 1810–1940). Register context: `docs/abti-issues.md` V889-02 entry.

Latest investigation: Read-only inspection of `data/experiments/V10.2/20261207_0855/episodes/20261207_0855_r01_01_off_line_off_line/trace.jsonl` around 0.6–7.6 s, retained screenshot `screenshots/000000112.jpg`, the corresponding 0848 Off Line startup trace, `data/experiments/F02-20261205-startup-repaired-r2/episodes/F02-20261205-startup-repaired-r2_r01_cavebots/trace.jsonl` around 0.35–0.95 s, and `harnesses/lifecycle.py` around `_confirm_pending_dispatch`, frame-order calculation, numeric HUD evaluation and final post-dispatch verification. Roadmap checked in `docs/roadmap.md`; no association for this corrective work is supported there.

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

Previously established: In the Off Line trace, lifecycle decisions at 2.0–2.2 s record `numeric_hud_gate ... active:true` and a source-grounded indicator supported by three increasing samples. The classifier then records `active evidence cannot verify the newer lifecycle dispatch` and returns `uncertain`. Observations are marked `capture_timestamp_uncertain:true`; the classifier’s positive-evidence path requires current, certain post-dispatch evidence. Later decisions repeat this pattern. Thus active-state evidence reaches the classifier, but is rejected at its final recency/dispatch verification gate. The trace also shows gameplay activity and score changes, but those evaluator-only scores are not valid agent evidence.

Latest investigation: In the Off Line trace, the startup Space dispatch is followed by source frames showing an increasing numeric HUD: 5 at frame 32, then 15 at frame 64 and 16 at frame 72. The lifecycle gate marks repeated increasing HUD evidence active at frames 32, 64 and 72, but appends “active evidence cannot verify the newer lifecycle dispatch” and does not transition to active. Retained frame 112 visibly shows the game playfield, player, green line, obstacles and score 5; the trace identifies it as an active-region numeric indicator. Thus fresh visual cues sufficient to recognize active play exist. The 0848 Off Line reference also has increasing numeric HUD readings, but no retained active lifecycle evidence. The F02 reference contains a Cavebots trace transitioning to active at 0.95 s based on fresh gameplay HUD text; that is positive evidence for a second game, but does not establish validation across all four affected games.

**Cause assessment**

Previously established: The runtime receives active numeric-HUD evidence, but the official frame-delivery timestamps are marked uncertain. The classifier consequently cannot establish that the evidence is current relative to newer lifecycle dispatches, and discards the active classification. This is a handoff/verification failure after the numeric-HUD gate, rather than failure to detect activity.

Latest investigation: For the supplied Off Line episode, the failure is in lifecycle confirmation after cue detection: frame-ordered, source-grounded increasing HUD evidence passes the numeric activity gate, but a later verification check rejects the active result as unable to verify a newer lifecycle dispatch. Uncertain wall-clock timestamps are present, but are not by themselves the blocker: the source-frame ordering and post-dispatch evidence are explicitly accepted by the numeric gate. The retained Cavebots trace shows that a separate fresh-HUD route can transition to active. The precise dispatch ordering that trips the final guard, and whether this is the only failure mode, remain unconfirmed.

**Confidence**

Previously established: High for the reported Off Line episode: the trace directly records both the `active:true` gate and the rejection reason. The exact impact across the other three games remains unconfirmed by this issue’s supplied trace.

Latest investigation: High that Off Line has valid visual active-play evidence and the lifecycle classifier rejects it after the numeric gate; medium on the exact final-guard trigger; low on prevalence across the four affected games.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The supplied evidence confirms a lifecycle confirmation gap in Off Line, while one retained Cavebots trace shows a working active-HUD path. It does not establish correction or validation across all four affected games. The authoritative roadmap does not support assigning this corrective work to a milestone or target version; this is an investigation proposal and does not change the persistent register.", "roadmap_milestone": "Unresolved", "severity": "critical", "target_version": "Unresolved"}

**Remaining uncertainties**

Previously established: The supplied evidence establishes the cause in this Off Line episode, but does not prove this is the only cause or quantify prevalence across the other three games. No correction was implemented or gameplay run performed; live acceptance remains pending.

Latest investigation: No gameplay was run and no files were changed. The retained V10.2 artifact covers only Off Line, while the older Cavebots reference has a different successful evidence path; matched four-game confirmation remains unavailable. The retained issue register still describes V8.8.9 corrective work with live validation pending.

**Proposed change**

Previously established: Preserve authoritative frame ordering when capture wall-clock certainty is unavailable: use episode/frame sequence to verify that source-grounded, repeated increasing HUD evidence follows the relevant dispatch and is not stale. Permit that evidence to confirm active state when the ordering and source observation are valid, while continuing to reject older evidence and current terminal/overlay states. Add trace evidence for which ordering basis accepted or rejected the confirmation.

Latest investigation: Use source frame ID and episode/game-time ordering to verify that positive active-play evidence follows the confirmed start dispatch. Ensure the final verification guard compares evidence with the relevant lifecycle dispatch and does not invalidate it because of a newer unrelated gameplay input. Accept converging visual cues such as an active-playfield transition, gameplay-specific entities or HUD, and repeated increasing numeric HUD readings across distinct post-dispatch frames. Preserve title, loading, overlay, failure and success precedence; trace the dispatch ID and ordering basis used for each decision.

**Regression test**

Previously established: Offline regression using a trace-shaped fixture with uncertain capture timestamps, an active numeric indicator across three distinct increasing source frames, and intervening dispatches: assert that valid post-dispatch frame-ordered evidence yields active; stale/pre-dispatch evidence remains unconfirmed; terminal or overlay evidence retains precedence. Then confirm the same behavior in a retained benchmark artifact without rerunning gameplay for this investigation.

Latest investigation: Offline regression cases should cover: (1) uncertain capture timestamps with distinct increasing source frames after a confirmed start dispatch transition to active; (2) evidence sourced before the start dispatch remains unconfirmed; (3) newer ordinary gameplay inputs do not invalidate already ordered post-start evidence; and (4) current terminal, loading or overlay evidence retains precedence. Replay retained traces without gameplay to verify the expected classifications for Off Line and Cavebots. A fresh four-game run is still required to establish cross-game validation.

**Acceptance criteria**

Previously established: For the affected run, lifecycle classification should accept trace-supported active evidence when its source-frame ordering is post-dispatch, without relying on uncertain wall-clock timestamps. In matched validation episodes, report active-state time above zero and uncertain/unknown lifecycle time below the configured 50% threshold; include trace evidence for each confirmation and ensure terminal/overlay precedence tests pass.

Latest investigation: In offline replay, the Off Line episode transitions to active on trace-supported post-dispatch evidence and the Cavebots reference retains its active transition; stale/pre-dispatch evidence remains unconfirmed and terminal/overlay precedence holds. For live acceptance, validate the transition in all four affected games and report per-game active-state time above zero and uncertain/unknown lifecycle time below the configured 50% threshold, with trace-linked confirmation evidence.

**Classification History**

```json
[
  {
    "fingerprint": "26e345e167b74e4db3c14e0292dba888dbbdf4326680cbf9cbf68dd505461c74",
    "evidence": "The current episode spent 46.2 of 59.4 observed seconds in uncertain/unknown lifecycle state (77.8%; E-01 WARNING). The issue register records this issue as unresolved after earlier runs; current evidence is a new observation, not confirmation that its correction works.",
    "source": "E-01; docs/abti-issues.md entry V889-02",
    "root_cause": "The supplied evidence establishes persistent uncertainty but does not identify the current runtime cause.",
    "category": "CAPABILITY_GAP",
    "severity": "critical"
  }
]
```

**Investigation History**

```json
[
  {
    "fingerprint": "b630c3fb668af1fb2b6299dcd4d4b79d7b12b90e71d6e1edabb4fd596b6754a2",
    "recorded_at": "2026-12-07T09:09:14Z",
    "result": {
      "status": "complete",
      "confirmed_evidence": "In the Off Line trace, lifecycle decisions at 2.0–2.2 s record `numeric_hud_gate ... active:true` and a source-grounded indicator supported by three increasing samples. The classifier then records `active evidence cannot verify the newer lifecycle dispatch` and returns `uncertain`. Observations are marked `capture_timestamp_uncertain:true`; the classifier’s positive-evidence path requires current, certain post-dispatch evidence. Later decisions repeat this pattern. Thus active-state evidence reaches the classifier, but is rejected at its final recency/dispatch verification gate. The trace also shows gameplay activity and score changes, but those evaluator-only scores are not valid agent evidence.",
      "root_cause": "The runtime receives active numeric-HUD evidence, but the official frame-delivery timestamps are marked uncertain. The classifier consequently cannot establish that the evidence is current relative to newer lifecycle dispatches, and discards the active classification. This is a handoff/verification failure after the numeric-HUD gate, rather than failure to detect activity.",
      "confidence": "High for the reported Off Line episode: the trace directly records both the `active:true` gate and the rejection reason. The exact impact across the other three games remains unconfirmed by this issue’s supplied trace.",
      "source": "Read-only inspection of `data/experiments/V10.2/20261207_0855/episodes/20261207_0855_r01_01_off_line_off_line/trace.jsonl` around 1.2–7.8 s and `harnesses/lifecycle.py` numeric-HUD and post-dispatch verification paths (approximately lines 1620–1735 and 1810–1940). Register context: `docs/abti-issues.md` V889-02 entry.",
      "correction": "Preserve authoritative frame ordering when capture wall-clock certainty is unavailable: use episode/frame sequence to verify that source-grounded, repeated increasing HUD evidence follows the relevant dispatch and is not stale. Permit that evidence to confirm active state when the ordering and source observation are valid, while continuing to reject older evidence and current terminal/overlay states. Add trace evidence for which ordering basis accepted or rejected the confirmation.",
      "test": "Offline regression using a trace-shaped fixture with uncertain capture timestamps, an active numeric indicator across three distinct increasing source frames, and intervening dispatches: assert that valid post-dispatch frame-ordered evidence yields active; stale/pre-dispatch evidence remains unconfirmed; terminal or overlay evidence retains precedence. Then confirm the same behavior in a retained benchmark artifact without rerunning gameplay for this investigation.",
      "acceptance": "For the affected run, lifecycle classification should accept trace-supported active evidence when its source-frame ordering is post-dispatch, without relying on uncertain wall-clock timestamps. In matched validation episodes, report active-state time above zero and uncertain/unknown lifecycle time below the configured 50% threshold; include trace evidence for each confirmation and ensure terminal/overlay precedence tests pass.",
      "updated_classification": {
        "category": "CAPABILITY_GAP",
        "severity": "critical",
        "functions": [
          "F2",
          "F7"
        ],
        "roadmap_milestone": "Unresolved",
        "target_version": "Unresolved",
        "blocks_progression": true,
        "justification": "Evidence confirms the V889-02 lifecycle gap persists, but the authoritative roadmap does not support assigning this corrective work to a new milestone or target version. V8.8.9 is historical corrective work whose gameplay validation remains pending; this investigation proposes no roadmap change."
      },
      "uncertainties": "The supplied evidence establishes the cause in this Off Line episode, but does not prove this is the only cause or quantify prevalence across the other three games. No correction was implemented or gameplay run performed; live acceptance remains pending."
    }
  }
]
```

### BENCH-03 — Tactical influence has no attributed outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

Off Line

**Evidence**

T-05 reports 137 recommendations, 54 changed CPU decisions, 99 dispatches, and zero outcomes. This duplicates the previously registered tactical outcome evidence gap V889-05 and is consolidated there.

**Source**

Supplied check T-05; consolidated under V889-05

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V12

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No outcome was attributed to tactical recommendation influence.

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

### V883-01 — Objective indicators do not produce validated measurements, attributed rewards, or learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games historically; current evidence is Off Line

**Evidence**

The current trace has no indicator discovery events and no objective reward events; all V82 reward pipeline checks report insufficient evidence, including zero measurements, rewards, and learning updates. Prior register evidence documents earlier discovery and response-path defects, with live verification still pending.

**Source**

Issue register; supplied checks V82-01 through V82-10

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**



**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The current run provides no end-to-end evidence that indicators are discovered, measured, attributed, and used for learning; it does not identify which pipeline stage explains the absence.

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

### V883-02 — Lifecycle evidence may fail to confirm active play across episodes

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line and cross-game runtime historically; current evidence is Off Line

**Evidence**

Current Off Line lifecycle remains uncertain for 77.78% of sampled time and records no active time. The supplied run does not establish whether stale cross-episode OCR contributed; earlier register evidence records that defect and says live validation remains pending.

**Source**

Issue register; supplied check E-01 and lifecycle metrics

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

Active-state confirmation remains unproven in live behavior; stale OCR was a previously observed defect, but is not demonstrated as the current cause.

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

### V886-01 — Objective progress is not demonstrated to influence candidate selection

**Category**

DEFECT

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

All games historically; current evidence is Off Line

**Evidence**

Current V82 checks show zero objective reward events and zero learning updates; the run therefore does not demonstrate objective reward availability or influence. The issue register records the selector correction as unit-tested but live reward influence unverified.

**Source**

Issue register; supplied checks V82-01 through V82-10

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.3

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No end-to-end objective reward evidence exists in this run, so objective-first candidate selection cannot be verified.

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

### V886-02 — Rejection eligibility effects in candidate scoring remain unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All games historically; current run has no rejection opportunities

**Evidence**

The current run recorded zero action rejections and E-03 reports zero cues; there is no live evidence of rejection penalties changing candidate selection. The register records centralized eligibility and scoring corrections with live effect unverified.

**Source**

Issue register; supplied check E-03 and per-game action_rejections

**Roadmap milestone**

V8.3

**Candidate future roadmap associations**



**Target version**

V8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No eligible live rejection event was observed to test the corrected scoring path.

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

### V886-03 — Visual change does not establish causal action and entity effects

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All games historically; current run is Off Line

**Evidence**

The issue register says the entity-effect learner was implemented but live traces had no confirmed action/entity relationships. Current checks provide one confirmed player identity observation, but no reported confirmed action/entity effect relationship or objective reward evidence.

**Source**

Issue register; supplied check S-02 and checks V82-01 through V82-10

**Roadmap milestone**

V10

**Candidate future roadmap associations**



**Target version**

V10

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied evidence does not establish repeated, uniquely dispatched action effects on tracked entities or objective progress.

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

### V887-01 — Objective indicator discovery and measurement do not reach reward learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All games historically; current evidence is Off Line

**Evidence**

The current trace records zero indicator discoveries and zero objective reward or learning events. Prior register evidence records an earlier indicator response-path correction, but live verification remains pending.

**Source**

Issue register; supplied checks V82-01 through V82-10

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**



**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The full discovery-to-measurement-to-attribution-to-learning path has not been demonstrated; the current evidence does not isolate the failing stage.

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

### V887-02 — Focused strategic requests may crowd out routine coaching

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

All games historically; current run is Off Line

**Evidence**

The register records low routine-coaching request share in an earlier run. The supplied current evidence does not report request-type shares or scheduler fairness outcomes, so persistence is not established or resolved.

**Source**

Issue register; current run evidence lacks request-type distribution

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V12

**Target version**

V8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Earlier request allocation favored focused strategic request types; current scheduler behavior is not shown in supplied evidence.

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

### V887-03 — Diagnostic responses may replace or expire persistent gameplay guidance

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All games historically; current run is Off Line

**Evidence**

The register records state-isolation test success but no attributable reward evidence for gameplay effectiveness. Current E-06 shows 0 of 102 applicable guidance events followed by attributed progress; this is temporal association evidence and does not establish causality.

**Source**

Previously established: Read-only inspection of data/experiments/V10.2/20261207_0855/episodes/20261207_0855_r01_01_off_line_off_line/trace.jsonl and frame-000000612.jpg; data/experiments/V9/20261206_local-score-validation2/episodes/20261206_local-score-validation2_r01_off_line/trace.jsonl; data/experiments/F02-20261205-startup-repaired-r2/episodes/F02-20261205-startup-repaired-r2_r01_cavebots/trace.jsonl; harnesses/hybrid.py proposal handling around diagnostic_types and lifecycle_recovery; tools/abti/checks.py E-06 association logic; docs/roadmap.md V8.2 and V8.8.7.

Latest investigation: Read-only inspection of data/experiments/V10.2/20261207_0855/episodes/20261207_0855_r01_01_off_line_off_line/trace.jsonl at the guidance influence and request/response intervals; relevant Off Line screenshots, including frame-000000612.jpg; harnesses/hybrid.py proposal handling around diagnostic_types; and docs/roadmap.md V8.2 and V8.8.7. No gameplay or tests were run.

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**



**Target version**

V8.7

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Previously established: In the V10.2 Off Line trace, actionable guidance from request 6fa67b99… was accepted and influenced candidate scores and selection at 30.6s. A lifecycle_recovery response completed at 36.6s; guidance influence events continued to reference the same request through at least 40.8s. Later, minimal_coaching request e412f7f3… supplied the guidance referenced from 49.1s onward. The trace contains no learning.objective_reward or reward.objective_event records. A screenshot at frame 612 visibly shows the score and player position on the green line, so progress is visually observable, but this episode does not demonstrate that the reward pipeline measured or attributed that change to an execution. The supplied V9 Off Line reference shows 158 guidance events and lifecycle, objective-understanding, and indicator-discovery responses; only the objective-understanding request ID appears among guidance events. The F02 Cavebots reference has no guidance events.

Latest investigation: In the V10.2 Off Line trace, actionable guidance from request 6fa67b99… was accepted and affected candidate scoring and action selection around 30.6–32.2s. After the lifecycle_recovery response, guidance influence events continued to cite that same request through at least 40.8s. Implementation in harnesses/hybrid.py routes objective_understanding, indicator_discovery, entity_discovery, mechanics_discovery, and rejection_investigation through a diagnostic branch that commits knowledge without replacing active guidance. Only an initial objective_understanding response may seed guidance when no proposal exists. Later minimal_coaching used request e412f7f3…; the inspected evidence does not establish whether its proposal intentionally replaced prior guidance. No learning.objective_reward or reward.objective_event records were emitted. Evaluator-only score samples and the screenshot-visible score change cannot establish agent-visible progress attribution.

**Cause assessment**

Previously established: The evidence separates two questions: durable guidance survived the lifecycle diagnostic response in the V10.2 episode, while objective progress attribution remains unconfirmed because no agent-visible attributed reward events were emitted. Evaluator score samples cannot establish gameplay-agent attribution. The episode also shows later minimal coaching using a new request ID, so it does not establish that guidance survives every type of response or replacement.

Latest investigation: The suspected replacement by diagnostic responses is not supported for lifecycle_recovery in the inspected episode, and the implementation explicitly protects active guidance for the listed diagnostic request types. The remaining gap is unverified progress measurement and attribution: the run has no agent-visible objective reward records, so it cannot establish whether fresh guidance associates with validated progress. Replacement semantics for later minimal_coaching remain unconfirmed.

**Confidence**

Previously established: Medium: the lifecycle-response persistence is directly supported by the trace and implementation; the progress-attribution cause remains undetermined. The single V10.2 Off Line episode cannot establish behavior across games or response types.

Latest investigation: Medium for lifecycle_recovery persistence and the implemented diagnostic protection; low for guidance replacement semantics outside those inspected paths and for progress effectiveness. One Off Line episode cannot confirm behavior across games or all response types.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F5", "F7", "F9"], "justification": "The inspected lifecycle response and implementation do not substantiate the alleged diagnostic-replacement defect. Agent-visible objective progress measurement and reward attribution remain unverified; the authoritative V8.2 roadmap milestone covers objective-aligned reward extraction and attribution. Keep the evidence gate blocking progression until measurable validation is available.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

Previously established: Incomplete because the V10.2 trace has no attributed objective reward records, and the references do not provide a controlled cross-response test of active-guidance persistence. V10.2 also shows later minimal coaching under a new request ID, whose replacement semantics were not established here. Memory note consulted: native engine score first, with evaluator state isolated from agent observations.

Latest investigation: Incomplete: no attributed objective reward events appear in the inspected episode, and the evidence does not settle whether later minimal_coaching intentionally replaced active guidance. The controlled evaluation needed to confirm fresh-guidance association with validated progress has not been run. This proposal does not alter the persistent issue register.

**Proposed change**

Previously established: Keep the current separation between diagnostic knowledge updates and active gameplay guidance. For the remaining gap, measure a stable agent-visible progress indicator such as Off Line’s visible score, preserve source observation IDs, and emit a progress event only when the visual change is valid and can be attributed to a recorded physical execution. Do not use evaluator-only score samples as agent-visible attribution evidence.

Latest investigation: Retain the diagnostic proposal-handling separation in harnesses/hybrid.py. In a controlled evaluation, measure a stable agent-visible progress indicator, preserve its source observation ID, and emit progress only when the change is visually valid and attributable to a recorded physical execution. Keep evaluator-only score data out of agent-visible attribution. Explicitly verify request IDs and active-guidance state across lifecycle diagnostics, other diagnostic types, and actionable coaching replacements.

**Regression test**

Previously established: No tests or gameplay were run, as requested. Static source inspection and bounded trace/screenshot inspection only.

Latest investigation: No tests or gameplay were run, as requested. This is a read-only trace, screenshot, implementation, and roadmap investigation.

**Acceptance criteria**

Previously established: In an authorized validation run, emit valid agent-visible progress measurements with source observation provenance and attribute eligible beneficial changes to recorded physical executions. For E-06, report the association rate over actionable guidance events with the configured 20-second horizon and make no causal claim. Require at least 3 valid progress-to-evaluator diagnostic pairs and directional agreement of at least 0.5 for the separate V82-10 offline alignment check. Confirm trace request IDs show lifecycle and other diagnostic responses preserve active guidance unless a validated actionable coaching proposal intentionally replaces it.

Latest investigation: In an authorized controlled evaluation, record valid progress measurements with source observation provenance and attribute eligible beneficial changes to recorded physical executions. Report E-06 association rate over applicable guidance events using its configured 20-second horizon, without causal claims. For the separate V82-10 offline alignment check, require at least 3 valid progress-to-evaluator diagnostic pairs and directional agreement of at least 0.5. Trace request IDs must show diagnostic responses preserve active guidance, while any replacement is attributable to an accepted actionable coaching proposal.

**Classification History**

```json
[
  {
    "fingerprint": "26e345e167b74e4db3c14e0292dba888dbbdf4326680cbf9cbf68dd505461c74",
    "evidence": "E-06 WARNING: 102 applicable guidance events were observed, with zero followed by attributable objective progress in the analysis window. The check explicitly describes temporal association only and makes no causal claim. The issue register records guidance effectiveness as unverified.",
    "source": "E-06; docs/abti-issues.md entry V887-03",
    "root_cause": "No objective progress was associated with guidance in this episode; evidence does not establish whether guidance was ineffective, progress measurement was unavailable, or the association window missed outcomes.",
    "category": "INVESTIGATION",
    "severity": "high"
  }
]
```

**Investigation History**

```json
[
  {
    "fingerprint": "fb02332f519e26700eb270d739f88f0b8f19dd092b5b7431ba443db4a0bc4a0f",
    "recorded_at": "2026-12-07T09:11:54Z",
    "result": {
      "status": "incomplete",
      "confirmed_evidence": "In the V10.2 Off Line trace, actionable guidance from request 6fa67b99… was accepted and influenced candidate scores and selection at 30.6s. A lifecycle_recovery response completed at 36.6s; guidance influence events continued to reference the same request through at least 40.8s. Later, minimal_coaching request e412f7f3… supplied the guidance referenced from 49.1s onward. The trace contains no learning.objective_reward or reward.objective_event records. A screenshot at frame 612 visibly shows the score and player position on the green line, so progress is visually observable, but this episode does not demonstrate that the reward pipeline measured or attributed that change to an execution. The supplied V9 Off Line reference shows 158 guidance events and lifecycle, objective-understanding, and indicator-discovery responses; only the objective-understanding request ID appears among guidance events. The F02 Cavebots reference has no guidance events.",
      "root_cause": "The evidence separates two questions: durable guidance survived the lifecycle diagnostic response in the V10.2 episode, while objective progress attribution remains unconfirmed because no agent-visible attributed reward events were emitted. Evaluator score samples cannot establish gameplay-agent attribution. The episode also shows later minimal coaching using a new request ID, so it does not establish that guidance survives every type of response or replacement.",
      "confidence": "Medium: the lifecycle-response persistence is directly supported by the trace and implementation; the progress-attribution cause remains undetermined. The single V10.2 Off Line episode cannot establish behavior across games or response types.",
      "source": "Read-only inspection of data/experiments/V10.2/20261207_0855/episodes/20261207_0855_r01_01_off_line_off_line/trace.jsonl and frame-000000612.jpg; data/experiments/V9/20261206_local-score-validation2/episodes/20261206_local-score-validation2_r01_off_line/trace.jsonl; data/experiments/F02-20261205-startup-repaired-r2/episodes/F02-20261205-startup-repaired-r2_r01_cavebots/trace.jsonl; harnesses/hybrid.py proposal handling around diagnostic_types and lifecycle_recovery; tools/abti/checks.py E-06 association logic; docs/roadmap.md V8.2 and V8.8.7.",
      "correction": "Keep the current separation between diagnostic knowledge updates and active gameplay guidance. For the remaining gap, measure a stable agent-visible progress indicator such as Off Line’s visible score, preserve source observation IDs, and emit a progress event only when the visual change is valid and can be attributed to a recorded physical execution. Do not use evaluator-only score samples as agent-visible attribution evidence.",
      "test": "No tests or gameplay were run, as requested. Static source inspection and bounded trace/screenshot inspection only.",
      "acceptance": "In an authorized validation run, emit valid agent-visible progress measurements with source observation provenance and attribute eligible beneficial changes to recorded physical executions. For E-06, report the association rate over actionable guidance events with the configured 20-second horizon and make no causal claim. Require at least 3 valid progress-to-evaluator diagnostic pairs and directional agreement of at least 0.5 for the separate V82-10 offline alignment check. Confirm trace request IDs show lifecycle and other diagnostic responses preserve active guidance unless a validated actionable coaching proposal intentionally replaces it.",
      "updated_classification": {
        "category": "CAPABILITY_GAP",
        "severity": "high",
        "functions": [
          "F5",
          "F7",
          "F9"
        ],
        "roadmap_milestone": "V8.2",
        "target_version": "V8.2",
        "blocks_progression": true,
        "justification": "The current episode supports persistence through lifecycle recovery, so it does not confirm the original replacement/expiry defect. Progress measurement and execution attribution remain unverified; V8.2 is the authoritative roadmap milestone for agent-visible objective progress and reward attribution. The progression block remains for this unresolved evidence gate."
      },
      "uncertainties": "Incomplete because the V10.2 trace has no attributed objective reward records, and the references do not provide a controlled cross-response test of active-guidance persistence. V10.2 also shows later minimal coaching under a new request ID, whose replacement semantics were not established here. Memory note consulted: native engine score first, with evaluator state isolated from agent observations.\n"
    }
  }
]
```

### V887-04 — Strategic objective and actionable guidance initialize too slowly

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All games historically; current evidence is Off Line

**Evidence**

Current E-05 reports a 10.04-second objective request delay, 30.23-second validated objective delay, and 30.23-second actionable guidance delay, above the listed 2-, 15-, and 20-second targets. The objective was first recorded at 30.43 seconds.

**Source**

Issue register; supplied checks E-04 and E-05

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V12

**Target version**

V8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Strategic initialization and validated actionable guidance arrive after the supplied timing targets.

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

**Classification History**

```json
[
  {
    "fingerprint": "26e345e167b74e4db3c14e0292dba888dbbdf4326680cbf9cbf68dd505461c74",
    "evidence": "E-05 WARNING: objective request began 10.04 seconds after the request baseline; validated objective and actionable guidance arrived at about 30.23 seconds, exceeding the recorded 2-second request, 15-second objective, and 20-second guidance targets. The issue register already records slow initialization as unresolved.",
    "source": "E-05; docs/abti-issues.md entry V887-04",
    "root_cause": "Initialization is delayed in this episode; the supplied evidence does not isolate the responsible scheduling or inference component.",
    "category": "DEFECT",
    "severity": "high"
  }
]
```

### V889-03 — Objective indicators receive no measurements or rewards

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games historically; current evidence is Off Line

**Evidence**

Current run records zero indicator discovery events, zero measurements, zero objective rewards, and zero learning updates. Earlier indicator-specific fresh-anchor changes were unit-tested but end-to-end attribution remained live-unverified.

**Source**

Issue register; supplied checks V82-01 through V82-10

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**



**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No current trace evidence demonstrates indicator extraction or downstream reward attribution; the failing pipeline stage is not isolated.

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

**Classification History**

```json
[
  {
    "fingerprint": "26e345e167b74e4db3c14e0292dba888dbbdf4326680cbf9cbf68dd505461c74",
    "evidence": "V82-01 WARNING reports zero indicator discovery events (0/0 valid discoveries); V82-02–V82-10 have insufficient evidence, including no measurements, rewards, attribution, or learning updates. The issue register records indicator measurement and end-to-end reward attribution as unresolved.",
    "source": "V82-01–V82-10; docs/abti-issues.md entries V889-03 and V883-01",
    "root_cause": "This run provides no indicator discovery or downstream reward evidence. It cannot distinguish an absent opportunity from a discovery or extraction failure.",
    "category": "CAPABILITY_GAP",
    "severity": "high"
  }
]
```

### V889-04 — Action opportunity, tactical influence, and cancellation accounting require continued validation

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

All four games historically; current evidence is Off Line

**Evidence**

The register records full-trace opportunity and tactical influence source corrections, plus an action persistence check. Current R-12 reports zero accounting faults and R-13 reports no excessive cancellation. T-05 nevertheless reports 54 changed CPU decisions and 99 dispatches but zero attributed tactical outcomes; tactical influence is not validated as beneficial.

**Source**

Issue register; supplied checks R-12, R-13, and T-05

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.7, V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Accounting checks pass in this run, but tactical recommendations have no attributed outcome evidence; earlier historical Cavebots result-side errors remain unreconciled.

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

**Classification History**

```json
[
  {
    "fingerprint": "26e345e167b74e4db3c14e0292dba888dbbdf4326680cbf9cbf68dd505461c74",
    "evidence": "R-07 WARNING: five requests but four responses; request 24a3b1aaf893498abe79ef36ee66f31e has no response or inference terminal. Evidence points to an event at 51.0 gameplay seconds, and the check reports no expected episode-end pending request. This is related to the register's unresolved full-trace lifecycle accounting issue, but the evidence does not establish the cause or that it is the same defect.",
    "source": "R-07; docs/abti-issues.md entry V889-04",
    "root_cause": "A request lifecycle is unmatched in the trace; the supplied evidence does not explain whether the request was cancelled, lost, or omitted from trace reporting.",
    "category": "DEFECT",
    "severity": "medium"
  }
]
```

### V889-05 — Tactical recommendations lack attributed outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games historically; current evidence is Off Line

**Evidence**

Current T-05 reports 137 recommendations, 54 changed CPU decisions, 99 dispatches, and zero attributed outcomes. The recommendation flow ran without inference errors, and T-04 reports successful requests, but this does not establish gameplay benefit.

**Source**

Issue register; supplied checks T-04 and T-05

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V12

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The trace lacks attributable outcomes after tactical recommendations influence decisions and dispatches.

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

**Classification History**

```json
[
  {
    "fingerprint": "26e345e167b74e4db3c14e0292dba888dbbdf4326680cbf9cbf68dd505461c74",
    "evidence": "T-05 WARNING: recommendations were selected and dispatched, and 54 changed CPU selections were recorded, but there were zero attributed outcomes. The issue register records tactical outcome effectiveness as pending live evidence.",
    "source": "T-05; docs/abti-issues.md entry V889-05",
    "root_cause": "Outcome attribution is absent from this run; the supplied evidence does not determine whether the recommendations helped or harmed gameplay.",
    "category": "CAPABILITY_GAP",
    "severity": "high"
  }
]
```

### BENCH-01 — Benchmark configuration does not match the standard four-game profile

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F8

**Affected games**

Off Line only

**Evidence**

B-01 fails because the run configured one game, Off Line, while the declared standard profile expects Asteroid Capitalist, Blarglike, Cavebots, and Off Line. The run is a custom one-game subset of 60 seconds, so its aggregate is not a standard version benchmark.

**Source**

Supplied check B-01 and run configuration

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

The run used a custom subset and duration rather than the standard benchmark profile.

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

### V883-05 — Persistent rejection cues lack live deduplication and penalty validation

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F4, F9

**Affected games**

Cavebots; current run recorded no rejection opportunities

**Evidence**

The register records an offline cue/dispatch deduplication correction but no fresh runtime onset confirming the expected penalty and changed next selection. Current E-03 has zero cues and zero eligible attribution evidence.

**Source**

Issue register; supplied check E-03 and per-game action_rejections

**Roadmap milestone**

V8.3

**Candidate future roadmap associations**



**Target version**

V8.3

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No live cue-onset event was available to validate the corrected attribution and penalty chain.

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

### V81-06 — Recognized rejection cues lack demonstrated target-specific selection effect

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots historically; current run recorded no action rejections

**Evidence**

The register reports historical rejection matches without penalties and subsequent offline attribution corrections. The current run recorded zero action rejections and the corresponding ABTI attribution check had no eligible opportunities.

**Source**

Issue register; supplied per-game action_rejections and check E-03

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.3

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Live cue-onset-to-penalty-to-selection behavior has not been observed; historical absence had multiple possible causes.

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

### V883-04 — Cavebots decision-boundary cause and performance remain unresolved

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots; current run is Off Line only

**Evidence**

Earlier traces attributed missed boundaries to recognition and CPU selection, with targeted recognition optimizations but no measured runtime reduction. The current run recorded zero missed boundaries and cannot validate the Cavebots issue.

**Source**

Issue register; supplied check R-04 and game configuration

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Historical phase attribution exists, but the relative cost and effect of the corrections remain unmeasured in compatible Cavebots runs.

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

### BENCH-02 — One inference request has no recorded terminal event

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F8

**Affected games**

Off Line

**Evidence**

R-07 reports five requests and four responses, with one request lacking a response or inference terminal. The unmatched request occurred at 51.0 seconds; the run otherwise reports zero inference failures and no decision timeouts.

**Source**

Supplied check R-07 and trace evidence event e0796f8f54184e668b1cd0dd713a79cb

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

The trace does not identify why the fifth request lacks a terminal event.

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

### V81-02 — Decision boundary overruns and latency attribution

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots, Asteroid Capitalist; latest run was Off Line only

**Evidence**

Current run recorded no missed decision boundaries. Earlier evidence attributed missed boundaries to recognition and CPU selection, but did not establish a runtime reduction; this single-game, 60-second run does not resolve prior observations.

**Source**

Issue register; supplied benchmark checks R-04 and run configuration

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Previously observed recognition and CPU selection costs; their current impact is not established.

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

### V81-03 — Historical score regressions remain unexplained

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Cavebots; current run covers only Off Line

**Evidence**

The register records earlier score drops for Asteroid Capitalist and Cavebots. The current Off Line-only run has no compatible reference, and its comparison references are classified invalid.

**Source**

Issue register; supplied benchmark checks B-04 and references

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

Not established; prior evidence requires matched trace-level comparison.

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
