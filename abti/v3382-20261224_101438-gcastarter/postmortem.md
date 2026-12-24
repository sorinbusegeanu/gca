# Deterministic gameplay postmortem

Episodes: 1

## Benchmark scores

Benchmark scores come only from `evaluator.score` trace events. Gameplay score peaks and final readings are separate.

| Game | Repetitions with scores | Raw min / mean / max / SD | Normalized min / mean / max / SD |
|---|---:|---:|---:|
| asteroid_capitalist | 1 | 30.0000 / 30.0000 / 30.0000 / 0.0000 | 0.0052 / 0.0052 / 0.0052 / 0.0000 |

## Reference comparison

Decision: **inconclusive** — insufficient_comparable_measurements
Test: one-sided Welch t-test; alternative: `candidate < reference`; significance threshold: 0.05

| Reference | Reference version | Candidate version | Game | Repetitions (reference / candidate) | Means (reference / candidate) | SD (reference / candidate) | Difference | p-value | Decision |
|---|---|---|---|---:|---:|---:|---:|---:|---|

## asteroid_capitalist — gga-1:asteroid_capitalist

- Benchmark raw / normalized: 30.0 / 0.005208333333333333
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 0 / 1

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-f2003685377b | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-67d2d00f306c | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-44980bf9ca18 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-63779fc5954c | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-a07d1ef64328 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-389211b43dac | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-60ad2e8680f4 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-302d3d756707 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-b405e7bd9417 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| start-click-play-2f9898b9f0e7 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-9ae8860a1337 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-e0b0290de225 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-b972b43a62a0 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-38f430d16499 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-db20766a9d8a | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-c59acf010781 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-a49cf5cd95bd | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-48d81aec1d7b | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-5dd4a69d33b5 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-fab5fa0a69eb | 1 | 1 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 4 / 3 / 1 / 0
Latency P50 / P95: 0.7061116794939153 / 0.8689880019519478 s; request interval P50 / P95: 15.037108631921 / 15.133344860980287 s
Recommended / registered / executed scripts: 0 / 0 / 0
