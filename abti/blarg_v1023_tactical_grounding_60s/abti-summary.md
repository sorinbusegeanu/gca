# ABTI Summary

- **Run:** `V10.2.3` / `blarg_v1023_tactical_grounding_60s`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 33 / 51 registered checks supported by evidence
- **Checklist results:** 25 pass, 7 warning, 1 fail, 13 insufficient evidence, 5 not applicable
- **Model calls:** 5

## Warnings, failures and evidence gaps

- **INSUFFICIENT_EVIDENCE R-13:** Action persistence and cancellation — No terminal action execution evidence was available.
- **FAIL R-05:** Action execution errors and timeouts — Action errors or decision timeouts occurred.
- **WARNING E-01:** Lifecycle uncertainty — blarglike: uncertain/unknown 58.200/59.400s=0.980 > 0.500 (uncertainty branch)
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure or response parsing failure occurred during gameplay.
- **WARNING S-02:** Input-grounded player identity evidence — No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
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

1. Address **S-02** (WARNING): No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
2. Address **R-05** (FAIL): Action errors or decision timeouts occurred.
3. Address **R-06** (WARNING): Inference failure or response parsing failure occurred during gameplay.
4. Address **T-05** (WARNING): Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
5. Address **E-01** (WARNING): blarglike: uncertain/unknown 58.200/59.400s=0.980 > 0.500 (uncertainty branch)
6. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
7. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.
8. Address **V82-01** (WARNING): Valid objective-linked indicator discoveries: 0/0.

## Evidence gaps for future validation

- **R-13:** No terminal action execution evidence was available.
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

Investigation statuses: {"complete": 0, "deferred": 3, "failed": 0, "incomplete": 0, "timed_out": 2, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 2}

Classification freshness: `current`; classification duration: `63.352s`; investigation duration this resume: `52.549s`; cumulative investigation duration: `52.549s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `29.939s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V889-02 | timed_out | timed_out | 26.286 | 1 | TimeoutError: investigation exceeded 26.2s wall-clock budget |
| V889-03 | timed_out | timed_out | 26.263 | 1 | TimeoutError: investigation exceeded 26.2s wall-clock budget |
| V889-05 | deferred | None | N/A | 0 |  |
| V1023-01 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |

Codex reported 5 distinct issues and 0 actionable improvements.
