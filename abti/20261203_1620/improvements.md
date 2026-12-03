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

### V81-05 — Lifecycle confirmation and recovery exhaustion

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line; strongest exhaustion evidence in Off Line

**Evidence**

Previously observed issue remains open in the register. This run reports lifecycle state as uncertain for 100% of Asteroid Capitalist and Cavebots samples and 98.83% for Blarglike; Off Line is recovery_exhausted for 96.49% of samples and exhausted recovery for 115.400/119.601 seconds. No episode has positive active_gameplay_s. E-01 and E-02 warn; lifecycle confirmation and action rejection counts are zero in all games.

**Source**

Read-only inspection of `data/experiments/V8.6.2/20261203_1620/episodes/20261203_1620_r01_off_line/trace.jsonl`, its `observation_000004.jpg`, `harnesses/lifecycle.py` (`VisualLifecycleManager.observe`, dispatch confirmation and retry handling), lifecycle request scheduling in `harnesses/hybrid.py`, `docs/roadmap.md` V8.1 acceptance, and the V81-05 register entry in `docs/abti-issues.md`. No gameplay was run and no files were modified.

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

In Off Line, the recorded screenshot `observation_000004.jpg` visibly shows gameplay in progress, but the lifecycle trace still reports `title` and holds lifecycle ownership. In early decisions, `Space` is dispatched, then subsequent decisions are suppressed while the manager waits for transition confirmation; it retries `Space` despite the game already appearing active. The supplied metrics report 115.400 seconds in `recovery_exhausted`, zero active-gameplay seconds, and 21 CPU decisions suppressed. Asteroid Capitalist and Cavebots remain `uncertain` throughout, while their CPU decisions are not lifecycle-suppressed in the supplied evidence. I did not confirm the equivalent visible state across all games or the exact code path that caused Off Line's later exhaustion.

**Cause assessment**

Strongest evidence points to a missing generic positive-gameplay signal: a visibly active Off Line frame is neither matched to an active signature nor otherwise promoted to active, so transition verification continues against a stale `title` classification and consumes bounded retries. Recovery exhaustion then suppresses CPU play even though the evidence supplied does not show that the game remains on a title screen. Uncertainty itself does permit CPU decisions in Asteroid Capitalist and Cavebots, but the Off Line title/exhausted states do not. The trace and implementation inspected do not establish why this active-looking frame failed to confirm gameplay or fully reconcile the exact exhaustion timing.

**Confidence**

Moderate for Off Line misclassification and CPU suppression; low to moderate for the shared cause across all four games because screenshots and transition evidence were not fully checked for each.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The issue remains a V8.1 lifecycle and bounded-recovery acceptance gap. The Off Line trace shows visible active play is not confirmed and lifecycle ownership suppresses CPU decisions; the prior register and roadmap identify V81-05 as a progression blocker. This is a proposed classification only and does not update the persistent register.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

Screenshots and detailed trace intervals for the other affected games were not inspected, so the cross-game extent and any other game-specific recovery failure mode remain unconfirmed. The exact underlying signal or bookkeeping fault causing Off Line to retain `title` and then exhaust retries requires targeted offline replay for confirmation.

**Proposed change**

Add or strengthen agent-visible positive gameplay confirmation using evidence available across games (for example, sustained scene change or visible gameplay indicators), and ensure successful transition evidence clears the stale title state before retries continue. When evidence remains uncertain or a bounded recovery attempt fails without evidence that the game is still non-active, release lifecycle input ownership and resume ordinary CPU decisions. Keep evaluator-only scores out of gameplay state classification. Treat per-game signatures as supporting evidence, not the only route to active confirmation.

**Regression test**

Offline replay the saved Off Line startup and early transition observations, including the active-looking frame, through the lifecycle manager. Verify the frame yields `active`, ends title recovery, and permits CPU decisions. Replay uncertain states from Asteroid Capitalist and Cavebots to verify ordinary CPU decisions continue. Exercise a visibly actionable non-active screen to verify recovery remains bounded, and an unresolved screen to verify lifecycle ownership is released after its bound. No such replay was run in this investigation.

**Acceptance criteria**

In saved-observation replay, positive visible gameplay evidence produces `active` and exits recovery; each applicable visible non-active state receives at most the configured bounded attempts; uncertain evidence does not suppress ordinary CPU decisions beyond the configured ownership bound. For benchmark confirmation, require positive active-gameplay time and no prolonged recovery exhaustion in the affected episodes, with lifecycle dispatch and post-dispatch verification recorded. Retain V81-05 as open until a valid gameplay benchmark demonstrates these outcomes.

### V81-06 — Recognized rejection cues do not yield verified penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

Previously observed issue remains open in the register. This run records 20 recognized signatures for Cavebots but zero action rejections; F9-04 has zero eligible samples and E-03 warns without attribution evidence. The run therefore does not validate the cue-to-penalty chain.

**Source**

Read-only inspection of `data/experiments/V8.6.2/20261203_1620/episodes/20261203_1620_r01_cavebots/trace.jsonl` sequences 4441–4447; `harnesses/hybrid.py` attribution and penalty paths; `harnesses/lifecycle.py` dispatch uniqueness and penalty logic; `docs/roadmap.md` V8.1 acceptance; `docs/abti-issues.md` V81-06 criteria.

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

