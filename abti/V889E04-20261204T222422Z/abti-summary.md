# ABTI Summary

- **Run:** `V8.8.9-E04` / `V889E04-20261204T222422Z`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.06690881081946223
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 32 / 48 registered checks supported by evidence
- **Checklist results:** 25 pass, 7 warning, 0 fail, 2 insufficient evidence, 14 not applicable
- **Model calls:** 114

## Warnings, failures and evidence gaps

- **WARNING E-01:** Lifecycle uncertainty — asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.199/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch)
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 295.400/299.600s=0.986 > 0.250 (duration branch)
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-04:** Missed decision boundaries — 1 decision boundaries were missed.
- **WARNING R-06:** Model inference and response parsing failures — 16 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.

## Prioritized next activities

1. Address **R-04** (WARNING): 1 decision boundaries were missed.
2. Address **R-06** (WARNING): 16 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
3. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
4. Address **E-01** (WARNING): asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.199/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch)
5. Address **E-02** (WARNING): off_line: exhausted 295.400/299.600s=0.986 > 0.250 (duration branch)
6. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
7. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

## Evidence gaps for future validation

- **E-03:** Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **E-04:** First committed objective per episode, threshold 60.0 seconds.

Investigation statuses: {"complete": 1, "deferred": 4, "failed": 0, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `39.562s`; investigation duration this resume: `287.19s`; cumulative investigation duration: `287.19s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `573.237s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 119.583 | 1 |  |
| V887-03 | incomplete | incomplete | 43.02 | 1 |  |
| V887-04 | complete | complete | 68.123 | 1 |  |
| V889-01 | incomplete | incomplete | 56.464 | 1 |  |
| V889-03 | deferred | None | N/A | 0 |  |
| V81-02 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |
| V889-04 | deferred | None | N/A | 0 |  |

Codex reported 8 distinct issues and 4 actionable improvements.
