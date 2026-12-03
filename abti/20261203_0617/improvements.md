# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (1), INVESTIGATION (2)

**Counts by severity**

high (2), medium (2)

**Counts by target version**

V8.1 (4)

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

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

The run recorded zero active gameplay seconds and no recognized lifecycle signatures in all four games. Lifecycle state was uncertain for 100% of Asteroid Capitalist and Cavebots samples, 99.55% of Blarglike, and 96.13% of Off Line. Off Line also recorded one recovery failure and one recovery exhaustion. No recovery transitions succeeded in any game. These observations are consistent with the previously registered issue; they do not establish a new, separate cause.

**Source**

`harnesses/lifecycle.py` (`VisualLifecycleManager.observe`, state selection, retry limit, and uncertain-state ownership); `harnesses/hybrid.py` lifecycle observation/arbitration (no caller of `positive_gameplay_evidence` found); run 20261203_0617 opening screenshots and lifecycle metrics; `docs/abti-issues.md` V81-05 acceptance; `docs/roadmap.md` V8.1 scope and acceptance.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

Read-only inspection of the run’s opening screenshots, trace excerpts, lifecycle implementation, issue register, and roadmap. Asteroid Capitalist observation 0 visibly shows “Loading…”; the provided trace then records ordinary CPU actions while state remains uncertain. Cavebots observation 0 shows a rendered game world, while its metrics still report zero active time and no recognized signatures. Off Line observation 0 visibly says “press space to start”; its trace records repeated recovery attempts and eventual exhaustion. In the implementation, positive gameplay confirmation is an optional `positive_gameplay_evidence` argument, but repository search found no caller passing it. Otherwise, active state depends on recognized active signatures or classified OCR. Uncertain/unknown states do not themselves require lifecycle ownership, so CPU decisions can proceed; lifecycle actions and bounded verification can suppress them temporarily.

**Cause assessment**

The confirmation path is incomplete: no caller supplies explicit positive gameplay evidence, and this run produced no recognized active signatures. Thus rendered/loading/gameplay scenes without classified OCR remain uncertain even while CPU actions run. Recovery exhaustion is a separate visible-state issue: start/restart handling relies on public-instruction heuristics and recognized lifecycle cues, with bounded retries; the traces show dispatch but do not establish why those actions failed to produce a confirmed transition. In Off Line, the visible Space start instruction makes a start action applicable, but the evidence supplied does not include the full action/verification interval needed to determine why it exhausted.

**Confidence**

High that missing evidence plumbing explains the lack of positive active confirmation; medium on the recovery cause because full per-attempt traces and transition screenshots were not available in the supplied evidence.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "This confirms the existing V81-05 lifecycle acceptance gap. V8.1 is the authoritative roadmap association, which explicitly names V81-05 as a progression blocker; no scope or persistent-register change is proposed.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The complete per-attempt trace intervals and corresponding post-action screenshots for Off Line and the other recovery attempts were not inspected, so the reason a dispatched start/restart failed cannot be confirmed. The visual review included only opening screenshots. No files, register entries, or gameplay state were changed.

**Proposed change**

Wire a permitted, agent-visible gameplay confirmation signal into `positive_gameplay_evidence`, with explicit provenance and a conservative rule for when visible interaction-ready gameplay counts as active. Retain signature/OCR confirmation for menus and overlays. Keep ordinary CPU decisions enabled when state is uncertain and there is no visible applicable lifecycle instruction or currently owned bounded recovery; only suppress CPU during an applicable dispatched transition and its bounded verification window. For recovery, verify the visible control is applicable, dispatch it, then classify the resulting screenshot before retrying; record the observed reason when attempts exhaust.

**Regression test**

No tests or gameplay were run, as requested. For acceptance, add deterministic screenshot/trace replay cases: (1) positive visible active evidence yields `active`; (2) loading or title evidence does not yield `active`; (3) uncertain evidence with no applicable recovery keeps CPU decisions available; (4) an applicable visible start/restart instruction produces a bounded dispatched attempt followed by screenshot-based verification; (5) unsuccessful attempts exhaust within the configured retry bound without indefinite lifecycle ownership. Then validate these criteria in ABTI and benchmark evidence per the V8.1 roadmap.

**Acceptance criteria**

Demonstrate in replay and subsequent ABTI/benchmark evidence that positive agent-visible active evidence yields active state; visible applicable recovery instructions yield bounded dispatch and verification; uncertainty without an applicable lifecycle action allows ordinary CPU decisions; and recovery ownership terminates within the configured bound. Preserve the V81-05 progression blocker until those criteria are demonstrated.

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

The prior register records learned invalid-dig signatures and rejection matches without penalties, and marks the issue unresolved. This run recorded zero action rejections in Cavebots, so it supplies no new eligible rejection-penalty samples; F9-04 and E-03 also lack evidence. The prior finding remains unresolved, but this run does not show whether the earlier correction or attribution behavior works.

**Source**

