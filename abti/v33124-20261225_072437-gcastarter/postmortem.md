# Deterministic gameplay postmortem

Episodes: 4

## Benchmark scores

Benchmark scores come only from `evaluator.score` trace events. Gameplay score peaks and final readings are separate.

| Game | Repetitions with scores | Raw min / mean / max / SD | Normalized min / mean / max / SD |
|---|---:|---:|---:|
| asteroid_capitalist | 1 | 130.0000 / 130.0000 / 130.0000 / 0.0000 | 0.0226 / 0.0226 / 0.0226 / 0.0000 |
| blarglike | 1 | 1.0000 / 1.0000 / 1.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 / 0.0000 |
| cavebots | 1 | 130.0000 / 130.0000 / 130.0000 / 0.0000 | 0.2167 / 0.2167 / 0.2167 / 0.0000 |
| off_line | 1 | 89.0000 / 89.0000 / 89.0000 / 0.0000 | 0.1140 / 0.1140 / 0.1140 / 0.0000 |

## Reference comparison

Decision: **inconclusive** — insufficient_comparable_measurements
Test: one-sided Welch t-test; alternative: `candidate < reference`; significance threshold: 0.05

| Reference | Reference version | Candidate version | Game | Repetitions (reference / candidate) | Means (reference / candidate) | SD (reference / candidate) | Difference | p-value | Decision |
|---|---|---|---|---:|---:|---:|---:|---:|---|

## asteroid_capitalist — gga-1:asteroid_capitalist

- Benchmark raw / normalized: 130.0 / 0.022569444444444444
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 5 / 0 / 5

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-a49cf5cd95bd | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-b405e7bd9417 | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-3312c30d2cb9 | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-63779fc5954c | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-fab5fa0a69eb | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-f2003685377b | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-5dd4a69d33b5 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-a07d1ef64328 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-81cb5401ce80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-38f430d16499 | 8 | 8 | 0 | 0 | 0 | 8 / 8 |
| cpu-keys-c1b4df05961f | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-60ad2e8680f4 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-5bd2143e7c80 | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-17818b4cdbfb | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-c59acf010781 | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-a6cefd2124f0 | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-9ae8860a1337 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| start-click-play-2f9898b9f0e7 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-5622c60d06d1 | 14 | 14 | 0 | 0 | 0 | 14 / 14 |
| cpu-keys-db20766a9d8a | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-967211a9c368 | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-67d2d00f306c | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-48d81aec1d7b | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-335a901aff28 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-302d3d756707 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-389211b43dac | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-e0b0290de225 | 11 | 11 | 0 | 0 | 0 | 11 / 11 |
| cpu-keys-0f4d0e7a1642 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-44980bf9ca18 | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-c869fb265f03 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-01d93dc6c1a4 | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-f74ef074e994 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-b972b43a62a0 | 7 | 6 | 0 | 0 | 1 | 7 / 6 |
| restart-click-play-7ff8c5d8e5e3 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| restart-click-play-064ded8a9156 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 32 / 25 / 2 / 0
Latency P50 / P95: 5.7261593519942835 / 8.508006314979866 s; request interval P50 / P95: 8.542455593007617 / 17.489963512984104 s
Recommended / registered / executed scripts: 13 / 20 / 0

## blarglike — gga-1:blarglike

- Benchmark raw / normalized: 1.0 / 0.0
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 0 / 1

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-967211a9c368 | 17 | 17 | 0 | 0 | 0 | 17 / 17 |
| cpu-keys-9ae8860a1337 | 21 | 21 | 0 | 0 | 0 | 21 / 21 |
| move_up_2 | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-60ad2e8680f4 | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-f74ef074e994 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| move_to_flower_right | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-5bd2143e7c80 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| move_down_2 | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-63779fc5954c | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| move_up_3 | 1 | 1 | 0 | 0 | 0 | 3 / 3 |
| restart-r-53c7a96669af | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| move_right_2 | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| move_down_3 | 2 | 2 | 0 | 0 | 0 | 6 / 6 |
| move_down_left_4 | 1 | 1 | 0 | 0 | 0 | 4 / 4 |
| move_to_flower | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| move_left_2 | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| move_up_4 | 1 | 0 | 0 | 0 | 1 | 4 / 0 |

### Repeated physical actions

