# Improvements

**Counts by category**

CAPABILITY_GAP (2), DEFECT (1), INVESTIGATION (3)

**Counts by severity**

high (3), medium (3)

**Counts by target version**

Unresolved (2), V8.1 (2), V8.8.3 (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation and recovery exhaustion remain unresolved

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Blarglike, Cavebots, Off Line; prior evidence also includes Asteroid Capitalist

**Evidence**

In this run, Blarglike was uncertain for 99.5% of the episode, Cavebots for 100%, and Off Line was recovery-exhausted for 98.6%. Active gameplay was not confirmed for those three games. The register also records unresolved stale lifecycle OCR across episodes under V883-02; consolidate that lifecycle evidence here. These findings do not establish that stale OCR caused the current uncertainty or exhaustion.

**Source**

Read-only inspection of the V8.8.5 run traces, lifecycle metrics, and retained startup screenshots for Blarglike, Cavebots, and Off Line; focused review of harnesses/lifecycle.py and harnesses/hybrid.py; docs/roadmap.md V8.1 and V8.8.5 acceptance; docs/abti-issues.md V81-05 and V883-02. No files modified and no gameplay or tests run.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.5 lifecycle correctness and ABTI evidence reliability

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Blarglike’s retained frame shows a loading screen; its trace records no active transition and reports 99.53% uncertainty. Cavebots’ retained frame shows the PLAY menu, while its trace reports 100% uncertainty and continues making CPU decisions and dispatching inputs. Off Line’s retained frame shows the title prompt “press space to start” and a numeric Score/Highscore HUD. The trace records three dispatched Space attempts, then recovery_exhausted for 295.4 seconds; CPU actions continue and the metric reports zero CPU suppression. The trace reports zero recognized Off Line signatures. These observations answer the CPU-fallback part affirmatively for the supplied episodes, while active play is not confirmed in any of the three. Evaluator score changes cannot serve as agent-visible confirmation.

**Cause assessment**

For Off Line, the retry limit is reached after three dispatched start attempts without positive agent-visible lifecycle evidence, and the state remains recovery_exhausted. The initial screenshot’s numeric HUD is a possible fresh OCR cue, but the available trace does not show OCR provenance or whether OCR ran, recognized it, or was rejected. Blarglike’s retained screenshot is still loading, and Cavebots’ is a PLAY menu; neither sampled image establishes a later transition or whether a later fresh active cue was available. Thus the evidence explains Off Line’s bounded retry exhaustion mechanism but cannot establish why those cues failed or explain the full-episode uncertainty in Blarglike and Cavebots.

**Confidence**

Medium-high for Off Line’s three-attempt exhaustion and continued CPU decisions; high that the supplied Blarglike and Cavebots screenshots do not confirm active play. Low for the missing-cue mechanism and any cross-game causal explanation.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative roadmap retains lifecycle confirmation, bounded recovery, and uncertainty-safe CPU play as V8.1 acceptance criteria and identifies V81-05 as a progression blocker. The V8.8.5 milestone covers lifecycle evidence correctness but explicitly excludes gameplay validation; this run does not support re-association or closure. This is a proposal only and does not change the persistent register.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The trace lacks OCR source records needed to determine whether Off Line’s visible numeric HUD was processed and accepted or rejected. Later retained screenshots for all three games are unavailable in the cited evidence, so later active visual cues cannot be confirmed. The startup/loading/menu samples do not establish what the agent saw during the remaining episode intervals. The current evidence also cannot attribute Blarglike or Cavebots’ persistent uncertainty to stale OCR; V883-02 remains related historical evidence, not an established cause here.

**Proposed change**

In a future approved correction, preserve source capture time, episode/frame identity, and OCR/signature provenance in lifecycle evidence so fresh-cue acceptance or rejection can be diagnosed. Ensure a fresh numeric HUD or other applicable active cue can confirm active play while retaining stale-evidence rejection and terminal/loading precedence. Keep recovery retries bounded, verify each dispatched action against a new observation, and ensure exhaustion yields to ordinary CPU decisions; consider a bounded alternate public start action when repeated inputs leave the startup screen unchanged.

**Regression test**

Offline regression should verify that fresh, episode-matched numeric-HUD OCR or a clear active signature transitions to active; stale or pre-dispatch evidence does not; and ineffective start attempts reach bounded exhaustion while ordinary CPU decisions remain available and later valid active evidence can still transition state. Validate with an approved benchmark that records transition screenshots and OCR/signature provenance for Blarglike, Cavebots, and Off Line.

**Acceptance criteria**

Close V81-05 only after an approved valid benchmark shows fresh agent-visible positive active evidence yielding active state, bounded recovery yielding to CPU play under uncertainty, and traceable evidence provenance for the relevant lifecycle transitions. Current artifacts do not confirm active-play cues or explain their absence across all three games.

### V81-06 — Rejection cues remain unattributed, preventing validated penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

E-03 reports three rejection cues, all unattributed. The register records this issue as open pending a fresh onset that demonstrates uniquely supported dispatch attribution, a target-specific penalty, and a changed next eligible CPU choice. This run does not show those outcomes.

**Source**

Read-only trace intervals around Cavebots observations 1082 and 1383; retained screenshot frame_00003240.jpg; attribution logic in harnesses/hybrid.py; dispatch compatibility and action identity logic in harnesses/lifecycle.py; penalty selection in harnesses/cpu/adaptive_explorer.py; authoritative criteria in docs/roadmap.md and current V81-06 entry in docs/abti-issues.md.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.3 contextual learning and active mechanics discovery

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Read-only inspection of the Cavebots trace found a defeat-screen cue at observation 1082 whose text explicitly says no specific action is visibly identified; it has no reliable eligible dispatch and is recorded unattributed. At observation 1383, the retained screenshot shows “Error: can’t dig here” and “Unreachable block,” but the cue timestamp is marked uncertain. The attribution path deliberately rejects uncertain time ordering. Its unattributed record lists 18 dispatch IDs from history, not a uniquely supported causal action set. No target penalty or subsequent selection change is evidenced. The supplied E-03 reports three unattributed cues; the inspected trace excerpt directly exposes two cue/unattributed pairs.

**Cause assessment**

The visible error at observation 1383 is potentially target-specific, but the source capture time is uncertain, so the implementation correctly refuses to infer causality from dispatch ordering. The observation 1082 defeat summary is not itself an action rejection. The trace therefore does not support a unique physical dispatch or safe target-specific penalty; it also does not prove that all three reported cues failed for the same reason.

**Confidence**

High that the acceptance chain is unconfirmed and that uncertain cue timing blocks the 1383 attribution; medium on the full cause across all three E-03 cues because only two pairs were directly inspected.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F4", "F8", "F9"], "justification": "V8.1 explicitly requires confirmed rejection attribution and matching-action selection change; V81-06 remains an open progression blocker. The supplied candidate V8.3 association is a dependency/follow-on, not the authoritative milestone for this issue.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The fresh runtime acceptance condition remains unconfirmed. Only two of the three E-03 cue/unattributed pairs were directly exposed by the targeted trace query; no gameplay was run and no files or persistent register were changed.

**Proposed change**

For rejection cues intended to drive learning, preserve a trustworthy capture timestamp and cue source observation through visual/OCR processing; when ordering is uncertain, retain the cue for diagnosis and do not penalize. Emit the actual eligible dispatch set and each exclusion reason so an empty or ambiguous result is auditable. For a uniquely matched cue, apply one penalty only to its action identity and target, deduplicate persistent-cue repeats, and leave unrelated candidates untouched.

**Regression test**

In a fresh runtime trace, verify one explicit rejection onset has a reliable capture boundary and links to exactly one preceding physical dispatch; verify exactly one 0.8 target-specific penalty, zero penalties for unrelated candidates, no extra penalty while the cue persists, and a changed next eligible CPU selection versus its unpenalized counterfactual. Include an uncertain-timestamp case that remains unattributed and applies no penalty.

**Acceptance criteria**

Close only when the complete fresh-runtime chain is present in trace evidence: cue/source and capture time, unique physical dispatch, one 0.8 penalty on its action/target, no unrelated or duplicate penalties, and a changed next eligible selection. Historical replay or source-level logic alone is insufficient.

### V883-01 — Objective and indicator discovery remain unverified in gameplay

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F8, F9

**Affected games**

All four games

**Evidence**

V82-01 reports zero valid objective-linked indicator discoveries; V82-02–V82-09 have no records to assess the reward pipeline, attribution, learning, isolation, or runtime budget. V82-10 has zero reward events and no alignment pairs. The run does not provide evidence of successful indicator registration or reward learning.

**Source**

Read-only review of the four `trace.jsonl` files under `data/experiments/V8.8.5/20261203_2048/episodes/`, their indicator-discovery model responses and validation events; `harnesses/hybrid.py` indicator parsing and trace emission; `harnesses/rewards.py` `ProgressIndicator.from_mapping`; `docs/roadmap.md` V8.2 acceptance; `docs/abti-issues.md` V8.8.3 correction/status. No gameplay was run and no files were changed.

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.2 objective-aligned reward extraction

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The four V8.8.5 traces contain 21 indicator-discovery responses: 20 proposed indicators and one empty response. None registered; there are no indicator-discovery acceptance events, tracked measurements, reward events, or reward-learning updates. Objective models were committed in all four episodes. Specific proposals violate visible validation rules: Cavebots proposals use normalized regions extending beyond the screenshot (for example, y=0.92 with height=0.98); Blarglike includes a region extending past the lower boundary; Off Line includes regions whose x+width exceeds 1. Some Asteroid Capitalist proposals reference objective IDs absent from the committed model. The trace records only a generic “no valid visible indicators” failure for each request, despite code that can emit per-indicator rejection reasons.

**Cause assessment**

Responses were not simply empty: most contained proposals, but proposals were rejected during indicator validation. Confirmed invalid regions and objective-ID mismatches account for some rejections. The evidence does not establish why every otherwise plausible proposal was rejected: persisted trace summaries omit per-indicator validation reasons, and this prevents identifying the full mix of rejection causes. With no registered indicators, the reward and learning stages had no inputs to process.

**Confidence**

High that discovery responses were predominantly nonempty and that no objective-reward learning was demonstrated; medium on the contributing rejection causes; low on any single complete root cause.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "The run confirms the V8.8.3 discovery/validation correction remains unverified in gameplay and that V8.2’s objective-reward pipeline receives no indicators or learning evidence. V8.2 is the authoritative roadmap association for reward extraction; V8.8.3 remains the current correction target. Keep progression blocked pending an end-to-end benchmark.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.3"}

