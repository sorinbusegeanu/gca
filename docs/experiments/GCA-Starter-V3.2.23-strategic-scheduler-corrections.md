# GCA Starter V3.2.23 — Strategic scheduler corrections

## Change

Fixes confirmed defects B38–B45 in the V3.2.22 async strategic pipeline:

- Prepared requests are preserved across newer observations when the episode, context generation and recovery identity remain valid.
- Monotonic deadlines wake the independent scheduler. It can schedule the next inference without waiting for gameplay response harvesting, and the gameplay loop applies completed recommendations at its next decision boundary.
- Inference cancellation is handled as a request result; scheduler cancellation and completion can be recovered by starting a new scheduler task.
- Background preparation returns request-specific execution assessment/history evidence and records its full duration from worker entry through readiness.
- Episode reset blocks the previous snapshot, cancels inference, reconciles completion, then clears prior-context metadata. Completion and submission records stay associated by request ID.
- Recovery grounding receives the actual mouse permission at every check. Executed strategic mouse recommendations receive the strategic-recovery classification and are consumed by the gameplay coordinator.

B36 is untouched. Gameplay recommendations, CPU selection and reward calculation are unchanged.

## Validation

Focused regressions cover same-context observation arrival during preparation, monotonic deadline firing without a new observation, inference cancellation survival, request-scoped evidence and timing, episode-reset cancellation, scheduling without the gameplay-harvest signal, and mouse permission/classification. Relevant suites passed:

```text
.venv/bin/python -m pytest tests/test_gcastarter_gameplay_scripts.py tests/test_gcastarter_start_restart.py tests/test_version_registry.py -q
230 passed
```

No gameplay benchmark was run; gameplay impact is unvalidated.
