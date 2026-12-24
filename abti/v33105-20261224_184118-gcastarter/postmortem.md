# Deterministic gameplay postmortem

Episodes: 4

## Benchmark scores

Benchmark scores come only from `evaluator.score` trace events. Gameplay score peaks and final readings are separate.

| Game | Repetitions with scores | Raw min / mean / max / SD | Normalized min / mean / max / SD |
|---|---:|---:|---:|
| asteroid_capitalist | 1 | 190.0000 / 190.0000 / 190.0000 / 0.0000 | 0.0330 / 0.0330 / 0.0330 / 0.0000 |
| blarglike | 1 | 6.0000 / 6.0000 / 6.0000 / 0.0000 | 0.0055 / 0.0055 / 0.0055 / 0.0000 |
| cavebots | 1 | 111.0000 / 111.0000 / 111.0000 / 0.0000 | 0.1850 / 0.1850 / 0.1850 / 0.0000 |
| off_line | 1 | 82.0000 / 82.0000 / 82.0000 / 0.0000 | 0.1050 / 0.1050 / 0.1050 / 0.0000 |

## Reference comparison

Decision: **inconclusive** — insufficient_comparable_measurements
Test: one-sided Welch t-test; alternative: `candidate < reference`; significance threshold: 0.05

| Reference | Reference version | Candidate version | Game | Repetitions (reference / candidate) | Means (reference / candidate) | SD (reference / candidate) | Difference | p-value | Decision |
|---|---|---|---|---:|---:|---:|---:|---:|---|

## asteroid_capitalist — gga-1:asteroid_capitalist

- Benchmark raw / normalized: 190.0 / 0.03298611111111111
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 4 / 0 / 4

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-f74ef074e994 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-335a901aff28 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-5622c60d06d1 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-67d2d00f306c | 17 | 17 | 0 | 0 | 0 | 17 / 17 |
| cpu-idle-a77f8b3e4821 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-b972b43a62a0 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-5dd4a69d33b5 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-c1b4df05961f | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-48d81aec1d7b | 11 | 11 | 0 | 0 | 0 | 11 / 11 |
| cpu-keys-17818b4cdbfb | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-63779fc5954c | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| aim-fire-diagonal-enemies | 1 | 0 | 0 | 0 | 1 | 4 / 0 |
| cpu-keys-a07d1ef64328 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-01d93dc6c1a4 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| start-click-play-b320b33b29f0 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-967211a9c368 | 8 | 8 | 0 | 0 | 0 | 8 / 8 |
| restart-click-play-7ff8c5d8e5e3 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-38f430d16499 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-a6cefd2124f0 | 18 | 18 | 0 | 0 | 0 | 18 / 18 |
| cpu-keys-c869fb265f03 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-c59acf010781 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| aim-fire-left-enemies | 1 | 0 | 0 | 0 | 1 | 4 / 0 |
| hold-fire-upper-right | 1 | 0 | 0 | 0 | 1 | 2 / 0 |
| cpu-keys-fab5fa0a69eb | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-302d3d756707 | 5 | 4 | 0 | 0 | 1 | 5 / 4 |
| cpu-keys-5bd2143e7c80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-0f4d0e7a1642 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-9ae8860a1337 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-60ad2e8680f4 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-389211b43dac | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| aim-enemies-fire-long | 2 | 0 | 0 | 0 | 2 | 4 / 0 |
| cpu-keys-3312c30d2cb9 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-db20766a9d8a | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| aim-fire-close-enemies | 1 | 0 | 0 | 0 | 1 | 4 / 0 |
| aim-fire-right | 1 | 0 | 0 | 0 | 1 | 3 / 2 |
| aim-fire-diagonal-right | 1 | 0 | 0 | 0 | 1 | 4 / 0 |
| aim-fire-center-cluster | 1 | 0 | 0 | 0 | 1 | 2 / 0 |
| cpu-keys-e0b0290de225 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-81cb5401ce80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-b405e7bd9417 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-44980bf9ca18 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| aim-fire-right-column | 1 | 0 | 0 | 0 | 1 | 4 / 0 |
| cpu-keys-f2003685377b | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-a49cf5cd95bd | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| aim-right-fire-ac8be9782a | 1 | 0 | 0 | 0 | 1 | 2 / 0 |
| fire-at-enemies | 1 | 1 | 0 | 0 | 0 | 3 / 3 |
| aim-fire-enemies-center | 1 | 0 | 0 | 0 | 1 | 4 / 0 |

### Repeated physical actions

- `aim-fire-right` keys=[] buttons=['left'] target=[0.75, 0.25] count=4 consecutive=3 elapsed_s=1.1999999999999957

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 34 / 29 / 1 / 0
Latency P50 / P95: 5.362798196962103 / 6.2020732059609145 s; request interval P50 / P95: 8.683800427010283 / 11.18930383597035 s
Recommended / registered / executed scripts: 41 / 40 / 0

## blarglike — gga-1:blarglike

