# Improvements

**Counts by category**

CAPABILITY_GAP (5), DEFECT (4), INVESTIGATION (8)

**Counts by severity**

critical (2), high (10), medium (5)

**Counts by target version**

Unresolved (3), V10 (1), V8.1 (4), V8.2 (1), V8.8.3 (2), V8.8.7 (3), V8.8.9 (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle state remains uncertain during apparent gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Off Line; prior evidence also covers Asteroid Capitalist, Blarglike, and Cavebots

**Evidence**

Current E-01 reports Off Line uncertain/unknown for 47.4 of 59.4 lifecycle seconds (79.8%). Per-game lifecycle state is title 20.2%, uncertain 79.8%; active gameplay time is 0. Prior register findings include missing active confirmation and recovery exhaustion; later corrections remain live-unverified.

**Source**

Read-only inspection of the Off Line trace and retained frame-48 screenshot, `harnesses/lifecycle.py` lifecycle evidence checks, `harnesses/hybrid.py` source-recognition handling, and the V8.1 roadmap entry. No gameplay was run and no files were changed.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.3

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the Off Line trace, observations are explicitly marked `capture_timestamp_uncertain: true` with source `official_gga_frame_delivery`. OCR nevertheless recognized a numeric indicator on source frame 48; its retained screenshot shows the player, playfield, and score display. At that time the lifecycle remained uncertain. The screenshot and OCR event establish visible gameplay evidence, while the evaluator-only score progression is excluded from the gameplay evidence assessment.

**Cause assessment**

The lifecycle evidence is tied to the correct source observation and frame, but its acceptance path relies on certain monotonic capture timestamps. Because this runtime marks those timestamps uncertain, source-grounded numeric HUD evidence cannot establish a fresh active state. Frame ordering and episode/scene identity are available, but are not used as an equivalent freshness proof for this evidence path.

**Confidence**

High that uncertain capture timestamps prevent the observed numeric indicator from confirming active play in this episode. Moderate that this is the sole cause of the episode-wide uncertainty; this read-only investigation did not validate every lifecycle transition or confirm the correction in gameplay.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The trace and source screenshot expose a concrete gap in lifecycle freshness handling for official frames whose monotonic capture timestamps are uncertain. V8.1 explicitly covers visual lifecycle management and remains the authoritative blocker association; V8.8.3 is not supported as the issue’s milestone by the roadmap evidence provided.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The mechanism for treating official frame order as sufficient freshness for this numeric-indicator path is not confirmed by a regression replay or a valid gameplay benchmark. This is an investigation proposal only and does not update the persistent issue register.

**Proposed change**

For source-grounded lifecycle evidence, accept official frame/game-time ordering as a freshness proof when monotonic capture time is uncertain, provided source frame and observation identity, episode, and scene match; the evidence follows the confirmed dispatch and is within a bounded frame/time window. Use repeated consistent numeric HUD or other explicit gameplay evidence to confirm active state, while retaining stronger title, loading, overlay, and terminal evidence precedence. Keep evaluator-only score data out of this decision.

**Regression test**

Offline regression cases should use uncertain monotonic timestamps with ordered official frame IDs: a source-grounded numeric HUD after a confirmed start dispatch must resolve to active; stale, cross-episode, cross-scene, pre-dispatch, and conflicting title/terminal evidence must not. Validate against the retained Off Line frame-48 evidence and nearby title/restart evidence without treating evaluator scores as agent evidence.

**Acceptance criteria**

In the next valid four-game benchmark, Off Line source-grounded post-dispatch gameplay evidence must produce a traced active transition, with positive active time and no prolonged uncertain state while the playable screen is visible. Existing acceptance also requires bounded recovery when applicable and ordinary CPU decisions under uncertainty. The provided run alone cannot establish benchmark acceptance.

### V889-01 — CPU trial cancellation regression remains pending live confirmation

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

All four games in historical evidence; current Off Line run

**Evidence**

Current R-13 reports 32 completed terminal executions and zero cancelled fraction; R-12 reports 32 completed programs and no accounting faults. This is favorable Off Line evidence, but does not validate all prior games. The register records historical stagnation-driven trial endings and near-total cancellation in V8.8.8 traces; correction was unit-tested and live confirmation pending.

**Source**

Current checks R-12 and R-13; issue register V889-01

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V12

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

timed_out

**Confirmed evidence**

Unavailable

**Cause assessment**

The prior cancellation behavior was corrected in code, but only one custom Off Line run provides current runtime evidence.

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

### V10-01 — Spatial identity evidence is too sparse to establish player tracking accuracy

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F3, F8

**Affected games**

Off Line

**Evidence**

S-01 passes timing and public-observation provenance, while S-02 reports only one confirmed identity observation. S-02 explicitly says accuracy requires annotated fixtures; the check does not establish tracking accuracy. The run has no supplied evidence of navigation-path production or held-out transfer.

**Source**

Current checks S-01 and S-02; roadmap V10 acceptance status

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V11

**Target version**

V10

**Blocks progression**

True

**Investigation status**

failed

**Confirmed evidence**

Unavailable

**Cause assessment**

Runtime evidence confirms spatial updates and one identity observation, but lacks annotated accuracy evidence and cross-game evaluation.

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

### V883-01 — Objective indicator discovery, measurement, reward attribution, and learning remain unvalidated

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Off Line; prior register scope is all four games

**Evidence**

Current V82-01 reports zero discoveries from zero discovery events. V82-02 through V82-09 have no measurements or eligible records; V82-10 has zero objective/reward pairs. The current run therefore does not establish a broken stage, but confirms the end-to-end capability was not exercised. Earlier register entries report zero valid measurements, attributed rewards, and CPU updates.

**Source**

data/experiments/V10.2/20261207_0818/episodes/20261207_0818_r01_01_off_line_off_line/trace.jsonl (objective provisional at sequence 4; objective routing at sequence 634; objective commit at sequences 1969–1979; no indicator/reward/learning events); supplied episode metrics; harnesses/rewards.py (ObjectiveRewardEngine); harnesses/hybrid.py (registration, observation, attribution and learning integration); docs/roadmap.md (V8.2 objective-aligned reward extraction and acceptance).

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.8.7

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the supplied 60-second Off Line trace, the agent had a provisional objective at 0.4s, but validated objective understanding committed only at 31.01s. The trace contains no indicator discovery or registration, measurement, objective reward, attribution, or objective-reward learning event. The only routed objective-understanding request began at 10.4s; its routing record shows indicator_attempts=0. The agent remained in lifecycle uncertainty for 47.4s according to the supplied metrics. Objective reward extraction, attribution and learning stages exist in harnesses/rewards.py and harnesses/hybrid.py, but this episode did not exercise them end to end.

**Cause assessment**

For this episode, the objective model arrived late and no indicator-discovery attempt was routed, leaving no input to downstream extraction, reward attribution or learning. The evidence points to an opportunity/scheduling gap in this run, not a demonstrated defect in any downstream stage. Whether another benchmark episode can complete the full path is unconfirmed.

**Confidence**

High that the supplied episode did not exercise the path; low on whether the full runtime path can succeed in another episode.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F1", "F2", "F8", "F9"], "justification": "The authoritative roadmap assigns objective indicator discovery, measurement, attribution and optional CPU learning to V8.2. The supplied run confirms non-exercise, not a broken implementation stage; retaining the progression block reflects the unresolved end-to-end acceptance gate.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The supplied trace and screenshots do not confirm whether the full path succeeds when indicator discovery is actually attempted. The run is only 60 seconds and its objective model was committed at 31 seconds; no conclusion is drawn about the other three games or the four-game benchmark.

**Proposed change**

For the next authorized validation, ensure the strategic scheduler routes indicator discovery promptly after objective commitment and records any skip reason when it does not. Preserve request-to-registration provenance, then verify each transition through measurement, dispatch-backed reward attribution and exactly one applied CPU update. Do not infer successful operation from configuration or objective registration alone.

**Regression test**

Read-only checks of the supplied trace confirm zero routed indicator-discovery requests and zero events at every later stage. No gameplay was run. End-to-end confirmation requires a future benchmark episode with trace evidence for a valid objective-linked indicator registration, valid measurement, reward attributed to a physical execution, and a corresponding applied learning update.

**Acceptance criteria**

In an authorized benchmark episode, trace one objective-linked indicator through valid registration and measurement, a reward attributed to an eligible physical dispatch, and exactly one applied CPU learning update referencing that reward. ABTI checks V82-01 through V82-07 must report valid evidence rather than zero opportunities or insufficient evidence; evaluator-only score data must remain absent from runtime reward inputs.

### V883-02 — Stale lifecycle OCR across episodes remains a historical open validation item

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line; cross-game runtime

**Evidence**

The current E-01 lifecycle uncertainty is substantial, but the supplied evidence does not identify stale OCR or cross-episode evidence reuse. The register records a correction for source freshness and episode checks, with live validation pending.

**Source**

Issue register V883-02; current check E-01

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

The historical stale-evidence defect was corrected offline, but cross-episode runtime behavior has not been established by this run.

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

### V887-04 — Strategic objective and actionable guidance initialization is slow

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Off Line

**Evidence**

E-05 reports objective request delay 10.03 seconds, validated objective delay 30.81 seconds, and actionable guidance delay 30.81 seconds against targets of 2, 15, and 20 seconds. E-04 reports first committed objective at 31.01 seconds.

**Source**

Current checks E-04 and E-05; issue register V887-04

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

Strategic initialization and validation do not meet the recorded latency targets in this episode.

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
    "fingerprint": "63dfaba9ebd646b9002f8dc642b7bd9556ed3fd95ca05baa23e728debb14ffea",
    "evidence": "The objective request began 10.03 seconds after the first observation; validated objective and actionable guidance arrived at 30.81 seconds. The recorded targets are 2, 15, and 20 seconds. E-05 warns.",
    "source": "Run 20261207_0818, E-05; issue register V887-04",
    "root_cause": "Strategic initialization exceeded the recorded request, objective, and guidance timing targets; the evidence does not isolate the cause.",
    "category": "DEFECT",
    "severity": "high"
  }
]
```

### V889-03 — Objective indicator measurement and reward attribution lack end-to-end evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Off Line; prior register scope is all four games

**Evidence**

Current V82 checks report no indicator events, measurements, reward events, or learning updates. The run cannot validate the prior V8.8.9 indicator-specific fresh-anchor correction. Consolidates the related open objective measurement findings V883-01 and V887-01.

**Source**

Current checks V82-01 through V82-10; issue register V883-01, V887-01, and V889-03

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

No end-to-end objective measurement and reward chain was exercised in the supplied run; the run does not isolate which stage would fail when exercised.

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
    "fingerprint": "63dfaba9ebd646b9002f8dc642b7bd9556ed3fd95ca05baa23e728debb14ffea",
    "evidence": "V82-01 warns with zero indicator discoveries; V82-02 through V82-10 have insufficient evidence, including zero reward records and learning updates. The run therefore provides no evidence of measurement, reward attribution, or learning.",
    "source": "Run 20261207_0818, V82-01–V82-10; issue register V889-03, V887-01, and V886-01",
    "root_cause": "The objective indicator-to-measurement-to-reward pipeline produced no observable records in this run; the supplied evidence does not identify the failing stage.",
    "category": "DEFECT",
    "severity": "high"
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

Off Line

**Evidence**

T-04 reports 131 successful tactical requests and T-05 reports 130 recommendations, 74 selected, 29 changed CPU decisions, and 109 dispatched; however, attributed outcomes are zero. This establishes tactical influence and dispatch but not benefit. Prior register evidence likewise had no attributed tactical outcomes.

**Source**

Current checks T-04 and T-05; issue register V889-05

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.8, V12

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The trace contains no attributed outcome evidence following tactical dispatches.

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
    "fingerprint": "63dfaba9ebd646b9002f8dc642b7bd9556ed3fd95ca05baa23e728debb14ffea",
    "evidence": "T-05 records 130 recommendations, 109 dispatches, and zero outcomes. Recommendations changed 29 CPU decisions, but no beneficial or adverse outcome attribution is available. T-04 shows successful requests and capture-to-arbitration p95 of 0.808 seconds.",
    "source": "Run 20261207_0818, T-04/T-05; issue register V889-05",
    "root_cause": "The trace records recommendation influence and dispatch but no attributed outcome evidence.",
    "category": "CAPABILITY_GAP",
    "severity": "high"
  }
]
```

