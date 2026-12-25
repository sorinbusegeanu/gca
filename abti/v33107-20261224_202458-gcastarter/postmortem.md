# Deterministic gameplay postmortem

Episodes: 4

## Benchmark scores

Benchmark scores come only from `evaluator.score` trace events. Gameplay score peaks and final readings are separate.

| Game | Repetitions with scores | Raw min / mean / max / SD | Normalized min / mean / max / SD |
|---|---:|---:|---:|
| asteroid_capitalist | 1 | 110.0000 / 110.0000 / 110.0000 / 0.0000 | 0.0191 / 0.0191 / 0.0191 / 0.0000 |
| blarglike | 1 | 1.0000 / 1.0000 / 1.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 / 0.0000 |
| cavebots | 1 | 99.0000 / 99.0000 / 99.0000 / 0.0000 | 0.1650 / 0.1650 / 0.1650 / 0.0000 |
| off_line | 1 | 46.0000 / 46.0000 / 46.0000 / 0.0000 | 0.0589 / 0.0589 / 0.0589 / 0.0000 |

## Reference comparison

Decision: **inconclusive** — insufficient_comparable_measurements
Test: one-sided Welch t-test; alternative: `candidate < reference`; significance threshold: 0.05

| Reference | Reference version | Candidate version | Game | Repetitions (reference / candidate) | Means (reference / candidate) | SD (reference / candidate) | Difference | p-value | Decision |
|---|---|---|---|---:|---:|---:|---:|---:|---|

## asteroid_capitalist — gga-1:asteroid_capitalist

- Benchmark raw / normalized: 110.0 / 0.019097222222222224
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 5 / 0 / 5

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-fab5fa0a69eb | 26 | 26 | 0 | 0 | 0 | 26 / 26 |
| cpu-keys-a6cefd2124f0 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-3312c30d2cb9 | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-idle-a77f8b3e4821 | 55 | 54 | 0 | 0 | 1 | 55 / 54 |
| cpu-keys-b405e7bd9417 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-c869fb265f03 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-f74ef074e994 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-e0b0290de225 | 20 | 20 | 0 | 0 | 0 | 20 / 20 |
| cpu-keys-a49cf5cd95bd | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-0f4d0e7a1642 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-01d93dc6c1a4 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-967211a9c368 | 8 | 8 | 0 | 0 | 0 | 8 / 8 |
| cpu-keys-5dd4a69d33b5 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-60ad2e8680f4 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| restart-click-play-98d8b49dd3ee | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-63779fc5954c | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-5622c60d06d1 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-48d81aec1d7b | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-f2003685377b | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| restart-click-play-e7d6573a9263 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-b972b43a62a0 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-17818b4cdbfb | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-67d2d00f306c | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-9ae8860a1337 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-38f430d16499 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-a07d1ef64328 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-81cb5401ce80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-db20766a9d8a | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-c59acf010781 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-389211b43dac | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-302d3d756707 | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| aim-right-fire-hold-57306b38f0 | 2 | 0 | 0 | 0 | 2 | 2 / 0 |
| move-right-aim-right-fire | 1 | 0 | 0 | 0 | 1 | 2 / 0 |
| cpu-keys-c1b4df05961f | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-335a901aff28 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-5bd2143e7c80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-44980bf9ca18 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| restart-click-play-7ff8c5d8e5e3 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| start-click-play-2f9898b9f0e7 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

- `aim-right-fire-hold-57306b38f0` keys=[] buttons=['left'] target=[0.8, 0.45] count=2 consecutive=1 elapsed_s=1.6000000000000227
- `aim-right-fire-hold-57306b38f0` keys=[] buttons=['left'] target=[0.8, 0.45] count=2 consecutive=1 elapsed_s=1.599999999999966

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 29 / 23 / 1 / 0
Latency P50 / P95: 5.9461592840380035 / 7.867084761033766 s; request interval P50 / P95: 10.539586347469594 / 12.284322493011132 s
Recommended / registered / executed scripts: 36 / 75 / 0

## blarglike — gga-1:blarglike

- Benchmark raw / normalized: 1.0 / 0.0
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 1 / 0

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-9ae8860a1337 | 13 | 13 | 0 | 0 | 0 | 13 / 13 |
| cpu-keys-60ad2e8680f4 | 9 | 8 | 0 | 0 | 1 | 9 / 8 |
| cpu-keys-db20766a9d8a | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-idle-a77f8b3e4821 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| move-down-down-right | 4 | 4 | 0 | 0 | 0 | 12 / 12 |
| cpu-keys-967211a9c368 | 9 | 9 | 0 | 0 | 0 | 9 / 9 |
| restart-arrowright-ef319b2d7c36 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-5dd4a69d33b5 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| restart-r-53c7a96669af | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-63779fc5954c | 9 | 9 | 0 | 0 | 0 | 9 / 9 |
| move-up-up | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| move-right-right | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| move-down-3x | 5 | 5 | 0 | 0 | 0 | 15 / 15 |
| restart-arrowup-87da40ae2396 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| move-down-down | 2 | 2 | 0 | 0 | 0 | 4 / 4 |
| restart-arrowdown-a647aa0dc2fe | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| restart-arrowleft-c19735d0c6ed | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| move-down-left | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| move-right-4x | 1 | 1 | 0 | 0 | 0 | 4 / 4 |

### Repeated physical actions

