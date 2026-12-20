# GCA Starter V2.1.1 — Lifecycle resumption and CPU execution

## Evidence and correction

The retained V2.0.54 CPU-only run `v2054-20261220_175230-gcastarter` shows an
initial title-screen click being physically dispatched, while subsequent
lifecycle arbitration remains in `start` and repeatedly issues empty lifecycle
steps even after screenshots show active gameplay. Its `start-click-center`
request was 50 ms. Physical mouse down/up dispatches at game times 0.483 s and
0.533 s confirm that interval, but native completion polling took 376 ms. The
verifier previously used that wall interval and marked the click partial. It now
uses runtime frame progression when present, then physical dispatch game-clock
intervals, and uses monotonic completion time only as a fallback. Replaying the
retained trace through the verifier now gives this click `completed` at 50 ms.
The trace remains separate from evaluator score information available to the
agent.

The lifecycle flow confirms active gameplay separately from recovery-script
verification. It credits a restart candidate only when its execution and the
active transition are both verified. Active-state confirmation counts distinct
observation IDs; replaying one observation neither confirms gameplay nor repeats
an empty release action. Production-path regressions cover a start click with
incomplete execution evidence, visual transition, CPU gameplay script selection,
and verified versus unverified restart credit.

`agents/_gcastarter/execution_verification.py` provides shared press/release
input evidence, accumulated native execution evidence and `pending` status for
running work. Incomplete evidence remains distinct from failure and does not
keep gameplay in lifecycle recovery after visual active-state confirmation.

## Validation

- Focused lifecycle, execution-verification and Starter suites: **170 passed**.
- Full repository suite: **1,995 passed, 14 skipped, 2 failed**. The failures are the pre-existing missing retained V10.2.109 trace fixture (`tests/test_capability_health.py`) and stale `scipy==1.18.1` lockfile expectation (`tests/test_dependency_manifest.py`).
- Replayed the retained V2.0.54 start-click events through the corrected verifier: `completed`, 50 ms.
- Gameplay benchmark: not run; score impact is unvalidated.
