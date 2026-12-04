# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (2), INVESTIGATION (2)

**Counts by severity**

high (4), medium (1)

**Counts by target version**

Unresolved (4), V8.2 (1)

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

Blarglike, Cavebots, Off Line; lifecycle behavior also observed in Asteroid Capitalist

**Evidence**

Current run reports lifecycle uncertainty for 99.5% of Blarglike and 100% of Cavebots; Off Line is recovery-exhausted for 98.6% of the episode. The Off Line episode had three confirmed lifecycle dispatches, one recovery failure and one exhaustion. A final retained frame shows active play and score 39, but does not establish when play began or prove the lifecycle fix. Earlier register evidence includes zero confirmed active gameplay and exhaustion. Current R-11 shows telemetry coverage, not successful confirmation.

**Source**

Read-only inspection of data/experiments/V8.8.5/20261203_2048 episode traces and retained Off Line evidence, lifecycle-state implementation in harnesses/lifecycle.py, and docs/roadmap.md. No gameplay was run and no files were changed.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.5 — lifecycle correctness and ABTI evidence reliability

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the 20261203_2048 traces, Off Line dispatched Space at about 0.41 s and recorded three confirmed lifecycle dispatches, but recorded no successful transition and spent 98.6% of sampled time in recovery_exhausted. The decision trace shows ordinary CPU actions continuing while lifecycle state was recovery_exhausted. Cavebots likewise selected CPU actions while uncertain; Blarglike’s trace shows a CPU start action followed by repeated transition-verification decisions. These traces support CPU fallback under uncertainty/exhaustion. They do not confirm active state from fresh post-dispatch evidence: the retained decisions cite capture=None, and the final Off Line frame with score 39 cannot establish when active play began. The run therefore does not answer the full question affirmatively.

**Cause assessment**

No remaining live root cause is established. Missing capture timestamps in the cited lifecycle decisions prevent trace-level confirmation that active evidence was fresh and post-dispatch. In Off Line, recovery reached its configured three-attempt limit, then CPU decisions continued; bounded exhaustion is evidenced, but successful recovery is not.

**Confidence**

High that CPU decisions continued under uncertainty/exhaustion and Off Line recovery exhausted after bounded attempts. Low on why active confirmation failed; the retained evidence does not establish a cause. Overall investigation remains incomplete.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative roadmap assigns visual lifecycle management to V8.1 and explicitly makes closure of V81-05 acceptance criteria a progression blocker. V8.8.5 contains lifecycle correctness work but states gameplay validation is unchanged; it does not supersede the unresolved V8.1 acceptance.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

No retained Blarglike or Cavebots screenshot evidence was available in the supplied issue evidence to independently inspect those scenes. The available traces establish CPU fallback, but capture=None prevents verifying active-state timing. The Off Line score-39 frame shows active play at that sampled moment only; it does not identify when play began or validate the lifecycle transition.

**Proposed change**

For a follow-up validation, preserve a trustworthy monotonic capture timestamp and source observation/frame identity through the observation path, then require a fresh post-dispatch active signal before recording a successful transition. Keep ordinary CPU action selection available while lifecycle evidence is uncertain or recovery has exhausted; emit separate telemetry for that fallback and for bounded recovery attempts. The present trace does not identify which capture-provenance path failed, so this is a targeted correction proposal, not a confirmed diagnosis.

**Regression test**

The existing run provides partial evidence: CPU actions continue under uncertainty/exhaustion, and Off Line reaches recovery exhaustion after three confirmed lifecycle dispatches. It does not provide the required fresh post-dispatch active confirmation. Acceptance requires a completed benchmark on the affected games with source capture timestamps demonstrably later than dispatch for each confirmed active transition, CPU decisions recorded during uncertainty, and bounded recovery attempts with exhaustion releasing control to ordinary CPU decisions. Keep active confirmation and recovery outcomes independently measurable.

**Acceptance criteria**

Per affected episode, trace at least one active transition supported by certain agent-visible evidence whose capture time is at or after the physical lifecycle dispatch; record CPU-selected decisions during uncertain states; cap lifecycle attempts at the configured limit and show ordinary CPU decisions resume after exhaustion. Report transition confirmation and recovery outcomes separately. The current run does not meet active-confirmation acceptance.

### V81-06 — Rejection cues do not yield attributable penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

