# GCA Starter V3.3.124 — ignore unrecognized response metadata

## Baseline evidence

The exact requested debug-enabled Blarglike baseline ran as V3.3.123 at
`data/experiments/v33123-20261225_070329-gcastarter/`. It completed one 300-second
episode with evaluator raw score 2 and normalized score 0.0011098779134295228.
The integrated assessment is in that artifact's `gameplay_assessment.md`.

The raw strategic answers and trace contain 34 completed model responses, of
which eight failed with `ValueError: strategic response must contain the script
fields and optional objective_indicators`. `answer_000006.json` and seven other
responses included canonical recommendation and/or script fields plus
unrecognized metadata. `answer_000012.json` had no canonical action fields.
This was traced to the allowlist condition in
`agents/_gcastarter/strategic_scripts.py::validate_response`, which rejected a
response before per-field validation. The game score and nutrient evidence do
not establish that any discarded proposal would improve score.

## Correction

V3.3.124 accepts a mapping when its required base fields are present, filters
unknown top-level keys before validating supported fields, and records at most
20 ignored field names plus the complete count in the `model.response` trace.
The change does not map extra model fields such as `analysis`, `plan`, or
`candidate_actions` into canonical action fields. It preserves existing
individual validation for scripts, recommendations, objective indicators,
plans and memory operations.

## Validation and review

- Regression tests reproduce the old top-level rejection and verify valid
  recommendations, new scripts and memory updates survive unknown fields.
- A production response-harvest test combines unknown metadata with malformed
  memory updates, confirms valid actions survive, and verifies bounded ignored
  field diagnostics in the trace event.
- Presence flags remain enforced by the direct response validator, while memory
  contents remain available for independent validation. The selected runtime
  response schema also declares its required fields.
- Ignored-field diagnostics preserve the first 20 keys in response order,
  truncate names to 128 characters, and report the full count; a focused test
  checks ordering, truncation and count.
- `.venv/bin/python -m pytest tests/test_gcastarter_gameplay_scripts.py tests/test_gcastarter_validation_verification_corrections.py tests/test_version_registry.py -q` — 271 passed. The additional final ordering assertion also passes in isolation.
- Independent fresh-context code review found no remaining blocker after the
  presence checks and diagnostic caps were added.

## Benchmark and status

The candidate benchmark has not run. The user explicitly instructed not to run
the next benchmark. Therefore functional correctness is supported by tests, but
candidate exercise during gameplay, gameplay effectiveness and statistical score
change are unverified. V3.3.123 remains the only run in this loop and supplies
both initial score references (raw 2, normalized 0.0011098779; one repetition).
The next benchmark must use the unchanged supplied command if the user resumes
the loop.
