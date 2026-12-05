# ABTI Summary

- **Run:** `V8.8.9-E04` / `V889R04-20261205T015356Z`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.06824561637501779
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 32 / 48 registered checks supported by evidence
- **Checklist results:** 26 pass, 6 warning, 0 fail, 2 insufficient evidence, 14 not applicable
- **Model calls:** 116

## Warnings, failures and evidence gaps

- **WARNING E-01:** Lifecycle uncertainty — asteroid_capitalist: uncertain/unknown 299.598/299.598s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.201/299.601s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch)
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 150.001/299.600s=0.501 > 0.250 (duration branch)
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-06:** Model inference and response parsing failures — 12 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.

## Prioritized next activities

1. Address **R-06** (WARNING): 12 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
2. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
3. Address **E-01** (WARNING): asteroid_capitalist: uncertain/unknown 299.598/299.598s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.201/299.601s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch)
4. Address **E-02** (WARNING): off_line: exhausted 150.001/299.600s=0.501 > 0.250 (duration branch)
5. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
6. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

## Evidence gaps for future validation

- **E-03:** Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **E-04:** First committed objective per episode, threshold 60.0 seconds.

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `unavailable`; classification duration: `76.361s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `823.635s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|

Codex reported 0 distinct issues and 0 actionable improvements.
