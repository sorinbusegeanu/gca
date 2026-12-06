# ABTI Summary

- **Run:** `V8.8.9` / `F08-20261205-dynamic-candidates-r3`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.095
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 30 / 48 registered checks supported by evidence
- **Checklist results:** 25 pass, 5 warning, 0 fail, 2 insufficient evidence, 16 not applicable
- **Model calls:** 6

## Warnings, failures and evidence gaps

- **WARNING E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING R-01:** Screenshot capture latency — 1 latency samples are invalid or exceed 0.500s.
- **WARNING R-04:** Missed decision boundaries — 4 decision boundaries were missed.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **INSUFFICIENT_EVIDENCE E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.

## Prioritized next activities

1. Address **R-01** (WARNING): 1 latency samples are invalid or exceed 0.500s.
2. Address **R-04** (WARNING): 4 decision boundaries were missed.
3. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
4. Address **E-03** (WARNING): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
5. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.

## Evidence gaps for future validation

- **E-04:** First committed objective per episode, threshold 60.0 seconds.
- **E-06:** Applicable strategic guidance followed by attributable beneficial objective reward within the window.

Investigation statuses: {"complete": 0, "deferred": 15, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `86.802s`; investigation duration this resume: `203.395s`; cumulative investigation duration: `203.395s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `609.781s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 73.645 | 1 |  |
| V889-01 | incomplete | incomplete | 38.727 | 1 |  |
| V889-02 | incomplete | incomplete | 39.749 | 1 |  |
| V81-06 | incomplete | incomplete | 51.274 | 1 |  |
| V883-01 | deferred | None | N/A | 0 |  |
| V883-04 | deferred | None | N/A | 0 |  |
| V886-01 | deferred | None | N/A | 0 |  |
| V886-02 | deferred | None | N/A | 0 |  |
| V886-03 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V889-03 | deferred | None | N/A | 0 |  |
| V889-04 | deferred | None | N/A | 0 |  |
| V889-05 | deferred | None | N/A | 0 |  |
| V81-02 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |
| V889-06 | deferred | None | N/A | 0 |  |
| V889-07 | deferred | None | N/A | 0 |  |

Codex reported 19 distinct issues and 4 actionable improvements.
