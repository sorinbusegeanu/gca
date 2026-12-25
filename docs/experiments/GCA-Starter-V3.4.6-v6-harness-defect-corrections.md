# GCA Starter V3.4.6 — V6 harness defect corrections

## Scope

Correct the ten confirmed V6 harness defects IM08, TL10–TL11, CF11–CF12,
CH07–CH08 and EN10–EN12 in the existing components. No gameplay benchmark was
run; normalized score impact is unvalidated.

## Corrections

- Objective compaction classifies measurements by `kind`, retains the newest
  score and prevents zero-permitted resource slices from retaining all rows.
- Score candidates are filtered and deduplicated by numeric value before semantic
  ranking and ambiguity checks. OCR numeric parsing normalizes complete decimal,
  grouped and whitespace-separated readings consistently for targeted and
  full-screen paths.
- Repeated consistent anomalous score measurements can correct the baseline in
  either direction without artificial reward; isolated readings remain excluded.
- Recovery progress on an unclassified changed screen no longer establishes
  active gameplay. StartRestart keeps ownership while seeking terminal evidence.
- Objective comparison preserves quantity, direction, condition and polarity
  differences while normalizing common paraphrases.
- Spatial target actions require explicit coordinate evidence. Fresh strategic
  recommendations renew applicability for existing script IDs, while expired
  recommendation influence is removed before intrinsic CPU eligibility is tested.
- Invocation classification gives authoritative state precedence, including
  multi-step in-progress scripts with verified intermediate steps.
- V6 strategic findings request normalized (x,y) target coordinates.

## Validation

Focused regressions cover complete and malformed OCR numbers, score candidate
deduplication, score-baseline correction, recovery ownership and assistance,
objective quantity/direction/condition/polarity equivalence, strict target
coordinates, recommendation evidence renewal, and invocation state precedence.
The focused gameplay, OCR, postmortem and version suites passed. The final full
suite passed 2,514 tests, skipped 14 evidence/environment-dependent tests, and
deselected three cases: two require missing retained V3.2.3 artifacts and one
asserts GPU selection while the CPU OCR override is active. The default-device
full-suite attempt confirmed local PP-OCR GPU initialization fails from CUDA
out-of-memory; the CPU override run passed. `git diff --check` passed. No
benchmark run; gameplay score impact remains unvalidated.
