# GCA Starter V2.3.0 — Independent Start_Restart feature

## Scope

V2.3.0 extracts startup and restart detection, recovery input selection, and
transition confirmation into the independent CPU feature
`agents/_gcastarter/start_restart.py`. The V2 gameplay policy delegates
lifecycle ownership through a small observation/result interface and continues
to use the existing native script executor for physical inputs.

## Behaviour

- Assesses the first episode screenshot immediately.
- Reassesses a later scene after three similar screenshots sampled at 200 ms
  intervals. Similarity uses the historical V2 8-by-6 tile matcher and 80%
  matching-tile threshold.
- Uses local OCR to recognize generic start, restart, and active-game evidence,
  localize visible start buttons, and extract quoted restart keys. Candidate
  keyboard and mouse actions are constrained by public game controls.
- Keeps CPU input ownership during recovery, retries supported candidates after
  unsuccessful execution or absent transitions, and returns ownership only
  after fresh active-game evidence. A restart script is remembered as
  successful only when execution and the resulting transition are verified.
- Runs OCR asynchronously in the V2 policy so visual recognition does not
  block observation processing. An outdated OCR result is discarded when its
  source screenshot no longer matches the current stable scene.
- Emits lifecycle start/action/success evidence. Post-mortem output adds
  per-game average verified startup and restart duration.

## Historical basis

The feature was informed by the V10.2.82–V10.2.104 lifecycle work and the
V2.1.1–V2.1.2 execution and resumption corrections. Retained V10.2.80 Asteroid
Capitalist evidence includes the visible Play button and a verified click-to-
active transition; V10.2.104 records restart instructions with nested
typographic quotes. Retained Off Line title and active screenshots exercise
start-key recognition and active-state classification.

Historical code was not imported as a runtime dependency. Recognition and
recovery are implemented in the new feature and do not depend on the prior
gameplay lifecycle implementations.

## Validation

Dedicated tests cover real retained screenshots, OCR variations, initial start,
restart after terminal screens, keyboard and mouse controls, retry after
unsuccessful attempts, stationary active gameplay, asynchronous OCR ownership,
V2 policy integration, capability-health evidence, version registration, and
per-game post-mortem timing output. The focused command
`.venv/bin/python -m pytest -q tests/test_gcastarter_start_restart.py tests/test_gcastarter_v2_scripts.py tests/test_capability_health.py tests/test_version_registry.py`
plus `tests/test_gga_postmortem.py` passed: **158 passed**. `git diff --check` and the clean V2 CLI help check also
passed. No gameplay benchmark was run, so score impact is unvalidated.
