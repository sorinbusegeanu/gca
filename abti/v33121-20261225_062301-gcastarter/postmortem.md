# Deterministic gameplay postmortem

Episodes: 4

## Benchmark scores

Benchmark scores come only from `evaluator.score` trace events. Gameplay score peaks and final readings are separate.

| Game | Repetitions with scores | Raw min / mean / max / SD | Normalized min / mean / max / SD |
|---|---:|---:|---:|
| asteroid_capitalist | 1 | 90.0000 / 90.0000 / 90.0000 / 0.0000 | 0.0156 / 0.0156 / 0.0156 / 0.0000 |
| blarglike | 1 | 2.0000 / 2.0000 / 2.0000 / 0.0000 | 0.0011 / 0.0011 / 0.0011 / 0.0000 |
| cavebots | 1 | 111.0000 / 111.0000 / 111.0000 / 0.0000 | 0.1850 / 0.1850 / 0.1850 / 0.0000 |
| off_line | 1 | 46.0000 / 46.0000 / 46.0000 / 0.0000 | 0.0589 / 0.0589 / 0.0589 / 0.0000 |

## Reference comparison

Decision: **inconclusive** — insufficient_comparable_measurements
Test: one-sided Welch t-test; alternative: `candidate < reference`; significance threshold: 0.05

| Reference | Reference version | Candidate version | Game | Repetitions (reference / candidate) | Means (reference / candidate) | SD (reference / candidate) | Difference | p-value | Decision |
|---|---|---|---|---:|---:|---:|---:|---:|---|

## asteroid_capitalist — gga-1:asteroid_capitalist

- Benchmark raw / normalized: 90.0 / 0.015625
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 5 / 0 / 5

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-302d3d756707 | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-e0b0290de225 | 15 | 15 | 0 | 0 | 0 | 15 / 15 |
| cpu-keys-63779fc5954c | 11 | 11 | 0 | 0 | 0 | 11 / 11 |
| cpu-keys-c869fb265f03 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-67d2d00f306c | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-38f430d16499 | 7 | 6 | 0 | 0 | 1 | 7 / 6 |
| cpu-keys-967211a9c368 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-f2003685377b | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-a49cf5cd95bd | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-5dd4a69d33b5 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-48d81aec1d7b | 11 | 11 | 0 | 0 | 0 | 11 / 11 |
| cpu-keys-81cb5401ce80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| aim-right-fire-up-51d5e59f84 | 1 | 0 | 0 | 0 | 1 | 4 / 2 |
| cpu-keys-5622c60d06d1 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-3312c30d2cb9 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-f74ef074e994 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| aim-left-fire-move | 1 | 0 | 0 | 0 | 1 | 4 / 1 |
| cpu-keys-fab5fa0a69eb | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-a07d1ef64328 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-0f4d0e7a1642 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-9ae8860a1337 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| aim-left-fire | 1 | 0 | 0 | 0 | 1 | 4 / 1 |
| cpu-keys-389211b43dac | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-idle-a77f8b3e4821 | 9 | 9 | 0 | 0 | 0 | 9 / 9 |
| cpu-keys-335a901aff28 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-5bd2143e7c80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-db20766a9d8a | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-a6cefd2124f0 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-b405e7bd9417 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-01d93dc6c1a4 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-44980bf9ca18 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-c59acf010781 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-c1b4df05961f | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| restart-click-play-7ff8c5d8e5e3 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-b972b43a62a0 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-60ad2e8680f4 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-17818b4cdbfb | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| aim-right-fire-a13f429145 | 1 | 0 | 0 | 0 | 1 | 4 / 0 |
| start-click-play-2f9898b9f0e7 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

- `aim-left-fire-move` keys=['w'] buttons=['left'] target=[0.15, 0.2] count=2 consecutive=1 elapsed_s=1.4000000000000057
- `aim-left-fire` keys=[] buttons=['left'] target=[0.15, 0.2] count=2 consecutive=1 elapsed_s=2.0
- `aim-right-fire-up-51d5e59f84` keys=[] buttons=['left'] target=[0.5, 0.3] count=2 consecutive=1 elapsed_s=2.0

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 28 / 23 / 1 / 0
Latency P50 / P95: 6.604195167077705 / 8.801101312041283 s; request interval P50 / P95: 10.531541059957817 / 14.63019353209529 s
Recommended / registered / executed scripts: 31 / 55 / 0

