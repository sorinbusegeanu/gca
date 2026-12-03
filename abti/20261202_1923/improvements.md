# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (2), INVESTIGATION (3)

**Counts by severity**

high (3), medium (3)

**Counts by target version**

Unresolved (1), V8.1 (5)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Missing positive lifecycle confirmation and exhausted recovery

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

All four V8.1e games scored, yet each recorded zero confirmed active gameplay, zero successful lifecycle transitions, zero recognized signatures and one ownership timeout. Uncertainty covered 98.07% to 100% of the per-game timelines. Off Line recorded one recovery failure and one exhaustion, with 0.13% of its timeline labeled recovery_exhausted. The E-02 warning gives a threshold of 0.25 and the supplied summary leaves the warning trigger unexplained. Historically, Off Line spent 97.46% of sampled time in recovery exhaustion.

**Source**

V8.1e run 20261202_1923, `config.json`, the cited observation screenshots and corresponding `model_responses.jsonl` and `trace.jsonl` records. Off Line trace sequences 11, 50, 89, 130, 147, 170, 192 and 570 capture dispatch, exhaustion, handoff and the returning prompt. [Hybrid request routing](/home/zodrak/gca/harnesses/hybrid.py:3515) · [Finding extraction](/home/zodrak/gca/harnesses/hybrid.py:4026) · [Lifecycle state inference](/home/zodrak/gca/harnesses/lifecycle.py:695) · [E-02 decision rule](/home/zodrak/gca/tools/abti/checks.py:404) · [Authoritative roadmap](/home/zodrak/gca/docs/roadmap.md:228)

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V9

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

Positive gameplay evidence was present in both screenshots and completed coaching responses for Asteroid Capitalist at observation 50, Blarglike at 51, Cavebots at 44 and Off Line at 22. Those decisions remained uncertain or exhausted, and the run emitted zero signature-learned events. Off Line’s visible Space prompt produced a physical keydown at 0.402 s. Observation 5 already showed active play, yet the lifecycle manager sent two more Space presses during active play and reported exhaustion at 4.413 s. A further Space macro dispatched at 4.802 s. The watchdog returned control to the CPU at 5.413 s, and ordinary CPU steering continued under uncertainty at 6.013 s. When the same visible start prompt returned at observation 72, the agent remained uncertain and selected steering. Recovery was bounded in the sampled startup interval, but cue applicability and success verification failed.

**Cause assessment**

V8.1e ran in `v8.1b-coaching`. That mode scheduled `minimal_coaching`, whose schema carries gameplay descriptions as prose and has no `visual_findings` field. The minimal-mode parser only extracts lifecycle findings from `lifecycle_recovery` responses. The lifecycle manager received neither a learned active match nor a value for its explicit positive-gameplay input, so the evidence stopped at the coaching-to-lifecycle handoff, before signature matching. Off Line’s bootstrap logic then continued to infer `title` from the public start instruction and startup perceptual hash even on active frames. E-02 fired through its second condition, at least 3 recovery-program attempts and a confirmed success fraction below 20%. Asteroid Capitalist, Blarglike and Cavebots qualified at 0/7, 0/9 and 0/3. Off Line qualified under neither condition, with one program attempt and 0.1334% exhausted time against the 25% threshold. The report only explains the duration condition and passes no occurrences to the result builder, leaving the trigger and affected games out of the summary.

**Confidence**

High for the missing lifecycle evidence handoff, Off Line’s redundant startup retries and CPU fallback, and the E-02 trigger. The saved responses, screenshots and trace decisions agree with the relevant source paths.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The enabled V8.1 lifecycle feature loses evidence at a specific request and response integration point. The authoritative roadmap explicitly assigns lifecycle recognition, bounded recovery and safe CPU fallback to V8.1 and names V81-05 as a progression blocker.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The run records a dirty source tree. The key behavior is corroborated by the saved artifacts and the recorded base revision, while the exact historical worktree and individual OCR outcomes were not reconstructed. The proposed correction and acceptance cases were not executed. This investigation was read-only.

**Proposed change**

Route lifecycle-enabled minimal coaching through a bounded request that can return validated, screenshot-grounded lifecycle findings, including during cue-free uncertainty. Learn each finding from its source frame and require fresh visual evidence before changing state. After a confirmed start dispatch, require a currently applicable visual cue before retrying or granting a recovery macro ownership. Keep ordinary CPU decisions available when evidence is uncertain and no recovery owns the input. Update E-02 to report which condition fired for each game, along with its threshold and observed value.

**Regression test**

