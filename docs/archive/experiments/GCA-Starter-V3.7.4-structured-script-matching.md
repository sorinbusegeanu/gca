# GCA Starter V3.7.4 — Structured matching and recommendation corrections

## Change

New strategic scripts carry validated `capabilities`, `target_types`, and `risk_level` metadata through the script library and compact script catalogue shown to the planner. They may also provide a concise `description`, which validation preserves; scripts without one keep the generated input summary. The V7 response can identify `required_capabilities` and `preferred_target_types` for its current plan. The CPU ranks script candidates with a bounded UCB bonus derived from capability overlap, target overlap, and risk compatibility with the strategy wording. It also uses the script ID and description for text relevance. Non-script CPU actions receive zero script objective relevance. Missing capability metadata contributes no structured bonus, while an available description can still contribute text relevance.

Each accepted strategic response advances a recommendation generation. A recommended script receives one first-opportunity selection per generation; a later response recommending the same ID grants a fresh opportunity. A script execution already in progress continues through the existing execution path. Learned reward, learned effectiveness, and adaptive UCB exploration remain in the selection score. Descriptions and capability metadata affect candidate ranking only and do not change the script's action steps.

The architecture record was corrected to describe the actual V7 contract: current gameplay input remains timed key and mouse scripts; V7 supplies compact progress feedback in the existing feedback section rather than a separate execution-history section. Reusable, state-aware behaviours remain the intended strategic abstraction.

## Validation

- HCR-035/036/037 red regressions reproduced missing description schema/preservation, missing recommendation generation support, and missing script-only text relevance.
- Focused strategic-plan, gameplay-script, UCB/reward and recommendation tests: **344 passed**.
- Final full suite for the combined V3.7.4 change: **2,642 passed, 14 skipped, 3 failed**. Two Off Line startup tests failed because the PP-OCR worker reported CUDA out of memory; one Lumine deadline test exceeded the deadline by approximately 9e-11 seconds. No V3.7.4 regression test failed.
- No gameplay benchmark was run. Gameplay score impact is unvalidated.

## Known limits

Risk compatibility currently maps clear cautious or aggressive terms in the strategy to low or high risk; neutral strategy text prefers medium risk. This affects ranking only. Existing scripts without structured metadata remain executable and receive no capability relevance bonus.