At Cavebots observation 20261203_1620_r01_cavebots:422 (trace sequences 4441–4447), signature e5ed5900572dc1b0 matched “Digging not permitted” and the cue “can't dig here” began. The runtime emitted `learning.rejection_unattributed` with six eligible physical dispatches from observations 415–420. It applied no rejection penalty for this cue. The next recorded decision selected `press_key w`; the trace does not establish whether a uniquely supported target would have changed that selection.

**Cause assessment**

For this observed onset, attribution had multiple eligible dispatches and no unique causal action. The implementation deliberately withholds attribution and penalty when the union of candidate dispatches is not unique. This is consistent with the ambiguity safeguard, but does not answer the required fresh, uniquely attributable onset case.

**Confidence**

High that this cue onset was left unattributed because six eligible dispatches were recorded; insufficient evidence to confirm or refute correct one-time penalty application and next-selection influence when attribution is unique.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F4", "F8", "F9"], "justification": "The authoritative roadmap assigns visual rejection attribution and contextual penalties to V8.1 and requires confirmed rejection to change matching action selection only. The supplied run contains an ambiguous onset and cannot demonstrate that acceptance criterion; the existing issue remains a progression blocker.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The investigation question remains unresolved: this artifact has no uniquely attributable rejection onset. No files were modified, no gameplay was run, and no persistent register was changed.

**Proposed change**

No correction is justified by this ambiguous sample: retaining the fail-closed uniqueness rule avoids penalizing an unsupported action. To resolve the issue, capture a fresh rejection onset with exactly one eligible dispatch after applying all signature action hints, then verify the target-specific penalty, unrelated-candidate behavior, deduplication across persistent-cue frames, and subsequent CPU selection.

**Regression test**

Not run, per read-only/no-gameplay scope. Existing trace evidence is not a valid test of the unique-attribution path: six dispatches were eligible at onset.

**Acceptance criteria**

On a fresh uniquely attributable rejection onset, trace evidence shows exactly one target-specific penalty of 0.8; unrelated candidates receive no penalty; persistent cue frames produce no duplicate penalty; and the next eligible CPU selection changes relative to its recorded counterfactual with the penalty removed. Preserve the cue, physical dispatch, execution, penalty, and next-selection references in the trace.

### V81-01 — Coaching duration omission

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F9

**Affected games**

Asteroid Capitalist, Blarglike, Off Line (previously observed); no new omission evidence in this run

**Evidence**

The register records seven responses without trial_duration_s. This run uses the V8.1 coaching response mode, but supplied findings do not report a new duration omission.

**Source**

docs/abti-issues.md:16–21; harnesses/hybrid.py:1801–1806, 560; tests/test_v7_strategy.py:130–148; harnesses/cpu/adaptive_explorer.py:696–725; saved fixtures tests/fixtures/v81_missing_trial_duration.json; V8.1 run responses under data/experiments/V8.1/20261201_2155; current responses under data/experiments/V8.6.2/20261203_1620.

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

The seven saved fixtures retain coaching fields while omitting trial_duration_s; the V8.1 validator supplies null for the missing field. The existing test asserts all seven parse with coaching intact. In the prior V8.1 saved responses, valid coaching responses include supplied durations (0.2–0.8s) as well as omissions. The current 20261203 run used v8.1b coaching and its saved responses are focused lifecycle, rejection, objective, and indicator requests; it contains no general coaching response that can confirm a fresh duration round trip.

**Cause assessment**

The omission is permitted by the V8.1 contract: duration is optional guidance, and omission means no recommendation. This evidence does not support a defect in the seven saved responses. Whether a fresh response preserves a supplied duration through runtime guidance and action selection remains unconfirmed.

**Confidence**

High that omission is intentional and the seven fixture responses retain coaching; incomplete on fresh-response preservation.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F9"], "justification": "The saved omissions conform to the documented optional-field contract, and V8.1 is the supported roadmap association. Fresh supplied-duration preservation is still unverified, so retain this as a low-severity investigation proposal; this does not update the persistent register.", "roadmap_milestone": "V8.1", "severity": "low", "target_version": "V8.1"}

**Remaining uncertainties**

The current run did not generate a general V8.1 coaching response, so it cannot establish fresh supplied-duration preservation. The malformed-value check in the existing cited test exercises the V7 validator; a V8.1-specific malformed-duration diagnostic was not confirmed here.

**Proposed change**

No code correction is indicated for omission alone. To close the remaining question, capture a fresh V8.1 coaching response with a valid duration and verify it survives parsing into StrategicGuidance and is reported as requested_trial_duration_s in explorer guidance effects. Keep the existing null fallback for omitted duration.

**Regression test**

No tests or gameplay were run. Existing implementation tests specify that trial_duration_s is optional and all seven fixtures retain their coaching fields. The fresh-run artifacts cannot test supplied-duration preservation because they contain no general coaching response.

**Acceptance criteria**

