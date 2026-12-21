# GCA Starter V2.4.1 — Start_Restart recognition and recovery

## Hypothesis

More robust generic OCR and action-correlated recovery state should reduce missed
starts/restarts without taking input ownership from active gameplay on ambiguous
screens.

## Evidence and implementation

Review of `v240-20261221_100235-gcastarter` showed two recurring evidence gaps.
Off Line's title text explicitly said “press space to start”, but the runtime's
gameplay control list contained only arrow keys, so Space was filtered before
dispatch. Asteroid screenshots showed “CONGRATULATIONS, YOU EARNED $10” and a
Play control; subsequent opportunities had no confirmed action attempts. Cavebots
OCR included an isolated `Play` token alongside active-game text, so that word
alone is not enough to establish a lifecycle screen.

The new V2.4.1 Asteroid run confirmed that the title screen OCR can read the
button as `PAY` within the public instruction text. Fuzzy button matching
initially localized that word at normalized `(0.26, 0.44)` instead of the visible
Play button near `(0.50, 0.63)`. Button-label matching now uses a stricter
threshold and falls back to OCR inside generic, visually detected rectangular
button contours. An initial asynchronous OCR result remains eligible when the
animated title changes before the worker finishes.

V2.4.1 combines gameplay and lifecycle controls for candidate validation, uses
upscaled/contrast/threshold Tesseract passes with alternate segmentation modes,
and applies fuzzy matching to lifecycle phrases and key labels. A lone Play is
accepted only as a localized button label without positive active HUD evidence.
Completion cues are treated as restart opportunities. Three similar screenshots
remain the gate for detection while active; recovery evaluates every fresh
screenshot for positive active HUD evidence. Successfully verified recovery
actions retain a localized screen reference and are preferred on later matches.
Recovery attempts have unique IDs and only matching physical feedback can earn
success attribution. The evaluation monitor classifies screenshots independently
and leaves failed or insufficient OCR as unknown.

The V2.4.0 retained opportunity screenshot pairs yielded whole-screen tile
similarity of 0.57 for its one successful transition and 0.71–0.99 for five
unsuccessful transitions that remained visually close to the originating
screen. The reference matcher combines its localized 70% stable-tile score (at
least 0.94) with a whole-screen floor of 0.80. This avoids treating the large
scene change in the observed successful transition as a match while allowing
small animated or changing UI regions. Repeated positive reference matches
within the same game still require validation in the new four-game run.

## Validation

Dedicated Start_Restart and evaluation regressions cover the actual Off Line
control split, fuzzy OCR, completion cues, localized reference matching,
active-transition freshness, independent evaluation and execution-attempt
correlation. The four-game `--eval-start-restart` gameplay run is pending; no
runtime success rates or score impact are claimed until it completes.
