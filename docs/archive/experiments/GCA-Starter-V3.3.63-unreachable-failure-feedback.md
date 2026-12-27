# GCA Starter V3.3.63 — Recognize unreachable-target failure feedback

## Finding

In the V3.3.62 R01 trace, PP-OCR repeatedly recognized `Unreachable block`.
The gameplay text collector's explicit-failure matcher did not include
`unreachable`, so these observations created no CPU failure-feedback record
even when the evidence window contained completed actions. `Error: can't dig
here` was separately recognized, but it was absent in many later observations.

## Correction

Add the generic word `unreachable` to explicit gameplay failure recognition.
The existing execution correlation and CPU penalty path remains unchanged.

## Verification

- Added an end-to-end collector regression proving that `Unreachable block`
  is correlated with the matching verified execution and penalizes that arm.
- The test failed before the matcher change.
- Focused gameplay/version suite: 196 passed.
- Matched FastEval3 completed 3/3: raw 298, 126, 188; normalized mean 0.340000
  (SD 0.145182). Artifact: `data/experiments/v3363-20261224_004807-gcastarter/`.
- Compared with V3.3.60 (n=6, mean 0.332778, SD 0.078561): delta +0.007222;
  one-sided Welch p=0.529184. Deterministic decision: retain, with score gain
  unproven.
- The traces recorded 43, 136 and 83 uniquely execution-associated penalties
  whose message was `Unreachable block`, confirming the new recognition path
  reached CPU feedback.
- A later V3.3.63 response still proposed several left-click coordinate
  variants after citing repeated unreachable failures, alongside only one
  right-click movement and one scroll script. This is the next prompt finding.
