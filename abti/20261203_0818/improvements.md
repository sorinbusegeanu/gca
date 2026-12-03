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

### V81-05 — Lifecycle uncertainty and exhausted recovery

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games, especially Blarglike, Cavebots, and Off Line

**Evidence**

Lifecycle state was uncertain for 99.55% of Blarglike, 100% of Cavebots, and 98.6% of Off Line. Active gameplay time was zero for those games; Off Line reached recovery_exhausted for 98.6% of sampled time. Asteroid Capitalist was uncertain for 42.13% of sampled time. The run had no action rejections.

**Source**

Read-only inspection of the V8.1d-run2 episode traces and screenshots, `harnesses/lifecycle.py` lifecycle state machine and limits, and the V8.1 acceptance criteria in `docs/roadmap.md`. No gameplay was run and no files were changed.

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

The saved V8.1d-run2 traces show three distinct outcomes. Asteroid Capitalist reached `active` at observation 625 after an agent-visible active finding matched with 0.98 confidence; its screenshot shows the ship, enemies, and score. Under uncertainty, Blarglike and Asteroid Capitalist continued selecting ordinary CPU actions, and Cavebots did too after its initial `null` decision. Off Line dispatched Space from a visible “press space to start” screen; observation 2 shows the game had started, but the lifecycle manager remained in `title`/transition verification and later spent 98.6% of sampled time in `recovery_exhausted`. The manager has a three-attempt limit and a five-second ownership watchdog; Off Line recorded three start attempts and one exhaustion, while later decisions still selected CPU actions. Thus recovery is bounded and uncertainty allows CPU decisions, but positive active evidence did not reliably confirm active state across games.

**Cause assessment**

The classifier can confirm active gameplay when a sufficiently confident visual lifecycle match is supplied, as Asteroid Capitalist demonstrates. It did not obtain or accept equivalent active evidence for Off Line after the Space dispatch changed the screenshot from the title to gameplay. The lifecycle logic can then retain transition verification or exhausted recovery without confirming active state. The evidence identifies this recognition/confirmation gap, but does not establish whether missing visual matches, OCR state, or another upstream input caused it.

**Confidence**

High for the observed behavior and bounded fallback; medium for the mechanism behind the missing active finding. The trace and screenshots do not prove why active evidence was absent in Off Line or Cavebots.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "V8.1 explicitly requires evidence-based lifecycle distinction, verified lifecycle actions, bounded recovery, and CPU play under uncertainty. The investigation confirms CPU fallback and bounded recovery, and confirms active recognition in Asteroid Capitalist, but does not confirm reliable active-state recognition in Off Line or Cavebots. This remains a progression blocker. This is a proposal only; the persistent register is unchanged.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The run evidence is sufficient to retain these partial findings but not to confirm active-state handling across the affected games or isolate why Off Line’s post-start gameplay frame did not produce an accepted active finding. The issue remains open.

**Proposed change**

Ensure a fresh post-dispatch screenshot is classified before continuing title/transition recovery. When that screenshot provides positive active evidence, transition to `active` and clear recovery ownership and exhaustion. Keep uncertain or exhausted states eligible for ordinary CPU decisions, with the existing retry and ownership bounds. Add focused regression cases using the saved Off Line title-to-gameplay frames and no-positive-evidence cases for Cavebots and Blarglike.

**Regression test**

Use offline trace/frame replay or deterministic fixtures: (1) Off Line title followed by its gameplay frame must become `active` after the dispatched Space action; (2) a frame without positive evidence must remain uncertain and allow a CPU action; (3) failed recovery must stop at at most three attempts, relinquish lifecycle ownership by five seconds, and permit CPU decisions. No tests or gameplay were run during this investigation.

**Acceptance criteria**

For each tested episode, positive visible active evidence yields `active` on the next lifecycle evaluation; uncertainty produces ordinary CPU decisions with no lifecycle suppression; recovery attempts never exceed three per unchanged evidence key and lifecycle ownership never exceeds five seconds without returning control. Confirm all three behaviors in trace evidence for Off Line, Cavebots, and Blarglike before closing the blocker.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-06 — Rejection-penalty effectiveness remains unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

