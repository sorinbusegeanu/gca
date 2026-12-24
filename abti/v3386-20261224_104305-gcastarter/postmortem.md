# Deterministic gameplay postmortem

Episodes: 1

## Benchmark scores

Benchmark scores come only from `evaluator.score` trace events. Gameplay score peaks and final readings are separate.

| Game | Repetitions with scores | Raw min / mean / max / SD | Normalized min / mean / max / SD |
|---|---:|---:|---:|
| blarglike | 1 | 2.0000 / 2.0000 / 2.0000 / 0.0000 | 0.0011 / 0.0011 / 0.0011 / 0.0000 |

## Reference comparison

Decision: **inconclusive** — insufficient_comparable_measurements
Test: one-sided Welch t-test; alternative: `candidate < reference`; significance threshold: 0.05

| Reference | Reference version | Candidate version | Game | Repetitions (reference / candidate) | Means (reference / candidate) | SD (reference / candidate) | Difference | p-value | Decision |
|---|---|---|---|---:|---:|---:|---:|---:|---|

## blarglike — gga-1:blarglike

- Benchmark raw / normalized: 2.0 / 0.0011098779134295228
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 0 / 0 / 0

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-idle-a77f8b3e4821 | 103 | 102 | 0 | 0 | 1 | 103 / 102 |
| cpu-keys-5dd4a69d33b5 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-63779fc5954c | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-9ae8860a1337 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-f74ef074e994 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-db20766a9d8a | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-967211a9c368 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-60ad2e8680f4 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-5bd2143e7c80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 10 / 9 / 0 / 1
Latency P50 / P95: 6.865077317110263 / 7.439646215061657 s; request interval P50 / P95: 8.322898230981082 / 8.330037179053761 s
Recommended / registered / executed scripts: 0 / 0 / 0
