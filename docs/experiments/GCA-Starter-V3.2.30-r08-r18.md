# GCA Starter V3.2.30 — R08–R18 corrections

## Scope

V3.2.30 builds on V3.2.29 while preserving its strategic prompt/input-budget changes. Findings in `abti/v3226-20261222_160650-gcastarter/postmortem.md` were checked against the current source before changes.

## Corrections

| Finding | Verified defect and correction |
|---|---|
| R08 recovery click grounding | Strategic click coordinates previously could be promoted without matching a visible current-screen button. StartRestart now accepts only a currently localized visible candidate. Fresh screenshots after failed attempts refresh candidates before retry/advance. |
| R09 explicit failure feedback | Runtime OCR collection was skipped when no debug writer existed. Text processing now runs independently; explicit failure feedback penalizes an action/target only when exactly one physically completed execution is attributable. Ambiguous intervals do not apply a penalty. |
| R10 score and reward | The standalone V3 policy started PP-OCR without connecting `GetScore` to the reward callback. It now sends values to the source-correlated score queue and existing cumulative-delta reward; `None` and score-reset handling remain. A production activation-path regression checks the callback. |
| R11 strategic recommendation execution | Validation, script registration, CPU UCB recommendation weighting, request ID propagation and physical execution/outcome tracing are present. V3.2.26 contains selected request-correlated Cavebots recommendations. The scoring-based arbitration was kept unchanged. |
| R12 inference reliability | Episode/context cancellation now terminalizes each tracked submission as cancelled, failed or completed-unharvested before cleanup; episode completion awaits the strategic task. Postmortem reports those terminal states separately from unanswered requests. |
| R13 controls | CPU parsing now preserves left/right/middle mouse button intent and converts explicit normalized or viewport-pixel targets into candidate arms. Candidate scripts continue through the ordinary validation/execution path. |
| R14 action effectiveness | Explicit OCR failure messages reach CPU learning only with a unique verified execution association. Existing physical, visual, score, health and resource evidence remains distinct; passive progress and camera/pixel changes are not by themselves success evidence. |
| R15 outcome coverage | Evidence is correlated using execution IDs and exact source/before/after screenshot IDs and timestamps. Synthetic nearest-screenshot substitution is removed. Evidence window filtering and prompt wording now use the configured LLM interval. |
| R16 lifecycle recovery | The existing StartRestart owner, fresh active-state transition, candidate refresh and retry flow were verified. Grounded visible controls are required before dispatch; no new game-specific lifecycle heuristics were added. |
| R17 postmortem references | Outcome assessments validate execution and script IDs and cited screenshot IDs against actual evidence submitted with the request. Invalid, ambiguous and unreviewed references remain distinct. |
| R18 GPU OCR | PP-OCRv5 detection and recognition now use Paddle `gpu:0` when CUDA is compiled and a device is visible, with CPU fallback. The persistent asynchronous subprocess remains outside the gameplay deadline; capability health requires a reported selected device. |

## Validation

- Full repository suite: **2,272 passed, 14 skipped**. Skips were due to unavailable retained screenshots/traces or the optional Lumine2 client checkout.
- PaddlePaddle GPU 3.4.0 with CUDA 13: CUDA build detected, one device found and GPU matrix operation passed.
- Real worker inference on a retained screenshot: status `complete`, device `gpu:0`, 14 detected text regions, approximately 636 ms total processing latency.
- No gameplay benchmark was run. Score impact is unvalidated.
