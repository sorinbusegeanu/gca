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
- Recovery attempts / confirmed / unconfirmed: 1 / 1 / 0

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Partial | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|---:|
| cpu-keys-967211a9c368 | 14 | 14 | 0 | 0 | 0 | 0 | 14 / 14 |
| move_down_left_3 | 5 | 3 | 0 | 0 | 2 | 0 | 15 / 11 |
| cpu-keys-60ad2e8680f4 | 9 | 9 | 0 | 0 | 0 | 0 | 9 / 9 |
| cpu-keys-9ae8860a1337 | 33 | 33 | 0 | 0 | 0 | 0 | 33 / 33 |
| move_right_2 | 2 | 2 | 0 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-63779fc5954c | 7 | 6 | 0 | 0 | 0 | 1 | 7 / 6 |
| restart-r-04d3c182e20c | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-5bd2143e7c80 | 4 | 4 | 0 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-f74ef074e994 | 6 | 6 | 0 | 0 | 0 | 0 | 6 / 6 |
| move_left_4 | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |

### Repeated physical actions

- `move_right_2` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.0
- `move_left_4` keys=['ArrowLeft'] buttons=[] target=None count=4 consecutive=3 elapsed_s=5.799999999999997
- `move_down_left_3` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=4.0
- `move_right_2` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=7.399999999999977

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / invalidated / pending: 50 / 47 / 0 / 2 / 1
Scripts selected / dispatched / completed: 83 / 83 / 80; partial / in-progress / failed / interrupted: 0 / 2 / 0 / 0; completed CPU / strategic / recommendation-influenced: 72 / 6 / 47
Latency P50 / P95: 4.1394179339986295 / 6.535504498984665 s; request interval P50 / P95: 7.879016665043309 / 12.696604107972234 s
Recommended / registered / executed scripts: 67 / 20 / 53
