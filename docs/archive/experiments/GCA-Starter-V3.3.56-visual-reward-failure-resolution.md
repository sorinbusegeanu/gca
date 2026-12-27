# GCA Starter V3.3.56 — Visual reward and explicit failures

## Finding

The two complete runs in the V3.3.55 Cavebots FastEval3 baseline each scored raw
90 (normalized 0.15). Their traces show repeated OCR failures such as
`Unreachable block` associated with the same click signatures. Source review found
that positive credit from any component marked matching failure evidence as
resolved, including visual exploration reward. A screen change is not evidence
that the failed action's intended result succeeded.

## Change

The existing explicit OCR failure penalty and its verified execution attribution
remain unchanged. Score and objective reward can still resolve matching failure
evidence. Visual exploration reward now updates its weighted reward statistics
without clearing that evidence, so screen animation alone cannot make an action
that was marked ineffective eligible again.

## Verification and benchmark status

`test_visual_exploration_reward_does_not_resolve_explicit_failure` reproduces the
failure with an equivalent script ID and action signature. The focused failure,
objective-progress and equivalent-signature regressions passed. Full suite:
2,348 passed, 14 skipped (with pytest temporary files directed to the roomy
`/home` filesystem because `/tmp` was full).

The V3.3.55 exact-settings FastEval3 baseline is incomplete: repetitions 1 and 2
each scored raw 90 / normalized 0.15; repetition 3 failed after a browser crash
and `OSError: [Errno 28] No space left on device` while writing screenshot data.
Its retry ran at 0.049x game-time speed and reached only 24.05 seconds before the
runner's 540-second wall limit. The two valid repetitions establish the initial
mean (0.15) under the optimization skill's two-repetition minimum.

The first matched V3.3.56 FastEval3 completed all repetitions at raw 174, 148 and
164 (normalized mean 0.2700). The deterministic comparison retained the candidate
against both current and best references (n=2 baseline, n=3 candidate; difference
+0.1200; one-sided Welch p=0.99456 for candidate < baseline). Trace failure
allocations fell from 133 and 153 in the two complete baseline episodes, with
58/57 repeats for the same script/target, to 26, 28 and 24 in the candidate
episodes, with no script/target exceeding three allocations. This supports the
failure-resolution change, but one matched candidate batch is not sufficient to
confirm the score gain; an additional matched V3.3.56 run is pending.
