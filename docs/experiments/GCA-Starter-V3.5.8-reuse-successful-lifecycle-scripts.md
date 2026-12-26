# GCA Starter V3.5.8 — reuse successful lifecycle scripts

## Change

`StartRestart` now retains a bounded collection of lifecycle scripts whose
verified execution was followed by confirmed active gameplay. Each entry stores
the start or restart screen reference, action, script ID and transition evidence.
The collection persists across lifecycle transitions during the episode and is
cleared by the episode reset.

When a later lifecycle screen matches a stored reference, its successful action
is ranked ahead of declared engine keys and other recovery candidates. Reuse
still requires current controls to permit the action. Mouse targets must match a
currently visible button position or lie inside current labeled button evidence.
After a failed reuse, selection advances to the next untried candidate in the
existing evidence-ranked pool. Start and restart use the same path.

Candidate ordering now resets the attempt history before constructing candidates
for a new lifecycle context. This keeps stale attempts from moving a matching
successful script behind the engine fallback.

## Regression coverage

Deterministic tests cover successful start and restart registration, reuse on
matching screen references, rejection on a different screen, priority over
declared lifecycle keys, current visual validation for mouse coordinates,
retention through another lifecycle context, episode reset, and fallback after
failure. CPU gameplay reward learning is unchanged by lifecycle script storage.

Validation used the project environment with PP-OCR set to CPU:

```text
GCA_PPOCR_DEVICE=cpu .venv/bin/python -m pytest -q tests/test_gcastarter_start_restart.py
95 passed
```

Selected gameplay integration regressions passed (3 tests), and version
registration is checked separately. No gameplay benchmark ran; gameplay score
effect is unvalidated.
