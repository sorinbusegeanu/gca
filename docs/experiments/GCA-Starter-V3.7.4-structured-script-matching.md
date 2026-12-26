# GCA Starter V3.7.4 — Structured script capability matching

## Change

New strategic scripts carry validated `capabilities`, `target_types`, and `risk_level` metadata through the script library and compact script catalogue shown to the planner. The V7 response can identify `required_capabilities` and `preferred_target_types` for its current plan. The CPU ranks script candidates with a bounded UCB bonus derived from capability overlap, target overlap, and risk compatibility with the strategy wording. Scripts with absent or incomplete metadata receive zero relevance. Candidate ranking does not bypass the existing observation-based applicability checks or alter execution.

Learned reward, learned effectiveness, and adaptive UCB exploration remain in the selection score. Metadata is informational and does not change the script's action steps.

## Validation

- Focused strategic-plan, episode-memory, version, and response-validation tests: **55 passed**.
- Focused strategic-plan, gameplay-script, episode-memory, and version suites after updating schema expectations and planner catalogue rendering: **354 passed**.
- Final full suite: **2,639 passed, 14 skipped, 3 failed**. The failures were two Off Line startup tests whose resident PP-OCR worker could not initialize because CUDA reported out of memory, and a Lumine deadline assertion exceeding its limit by approximately 9e-11 seconds. No V3.7.4 tests failed.
- No gameplay benchmark was run. Gameplay score impact is unvalidated.

## Known limits

Risk compatibility currently maps clear cautious or aggressive terms in the strategy to low or high risk; neutral strategy text prefers medium risk. This affects ranking only. Existing scripts without structured metadata remain executable and receive no capability relevance bonus.
