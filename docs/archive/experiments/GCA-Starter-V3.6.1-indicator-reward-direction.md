# GCA Starter V3.6.1 — Indicator reward direction

## Verified existing behavior

The generic objective reward code in `NotebookExplorer._indicator_reward()` and
`_indicator_execution_rewards()` already computes the sign from the semantic
direction: `increase` uses `current - previous`, `decrease` uses its negative,
and unchanged values yield zero. Beneficial resource loss therefore receives a
negative reward when the indicator is correctly defined with `increase`.

The V6 prompt previously requested “appropriate reward semantics” without defining
`direction`, so the model could confuse resource consumption with desirable progress.

## Change

V3.6.1 defines direction as the desirable direction of indicator value change. It
specifies `increase` for score and beneficial remaining resources such as health,
lives, battery, energy, fuel and ammunition. Their depletion is negative progress;
replenishment is positive. `decrease` is reserved for quantities whose reduction is
itself desirable. Existing grouped spending semantics remain available when resource
consumption supports measured progress.

No resource-specific reward rule was added. The existing generic calculations remain
the source of reward direction.

## Verification

Focused tests check the V6 prompt contract and verify depletion, replenishment and
unchanged values through both aggregate indicator reward and execution reward paths.
The affected suite passes (444 tests). The full non-GPU repository suite passes
(2,620 passed, 14 skipped). No gameplay benchmark was run; score impact is unvalidated.
