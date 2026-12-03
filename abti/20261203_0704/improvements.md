# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (1), INVESTIGATION (2)

**Counts by severity**

high (2), medium (2)

**Counts by target version**

Unresolved (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle uncertainty, failed episode startup, and recovery behavior

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games in run 20261203_0704

**Evidence**

All four episodes were partial and lasted 0.631–1.932 seconds despite a configured 300 seconds per game. Active gameplay was 0 seconds in each; lifecycle state was uncertain for Asteroid Capitalist and Cavebots and title for Blarglike and Off Line. Each episode recorded one execution error and no recovery attempts. The run scored all four episodes, but aggregate score was 0.00032. This continues the register's lifecycle confirmation and recovery issue; the supplied evidence does not identify the execution-error cause.

**Source**

Read-only review of `data/experiments/V8.1b/20261203_0704/episodes/*/trace.jsonl`, the matching `model_responses.jsonl` files and Blarglike startup screenshot, plus relevant decision and episode-loop code in `harnesses/hybrid.py` and `tools/session_runner/automated.py`.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

All four traces end after a decision failure with the same recorded error: `TypeError: list indices must be integers or slices, not str`. The failure occurs at step 2 in Asteroid Capitalist, Blarglike, and Off Line, and step 3 in Cavebots. Before then, startup actions are successfully dispatched and completed where requested; no trace records an execution error for those actions. Lifecycle evidence remains uncertain for Asteroid Capitalist and Cavebots, and title for Blarglike and Off Line. In the inspected Blarglike startup screenshot, the game displays its title/start prompt. The traces do not contain a Python traceback or identify the failing list access.

**Cause assessment**

The immediate cause of the early episode endings is a repeated uncaught decision-path `TypeError`, not a recorded failure to dispatch the initial input. The underlying list/dictionary mismatch cannot be located from the persisted evidence, so the specific faulty implementation site remains unconfirmed. Separately, the traces show startup did not establish confirmed active play before the crash: title-screen inputs completed, but subsequent decisions still reported title or uncertain lifecycle state. The crash also prevented observing whether further lifecycle recovery would have succeeded.

**Confidence**

High that the common TypeError caused all four short episodes; low on the exact code site and on whether lifecycle recovery alone would have reached active play.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The repeated decision-path exception is a current runtime defect that blocks the V8.1 lifecycle acceptance gate. The traces also show lifecycle confirmation remains unproven. V8.1 directly covers lifecycle evidence, dispatch and verification; V8.8 is not the narrow association because its stated scope is controller selection and fallback.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The trace records the exception text but no traceback or full failing input, so the exact offending list access and code location are unavailable. The persisted evidence cannot establish whether a correct bounded recovery would have confirmed active play in these episodes. This is an investigation proposal only; it does not update the persistent issue register.

**Proposed change**

Capture and retain the full traceback for decision failures, then fix the list/dict contract mismatch at the identified access and ensure a decision exception does not silently end the episode. For lifecycle confirmation, require post-dispatch visual evidence from a later observation before reporting active play. If evidence remains uncertain or title persists, permit ordinary safe CPU actions when lifecycle ownership is not executing a verified recovery action; bound recovery attempts by a configured count and time budget, record each dispatched attempt and outcome, and continue ordinary decisions when the budget expires.

**Regression test**

After the traceback identifies the failing access, add a deterministic regression test using the recorded decision input shape and verify it completes without the TypeError. Validate lifecycle handling with fixtures for: positive active-game evidence, visible applicable startup instructions, and unresolved/uncertain screens. Confirm title recovery is bounded, dispatch and subsequent visual confirmation are recorded, and uncertainty allows safe CPU decisions after recovery is absent or exhausted. Then confirm in a benchmark run that all four episodes continue beyond startup without this decision error; this investigation did not run gameplay or tests.

**Acceptance criteria**

For the recorded failure case, no episode ends with the list-index TypeError and the decision failure record includes actionable traceback context. In lifecycle fixtures, positive active evidence yields `active`; a visible applicable recovery cue produces at most the configured number of attempts within the configured time budget and yields active only after subsequent visual confirmation; unresolved evidence is labeled uncertain and permits ordinary CPU decisions once no bounded recovery action is executing. In a confirming four-game run, each episode records either confirmed active play or bounded recovery with explicit outcomes, and none terminates during startup due to a decision exception.

### V81-06 — Rejection-cue penalty attribution remains unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots in prior evidence; current run has no recorded action rejections

**Evidence**

The register records learned Cavebots rejection signatures and prior decision-level matches without penalties, with an attribution correction implemented but historical alternative causes still under investigation. In this run, action_rejections was zero in every game; F9-04 and E-03 have insufficient evidence, so the correction's effectiveness was not evaluated.

**Source**

`abti/20261202_1214/improvements.md` V81-06 evidence and acceptance; `harnesses/lifecycle.py` (`action_identity`, `begin_frame`, `observe`, `penalties`); `harnesses/hybrid.py` rejection attribution and penalty application; `data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/` observations 1035–1037 and nearby dispatches; `data/experiments/V8.1b/20261203_0704/` current rejection metrics and ABTI checks; `docs/roadmap.md` V8.1 acceptance.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.3, V8.6

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The current V8.1b run has zero Cavebots action rejections, and its F9-04 and E-03 checks each have zero eligible samples, so it cannot confirm a fresh runtime onset. The earlier saved Cavebots replay records an invalid-dig cue appearing at observation 1036 after being absent at 1035, uniquely attributes it to a left-click dispatch, and reports a 0.8 penalty on the matching candidate. A controlled candidate comparison found that a different target, different button, and ArrowRight received no rejection penalty; the persistent cue produced no second onset. This is offline replay evidence, not confirmation through the normal runtime path.

**Cause assessment**

The documented historical identity mismatch (`click` hint versus dispatched `click_hold`) is addressed in `RejectionFeedback.action_identity`, which canonicalizes click-hold identity and includes button and target region. The hybrid path selects an attributed dispatch only when the union of eligible matches is unique, then records rejection feedback; penalty application matches candidates on scene, action identity, and region. The replay supports this correction, but the historical misses beyond that mismatch and end-to-end runtime effectiveness remain unconfirmed.

**Confidence**

High that the offline replay demonstrates target-specific attribution and suppression; low that fresh runtime effectiveness is established, because no eligible onset exists in the current run.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F4", "F8", "F9"], "justification": "The authoritative roadmap explicitly retains V81-06 rejection effectiveness as a V8.1 progression blocker. The offline replay supports the correction but does not meet the runtime acceptance criterion; no fresh onset was recorded in the current run. V8.3 and V8.6 are candidate dependencies, not a supported reassignment of this issue.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

Runtime effectiveness remains unverified. The current run supplies no cue onset or eligible attribution sample, and the available replay does not establish the full normal-runtime chain. No persistent issue register was changed.

**Proposed change**

Retain click/click_hold canonical identity keyed by scene, button, and target region. Preserve the unique-dispatch requirement so ambiguous cues cause no penalty. Carry cue observation ID and physical dispatch ID through the applied-penalty event, enabling verification through the next eligible CPU selection. The existing code implements the identity mapping and target-specific penalty matching; the remaining correction is to establish and retain that trace chain in a normal runtime onset.

**Regression test**

No tests or gameplay were run, consistent with the read-only request. Existing offline replay evidence is documented in the prior investigation; it does not exercise the normal hybrid runtime path end to end.

**Acceptance criteria**

On at least one fresh Cavebots cue onset, record exactly one onset, one uniquely supported preceding physical dispatch, and an initial 0.8 penalty on the matching same-scene, same-button, same-target candidate. With the same candidate state and feedback disabled, that candidate must lose the next eligible CPU selection; unrelated target, button, and keyboard candidates must receive zero rejection penalty. A persistent cue frame must add zero attributions. Confirm the cue, dispatch, penalty, and next-selection correlation in runtime trace and ABTI evidence before closing the V8.1 progression gate.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-02 — Decision-boundary overruns and screenshot capture latency

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

The current run reports five missed decision boundaries and one screenshot-capture sample above 0.500 seconds: 1.090635 seconds in Cavebots at elapsed gameplay 1.2918 seconds. Decision and observation-to-action latency checks passed. The register already tracks boundary overruns and requires attribution for skipped boundaries; this run adds a capture-latency outlier but does not establish that it shares the same cause.

**Source**

Read-only inspection of data/experiments/V8.1b/20261203_0704/episodes/20261203_0704_r01_cavebots/trace.jsonl (events 5–14), observations.jsonl (steps 0–1), the saved first screenshot, gca/gga_benchmark.py (capture loop and boundary accounting), env/browser_manager.py (CDPScreenshotter.capture and capture_screenshot), docs/abti-issues.md (V81-02), and docs/roadmap.md (V8.1 status).

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

In Cavebots, the first capture began at monotonic 164502.330652 and completed at 164503.420806; screenshot persistence finished at 164503.421286. The next capture began at 164503.529818. Its missed-boundary event records five skipped deadlines, from 164502.529518 through 164503.329518. All five fall within the first capture-to-persistence interval. The next observation’s capture took 0.063379 seconds, so the trace supports a single startup capture overrun as the cause of all five misses. The saved first screenshot shows the Cavebots title menu. Trace events 5–6 and 11–14; observations.jsonl steps 0–1.

**Cause assessment**

The five missed boundaries are attributable to the 1.090635-second startup screenshot capture and persistence interval. The trace does not split that interval into CDP session acquisition, screenshot RPC, decode/normalization, and file persistence, so it cannot confirm which internal capture operation caused the delay. The implementation lazily creates a CDP session on the first capture, making first-use session setup a candidate, but not a proven subcause.

**Confidence**

High that the startup capture interval overlapped and accounts for all five missed deadlines; low on the capture’s internal source because those stages were not timed separately.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The trace resolves attribution for all five missed boundaries to the startup capture interval, while the specific internal source of the 1.090635-second capture remains unmeasured. The authoritative issue register and roadmap associate V81-02 with F7 and V8.1; the roadmap lists other issues as progression blockers.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "V8.1"}

