# Improvements

**Counts by category**

CAPABILITY_GAP (2), DEFECT (2), INVESTIGATION (4)

**Counts by severity**

high (5), medium (3)

**Counts by target version**

Unresolved (7), V8.2 (1)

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

All four games, especially Off Line

**Evidence**

Lifecycle state was uncertain for 100% of Asteroid Capitalist and Cavebots samples, and 99.53% of Blarglike samples. Off Line was in recovery_exhausted for 98.6% of samples; recovery was exhausted for 295.399/299.599 seconds. The register already tracks absent positive lifecycle confirmation and exhausted recovery, and says acceptance requires verified active evidence, bounded recovery, and CPU fallback under uncertainty.

**Source**

Read-only inspection of V8.8.4 episode traces and retained startup screenshots under data/experiments/V8.8.4/20261203_2006; lifecycle arbitration and positive-evidence logic in harnesses/lifecycle.py; V8.8.4 scope in docs/roadmap.md. No gameplay or file changes.

**Roadmap milestone**

V8.8.4

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In V8.8.4, lifecycle evidence shows no positive gameplay evidence for Asteroid Capitalist and Cavebots at startup; the retained screenshots show Asteroid Capitalist loading and Cavebots at its PLAY menu. Blarglike briefly appears as title, then uncertain. Off Line’s retained startup screenshot clearly says “press space to start.” The trace confirms Space was physically dispatched and completed, but lifecycle remained title and entered recovery_exhausted at 4.4 s after the retry limit. After that, ordinary CPU actions continued; CPU suppression was zero. Off Line’s evaluator score rose to 27 by 5 s, showing apparent gameplay progress despite the exhausted lifecycle label. The supplied metrics report no confirmed active time in any game.

**Cause assessment**

The lifecycle evidence path failed to convert visible or behavioral signs of play into positive active evidence. It appears to depend on fresh OCR HUD text, learned visual lifecycle signatures, or explicit agent-visible confirmation; a screen change, successful start input, and score progression alone do not establish active state. For Off Line, the title/start attempt was dispatched, but bounded transition verification expired without confirmation and latched recovery_exhausted. Since CPU actions continued and score rose, this exhaustion reflects lifecycle-state confirmation failure rather than proof that the game remained unstarted. The precise reason each game's available observations failed to produce active evidence is not fully confirmed from the selected trace intervals.

**Confidence**

High that lifecycle state and actual gameplay diverged for Off Line; medium that the same evidence-path gap explains all three unconfirmed games. Low on the specific missing evidence producer for Asteroid Capitalist and Cavebots because their complete interval-level OCR and lifecycle request/response chains were not confirmed here.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The issue remains open because the run has zero lifecycle-confirmed active time and Off Line enters recovery exhaustion. The authoritative roadmap defines V8.8.4 lifecycle arbitration, but the supplied issue has no candidate roadmap association and does not establish that milestone as the supported owner for this issue; retain Unresolved pending owner review.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

Not confirmed whether the startup screenshot references correspond to the exact observations used for every lifecycle decision, nor which OCR/signature/explicit-confirmation subpath failed across all three games. Offline inspection did not establish the full active-evidence chain or independently validate CPU fallback in the uncertain cases. Persistent issue-register status is unchanged; this is an investigation proposal only.

**Proposed change**

Keep lifecycle recovery bounded, but on expiry return control to ordinary CPU decisions while continuing lifecycle observation. Add evidence paths that can confirm active play from fresh post-dispatch observations, including validated game-visible HUD or agent-visible gameplay changes, and preserve source frame/timestamp attribution. Do not treat evaluator-only score as agent evidence. Record why candidate active evidence was rejected so the three uncertain cases can be distinguished.

**Regression test**

On saved-trace or deterministic fixture replay, verify fresh positive active evidence transitions to active only when captured after the relevant lifecycle dispatch; stale or pre-dispatch evidence must not confirm it. Verify Off Line’s visible Space start is dispatched, bounded verification expires within the configured limit, ordinary CPU decisions continue under uncertainty, and no recovery_exhausted interval persists after valid active evidence. In the next authorized standard benchmark, acceptance requires positive active evidence in the affected episodes, bounded recovery, and CPU fallback under uncertainty; report lifecycle state durations and recovery exhaustion duration per game.

**Acceptance criteria**

All affected episodes provide source-bound positive active confirmation after the relevant dispatch; recovery remains within its configured retry/time bound; uncertainty or exhausted recovery does not suppress ordinary CPU decisions. For the next benchmark, record active-confirmation latency and recovery-exhausted seconds per episode. The current run does not meet confirmation acceptance, although Off Line demonstrates CPU fallback and apparent score progress.