No rejection onsets recorded in this run; previously observed in Cavebots

**Evidence**

This run recorded zero action rejections. ABTI F9-04 and E-03 had no eligible evidence, so the runtime chain from rejection cue through attribution and penalty to changed candidate selection was not exercised. The register records prior Cavebots rejection matches without penalties.

**Source**

Historical trace and observations: `data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl` (dispatch event `4a03834879c041f69bf7d2aa98a08141`) and screenshots `observation_001035.png`–`observation_001037.png`. Replay analysis: `abti/20261202_1214/improvements.md`, V81-06. Implementation: `harnesses/lifecycle.py` (`_dispatch_matches`, `causal_dispatched_actions`, `select_causal_dispatch`, `RejectionFeedback.action_identity`, `begin_frame`, `observe`, `penalties`) and `harnesses/hybrid.py` rejection penalty application. Current-run zero-onset evidence is supplied in the issue context. Roadmap acceptance: `docs/roadmap.md`, V8.1.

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

The current V8.1d Cavebots episode recorded zero rejection onsets, so it cannot confirm fresh runtime behavior. The historical Cavebots trace and screenshots show no cue at observation 1035, “Error: can’t dig here” at 1036, and persistence at 1037. The recorded left-button click_hold at (800, 630) is uniquely supported before the onset; the later ArrowRight dispatch falls outside the attribution window. The saved offline replay reports one 0.8 penalty on the matching target, zero penalties for other targets, buttons, and ArrowRight, a changed controlled CPU selection, and no duplicate attribution for the persistent cue.

**Cause assessment**

The historical attribution mismatch was that the visual hint used `click` while Cavebots dispatched `click_hold`. `RejectionFeedback.action_identity` canonicalizes these as the same click identity while retaining button and target region. Attribution requires a unique eligible physical dispatch; penalties are scoped by scene, action identity, and region. This explains the historical mismatch exercised by replay, but not all prior missing penalties or the absence of an onset in the current run.

**Confidence**

High for target-specific, non-duplicated penalty behavior in the saved offline replay. Insufficient to confirm the normal runtime chain on a fresh onset; that remains unverified.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F4", "F8", "F9"], "justification": "The authoritative roadmap makes rejection attribution and matching-action selection change a V8.1 progression gate. Offline replay supports the implementation, but the current run has no eligible onset and cannot establish fresh runtime effectiveness. V8.3 is a dependent milestone, not a supported reassignment. This is a proposed classification only; the persistent register is unchanged.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

Fresh runtime confirmation is unavailable because the current Cavebots run recorded zero rejection onsets. The saved replay demonstrates the requested behavior under controlled offline replay, not through a fresh normal-runtime event chain. The causes of other historical misses remain unresolved.

**Proposed change**

Retain the existing click/click_hold canonical identity keyed by button and target region, require exactly one eligible physical dispatch before attribution, and apply penalties only to candidates matching the same scene, action identity, and region. Preserve cue, dispatch, and penalty references through the next eligible CPU selection so a fresh runtime trace can establish the full chain. These behaviors are present in the inspected implementation; runtime confirmation is still needed.

**Regression test**

No tests or gameplay were run. Existing saved replay evidence and the documented replay regression are offline evidence only; they do not establish the normal hybrid runtime path on a fresh onset.

**Acceptance criteria**

On at least one fresh Cavebots rejection onset in a normal runtime trace, record exactly one onset and one uniquely supported preceding dispatch; apply one initial 0.8 penalty to the matching same-scene, same-button, same-target candidate; give unrelated target, button, and keyboard candidates zero rejection penalty; show the matching candidate loses the next eligible CPU selection versus the same candidate state with feedback disabled; and show the persistent cue frame adds no attribution. Include cue, dispatch, penalty, and next-selection references in trace/ABTI evidence.

### ABTI-NEW-01 — Inference or response-parsing failures at episode end

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

Asteroid Capitalist, Cavebots

**Evidence**

