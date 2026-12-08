# Improvements

**Counts by category**

CAPABILITY_GAP (3), DEFECT (4), INVESTIGATION (3)

**Counts by severity**

critical (1), high (5), medium (4)

**Counts by target version**

Unresolved (1), V8.1 (1), V8.8.3 (2), V8.8.6 (1), V8.8.7 (1), V8.8.9 (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V889-02 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games; current evidence in asteroid_capitalist and cavebots

**Evidence**

E-01 reports lifecycle uncertainty of 39.9% in asteroid_capitalist and 80.95% in cavebots; F1-01 records no committed objective in cavebots. Cavebots has only 0.8 s active gameplay and three of 4.2 s uncertain/unknown. Earlier V8.8.9 evidence also recorded zero active lifecycle time.

**Source**

Current run checks E-01, F1-01 and per_game.lifecycle_state_percent; issue register V889-02 and roadmap V8.8.9/V10 history

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V10

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Positive lifecycle confirmation is not reliably established from the available visual evidence; current data does not isolate a specific runtime cause.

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
    "fingerprint": "e5f77e5125940f6b9f4d680d0530994fe6b0a5f11bd43a19bf3bab43ab19d031",
    "evidence": "The two recorded episodes spent 39.9% and 80.95% of sampled lifecycle time uncertain; Cavebots had only 0.8 seconds active gameplay. The register records the V8.8.9 correction as unit-tested with live validation pending. Current run lifecycle confirmation remains absent.",
    "source": "Checks E-01, R-11, per_game lifecycle_state_percent; issue register V889-02",
    "root_cause": "Positive active gameplay evidence was not recognized in these episodes; the supplied evidence does not isolate the precise cause.",
    "category": "CAPABILITY_GAP",
    "severity": "high"
  },
  {
    "fingerprint": "f3159630e41e3e16977800bd622be14f49862f1020a23a1e70e37c9032d1a308",
    "evidence": "Recorded decisions in both episodes report lifecycle state uncertain with confidence 0.2 and no positive gameplay or lifecycle evidence. The current run records active gameplay for only 25.0 seconds in Asteroid Capitalist and 0.8 seconds in Cavebots, while uncertainty occupies 39.9% and 80.95% of lifecycle samples respectively.",
    "source": "Current checks F1-01, E-01 and per_game lifecycle summaries; component decision traces",
    "root_cause": "The provided evidence does not identify why post-input visual activity failed to confirm active lifecycle state.",
    "category": "CAPABILITY_GAP",
    "severity": "high"
  }
]
```

### V883-01 — Objective and indicator discovery does not produce validated measurements or reward learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games; current evidence in cavebots and asteroid_capitalist

**Evidence**

F1-01 reports no committed primary objective for cavebots; V82-01 through V82-10 have no valid indicator measurements, reward events, attributed rewards, learning updates, or offline alignment pairs. E-04 lacks sufficient evidence for objective initialization latency. E-06 reports zero guidance-followed attributable progress among 83 applicable guidance events, while explicitly interpreting temporal links as association only.

**Source**

Current run checks F1-01, E-04, E-06 and V82-01–V82-10; issue register V883-01, V887-01 and V889-03; roadmap V8.2/V8.8.9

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

The expected objective-to-indicator-to-measurement-to-attributed-reward chain is not evidenced in this run. The evidence does not establish which pipeline stage is the current cause.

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

### V889-01 — CPU action trials continue despite repeated stagnation

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F9

**Affected games**

asteroid_capitalist and cavebots

**Evidence**

Action trials are repeatedly labelled stagnated while the controller continues the same candidate and dispatches further inputs. In asteroid_capitalist, candidate action:e6b8a9f3941bb9e6 continues ArrowLeft through observations 44–60 with visual change about 0.001 and no objective progress. In cavebots, ArrowDown continues through observations 16–20 with zero changed pixels and near-zero frame difference. The current trace records continuing trials rather than the historical cancellation totals.

**Source**

Current component_decision_windows and linked events; issue register V889-01; roadmap V8.8.9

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

The observed feedback of stagnation does not promptly replace or terminate the ineffective action trial in these windows.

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
    "fingerprint": "e5f77e5125940f6b9f4d680d0530994fe6b0a5f11bd43a19bf3bab43ab19d031",
    "evidence": "The register documents historical 5,984 stagnation-driven trial ends and 5,955/5,971 execution cancellations, corrected in code with live confirmation pending. Current sampled windows still show repeated stagnation during ArrowLeft trials in Asteroid Capitalist and ArrowDown trials in Cavebots; action executions generally complete, but screenshots and objective outcomes are unavailable, so this does not prove recurrence of the same cancellation defect.",
    "source": "Current component decision windows; issue register V889-01",
    "root_cause": "Current windows show repeated low-change trials but do not establish whether the historical cancellation path recurred; semantic effect is unresolved without frames or outcomes.",
    "category": "DEFECT",
    "severity": "critical"
  },
  {
    "fingerprint": "f3159630e41e3e16977800bd622be14f49862f1020a23a1e70e37c9032d1a308",
    "evidence": "Current windows repeatedly record stagnation during CPU action trials. In Cavebots, ArrowDown was physically dispatched and the following observation reported no changed pixels; in Asteroid Capitalist, repeated ArrowLeft trials had very small visual change and no objective progress. The action-effect records mark causal attribution uncertain with confidence 0.",
    "source": "Current component_decision_windows; observations gga-1:asteroid_capitalist:44, :48, :52, :56, :60, :72, :76 and gga-1:cavebots:16, :20, :24",
    "root_cause": "The supplied trace shows repeated trial continuation or replacement amid stagnation, but does not establish why the V8.8.9 correction failed or whether these are the same historical cancellation mechanism.",
    "category": "DEFECT",
    "severity": "high"
  }
]
```