### B-01 — Custom single-game run does not match declared four-game benchmark profile

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F8

**Affected games**

Off Line

**Evidence**

B-01 fails because the run contains only Off Line while the declared profile expects Asteroid Capitalist, Blarglike, Cavebots, and Off Line. The run is complete for its configured subset, but it is not a standard four-game benchmark.

**Source**

20261207_0818 ABTI evidence: run config and check B-01

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V10

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

not_required

**Confirmed evidence**

Unavailable

**Cause assessment**

The run used a custom one-game subset while carrying benchmark version V10.2; that profile label is not an authoritative roadmap milestone.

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

### V81-06 — Rejection cue attribution and target-specific penalties remain unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots; no qualifying cue opportunity in current Off Line run

**Evidence**

The current run records zero action rejections and E-03 has zero rejection cues, so it provides no new opportunity to verify attribution or penalty behavior. The register says historical Cavebots cues were not reliably attributed and no fresh runtime onset has confirmed the expected target penalty and changed next CPU choice.

**Source**

Current E-03 and per-game action_rejections; issue register V81-06 and V883-05

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.6

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Fresh uniquely attributable rejection onset and subsequent selection evidence are still absent.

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

### V883-04 — Cavebots missed-boundary cause and optimization effectiveness remain unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots; no Cavebots episode in current run

