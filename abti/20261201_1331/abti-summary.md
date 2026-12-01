# ABTI Summary

- Benchmark status: `complete`
- Aggregate normalized score: `0.118993`
- Checks: {'INSUFFICIENT_EVIDENCE': 90, 'WARNING': 3, 'PASS': 7}
- Deterministic findings: 3
- Investigation: `complete`

## F1–F9 capability assessment

- F1: {'INSUFFICIENT_EVIDENCE': 6}
- F2: {'INSUFFICIENT_EVIDENCE': 8}
- F3: {'INSUFFICIENT_EVIDENCE': 7}
- F4: {'INSUFFICIENT_EVIDENCE': 7}
- F5: {'INSUFFICIENT_EVIDENCE': 10}
- F6: {'INSUFFICIENT_EVIDENCE': 10}
- F7: {'INSUFFICIENT_EVIDENCE': 9, 'WARNING': 2, 'PASS': 1}
- F8: {'PASS': 1, 'INSUFFICIENT_EVIDENCE': 9}
- F9: {'INSUFFICIENT_EVIDENCE': 8}

## Recommended next activities

- Inspect gca/gga_benchmark.py and implement a focused correction for F7-02; add a regression test that reproduces the evidence.
- Inspect gca/gga_benchmark.py and implement a focused correction for F7-03; add a regression test that reproduces the evidence.
- Inspect catalog/models/ and harnesses/vlm/ and implement a focused correction for M-04; add a regression test that reproduces the evidence.
- Use game instructions and visual affordances to prioritize likely start/attack controls, then treat repeated no-change feedback as evidence to abandon an action family. Preserve the later successful behavior for comparison.
- Detect battle transitions and score resets explicitly, preserve the prior battle's successful policy, and evaluate whether the restart/recovery sequence is intentional and score maximizing.
- Retain the Cavebots and Asteroid Capitalist changes as candidates for follow-up, then repeat the fixed benchmark to test whether the gains persist while addressing the zero-score games.
- Review the game instructions and visual state transitions, then test a small set of distinct key/action hypotheses and stop repeating actions that produce no measurable progress.
- Check whether the set_keys sequence changes game state and whether the evaluator captures the intended objective. Use observed board changes to select and retain actions that advance it.
- Record accepted and rejected guidance with request/response and proposal correlations, the selected versus counterfactual action, subsequent visual/evaluator effects, and reward attribution. Keep score and reward definitions distinct.
- Populate score progression from evaluator events and preserve correlation IDs through request, response, proposal, selection, input execution, state change and score updates. Report missing artifacts explicitly.

## Evidence limits

Semantic gameplay correctness is not inferred by deterministic checks when required evidence is absent.
