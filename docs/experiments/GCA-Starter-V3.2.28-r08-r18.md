# GCA Starter V3.2.28 — R08–R18 corrections

## Scope

This change verifies the V3.2.26 postmortem findings against current source and retained reports, then corrects confirmed defects without introducing game-specific recovery rules.

## Confirmed defects and changes

| Finding | Source verification and correction |
|---|---|
| R08 recovery click grounding | `StartRestart._ground_strategic_recovery_action` had accepted normalized coordinates that did not correspond to a visible current button. It now only promotes a strategic click matching a currently localized visible candidate. Existing post-attempt observation processing refreshes candidates from the new screen before retry/advance. Regression tests cover rejection of an ungrounded click and revised coordinates after an unsuccessful attempt. |
| R09 explicit failure feedback | PP-OCR text collection was skipped without a debug writer, so failure text could not reach runtime CPU selection. Text processing is available independently of debug output. A failure is penalized only when its timestamp interval contains exactly one completed verified execution; ambiguous associations are retained as ambiguous and do not penalize an action. |
| R10 score extraction and reward | `agents/_gcastarter/agent.py` created the standalone PP-OCR worker without `score_callback`, while the older CLI policy supplied it. The missing callback is now connected to `_receive_v2_score_result`, which queues source-correlated values for the existing score-delta reward path. Existing `None` retention and score-reset logic remain. A production activation-path test verifies a GetScore result reaches that queue. |
| R11 strategic recommendations | The current path validates/registers scripts, presents recommended arms to CPU UCB selection, preserves request IDs on selected executions and records their physical execution/outcome evidence. V3.2.26 contains request-correlated Cavebots recommendation selections and executions. Existing arbitration is intentionally unchanged; a recommendation can remain unselected when CPU evidence ranks another action higher. |
| R12 inference reliability | Context-reset cancellation previously detached the active task before its callback could terminalize the request. The request map is now reconciled with explicit cancelled, failed or completed-unharvested terminal response events before cancellation/cleanup; episode completion awaits the strategic task. Postmortem distinguishes these terminal states from genuinely unanswered requests. |
| R13 controls | CPU parsing identified only left/right buttons and did not convert explicit target coordinates into arms. Middle-button instructions and explicit click/aim/move targets are now parsed. Pixel coordinates are normalized using the current viewport; normalized coordinates are retained. Resulting actions use the existing script registration and execution path. |
| R14 action effectiveness | The CPU now receives uniquely attributable explicit OCR failure messages as penalties. Existing outcome assessment combines verified physical execution with available screenshot, score, health and resource evidence and marks passive or ambiguous changes conservatively; no pixels-only success rule was added. |
| R15 outcome evidence coverage | Assessment evidence is associated through recorded execution IDs and exact before/after/indicator/score observation references. The old nearest-screenshot fallback could cite unrelated frames and has been removed. Unsupported references remain invalid/unreviewed rather than being synthesized. |
| R16 lifecycle recovery | Current StartRestart ownership, fresh active-transition verification, candidate refresh and retry handling were verified. Recovery clicks now must match the current visible candidate. No additional recognition threshold or game-specific rule was introduced. |
| R17 postmortem references | Existing assessment validation checks execution ID, script ID and cited observation IDs against recorded execution evidence and submitted screenshots. R15 removes synthetic screenshot references. Invalid, ambiguous and unreviewed references remain separately reported. |
| R18 GPU OCR | The worker previously hard-coded `device="cpu"` for detection and recognition. It now selects Paddle `gpu:0` when a CUDA-enabled Paddle build and visible device are available, otherwise CPU. Both models share that device in the persistent asynchronous subprocess. Capability success requires an explicit `inference_device` field. |

## Validation

- Full repository suite: **2,272 passed, 14 skipped**. Skips are due to unavailable retained screenshots/traces or the optional Lumine2 client checkout.
- PaddlePaddle GPU 3.4.0, CUDA 13 isolated environment: compiled CUDA available, one device detected, GPU matrix operation passed.
- Actual PP-OCRv5 worker inference on a retained screenshot: `inference_device=gpu:0`, status `complete`, 14 text regions, total latency about 636 ms.
- No gameplay benchmark was run; score impact remains unvalidated.