**Remaining uncertainties**

The exact per-proposal rejection causes are not fully recoverable: although the implementation records individual validation errors in memory, the persisted discovery summary reports only aggregate counts and the generic no-valid-indicators failure. Thus the evidence cannot establish whether every otherwise plausible proposal was rejected, or demonstrate successful reward attribution and learning. The proposed classification is investigative evidence only; the persistent issue register was not changed.

**Proposed change**

Preserve the per-indicator validation failures in trace evidence, including indicator index, concise reason, and relevant objective IDs and region bounds. Correct the observed proposal issues by constraining normalized regions to the screenshot and requiring objective IDs from the accepted objective model. Keep empty proposals distinct from nonempty-but-rejected proposals. Then use the standard four-game benchmark to verify the full chain: objective commit, accepted and tracked indicators, measurements, reward events attributed to physical executions, and corresponding learning updates.

**Regression test**

Not run, per the read-only/no-gameplay scope. The requested end-to-end benchmark cannot be confirmed from this run: all four episodes lack registered indicators and downstream reward or learning evidence.

**Acceptance criteria**

On a complete standard four-game benchmark, each episode with a visible measurable objective indicator records a committed objective, at least one accepted tracked indicator with valid provenance, subsequent measurements, at least one reward event attributed to a recorded physical execution, and a corresponding nonduplicate learning update where learning is enabled. Every rejected proposal records its specific validation reason; empty responses are explicitly distinguished. Confirm evaluator isolation and report the existing V8.2 runtime-budget metric.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-02 — Missed decision boundaries recur; phase attribution is available

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

