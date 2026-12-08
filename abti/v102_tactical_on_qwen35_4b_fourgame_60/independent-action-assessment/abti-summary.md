# ABTI Summary

- **Run:** `V10.2` / `v102_tactical_on_qwen35_4b_fourgame_60`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.056507040718932144
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 39 / 51 registered checks supported by evidence
- **Checklist results:** 31 pass, 6 warning, 2 fail, 7 insufficient evidence, 5 not applicable
- **Model calls:** 19

## Warnings, failures and evidence gaps

- **FAIL R-09:** Action starvation — Prolonged gaps with valid action proposals.
- **FAIL T-04:** Tactical recommendation age and processing stages — Capture-to-arbitration p95 is 1.9235349870286882 s; successful requests 176/178; stage samples 567.
- **WARNING E-01:** Lifecycle uncertainty — blarglike: uncertain/unknown 58.200/59.400s=0.980 > 0.500 (uncertainty branch)
- **WARNING E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure or response parsing failure occurred during gameplay.
- **WARNING T-05:** Tactical decision influence and outcome evidence — Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **INSUFFICIENT_EVIDENCE F2-01:** Screenshot availability and integrity — Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE V82-05:** Reward attribution — Attributed reward events reference a physical-dispatch trace record.
- **INSUFFICIENT_EVIDENCE V82-06:** Objective reward learning influence — CPU updates require attributed execution, candidate identity and applied learning evidence.
- **INSUFFICIENT_EVIDENCE V82-07:** Objective reward duplicate prevention — Each reward event is applied no more than once.
- **INSUFFICIENT_EVIDENCE V82-09:** Objective extraction runtime budget — Asynchronous processing latency p95 compared with 0.020s.
- **INSUFFICIENT_EVIDENCE V82-10:** Offline reward/progress alignment — Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Prioritized next activities

1. Address **R-06** (WARNING): Inference failure or response parsing failure occurred during gameplay.
2. Address **T-04** (FAIL): Capture-to-arbitration p95 is 1.9235349870286882 s; successful requests 176/178; stage samples 567.
3. Address **T-05** (WARNING): Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
4. Address **R-09** (FAIL): Prolonged gaps with valid action proposals.
5. Address **E-01** (WARNING): blarglike: uncertain/unknown 58.200/59.400s=0.980 > 0.500 (uncertainty branch)
6. Address **E-03** (WARNING): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
7. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
8. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

## Evidence gaps for future validation

- **F6-04:** Checked rejection and expiry records for specific reasons.
- **F2-01:** Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **V82-05:** Attributed reward events reference a physical-dispatch trace record.
- **V82-06:** CPU updates require attributed execution, candidate identity and applied learning evidence.
- **V82-07:** Each reward event is applied no more than once.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

Investigation statuses: {"complete": 0, "deferred": 10, "failed": 0, "incomplete": 0, "timed_out": 2, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 2}

Classification freshness: `current`; classification duration: `56.925s`; investigation duration this resume: `123.456s`; cumulative investigation duration: `123.456s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `0.0s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V10-02 | timed_out | timed_out | 90.795 | 1 | TimeoutError: investigation exceeded 90.0s wall-clock budget |
| V81-02 | timed_out | timed_out | 32.661 | 1 | TimeoutError: investigation exceeded 32.3s wall-clock budget |
| V81-05 | deferred | None | N/A | 0 |  |
| V887-01 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V10-01 | deferred | None | N/A | 0 |  |
| V887-06 | deferred | None | N/A | 0 |  |
| V889-01 | deferred | None | N/A | 0 |  |
| V887-05 | deferred | None | N/A | 0 |  |
| V889-06 | deferred | None | N/A | 0 |  |
| V889-04 | deferred | None | N/A | 0 |  |

Codex reported 12 distinct issues and 0 actionable improvements.
