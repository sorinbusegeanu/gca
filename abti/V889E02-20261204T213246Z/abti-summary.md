# ABTI Summary

- **Run:** `V8.8.9-E02` / `V889E02-20261204T213246Z`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.06491228304168445
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 25 / 48 registered checks supported by evidence
- **Checklist results:** 22 pass, 3 warning, 0 fail, 7 insufficient evidence, 16 not applicable
- **Model calls:** 0

## Warnings, failures and evidence gaps

- **WARNING E-01:** Lifecycle uncertainty — asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.619/299.619s=1.000 > 0.500 (uncertainty branch)
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 295.401/299.600s=0.986 > 0.250 (duration branch)
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **INSUFFICIENT_EVIDENCE E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE M-05:** Inference latency outliers — Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
- **INSUFFICIENT_EVIDENCE R-06:** Model inference and response parsing failures — No inference lifecycle evidence.
- **INSUFFICIENT_EVIDENCE R-07:** Request, proposal, macro and controller lifecycle reconciliation — Lifecycle evidence not available.

## Prioritized next activities

1. Address **E-01** (WARNING): asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.619/299.619s=1.000 > 0.500 (uncertainty branch)
2. Address **E-02** (WARNING): off_line: exhausted 295.401/299.600s=0.986 > 0.250 (duration branch)
3. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.

## Evidence gaps for future validation

- **R-06:** No inference lifecycle evidence.
- **R-07:** Lifecycle evidence not available.
- **F6-04:** Checked rejection and expiry records for specific reasons.
- **M-05:** Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
- **E-03:** Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **E-04:** First committed objective per episode, threshold 60.0 seconds.
- **E-06:** Applicable strategic guidance followed by attributable beneficial objective reward within the window.

Investigation statuses: {"complete": 1, "deferred": 15, "failed": 0, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `84.01s`; investigation duration this resume: `244.943s`; cumulative investigation duration: `244.943s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `571.025s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 80.934 | 1 |  |
| V889-01 | complete | complete | 53.834 | 1 |  |
| V81-06 | incomplete | incomplete | 58.429 | 1 |  |
| V883-01 | incomplete | incomplete | 51.746 | 1 |  |
| V883-02 | deferred | None | N/A | 0 |  |
| V886-01 | deferred | None | N/A | 0 |  |
| V886-03 | deferred | None | N/A | 0 |  |
| V887-01 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V889-03 | deferred | None | N/A | 0 |  |
| V889-04 | deferred | None | N/A | 0 |  |
| V883-04 | deferred | None | N/A | 0 |  |
| V886-02 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V889-05 | deferred | None | N/A | 0 |  |
| V81-02 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |
| V883-05 | deferred | None | N/A | 0 |  |

Codex reported 19 distinct issues and 4 actionable improvements.