R-04 reports 79 missed decision boundaries, with phase overlaps attributed to recognition (46), CPU (31), and CPU plus steady capture (2). This confirms phase attribution is available in this run; it does not establish which phase is the dominant cause or that a specific phase caused the score regression.

**Source**

Read-only inspection of `data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_cavebots/trace.jsonl`, especially R-04 intervals for observations 1339–1395 and their `previous_decision_processing_phases_s`; `tools/abti/scheduling.py` attribution logic; `harnesses/hybrid.py` timing and recognition call; `harnesses/lifecycle.py` `VisualKnowledgeMemory.recognize`; and the supplied V8.8.4 reference trace. The V8.8.5 representative archived screenshot is `episodes/20261203_2048_r01_cavebots/evidence/frame_00000003.jpg`; no matching screenshots for every missed boundary were needed to establish phase timing.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.5 lifecycle correctness and ABTI evidence reliability

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

In Cavebots episode 20261203_2048_r01_cavebots, the supplied R-04 data records 79 missed boundaries. Its phase attribution assigns 46 to recognition, 31 to CPU, and 2 to CPU plus steady capture; recognition is the most frequent attributed phase. The raw trace’s `previous_decision_processing_phases_s` shows both CPU selection and visual recognition often took substantial time around observations 1339–1395 (examples: event cb923845…: CPU 18.6 ms, recognition 184.7 ms; event d0905c69…: CPU 203.7 ms, recognition 158.5 ms). The 200 ms control interval is therefore exceeded by the combined work in many samples. The V8.8.4 Cavebots trace also contains missed-boundary events, so recurrence is present in the supplied references.

