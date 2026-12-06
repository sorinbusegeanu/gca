# ABTI Summary

- **Run:** `V8.8.9` / `F08-20261205-dynamic-candidates-r2`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.09666666666666666
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 32 / 48 registered checks supported by evidence
- **Checklist results:** 28 pass, 4 warning, 0 fail, 1 insufficient evidence, 15 not applicable
- **Model calls:** 6

## Warnings, failures and evidence gaps

- **WARNING E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.

## Prioritized next activities

1. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
2. Address **E-03** (WARNING): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
3. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
4. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

## Evidence gaps for future validation

- **E-04:** First committed objective per episode, threshold 60.0 seconds.

Investigation statuses: {"complete": 0, "deferred": 12, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `71.318s`; investigation duration this resume: `253.341s`; cumulative investigation duration: `253.341s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `575.322s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V889-01 | incomplete | incomplete | 44.788 | 1 |  |
| V889-02 | incomplete | incomplete | 75.292 | 1 |  |
| V886-01 | incomplete | incomplete | 47.521 | 1 |  |
| V889-03 | incomplete | incomplete | 85.74 | 1 |  |
| V81-05 | deferred | None | N/A | 0 |  |
| V81-06 | deferred | None | N/A | 0 |  |
| V886-03 | deferred | None | N/A | 0 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V889-05 | deferred | None | N/A | 0 |  |
| V883-04 | deferred | None | N/A | 0 |  |
| V886-02 | deferred | None | N/A | 0 |  |
| V81-01 | deferred | None | N/A | 0 |  |
| V889-04 | deferred | None | N/A | 0 |  |
| V81-02 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |

Codex reported 16 distinct issues and 4 actionable improvements.
