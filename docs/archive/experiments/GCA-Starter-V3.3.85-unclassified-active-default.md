# GCA Starter V3.3.85 — Unclassified active default

## Finding

In the V3.3.84 Asteroid Capitalist trace, the Start_Restart controller clicked the visible Play button. A subsequent screenshot showed active gameplay, but PP-OCR returned `unknown` because the HUD exposed icons and a score without a recognized textual label. Start_Restart retained `start` state, causing subsequent strategic requests to use the recovery-only prompt.

## Correction

After a completed recovery action, a visibly changed screen that is not classified as another start or restart screen now defaults to `active`. The controller yields to normal gameplay immediately. Because active state was inferred from an unclassified screen change, `transition_confirmed` remains false and the recovery outcome is not credited as positively confirmed.

## Validation

The retained regression reproduces the unclassified changed screen after a completed start action. Focused validation is recorded after the affected Start_Restart, gameplay-script and version tests run. No gameplay benchmark was run; score impact is unvalidated.
