# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (1), INVESTIGATION (5)

**Counts by severity**

high (2), medium (5)

**Counts by target version**

Unresolved (7)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle uncertainty and recovery exhaustion

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games; recovery exhaustion specifically in Off Line

**Evidence**

Lifecycle state was uncertain for 34.31% of Asteroid Capitalist, 99.53% of Blarglike, and 100% of Cavebots. Off Line was recovery_exhausted for 98.6% of the episode (295.402/299.602 seconds); three start attempts yielded no successful transition. E-01 and E-02 warn. The register already tracks absent positive lifecycle confirmation and exhausted recovery; this run does not establish a new root cause.

**Source**

Read-only inspection of `data/experiments/V8.8.1/20261203_1738/episodes/20261203_1738_r01_off_line/trace.jsonl`, retained Off Line screenshots `frame_00000005.jpg` and `frame_00000017.jpg`, `harnesses/lifecycle.py` lifecycle evidence and retry handling, `docs/abti-issues.md` V81-05, and `docs/roadmap.md` V8.1/V8.8.1 acceptance. No gameplay was run and no files were changed.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.1

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In Off Line, the retained startup screenshot shows the title and the instruction “press space to start.” The retained frame_00000017 screenshot shows the game visibly in progress, with a score, player marker and playfield. Yet the trace reports lifecycle state `title` at 0.8 seconds and through 4.2 seconds, then `recovery_exhausted`; it records three dispatched Space attempts and zero successful transitions. No active signature was recognized. This establishes a mismatch between visible gameplay and lifecycle confirmation, not that the start input failed.

**Cause assessment**

The lifecycle path did not recognize visible active gameplay after the start input. Its trace continued to cite an unchanged startup frame, then exhausted retries and latched the unresolved state. The available artifacts do not preserve the feature/hash values used for that decision, so they cannot establish whether the mismatch came from stale observation features, ineffective perceptual hashing, or missing active-state cues. Tactical inference was unavailable at startup, but the screenshots show the game did transition; that unavailability alone does not explain the missed visual confirmation.

**Confidence**

Medium: the screenshots and trace directly confirm missed lifecycle recognition and unnecessary retries; the lower-level feature-extraction failure cannot be distinguished from missing active cues with persisted evidence.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The confirmed failure concerns lifecycle state recognition and recovery verification, which are in V8.1’s scope and acceptance criteria. V8.8.1 is a candidate context, but its documented scope does not resolve the demonstrated active-state recognition gap. The V8.1 progression blocker remains until benchmark acceptance is demonstrated.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The retained screenshot and lifecycle trace disagree even at the same early interval, but the trace does not persist the perceptual hashes or exact feature input used by lifecycle classification. The specific low-level reason active evidence was treated as unchanged therefore remains unconfirmed. The persistent issue register was not modified; this is an investigation proposal only.

**Proposed change**

Make lifecycle evidence reflect the current captured frame and add a generic, agent-visible active-gameplay check for Off Line’s playfield (score display, line and player marker) alongside existing OCR/signature cues. Once active evidence appears, cancel pending startup retries and record the transition as verified. Preserve the frame identity and detector evidence in the lifecycle trace so stale-feature versus missing-cue failures can be diagnosed.

**Regression test**

Add an offline regression replay of the saved Off Line startup-to-gameplay screenshots. Require the title frame to classify as `title`, the first visibly active frame to classify as `active` within one observation, and no further start action after that frame. Then validate in an authorized standard benchmark that Off Line records positive active time, a successful lifecycle transition, and no recovery exhaustion; retain uncertain-state CPU fallback coverage.

**Acceptance criteria**

Offline replay correctly distinguishes the saved title and active frames and verifies the transition on the first active observation. In a standard benchmark, Off Line has positive confirmed active time, at least one successful lifecycle transition, and recovery exhaustion below 25% of sampled episode time. Inspect trace evidence to verify retries stop after active confirmation.

### V88-01 — Tactical VLM server failed to start

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F7

**Affected games**

All four games (tactical VLM configured for the run)

**Evidence**

Tactical VLM warmup failed with `RuntimeError: tactical SGLang server exited during startup (2)`. Configuration records `server_ownership: startup_failed`; the benchmark nevertheless completed with 4/4 scoring coverage. Evidence does not show the gameplay impact of the failed tactical backend.

