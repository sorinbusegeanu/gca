# GCA Starter V3.1.2 Score Reward Ownership

## Change

`GetScore` now returns a numeric cumulative score or `None` when the current screenshot does not contain a reliable score. It is stateless. The asynchronous PP-OCR worker forwards the value and source evidence to the decision loop.

The CPU reward function owns score history and delta calculation. It retains the last valid score, treats `None` as zero delta without changing that baseline, and updates the baseline after every valid reading. Positive score deltas are added to visual responsiveness and novelty reward and credited through existing verified script attribution and UCB statistics. A score drop or StartRestart transition into restart clears the baseline.

## Validation

Focused score and OCR handoff tests: 17 passed. Full GCA Starter regression suite: 350 passed in 7.98s.

No gameplay benchmark was run, so score impact is unvalidated.