Current run observed three rejection cues; all three were unattributed (unattributed fraction 1.0), so no penalty attribution was established. The supplied register evidence says earlier cue/dispatch attribution work remains unverified in a fresh runtime onset; persistent cue deduplication was implemented, but is not validated by this run.

**Source**

Read-only inspection of `data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_cavebots/trace.jsonl` around events 13340–13341 and 17727–17728; screenshot `evidence/frame_00003240.jpg`; `harnesses/hybrid.py` rejection attribution path; `harnesses/lifecycle.py` dispatch eligibility, `RejectionFeedback` deduplication and penalty mapping, and `harnesses/cpu/adaptive_explorer.py` penalty counterfactual selection; `docs/abti-issues.md` V81-06; `docs/roadmap.md` V8.1 and V8.3. No files were modified and no gameplay was run.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.3 — contextual learning and active mechanics discovery

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In run `20261203_2048`, the Cavebots trace contains two explicit `perception.action_rejection_cue` onsets, not three: a defeat summary at observation 1082 and a “can't dig here” cue at observation 1383. The latter screenshot (frame 3240) visibly shows “Error: can't dig here” and “Unreachable block.” Its cue timestamp is marked uncertain, and the unattributed event lists 18 eligible physical dispatches. No `learning.rejection_attributed` or `learning.rejection_penalty_applied` record was found for these cues. The run does not show a penalty changing a subsequent CPU choice. The supplied count of three cues is therefore not reconciled by the trace inspected.

**Cause assessment**

For the explicit digging cue, the runtime deliberately rejects attribution when capture-time ordering is uncertain. Even with a valid timestamp, the 18 competing dispatches shown in the unattributed record would prevent unique attribution unless action-hint filtering narrowed the set. This safety behavior explains why no penalty was applied; the trace does not establish a defect in penalty application after unique attribution. Persistent-cue suppression and the post-penalty CPU selection chain are not demonstrated in this run.

**Confidence**

High that the observed digging cue was correctly left unattributed under the current evidence; low on whether the complete fresh-onset-to-CPU-selection behavior works, because no uniquely attributable onset was observed.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F4", "F8", "F9"], "justification": "The authoritative roadmap preserves V8.1 rejection effectiveness as a progression blocker, but does not establish a supported milestone association for this unresolved runtime chain. V8.3 is a candidate association only; do not promote it from this investigation.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The supplied E-03 evidence says three cues, but only two cue-onset records were found in the inspected Cavebots trace; the third is unidentified. The fresh runtime chain for a uniquely attributable cue, persistent-cue deduplication, penalty application, and next CPU selection remains unconfirmed.

**Proposed change**

Keep the uncertain-timestamp and ambiguous-dispatch safeguards. To close the open behavior, capture a fresh rejection onset with reliable cue capture time and enough action/target provenance to resolve exactly one physical dispatch; verify that the resulting target-specific penalty is applied once and that the next eligible CPU choice changes while unrelated candidates remain unpenalized. Reconcile why E-03 reports three cues while only two cue events appear in the inspected trace.

**Regression test**

Use a deterministic trace replay or focused regression with a fresh, timestamp-certain cue and one uniquely eligible physical dispatch; assert one attribution and one 0.8 penalty for that target, zero penalty for unrelated candidates, no second credit while the cue persists, and a changed next eligible CPU choice relative to the no-penalty counterfactual. Include an ambiguous-dispatch case that remains unattributed. Then validate the chain on a fresh runtime onset without replaying gameplay as part of this investigation.

**Acceptance criteria**

Close only when trace evidence records a fresh cue onset, its reliable capture time, exactly one matching physical dispatch, exactly one target-specific 0.8 penalty, no penalty for unrelated candidates, suppression of duplicate credit while the cue persists, and a changed next eligible CPU choice; retain an ambiguous case with no penalty. The current artifacts do not meet this bar.

### V883-01 — Objective and indicator discovery starvation or validation

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F8, F9

**Affected games**

All four games

**Evidence**

Run 20261203_2048 recorded zero valid indicator-linked discoveries and zero reward events; all V82-02 through V82-10 checks lack qualifying events. Supplied follow-up inspection found the V8.1 minimal response adapter omitted progress_indicators, dropping focused indicator responses before validation. Offline replay accepted 33 of 52 saved proposals; the current pass-through correction has regression coverage, but the run does not demonstrate registration, extraction, reward attribution, or learning.

**Source**

