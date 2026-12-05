# ABTI Summary

- **Run:** `V8.8.9-E02` / `V889R02-20261205T010643Z`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.07633271535780338
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 25 / 48 registered checks supported by evidence
- **Checklist results:** 22 pass, 3 warning, 0 fail, 7 insufficient evidence, 16 not applicable
- **Model calls:** 0

## Warnings, failures and evidence gaps

- **WARNING E-01:** Lifecycle uncertainty — asteroid_capitalist: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.199/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch)
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 295.400/299.600s=0.986 > 0.250 (duration branch)
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **INSUFFICIENT_EVIDENCE E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE M-05:** Inference latency outliers — Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
- **INSUFFICIENT_EVIDENCE R-06:** Model inference and response parsing failures — No inference lifecycle evidence.
- **INSUFFICIENT_EVIDENCE R-07:** Request, proposal, macro and controller lifecycle reconciliation — Lifecycle evidence not available.

## Prioritized next activities

1. Address **E-01** (WARNING): asteroid_capitalist: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.199/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch)
2. Address **E-02** (WARNING): off_line: exhausted 295.400/299.600s=0.986 > 0.250 (duration branch)
3. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.

## Evidence gaps for future validation

- **R-06:** No inference lifecycle evidence.
- **R-07:** Lifecycle evidence not available.
- **F6-04:** Checked rejection and expiry records for specific reasons.
- **M-05:** Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
- **E-03:** Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **E-04:** First committed objective per episode, threshold 60.0 seconds.
- **E-06:** Applicable strategic guidance followed by attributable beneficial objective reward within the window.

Investigation statuses: {"complete": 3, "deferred": 2, "failed": 0, "incomplete": 1, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 3, "failed": 0, "incomplete": 1, "timed_out": 0}

Classification freshness: `current`; classification duration: `41.411s`; investigation duration this resume: `299.477s`; cumulative investigation duration: `299.477s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `559.102s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V889-02 | complete | complete | 49.501 | 1 |  |
| V889-01 | complete | complete | 124.812 | 1 |  |
| V889-03 | incomplete | incomplete | 81.163 | 1 |  |
| V887-04 | complete | complete | 44.001 | 1 |  |
| V81-03 | deferred | None | N/A | 0 |  |
| V889-05 | deferred | None | N/A | 0 |  |

Codex reported 6 distinct issues and 4 actionable improvements.