harnesses/lifecycle.py: RejectionFeedback.action_identity, observe, penalties; harnesses/hybrid.py: apply_current_context and rejection attribution flow; tests/test_v81_lifecycle.py: test_saved_cavebots_rejections_match_adapted_dispatch_and_penalty; tests/fixtures/v81_cavebots_rejection.json; historical screenshot observation_000393.png. Current run evidence: Cavebots trace metrics report recognized_signatures=0 and action_rejections=0.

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

The supplied 20261203 Cavebots episode has zero rejection cues and zero action rejections, so it cannot confirm live behavior. The saved historical Cavebots rejection fixture contains a visible “Error: can’t dig here” cue and a uniquely supported click_hold dispatch. The existing regression test asserts that the matching target receives a penalty of 0.8 while a different target receives none. This is offline fixture evidence, not a fresh runtime confirmation.

**Cause assessment**

The earlier click versus click_hold identity mismatch is addressed: RejectionFeedback.action_identity canonicalizes click_hold as click and includes the target region in the identity. Penalties are applied to candidates only when both action identity and target region match, within the same scene and suppression window. The current run does not establish whether cue recognition and attribution reach this path at runtime.

**Confidence**

Moderate for the offline attribution and penalty path; insufficient for fresh runtime confirmation.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F4", "F9"], "justification": "V8.1 explicitly covers rejection cue recognition, dispatch attribution, contextual penalties, and acceptance that only matching action selection changes. The roadmap keeps V81-06 blocking progression until its acceptance is demonstrated. V8.3 is a later dependent learning milestone, not the supported association for this current V8.1 defect.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The historical fixture and test support the corrected offline path, but the provided run had no fresh rejection cue. End-to-end runtime confirmation therefore remains unavailable; the persistent register is not changed.

**Proposed change**

Keep the click/click_hold canonicalization and exact action-plus-target penalty matching. Confirm using a fresh rejection-cue replay with one uniquely matching dispatched click_hold action and at least one unrelated candidate; ensure the learned penalty is applied on the subsequent candidate-selection step. No source edit is supported by the evidence reviewed.

**Regression test**

Read-only review only; no tests or gameplay were run. Existing test source covers saved Cavebots dispatch attribution and asserts penalties == {"target": 0.8}; it also checks unrelated target suppression in that fixture. A fresh runtime cue is still needed to confirm end-to-end behavior.

**Acceptance criteria**

On a fresh cue onset, attribute exactly one eligible dispatched execution, apply a positive penalty to the matching action and target in the same scene, and apply zero penalty to unrelated actions. Record the cue, dispatch identity, penalty event, and subsequent candidate penalties in trace evidence. Rejection-free episodes do not count as confirmation.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-02 — Decision boundary overruns

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Asteroid Capitalist, Cavebots

**Evidence**

This run missed 140 decision boundaries. R-04 examples include repeated Asteroid Capitalist and Cavebots events. One screenshot capture exceeded 0.500 seconds in Cavebots. Decision latency and observation-to-action latency checks passed overall; there were no decision timeouts or execution errors. The run does not attribute each missed boundary to a cause.

**Source**

Read-only inspection of run 20261203_0617 R-01/R-04 evidence and the Cavebots trace around events 9b5cecd82be54454895af99c40829e52 and d40eb7d67659458fb0f3200a9d0cf2e5; inspected tools/abti/scheduling.py for per-tick attribution behavior. No gameplay was run and no files were modified.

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

R-04 reports 140 missed 200 ms boundaries across the two games. The Cavebots startup interval is directly attributable: observation :0 capture ran from monotonic 162266.186 to 162267.304 (1.118792 s), while five skipped deadlines fell within that interval. The next observation began capture at 162267.386, with only 0.000957 s boundary lateness, so the overrun was capture work, not a late scheduler wake. For the other misses, the saved R-04 attribution places many deadlines within recognition or hybrid-arbitration spans; some are marked unresolved, and some overlap decision spans. The one 1.118792 s startup capture accounts for exactly the five startup misses, not the remaining misses. The aggregate evidence provided does not preserve a verified complete per-deadline breakdown for the other 135.

**Cause assessment**

Confirmed for the startup cluster: slow Cavebots first-screenshot capture crossed five scheduled boundaries. For other misses, the available attribution indicates time spent in named decision phases such as recognition and hybrid arbitration, but it does not establish a complete cause for each skipped deadline. No evidence links the isolated slow capture to those later misses.

**Confidence**

High for the five startup misses and their relation to the slow capture; medium that later misses chiefly overlap recognition/arbitration work; insufficient to resolve every remaining boundary.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "This is a runtime timing and attribution issue. The authoritative roadmap provides no supported milestone association for the per-boundary scheduling diagnosis; V8.1's scope does not establish a dedicated corrective milestone or progression gate for it.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The R-04 event list contains 136 gap events summing to 140 missed ticks, but the supplied record does not let me verify the full per-tick phase tally for the 135 non-startup misses. Their exact causes, including the distribution between recognition, arbitration, enclosing decision work and unresolved intervals, remain incomplete. The single slow screenshot capture is directly associated with the five Cavebots startup misses only.

**Proposed change**