## blarglike — gga-1:blarglike

- Benchmark raw / normalized: 2.0 / 0.0011098779134295228
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 1 / 0

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-60ad2e8680f4 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-9ae8860a1337 | 20 | 19 | 0 | 0 | 1 | 20 / 19 |
| cpu-keys-5dd4a69d33b5 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-967211a9c368 | 13 | 13 | 0 | 0 | 0 | 13 / 13 |
| move_right_down | 2 | 2 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-63779fc5954c | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| move_down_right | 2 | 2 | 0 | 0 | 0 | 4 / 4 |
| cpu-idle-a77f8b3e4821 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-db20766a9d8a | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-f74ef074e994 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| restart-arrowright-ef319b2d7c36 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| restart-arrowup-87da40ae2396 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| restart-arrowleft-c19735d0c6ed | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| restart-r-53c7a96669af | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| move_down_left_left | 2 | 2 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-5bd2143e7c80 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| restart-arrowdown-a647aa0dc2fe | 1 | 1 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

- `move_down_left_left` keys=['ArrowLeft'] buttons=[] target=None count=2 consecutive=1 elapsed_s=7.0
- `move_down_left_left` keys=['ArrowLeft'] buttons=[] target=None count=2 consecutive=1 elapsed_s=7.599999999999994

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 36 / 33 / 0 / 0
Latency P50 / P95: 3.6658585619879887 / 5.4296240489929914 s; request interval P50 / P95: 11.339600870967843 / 16.586147604044527 s
Recommended / registered / executed scripts: 69 / 14 / 0

## cavebots — gga-1:cavebots

- Benchmark raw / normalized: 111.0 / 0.185
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 2 / 0 / 2

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-9c61682da732 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-81cb5401ce80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-5bd2143e7c80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-60ad2e8680f4 | 9 | 9 | 0 | 0 | 0 | 9 / 9 |
| cpu-keys-335a901aff28 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-idle-a77f8b3e4821 | 17 | 17 | 0 | 0 | 0 | 17 / 17 |
| cpu-keys-63779fc5954c | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-9ae8860a1337 | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-fab5fa0a69eb | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-967211a9c368 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-5c6589ba9f42 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| restart-r-04d3c182e20c | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-f74ef074e994 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-c869fb265f03 | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-67d2d00f306c | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| restart-click-play-d3794cd8b6dc | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| scroll-up-find-core | 1 | 1 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-90b738bb6df7 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| restart-click-play-edefb9d1fd4c | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-5dd4a69d33b5 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| dig-block-below-core | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| scroll-down-find-core | 1 | 0 | 0 | 0 | 1 | 3 / 0 |
| dig-below-core | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-db20766a9d8a | 1 | 1 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

- `scroll-up-find-core` keys=['ArrowUp'] buttons=[] target=[0.5, 0.37333333333333335] count=6 consecutive=5 elapsed_s=14.199999999999989

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 27 / 25 / 0 / 0
Latency P50 / P95: 4.506007331481669 / 6.852377332979813 s; request interval P50 / P95: 10.833681447489653 / 17.204043415025808 s
Recommended / registered / executed scripts: 24 / 29 / 0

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
| restart-arrowleft-c19735d0c6ed | 20 | 20 | 0 | 0 | 0 | 20 / 20 |
| cpu-keys-60ad2e8680f4 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-idle-a77f8b3e4821 | 134 | 133 | 0 | 0 | 1 | 134 / 133 |
| restart-arrowright-ef319b2d7c36 | 18 | 18 | 0 | 0 | 0 | 18 / 18 |
| restart-arrowdown-a647aa0dc2fe | 14 | 14 | 0 | 0 | 0 | 14 / 14 |
| restart-space-5b27ad65936b | 29 | 29 | 0 | 0 | 0 | 29 / 29 |
| cpu-keys-63779fc5954c | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| restart-arrowup-87da40ae2396 | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-db20766a9d8a | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-9ae8860a1337 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-967211a9c368 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-5bd2143e7c80 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-f74ef074e994 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-5dd4a69d33b5 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| start-space-165039e8bac4 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 32 / 20 / 0 / 0
Latency P50 / P95: 0.5241926389862783 / 3.7870689729461446 s; request interval P50 / P95: 9.7993109280942 / 12.63669319904875 s
Recommended / registered / executed scripts: 0 / 0 / 0