Read-only inspection of data/experiments/V8.8.5/20261203_2048/abti/staged-investigation/issues/V883-01.json, the four episode traces and retained Off Line title screenshot; docs/abti-issues.md V883-01 follow-up; harnesses/hybrid.py response adaptation, validation and registration; harnesses/rewards.py indicator contract; harnesses/cpu/adaptive_explorer.py reward application; and docs/roadmap.md V8.2 scope and acceptance. No files were changed and no gameplay was run.

**Roadmap milestone**

V8.2 — Objective-aligned reward extraction

**Candidate future roadmap associations**



**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The V8.8.5 run routed indicator discovery 21 times and recorded 21 generic validation failures, zero accepted indicator registrations, zero reward events, and zero reward-driven learning updates. The supplied follow-up documents 52 saved proposals: offline validation accepted 33 and rejected 19 for contract issues, but this does not establish what the production pipeline would have registered. The retained Off Line screenshot shows readable instructions identifying score and health as visible progress signals; it is a title screen, so it does not demonstrate live measurement. The current adapter passes through progress_indicators, and regression coverage is reported for parsing and the proposal-to-registry path.

**Cause assessment**

Confirmed for the historical run: adapt_v81_minimal_response omitted progress_indicators, so focused discovery results were dropped before production validation and registration. That explains why this run cannot demonstrate the downstream pipeline. The 33 offline-accepted proposals do not prove they would yield valid measurements or rewards. The adapter correction is present, but benchmark confirmation is still missing.

**Confidence**

High for the historical adapter omission and the absence of end-to-end evidence; medium that the omission fully explains the zero registrations in this run; low for whether the corrected pipeline succeeds in gameplay.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "The trace confirms no accepted indicators or downstream reward-learning evidence, and the historical adapter omission is documented. The correction and offline regression coverage do not satisfy V8.2 gameplay acceptance. V8.2 is explicitly associated by the authoritative roadmap; this proposed classification does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

The inspected benchmark does not confirm corrected-adapter registration, extraction, reward attribution, learning influence, duplicate prevention, runtime budget, or offline alignment. The offline 33/52 validation result does not establish that those proposals produce valid measurements or rewards. Evaluator isolation is not demonstrated end to end because no reward records were produced.

**Proposed change**

The pass-through correction is present. For confirmation, run the authorized standard benchmark and retain per-request proposal counts and rejection reasons, accepted indicator IDs and provenance, measurements, reward events, physical-dispatch attribution, learning updates and deduplication evidence. Preserve evaluator isolation and report extraction latency and offline reward/progress alignment. The 33 offline-accepted proposals are useful candidates for analysis, not proof of valid reward outcomes.

**Regression test**

No tests were run in this investigation. The supplied project follow-up reports regression coverage for ProgressIndicator parsing and the production proposal-to-registry path. The benchmark itself reports zero registrations and zero downstream reward or learning records. V82-09 has zero runtime samples; V82-10 has zero reward/progress pairs. No evaluator leak is reported, but with zero reward records isolation is not demonstrated end to end.

**Acceptance criteria**

A subsequent complete four-game benchmark should record, per discovery request, proposed, rejected-with-reason and accepted counts; show provenance-backed registration and measurement for each suitable visible indicator; and show reward-to-physical-dispatch-to-learning lineage for any attributed outcome, with zero duplicate updates. Report zero evaluator-only fields entering the reward path, extraction processing p95 at or below 0.020 s, and at least three offline reward/progress pairs with directional agreement of at least 0.5. Explicitly mark games or intervals without a suitable visible indicator as empty outcomes. Until those artifacts exist, objective/reward learning and evaluator isolation remain unconfirmed.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-02 — Decision boundary overruns and missed-boundary causes

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots; Asteroid Capitalist

**Evidence**

The current run missed 79 decision boundaries in Cavebots: 46 overlapped recognition, 31 CPU assessment/selection, and 2 both. The run’s earlier trace analysis also attributes misses to phases, but does not establish a fix’s effect. Earlier register evidence reports 64 Cavebots misses and one Asteroid Capitalist miss. Current score comparison shows Cavebots declined 0.0716667 against compatible V8.8.4; the supplied evidence does not establish a causal link to missed boundaries.

**Source**

Read-only review of data/experiments/V8.8.5/20261203_2048 and data/experiments/V8.8.4/20261203_2006 Cavebots traces, the retained V8.8.5 Cavebots screenshot, docs/abti-issues.md V81-02/V883-04 and V8.8.5 follow-up, docs/roadmap.md V8.8.5 scope, harnesses/hybrid.py phase instrumentation, and harnesses/cpu/adaptive_explorer.py selection logic. No gameplay was run and no files were changed.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.5 — lifecycle correctness and ABTI evidence reliability; timing attribution and runtime-performance validation

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