Recomputed both E-02 conditions from the saved deterministic evidence using the thresholds in source. For the proposed correction, replay the cited screenshots and correlated dispatch events through the normal request, parsing, recognition and lifecycle paths with stubbed model responses and an input sink. Include active findings, a returning title prompt, stale cues, a persistent failure cue and cue-free uncertainty.

**Acceptance criteria**

Each of the four annotated active frames produces `active` within one decision of a valid current-frame match. Off Line’s startup replay dispatches Space once, confirms the transition from a post-dispatch frame and issues zero retries during active play. The returning prompt permits a new bounded attempt. A persistent cue receives at most three direct attempts per unchanged cue, with direct ownership ending at the five-second watchdog on the next decision boundary. Cue-free uncertainty causes zero lifecycle suppressions. Replaying the saved E-02 evidence names Asteroid Capitalist, Blarglike and Cavebots and identifies the low-success condition for each.

### V81-06 — Recognized rejection cues do not yield penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

Run 20261201_2155 logged three invalid-dig signatures and 538 decision-level rejection matches with zero penalties. The register records an implemented identity normalization for click and click_hold. V8.1e recorded zero action rejections across the four games, and F9-04 and E-03 supplied insufficient evidence. This run leaves the attribution and penalty acceptance criteria unverified.

**Source**

docs/abti-issues.md, V81-06; V8.1e run 20261202_1923, F9-04, E-03 and per-game rejection counters; docs/roadmap.md, V8.1 and V8.3

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.3

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

timed_out

**Confirmed evidence**

Unavailable

**Cause assessment**

The historical click versus click_hold identity mismatch was a plausible attribution failure. Other causes of the missing penalties remain unresolved.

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

### V81-01 — Coaching duration omission

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F9

**Affected games**

Asteroid Capitalist, Blarglike, Off Line (historical)

**Evidence**

In run 20261201_2155, seven coaching responses omitted trial_duration_s. The register records an implemented default that preserves coaching and uses the explorer's configured trial duration. The supplied V8.1e evidence contains no payload replay or field-level diagnostics that verify the acceptance criteria. The historical Off Line request timeout was a separate event.

**Source**

docs/abti-issues.md, V81-01; V8.1e run 20261202_1923, R-06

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

The historical coaching contract did not handle omission of trial_duration_s. The register records an implementation correction and leaves benchmark validation open.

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

### V81-02 — Decision boundary overruns and screenshot capture outlier

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Asteroid Capitalist, Cavebots

**Evidence**

V8.1e recorded 126 missed decision boundaries across the run. The supplied examples cover Asteroid Capitalist and Cavebots. Cavebots also had one screenshot latency sample flagged as invalid or above 0.500 s at 1.3005 s, with a missed boundary recorded at 1.4015 s. Cavebots observation-to-action p95 was 0.399295 s. Historically, Cavebots missed 64 boundaries and Asteroid Capitalist missed one, including five Cavebots startup misses after a 1.099712 s capture. V81-04 is the alias for that startup evidence.

**Source**

docs/abti-issues.md, V81-02 and alias V81-04; V8.1e run 20261202_1923, R-01, R-04 and per-game latency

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

Current missed boundaries lack per-boundary timing attribution. The historical startup capture and the timing of the current Cavebots warnings make capture delay a plausible contributor to some misses.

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

### V81-03 — Score regressions against compatible benchmarks

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Cavebots, Off Line

**Evidence**

V8.1e scored 0.093948 with 4/4 coverage, down 0.036626 from V8.1d and 0.075008 from V8.1b. Against those references respectively, normalized score deltas were −0.017361 and −0.017361 for Asteroid Capitalist, −0.091667 and −0.233333 for Cavebots, and −0.039693 and −0.053777 for Off Line. Blarglike improved against both. The register previously recorded Asteroid Capitalist and Cavebots regressions against V8.0-corrected.

**Source**

docs/abti-issues.md, V81-03; V8.1e run 20261202_1923, compatible references and per-game regressions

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

Unresolved. The compatible comparisons establish lower scores in three games. The contribution of coaching, lifecycle handling, cadence and run variability remains unmeasured.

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

### V81-07 — Inference warning at episode shutdown

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots

**Evidence**

R-06 groups inference failures, unexpected cancellations and parsing failures into one warning. Every supplied example occurs after the 300-second episode duration, between 300.314 s and 300.585 s. Request and proposal lifecycle reconciliation passed, and the run recorded zero execution errors and decision timeouts. V81-07 is a proposed new ID for the shutdown warning.

**Source**

V8.1e run 20261202_1923, R-05, R-06, R-07 and run metrics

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

Unresolved. Event timing is consistent with episode teardown. The supplied summaries do not identify the underlying event types or cancellation reasons.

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
