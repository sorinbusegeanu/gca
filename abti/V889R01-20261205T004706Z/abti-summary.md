# ABTI Summary

- **Run:** `V8.8.9-E01` / `V889R01-20261205T004706Z`
- **Configuration:** valid
- **Benchmark status:** partial
- **Aggregate normalized score:** 0.029666159837814766
- **Scoring coverage:** {'scored': 3, 'total': 4}
- **Effective checklist coverage:** 24 / 48 registered checks supported by evidence
- **Checklist results:** 18 pass, 4 warning, 2 fail, 8 insufficient evidence, 16 not applicable
- **Model calls:** 0

## Warnings, failures and evidence gaps

- **FAIL B-02:** Benchmark completion and game coverage — Completed/scored configured episodes: 3/4 across 1/1 repetitions.
- **FAIL R-05:** Action execution errors and timeouts — Action errors or decision timeouts occurred.
- **WARNING E-01:** Lifecycle uncertainty — asteroid_capitalist: uncertain/unknown 299.640/299.640s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.397/299.583s=0.996 > 0.500 (uncertainty branch)
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 294.791/299.581s=0.984 > 0.250 (duration branch)
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING R-11:** Lifecycle telemetry completeness — Lifecycle state coverage across recorded decisions.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **INSUFFICIENT_EVIDENCE E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE M-05:** Inference latency outliers — Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
- **INSUFFICIENT_EVIDENCE R-06:** Model inference and response parsing failures — No inference lifecycle evidence.
- **INSUFFICIENT_EVIDENCE R-07:** Request, proposal, macro and controller lifecycle reconciliation — Lifecycle evidence not available.
- **INSUFFICIENT_EVIDENCE R-12:** Action accounting — Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.

## Prioritized next activities

1. Address **B-02** (FAIL): Completed/scored configured episodes: 3/4 across 1/1 repetitions.
2. Address **R-05** (FAIL): Action errors or decision timeouts occurred.
3. Address **R-11** (WARNING): Lifecycle state coverage across recorded decisions.
4. Address **E-01** (WARNING): asteroid_capitalist: uncertain/unknown 299.640/299.640s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.397/299.583s=0.996 > 0.500 (uncertainty branch)
5. Address **E-02** (WARNING): off_line: exhausted 294.791/299.581s=0.984 > 0.250 (duration branch)
6. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.

## Evidence gaps for future validation

- **R-06:** No inference lifecycle evidence.
- **R-07:** Lifecycle evidence not available.
- **R-12:** Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
- **F6-04:** Checked rejection and expiry records for specific reasons.
- **M-05:** Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
- **E-03:** Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **E-04:** First committed objective per episode, threshold 60.0 seconds.
- **E-06:** Applicable strategic guidance followed by attributable beneficial objective reward within the window.

Investigation statuses: {"complete": 2, "deferred": 7, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `48.147s`; investigation duration this resume: `212.349s`; cumulative investigation duration: `212.349s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `639.489s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V889-02 | incomplete | incomplete | 76.616 | 1 |  |
| V889-01 | complete | complete | 54.317 | 1 |  |
| V889-04 | complete | complete | 47.776 | 1 |  |
| V886-01 | incomplete | incomplete | 33.64 | 1 |  |
| V886-02 | deferred | None | N/A | 0 |  |
| V886-03 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V889-03 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |

Codex reported 11 distinct issues and 4 actionable improvements.
