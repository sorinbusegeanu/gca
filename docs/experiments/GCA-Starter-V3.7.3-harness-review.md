# GCA Starter V3.7.3 — Harness review corrections

## Scope and findings

V3.7.3 records the three-loop `gca-harness-code-review` correction pass against
`docs/gca-architecture.md`, Section 2. The review found three confirmed issues:

- HCR-032: an accepted V7 gameplay plan was retained across lifecycle recovery
  reacquiring ownership and across game-time epoch reset, although the evidence
  and recommendation context had become stale.
- HCR-033: Section 2.1 described execution history as mandatory for every prompt
  variant, while V7 sends compact progress feedback through its existing feedback
  section and intentionally omits an execution-history section.
- HCR-034: Section 2.5 described Strata KV prefix reuse as a server-side
  conversation session. The client replays textual episode context on each
  request; Strata caches a matching prefix server-side.

The plan is now cleared when lifecycle recovery reacquires input ownership and
when game-time reset invalidates the context. Scene-only invalidation retains the
plan. The architecture reference now states V7's prompt behavior and the client
replay/server-side KV-prefix distinction accurately. No other confirmed issue
was established in the tools, execution environment, checks or enforcement
components after three complete review passes.

## Validation

- Focused V7, gameplay, memory, and version suites: **475 passed**.
- Full suite with the PP-OCR/CUDA startup test deselected, following the existing
  instruction to ignore GPU tests: **2,637 passed, 14 skipped, 1 failed, 1
  deselected**. The failure is the unrelated Lumine deadline boundary assertion
  `0.10000000009313226 <= 0.1` in
  `tests/test_lumine2_cpu.py::test_lumine_submission_obeys_capture_and_remaining_gameplay_deadline`.
  It also failed in the earlier full-suite run and on isolated rerun before this
  review.
- No gameplay benchmark was run. Score impact is unvalidated.

## Review record

The cumulative finding descriptions, per-loop reassessments and component totals
are in `docs/harness_review_fix_log.md` (HCR-032 through HCR-034). V3.7.3
inherits V3.7.2's V7 prompt and CPU selector behavior; the production correction
is limited to invalidating the plan when its gameplay context is no longer valid.
