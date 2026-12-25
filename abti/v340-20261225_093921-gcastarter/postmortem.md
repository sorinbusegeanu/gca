# Deterministic gameplay postmortem

Episodes: 4

## Benchmark scores

Benchmark scores come only from `evaluator.score` trace events. Gameplay score peaks and final readings are separate.

| Game | Repetitions with scores | Raw min / mean / max / SD | Normalized min / mean / max / SD |
|---|---:|---:|---:|
| asteroid_capitalist | 1 | 150.0000 / 150.0000 / 150.0000 / 0.0000 | 0.0260 / 0.0260 / 0.0260 / 0.0000 |
| blarglike | 1 | 4.0000 / 4.0000 / 4.0000 / 0.0000 | 0.0033 / 0.0033 / 0.0033 / 0.0000 |
| cavebots | 1 | 99.0000 / 99.0000 / 99.0000 / 0.0000 | 0.1650 / 0.1650 / 0.1650 / 0.0000 |
| off_line | 1 | 61.0000 / 61.0000 / 61.0000 / 0.0000 | 0.0781 / 0.0781 / 0.0781 / 0.0000 |

## Reference comparison

Decision: **inconclusive** — insufficient_comparable_measurements
Test: one-sided Welch t-test; alternative: `candidate < reference`; significance threshold: 0.05

| Reference | Reference version | Candidate version | Game | Repetitions (reference / candidate) | Means (reference / candidate) | SD (reference / candidate) | Difference | p-value | Decision |
|---|---|---|---|---:|---:|---:|---:|---:|---|

## asteroid_capitalist — gga-1:asteroid_capitalist

- Benchmark raw / normalized: 150.0 / 0.026041666666666668
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 5 / 0 / 5

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-3312c30d2cb9 | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| move-right-2 | 5 | 5 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-a6cefd2124f0 | 11 | 11 | 0 | 0 | 0 | 11 / 11 |
| cpu-keys-38f430d16499 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-a07d1ef64328 | 6 | 5 | 0 | 0 | 1 | 6 / 5 |
| cpu-keys-81cb5401ce80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-01d93dc6c1a4 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-fab5fa0a69eb | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| move_up_w | 8 | 6 | 0 | 0 | 2 | 32 / 29 |
| cpu-keys-44980bf9ca18 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| move-up-right | 12 | 12 | 0 | 0 | 0 | 24 / 24 |
| restart-click-play-7ff8c5d8e5e3 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-967211a9c368 | 14 | 14 | 0 | 0 | 0 | 14 / 14 |
| move_right_d | 5 | 5 | 0 | 0 | 0 | 20 / 20 |
| cpu-keys-5bd2143e7c80 | 11 | 11 | 0 | 0 | 0 | 11 / 11 |
| cpu-keys-5dd4a69d33b5 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-60ad2e8680f4 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-e0b0290de225 | 8 | 8 | 0 | 0 | 0 | 8 / 8 |
| start-click-play-2f9898b9f0e7 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-389211b43dac | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-17818b4cdbfb | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-335a901aff28 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-9ae8860a1337 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-b972b43a62a0 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-b405e7bd9417 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-302d3d756707 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-c1b4df05961f | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-48d81aec1d7b | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| aim-fire-right-enemies-1 | 1 | 0 | 0 | 0 | 1 | 4 / 1 |
| cpu-keys-0f4d0e7a1642 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-a49cf5cd95bd | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-67d2d00f306c | 16 | 16 | 0 | 0 | 0 | 16 / 16 |
| cpu-keys-f2003685377b | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-c869fb265f03 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| aim_fire_right_column | 1 | 0 | 0 | 0 | 1 | 4 / 1 |
| cpu-keys-63779fc5954c | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| move-up-fire | 1 | 0 | 0 | 0 | 1 | 2 / 1 |
| aim-fire-right-column | 1 | 0 | 0 | 0 | 1 | 4 / 0 |
| aim-fire-upright-hold | 1 | 0 | 0 | 0 | 1 | 2 / 0 |
| cpu-keys-db20766a9d8a | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| move-left-fire | 1 | 0 | 0 | 0 | 1 | 1 / 0 |
| cpu-keys-5622c60d06d1 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| aim_fire_up_left | 1 | 0 | 0 | 0 | 1 | 4 / 1 |
| cpu-keys-c59acf010781 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| restart-click-play-2dc256f1a569 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| move_right_fire_center | 1 | 0 | 0 | 0 | 1 | 4 / 1 |
| aim-fire-right-chain | 1 | 0 | 0 | 0 | 1 | 4 / 2 |
| move_right_fire_center-75e8a6e904 | 1 | 0 | 0 | 0 | 1 | 4 / 1 |
| cpu-keys-f74ef074e994 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| aim_fire_up_right | 1 | 0 | 0 | 0 | 1 | 4 / 0 |
| aim-fire-right-column-enemies | 1 | 0 | 0 | 0 | 1 | 4 / 1 |
| aim-fire-right-hold | 1 | 0 | 0 | 0 | 1 | 2 / 0 |
| aim_fire_right_column-1162e6bad7 | 1 | 0 | 0 | 0 | 1 | 4 / 1 |
| restart-click-play-98d8b49dd3ee | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| aim_upright_fire-75e8a6e904 | 1 | 0 | 0 | 0 | 1 | 4 / 0 |