**Remaining uncertainties**

The trace cannot distinguish cold CDP session setup from screenshot RPC, image normalization, or file persistence as the internal cause of the capture outlier. No files were modified and no gameplay was run.

**Proposed change**

Instrument startup capture by stage: CDP session acquisition, Page.captureScreenshot RPC, decode/normalization, and persistence. Warm the screenshot path before starting the timed episode, then collect the first gameplay observation on the normal 200 ms grid. Preserve per-deadline attribution so delayed capture intervals remain visible rather than being hidden by warmup.

**Regression test**

Use a deterministic delayed-capture fixture with a 1.090635-second startup delay. Verify that every skipped 200 ms deadline is individually attributable to the measured capture stage, and that a warmed capture does not miss deadlines when its measured end-to-end latency remains below one decision interval. Confirm that real samples over 0.500 seconds remain reported.

**Acceptance criteria**

For the current trace, attribute all five skipped deadlines to the startup capture interval, with no unresolved deadline. For the correction, record stage timings for every capture and demonstrate in a deterministic fixture that warmed startup capture produces zero missed boundaries; retain and report any capture sample above 0.500 seconds.

### V81-03 — Score regression against compatible V8.1 references

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

Aggregate score was 0.00032, down 0.117161 from compatible V8.1f-run2 and down 0.168636 from compatible V8.1b. All four current episodes were partial and lasted under two seconds. Scores were lower in every game than in both references; Off Line scored 0.0012804097311139564 and the other three scored zero. This continues the register's score-regression issue, while the short partial episodes limit behavioral comparison.

