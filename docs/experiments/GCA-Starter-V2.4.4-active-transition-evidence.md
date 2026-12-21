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

## Four-game validation

Command: `.venv/bin/python tools/gcastarter.py --eval-start-restart --debug --duration 60`

Run: `data/experiments/v244-20261221_121527-gcastarter/`

| Game | Opportunities | Success | Mean duration | P95 duration | False activations |
|---|---:|---:|---:|---:|---:|
| Asteroid Capitalist | 1 | 1/1 | 6.00s | 6.00s | 0 |
| Blarglike | 1 | 1/1 | 7.00s | 7.00s | 0 |
| Cavebots | 0 | N/A | N/A | N/A | 0 |
| Off Line | 2 | 1/2 | 26.30s | 50.20s | 0 |

Asteroid's Play click was physically verified at normalized `(0.5125, 0.6165)` and active gameplay was confirmed 6.00 seconds after the opportunity began. Blarglike's `r` key and Off Line's Space key were also physically verified; their initial starts were confirmed in 7.00 and 2.40 seconds respectively. Cavebots produced no recovery opportunity or false activation.

Off Line exposed one remaining failure: after the game returned to its title/restart screen with score 46, the evaluator recorded a second start opportunity but no corresponding recovery attempt before the 60-second limit. This is counted as a failure, not omitted from the report. The recovery controller remained in lifecycle wait after the screen was recognized. That follow-up is not claimed as fixed by V2.4.4. Gameplay score impact is not assessed by this lifecycle-only evaluation.

## 300-second validation

Command: `.venv/bin/python tools/gcastarter.py --eval-start-restart --debug --duration 300`

Run: `data/experiments/v244-20261221_123252-gcastarter/`

| Game | Opportunities | Success | Mean duration | P95 duration | False activations |
|---|---:|---:|---:|---:|---:|
| Asteroid Capitalist | 2 | 1/2 | 120.20s | 234.60s | 0 |
| Blarglike | 1 | 1/1 | 6.40s | 6.40s | 0 |
| Cavebots | 0 | N/A | N/A | N/A | 0 |
| Off Line | 2 | 1/2 | 146.30s | 290.20s | 0 |

The initial starts in Asteroid Capitalist, Blarglike and Off Line were physically confirmed and transitioned to active play. Asteroid Capitalist and Off Line each later returned to a contextual start/restart screen. Both opportunities were counted as failures because neither had a dispatched recovery attempt before the 300-second episode ended. The trace records repeated lifecycle-wait decisions but does not expose whether the tool was waiting on stale execution correlation or a pending runtime execution, so the cause of these later missed attempts remains unconfirmed. The results confirm that V2.4.4 improves start transitions but does not yet establish reliable restart recovery.