### Repeated physical actions

- `move_up_w` keys=['w'] buttons=[] target=[0.5, 0.45] count=4 consecutive=3 elapsed_s=1.1999999999999993
- `move_right_d` keys=['d'] buttons=[] target=[0.5, 0.45] count=4 consecutive=3 elapsed_s=2.0
- `move_right_d` keys=['d'] buttons=[] target=[0.5, 0.45] count=4 consecutive=3 elapsed_s=1.2000000000000028
- `move_right_d` keys=['d'] buttons=[] target=[0.5, 0.45] count=4 consecutive=3 elapsed_s=1.8000000000000007
- `move_right_d` keys=['d'] buttons=[] target=[0.5, 0.45] count=4 consecutive=3 elapsed_s=1.1999999999999993
- `move_right_d` keys=['d'] buttons=[] target=[0.5, 0.45] count=4 consecutive=3 elapsed_s=1.5999999999999979
- `move_right_fire_center` keys=['d'] buttons=['left'] target=[0.6, 0.35] count=2 consecutive=1 elapsed_s=0.3999999999999986
- `aim_fire_right_column` keys=[] buttons=['left'] target=[0.65, 0.15] count=2 consecutive=1 elapsed_s=0.4000000000000057
- `aim_fire_up_left` keys=[] buttons=['left'] target=[0.5, 0.1] count=2 consecutive=1 elapsed_s=0.7999999999999972
- `aim_fire_right_column-1162e6bad7` keys=[] buttons=['left'] target=[0.55, 0.3] count=2 consecutive=1 elapsed_s=0.5999999999999943
- `move-right-2` keys=['d'] buttons=[] target=[0.5, 0.625] count=2 consecutive=1 elapsed_s=1.2000000000000028
- `move-right-2` keys=['d'] buttons=[] target=[0.5, 0.625] count=2 consecutive=1 elapsed_s=1.2000000000000028
- `move-right-2` keys=['d'] buttons=[] target=[0.5, 0.625] count=2 consecutive=1 elapsed_s=1.1999999999999886
- `move-right-2` keys=['d'] buttons=[] target=[0.5, 0.625] count=2 consecutive=1 elapsed_s=1.2000000000000028
- `move-right-2` keys=['d'] buttons=[] target=[0.5, 0.625] count=2 consecutive=1 elapsed_s=1.2000000000000028
- `move-up-right` keys=['d', 'w'] buttons=[] target=[0.5, 0.625] count=2 consecutive=1 elapsed_s=1.2000000000000028
- `aim-fire-right-chain` keys=[] buttons=['left'] target=[0.55, 0.65] count=2 consecutive=1 elapsed_s=1.1999999999999886
- `aim-fire-right-column` keys=[] buttons=['left'] target=[0.75, 0.3] count=2 consecutive=1 elapsed_s=1.1999999999999886
- `move-up-fire` keys=['w'] buttons=[] target=[0.75, 0.3] count=2 consecutive=1 elapsed_s=1.200000000000017
- `aim-fire-right-hold` keys=[] buttons=['left'] target=[0.85, 0.25] count=2 consecutive=1 elapsed_s=1.200000000000017
- `aim-fire-upright-hold` keys=[] buttons=['left'] target=[0.75, 0.15] count=2 consecutive=1 elapsed_s=1.1999999999999886
- `move-up-right` keys=['d', 'w'] buttons=[] target=[0.95, 0.05] count=2 consecutive=1 elapsed_s=1.200000000000017
- `move-up-right` keys=['d', 'w'] buttons=[] target=[0.95, 0.05] count=2 consecutive=1 elapsed_s=1.200000000000017
- `move-up-right` keys=['d', 'w'] buttons=[] target=[0.95, 0.05] count=2 consecutive=1 elapsed_s=1.1999999999999886
- `move-up-right` keys=['d', 'w'] buttons=[] target=[0.95, 0.05] count=2 consecutive=1 elapsed_s=1.200000000000017
- `move-up-right` keys=['d', 'w'] buttons=[] target=[0.6, 0.15] count=2 consecutive=1 elapsed_s=1.200000000000017
- `move-up-right` keys=['d', 'w'] buttons=[] target=[0.6, 0.15] count=2 consecutive=1 elapsed_s=1.4000000000000057
- `move-up-right` keys=['d', 'w'] buttons=[] target=[0.6, 0.15] count=2 consecutive=1 elapsed_s=1.200000000000017
- `move-up-right` keys=['d', 'w'] buttons=[] target=[0.15, 0.3] count=2 consecutive=1 elapsed_s=1.200000000000017
- `move-up-right` keys=['d', 'w'] buttons=[] target=[0.15, 0.3] count=2 consecutive=1 elapsed_s=1.200000000000017
- `move-up-right` keys=['d', 'w'] buttons=[] target=[0.15, 0.3] count=2 consecutive=1 elapsed_s=1.1999999999999886
- `move-up-right` keys=['d', 'w'] buttons=[] target=[0.15, 0.3] count=2 consecutive=1 elapsed_s=1.1999999999999886
- `move_up_w` keys=['w'] buttons=[] target=[0.5, 0.45] count=2 consecutive=1 elapsed_s=1.1999999999999886
- `move_up_w` keys=['w'] buttons=[] target=[0.5, 0.45] count=4 consecutive=3 elapsed_s=3.6000000000000227
- `move_up_w` keys=['w'] buttons=[] target=[0.5, 0.45] count=4 consecutive=3 elapsed_s=3.8000000000000114
- `move_up_w` keys=['w'] buttons=[] target=[0.5, 0.45] count=4 consecutive=3 elapsed_s=3.6000000000000227
- `move_up_w` keys=['w'] buttons=[] target=[0.5, 0.45] count=4 consecutive=3 elapsed_s=4.800000000000011
- `move_up_w` keys=['w'] buttons=[] target=[0.5, 0.45] count=4 consecutive=3 elapsed_s=4.400000000000034
- `move_up_w` keys=['w'] buttons=[] target=[0.5, 0.45] count=3 consecutive=2 elapsed_s=2.8000000000000114

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 35 / 30 / 2 / 0
Latency P50 / P95: 6.147983861039393 / 7.459781032986939 s; request interval P50 / P95: 8.405506448994856 / 8.740082805044949 s
Recommended / registered / executed scripts: 57 / 56 / 0

