# GCA Starter V1.4.6: Agent57 debug learning loop

## Change

The existing `--debug` event stream now records selected action confirmation and
Agent57 registration outcomes; score readings, deltas, overlapping action-bearing
strategy intervals, attributed reward and skip reasons; positive sequence storage,
replay selection and CPU fallback; and strategy selection counts, reward
statistics, UCB values and exploration bonuses. Events are submitted through the
existing asynchronous writer and carry the episode, gameplay timestamp, and
observation/request/action identifiers available at each boundary.

Instrumentation does not issue model requests or alter score attribution,
strategy selection, or action execution.

## Validation

Targeted tests cover event content and correlations, confirmed and rejected action
registration, attribution skips, replay fallback, UCB statistics, and writing to
`events.jsonl`. No gameplay benchmark was run.

## Profile

- Benchmark identifier: `V1.4.6-GCA-Starter`
- Default model: `Qwen/Qwen3.5-0.8B`
- Instrumentation: enabled only by `--debug`
