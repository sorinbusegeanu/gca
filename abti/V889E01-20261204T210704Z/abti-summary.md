# ABTI Summary

- **Run:** `V8.8.9-E01` / `V889E01-20261204T210704Z`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.03703907472613459
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 25 / 48 registered checks supported by evidence
- **Checklist results:** 21 pass, 3 warning, 1 fail, 7 insufficient evidence, 16 not applicable
- **Model calls:** 0

## Warnings, failures and evidence gaps

- **FAIL R-09:** Action starvation — Prolonged gaps with valid action proposals.
- **WARNING E-01:** Lifecycle uncertainty — asteroid_capitalist: uncertain/unknown 299.645/299.645s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.215/299.609s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.611/299.611s=1.000 > 0.500 (uncertainty branch)
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 294.791/299.582s=0.984 > 0.250 (duration branch)
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **INSUFFICIENT_EVIDENCE E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE M-05:** Inference latency outliers — Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
- **INSUFFICIENT_EVIDENCE R-06:** Model inference and response parsing failures — No inference lifecycle evidence.
- **INSUFFICIENT_EVIDENCE R-07:** Request, proposal, macro and controller lifecycle reconciliation — Lifecycle evidence not available.

## Prioritized next activities

1. Address **R-09** (FAIL): Prolonged gaps with valid action proposals.
2. Address **E-01** (WARNING): asteroid_capitalist: uncertain/unknown 299.645/299.645s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.215/299.609s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.611/299.611s=1.000 > 0.500 (uncertainty branch)
3. Address **E-02** (WARNING): off_line: exhausted 294.791/299.582s=0.984 > 0.250 (duration branch)
4. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.

## Evidence gaps for future validation

- **R-06:** No inference lifecycle evidence.
- **R-07:** Lifecycle evidence not available.
- **F6-04:** Checked rejection and expiry records for specific reasons.
- **M-05:** Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
- **E-03:** Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **E-04:** First committed objective per episode, threshold 60.0 seconds.
- **E-06:** Applicable strategic guidance followed by attributable beneficial objective reward within the window.

Investigation statuses: {"complete": 1, "deferred": 7, "failed": 0, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `59.868s`; investigation duration this resume: `264.238s`; cumulative investigation duration: `264.238s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `575.88s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 66.536 | 1 |  |
| V889-01 | incomplete | incomplete | 37.761 | 1 |  |
| V883-01 | incomplete | incomplete | 56.228 | 1 |  |
| V887-04 | complete | complete | 103.713 | 1 |  |
| V889-03 | deferred | None | N/A | 0 |  |
| V889-04 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V889-05 | deferred | None | N/A | 0 |  |
| V81-02 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |

Codex reported 11 distinct issues and 4 actionable improvements.
