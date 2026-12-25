# GCA Starter V3.3.108: Visual role grounding

## Confirmed baseline deficiency

The V3.3.107 60-second Blarglike baseline (`data/experiments/v33107-20261224_202036-gcastarter/`) scored raw 1 / normalized 0.0. Across strategic responses, the controller repeatedly described the animated pink `spr_enemy` object as a flower/resource and routed toward it. The baseline assessment correlates the response history with the unchanged Nutrients and Score indicators and the final wall-bump message. The run does not establish that every attempted route reached its target, but it confirms that target role claims lacked evidence and were repeated despite no observed objective progress.

## Correction

The V5 system prompt now requires object roles to be grounded in game rules and temporal visual or observed outcome evidence. It asks for neutral descriptions while identity is uncertain, prohibits treating uncertain objects as resources, and requires checking objective values after a target-directed route completes before repeating it. This rule is general-purpose and does not encode Blarglike entities or strategy.

## Validation

- Regression assertions cover role grounding, neutral uncertainty, resource-directed routing and post-route objective checks.
- `tests/test_gcastarter.py::test_strategic_prompt_v5_is_selectable_and_requests_a_bounded_plan` and `tests/test_version_registry.py::test_gcastarter_latest_is_registered_as_active_cli_profile`: passed (2 tests).
- Matched benchmark with the exact user-supplied 60-second command: raw 1 / normalized 0.0, matching V3.3.107.
- Statistical comparison: inconclusive, one sample per version, no variance or p-value.
- The corrected prompt was delivered, but all eight completed answers continued labeling pink objects as flowers and proposing resource routes while Nutrients and Score remained unchanged.

## Outcome

The correction was exercised but did not address the observed behavior in this run. It is reverted as current working; V3.3.107 remains current-working and best-performing reference. The artifact and assessment are retained. No gameplay improvement is verified.