### V883-01 — Objective and indicator discovery, validation, and reward pipeline remain unverified

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F8, F9

**Affected games**

All four games

**Evidence**

V82-01 reports zero valid objective-linked indicator discoveries (0/0); V82-02–V82-10 have insufficient evidence. The register documents prior objective/indicator discovery starvation and validation failures and requires a complete benchmark showing valid objective commit, tracked indicators, reward attribution, and learning. The supplied run does not establish those acceptance outcomes.

**Source**

Read-only evidence: `data/experiments/V8.8.4/20261203_2006/episodes/*/trace.jsonl` (objective commits, capability validation failures, and absence of indicator registration/reward/update events); ABTI V82-01–V82-07 metrics supplied with the issue; `harnesses/hybrid.py` around lines 6380–6408 and 6666–6667; `harnesses/rewards.py` `ObjectiveRewardEngine.register` and reward attribution paths; `docs/roadmap.md` V8.2 scope and acceptance.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

All four episodes committed a structured objective (`strategy.objectives`: Cavebots line 1319, Asteroid Capitalist 2977, Off Line 2013, Blarglike 1849). Each episode then had five `indicator_discovery` requests, all ending in `capability.validation_failed` with “indicator discovery returned no valid visible indicators.” No `reward.indicators_discovered` event was recorded. Run metrics show zero objective reward events and zero internal objective reward updates for every episode; no objective reward was attributed to a physical dispatch. Thus no episode completed the requested objective-to-indicator-to-reward-to-learning chain, and there is no exactly-once update to confirm. The retained initial screenshots do not establish the later discovery attempts’ visual inputs.

**Cause assessment**

Objective understanding succeeded, but indicator discovery did not produce any indicator accepted by validation. The trace records the generic empty-valid-indicators failure, not the model’s raw indicator response or per-item rejection details, so it cannot distinguish an empty model result from malformed or unsupported indicator output. Without registered indicators, measurement, reward attribution, and objective-reward learning could not follow. The implementation registers only valid `ProgressIndicator` results from the separate indicator-discovery response; textual `progress_indicators` in the committed objective model are not themselves registered.

**Confidence**

High that the end-to-end path did not complete in this run; low on the precise reason the model outputs were unusable.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F1", "F8", "F9"], "justification": "The authoritative roadmap assigns objective-aligned indicator discovery, reward attribution, and learning to V8.2. The run demonstrates objective commits but no accepted indicators or downstream objective-reward updates, so V8.2 benchmark acceptance remains unverified. This is a proposed classification only; it does not change the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The trace does not retain raw indicator-discovery responses or the later screenshots used by those requests. The exact failure mechanism (no indicators returned versus proposed indicators rejected) therefore remains unresolved. This investigation is incomplete on that causal detail; no register update was made.

**Proposed change**

Preserve the committed objective, but make indicator discovery diagnostics expose a bounded, privacy-safe result summary and a specific rejection reason for each proposed indicator. Ensure the discovery prompt and validator agree on the `ProgressIndicator` fields and accepted objective IDs; when a committed objective already contains visible, measurable indicator evidence, explicitly convert and validate it through the same registration path or request a corrected discovery result. Keep reward attribution limited to eligible physical dispatches and enforce event-ID deduplication before applying learning.

**Regression test**

In a deterministic, offline fixture with one valid objective and one indicator-discovery response, verify: the indicator is registered with its objective ID and source observation; two temporally valid measurements can produce a reward; attribution references an eligible physical dispatch; replaying the same reward event produces no second learning update. Add negative cases for empty, malformed, stale-observation, and invalid-objective indicators. No tests or gameplay were run for this investigation.

**Acceptance criteria**

For each of the four fixed benchmark episodes, record at least one valid committed objective, at least one registered objective-linked indicator with visible region and source observation, valid tracked measurements, a reward attributed to a physical dispatch, and exactly one learning update for that reward event. ABTI must report the counts and pass V82-01–V82-07; no evaluator-only score may enter gameplay reward inputs. Keep raw result detail sufficient to explain every rejected indicator.

### V883-02 — Lifecycle HUD recognition and cross-episode freshness need live verification

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games; especially Off Line; cross-game runtime

**Evidence**

Asteroid Capitalist and Cavebots remained 100% uncertain; Blarglike was 99.53% uncertain; Off Line was 98.6% recovery_exhausted. This run does not show the expected lifecycle transitions or active-play confirmation. The register records stale lifecycle OCR across episodes and requires live verification of lifecycle transitions and CPU fallback.

**Source**

