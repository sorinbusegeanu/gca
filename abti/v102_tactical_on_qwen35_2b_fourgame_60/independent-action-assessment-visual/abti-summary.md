# ABTI Summary

- **Run:** `V10.2` / `v102_tactical_on_qwen35_2b_fourgame_60`
- **Configuration:** valid
- **Benchmark status:** missing
- **Aggregate normalized score:** N/A
- **Scoring coverage:** N/A
- **Effective checklist coverage:** 29 / 51 registered checks supported by evidence
- **Checklist results:** 19 pass, 6 warning, 4 fail, 17 insufficient evidence, 5 not applicable
- **Model calls:** 0

## Warnings, failures and evidence gaps

- **FAIL B-02:** Benchmark completion and game coverage — Completed/scored configured episodes: 0/4 across 1/1 repetitions.
- **FAIL B-03:** Score calculation correctness — Score normalization or aggregate does not match official calculation.
- **FAIL F1-01:** Primary objective initialization — Checked for a nonempty committed primary objective in each recorded episode.
- **FAIL T-06:** Required trace artifact availability — Required trace artifacts are missing; see exact paths in observed evidence.
- **WARNING E-01:** Lifecycle uncertainty — cavebots: uncertain/unknown 3.400/4.200s=0.810 > 0.500 (uncertainty branch)
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure or response parsing failure occurred during gameplay.
- **WARNING T-04:** Tactical recommendation age and processing stages — Capture-to-arbitration p95 is unavailable s; successful requests 0/2; stage samples 4.
- **WARNING V82-01:** Indicator discovery and objective association — Valid objective-linked indicator discoveries: 0/0.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **INSUFFICIENT_EVIDENCE F2-01:** Screenshot availability and integrity — Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE R-01:** Screenshot capture latency — No matching trace or benchmark latency samples.
- **INSUFFICIENT_EVIDENCE R-03:** Observation-to-action latency — No matching trace or benchmark latency samples.
- **INSUFFICIENT_EVIDENCE R-05:** Action execution errors and timeouts — No result data.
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

1. Address **B-02** (FAIL): Completed/scored configured episodes: 0/4 across 1/1 repetitions.
2. Address **B-03** (FAIL): Score normalization or aggregate does not match official calculation.
3. Address **T-06** (FAIL): Required trace artifacts are missing; see exact paths in observed evidence.
4. Address **R-06** (WARNING): Inference failure or response parsing failure occurred during gameplay.
5. Address **T-04** (WARNING): Capture-to-arbitration p95 is unavailable s; successful requests 0/2; stage samples 4.
6. Address **F1-01** (FAIL): Checked for a nonempty committed primary objective in each recorded episode.
7. Address **E-01** (WARNING): cavebots: uncertain/unknown 3.400/4.200s=0.810 > 0.500 (uncertainty branch)
8. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
9. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.
10. Address **V82-01** (WARNING): Valid objective-linked indicator discoveries: 0/0.

## Evidence gaps for future validation

- **R-01:** No matching trace or benchmark latency samples.
- **R-03:** No matching trace or benchmark latency samples.
- **R-05:** No result data.
- **T-05:** Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **F6-04:** Checked rejection and expiry records for specific reasons.
- **F2-01:** Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **E-03:** Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **E-04:** First committed objective per episode, threshold 60.0 seconds.
- **V82-02:** Measurement records include confidence, original observation and source region.
- **V82-03:** Reward change IDs and source observation order are consistent.
- **V82-04:** Reward labels are recognized and components remain normalized to [-1, 1].
- **V82-05:** Attributed reward events reference a physical-dispatch trace record.
- **V82-06:** CPU updates require attributed execution, candidate identity and applied learning evidence.
- **V82-07:** Each reward event is applied no more than once.
- **V82-08:** Reward pipeline payloads are checked for evaluator-only fields.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

Investigation statuses: {"complete": 0, "deferred": 16, "failed": 0, "incomplete": 0, "timed_out": 1, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 2}

Classification freshness: `current`; classification duration: `81.496s`; investigation duration this resume: `120.134s`; cumulative investigation duration: `210.207s`; new calls: `1`; recorded calls: `2`; reused results: `0`; remaining budget: `59.844s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | timed_out | timed_out | 120.134 | 2 | TimeoutError: investigation exceeded 120.0s wall-clock budget |
| V889-02 | deferred | None | N/A | 0 |  |
| V883-01 | deferred | None | N/A | 0 |  |
| V883-03 | deferred | None | N/A | 0 |  |
| V887-01 | deferred | None | N/A | 0 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V889-04 | deferred | None | N/A | 0 |  |
| V889-05 | deferred | None | N/A | 0 |  |
| V81-06 | deferred | None | N/A | 0 |  |
| V883-02 | deferred | None | N/A | 0 |  |
| V886-01 | deferred | None | N/A | 0 |  |
| V886-02 | deferred | None | N/A | 0 |  |
| V886-03 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V883-04 | deferred | None | N/A | 0 |  |
| V81-02 | deferred | None | N/A | 0 |  |

Codex reported 17 distinct issues and 0 actionable improvements.