**Source**

Run 20261203_1738, config.tactical_vlm warmup and server_error.

**Roadmap milestone**

V8.8.1

**Candidate future roadmap associations**

V8.7

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The configured local SGLang server exited during startup; the supplied evidence does not give the underlying startup error.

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

### V81-06 — Rejection cues lack confirmed target-specific penalties

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

Cavebots recorded four action rejections. E-03 warns about rejection attribution, while F9-04 has insufficient evidence because there were no eligible samples. This run therefore does not confirm whether a rejection produced a correctly attributed penalty or changed subsequent candidate selection. The previously observed issue remains unresolved.

**Source**

Read-only review of data/experiments/V8.8.1/20261203_1738/episodes/20261203_1738_r01_cavebots/trace.jsonl (events around sequences 12177–12195 and cue observations 1360–1363), harnesses/lifecycle.py RejectionFeedback, harnesses/hybrid.py rejection application and selection recording, and docs/roadmap.md V8.1 acceptance. Relevant screenshots were marked evidence-limit drops.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.1

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

At cue observation 20261203_1738_r01_cavebots:1285, the trace records a confirmed attribution (certainty 0.95) to one physical dispatch, dd1a0ec4…:action:1243, and target region 25:25. At the next eligible CPU decision, observation 1286, the penalty record applies 0.8 to two candidate IDs; the selection record reports selected action:a764… versus counterfactual action:e6b8…. The selected decision is a click_hold at (800,630), distinct from the dispatched click at (800,450). The three later attributed cue observations 1360, 1361 and 1363 all reference the same physical dispatch. Their screenshots, like the 1285 cue screenshot, were recorded as dropped by the evidence limit, so the visual cue and candidate equivalence cannot be independently checked from images.

**Cause assessment**

The trace and implementation support that cue 1285 was uniquely attributed and that its penalty changed the next CPU selection. RejectionFeedback.penalties matches action identity and target region; click and click_hold share an identity, explaining why two candidate IDs can receive the same target-specific penalty. The trace does not establish whether both penalized candidates represent only the rejected target, nor does it independently establish the visual cue because the relevant screenshots were dropped.

**Confidence**

Medium: dispatch attribution, penalty amount and a changed next selection are directly recorded for cue 1285. Target exclusivity and visual confirmation remain unverified without the corresponding screenshots and candidate details.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F4", "F8", "F9"], "justification": "The authoritative roadmap assigns rejection cue attribution and contextual penalties to V8.1, whose acceptance requires confirmed attribution and changed matching-action selection. The trace supports one qualifying selection change, but missing screenshots and candidate target details prevent confirming target exclusivity and visual evidence.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The requested yes/no is partially supported: cue 1285 has a unique dispatch and a changed next selection, but target-specific exclusivity is not confirmed. The exact cue and decision images were unavailable because the trace records them as dropped. No files were modified and no gameplay was run.

**Proposed change**

For conclusive closure, preserve the cue and next-selection screenshots and record candidate action identities and target regions beside each penalty. Confirm a single fresh cue onset maps to one dispatch, applies exactly one 0.8 penalty only to candidates matching that action and target, does not increment while the cue persists, and changes the next CPU selection.

**Regression test**

On a fresh runtime cue, verify the trace chain from cue observation to one physical dispatch, one target-matched 0.8 penalty, and the immediately following eligible CPU decision. Assert unrelated action/target candidates receive no penalty, persistent cue frames do not increase the penalty count, and the selected candidate differs from the no-penalty counterfactual. Retain screenshots for the cue and both decisions.

**Acceptance criteria**

Complete when a fresh runtime onset has one uniquely supported dispatch; exactly the matching target receives one 0.8 penalty; unrelated targets remain unpenalized; persistent cue frames add no duplicate penalty; and the immediately following eligible CPU selection changes relative to its recorded no-penalty counterfactual. Preserve screenshots and candidate identity/target evidence for this chain.

### B-03 — Score normalization or aggregate validation failure

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F8

**Affected games**

All four games

**Evidence**

ABTI check B-03 fails, reporting that score normalization or aggregate does not match the official calculation. The supplied per-game normalized scores average to the reported aggregate 0.088297, but the check provides no failure evidence identifying which calculation or expected value disagreed.

**Source**

