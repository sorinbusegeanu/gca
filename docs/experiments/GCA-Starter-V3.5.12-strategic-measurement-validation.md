# GCA Starter V3.5.12 — strategic measurement validation

## Finding

The V3.5.11 Blarglike trace has seven valid V6 responses containing `score`,
`indicator_values` and `gameplay_failures`. `validate_response()` did not list
those fields as supported, so every response reported all three as ignored.
The existing application path still queued raw parsed values, which made the
runtime state inconsistent with its validation record and left measurement
integrity outside the response validator.

## Changes

- Retain finite score values, named numeric indicator values and bounded visible
  failure messages in `ResponseValidation`.
- Isolate malformed measurement entries with validation diagnostics while
  preserving otherwise valid scripts and recommendations.
- Apply only validated measurements to source-correlated score rewards,
  objective changes, failure feedback and strategic execution snapshots.
- Include accepted measurements in response evidence. The next strategic prompt
  continues to receive current objective values and changes through the existing
  prompt state path.
- Show the last accepted strategic score and resources in screen history. Keep
  PP-OCR lifecycle status separate from strategic measurements.

## Validation

Focused regression tests cover supported-field validation, source identity,
execution-history correlation, score reward input, objective changes, visible
failure feedback, missing values and screen-history display.

No V3.5.12 gameplay benchmark has run. Gameplay score impact is unvalidated.
