# GCA Starter V2.0.3 ABTI Markdown publishing

**Date:** 2026-12-19  
**Change type:** Evaluation artifact publishing  
**Gameplay benchmark:** Not run for V2.0.3

## Change

The debug-enabled GCA Starter evaluator copies the three evaluation summaries to
the ABTI run mirror:

- `results.md`
- `sysout.md`
- `postmortem.md`

Raw request/response dumps remain in the local evaluation artifact directory.
The V2.0.2 fast-evaluation ABTI mirror was backfilled with its missing `results.md`.

## Validation

Targeted tests verify that the evaluation results and post-mortem are copied into
ABTI alongside sysout. The latest V2.0.2 fast evaluation completed on Asteroid
Capitalist and Off Line at 100 seconds each, scoring 0.059039 aggregate. GPT-6-Luna
medium post-mortem review completed for both episodes. This run validates V2.0.2;
V2.0.3 gameplay performance remains unvalidated.
