# GCA Starter V2.4.2 — Start_Restart recognition and evaluation corrections

## Hypothesis

Using the fast V2.4.0 OCR pass first, limiting fallback work, and requiring
contextual lifecycle evidence will reduce missed starts and false detections.
Evaluating only confirmed active transitions and correlating physical execution
by attempt ID will make recovery outcomes reliable.

## Evidence and implementation

Review of the V2.4.1 runs `v241-20261221_104252-gcastarter` and
`v241-20261221_110553-gcastarter` found three distinct recognition failures:

- Asteroid Capitalist's retained screenshot contains a visible Play button and
  a WASD/arrow/mouse control instruction. OCR could read the screen but spent
  multiple passes and sometimes returned `unknown` before the button was
  localized.
- Blarglike's title explicitly says “Press Any Key to Begin!” against a dense
  pixel-art background. Full-frame OCR missed the prompt, so the evaluator
  recorded no opportunity.
- Cavebots' active screenshot says “Welcome to CaveBots!” and shows an Energy
  HUD. Fuzzy matching compared character windows with different word counts;
  the unrelated OCR words `am hover` matched `game over` and created a false
  restart opportunity.

V2.4.2 restores the V2.4.0 contrast-enhanced, source-resolution Tesseract pass
as primary. Alternative preprocessing runs only after that pass is inconclusive.
The fallback first OCRs a bounded number of image-derived text lines, then tries
the existing scaled/thresholded whole-frame variants. Each Tesseract timeout is
handled separately, earlier results remain available, and visual button OCR is
capped at three candidate regions within the shared two-second OCR budget.
Candidate OCR results are selected by Tesseract word confidence among results
that provide coherent lifecycle context; recovery keywords do not add a score.

Lifecycle detection now rejects isolated Play/Restart button labels. A Play
button needs public control or start context; explicit key instructions such as
Blarglike's Any Key prompt remain sufficient. Fuzzy matching operates on
word-aligned OCR typos, preventing the Cavebots false positive. Start/restart
evaluation confirms active gameplay over two distinct fresh observations and
credits success only to a matching completed recovery attempt. Any opportunity
still open at episode end is reported as an unverified failure.

## Validation

Targeted Start_Restart and evaluation tests cover the retained Asteroid,
Blarglike and Cavebots screenshots, isolated buttons, OCR timeouts, bounded
button OCR, active-transition confirmation, missed recovery and physical action
correlation. The four-game 60-second run completed with Asteroid 0/1,
Blarglike 1/1, Cavebots 0 opportunities, and Off Line 0/1. Trace review showed
that Asteroid and Off Line began with a CPU gameplay script still in flight.
The policy withheld the first Start_Restart action, but the tool had already
recorded that undelivered action as an attempt and then waited for its execution
feedback. This is corrected in V2.4.3. V2.4.2 evaluation artifact:
`data/experiments/v242-20261221_115408-gcastarter/start_restart_eval.md`.