For startup, separately time CDP/session setup, screenshot request, image decode/normalization, and persistence; if session setup is responsible, initialize it before episode timing. For steady-state attribution, persist one record per skipped tick with its deadline, adjacent observations, overlapping named phase and enclosing decision span, plus explicit unresolved attribution when no measured span covers it. Use the measured phase attribution to choose any later optimization; do not claim a speedup from attribution alone.

**Regression test**

Read-only evidence confirms the five startup ticks are inside the recorded capture interval. The provided evidence does not confirm a precise phase for every other skipped tick. Validate attribution offline against saved traces by asserting that each of the 140 tick deadlines yields exactly one record, with phase precedence, enclosing-decision fallback and explicit unresolved status. No tests or gameplay were run in this investigation.

**Acceptance criteria**

For a future matched 300 s, seed-67, headless run with the 200 ms cadence and model profile fixed, emit an individual timing record or explicit unresolved result for every skipped boundary. Report startup misses separately from steady-state misses; demonstrate fewer total misses across Asteroid Capitalist and Cavebots, fewer misses in the specific phase targeted by any correction, zero decision timeouts, and a reduction in that phase's measured latency before claiming a speedup. The isolated capture is causally resolved only if its component timings identify the slow stage.

### V81-03 — Score regressions

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

Against compatible reference V8.1b-control-run2, the aggregate fell from 0.143992 to 0.117481. Scores declined in Asteroid Capitalist (0.085069 to 0.045139), Blarglike (0.002220 to 0.001110), and Cavebots (0.456667 to 0.391667); Off Line was unchanged. Against compatible V8.1b, the aggregate fell from 0.168956; all games were unchanged or lower, with the largest per-game drops in Cavebots and Off Line. A single run establishes the observed outcome but not its cause.

**Source**

Read-only inspection of docs/roadmap.md V8.1 acceptance and docs/abti-issues.md V81-03; run artifacts under data/experiments/V8.1f-run2/20261203_0617 and Cavebots reference data/experiments/V8.1b-control-run2/20261203_0540. Checked the supplied issue evidence, selected trace events, lifecycle implementation in harnesses/lifecycle.py, and artifact availability. No gameplay run or file modification.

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

The reported score declines are confirmed by the supplied ABTI evidence. In the current Cavebots trace, the first decision at about 1.32 s has lifecycle state uncertain and no action, yet the agent decision selects a CPU mouse move with lifecycle ownership null and suppression false. Subsequent ordinary CPU actions occur, so uncertainty alone does not prove gameplay was blocked. The Cavebots excerpt also shows the evaluator score rising by one per second through 235 around 240 s, resetting to 0 around 247.5 s, then rising again; the supplied evidence does not identify what visible event caused that reset. The inspected reference trace also contains ordinary CPU actions. The provided V8.1f artifact is missing its Cavebots video and the supplied issue evidence contains no relevant matched decision/action windows or screenshots for the score change. Thus no controlled trace comparison ties a specific behavioral change to the regression. The visible source check found lifecycle fallback behavior in harnesses/lifecycle.py, but no demonstrated defect that explains these score deltas.

**Cause assessment**

Unresolved. Existing evidence shows uncertain lifecycle classifications and parser failures across the run, but does not link them to the score declines. At the Cavebots startup example, uncertain state still permits CPU action selection, which argues against treating the uncertainty metric by itself as causal. A score reset is visible in evaluator-only data, but without corresponding matched visual/action evidence its cause cannot be established.

**Confidence**

High that causality is unconfirmed; low for any proposed causal mechanism.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8"], "justification": "The authoritative roadmap and issue register explicitly retain V81-03 as a V8.1 score-regression investigation associated with F5/F8. This inspection confirms the regression evidence but cannot tie it to a defect, so the existing classification remains the supported proposal. This proposal does not update the persistent register.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "V8.1"}

**Remaining uncertainties**

The V8.1f trace artifacts exist, but the run directory did not include its video artifact in the inspected files; available issue evidence has screenshots listed as empty. I did not exhaustively inspect all 4,000+ trace events or all screenshots. Exact paired behavior at the score declines therefore remains unavailable, and no controlled evidence supports a specific code correction.

**Proposed change**

No defect correction is justified from the available evidence. To resolve the question, retrieve or regenerate the missing V8.1f matched Cavebots/other regressed-game visual artifacts, align current and compatible-reference trace windows around score-changing events and lifecycle/action divergences, then isolate any suspected code path with a regression test and controlled replay. Do not attribute evaluator-only score resets to agent-visible causes without corroborating screenshots or trace events.

**Regression test**

No test was run, consistent with the read-only investigation request. The required controlled evidence is a matched replay or existing paired trace interval showing the same initial state and a changed behavior that precedes the score decline; any confirmed defect then needs a regression test.

**Acceptance criteria**

Complete when matched trace intervals and corresponding agent-visible screenshots explain the score differences, identify a specific changed behavior, and controlled replay isolates that behavior as causal; for a confirmed defect, add a regression test that fails before and passes after correction. If no causal link is found, retain V81-03 as unresolved investigation with the examined intervals and limits recorded.