## blarglike — gga-1:blarglike

- Benchmark raw / normalized: 4.0 / 0.003329633740288568
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 0 / 1

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| move_up_right_4 | 1 | 1 | 0 | 0 | 0 | 4 / 4 |
| move_right_3 | 1 | 1 | 0 | 0 | 0 | 3 / 3 |
| restart-r-53c7a96669af | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| move_down_left_4 | 1 | 1 | 0 | 0 | 0 | 4 / 4 |
| move_down_left_2 | 1 | 1 | 0 | 0 | 0 | 4 / 4 |
| move_up_3 | 2 | 2 | 0 | 0 | 0 | 6 / 6 |
| move_down_right_3 | 1 | 0 | 0 | 0 | 1 | 4 / 2 |
| move_left_3 | 1 | 1 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-f74ef074e994 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| move_left_down_3 | 1 | 1 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-db20766a9d8a | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| move_down_1 | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| move_down_3 | 2 | 2 | 0 | 0 | 0 | 6 / 6 |
| move_right_2-d9bbb89c35 | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-63779fc5954c | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| move_up_left_3 | 1 | 1 | 0 | 0 | 0 | 3 / 3 |
| move_up_right_2 | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| move_right_up_5 | 1 | 1 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-5dd4a69d33b5 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-967211a9c368 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| move_up_right_3 | 1 | 1 | 0 | 0 | 0 | 3 / 3 |
| move_right_1 | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| move_up_5 | 1 | 1 | 0 | 0 | 0 | 4 / 4 |
| move_up_2 | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| move_left_2 | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-9ae8860a1337 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| move_up_3-d54c595325 | 1 | 1 | 0 | 0 | 0 | 4 / 4 |
| move_down_right_2 | 1 | 1 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-60ad2e8680f4 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| move_right_up_3 | 1 | 1 | 0 | 0 | 0 | 3 / 3 |
| move_right_2 | 1 | 1 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-5bd2143e7c80 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| move_down_2 | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| move_down_left_3 | 1 | 1 | 0 | 0 | 0 | 3 / 3 |
| move_right_3-dd22c9266d | 1 | 1 | 0 | 0 | 0 | 4 / 4 |

