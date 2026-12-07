# ABTI Summary

- **Run:** `V10.2` / `20261207_0935`
- **Configuration:** invalid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.06017925736235595
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 34 / 51 registered checks supported by evidence
- **Checklist results:** 27 pass, 5 warning, 2 fail, 12 insufficient evidence, 5 not applicable
- **Model calls:** 5

## Warnings, failures and evidence gaps

- **FAIL B-01:** Benchmark configuration correctness — Benchmark configuration does not match the declared profile or its duration is invalid.
- **FAIL T-03:** Trace persistence errors and dropped events — Trace persistence reported dropped events or write errors.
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

1. Address **B-01** (FAIL): Benchmark configuration does not match the declared profile or its duration is invalid.
2. Address **T-03** (FAIL): Trace persistence reported dropped events or write errors.
3. Address **R-06** (WARNING): Inference failure or response parsing failure occurred during gameplay.
4. Address **T-05** (WARNING): Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
5. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
6. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.
7. Address **V82-01** (WARNING): Valid objective-linked indicator discoveries: 0/0.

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

Investigation statuses: {"complete": 0, "deferred": 16, "failed": 4, "incomplete": 0, "timed_out": 0, "unnecessary": 1}
Investigation attempt outcomes: {"complete": 0, "failed": 4, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `88.769s`; investigation duration this resume: `2.188s`; cumulative investigation duration: `2.188s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `809.016s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V889-01 | failed | failed | 0.543 | 1 | RuntimeError: CodexProcessError: codex exited with status 1: {"type":"thread.started","thread_id":"01a24fde-ca5a-7bc3-b6bd-0c6ce0548738"} \| Error: turn/start: turn/start failed: Input exceeds the maximum length of 1048576 characters. (code -32602), data: {"input_error_code":"input_too_large","max_chars":1048576,"actual_chars":1093093} |
| V889-02 | failed | failed | 0.547 | 1 | RuntimeError: CodexProcessError: codex exited with status 1: {"type":"thread.started","thread_id":"01a24fde-cc7f-7170-a4da-2bb3155957db"} \| Error: turn/start: turn/start failed: Input exceeds the maximum length of 1048576 characters. (code -32602), data: {"input_error_code":"input_too_large","max_chars":1048576,"actual_chars":1098200} |
| V886-01 | failed | failed | 0.574 | 1 | RuntimeError: CodexProcessError: codex exited with status 1: {"type":"thread.started","thread_id":"01a24fde-cea2-76d2-b51b-feb67f0137d4"} \| Error: turn/start: turn/start failed: Input exceeds the maximum length of 1048576 characters. (code -32602), data: {"input_error_code":"input_too_large","max_chars":1048576,"actual_chars":1096880} |
| V886-03 | failed | failed | 0.524 | 1 | RuntimeError: CodexProcessError: codex exited with status 1: {"type":"thread.started","thread_id":"01a24fde-d0e3-7f90-8a6e-0f5d94a24d58"} \| Error: turn/start: turn/start failed: Input exceeds the maximum length of 1048576 characters. (code -32602), data: {"input_error_code":"input_too_large","max_chars":1048576,"actual_chars":1098270} |
| V887-01 | deferred | None | N/A | 0 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V889-05 | deferred | None | N/A | 0 |  |
| V81-05 | deferred | None | N/A | 0 |  |
| V81-06 | deferred | None | N/A | 0 |  |
| V883-02 | deferred | None | N/A | 0 |  |
| V883-04 | deferred | None | N/A | 0 |  |
| V886-02 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V889-04 | deferred | None | N/A | 0 |  |
| T-01 | deferred | None | N/A | 0 |  |
| M-01 | deferred | None | N/A | 0 |  |
| M-02 | deferred | None | N/A | 0 |  |
| V883-05 | deferred | None | N/A | 0 |  |
| T-02 | deferred | None | N/A | 0 |  |

Codex reported 21 distinct issues and 0 actionable improvements.