- `move_down_2` keys=['ArrowDown'] buttons=[] target=None count=4 consecutive=3 elapsed_s=3.200000000000001
- `move_down_left_4` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=1.6000000000000014
- `move_down_left_4` keys=['ArrowLeft'] buttons=[] target=None count=2 consecutive=1 elapsed_s=1.4000000000000021
- `move_down_left_4` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.0
- `move_down_left_4` keys=['ArrowLeft'] buttons=[] target=None count=2 consecutive=1 elapsed_s=1.6000000000000014
- `move_to_flower` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.6000000000000014
- `move_to_flower` keys=['ArrowLeft'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.799999999999997
- `move_to_flower_right` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=3.200000000000003
- `move_right_2` keys=['ArrowRight'] buttons=[] target=None count=4 consecutive=3 elapsed_s=3.799999999999997
- `move_left_2` keys=['ArrowLeft'] buttons=[] target=None count=4 consecutive=3 elapsed_s=9.200000000000017
- `move_down_3` keys=['ArrowDown'] buttons=[] target=None count=6 consecutive=5 elapsed_s=10.799999999999983
- `move_down_3` keys=['ArrowDown'] buttons=[] target=None count=6 consecutive=5 elapsed_s=15.0
- `move_up_2` keys=['ArrowUp'] buttons=[] target=None count=4 consecutive=3 elapsed_s=15.0
- `move_up_3` keys=['ArrowUp'] buttons=[] target=None count=6 consecutive=5 elapsed_s=18.0

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 35 / 34 / 0 / 0
Latency P50 / P95: 3.850299851037562 / 5.55663811089471 s; request interval P50 / P95: 10.204481933033094 / 20.42331347404979 s
Recommended / registered / executed scripts: 28 / 10 / 0

## cavebots — gga-1:cavebots

- Benchmark raw / normalized: 130.0 / 0.21666666666666667
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 2 / 0 / 2

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-60ad2e8680f4 | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-5dd4a69d33b5 | 12 | 12 | 0 | 0 | 0 | 12 / 12 |
| cpu-keys-67d2d00f306c | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-f74ef074e994 | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-967211a9c368 | 16 | 16 | 0 | 0 | 0 | 16 / 16 |
| cpu-keys-90b738bb6df7 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-db20766a9d8a | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-9c61682da732 | 9 | 9 | 0 | 0 | 0 | 9 / 9 |
| cpu-keys-63779fc5954c | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-c869fb265f03 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-81cb5401ce80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-5bd2143e7c80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| restart-click-play-d3794cd8b6dc | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-fab5fa0a69eb | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-9ae8860a1337 | 6 | 5 | 0 | 0 | 1 | 6 / 5 |
| cpu-keys-5c6589ba9f42 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| restart-click-play-edefb9d1fd4c | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-335a901aff28 | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| restart-r-04d3c182e20c | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-idle-a77f8b3e4821 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 32 / 27 / 3 / 0
Latency P50 / P95: 3.8584947854978964 / 5.883307834970765 s; request interval P50 / P95: 9.72119767696131 / 12.841284555965103 s
Recommended / registered / executed scripts: 21 / 11 / 0

## off_line — gga-1:off_line

- Benchmark raw / normalized: 89.0 / 0.11395646606914213
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 32 / 24 / 8

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| restart-space-5b27ad65936b | 31 | 31 | 0 | 0 | 0 | 31 / 31 |
| cpu-keys-63779fc5954c | 20 | 20 | 0 | 0 | 0 | 20 / 20 |
| restart-arrowright-ef319b2d7c36 | 16 | 16 | 0 | 0 | 0 | 16 / 16 |
| restart-arrowup-87da40ae2396 | 20 | 20 | 0 | 0 | 0 | 20 / 20 |
| cpu-keys-9ae8860a1337 | 18 | 18 | 0 | 0 | 0 | 18 / 18 |
| restart-arrowdown-a647aa0dc2fe | 16 | 16 | 0 | 0 | 0 | 16 / 16 |
| cpu-keys-60ad2e8680f4 | 12 | 12 | 0 | 0 | 0 | 12 / 12 |
| cpu-keys-5dd4a69d33b5 | 13 | 13 | 0 | 0 | 0 | 13 / 13 |
| cpu-keys-db20766a9d8a | 17 | 16 | 0 | 0 | 1 | 17 / 16 |
| restart-arrowleft-c19735d0c6ed | 22 | 22 | 0 | 0 | 0 | 22 / 22 |
| cpu-keys-5bd2143e7c80 | 14 | 14 | 0 | 0 | 0 | 14 / 14 |
| cpu-keys-f74ef074e994 | 21 | 21 | 0 | 0 | 0 | 21 / 21 |
| cpu-idle-a77f8b3e4821 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-967211a9c368 | 15 | 15 | 0 | 0 | 0 | 15 / 15 |
| start-space-165039e8bac4 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 42 / 22 / 0 / 0
Latency P50 / P95: 0.6382059775060043 / 3.950966516043991 s; request interval P50 / P95: 8.001514093019068 / 10.53829758206848 s
Recommended / registered / executed scripts: 3 / 0 / 0
