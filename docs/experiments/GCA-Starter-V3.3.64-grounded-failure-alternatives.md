# GCA Starter V3.3.64 — Ground alternatives after reachability failures

## Finding

V3.3.63 R01 `prompt_000012.json` supplied the controls (`right-click to move the Core`) and recent messages `Unreachable block` and `Error: can't dig here`. The response cited those failures but returned four left-click dig variants and one right-click movement script. Nearby coordinate changes thus consumed most of the proposal budget despite the failure being about access.

## Correction

The V4 system prompt now says that nearby coordinates do not count as a materially different action for reachability, range, blockage or path failures. It directs the model to prefer a supported movement/navigation interaction or a newly observed reachable target, and forbids guessing a new target without visual evidence. The script schema and CPU arbitration remain unchanged.

## Verification

- Updated `test_strategic_prompt_v2_is_gameplay_only` to require the new rule; it failed before the prompt update.
- Prompt and version suites: 12 passed; `git diff --check` passed.
- Exact-setting FastEval3 completed 3/3: raw 277, 171 and 150; normalized mean
  0.332222 (SD 0.113460). Artifact:
  `data/experiments/v3364-20261224_010901-gcastarter/`.
- Compared with V3.3.63 (n=3, mean 0.340000): delta -0.007778,
  one-sided Welch p=0.472711. Compared with V3.3.60 best (n=6, mean 0.332778):
  delta -0.000556, p=0.497200. Both decisions retain; score improvement is not
  established.
- Responses still contained repeated left-click variants after unreachable
  feedback. This motivates a direct user-prompt output rule in V3.3.65.

## Next iteration

See `docs/experiments/GCA-Starter-V3.3.65-distinct-strategic-proposals.md`.