Run 20261203_1738, check B-03 and supplied per-game scores.

**Roadmap milestone**

V8.8.1

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

failed

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved; the check does not identify whether normalization or the official aggregate comparison failed.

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

### R6-01 — Inference or response failures reported by ABTI

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Blarglike, Cavebots, Off Line

**Evidence**

R-06 warns that inference failure, unexpected cancellation, or response parsing failure occurred. Supplied events are near or after episode-duration expiry, including repeated Cavebots events at about 301.67 seconds. The event payloads and exact failure types are not supplied, so an episode-end cancellation cannot be distinguished from an actionable runtime failure.

**Source**

Run 20261203_1738, check R-06 event evidence.

**Roadmap milestone**

V8.8.1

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

Unresolved; event timing is near episode end, but failure classifications are absent.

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

Cavebots

**Evidence**

The run missed 73 decision boundaries, with supplied examples clustered around 248.8–254.0 seconds in Cavebots. R-04 warns; overall decision timeouts and execution errors are both zero. The evidence does not attribute the missed boundaries to a specific cause.

**Source**

Read-only inspection of `data/experiments/V8.8.1/20261203_1738/episodes/20261203_1738_r01_cavebots/trace.jsonl`, `tools/abti/scheduling.py`, and the decision loop in `gca/gga_benchmark.py`; compared with Cavebots traces from V8.1b run `20261202_1214`. No gameplay was run.

**Roadmap milestone**

V8.8.1

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

In V8.8.1, all 73 skipped 200 ms decision boundaries are attributed to an in-progress decision: 72 overlap `decision`, and one overlaps `decision + steady_capture`. The supplied 248.8–254.0 s examples show decisions lasting about 0.23–0.39 s and crossing the skipped deadlines. The benchmark loop captures and records a missed boundary, then performs the decision before its next capture. In V8.1b, 83 boundaries were missed, but attribution differs: 52 overlapped recognition, 20 hybrid arbitration, 5 startup capture, and 6 were unresolved.

**Cause assessment**

Decision processing exceeded the 200 ms cadence and overlapped scheduled boundaries in V8.8.1. This is the same general timing symptom as V8.1b, but the evidence does not support the same immediate cause: the V8.1b misses were primarily attributed to recognition and hybrid arbitration, while these misses are attributed to the enclosing decision interval. No finer-grained phase timing identifies which operation within the V8.8.1 decision caused each overrun.

**Confidence**

High for decision-interval overlap across all missed boundaries; insufficient for identifying the specific operation within each decision.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The issue remains an investigation of F7 timing behavior. The supplied issue associates it with V8.8.1; no supported target version is established. Findings explain the enclosing cause but do not isolate the internal operation for each boundary.", "roadmap_milestone": "V8.8.1", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The V8.8.1 trace lacks sufficient subphase timing to identify the specific work responsible for each overrun. The evidence supports a decision-duration cause, not attribution to one internal operation. This report is a proposal and does not change the persistent issue register.

**Proposed change**

Instrument decision subphases against each skipped deadline, then keep synchronous work within the 200 ms cadence by moving nonessential processing off the capture/decision path or reducing its work. Use per-boundary phase records to select the specific operation before making a targeted optimization.

**Regression test**

On a comparable Cavebots run, record the scheduled deadline, decision start/end, and measured subphase intervals for every skipped tick. Confirm every skipped boundary has an explicit phase attribution; compare missed-boundary count against the current 73. No gameplay or implementation validation was performed as part of this investigation.

**Acceptance criteria**

For the same benchmark configuration, all skipped boundaries have timing attribution, and the missed-boundary count is lower than 73; zero missed boundaries meets the benchmark check’s stated expectation. Report decision timeouts and execution errors separately.

### V81-03 — Score regressions against V8.1b

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Cavebots, Off Line

**Evidence**

Against the compatible V8.1b reference, aggregate score fell from 0.168956 to 0.088297. Per-game normalized scores fell by 0.032986 in Asteroid Capitalist, 0.216667 in Cavebots, and 0.072983 in Off Line. Blarglike was unchanged. The run used hybrid config V8.1 with V8.1b coaching response mode; these results establish outcomes, not their cause.

**Source**

Run 20261203_1738, references and regressions; issue register entry V81-03.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.1

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved; the benchmark comparison does not isolate a cause.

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
