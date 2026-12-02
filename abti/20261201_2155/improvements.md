# Improvements

## Priorities

Start with V81-01. The saved responses establish a specific missing field and provide seven regression fixtures. Use V81-02 to diagnose runtime delays and V81-03 to investigate the score regressions. Treat V81-04 as part of the V81-02 investigation because both cite the same startup delay.

## V81-01 — Coaching responses omit trial_duration_s

**Severity**

high

**Affected games**

Asteroid Capitalist, Blarglike, and Off Line

**Evidence**

Joining lifecycle events to saved `model_responses.jsonl` rows by request ID shows that all seven parsing failures were missing `trial_duration_s`. There were no unexpected top-level fields after removing the three V8.1 additions. Examples are Asteroid Capitalist event `7d2d479a565d4502b7b7ca11f6d6b431`, Blarglike event `637cbdaafa8848b0be72b01309088569`, and Off Line event `4f6cb6cae71a4d87b5cd73eece1f1bf2` in the corresponding run 2155 episode traces. The eighth R-06 failure was a separate Off Line inference timeout. Lifecycle events were written in a batch near episode close, so their trace timestamps do not establish when parsing failed.

**Source**

`harnesses/hybrid.py`, `validate_v7_response`, `validate_v71_response`, and `HybridHarness.propose`.

**Cause assessment**

The shared validator rejects the payload because it requires trial_duration_s. The recorded payloads do not establish why the model omitted it.

**Proposed change**

Align the prompt, output schema, and validator. Make the field required end to end or define an explicit validated default for omission. Report missing fields by name.

**Regression test**

Replay the seven saved payloads through V8.1 parsing. Add valid fixtures and invalid fixtures with a malformed duration or an unrelated required field missing.

**Acceptance criteria**

All seven fixtures resolve according to the chosen contract. If duration remains required, each original fails with a diagnostic naming trial_duration_s and each repaired copy parses. If omission is permitted, each original parses with the documented default. All malformed-duration and unrelated-missing-field fixtures still fail. The report keeps the separate inference timeout distinct.

## V81-02 — Attribute missed 200 ms decision boundaries

**Severity**

medium

**Affected games**

Cavebots (64 missed boundaries) and Asteroid Capitalist (1)

**Evidence**

R-04 counted 65 misses. Cavebots event `22ce91f4f6b24054804ac1df53825c72` at 1.40 s records five misses between ticks 1 and 7. Asteroid Capitalist event `c7701dbef0424e958dc9d5dc0d369c0a` records one miss at 163.40 s. The Cavebots startup example also appears in V81-04.

**Source**

gca/gga_benchmark.py: main episode loop around lines 1210–1250, where tick gaps are counted before screenshot capture.

**Cause assessment**

The episode loop sometimes reaches screenshot capture after one or more 0.2-second boundaries have elapsed. The artifact establishes the missed cadence, but not whether screenshot capture, scheduling jitter, or other work caused each gap.

**Proposed change**

Measure deadline, capture start and completion, and decision start and completion for overruns. Use the evidence to identify which phase to fix.

**Regression test**

Add deterministic scheduler tests for on-time, single-boundary overrun, and multi-boundary overrun cases; verify missed ticks and capture-phase timings are recorded consistently.

**Acceptance criteria**

Deterministic on-time, one-tick, and five-tick overrun fixtures report 0, 1, and 5 misses. Each overrun record has its scheduled deadline, actual phase timestamps, and exact count. On a comparable run, each multi-tick gap has phase evidence or an explicit unknown attribution.

## V81-03 — Explain the Cavebots and Asteroid Capitalist score regressions

**Severity**

high

**Affected games**

asteroid_capitalist, cavebots

**Evidence**

The benchmark reports aggregate 0.086359 versus 0.124728 for compatible V8.0-corrected (delta -0.038369). Asteroid Capitalist normalized score is 0.052083 versus 0.111111; Cavebots is 0.275 versus 0.371667. Asteroid evaluator event bc95e93502a14737895160d08ba21f52 records score 250 at 299.425 seconds despite a best of 300. Cavebots event c8823dfead5842b6aa46d02a6bfd9a23 records score 115 at 299.645 seconds despite a best of 165. The inspected Cavebots screenshot shows repeated failed-dig feedback.

**Source**

`harnesses/hybrid.py` action attribution and `harnesses/lifecycle.py` RejectionFeedback. No faulty Asteroid Capitalist strategy function has been isolated.

**Cause assessment**

Observed gameplay was weaker in these two games than both compatible references. In Cavebots, the screenshot supports repeated ineffective dig actions; broader strategy causation is not established by the bounded samples.

**Proposed change**

Replay the Cavebots rejected dig sequence through the existing rejection feedback path. Check whether the same target keeps being selected after the cue. Separately identify a reproducible visual and action sequence in Asteroid Capitalist before proposing a strategy change.

**Regression test**

Replay Cavebots screenshot `observation_001022.png` with its correlated input records, plus controls for a different target and changed visual state.

**Acceptance criteria**

The replay identifies the dig action and target from input evidence. If it reproduces repeated rejection, the correction prevents reselection of that target/action during the suppression window while still allowing the control cases. For Asteroid Capitalist, identify a trace and screenshot sequence with a reproducible failure before assigning an implementation change. Treat score improvement as a separate benchmark outcome.

## V81-04 — Isolate the Cavebots startup capture outlier

**Severity**

low

**Affected games**

cavebots

**Evidence**

R-01 found one sample above 0.5 s among 5,931. Cavebots observation 0, event `f48157855323499b8fbd0142cfd97ca1`, took 1.099712 s. The adjacent R-04 event `22ce91f4f6b24054804ac1df53825c72` records five missed boundaries. The timestamps show overlap with the first capture, but do not establish why the capture took over a second.

**Source**

gca/gga_benchmark.py: screenshot capture loop around lines 1230–1338; tools/abti/checks.py: R-01 threshold evaluation around line 204.

**Cause assessment**

A single anomalous capture sample is recorded, but its cause and gameplay impact are not established by the available inspected window.

**Proposed change**

Use V81-02 instrumentation to distinguish startup capture from steady-state capture and identify the slow phase before optimizing.

**Regression test**

Replay one startup outlier and steady-state samples through latency reporting.

**Acceptance criteria**

The replay reports exactly one threshold breach, identifies it as startup observation 0, and retains it in overall latency totals. Any optimization requires recurring evidence of the same slow phase.
