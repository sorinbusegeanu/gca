# GCA Starter V2.4.4 — Active gameplay transition evidence

## Finding

The V2.4.1 traces show that the active-screen recognizer was too dependent on OCR-readable HUD labels. In both `v241-20261221_104252-gcastarter` and `v241-20261221_110553-gcastarter`, Asteroid Capitalist and Off Line created a start opportunity but the evaluation trace contained no action attempts or confirmed transition. Off Line's retained gameplay screenshot shows the score increasing while its OCR text has no `Score: <number>` label. Asteroid Capitalist's gameplay screen contains the player ship and HUD graphics but no text matching the active HUD expression.

Asteroid also had a separate V2.4.1 button-localization error: lifecycle actions targeted approximately `(417, 436)` in a `1600 × 900` viewport, while the visible Play button in the retained menu is centered near `(800, 626)`. V2.4.2's historical OCR path correction fixed the target on the V2.4.3 run: the dispatched click was near `(820, 616)`, and the following retained screenshot shows the active playfield. The remaining failure was transition classification.

The Cavebots traces contained `Welcome` and `Hover` overlay text interpreted as `game over` in V2.4.1. V2.4.2's contextual fuzzy matching correction removed that false lifecycle activation; V2.4.3 recorded no Cavebots opportunity or false activation. Blarglike's `Press Any Key to Begin!` screen was recognized and its `r` action completed successfully.

## Correction

The controller now accepts a visually distinct, non-lifecycle screen as transition evidence only after a matching recovery action is confirmed as physically completed. It requires two fresh observations before returning input ownership. The evaluation monitor applies the same rule independently and requires a completed attempt correlated to the current opportunity. OCR-recognized active HUD evidence remains supported.

No game-specific labels, coordinates, or lifecycle rules were added. The existing screen similarity threshold is reused.

## Validation

Targeted tests use the retained Off Line title and active screenshots and verify that the controller and independent evaluator both require a completed recovery action and two fresh transformed-screen observations. The focused lifecycle and V2 policy tests passed: **135 passed**.

The requested four-game, 60-second `--eval-start-restart` validation is running. Its results will be appended here after completion. Gameplay score impact is not assessed by this lifecycle-only evaluation.