### V889-05 — Tactical recommendations lack runtime influence and outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

T-05 records zero recommendations, changed CPU decisions, dispatches and outcomes. The current strategic guidance association reports 0 of 83 applicable guidance events followed by attributable progress, with 32 temporal associations explicitly deemed noncausal. Tactical server ownership reports startup failure, and successful tactical requests are 0/2.

**Source**

Current run checks T-05, T-04, R-06 and E-06; issue register V889-05; roadmap V8.8.9

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.7

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The tactical model did not become operational in this run, and the supplied trace has no recommendation-to-dispatch-to-outcome chain demonstrating influence.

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
    "fingerprint": "e5f77e5125940f6b9f4d680d0530994fe6b0a5f11bd43a19bf3bab43ab19d031",
    "evidence": "No tactical recommendations, changed selections, dispatches, or attributed outcomes were recorded (T-05); tactical server requests succeeded 0/2 (T-04), with inference-stage measurements unavailable.",
    "source": "Checks T-04, T-05; issue register V889-05",
    "root_cause": "The tactical backend did not yield a successful recommendation in the observed run, so decision influence and outcome effectiveness could not be measured.",
    "category": "CAPABILITY_GAP",
    "severity": "high"
  },
  {
    "fingerprint": "f3159630e41e3e16977800bd622be14f49862f1020a23a1e70e37c9032d1a308",
    "evidence": "T-05 reports zero recommendations, selected or dispatched tactical actions, and outcomes. T-04 reports zero successful tactical requests out of two, and the tactical server failed during startup.",
    "source": "Current checks T-04, T-05 and R-06",
    "root_cause": "The tactical backend did not provide successful requests in this run; recommendation outcome effectiveness therefore could not be assessed.",
    "category": "CAPABILITY_GAP",
    "severity": "high"
  }
]
```

### V886-03 — Visual change does not establish action-effect causality

**Category**

CAPABILITY_GAP

**Severity**

medium

**Functional areas**

F3, F4, F8, F9

**Affected games**

asteroid_capitalist and cavebots

**Evidence**

Action-effect records for sampled windows have causal_status uncertain and attribution_confidence 0.0, with no tracked entities or entity changes. Some windows show small visual changes; cavebots reports zero changed pixels. No objective progress is attributed to these inputs.

**Source**

Current component_decision_windows and linked action_effects; issue register V886-03; roadmap V8.8.6/V10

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

The available generic visual difference and movement evidence cannot distinguish action-caused effects from environmental or absent change.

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
    "fingerprint": "e5f77e5125940f6b9f4d680d0530994fe6b0a5f11bd43a19bf3bab43ab19d031",
    "evidence": "Sampled trials show physical inputs followed by negligible visual change or trial termination at maximum duration; action-effect records have no objective progress, entities, or causal attribution. Asteroid Capitalist's repeated ArrowLeft trials and Cavebots ArrowDown trials were marked stagnant. No screenshots are retained in the supplied windows, so semantic gameplay quality cannot be judged independently from frames.",
    "source": "Component decision windows for observations gga-1:asteroid_capitalist:44, :48, :52, :56, :60, :72, :76 and gga-1:cavebots:16, :20; issue register V886-03",
    "root_cause": "The observed visual-effect signal does not establish task progress or action causality; no tracked entities or objective changes support stronger attribution.",
    "category": "CAPABILITY_GAP",
    "severity": "high"
  },
  {
    "fingerprint": "f3159630e41e3e16977800bd622be14f49862f1020a23a1e70e37c9032d1a308",
    "evidence": "Sampled action effects have no entity changes or objective progress, causal_status uncertain, and attribution confidence 0. The trace records visual change or stagnation, but does not establish that actions caused meaningful state changes.",
    "source": "Current component_decision_windows and action_effects",
    "root_cause": "The available evidence is generic visual difference without confirmed action/entity relationships or objective-linked effects.",
    "category": "CAPABILITY_GAP",
    "severity": "high"
  }
]
```

### V889-04 — Benchmark result and required artifact coverage are unavailable

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F7, F8

