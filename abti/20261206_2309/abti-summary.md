# ABTI Summary

- **Run:** `V10.2` / `20261206_2309`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.09316981434058899
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 34 / 51 registered checks supported by evidence
- **Checklist results:** 28 pass, 5 warning, 1 fail, 12 insufficient evidence, 5 not applicable
- **Model calls:** 121

## Warnings, failures and evidence gaps

- **FAIL T-06:** Required trace artifact availability — Required trace artifacts are missing; see exact paths in observed evidence.
- **WARNING E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
- **WARNING T-04:** Tactical recommendation age and processing stages — Capture-to-arbitration p95 is 0.8607927389675751 s; successful requests 2711/2712; stage samples 10802.
- **INSUFFICIENT_EVIDENCE E-01:** Lifecycle uncertainty — No lifecycle uncertainty branch exceeded configured threshold (0.500).
- **INSUFFICIENT_EVIDENCE E-02:** Recovery exhaustion — No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
- **INSUFFICIENT_EVIDENCE F2-01:** Screenshot availability and integrity — Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE R-06:** Model inference and response parsing failures — No inference lifecycle evidence.
- **INSUFFICIENT_EVIDENCE R-11:** Lifecycle telemetry completeness — Lifecycle state coverage across recorded decisions.
- **INSUFFICIENT_EVIDENCE T-05:** Tactical decision influence and outcome evidence — Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **INSUFFICIENT_EVIDENCE V82-05:** Reward attribution — Attributed reward events reference a physical-dispatch trace record.
- **INSUFFICIENT_EVIDENCE V82-06:** Objective reward learning influence — CPU updates require attributed execution, candidate identity and applied learning evidence.
- **INSUFFICIENT_EVIDENCE V82-07:** Objective reward duplicate prevention — Each reward event is applied no more than once.
- **INSUFFICIENT_EVIDENCE V82-09:** Objective extraction runtime budget — Asynchronous processing latency p95 compared with 0.020s.
- **INSUFFICIENT_EVIDENCE V82-10:** Offline reward/progress alignment — Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Prioritized next activities

1. Address **T-06** (FAIL): Required trace artifacts are missing; see exact paths in observed evidence.
2. Address **T-04** (WARNING): Capture-to-arbitration p95 is 0.8607927389675751 s; successful requests 2711/2712; stage samples 10802.
3. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
4. Address **E-03** (WARNING): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
5. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
6. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

## Evidence gaps for future validation

- **R-06:** No inference lifecycle evidence.
- **T-05:** Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **R-11:** Lifecycle state coverage across recorded decisions.
- **F6-04:** Checked rejection and expiry records for specific reasons.
- **F2-01:** Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **E-01:** No lifecycle uncertainty branch exceeded configured threshold (0.500).
- **E-02:** No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
- **V82-05:** Attributed reward events reference a physical-dispatch trace record.
- **V82-06:** CPU updates require attributed execution, candidate identity and applied learning evidence.
- **V82-07:** Each reward event is applied no more than once.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
