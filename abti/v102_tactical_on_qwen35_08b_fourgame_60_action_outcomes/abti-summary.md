# ABTI Summary

- **Run:** `V10.2` / `v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.05290406263337601
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 36 / 51 registered checks supported by evidence
- **Checklist results:** 29 pass, 6 warning, 1 fail, 10 insufficient evidence, 5 not applicable
- **Model calls:** 18

## Warnings, failures and evidence gaps

- **FAIL R-09:** Action starvation — Prolonged gaps with valid action proposals.
- **WARNING E-01:** Lifecycle uncertainty — blarglike: uncertain/unknown 58.200/59.400s=0.980 > 0.500 (uncertainty branch)
- **WARNING E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure or response parsing failure occurred during gameplay.
- **WARNING T-05:** Tactical decision influence and outcome evidence — Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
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

1. Address **R-06** (WARNING): Inference failure or response parsing failure occurred during gameplay.
2. Address **T-05** (WARNING): Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
3. Address **R-09** (FAIL): Prolonged gaps with valid action proposals.
4. Address **E-01** (WARNING): blarglike: uncertain/unknown 58.200/59.400s=0.980 > 0.500 (uncertainty branch)
5. Address **E-03** (WARNING): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
6. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
7. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

## Evidence gaps for future validation

- **F6-04:** Checked rejection and expiry records for specific reasons.
- **F2-01:** Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **V82-02:** Measurement records include confidence, original observation and source region.
- **V82-03:** Reward change IDs and source observation order are consistent.
- **V82-04:** Reward labels are recognized and components remain normalized to [-1, 1].
- **V82-05:** Attributed reward events reference a physical-dispatch trace record.
- **V82-06:** CPU updates require attributed execution, candidate identity and applied learning evidence.
- **V82-07:** Each reward event is applied no more than once.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

Investigation statuses: {"complete": 1, "deferred": 4, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 6, "incomplete": 6, "timed_out": 0}

Classification freshness: `current`; classification duration: `59.698s`; investigation duration this resume: `358.281s`; cumulative investigation duration: `810.088s`; new calls: `4`; recorded calls: `13`; reused results: `1`; remaining budget: `720.654s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V889-01 | incomplete | incomplete | 54.827 | 3 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| R-09 | complete | complete | 138.986 | 2 |  |
| V887-01 | incomplete | incomplete | 175.376 | 3 |  |
| V889-02 | incomplete | incomplete | 64.504 | 3 |  |
| V889-05 | incomplete | incomplete | 63.573 | 2 |  |
| V889-04 | deferred | None | N/A | 0 |  |

Codex reported 9 distinct issues and 5 actionable improvements.
