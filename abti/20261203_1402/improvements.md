# Improvements

**Counts by category**

CAPABILITY_GAP (1), INVESTIGATION (5)

**Counts by severity**

high (2), medium (4)

**Counts by target version**

Unresolved (2), V8.1 (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation and recovery exhaustion

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games, especially Off Line; current lifecycle evidence also shows uncertain state in Blarglike and Cavebots

**Evidence**

The current run reports lifecycle uncertainty for 35.92% of Asteroid Capitalist, 99.4% of Blarglike, and 100% of Cavebots. Off Line spent 98.6% of sampled time in recovery_exhausted; its duration exhaustion was 295.408 of 299.599 seconds. Blarglike had one confirmed start dispatch but no active gameplay. Cavebots had 544 recognized signatures but no active gameplay. E-01, E-02, and V82-01 provide warnings, not proof of successful lifecycle recovery.

**Source**

Read-only inspection of run 20261203_1402: Asteroid Capitalist trace and screenshot observation_000535.png; Off Line trace and startup screenshot observation_000000.png; Blarglike and Cavebots lifecycle/decision traces. Relevant implementation: harnesses/lifecycle.py (state classification, transition verification, three-attempt bound) and harnesses/hybrid.py (lifecycle arbitration and CPU suppression). Roadmap acceptance: docs/roadmap.md, V8.1.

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

Positive visual evidence can establish active gameplay: in Asteroid Capitalist, observation 535 at 107.8607 s was classified active with confidence 0.98 from an agent-visible signature describing the ship in the arena; its screenshot shows active play. The initial Off Line screenshot visibly says “press space to start.” The trace records three Space dispatches by 3.41 s, each followed by bounded verification; after the third failed to change lifecycle state, recovery_exhausted was entered at 4.41 s. Uncertainty permits ordinary CPU decisions: Blarglike moved from title to uncertain at 2.03 s and then ran CPU decisions without lifecycle suppression; Cavebots began uncertain and likewise allowed CPU actions. Off Line also released CPU decisions after exhaustion. These observations establish behavior in the saved run, not that recovery can succeed on applicable instructions.

**Cause assessment**

The lifecycle path can recognize explicit active evidence and bounds retries, and CPU arbitration allows decisions during uncertainty. The remaining gap is evidence and recovery effectiveness: a usable active signature arrived only after a long uncertain period in Asteroid Capitalist; Cavebots had recognized signatures but no active classification; and Off Line's publicly visible Space instruction produced dispatched inputs but no verified transition. The available trace does not establish why the game did not respond to those inputs or why active evidence was absent earlier.

**Confidence**

High for the observed state transitions, bounded retries, and CPU fallback in this run; moderate for the implementation-level diagnosis. Incomplete on the cause of Off Line's non-response and on whether the behavior generalizes across games.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "V8.1 explicitly covers visual lifecycle recognition, bounded recovery, and CPU play under uncertainty. The saved run confirms CPU fallback and one positive active classification but does not confirm effective recovery or reliable active recognition across the affected games.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The saved Off Line trace confirms three dispatched Space presses and exhausted retries but does not establish whether the game ignored them, whether input timing was ineffective, or whether another runtime factor intervened. No successful recovery or multi-game lifecycle confirmation is available, so the issue remains open and this investigation is incomplete.

**Proposed change**

Keep uncertainty on the CPU path, as the trace shows it already does. For the remaining gap, improve visual lifecycle evidence discovery/classification for active scenes and verify recovery against the resulting screenshot before retrying; retain a hard attempt/time bound and return to CPU decisions after exhaustion. Diagnose why Off Line's visibly applicable Space instruction yields no transition before claiming recovery is effective.

**Regression test**

No tests or gameplay were run, as requested. Evidence comes from saved traces and screenshots only.

**Acceptance criteria**

On the standard four-game 300-second benchmark, record per-game lifecycle evidence and dispatch/verification traces. Require positive active evidence to produce active state, including in the Cavebots case; require applicable visible recovery instructions to trigger a dispatched action and a verified transition within the configured bound, or a recorded bounded exhaustion; and require uncertain decisions to permit ordinary CPU actions without lifecycle suppression. Confirm with ABTI and benchmark validation before closing V81-05.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-06 — Rejection cue attribution and learning effectiveness

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

The current run recorded 10 action rejections. ABTI check F9-04 verified rejection penalty attribution for 10 of 10 eligible samples, but this does not establish that a fresh cue yields a target-specific penalty or changes the next CPU selection. The prior register entry says the historical absence of penalties had multiple possible causes; the current run's attribution check is relevant new evidence but does not meet the stated acceptance criteria.

**Source**

Read-only inspection of `data/experiments/V8.4/20261203_1402/episodes/20261203_1402_r01_cavebots/trace.jsonl`, the screenshot at observation 161, `harnesses/lifecycle.py` (`RejectionFeedback`), `harnesses/hybrid.py` (penalty application and selection records), and `docs/roadmap.md` V8.1/V8.3 sections. No gameplay was run and no files were modified.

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

At Cavebots observation 161, the screenshot shows “Error: can’t dig here” and “Unreachable block.” The trace records one confirmed rejection attribution at observation 161 to physical dispatch `a20ddbcd…`, with identity `spatial:click:left` and target region `25:31`. At observation 162, the system applies a 0.8 penalty to two candidates and records the same cue and dispatch. Further penalty records repeat on later observations while that cue persists. At observations 164–171, selection records show a selected candidate different from the counterfactual candidate, confirming that rejection penalties can affect selection. Later records aggregate multiple cue onsets and dispatches. The penalty trace alone does not establish whether both penalized candidate IDs represent the same target or whether unrelated candidates were affected.

**Cause assessment**

The feedback store deduplicates cue onsets for attribution, but penalty application is recomputed from all unexpired rejection counts on each decision. The trace therefore records repeated penalty applications for a persistent cue. Penalty generation matches action identity and target region, and the current evidence does not prove that every matching candidate is a distinct unrelated action; multiple cues are also accumulated together in later selection records. Attribution coverage and changed selections do not demonstrate one onset-to-one-target learning.

**Confidence**

High that persistent cues cause repeated penalty-application records; medium that this violates the intended once-per-onset learning behavior. Target specificity and unrelated-candidate suppression remain unconfirmed.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F4", "F8", "F9"], "justification": "The trace exposes repeated penalty application during persistent cues. V8.3 is the roadmap milestone for contextual learning; because the defect is present in the investigated V8.4 run, its correction target remains the current version. The evidence is insufficient to clear the progression blocker.", "roadmap_milestone": "V8.3", "severity": "high", "target_version": "V8.4"}

**Remaining uncertainties**

The trace and screenshot confirm a real rejection cue and subsequent selection changes, but do not establish whether the two penalized candidate IDs at the first penalty event are equivalent aliases for the same target or include an unrelated candidate. Exact-once learning and the full cue-to-target-to-selection chain therefore remain unconfirmed. The persistent issue register was not changed.

**Proposed change**

Apply each newly attributable cue onset once to the uniquely supported action and target. Keep the penalty active for selection while the cue persists, but do not emit or accumulate another learning update per frame. Preserve target/action provenance through candidate aliases; suppress penalties for candidates that do not match the uniquely supported target. Selection evidence should identify the onset and its single target rather than aggregating every historical cue.

**Regression test**

In a deterministic trace replay or unit fixture, introduce one fresh cue with one uniquely supported dispatch and at least one unrelated candidate. Assert exactly one 0.8 target-specific penalty update, zero for unrelated candidates, no additional update across subsequent frames with the persistent cue, and a changed next eligible CPU selection when the penalized candidate would otherwise win. Include a second fresh cue to verify that it receives a separate single update.

**Acceptance criteria**

Complete when one fresh, uniquely attributable onset produces exactly one 0.8 penalty for its supported target, no penalty for unrelated candidates, no duplicate update while the cue persists, and a trace-linked change to the next eligible CPU selection. The present trace shows selection change but fails to establish once-only application or candidate-level target specificity.

### B-03 — Score calculation check failure

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F8

**Affected games**

All four games

**Evidence**

ABTI check B-03 fails with the explanation that score normalization or aggregate does not match the official calculation, but supplies no evidence. The reported aggregate 0.135467 is consistent with the arithmetic mean of the four reported normalized game scores; the check's discrepancy cannot be localized from the supplied data.

**Source**

`data/experiments/V8.4/20261203_1402/results.json` (top-level and run aggregates, per-game normalized scores); `data/experiments/V8.4/20261203_1402/abti/deterministic-evidence.json` (B-03 error); `gca/gga_benchmark.py:2313-2314` (`_mean` rounds to six decimals), `gca/gga_benchmark.py:2846` (top-level aggregate uses `_mean`), and `tools/abti/checks.py:406-409` (comparison and tolerance).

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

complete

**Confirmed evidence**

The saved results show each game’s normalized score and the run aggregate as 0.13546722199839922. B-03 reports only `benchmark aggregate mismatch`: top-level `aggregate_score` is 0.135467, while its expected value is 0.13546722199839922. The difference is 2.2199839922e-7, exceeding the checker’s 1e-7 absolute tolerance. The benchmark writer’s `_mean` rounds to six decimal places, and uses it for the top-level aggregate. The run aggregate is computed without that rounding. No per-game normalization or run-aggregate mismatch was reported.

**Cause assessment**

A precision mismatch between the writer and checker: the writer rounds the top-level benchmark aggregate to six decimal places, while the checker compares it against the full-precision mean using a 1e-7 tolerance. The listed scores and run aggregate are consistent; the six-decimal top-level value triggers the failure.

**Confidence**

High. The artifact records only the top-level aggregate mismatch, and the writer and checker implementations account for the exact observed values and tolerance breach.

**Updated classification proposal**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F8"], "justification": "B-03 produces a false failure because aggregate serialization precision does not match the checker tolerance. F8 covers performance assessment, but the authoritative roadmap identifies no milestone or target version for this reporting precision correction.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Remaining uncertainties**

The evidence establishes the failure mechanism and the correction target, but does not validate a fix. No persistent register was changed.

**Proposed change**

Keep the machine-readable top-level aggregate at full precision, rounding only when formatting reports; alternatively, explicitly allow the maximum error from six-decimal serialization in the checker while still rejecting larger discrepancies. Prefer preserving full precision so the checked field remains the calculated value.

**Regression test**

No test or gameplay was run. A focused acceptance check should feed the saved scores through the aggregate writer and B-03 checker, confirm the stored aggregate remains 0.13546722199839922 (or that an explicitly rounded representation passes within its declared rounding bound), and verify a perturbation beyond that bound still fails.

**Acceptance criteria**

With the saved four normalized scores, B-03 passes and the reported aggregate is consistent with the unrounded mean 0.13546722199839922. If six-decimal serialization is retained, the checker must accept its 0.00000022199839922 rounding difference, and reject a discrepancy greater than the documented rounding allowance plus comparison tolerance.

### R-06 — Inference and response parsing failures

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

ABTI check R-06 warns that inference failure, unexpected cancellation, or response parsing failure occurred. Its examples are clustered at or shortly after the 300-second episode boundaries, with repeated events in Asteroid Capitalist and Off Line; no execution errors or decision timeouts were recorded. The supplied evidence does not distinguish boundary cancellation from an actionable failure during gameplay.

**Source**

ABTI check R-06 and benchmark metrics for run 20261203_1402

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

Unresolved; the warning combines failure types and the listed events do not identify their cause or gameplay impact.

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

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

R-04 reports 1,476 missed decision boundaries. The run has zero decision timeouts and execution errors, and the sampled boundaries include repeated misses in Blarglike near episode start. The evidence does not attribute the misses to a specific cause.

**Source**

Read-only inspection of `gca/gga_benchmark.py` (`_decision_tick` and capture loop), `tools/abti/checks.py` (R-04 count), `tools/abti/scheduling.py` (phase-overlap attribution), the V8.4 run’s deterministic R-04 evidence, and the Blarglike startup trace/screenshots. No gameplay was run and no files were changed.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

R-04’s 1,476 count is computed from gaps between 200 ms ticks at screenshot-capture start: `_decision_tick` rounds elapsed time to a tick and counts intervening ticks. In the sampled Blarglike startup interval, observation 1’s screenshot normalization took 0.195 s (total capture timing 0.204 s), then lifecycle arbitration returned no action while waiting for physical dispatch confirmation. The next capture crossed a tick. R-04’s phase overlap is temporal attribution, not proof that a phase caused a gameplay or score loss. The persisted summary reports zero decision timeouts and execution errors. Blarglike’s saved trace shows prolonged startup/lifecycle uncertainty and missed ticks, but does not establish that the misses caused its score. The supplied Cavebots event ID was not found in its episode trace; the first saved Cavebots miss is a one-tick gap at observation 52.

**Cause assessment**

The confirmed mechanism is cadence accounting: any capture start that lands beyond one or more 200 ms ticks increments the missed-boundary counter, including time spent in capture/normalization and decision processing. This counter does not establish that an agent decision timed out or that a useful action was skipped. The sampled Blarglike startup also has lifecycle arbitration withholding CPU actions pending lifecycle dispatch confirmation, but the artifacts do not show that this accounts for all startup misses or score changes.

**Confidence**

High that the metric counts elapsed 200 ms ticks crossed between capture starts; medium that capture/normalization is a major contributor, based on R-04 phase overlaps and the sampled Blarglike capture; low that missed ticks themselves explain score changes.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "F7 covers real-time scheduling and execution, but the authoritative roadmap does not associate this specific capture-cadence accounting and score-attribution question with a supported milestone or target version. Preserve the existing issue association until owner review; this proposal does not update the persistent register.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The referenced Cavebots event ID and the supplied Cavebots miss count could not be reconciled with the saved episode trace. The examined intervals do not provide a causal comparison that can show whether missed ticks changed either game’s score. R-04 phase overlaps identify concurrent work, not sole causes.

**Proposed change**

Clarify the measurement so it distinguishes missed scheduler ticks from missed agent decisions: record each tick deadline against capture start/completion, decision start/completion, and action scheduling, and classify which work overlapped it. Preserve lifecycle-owned no-action decisions as a separate outcome. If capture normalization is confirmed as the bottleneck, reduce or bound normalization work on the decision path; do not infer a speedup from a lower tick count alone.

**Regression test**

For matched 300-second runs, report per-game missed scheduler ticks, missed/late decisions, capture and normalization duration, and successful action scheduling. Reconcile every skipped tick to recorded timing spans or explicitly unresolved attribution. Compare score and active-gameplay measures against the same-protocol baseline; keep benchmark conditions fixed.

**Acceptance criteria**

Every skipped tick has a recorded deadline and a timing-based phase attribution or explicit unresolved status. The revised metric demonstrably separates scheduler-tick gaps from decision timeouts and omitted/late actions. Any claimed gameplay benefit requires a matched evaluation showing fewer missed/late useful actions and a measurable score or active-gameplay improvement without increased errors or timeouts.

### V81-03 — Score regressions

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Cavebots, Off Line

**Evidence**

Compared with compatible V8.3, the aggregate increased from 0.130450 to 0.135467, but Asteroid Capitalist fell from 0.036458 to 0.024306. Compared with compatible V8.1b, the aggregate fell from 0.168956 to 0.135467; Asteroid Capitalist fell from 0.076389 to 0.024306, Cavebots from 0.493333 to 0.483333, and Off Line from 0.104994 to 0.032010. Each comparison is a single run.

**Source**

ABTI references and regressions for run 20261203_1402; issue register V81-03

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.5

**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. Score differences are observed, but the supplied evidence does not establish a behavioral cause or causal contribution from the configuration changes.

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