The V8.8.5 Cavebots trace records 79 missed boundaries across 56 events. Its recorded phase overlaps are recognition 46, CPU assessment/selection 31, and both 2. In missed intervals, CPU assessment/selection averaged 0.1805 s and peaked at 0.2149 s; recognition averaged 0.1679 s and peaked at 0.2028 s. Lifecycle/rejection and action-effect processing were each below 1 ms in the sampled intervals. Matched V8.8.4 Cavebots evidence records 44 missed boundaries; CPU averaged 0.1840 s and recognition 0.1580 s in its missed intervals. The V8.8.5 run therefore does not show fewer misses. The documented recognition optimization was applied after that run, so its effect is unmeasured. A retained late-run screenshot shows the Cavebots playfield with an “Unreachable block” tooltip, but does not identify the source of CPU selection time.

**Cause assessment**

Partially established. Recognition and CPU assessment/selection both consume enough time to overlap the 200 ms decision cadence. The measured CPU phase is substantial, while adjacent action-effect, lifecycle/rejection and arbitration phases are negligible. Source inspection shows CPU selection can perform additional counterfactual selections when guidance or penalties are active. The available trace does not include finer-grained timings or the relevant state needed to confirm which selection work caused each spike. The Cavebots score decline cannot be causally attributed to missed boundaries from these traces.

**Confidence**

Moderate that both measured phases contribute to missed boundaries; low on the exact CPU-selection sub-operation and on any effect of the recognition optimization. Post-optimization confirmation is unavailable.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The cause and effect of the optimization remain unconfirmed. The authoritative V8.8.5 milestone covers lifecycle correctness and ABTI evidence reliability and explicitly does not include gameplay validation; it does not establish a supported runtime-performance milestone association. This investigation does not change the persistent register.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

No post-optimization gameplay trace is available, and existing CPU phase timings do not split selection into its internal operations. Thus the requested optimization effect and exact CPU-spike cause cannot be confirmed. Memory consulted: MEMORY.md lines 55-78 (historical GCA ABTI context; current artifacts and implementation were independently inspected).

**Proposed change**

Keep the issue open. Add sub-phase timing around CPU candidate scanning, guided/counterfactual selection, penalty comparison, and feature/context construction, with candidate counts and guidance/penalty state correlated to each decision. Then compare matched Cavebots traces using the recognition optimization against the pre-optimization baseline. Do not claim that the optimization reduced misses or that missed boundaries caused the score decline until measured.

**Regression test**

For a matched before/after Cavebots comparison, verify the configured game, duration, seed, agent/model and runtime settings; record every skipped boundary with adjacent decision phase timings. Report total missed boundaries and counts attributable to recognition, CPU selection and overlap, plus CPU and recognition phase p50/p95/max. The existing matched V8.8.4/V8.8.5 traces are a baseline comparison only; they do not test the later optimization.

**Acceptance criteria**

Evidence is complete when every skipped boundary has a timing attribution or an explicit unresolved attribution; a matched post-optimization Cavebots run demonstrates fewer missed boundaries than the 44-boundary V8.8.4 reference under the same protocol; and CPU sub-phase measurements identify the dominant assessment/selection work. Treat the result as a speedup only if the measured reduction is repeatable and the benchmark configuration is matched.

### V81-03 — Score regressions

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Cavebots; Asteroid Capitalist; Off Line

**Evidence**

Against compatible V8.8.4, aggregate normalized score decreased from 0.0709692 to 0.0638228. Cavebots fell 0.0716667, while Asteroid Capitalist improved 0.0086806, Blarglike improved 0.0011099, and Off Line improved 0.0332907. Earlier historical comparison also records declines for Cavebots, Asteroid Capitalist, and Off Line against V8.1b, which is explicitly incompatible context. Both comparisons are single runs and do not establish cause or significance.

**Source**

Run 20261203_2048 compatible reference comparison and regressions; docs/abti-issues.md V81-03 and V8.8.5 follow-up.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.5 — lifecycle correctness and ABTI evidence reliability

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unknown; the supplied run does not establish a behavioral cause. Cavebots’ missed boundaries and lifecycle uncertainty are concurrent evidence, not proven causes of its score change.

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