**Evidence**

Current R-04 records zero misses, but only Off Line was run. Historical V8.8.5 evidence identified recognition and CPU-selection costs; optimization effectiveness remains unmeasured in Cavebots.

**Source**

Issue register V883-04 and V8.8.5 run 20261203_2048 follow-up; current R-04

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V12

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No later Cavebots timing evidence tests whether the identified costs or targeted optimizations persist.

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

### V887-02 — Routine strategic coaching receives little request share

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

All games in prior evidence; current run is Off Line

**Evidence**

The current run has five model calls and E-05 shows a 10.03-second delay to objective request, 30.81 seconds to validated objective, and 30.81 seconds to actionable guidance. It does not report request-category distribution. Prior register evidence found routine coaching was only 4 of 87 requests despite fairness slots.

**Source**

Current E-05 and run metrics; issue register V887-02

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

The current evidence shows delayed strategic initialization but does not establish whether focused requests still dominate routine coaching.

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

### V887-03 — Persistent guidance has no demonstrated objective-progress effect

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

Off Line

**Evidence**

E-06 reports 89 applicable guidance events, zero guidance-followed-by-attributed-progress associations, and zero of 32 sampled associations with objective progress events. The check explicitly describes temporal association only, not causality. Historical register evidence also leaves guidance effectiveness unverified.

