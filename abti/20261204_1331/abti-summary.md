# ABTI Summary

- **Run:** `V8.8.8-C` / `20261204_1331`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.03433905807559739
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 35 / 47 registered checks supported by evidence
- **Checklist results:** 25 pass, 7 warning, 3 fail, 11 insufficient evidence, 1 not applicable
- **Model calls:** 106

## Warnings, failures and evidence gaps

- **INSUFFICIENT_EVIDENCE R-09:** Action starvation — No qualifying gaps in available decision evidence.
- **INSUFFICIENT_EVIDENCE R-10:** Lifecycle ownership — No qualifying gaps in available decision evidence.
- **FAIL R-05:** Action execution errors and timeouts — Action errors or decision timeouts occurred.
- **FAIL T-04:** Tactical recommendation age and processing stages — Capture-to-arbitration p95 is 0.706349 s; successful requests 1009/2031; stage samples 6068.
- **FAIL V82-01:** Indicator discovery and objective association — Valid objective-linked indicator discoveries: 14/16.
- **WARNING E-01:** Lifecycle uncertainty — asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch)
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 295.401/299.601s=0.986 > 0.250 (duration branch)
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-06:** Model inference and response parsing failures — 6 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
- **WARNING T-05:** Tactical decision influence and outcome evidence — Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE V82-02:** Indicator measurement integrity — Measurement records include confidence, original observation and source region.
- **INSUFFICIENT_EVIDENCE V82-03:** Indicator temporal consistency — Reward change IDs and source observation order are consistent.
- **INSUFFICIENT_EVIDENCE V82-04:** Objective reward semantics — Reward labels are recognized and components remain normalized to [-1, 1].
- **INSUFFICIENT_EVIDENCE V82-05:** Reward attribution — Attributed reward events reference a physical-dispatch trace record.
- **INSUFFICIENT_EVIDENCE V82-06:** Objective reward learning influence — CPU updates require attributed execution, candidate identity and applied learning evidence.
- **INSUFFICIENT_EVIDENCE V82-07:** Objective reward duplicate prevention — Each reward event is applied no more than once.
- **INSUFFICIENT_EVIDENCE V82-09:** Objective extraction runtime budget — Asynchronous processing latency p95 compared with 0.020s.
- **INSUFFICIENT_EVIDENCE V82-10:** Offline reward/progress alignment — Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Prioritized next activities

1. Address **R-05** (FAIL): Action errors or decision timeouts occurred.
2. Address **R-06** (WARNING): 6 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
3. Address **T-04** (FAIL): Capture-to-arbitration p95 is 0.706349 s; successful requests 1009/2031; stage samples 6068.
4. Address **T-05** (WARNING): Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
5. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
6. Address **E-01** (WARNING): asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch)
7. Address **E-02** (WARNING): off_line: exhausted 295.401/299.601s=0.986 > 0.250 (duration branch)
8. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
9. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.
10. Address **V82-01** (FAIL): Valid objective-linked indicator discoveries: 14/16.

## Evidence gaps for future validation

- **R-09:** No qualifying gaps in available decision evidence.
- **R-10:** No qualifying gaps in available decision evidence.
- **E-03:** Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **V82-02:** Measurement records include confidence, original observation and source region.
- **V82-03:** Reward change IDs and source observation order are consistent.
- **V82-04:** Reward labels are recognized and components remain normalized to [-1, 1].
- **V82-05:** Attributed reward events reference a physical-dispatch trace record.
- **V82-06:** CPU updates require attributed execution, candidate identity and applied learning evidence.
- **V82-07:** Each reward event is applied no more than once.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

Investigation statuses: {"complete": 0, "deferred": 11, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `93.759s`; investigation duration this resume: `312.646s`; cumulative investigation duration: `312.646s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `493.578s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| TACTIC-01 | incomplete | incomplete | 51.121 | 1 |  |
| V81-05 | incomplete | incomplete | 65.546 | 1 |  |
| V883-01 | incomplete | incomplete | 96.454 | 1 |  |
| V883-04 | incomplete | incomplete | 99.525 | 1 |  |
| V886-03 | deferred | None | N/A | 0 |  |
| V887-01 | deferred | None | N/A | 0 |  |
| V81-06 | deferred | None | N/A | 0 |  |
| V886-02 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| TACTIC-02 | deferred | None | N/A | 0 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| TACTIC-03 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |
| V81-02 | deferred | None | N/A | 0 |  |

Codex reported 15 distinct issues and 4 actionable improvements.
