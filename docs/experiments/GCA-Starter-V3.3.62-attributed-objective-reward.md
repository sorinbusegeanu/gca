# GCA Starter V3.3.62 — Respect objective progress attribution

## Finding

The V3.3.61 R01 Cavebots trace contains repeated `Error: can't dig here`
feedback attributed to a left-click script. The feedback is followed by
positive objective reward for that same script even when objective progress
was explicitly labeled `uncertain`. For example, the Energy change from 22 to
23 (source observations 592 to 608) overlapped two completed executions of
`cpu-click-92935f92d1d5`; `_indicator_progress_attribution()` classified it as
uncertain, but `NotebookExplorer._indicator_reward()` ignored that field and
treated the deduplicated arm as a verified owner. This lets ambiguous or
passive progress erase useful failure evidence.

## Correction

The gameplay collector now passes `progress_attribution` with each objective
change. CPU objective learning ignores passive and uncertain changes, and only
uses changes classified as action-associated. Legacy callers without this
field keep their existing behavior. Score and visual reward paths are
unchanged.

## Verification

- Added regressions for passive and uncertain changes, valid action-associated
  progress, and propagation from the gameplay collector.
- Focused gameplay/version suite: 195 passed; `git diff --check` passed.
- Exact-setting FastEval3 completed 3/3: raw scores 111, 157 and 202; normalized
  mean 0.261111 (SD 0.075835). Artifact:
  `data/experiments/v3362-20261224_002025-gcastarter/`.
- Compared with V3.3.60 pooled reference (n=6, mean 0.332778, SD 0.078561):
  delta -0.071667; one-sided Welch p=0.126764 for candidate below reference.
  Deterministic decision: retain; score improvement is not established.
- The correction is active in reward input and skips passive/uncertain changes
  in code. This confirms runtime wiring, not a score gain.

## Next iteration

The next confirmed issue is tracked in
`docs/experiments/GCA-Starter-V3.3.63-unreachable-failure-feedback.md`.