- Benchmark raw / normalized: 6.0 / 0.005549389567147614
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 0 / 1

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-967211a9c368 | 15 | 15 | 0 | 0 | 0 | 15 / 15 |
| cpu-keys-9ae8860a1337 | 14 | 14 | 0 | 0 | 0 | 14 / 14 |
| move_left_2x | 2 | 2 | 0 | 0 | 0 | 8 / 8 |
| cpu-keys-db20766a9d8a | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-idle-a77f8b3e4821 | 11 | 11 | 0 | 0 | 0 | 11 / 11 |
| cpu-keys-63779fc5954c | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-60ad2e8680f4 | 14 | 14 | 0 | 0 | 0 | 14 / 14 |
| move_right_3x | 1 | 1 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-5dd4a69d33b5 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| restart-r-53c7a96669af | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| move_down_2x | 3 | 2 | 0 | 0 | 1 | 12 / 11 |
| move_up_2x | 1 | 1 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-5bd2143e7c80 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| move_right_2 | 1 | 1 | 0 | 0 | 0 | 2 / 2 |

### Repeated physical actions

- `move_up_2x` keys=['ArrowUp'] buttons=[] target=None count=2 consecutive=1 elapsed_s=5.400000000000006
- `move_right_3x` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=5.800000000000011
- `move_down_2x` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=5.0
- `move_down_2x` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=6.599999999999994
- `move_left_2x` keys=['ArrowLeft'] buttons=[] target=None count=4 consecutive=3 elapsed_s=31.400000000000006
- `move_down_2x` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=6.800000000000011

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 39 / 36 / 2 / 0
Latency P50 / P95: 3.57871269446332 / 5.24053178797476 s; request interval P50 / P95: 9.685356564004906 / 18.601527160964906 s
Recommended / registered / executed scripts: 74 / 11 / 0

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
| dig-harvester-01 | 14 | 14 | 0 | 0 | 0 | 14 / 14 |
| cpu-keys-5bd2143e7c80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-idle-a77f8b3e4821 | 92 | 91 | 0 | 0 | 1 | 92 / 91 |
| cpu-keys-67d2d00f306c | 11 | 11 | 0 | 0 | 0 | 11 / 11 |
| cpu-keys-90b738bb6df7 | 15 | 15 | 0 | 0 | 0 | 15 / 15 |
| cpu-keys-c869fb265f03 | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| restart-click-play-edefb9d1fd4c | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-81cb5401ce80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-967211a9c368 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-335a901aff28 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| restart-r-04d3c182e20c | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-5dd4a69d33b5 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-9c61682da732 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-63779fc5954c | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-60ad2e8680f4 | 9 | 9 | 0 | 0 | 0 | 9 / 9 |
| cpu-keys-9ae8860a1337 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-5c6589ba9f42 | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-fab5fa0a69eb | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-db20766a9d8a | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-f74ef074e994 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| dig-block-left | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| restart-click-play-d3794cd8b6dc | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| dig-stone-east-8124f79b1b | 1 | 0 | 0 | 0 | 1 | 2 / 1 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 30 / 28 / 1 / 0
Latency P50 / P95: 4.100509386451449 / 5.924186325981282 s; request interval P50 / P95: 9.451772736036219 / 15.458554600016214 s
Recommended / registered / executed scripts: 27 / 19 / 0

## off_line — gga-1:off_line

- Benchmark raw / normalized: 82.0 / 0.10499359795134443
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 30 / 0 / 30

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| restart-arrowleft-c19735d0c6ed | 22 | 22 | 0 | 0 | 0 | 22 / 22 |
| cpu-idle-a77f8b3e4821 | 63 | 63 | 0 | 0 | 0 | 63 / 63 |
| cpu-keys-5bd2143e7c80 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-9ae8860a1337 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| restart-space-5b27ad65936b | 29 | 29 | 0 | 0 | 0 | 29 / 29 |
| cpu-keys-967211a9c368 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-63779fc5954c | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-db20766a9d8a | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| move-down-400ms | 4 | 3 | 0 | 0 | 1 | 4 / 3 |
| restart-arrowdown-a647aa0dc2fe | 22 | 22 | 0 | 0 | 0 | 22 / 22 |
| restart-arrowright-ef319b2d7c36 | 22 | 22 | 0 | 0 | 0 | 22 / 22 |
| move-right-400ms | 4 | 3 | 0 | 0 | 1 | 4 / 3 |
| cpu-keys-60ad2e8680f4 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-f74ef074e994 | 4 | 3 | 0 | 0 | 1 | 4 / 3 |
| restart-arrowup-87da40ae2396 | 22 | 22 | 0 | 0 | 0 | 22 / 22 |
| move-left-400ms | 3 | 1 | 0 | 0 | 2 | 3 / 1 |
| cpu-keys-5dd4a69d33b5 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| move-up-400ms | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| start-space-165039e8bac4 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

- `move-up-400ms` keys=['ArrowUp'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.0
- `move-up-400ms` keys=['ArrowUp'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.0
- `move-up-400ms` keys=['ArrowUp'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.0
- `move-down-400ms` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.0
- `move-down-400ms` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.1999999999999886
- `move-left-400ms` keys=['ArrowLeft'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.0
- `move-right-400ms` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.0
- `move-right-400ms` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.1999999999999886
- `move-right-400ms` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.3999999999999773
- `move-down-400ms` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=3.1999999999999886

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 39 / 11 / 0 / 0
Latency P50 / P95: 1.7323927209945396 / 3.2228488069958985 s; request interval P50 / P95: 8.062762974528596 / 10.217889594961889 s
Recommended / registered / executed scripts: 4 / 4 / 0
