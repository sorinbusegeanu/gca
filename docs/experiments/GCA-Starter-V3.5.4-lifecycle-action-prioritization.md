# GCA Starter V3.5.4 — evidence-ranked lifecycle actions

## Change

Lifecycle candidates now use one stable priority list: explicit instruction matched to an OCR-visible button; explicit keyboard instruction; OCR-grounded lifecycle button; previously successful action supported on the current screen; engine-declared lifecycle controls; generic recovery fallbacks. Button instructions are correlated with normalized OCR button regions and their visual rectangles. Equivalent actions are deduplicated, preserving the first and highest-ranked evidence source.

## Validation

Focused regression verifies that “Click Play” ranks the matching visible button first even when Space is declared as a lifecycle key. Existing lifecycle progression, attempt tracking and execution verification tests remain in the lifecycle suite. Gameplay score impact is unvalidated; no benchmark has run for V3.5.4.
