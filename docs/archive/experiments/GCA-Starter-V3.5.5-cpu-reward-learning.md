# GCA Starter V3.5.5 — invocation-level CPU reward learning

## Hypothesis

CPU script selection should improve when each verified invocation receives at
most one objective learning update based on evidence available for that
invocation. Visual novelty should remain useful for exploration without
standing in for objective progress.

## Corrections

- Score evidence uses a fixed episode scale (100 score units by default), and
  objective evidence uses a per-indicator scale captured with its first valid
  baseline. Equivalent absolute changes therefore have equivalent normalized
  rewards as cumulative values grow.
- Verified score and objective measurements are associated with execution IDs.
  Measured zero outcomes are recorded. Missing OCR and ambiguous ownership stay
  distinct from zero. Explicit failure evidence is included in that invocation's
  objective effectiveness.
- Score and indicator OCR submissions retain their source-time execution
  snapshots. Delayed OCR results use those snapshots instead of the execution
  history as it exists when recognition returns. The retained history is 2,048
  invocations per episode.
- Invocations settle for two game seconds after terminal verification, then
  update learned script statistics once. A later evidence component reconciles
  that invocation's contribution without incrementing its update count.
- Pixel change and novelty remain in a separate visual ledger. The UCB mean uses
  score, objective and failure evidence with the existing 0.50 / 0.35 / 0.15
  score/objective/visual weighting represented in the combined trace reward;
  visual evidence does not inflate learned objective effectiveness. The
  strategic recommendation bonus remains independently visible in selection
  traces.
- Reward traces include execution and script IDs, component values and
  availability, attribution candidates/rejections, execution and update counts,
  learned mean, exploration and recommendation bonuses, final UCB value and the
  selected script.

## Confirmed defects and causes

- Repeated measured zero score outcomes did not update script statistics because
  the prior path attributed only positive score deltas and skipped zero-value
  credits. Unchanged outcomes now add one zero-valued invocation sample.
- The active gameplay path never called `_credit_execution_reward`; selection
  learning was arm-level while execution counts were invocation-level. Each
  component now accumulates under the invocation ID and finalizes once.
- Positive delayed score readings could produce `no_verified_execution`: OCR
  completion consulted current execution history, which could differ from the
  history at screenshot capture. Source-observation snapshots now travel with
  the asynchronous result and bound candidate intervals to that observation.
- Visual response and novelty were mixed with objective progress. They now
  update separate ledgers, and visual-only outcomes do not create an objective
  reward sample.
- Score normalization divided by a scale derived from the current cumulative
  score, shrinking equivalent absolute gains at higher totals. The fixed scale
  removes that drift.

## Verification

Deterministic tests cover productive, ineffective, harmful, zero, missing,
delayed and ambiguous outcomes; repeated observation samples; fixed
normalization; invocation update counts; and UCB selection after repeated
productive and ineffective executions. The affected suites passed:

```text
tests/test_gcastarter_reward_learning_investigation.py
tests/test_gcastarter.py
tests/test_gcastarter_gameplay_scripts.py
tests/test_cpu_explorer.py
tests/test_capability_health.py
tests/test_version_registry.py
```

551 passed

No gameplay benchmark ran. Normalized gameplay score and cross-game impact are
unvalidated. V3.5.6 was registered afterward in the shared workspace, making
V3.5.5 an immediate predecessor while retaining its profile and record.
