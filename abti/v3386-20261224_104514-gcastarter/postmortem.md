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
| cpu-idle-a77f8b3e4821 | 55 | 54 | 0 | 0 | 1 | 55 / 54 |
| cpu-keys-63779fc5954c | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-967211a9c368 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-60ad2e8680f4 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-9ae8860a1337 | 9 | 9 | 0 | 0 | 0 | 9 / 9 |
| cpu-keys-5dd4a69d33b5 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-5bd2143e7c80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-f74ef074e994 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-db20766a9d8a | 5 | 5 | 0 | 0 | 0 | 5 / 5 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 4 / 4 / 0 / 0
Latency P50 / P95: 4.573161429434549 / 4.600117036956362 s; request interval P50 / P95: 8.317044001072645 / 8.322109756991267 s
Recommended / registered / executed scripts: 2 / 0 / 0
