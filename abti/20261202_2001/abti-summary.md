# ABTI Summary

- **Run:** `V8.1f` / `20261202_2001`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.096057
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 28 / 32 registered checks supported by evidence
- **Checklist results:** 23 pass, 5 warning, 0 fail, 3 insufficient evidence, 1 not applicable
- **Model calls:** 121

## Warnings, failures and evidence gaps

- **WARNING E-01:** Lifecycle uncertainty — Observed state duration fraction, threshold 0.5.
- **WARNING E-02:** Recovery exhaustion — Observed state duration fraction, threshold 0.25.
- **WARNING R-01:** Screenshot capture latency — 1 latency samples are invalid or exceed 0.500s.
- **WARNING R-04:** Missed decision boundaries — 85 decision boundaries were missed.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure, unexpected cancellation or response parsing failure occurred.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **INSUFFICIENT_EVIDENCE F9-04:** Rejection penalty attribution — Verified 0 of 0 eligible samples. 0 violated the rule.

## Prioritized next activities

1. Address **E-01** (WARNING): Observed state duration fraction, threshold 0.5.
2. Address **E-02** (WARNING): Observed state duration fraction, threshold 0.25.
3. Address **R-01** (WARNING): 1 latency samples are invalid or exceed 0.500s.
4. Address **R-04** (WARNING): 85 decision boundaries were missed.
5. Address **R-06** (WARNING): Inference failure, unexpected cancellation or response parsing failure occurred.
6. Address **E-03** (INSUFFICIENT_EVIDENCE): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
7. Address **E-04** (INSUFFICIENT_EVIDENCE): First committed objective per episode, threshold 60.0 seconds.
8. Address **F9-04** (INSUFFICIENT_EVIDENCE): Verified 0 of 0 eligible samples. 0 violated the rule.

Investigation statuses: {"complete": 0, "deferred": 1, "failed": 1, "incomplete": 3, "timed_out": 0, "unnecessary": 1}
Investigation attempt outcomes: {"complete": 0, "failed": 1, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `52.47s`; investigation duration this resume: `467.32s`; cumulative investigation duration: `467.32s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `380.201s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 158.179 | 1 |  |
| V81-06 | incomplete | incomplete | 149.337 | 1 |  |
| V81-02 | incomplete | incomplete | 153.393 | 1 |  |
| V81-03 | failed | failed | 6.411 | 1 | RuntimeError: AgentUsageLimitError: codex exited with status 1: {"type":"thread.started","thread_id":"01a23874-8be5-7210-a6be-409a74d5dede"} \| {"type":"turn.started"} \| {"type":"error","message":"You’ve hit your usage limit. Upgrade to Pro (https://chatgpt.com/explore/pro), visit https://chatgpt.com/settings/usage to purchase more credits or try again at 11:46 PM."} \| {"type":"turn.failed","error":{"message":"You’ve hit your usage limit. Upgrade to Pro (https://chatgpt.com/explore/pro), visit https://chatgpt.com/settings/usage to purchase more credits or try again at 11:46 PM."}} |
| V81-07 | deferred | None | N/A | 0 |  |

Codex reported 6 distinct issues and 3 actionable improvements.