- `move-down-down` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.0
- `move-down-down` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.799999999999997
- `move-right-right` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=3.0
- `move-down-down-right` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=3.4000000000000057
- `move-down-down-right` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=4.0
- `move-down-down-right` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=4.3999999999999915
- `move-down-down-right` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.8000000000000114
- `move-up-up` keys=['ArrowUp'] buttons=[] target=None count=2 consecutive=1 elapsed_s=6.800000000000011
- `move-down-3x` keys=['ArrowDown'] buttons=[] target=None count=3 consecutive=2 elapsed_s=11.199999999999989
- `move-down-3x` keys=['ArrowDown'] buttons=[] target=None count=3 consecutive=2 elapsed_s=12.0
- `move-down-3x` keys=['ArrowDown'] buttons=[] target=None count=3 consecutive=2 elapsed_s=8.599999999999994
- `move-down-3x` keys=['ArrowDown'] buttons=[] target=None count=3 consecutive=2 elapsed_s=17.00000000000003
- `move-down-3x` keys=['ArrowDown'] buttons=[] target=None count=3 consecutive=2 elapsed_s=13.399999999999977
- `move-right-4x` keys=['ArrowRight'] buttons=[] target=None count=4 consecutive=3 elapsed_s=10.600000000000023

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 34 / 32 / 0 / 0
Latency P50 / P95: 4.185283572005574 / 5.665952221956104 s; request interval P50 / P95: 11.69772751594428 / 18.485189472907223 s
Recommended / registered / executed scripts: 75 / 20 / 0

## cavebots — gga-1:cavebots

- Benchmark raw / normalized: 99.0 / 0.165
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 3 / 1 / 2

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-67d2d00f306c | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-idle-a77f8b3e4821 | 75 | 74 | 0 | 0 | 1 | 75 / 74 |
| cpu-keys-5c6589ba9f42 | 15 | 15 | 0 | 0 | 0 | 15 / 15 |
| cpu-keys-63779fc5954c | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| dig-stone-adjacent-4dee29b82c | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-90b738bb6df7 | 8 | 8 | 0 | 0 | 0 | 8 / 8 |
| cpu-keys-9c61682da732 | 9 | 9 | 0 | 0 | 0 | 9 / 9 |
| dig-above-core-5b35fb3458 | 1 | 0 | 0 | 0 | 1 | 4 / 1 |
| scroll-left-view | 17 | 17 | 0 | 0 | 0 | 17 / 17 |
| cpu-keys-81cb5401ce80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-967211a9c368 | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-f74ef074e994 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-9ae8860a1337 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| restart-click-play-edefb9d1fd4c | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-60ad2e8680f4 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| restart-click-play-d3794cd8b6dc | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-c869fb265f03 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-fab5fa0a69eb | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-db20766a9d8a | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| scroll-right-view | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-5dd4a69d33b5 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| restart-r-04d3c182e20c | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-5bd2143e7c80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-335a901aff28 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |

### Repeated physical actions

- `scroll-right-view` keys=['ArrowRight'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=2.5999999999999943
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=2.200000000000003
- `scroll-right-view` keys=['ArrowRight'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=4.3999999999999915
- `scroll-right-view` keys=['ArrowRight'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=0.5999999999999943
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=7.200000000000017
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=0.8000000000000114
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=0.799999999999983
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=0.799999999999983
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=0.8000000000000114
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=0.8000000000000114
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=0.8000000000000114
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=0.799999999999983
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=0.799999999999983
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=0.8000000000000114
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=0.8000000000000114
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=0.8000000000000114
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=0.8000000000000114
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=0.8000000000000114
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=0.8000000000000114
- `scroll-left-view` keys=['ArrowLeft'] buttons=[] target=[0.5, 0.37333333333333335] count=2 consecutive=1 elapsed_s=0.7999999999999545

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 29 / 26 / 0 / 0
Latency P50 / P95: 5.467793612042442 / 7.815750502049923 s; request interval P50 / P95: 10.370150658476632 / 15.000633020070381 s
Recommended / registered / executed scripts: 22 / 48 / 0

## off_line — gga-1:off_line

- Benchmark raw / normalized: 46.0 / 0.058898847631242
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 30 / 0 / 30

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-967211a9c368 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-9ae8860a1337 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-idle-a77f8b3e4821 | 127 | 126 | 0 | 0 | 1 | 127 / 126 |
| restart-arrowleft-c19735d0c6ed | 14 | 14 | 0 | 0 | 0 | 14 / 14 |
| restart-arrowdown-a647aa0dc2fe | 20 | 20 | 0 | 0 | 0 | 20 / 20 |
| cpu-keys-5dd4a69d33b5 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-60ad2e8680f4 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| restart-space-5b27ad65936b | 29 | 29 | 0 | 0 | 0 | 29 / 29 |
| restart-arrowup-87da40ae2396 | 18 | 18 | 0 | 0 | 0 | 18 / 18 |
| restart-arrowright-ef319b2d7c36 | 16 | 16 | 0 | 0 | 0 | 16 / 16 |
| cpu-keys-63779fc5954c | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-db20766a9d8a | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-f74ef074e994 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| start-space-165039e8bac4 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-5bd2143e7c80 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 34 / 15 / 0 / 0
Latency P50 / P95: 0.5284311284776777 / 3.4238421719055623 s; request interval P50 / P95: 9.79809110192582 / 12.325048309052363 s
Recommended / registered / executed scripts: 0 / 0 / 0