ABTI R-06 recorded multiple inference, unexpected-cancellation, or response-parsing failure events at 300.580 seconds in Asteroid Capitalist and 300.318 seconds in Cavebots. Episode scores were recorded and the run reported zero decision timeouts and execution errors.

**Source**

ABTI check R-06; run 20261203_0818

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

Unresolved. Events occurred after the configured 300-second episode duration, but the evidence does not distinguish expected shutdown cancellation from actionable inference or parsing failures.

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

### ABTI-NEW-02 — Input ownership cleanup at trace end

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Unspecified in supplied evidence

**Evidence**

ABTI R-08 warned that inputs remained held at the end of the recorded trace. No episode, input, or cleanup details were supplied.

**Source**

Read-only inspection of the final input/cleanup interval in `data/experiments/V8.1d-run2/20261203_0818/episodes/20261203_0818_r01_off_line/trace.jsonl`; `gca/gga_benchmark.py` cleanup; `env/action_executor.py` release methods; `tools/abti/checks.py` R-08 logic; `docs/roadmap.md`. No screenshot was needed to resolve this input-lifecycle question.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

The affected episode is `20261203_0818_r01_off_line`. Its last relevant input event is a `keydown` for `ArrowDown` at sequence 10010 (elapsed 300.004167 s). The trace records `runtime.input_cleanup` with status `complete` at sequence 10246 (300.333258 s), then `episode.ended` at sequence 10247 (300.576520 s). No matching `keyup` is recorded after that keydown. In `gca/gga_benchmark.py`, cleanup calls `ActionExecutor.release_all_inputs()`, then emits `complete` if the call returns. In `env/action_executor.py`, key release exceptions are suppressed and tracked keys are cleared regardless, so this status does not prove the browser accepted the release. The ABTI R-08 check tracks dispatched key events but does not reconcile the final held set against cleanup evidence; its warning can therefore persist after cleanup.

**Cause assessment**

The trace ends with ArrowDown logically held, and cleanup runs before episode end. The warning is consistent with an ABTI trace-accounting gap: cleanup does not emit per-key release outcomes and R-08 does not treat successful cleanup as closing the held-input set. Reliable physical release remains unconfirmed because release failures are swallowed by ActionExecutor.

**Confidence**

High that ArrowDown was the held input and cleanup was invoked before episode end; low on whether the browser actually received its keyup, because the trace has no release event and the implementation suppresses release exceptions.

**Updated classification proposal**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The evidence supports a current trace-accounting and cleanup-verification defect in F7. The authoritative roadmap does not associate this exact issue with a milestone; retain Unresolved rather than inferring a version association.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The available trace does not establish that the browser received ArrowDown's release. The implementation suppresses keyboard-up exceptions, and cleanup telemetry records only a generic complete status. Classification is a proposal only; no persistent register or roadmap was changed.

**Proposed change**

Instrument cleanup with per-input release success/failure evidence and preserve failures instead of marking cleanup complete when an individual keyup fails. Update R-08 to reconcile dispatched held inputs against those explicit cleanup outcomes, so a successful cleanup clears the trace-held set and failed or unobserved releases remain reportable.

**Regression test**

Offline trace fixtures: keydown followed by successful cleanup with the key listed as released yields PASS and no held-at-end entry; keydown followed by failed/unreported release remains WARNING or FAIL with the key identified; a keyup before cleanup yields PASS. No gameplay run was performed.

**Acceptance criteria**

For each episode, every dispatched keydown/mousedown is matched by a corresponding release event or an explicit successful cleanup outcome before episode end; failed releases are surfaced and never reported as complete cleanup. R-08 reports zero held inputs after verified cleanup and identifies the exact input otherwise.

### V81-02 — Decision boundary overruns and capture latency outlier

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Asteroid Capitalist, Cavebots

**Evidence**

The run recorded 75 missed decision boundaries and one screenshot-capture latency sample exceeding 0.500 seconds. The supplied evidence does not attribute each missed boundary to a cause.

**Source**

ABTI checks R-01 and R-04; run 20261203_0818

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

