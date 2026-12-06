# ABTI Summary

- **Run:** `V8.8.9` / `20261206_extended_retry`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.004859650326199622
- **Scoring coverage:** {'scored': 7, 'total': 14}
- **Effective checklist coverage:** 26 / 50 registered checks supported by evidence
- **Checklist results:** 15 pass, 5 warning, 6 fail, 17 insufficient evidence, 7 not applicable
- **Model calls:** 22

## Warnings, failures and evidence gaps

- **FAIL B-02:** Benchmark completion and game coverage — Completed/scored configured episodes: 7/14 across 1/1 repetitions.
- **FAIL B-03:** Score calculation correctness — Score normalization or aggregate does not match official calculation.
- **FAIL F1-01:** Primary objective initialization — Checked for a nonempty committed primary objective in each recorded episode.
- **FAIL R-05:** Action execution errors and timeouts — Action errors or decision timeouts occurred.
- **FAIL R-12:** Action accounting — Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
- **FAIL T-01:** Trace schema integrity — Malformed JSONL lines or events missing required trace fields were found.
- **WARNING E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
- **WARNING R-08:** Input ownership and cleanup — Inputs remained held after verified cleanup.
- **INSUFFICIENT_EVIDENCE E-01:** Lifecycle uncertainty — No lifecycle uncertainty branch exceeded configured threshold (0.500).
- **INSUFFICIENT_EVIDENCE E-02:** Recovery exhaustion — No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **INSUFFICIENT_EVIDENCE F2-01:** Screenshot availability and integrity — Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE R-06:** Model inference and response parsing failures — No inference lifecycle evidence.
- **INSUFFICIENT_EVIDENCE R-11:** Lifecycle telemetry completeness — Lifecycle state coverage across recorded decisions.
- **INSUFFICIENT_EVIDENCE T-04:** Tactical recommendation age and processing stages — Capture-to-arbitration p95 is unavailable s; successful requests 0/0; stage samples 0.
- **INSUFFICIENT_EVIDENCE T-05:** Tactical decision influence and outcome evidence — Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **INSUFFICIENT_EVIDENCE V82-02:** Indicator measurement integrity — Measurement records include confidence, original observation and source region.
- **INSUFFICIENT_EVIDENCE V82-03:** Indicator temporal consistency — Reward change IDs and source observation order are consistent.
- **INSUFFICIENT_EVIDENCE V82-04:** Objective reward semantics — Reward labels are recognized and components remain normalized to [-1, 1].
- **INSUFFICIENT_EVIDENCE V82-05:** Reward attribution — Attributed reward events reference a physical-dispatch trace record.
- **INSUFFICIENT_EVIDENCE V82-06:** Objective reward learning influence — CPU updates require attributed execution, candidate identity and applied learning evidence.
- **INSUFFICIENT_EVIDENCE V82-07:** Objective reward duplicate prevention — Each reward event is applied no more than once.
- **INSUFFICIENT_EVIDENCE V82-09:** Objective extraction runtime budget — Asynchronous processing latency p95 compared with 0.020s.
- **INSUFFICIENT_EVIDENCE V82-10:** Offline reward/progress alignment — Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Prioritized next activities

1. Address **B-02** (FAIL): Completed/scored configured episodes: 7/14 across 1/1 repetitions.
2. Address **B-03** (FAIL): Score normalization or aggregate does not match official calculation.
3. Address **T-01** (FAIL): Malformed JSONL lines or events missing required trace fields were found.
4. Address **R-05** (FAIL): Action errors or decision timeouts occurred.
5. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
6. Address **R-08** (WARNING): Inputs remained held after verified cleanup.
7. Address **R-12** (FAIL): Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
8. Address **F1-01** (FAIL): Checked for a nonempty committed primary objective in each recorded episode.
9. Address **E-03** (WARNING): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
10. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
11. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

## Evidence gaps for future validation

- **R-06:** No inference lifecycle evidence.
- **T-04:** Capture-to-arbitration p95 is unavailable s; successful requests 0/0; stage samples 0.
- **T-05:** Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **R-11:** Lifecycle state coverage across recorded decisions.
- **F6-04:** Checked rejection and expiry records for specific reasons.
- **F2-01:** Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **E-01:** No lifecycle uncertainty branch exceeded configured threshold (0.500).
- **E-02:** No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
- **E-04:** First committed objective per episode, threshold 60.0 seconds.
- **V82-02:** Measurement records include confidence, original observation and source region.
- **V82-03:** Reward change IDs and source observation order are consistent.
- **V82-04:** Reward labels are recognized and components remain normalized to [-1, 1].
- **V82-05:** Attributed reward events reference a physical-dispatch trace record.
- **V82-06:** CPU updates require attributed execution, candidate identity and applied learning evidence.
- **V82-07:** Each reward event is applied no more than once.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `unavailable`; classification duration: `0.428s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `899.571s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|

Codex reported 0 distinct issues and 0 actionable improvements.
