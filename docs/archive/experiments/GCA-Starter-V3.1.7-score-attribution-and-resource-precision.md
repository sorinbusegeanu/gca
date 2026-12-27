# GCA Starter V3.1.7 Score Attribution and Resource Precision

## Change

- `GetScore` extracts current score and high score independently. A high score
  without a current score leaves the current value missing.
- Unlabelled numeric OCR lines are ignored as scores, avoiding false reward
  baselines from resource counters.
- OCR score results carry their source observation, script arm and verified
  execution ID through the asynchronous queue. Score deltas are credited directly
  to that arm; ineligible deltas update the baseline without being buffered for a
  later action.
- `GetHealth` preserves decimal resource values and captures the maximum for
  counters such as `Battery: 28/50`.

## Validation

Focused regressions cover high-score ordering and high-score-only screens,
standalone numeric counters, delayed score attribution across two arms, source
observation and execution IDs, decimal resources and current/maximum readings.
The affected OCR, CPU and typed-tool suites passed. No gameplay benchmark was
run; score impact is unvalidated.
