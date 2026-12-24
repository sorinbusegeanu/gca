# GCA Starter V3.3.65 — Distinct strategic proposals

## Finding

The V3.3.64 benchmark mean was 0.332222. Several responses still proposed
multiple left-click variants after saying that clicks failed as unreachable,
despite the new V4 system instruction. Examples include R02
`answer_000005.json` and R03 `answer_000014.json`, each returning five or six
left-click proposals for the same failure context.

## Correction

The V4 user prompt now explicitly requires behaviorally distinct new scripts,
rejects filling batches with nearby coordinate or duration variants of the same
failed control, and permits a smaller response when no distinct grounded action
is supported. Response schema and runtime selection are unchanged.

## Verification

- The prompt regression failed before the user-prompt update.
- Prompt/version suites: 12 passed; `git diff --check` passed.
- Exact-setting FastEval3 completed 3/3. Raw scores 198/174/163; normalized mean 0.297222, SD 0.029830; response P50/P95 5.371724/7.107599 s.
- Artifact: `data/experiments/v3365-20261224_012835-gcastarter/`; postmortem: `data/experiments/v3365-20261224_012835-gcastarter/postmortem/postmortem.md`.
- Compared with current V3.3.64 (n=3, mean 0.332222), delta -0.035000, p=0.325619; compared with best V3.3.60 (n=6, mean 0.332778), delta -0.035556, p=0.180923. Both comparisons retain; no score improvement is established. V3.3.65 becomes current working; V3.3.60 remains best-performing.
