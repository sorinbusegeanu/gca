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

Focused regressions were added for complete OCR numeric normalization, score
candidate deduplication, and target validation without coordinate evidence.
Focused and complete suite outcomes are recorded after implementation. No
benchmark run; gameplay score impact remains unvalidated.
