# ABTI Summary

- **Run:** `V10.2` / `20261207_0907`
- **Configuration:** invalid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.058898847631242
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 35 / 51 registered checks supported by evidence
- **Checklist results:** 30 pass, 4 warning, 1 fail, 11 insufficient evidence, 5 not applicable
- **Model calls:** 5

## Warnings, failures and evidence gaps

- **FAIL B-01:** Benchmark configuration correctness — Benchmark configuration does not match the declared profile or its duration is invalid.
- **WARNING E-01:** Lifecycle uncertainty — off_line: uncertain/unknown 49.200/59.400s=0.828 > 0.500 (uncertainty branch)
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING T-05:** Tactical decision influence and outcome evidence — Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE F2-01:** Screenshot availability and integrity — Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE V82-02:** Indicator measurement integrity — Measurement records include confidence, original observation and source region.
- **INSUFFICIENT_EVIDENCE V82-03:** Indicator temporal consistency — Reward change IDs and source observation order are consistent.
- **INSUFFICIENT_EVIDENCE V82-04:** Objective reward semantics — Reward labels are recognized and components remain normalized to [-1, 1].
- **INSUFFICIENT_EVIDENCE V82-05:** Reward attribution — Attributed reward events reference a physical-dispatch trace record.
- **INSUFFICIENT_EVIDENCE V82-06:** Objective reward learning influence — CPU updates require attributed execution, candidate identity and applied learning evidence.
- **INSUFFICIENT_EVIDENCE V82-07:** Objective reward duplicate prevention — Each reward event is applied no more than once.
- **INSUFFICIENT_EVIDENCE V82-09:** Objective extraction runtime budget — Asynchronous processing latency p95 compared with 0.020s.
- **INSUFFICIENT_EVIDENCE V82-10:** Offline reward/progress alignment — Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Prioritized next activities

1. Address **B-01** (FAIL): Benchmark configuration does not match the declared profile or its duration is invalid.
2. Address **T-05** (WARNING): Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
3. Address **E-01** (WARNING): off_line: uncertain/unknown 49.200/59.400s=0.828 > 0.500 (uncertainty branch)
4. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
5. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

## Evidence gaps for future validation

- **F6-04:** Checked rejection and expiry records for specific reasons.
- **F2-01:** Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **E-03:** Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **V82-02:** Measurement records include confidence, original observation and source region.
- **V82-03:** Reward change IDs and source observation order are consistent.
- **V82-04:** Reward labels are recognized and components remain normalized to [-1, 1].
- **V82-05:** Attributed reward events reference a physical-dispatch trace record.
- **V82-06:** CPU updates require attributed execution, candidate identity and applied learning evidence.
- **V82-07:** Each reward event is applied no more than once.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

Investigation statuses: {"complete": 3, "deferred": 12, "failed": 0, "incomplete": 1, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 3, "failed": 0, "incomplete": 1, "timed_out": 0}

Classification freshness: `current`; classification duration: `74.23s`; investigation duration this resume: `383.49s`; cumulative investigation duration: `383.49s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `442.26s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 75.897 | 1 |  |
| V889-01 | complete | complete | 87.11 | 1 |  |
| V883-01 | complete | complete | 136.944 | 1 |  |
| V883-02 | complete | complete | 83.539 | 1 |  |
| V886-01 | deferred | None | N/A | 0 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V889-04 | deferred | None | N/A | 0 |  |
| V81-06 | deferred | None | N/A | 0 |  |
| V883-04 | deferred | None | N/A | 0 |  |
| V886-02 | deferred | None | N/A | 0 |  |
| V886-03 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V81-02 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |
| V883-05 | deferred | None | N/A | 0 |  |

Codex reported 16 distinct issues and 4 actionable improvements.
