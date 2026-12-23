# GCA Starter V3.3.22 — Deduplicate postmortem evidence

## Root cause

The V3.3.21 Blarglike game assessment returned repeated screenshot IDs in `evidence_ids`. `GAME_ASSESSMENT_SCHEMA` requires unique evidence IDs, so `_assessment_request()` rejected the full assessment and marked that game unavailable even though the duplicate references did not make its content ambiguous.

## Change

Before schema validation, `_assessment_request()` now recursively normalizes only arrays whose schema declares `uniqueItems`, removing duplicate items while preserving first-occurrence order. Other response validation remains unchanged.

## Validation

- Regression test reproduces the repeated evidence reference failure and verifies normalized assessment acceptance.
- Postmortem and version tests: 101 passed. The broader GCA Starter gameplay/postmortem/version suites: 357 passed.
- Four-game 100-second run `v3322-20261223_041943-gcastarter` completed at aggregate normalized score 0.074752 (Asteroid Capitalist 0.076389; Blarglike 0; Cavebots 0.165000; Off Line 0.057618), compared with V3.3.21's 0.065102. The postmortem completed all four game assessments and cross-game synthesis; none were unavailable for duplicate evidence references.
- Score increased by 0.009649 in this single run, but the postmortem fix affects assessment acceptance, not gameplay policy. The score difference does not establish a gameplay improvement.