### Repeated physical actions

- `move_down_2` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.0
- `move_left_2` keys=['ArrowLeft'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.0
- `move_left_3` keys=['ArrowLeft'] buttons=[] target=None count=3 consecutive=2 elapsed_s=3.8000000000000043
- `move_down_3` keys=['ArrowDown'] buttons=[] target=None count=3 consecutive=2 elapsed_s=3.799999999999997
- `move_up_3` keys=['ArrowUp'] buttons=[] target=None count=3 consecutive=2 elapsed_s=4.200000000000003
- `move_right_up_5` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.5999999999999943
- `move_right_up_5` keys=['ArrowUp'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.799999999999997
- `move_right_3` keys=['ArrowRight'] buttons=[] target=None count=3 consecutive=2 elapsed_s=6.199999999999989
- `move_right_2` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=3.799999999999997
- `move_up_5` keys=['ArrowUp'] buttons=[] target=None count=2 consecutive=1 elapsed_s=6.0
- `move_right_up_3` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=4.0
- `move_up_left_3` keys=['ArrowUp'] buttons=[] target=None count=2 consecutive=1 elapsed_s=6.400000000000006
- `move_up_2` keys=['ArrowUp'] buttons=[] target=None count=2 consecutive=1 elapsed_s=5.799999999999983
- `move_right_2-d9bbb89c35` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=3.4000000000000057
- `move_up_3` keys=['ArrowUp'] buttons=[] target=None count=3 consecutive=2 elapsed_s=8.599999999999994
- `move_down_3` keys=['ArrowDown'] buttons=[] target=None count=3 consecutive=2 elapsed_s=8.800000000000011
- `move_up_3-d54c595325` keys=['ArrowUp'] buttons=[] target=None count=3 consecutive=2 elapsed_s=7.0
- `move_right_3-dd22c9266d` keys=['ArrowRight'] buttons=[] target=None count=3 consecutive=2 elapsed_s=10.599999999999966

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 39 / 37 / 0 / 0
Latency P50 / P95: 3.763572613010183 / 5.319469082984142 s; request interval P50 / P95: 9.99691718397662 / 16.041805565939285 s
Recommended / registered / executed scripts: 60 / 29 / 0

## cavebots — gga-1:cavebots

- Benchmark raw / normalized: 99.0 / 0.165
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 2 / 0 / 2

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-63779fc5954c | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| scroll-down-view | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-db20766a9d8a | 8 | 8 | 0 | 0 | 0 | 8 / 8 |
| cpu-keys-fab5fa0a69eb | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-67d2d00f306c | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-967211a9c368 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-c869fb265f03 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-335a901aff28 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-5c6589ba9f42 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| scroll-left-view | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-f74ef074e994 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-5bd2143e7c80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| dig-below-tunnel-01 | 1 | 0 | 0 | 0 | 1 | 2 / 1 |
| cpu-keys-60ad2e8680f4 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-5dd4a69d33b5 | 5 | 4 | 0 | 0 | 1 | 5 / 4 |
| cpu-keys-90b738bb6df7 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| dig-diagonal-up-left | 1 | 0 | 0 | 0 | 1 | 4 / 1 |
| cpu-keys-9ae8860a1337 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-81cb5401ce80 | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| restart-click-play-edefb9d1fd4c | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| restart-click-play-d3794cd8b6dc | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| restart-r-04d3c182e20c | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| scroll-to-core | 3 | 2 | 0 | 0 | 1 | 6 / 4 |
| dig-below-core-ad7fb6327f | 1 | 0 | 0 | 0 | 1 | 2 / 1 |
| cpu-idle-a77f8b3e4821 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| dig-above-tunnel-01 | 1 | 0 | 0 | 0 | 1 | 2 / 1 |
| cpu-keys-9c61682da732 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

- `scroll-to-core` keys=[] buttons=[] target=[0.95, 0.3] count=8 consecutive=7 elapsed_s=6.600000000000001
- `scroll-to-core` keys=[] buttons=[] target=[0.5, 0.15] count=8 consecutive=7 elapsed_s=6.399999999999999
- `scroll-left-view` keys=[] buttons=[] target=[0.05, 0.3] count=8 consecutive=7 elapsed_s=7.399999999999999
- `scroll-down-view` keys=[] buttons=[] target=[0.3, 0.95] count=8 consecutive=7 elapsed_s=7.800000000000004
- `scroll-left-view` keys=[] buttons=[] target=[0.05, 0.3] count=8 consecutive=7 elapsed_s=5.0
- `scroll-to-core` keys=[] buttons=[] target=[0.95, 0.3] count=8 consecutive=7 elapsed_s=6.799999999999997
- `scroll-to-core` keys=[] buttons=[] target=[0.5, 0.15] count=8 consecutive=7 elapsed_s=9.200000000000003
- `scroll-to-core` keys=[] buttons=[] target=[0.95, 0.3] count=3 consecutive=2 elapsed_s=5.200000000000003

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 30 / 27 / 2 / 0
Latency P50 / P95: 4.359156806953251 / 8.610833248007111 s; request interval P50 / P95: 9.85704993805848 / 19.161320294020697 s
Recommended / registered / executed scripts: 46 / 55 / 0

## off_line — gga-1:off_line

- Benchmark raw / normalized: 61.0 / 0.07810499359795134
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 31 / 23 / 8

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| restart-arrowup-87da40ae2396 | 22 | 22 | 0 | 0 | 0 | 22 / 22 |
| restart-arrowright-ef319b2d7c36 | 8 | 8 | 0 | 0 | 0 | 8 / 8 |
| cpu-keys-63779fc5954c | 17 | 17 | 0 | 0 | 0 | 17 / 17 |
| cpu-keys-9ae8860a1337 | 18 | 18 | 0 | 0 | 0 | 18 / 18 |
| cpu-keys-db20766a9d8a | 13 | 13 | 0 | 0 | 0 | 13 / 13 |
| restart-space-5b27ad65936b | 30 | 30 | 0 | 0 | 0 | 30 / 30 |
| cpu-keys-f74ef074e994 | 15 | 15 | 0 | 0 | 0 | 15 / 15 |
| cpu-keys-5dd4a69d33b5 | 20 | 20 | 0 | 0 | 0 | 20 / 20 |
| cpu-keys-5bd2143e7c80 | 11 | 11 | 0 | 0 | 0 | 11 / 11 |
| cpu-idle-a77f8b3e4821 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-967211a9c368 | 14 | 14 | 0 | 0 | 0 | 14 / 14 |
| restart-arrowdown-a647aa0dc2fe | 14 | 14 | 0 | 0 | 0 | 14 / 14 |
| restart-arrowleft-c19735d0c6ed | 16 | 16 | 0 | 0 | 0 | 16 / 16 |
| cpu-keys-60ad2e8680f4 | 14 | 14 | 0 | 0 | 0 | 14 / 14 |
| start-space-165039e8bac4 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 44 / 30 / 0 / 0
Latency P50 / P95: 0.5301645745057613 / 2.622249122010544 s; request interval P50 / P95: 7.208648854051717 / 9.983764437027276 s
Recommended / registered / executed scripts: 6 / 0 / 0
