# GCA Starter V3.3.55 — health and resource rewards

## Change

CPU learning now combines normalized score progression (0.50), semantic objective-indicator progress (0.35) and visual exploration (0.15). Weights are renormalized across components with valid measurements and verified execution attribution. Indicator directions support increase, decrease, maintain and target range. Related indicators can share a reward group; resource consumption is positive only when another indicator in the group improves.

Indicator changes retain OCR baselines on null readings and are sent to the explorer with source and verified execution attribution. Ambiguous multiple-script intervals remain unattributed. Strategic indicator definitions and response validation use the same reward-semantics contract.

## Verification

Focused CPU, indicator collection, response validation, capability-health and version tests passed (371 passed). The retained V3.3.52 trace correctly reports the new objective reward capability as `NOT_EXERCISED`. No gameplay benchmark was run; score impact is unvalidated.
