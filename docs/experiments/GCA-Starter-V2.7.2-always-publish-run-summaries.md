# GCA Starter V2.7.2 — Always publish run summaries to ABTI

## Changes

- Publish the run's Markdown summaries and stdout transcript to `abti/<run-id>/` after every completed GCA Starter run, including runs without `--debug` and Start_Restart evaluation runs.
- Copy the post-mortem and script-consolidation reports whenever they were generated.
- Keep raw debug event import and PP-OCR shadow report generation behind `--debug`; raw debug files remain local to the experiment directory.
- Increment the GCA Starter version to V2.7.2.

## Validation

Focused publisher regressions cover summary publication with and without debug evidence. No gameplay benchmark was run; gameplay impact is unvalidated.