**Source**

Read-only inspection of `results.json`, episode `trace.jsonl` and `decisions.jsonl` for the current run and both references; targeted lifecycle and exception-handling paths in `harnesses/lifecycle.py` and `harnesses/hybrid.py`; the V8.1 and V8.7 roadmap entries in `docs/roadmap.md`. Current-run decision errors are recorded at steps 2–3 across all four games; both references have no recorded decision errors and reached 300 seconds.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.2, V8.7

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

In 20261203_0704, all four episodes ended partial after about 0.75–2.50 seconds. Their third or fourth recorded agent decision contains the same error: `TypeError: list indices must be integers or slices, not str`. Each episode records one execution error; no decision timeouts. The two compatible reference runs completed all four 300-second episodes without decision errors. The current traces also show startup/lifecycle uncertainty, a delayed Cavebots screenshot, and sparse initial actions, but these do not establish what scores would have been over full episodes. The strategic request cancellations occur at episode teardown, so they appear consequential to the abort rather than its cause.

**Cause assessment**

The measured per-game losses are dominated by benchmark truncation after a repeated decision-time TypeError, rather than evidence of a confirmed gameplay-strategy regression. The exact failing operation and why the decision path reaches a list where it expects a mapping cannot be confirmed: the trace records the exception text but not a traceback. Startup behavior may also differ, but the partial intervals do not support attributing the completed-run score gaps to it.

**Confidence**

High that the shared TypeError and partial episodes explain why these scores are not comparable as full-game outcomes; low on the precise faulty operation and any independent strategy contribution.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8"], "justification": "The repeated decision failure is confirmed, but the precise defect location and its relationship to a roadmap milestone are not established. The roadmap lists V8.7 as planned adaptive strategic planning, but current evidence does not implicate that capability; retain investigation status and do not infer a V8.7 association.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The trace lacks a traceback, preventing confirmation of the exact failing source line or whether a second score regression would remain after fixing the abort. No gameplay was run, and no files were modified.

**Proposed change**

Capture the traceback for the repeated decision TypeError, identify and correct the list-versus-mapping access at its source, and add a regression test for that decision input shape. Preserve the partial-run evidence; do not treat the score gaps as established strategy regressions until complete episodes are available.

**Regression test**

Acceptance: a focused regression test reproduces the previously failing decision path and completes without TypeError; a compatible four-game benchmark completes all four 300-second episodes with zero decision errors and timeouts and finite evaluator scores for all games. Then compare per-game scores with the compatible references using complete episodes.

**Acceptance criteria**

Four of four episodes complete 300 seconds, each has a finite evaluator score, and the relevant decision path records zero TypeErrors. Only then reassess per-game losses against the compatible V8.1 references.