**Source**

Current check E-06; issue register V887-03

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.2, V12

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No attributable objective-progress outcome was observed after applicable guidance, so effective influence cannot be established.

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
    "fingerprint": "63dfaba9ebd646b9002f8dc642b7bd9556ed3fd95ca05baa23e728debb14ffea",
    "evidence": "E-06 reports 89 applicable guidance events and zero followed by attributed progress. It explicitly describes temporal association only; no causal conclusion is supported. Indicator and reward evidence is absent in the same run.",
    "source": "Run 20261207_0818, E-06 and V82-05; issue register V887-03",
    "root_cause": "No attributable objective-progress events were available to assess guidance effectiveness.",
    "category": "INVESTIGATION",
    "severity": "high"
  }
]
```

### V10-02 — Low Off Line score is not a valid profile comparison

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F8

**Affected games**

Off Line

**Evidence**

The run scored 0.058899. The reference 20261207_0810 scored 0.079385, but ABTI marks it incompatible and classifies the comparison invalid because current and reference tactical operation differ. The other reference also has no matching Off Line episode. B-01 confirms the current run is a custom subset.

**Source**

Current run metrics, references, checks B-01 and B-04

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V10, V12

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No compatible reference exists in the supplied evidence; the apparent score delta cannot establish a regression or roadmap acceptance result.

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
    "fingerprint": "63dfaba9ebd646b9002f8dc642b7bd9556ed3fd95ca05baa23e728debb14ffea",
    "evidence": "S-01 passes update timing and public-observation provenance, while explicitly stating that visual accuracy is not established. S-02 records one confirmed player-identity observation and says accuracy requires annotated fixtures. This single-game, 60-second custom subset is not a standard version benchmark.",
    "source": "Run 20261207_0818, S-01/S-02 and benchmark configuration",
    "root_cause": "The supplied evidence validates update execution and provenance but does not measure spatial accuracy or gameplay contribution.",
    "category": "INVESTIGATION",
    "severity": "medium"
  }
]
```

### V81-02 — Decision boundary overruns and recognition or CPU-selection latency remain unresolved

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots; previously Asteroid Capitalist

**Evidence**

The supplied run reports zero missed decision boundaries, so it does not reproduce the prior finding. The register records prior Cavebots and Asteroid Capitalist overruns; separate 20261203_2048 analysis attributed 79 Cavebots misses to recognition (46), CPU selection (31), and overlaps (2), with corrective optimizations not yet measured in a new run.

**Source**

Issue register V81-02 and V8.8.5 run 20261203_2048 follow-up; current R-04

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V12

**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Prior overruns had multiple phase causes; the supplied current run does not establish whether the earlier corrections reduce them under the affected workload.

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

### V81-03 — Historical score regressions lack a confirmed behavioral cause

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist; Cavebots

**Evidence**

The register records regressions against V8.0-corrected (Asteroid Capitalist 640 to 300; Cavebots 223 to 165). The current Off Line-only result cannot confirm or update those findings.

**Source**

Issue register V81-03

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V12

**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No matched trace-level comparison established which behavioral differences caused the historical score changes.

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

### V889-04 — Benchmark configuration and trace accounting defects are not reproduced in this run

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F8

**Affected games**

Off Line

**Evidence**

Current T-01 through T-03 and R-12 pass: trace schema and sequence are valid, no dropped events are reported, and action accounting has zero faults. Current B-01 does fail because the configured game subset differs from the declared profile. The register's historical Cavebots result-side error reconciliation remains unresolved and is not exercised here.

**Source**

Current checks B-01, T-01 through T-03, R-12; issue register V889-04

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

The current run supports correct trace and action accounting for Off Line but cannot settle historical Cavebots error reconciliation; profile mismatch is independently confirmed by B-01.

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