**Affected games**

All four games

**Evidence**

The run status is missing, with zero episodes and no scores in results; B-02 reports 0/4 completed/scored episodes, B-03 cannot validate an aggregate, and T-06 reports missing results.json. Per-episode traces exist for asteroid_capitalist and cavebots, but not a complete scored benchmark.

**Source**

Current run status and checks B-02, B-03, T-06; issue register V889-04; roadmap benchmark requirements

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied benchmark artifact set lacks the required results file and complete score coverage, preventing a valid run aggregate and full-game assessment.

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
    "fingerprint": "f3159630e41e3e16977800bd622be14f49862f1020a23a1e70e37c9032d1a308",
    "evidence": "The run status is missing, with zero episodes and no scores. B-02 reports 0/4 scored episodes, B-03 cannot validate a null aggregate, and T-06 reports missing results.json. Trace events exist for Asteroid Capitalist and Cavebots, but the benchmark is incomplete.",
    "source": "Current run summary and checks B-02, B-03, T-06",
    "root_cause": "The run did not produce the required result artifact. The supplied evidence does not establish why the benchmark ended before all episodes were scored.",
    "category": "DEFECT",
    "severity": "high"
  }
]
```

### V883-03 — Managed tactical model server failed during startup

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7

**Affected games**

All four games

**Evidence**

The run configuration states the tactical SGLang server exited during startup with RuntimeError; server ownership is startup_failed. T-04 reports two submitted requests and zero successful; R-06 records two failed inference requests. No tactical recommendations were recorded.

**Source**

Current run config, checks T-04, T-05 and R-06; issue register V883-03; roadmap V8.8.7/V8.8.8

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.7, V8.8.8

**Target version**

V8.8.3

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The configured tactical inference server exited before warmup and gameplay use. Supplied evidence does not identify the underlying startup failure beyond exit status 2.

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
    "fingerprint": "e5f77e5125940f6b9f4d680d0530994fe6b0a5f11bd43a19bf3bab43ab19d031",
    "evidence": "The run config records the tactical SGLang server exiting during startup with RuntimeError (exit 2); warmup remained pending. The 60-second run has no completed episodes or scores. The register records this issue as fixed after a local backend smoke, but this run does not establish the startup cause or whether that prior correction applies to the current configuration.",
    "source": "Run config tactical_vlm.server_error; checks T-04 and B-02; issue register V883-03",
    "root_cause": "Unresolved for this run; supplied evidence establishes startup failure but not its cause.",
    "category": "DEFECT",
    "severity": "high"
  },
  {
    "fingerprint": "f3159630e41e3e16977800bd622be14f49862f1020a23a1e70e37c9032d1a308",
    "evidence": "The Qwen3.5-2B tactical server exited during startup with RuntimeError and exit code 2. Warmup remained pending; two tactical requests failed and none succeeded. The supplied evidence does not include the underlying server error.",
    "source": "Current run config; checks R-06 and T-04",
    "root_cause": "Unresolved. The earlier V883-03 ninja/PATH cause was fixed, but this run does not show whether the same or a different startup cause recurred.",
    "category": "INVESTIGATION",
    "severity": "high"
  }
]
```

## Optimization opportunities

No issues recorded.

## Required investigations

### V883-04 — Cavebots lifecycle uncertainty and gameplay interruption cause remains unresolved

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

cavebots

**Evidence**

The episode has 80.95% uncertain/unknown lifecycle time, only 0.8 s active time, and no validated objective or guidance. E-01 flags lifecycle uncertainty; no phase-level cause is established by the supplied evidence.

**Source**

Current run checks E-01 and E-05; issue register V883-04 and V81-05; roadmap V8.8.9/V10 history

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.9, V10

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Insufficient phase and causal evidence to distinguish lifecycle detection, objective initialization, or other runtime causes.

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

### V81-06 — Rejection cues do not demonstrate target-specific penalties or selection changes

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots; current run has no rejection evidence

**Evidence**

Current run records zero action rejections in the available per-game summaries; F9-04 is not applicable and E-03 has zero rejection cues. The issue register records this as open pending fresh cue-onset evidence and changed next CPU selection.

**Source**

Current checks E-03, F9-04 and per_game.action_rejections; issue register V81-06

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No fresh rejection onset or uniquely attributable dispatch was observed, so penalty attribution and selection impact remain unresolved.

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

### V887-02 — Strategic guidance has no demonstrated attributable progress

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8, F9

**Affected games**

asteroid_capitalist; all games lack sufficient outcome evidence

**Evidence**

E-06 reports 83 applicable guidance events and zero followed by attributable objective progress. It records 32 temporal associations but explicitly states that these are temporal association only and make no causal claim. Objective reward evidence is absent.

**Source**

Current run check E-06 and V82 checks; issue register V887-02/V887-03; roadmap V8.8.7

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Outcome attribution and usable objective reward evidence are unavailable, so guidance quality or influence cannot be determined.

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
