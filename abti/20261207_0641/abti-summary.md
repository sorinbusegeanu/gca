# ABTI Summary

- **Run:** `V10.2` / `20261207_0641`
- **Configuration:** invalid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.08194622279129321
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 29 / 51 registered checks supported by evidence
- **Checklist results:** 23 pass, 5 warning, 1 fail, 17 insufficient evidence, 5 not applicable
- **Model calls:** 6

## Warnings, failures and evidence gaps

- **FAIL B-01:** Benchmark configuration correctness — Benchmark configuration does not match the declared profile or its duration is invalid.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
- **WARNING S-02:** Input-grounded player identity evidence — No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
- **WARNING V82-01:** Indicator discovery and objective association — Valid objective-linked indicator discoveries: 0/0.
- **INSUFFICIENT_EVIDENCE E-01:** Lifecycle uncertainty — No lifecycle uncertainty branch exceeded configured threshold (0.500).
- **INSUFFICIENT_EVIDENCE E-02:** Recovery exhaustion — No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE F2-01:** Screenshot availability and integrity — Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE R-06:** Model inference and response parsing failures — No inference lifecycle evidence.
- **INSUFFICIENT_EVIDENCE R-11:** Lifecycle telemetry completeness — Lifecycle state coverage across recorded decisions.
- **INSUFFICIENT_EVIDENCE T-05:** Tactical decision influence and outcome evidence — Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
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

1. Address **B-01** (FAIL): Benchmark configuration does not match the declared profile or its duration is invalid.
2. Address **S-02** (WARNING): No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
3. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
4. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
5. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.
6. Address **V82-01** (WARNING): Valid objective-linked indicator discoveries: 0/0.

## Evidence gaps for future validation

- **R-06:** No inference lifecycle evidence.
- **T-05:** Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **R-11:** Lifecycle state coverage across recorded decisions.
- **F6-04:** Checked rejection and expiry records for specific reasons.
- **F2-01:** Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **E-01:** No lifecycle uncertainty branch exceeded configured threshold (0.500).
- **E-02:** No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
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

Investigation statuses: {"complete": 0, "deferred": 6, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `59.386s`; investigation duration this resume: `221.37s`; cumulative investigation duration: `221.37s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `619.231s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V10-02 | incomplete | incomplete | 71.707 | 1 |  |
| V81-05 | incomplete | incomplete | 56.454 | 1 |  |
| V887-01 | incomplete | incomplete | 46.771 | 1 |  |
| V887-04 | incomplete | incomplete | 46.438 | 1 |  |
| V889-03 | deferred | None | N/A | 0 |  |
| V889-05 | deferred | None | N/A | 0 |  |
| V10-03 | deferred | None | N/A | 0 |  |
| V10-04 | deferred | None | N/A | 0 |  |
| V10-05 | deferred | None | N/A | 0 |  |
| V889-04 | deferred | None | N/A | 0 |  |

Codex reported 10 distinct issues and 4 actionable improvements.
