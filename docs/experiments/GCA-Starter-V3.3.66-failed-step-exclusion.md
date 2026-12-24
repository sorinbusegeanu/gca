# GCA Starter V3.3.66 — Failed physical-step exclusion

## Finding

V3.3.65 R01 recorded a verified 100 ms left click at normalized `(0.52, 0.40)` by `dig_stone_wall_1`. OCR then reported `Error: can't dig here`; the controller applied a penalty in gameplay context 3. At 165.8 seconds, still in context 3, a different two-step script physically executed a 200 ms left click at the same target followed by an idle step.

## Root cause

Failure feedback was compared with complete ordered script signatures. The candidate differed in duration and had an additional trailing step, so its signature did not equal the failed one-step signature. Both scripts repeated the same physical interaction.

## Correction

The OCR failure association now carries the confirmed step's requested controls. Failure identity uses keys, mouse buttons, target and wheel, excluding duration. CPU eligibility compares those identities against each candidate step. Thus changing duration or adding unrelated steps does not make the same failed interaction eligible again; a different control or target remains eligible. Existing context and positive-progress reset behavior remains in force.

## Verification

- Added regressions for same-semantic physical steps in longer candidate scripts,
  multi-step OCR association, and ambiguous failure attribution. The focused
  gameplay/version suite passed: 304 tests.
- Exact-setting Cavebots FastEval3 completed 3/3: raw 112/238/167, normalized
  mean 0.287222 (SD 0.105); response P50/P95 5.342519/6.814851 s. Artifact:
  `data/experiments/v3366-20261224_020514-gcastarter/`.
- Compared with current V3.3.65 (n=3, mean 0.297222), delta -0.010000,
  p=0.443483; compared with best V3.3.60 (n=6, mean 0.332778), delta
  -0.045556, p=0.276228. Both comparisons retain under the skill's
  significance rule. Score impact is unproven; V3.3.60 remains best-performing.

## Follow-up finding

The V3.3.66 R01 trace at 33.2s records `Unreachable block` for a verified left
click. At 34.0s, unchanged `Energy` is classified with `maintain` semantics and
its reward clears the same arm's failure exclusion. No objective value
increased. V3.3.67 preserves the maintenance reward but only allows positive
objective progress (an increasing/decreasing/target-range result) to resolve an
explicit failure.