For all seven saved fixtures, coaching fields remain present and parsing yields trial_duration_s=null; malformed duration values produce a trial_duration_s field diagnostic. For a fresh V8.1 response supplying a valid duration, verify the same value appears in parsed StrategicGuidance and requested_trial_duration_s, and that the selected horizon matches the nearest configured duration when the recommended action is preferred.

## Optimization opportunities

No issues recorded.

## Required investigations

### ABTI-NEW-01 — Inference failures or response parsing failures

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots

**Evidence**

R-06 warns of inference failure, unexpected cancellation, or response parsing failure. Supplied event examples occur at or just beyond the 120-second episode limit; aggregate model-call counts are provided, but the evidence does not identify the failure class or impact on gameplay.

**Source**

Supplied ABTI check R-06 and per-game model-call metrics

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

The reported warning combines multiple failure types and does not distinguish episode-expiry cancellation from an actionable inference or parsing defect.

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

### V81-02 — Decision boundary overruns and unresolved lifecycle reconciliation

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots; previous observations also include Asteroid Capitalist

**Evidence**

This run reports 122 missed decision boundaries, all supplied event examples from Cavebots. R-07 reports a request or proposal without a matching response or terminal state in Cavebots. Decision timeouts and execution errors are zero; lifecycle telemetry check R-11 passes.

**Source**

Read-only review of the Cavebots `trace.jsonl` in `data/experiments/V8.6.2/20261203_1620`, cited R-04/R-07 events, the V81-02 entry in `docs/abti-issues.md`, V8.1 scope and acceptance in `docs/roadmap.md`, and proposal end-of-episode handling in `harnesses/hybrid.py`.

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

In Cavebots, missed-boundary records repeatedly overlap `recognition` in the cited interval; some also overlap `cpu`, `decision`, `hybrid_arbitration`, or are unresolved. A saved decision record near the end shows CPU selection taking 0.105581 s and recognition 0.097795 s, with 0.204217 s total hybrid time—already slightly longer than the 0.2 s cadence. This supports over-budget decision work as a recurring cause, but does not give a precise delay attribution for every missed boundary. For proposal `32f1e125120c40789c2fe5d3bc97d431`, the trace records `produced` followed immediately by `episode_ended_before_arbitration`; the proposal has a terminal state, so the reported missing terminal is inconsistent with the saved trace.

**Cause assessment**

The cadence misses are associated with decision work, especially recognition, and at least one sampled CPU-plus-recognition sequence exceeds the 200 ms cadence. Evidence is insufficient to assign the cause of every missed boundary individually. The lifecycle warning appears to be a reconciliation/check interpretation problem: the proposal was explicitly terminalized when the episode ended before arbitration. The findings are not shown to share a cause; the saved lifecycle records do not support a causal link to cadence overruns.

**Confidence**

Medium for recurring recognition/decision work contributing to cadence overruns and for the proposal terminal event; low for individual attribution across all skipped boundaries and for the exact ABTI checker defect.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The issue register and authoritative roadmap associate V81-02 with V8.1 and F7. Evidence narrows the likely cadence contributor and contradicts the reported missing terminal for this proposal, but does not resolve every skipped boundary or validate a correction.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "V8.1"}

**Remaining uncertainties**

The supplied artifact excerpt does not establish a phase-by-phase causal delay for every one of the 122 missed boundaries, and this read-only investigation did not replay or amend ABTI reconciliation. No screenshots were needed to answer the lifecycle question; the relevant trace events directly record the terminal state. No persistent register or roadmap change was made.

**Proposed change**

Instrument each missed tick with the overrun duration and phase start/end timestamps, including cumulative phase time and the scheduler’s expected versus actual next boundary. For lifecycle reconciliation, count `episode_ended_before_arbitration` as an explicit terminal state and add a regression fixture using this exact saved event sequence. Treat cadence and lifecycle reconciliation as separate fixes unless new trace evidence connects them.

**Regression test**

On a replay or equivalent offline trace fixture, verify every missed tick has an explicit phase/delay attribution or is explicitly marked unresolved; assert the terminalized proposal reconciles with no missing-terminal finding. Then run the fixed standard benchmark and compare missed-boundary count and decision-phase timing to the predecessor under the same cadence and configuration.

**Acceptance criteria**

Before claiming a speedup, each missed boundary must have a timing record or an explicit unresolved attribution, and a matched run must demonstrate fewer missed boundaries than its baseline. The saved proposal sequence must reconcile with zero unmatched lifecycle records while preserving its explicit episode-end terminal state.

### V81-03 — Low scores and possible score calculation discrepancy

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

The run aggregate is 0.056492 with all four games scored; normalized scores are 0.015625, 0.0, 0.178333, and 0.032010 respectively. B-03 fails because normalization or aggregate does not match the official calculation. No historical reference was selected, and regressions are empty.

**Source**

Supplied benchmark run metrics and ABTI checks B-03, B-04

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

The evidence flags a possible calculation discrepancy but provides no calculation details to identify whether normalization, aggregation, or a scoring convention is responsible. The low scores alone do not establish a behavioral regression.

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