**Cause assessment**

Recognition is the most frequent phase overlapping missed boundaries, but CPU selection is also a material contributor. The recorded durations support cumulative decision work spanning the 200 ms schedule; they do not isolate the causal contribution of either phase to boundary completion. The available V8.8.4 reference is not a matched intervention, and V8.1b has no retained raw Cavebots trace. Whether reducing either phase improves completion remains unconfirmed.

**Confidence**

Medium for recognition being the most frequent attributed phase and for both recognition and CPU being substantial recorded work; low for a causal speedup claim.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The evidence identifies recognition as the most frequent overlap and CPU as a substantial concurrent contributor, but does not show that reducing either phase improves completion. The authoritative roadmap does not establish an approved milestone for this optimization hypothesis; the candidate association alone is insufficient.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

A matched run that changes only the profiled phase is unavailable, so causal benefit cannot be confirmed. Partial result retained: recognition is the leading attributed phase (46 of 79), with CPU next (31 of 79); cumulative recorded phase work commonly exceeds the 200 ms interval.

**Proposed change**

For a future controlled optimization, profile the CPU assessment/selection and signature-recognition work separately, then reduce the measured dominant cost while preserving recognition and action-selection behavior. The directly relevant recognition hot path iterates learned signatures and calculates image similarities in `VisualKnowledgeMemory.recognize`; consider bounding or caching safe repeated work only if profiling shows it dominates. No correction was implemented in this investigation.

**Regression test**

No gameplay or tests were run. To establish causality, use matched Cavebots runs with identical game, seed, duration, model/controller configuration and capture settings; change only the profiled phase. Record per-boundary phase durations and missed boundaries, and compare completion against the unchanged baseline.

**Acceptance criteria**

In matched runs, the changed phase’s measured work decreases and missed boundaries decrease from the baseline, with per-boundary attribution retained and no material loss of valid gameplay actions or score. Until that comparison exists, do not claim the optimization improves boundary completion.

### V81-03 — Cavebots score regression against compatible benchmark

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Cavebots

**Evidence**

Cavebots scored 0.1533, down 0.0717 from compatible V8.8.4. The overall aggregate decreased by 0.00715. The run had 79 missed Cavebots decision boundaries, but this single-run evidence does not connect the misses to the score change or establish a behavioral cause.

**Source**

Run 20261203_2048 regression comparison with V8.8.4; register: V81-03.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.5 adaptive strategy and controller selection

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. The score change is observed, but no trace-level behavior analysis or causal comparison is supplied.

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

### V883-05 — Persistent rejection cue deduplication lacks live validation

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F4, F9

**Affected games**

Cavebots

**Evidence**

The register records an offline correction that deduplicates one cue/physical-dispatch pair, but requires live onset evidence. In this run, all three rejection cues are unattributed, so the expected no-duplicate behavior and downstream selection effect were not demonstrated.

**Source**

Run 20261203_2048: E-03; register: V883-05 and V81-06.

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.3 contextual learning and active mechanics discovery

**Target version**

V8.8.3

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. The live run did not produce an attributed cue-dispatch pair with which to verify deduplication.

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
