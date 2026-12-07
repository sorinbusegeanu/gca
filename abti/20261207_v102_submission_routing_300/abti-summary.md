# ABTI Summary

- **Run:** `V10.2` / `20261207_v102_submission_routing_300`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.7510210156138853
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 19 / 51 registered checks supported by evidence
- **Checklist results:** 15 pass, 2 warning, 2 fail, 27 insufficient evidence, 5 not applicable
- **Model calls:** 0

## Warnings, failures and evidence gaps

- **FAIL R-09:** Action starvation — Prolonged gaps with valid action proposals.
- **INSUFFICIENT_EVIDENCE R-13:** Action persistence and cancellation — No terminal action execution evidence was available.
- **FAIL F1-01:** Primary objective initialization — Checked for a nonempty committed primary objective in each recorded episode.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING V82-01:** Indicator discovery and objective association — Valid objective-linked indicator discoveries: 0/0.
- **INSUFFICIENT_EVIDENCE E-01:** Lifecycle uncertainty — No lifecycle uncertainty branch exceeded configured threshold (0.500).
- **INSUFFICIENT_EVIDENCE E-02:** Recovery exhaustion — No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **INSUFFICIENT_EVIDENCE E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **INSUFFICIENT_EVIDENCE F2-01:** Screenshot availability and integrity — Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE F9-05:** Contextual learning retention and trial interruption — Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
- **INSUFFICIENT_EVIDENCE M-05:** Inference latency outliers — Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
- **INSUFFICIENT_EVIDENCE R-06:** Model inference and response parsing failures — No inference lifecycle evidence.
- **INSUFFICIENT_EVIDENCE R-07:** Request, proposal, macro and controller lifecycle reconciliation — Lifecycle evidence not available.
- **INSUFFICIENT_EVIDENCE R-08:** Input ownership and cleanup — Input ownership evidence unavailable.
- **INSUFFICIENT_EVIDENCE R-11:** Lifecycle telemetry completeness — Lifecycle state coverage across recorded decisions.
- **INSUFFICIENT_EVIDENCE S-01:** Spatial model latency and provenance — No spatial.world_state trace events were recorded.
- **INSUFFICIENT_EVIDENCE S-02:** Input-grounded player identity evidence — No input-grounded spatial identity events were recorded.
- **INSUFFICIENT_EVIDENCE T-04:** Tactical recommendation age and processing stages — Capture-to-arbitration p95 is unavailable s; successful requests 0/0; stage samples 0.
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

1. Address **R-09** (FAIL): Prolonged gaps with valid action proposals.
2. Address **F1-01** (FAIL): Checked for a nonempty committed primary objective in each recorded episode.
3. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
4. Address **V82-01** (WARNING): Valid objective-linked indicator discoveries: 0/0.

## Evidence gaps for future validation

- **S-01:** No spatial.world_state trace events were recorded.
- **S-02:** No input-grounded spatial identity events were recorded.
- **R-06:** No inference lifecycle evidence.
- **T-04:** Capture-to-arbitration p95 is unavailable s; successful requests 0/0; stage samples 0.
- **T-05:** Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **R-07:** Lifecycle evidence not available.
- **R-08:** Input ownership evidence unavailable.
- **R-11:** Lifecycle state coverage across recorded decisions.
- **R-13:** No terminal action execution evidence was available.
- **F6-04:** Checked rejection and expiry records for specific reasons.
- **M-05:** Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
- **F2-01:** Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **E-01:** No lifecycle uncertainty branch exceeded configured threshold (0.500).
- **E-02:** No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
- **E-03:** Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **E-04:** First committed objective per episode, threshold 60.0 seconds.
- **E-06:** Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **V82-02:** Measurement records include confidence, original observation and source region.
- **V82-03:** Reward change IDs and source observation order are consistent.
- **V82-04:** Reward labels are recognized and components remain normalized to [-1, 1].
- **V82-05:** Attributed reward events reference a physical-dispatch trace record.
- **V82-06:** CPU updates require attributed execution, candidate identity and applied learning evidence.
- **V82-07:** Each reward event is applied no more than once.
- **V82-08:** Reward pipeline payloads are checked for evaluator-only fields.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
- **F9-05:** Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.

Investigation statuses: {"complete": 0, "deferred": 18, "failed": 1, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 1, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `124.546s`; investigation duration this resume: `236.105s`; cumulative investigation duration: `236.105s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `539.325s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 46.702 | 1 |  |
| V889-01 | incomplete | incomplete | 59.236 | 1 |  |
| V889-02 | failed | failed | 57.787 | 1 | ValueError: updated_classification.target_version 'V10.2' is absent from the authoritative roadmap |
| V10-01 | incomplete | incomplete | 72.38 | 1 |  |
| V883-01 | deferred | None | N/A | 0 |  |
| V886-01 | deferred | None | N/A | 0 |  |
| V886-03 | deferred | None | N/A | 0 |  |
| V887-01 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V889-03 | deferred | None | N/A | 0 |  |
| V889-04 | deferred | None | N/A | 0 |  |
| V81-06 | deferred | None | N/A | 0 |  |
| V883-02 | deferred | None | N/A | 0 |  |
| V886-02 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V889-05 | deferred | None | N/A | 0 |  |
| V81-01 | deferred | None | N/A | 0 |  |
| V883-04 | deferred | None | N/A | 0 |  |
| V81-02 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |
| V883-05 | deferred | None | N/A | 0 |  |

Codex reported 22 distinct issues and 3 actionable improvements.
