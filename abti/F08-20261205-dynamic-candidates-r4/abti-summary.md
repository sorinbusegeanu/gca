# ABTI Summary

- **Run:** `V8.8.9` / `F08-20261205-dynamic-candidates-r4`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.09666666666666666
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 31 / 48 registered checks supported by evidence
- **Checklist results:** 28 pass, 3 warning, 0 fail, 2 insufficient evidence, 15 not applicable
- **Model calls:** 6

## Warnings, failures and evidence gaps

- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.

## Prioritized next activities

1. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
2. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
3. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

## Evidence gaps for future validation

- **E-03:** Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **E-04:** First committed objective per episode, threshold 60.0 seconds.

Investigation statuses: {"complete": 1, "deferred": 11, "failed": 0, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `66.322s`; investigation duration this resume: `186.82s`; cumulative investigation duration: `186.82s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `646.837s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V889-01 | incomplete | incomplete | 44.249 | 1 |  |
| V889-02 | incomplete | incomplete | 46.623 | 1 |  |
| V887-01 | incomplete | incomplete | 38.484 | 1 |  |
| V887-04 | complete | complete | 57.464 | 1 |  |
| V889-04 | deferred | None | N/A | 0 |  |
| V81-05 | deferred | None | N/A | 0 |  |
| V81-06 | deferred | None | N/A | 0 |  |
| V886-02 | deferred | None | N/A | 0 |  |
| V886-03 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V889-03 | deferred | None | N/A | 0 |  |
| V889-05 | deferred | None | N/A | 0 |  |
| V81-02 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |

Codex reported 15 distinct issues and 4 actionable improvements.