Read-only inspection of data/experiments/V8.8.4/20261203_2006/episodes/*/trace.jsonl, harnesses/hybrid.py (HybridHarness.activate), harnesses/lifecycle.py (VisualLifecycleManager.reset and OCR freshness/source checks), docs/roadmap.md (V8.8.3–V8.8.4), and docs/abti-issues.md (V883-02). No files were modified and no gameplay was run.

**Roadmap milestone**

V8.8.4

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The V8.8.4 trace has no evidence that fresh HUD OCR drove an active-gameplay transition in any of the four episodes. Asteroid Capitalist remained uncertain (100%); Cavebots remained uncertain (100%); Blarglike changed title→uncertain and spent 99.53% uncertain; Off Line changed title→recovery_exhausted and spent 98.6% exhausted. The recorded lifecycle evidence cites unchanged startup frames or no positive evidence; the sampled decisions report zero active gameplay. The trace does not record OCR source details needed to verify whether fresh HUD evidence was observed and rejected, or was unavailable.

**Cause assessment**

The run confirms that lifecycle state did not reach active play, but does not establish why HUD evidence failed to produce that transition. Cross-episode evidence reuse is not shown: HybridHarness.activate resets the lifecycle manager, and VisualLifecycleManager.reset clears OCR text and its source, state, evidence key, recovery counters, and metrics. Inference from this implementation cannot prove that the run’s OCR inputs were episode-local because their source records are absent from the relevant trace.

**Confidence**

High that no active lifecycle transition was recorded in these episodes; moderate that the shown reset path prevents lifecycle OCR state reuse; low on the cause of missing confirmation and on end-to-end episode isolation in this run.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The run reproduces the missing active-state confirmation, while implementation inspection shows explicit episode reset and source freshness checks. Missing OCR source records prevent determining whether HUD evidence was fresh, unavailable, or improperly rejected, and the run cannot verify live cross-episode isolation. V8.8.4 is the supported association because its roadmap scope explicitly covers lifecycle arbitration and source-bound evidence; target version remains unresolved pending live verification.", "roadmap_milestone": "V8.8.4", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The direct trace evidence does not include OCR payloads or source episode/timestamp records for the decision intervals, so the investigation cannot resolve whether fresh HUD evidence was present or whether any OCR result crossed an episode boundary. The reset implementation is encouraging evidence, not runtime confirmation.

**Proposed change**

Retain the per-episode reset and source freshness checks. Add trace evidence for each lifecycle OCR decision containing source observation ID, source episode ID, capture time, age, freshness result, and whether that evidence affected the selected state. Verify that asynchronous OCR results from a prior episode are discarded when they complete after activation of a new episode.

**Regression test**

On a later authorized benchmark, inspect lifecycle evidence around startup and any observed title-to-play or recovery-to-play transitions for all four episodes. Confirm each accepted HUD source belongs to the current episode and is within the configured freshness bound; confirm stale or prior-episode OCR is rejected. This investigation did not run tests or gameplay.

**Acceptance criteria**

For every lifecycle transition claimed as HUD-confirmed, trace evidence identifies a current-episode source observation with a valid capture timestamp and freshness decision, and the selected state cites that source. Zero prior-episode OCR results influence a later episode. Until such trace evidence exists, live HUD recognition remains unverified.

### V883-05 — Persistent rejection cue deduplication awaits live verification

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F4, F9

**Affected games**

Cavebots

**Evidence**

Cavebots recorded zero action rejections, so this run does not verify whether a persistent cue is credited only once. The register says V883-05 deduplicates a cue/physical-dispatch pair, with benchmark verification still pending; V81-06 remains open for the full fresh-onset penalty and selection behavior.

**Source**

Cavebots per-game metrics; F9-04; issue register entries V883-05 and V81-06

**Roadmap milestone**

V8.8.4

**Candidate future roadmap associations**

V8.3

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No qualifying rejection cue occurred in the current run; live deduplication behavior is unobserved.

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

### V81-06 — Rejection cues do not demonstrate effective target-specific penalties

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

The current run recorded zero action rejections in Cavebots and F9-04 was not applicable, so it supplies no fresh cue-onset evidence. The issue register keeps V81-06 open until a fresh runtime onset demonstrates a target-specific penalty, avoids penalizing unrelated actions or duplicating penalties for persistent cues, and changes the next eligible CPU selection. V883-05 already consolidates duplicate cue/dispatch attribution.

**Source**

Read-only inspection of Cavebots trace events around observations 1416, 1420 and 1444; retained frame 3298; `harnesses/hybrid.py` rejection-cue attribution; `harnesses/lifecycle.py` `RejectionFeedback`; `harnesses/cpu/adaptive_explorer.py` penalty selection; `docs/abti-issues.md` V81-06; authoritative `docs/roadmap.md` V8.3 and V8.8.4. No gameplay was run and no files were changed.

**Roadmap milestone**

V8.8.4

**Candidate future roadmap associations**

V8.3

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

A fresh rejection cue was visible in retained frame 3298: “Error: can’t dig here” beside an “Unreachable block” (Cavebots trace line 18666; screenshot `episodes/20261203_2006_r01_cavebots/evidence/frame_00003298.jpg`). The cue record marks its capture timestamp uncertain. Attribution therefore produced no eligible candidates and marked the cue unattributed; a separate diagnostic listed 18 possible physical dispatches. No rejection penalty or rejection-driven selection-change event followed. The trace also records the signature as sourced from observation 1393 while the cue was observed at 1444. I found no evidence here that an unrelated candidate was penalized or that a persistent cue was double-credited.

**Cause assessment**

The runtime conservatively blocks rejection attribution when cue capture ordering is uncertain. In this onset, that gate prevented any candidate from being eligible; even with a valid timestamp, the recorded dispatch set was not uniquely attributable (18 candidates). Thus the target-specific penalty and next-choice effect could not be confirmed. This is consistent with the attribution safeguards, but leaves the runtime chain unproven.

**Confidence**

High that the chain did not occur for the inspected fresh cue; medium on the underlying cause because the trace does not establish why the source timestamp was uncertain or identify which of the 18 dispatches caused the visible rejection.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F4", "F8", "F9"], "justification": "V8.3 explicitly covers contextual learning from rejection, while V8.8.4 provides the current source-frame attribution correction. The trace confirms a fresh cue but not the required penalty-to-selection chain; the target version remains unresolved pending further evidence. This is a proposed classification only and does not change the persistent register.", "roadmap_milestone": "V8.3", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The record does not reveal why cue capture timestamps are uncertain or which dispatch caused the rejection. The screenshot confirms the rejection text and target context, but cannot establish causal timing by itself.

**Proposed change**

Preserve reliable capture-time and source-frame provenance through visual recognition so valid causal ordering is available. Where ordering is valid but multiple dispatches remain eligible, use supported action hints and target evidence to narrow attribution; retain the current fail-closed behavior when uniqueness is not established. Do not penalize other candidates or reapply a penalty for a persistent cue.

**Regression test**

On a fresh Cavebots rejection onset with trustworthy capture ordering and uniquely supported dispatch, verify exactly one 0.8 penalty for the attributed action/target, zero penalty for unrelated candidates, no duplicate credit while the cue persists, and a changed next eligible CPU choice against the no-penalty counterfactual. Also verify that uncertain ordering or ambiguous dispatch remains unattributed and causes no penalty.

**Acceptance criteria**

Incomplete: the inspected run confirms fresh cue recognition and safe non-attribution, but cannot confirm the requested target-specific penalty or subsequent selection change. Keep V81-06 open until one fresh runtime onset satisfies the measurable checks above.

### V883-04 — Cavebots missed-boundary cause remains unmeasured

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

This run records 44 missed decision boundaries overall and shows repeated Cavebots misses, while aggregate execution errors and decision timeouts are zero. The register's V883-04 records phase attribution as unresolved; this run's supplied data contains no phase spans identifying the dominant cause.

**Source**

R-04; metrics; issue register entry V883-04

**Roadmap milestone**

V8.8.4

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

Unresolved because the supplied evidence lacks decision-phase spans for the missed boundaries.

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

### V81-02 — Decision boundary overruns and missed decisions

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

R-04 warns that 44 decision boundaries were missed, with examples from Cavebots at 284.0–289.8 s. Aggregate decision timeouts and execution errors are zero. The supplied evidence does not identify a cause; R-09 and R-10 are insufficient evidence. The register records earlier boundary overruns in Cavebots and Asteroid Capitalist.

**Source**

R-04, R-09, R-10; issue register entry V81-02; run 20261203_2006

**Roadmap milestone**

V8.8.4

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

Unresolved. This run reports no decision-phase attribution for missed boundaries.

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

### V81-03 — Score regressions against prior benchmarks

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Cavebots, Off Line, Asteroid Capitalist, Blarglike

**Evidence**

Aggregate score is 0.070969. Against compatible V8.8.3, Cavebots fell by 0.213333, Off Line by 0.014085; Asteroid Capitalist rose by 0.001736 and Blarglike remained 0. Against historical V8.1b, all four scores are lower, but that comparison is marked incompatible. The register records unresolved score regressions from earlier runs.

**Source**

Run 20261203_2006 regression/reference data; issue register entry V81-03

**Roadmap milestone**

V8.8.4

**Candidate future roadmap associations**

V8.5

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. Score differences establish outcomes but do not identify behavioral causes; this run changes benchmark version and configuration context.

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