Unresolved. The evidence identifies timing failures but does not establish whether capture, scheduling, inference, or another factor caused them.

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

### V81-03 — Gameplay score regressions

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

Compared with the compatible V8.1b reference at 20261202_1214, all four game scores decreased; aggregate fell from 0.168956 to 0.07828. A separate compatible V8.1b reference at 20261203_0704 scored 0.00032, so the results vary substantially across runs.

**Source**

Read-only inspection of the 20261203_0818 run config, saved Blarglike and Off Line decision/trace evidence and screenshot, V8.1b reference results/configuration, `docs/abti-issues.md`, the relevant V8.1/V8.7 roadmap sections, and lifecycle handling in `harnesses/lifecycle.py`. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.7

**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

In run 20261203_0818, Blarglike’s opening screenshot shows the game scene with “ASCEND! DETONATE! BLOOM,” but the lifecycle classifier labeled it `title`, sent `r` once, then suppressed CPU play; evaluator score stayed at 1. Cavebots remained `uncertain` for the episode despite score progression from 0 to 152, indicating the agent played without lifecycle confirmation. Off Line began with a `Space` action, then spent 98.6% of observed episode time in `recovery_exhausted` with zero active gameplay time. The run also recorded 29 parse failures and 75 missed decision boundaries. The compatible V8.1b run from 20261202_1214 scored 0.168956; the 20261203_0704 reference is documented as invalid for comparison because episodes ended within 0.631–1.932 seconds with execution errors. The 0818 artifact used a dirty source tree and a different response contract from the V8.1b references.

**Cause assessment**

The traces support lifecycle handling as a plausible contributor: gameplay-looking or progressing episodes can remain classified as title/uncertain, and Off Line can become stuck in recovery exhaustion. They do not establish that this explains the four-game score change: the references are single-run observations, one reference is invalid, and the 0818 source/configuration differs. A strategic-planning cause or a causal link between the logged parse failures/missed boundaries and the score changes is unconfirmed.

**Confidence**

Medium that lifecycle handling impaired at least Blarglike and Off Line in 20261203_0818; low that it explains the benchmark regression or reproduces across controlled runs.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8"], "justification": "The evidence shows candidate lifecycle behavior in this run but cannot identify a confirmed cause for the score changes or establish the V8.7 adaptive-strategy association. Preserve the current V8.1 investigation target; the authoritative roadmap does not support assigning this unresolved regression to another milestone.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V8.1"}

**Remaining uncertainties**

The 20261203_0704 reference is not a valid completed benchmark. The compared V8.1b and V8.1d-run2 artifacts differ in source revision/tree state and response contract, and the available comparisons are not controlled repeats. Comparable behavioral trace intervals for all four games were not established, so the question of reproducibility remains open.

**Proposed change**

For a follow-up fix, preserve ordinary CPU decisions while lifecycle evidence is uncertain, require verified visual or public-instruction evidence before claiming a title/recovery state, and provide a bounded fallback after recovery attempts are exhausted. Add focused trace-replay regression coverage for the Blarglike scene misclassified as title and the Off Line transition into exhaustion. Treat strategic intervention changes as unconfirmed until trace evidence ties them to the regression.

**Regression test**

No tests or gameplay runs were performed, per the read-only investigation scope. The available evidence cannot answer whether controlled repeated runs reproduce the score changes. A future controlled comparison should hold code, response contract, model, seed, duration and environment fixed; repeat each profile at least five times; and compare per-game score distributions plus lifecycle-state duration, CPU suppression, parse failures and action-boundary misses.

**Acceptance criteria**

Resolve the investigation when matched trace intervals identify the behavioral differences for all four games and at least five controlled repeats per profile establish whether the effects recur. If a lifecycle defect is confirmed, add replay tests showing the affected screenshots do not trigger unsupported title/recovery ownership, uncertainty permits CPU actions, and recovery exhaustion returns to CPU control; then verify the corrected behavior in matched repeated runs. Report score distributions and the cited trace metrics without treating a single run as causal evidence.
