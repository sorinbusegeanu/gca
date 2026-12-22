# GCA Starter V3.2.36 — Postmortem corrections PM01–PM10

## Scope

Corrected offline postmortem evidence collection, GPT Luna assessments, validation,
correlation and report aggregation using `abti/v3233-20261222_173547-gcastarter`.
Gameplay decisions, strategic prompts and runtime scheduling are unchanged.

## Changes

- Builds eligible invocation records from consolidated post-game evidence and, for
  older traces, the matching arbitration, native execution and dispatch events.
  Missing physical confirmation is reported as missing evidence, not as ineligible.
- Sends per-execution inputs, physical status, timing, observations, screenshots,
  score/indicator measurements and OCR text to GPT Luna. Aggregates validated
  outcomes and coverage by game and script.
- Sends execution outcome reviews in bounded batches so large episodes do not
  require one oversized multimodal response. The main review retains sampled
  lifecycle screenshots and all available strategic request source screenshots.
- Includes Tesseract and PP-OCR text without keyword prefiltering. GPT classifies
  each region as failure, non-failure or uncertain and links only preceding,
  canonical execution IDs. The old in-game A03 assessment is no longer used as
  postmortem failure evidence.
- Links strategic requests, response script IDs, CPU selection and physical
  execution; strategic freshness no longer depends on an A03 label.
- Resolves request screenshot IDs and references against retained images and
  records unavailable references.
- Calculates physical, pixel, score, health, resource and paired-screenshot
  measurement coverage independently from GPT outcome coverage.
- Pairs recovery events by stable ID and uses a consistent monotonic clock, with
  same-domain elapsed-time fallback. P07 requires explicit deadline and activation
  timestamps; P09 is calculated from actual request submissions.
- Validates identifiers and causal evidence conservatively; unsupported causes
  are normalized to `unknown`.

## Verification

- `tests/test_gga_postmortem.py`: 45 passed.
- Full suite: 2,294 passed, 14 skipped.
- Deterministic reference-artifact processing found eligible invocations in all
  four V3.2.33 games, including native-event reconstructions. P07 had zero valid
  deadline/activation pairs, so the historical 91.9-second value is now omitted.
- No live GPT postmortem request or gameplay benchmark was run. Gameplay score
  impact is unvalidated.

## Version

Active Starter and benchmark profile: V3.2.36 / V3.2.36-GCA-Starter.
