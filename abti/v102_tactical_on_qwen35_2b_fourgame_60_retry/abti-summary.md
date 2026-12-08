# ABTI Summary

- **Run:** `V10.2` / `v102_tactical_on_qwen35_2b_fourgame_60_retry`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.06352762063783952
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 34 / 51 registered checks supported by evidence
- **Checklist results:** 25 pass, 6 warning, 3 fail, 12 insufficient evidence, 5 not applicable
- **Model calls:** 19

## Warnings, failures and evidence gaps

- **FAIL R-09:** Action starvation — Prolonged gaps with valid action proposals.
- **FAIL R-05:** Action execution errors and timeouts — Action errors or decision timeouts occurred.
- **FAIL T-04:** Tactical recommendation age and processing stages — Capture-to-arbitration p95 is 1.426464510965161 s; successful requests 215/261; stage samples 856.
- **WARNING E-01:** Lifecycle uncertainty — blarglike: uncertain/unknown 58.200/59.400s=0.980 > 0.500 (uncertainty branch)
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure or response parsing failure occurred during gameplay.
- **WARNING T-05:** Tactical decision influence and outcome evidence — Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **WARNING V82-01:** Indicator discovery and objective association — Valid objective-linked indicator discoveries: 0/0.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE F2-01:** Screenshot availability and integrity — Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE V82-02:** Indicator measurement integrity — Measurement records include confidence, original observation and source region.
- **INSUFFICIENT_EVIDENCE V82-03:** Indicator temporal consistency — Reward change IDs and source observation order are consistent.
- **INSUFFICIENT_EVIDENCE V82-04:** Objective reward semantics — Reward labels are recognized and components remain normalized to [-1, 1].
- **INSUFFICIENT_EVIDENCE V82-05:** Reward attribution — Attributed reward events reference a physical-dispatch trace record.
- **INSUFFICIENT_EVIDENCE V82-06:** Objective reward learning influence — CPU updates require attributed execution, candidate identity and applied learning evidence.
- **INSUFFICIENT_EVIDENCE V82-07:** Objective reward duplicate prevention — Each reward event is applied no more than once.
- **INSUFFICIENT_EVIDENCE V82-08:** Evaluator isolation — Reward pipeline payloads are checked for evaluator-only fields.
- **INSUFFICIENT_EVIDENCE V82-09:** Objective extraction runtime budget — Asynchronous processing latency p95 compared with 0.020s.
- **INSUFFICIENT_EVIDENCE V82-10:** Offline reward/progress alignment — Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Prioritized next activities

1. Address **R-05** (FAIL): Action errors or decision timeouts occurred.
2. Address **R-06** (WARNING): Inference failure or response parsing failure occurred during gameplay.
3. Address **T-04** (FAIL): Capture-to-arbitration p95 is 1.426464510965161 s; successful requests 215/261; stage samples 856.
4. Address **T-05** (WARNING): Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
5. Address **R-09** (FAIL): Prolonged gaps with valid action proposals.
6. Address **E-01** (WARNING): blarglike: uncertain/unknown 58.200/59.400s=0.980 > 0.500 (uncertainty branch)
7. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
8. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.
9. Address **V82-01** (WARNING): Valid objective-linked indicator discoveries: 0/0.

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
- **V82-08:** Reward pipeline payloads are checked for evaluator-only fields.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

Investigation statuses: {"complete": 0, "deferred": 11, "failed": 1, "incomplete": 4, "timed_out": 1, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 1, "incomplete": 4, "timed_out": 2}

Classification freshness: `current`; classification duration: `87.014s`; investigation duration this resume: `513.795s`; cumulative investigation duration: `533.901s`; new calls: `6`; recorded calls: `7`; reused results: `0`; remaining budget: `0.0s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 73.423 | 2 |  |
| V883-01 | incomplete | incomplete | 50.391 | 1 |  |
| V886-01 | incomplete | incomplete | 67.54 | 1 |  |
| V886-03 | failed | failed | 170.275 | 1 | ValueError: updated_classification.target_version 'V10.2' is absent from the authoritative roadmap |
| V887-03 | deferred | None | N/A | 0 |  |
| V887-04 | timed_out | timed_out | 68.738 | 1 | TimeoutError: investigation exceeded 67.9s wall-clock budget |
| V886-02 | deferred | None | N/A | 0 |  |
| V889-01 | deferred | None | N/A | 0 |  |
| V889-05 | deferred | None | N/A | 0 |  |
| V887-01 | incomplete | incomplete | 83.428 | 1 |  |
| V889-02 | deferred | None | N/A | 0 |  |
| V889-03 | deferred | None | N/A | 0 |  |
| V81-06 | deferred | None | N/A | 0 |  |
| V10-SCORE-01 | deferred | None | N/A | 0 |  |
| V8.7-TAC-01 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V889-04 | deferred | None | N/A | 0 |  |

Codex reported 17 distinct issues and 4 actionable improvements.
