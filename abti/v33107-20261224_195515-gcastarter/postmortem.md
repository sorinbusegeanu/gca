# Deterministic gameplay postmortem

Episodes: 4

## Benchmark scores

Benchmark scores come only from `evaluator.score` trace events. Gameplay score peaks and final readings are separate.

| Game | Repetitions with scores | Raw min / mean / max / SD | Normalized min / mean / max / SD |
|---|---:|---:|---:|
| asteroid_capitalist | 1 | 170.0000 / 170.0000 / 170.0000 / 0.0000 | 0.0295 / 0.0295 / 0.0295 / 0.0000 |
| blarglike | 1 | 2.0000 / 2.0000 / 2.0000 / 0.0000 | 0.0011 / 0.0011 / 0.0011 / 0.0000 |
| cavebots | 1 | 100.0000 / 100.0000 / 100.0000 / 0.0000 | 0.1667 / 0.1667 / 0.1667 / 0.0000 |
| off_line | 1 | 46.0000 / 46.0000 / 46.0000 / 0.0000 | 0.0589 / 0.0589 / 0.0589 / 0.0000 |

## Reference comparison

Decision: **inconclusive** — insufficient_comparable_measurements
Test: one-sided Welch t-test; alternative: `candidate < reference`; significance threshold: 0.05

| Reference | Reference version | Candidate version | Game | Repetitions (reference / candidate) | Means (reference / candidate) | SD (reference / candidate) | Difference | p-value | Decision |
|---|---|---|---|---:|---:|---:|---:|---:|---|

## asteroid_capitalist — gga-1:asteroid_capitalist

- Benchmark raw / normalized: 170.0 / 0.029513888888888888
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 5 / 0 / 5

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-01d93dc6c1a4 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-67d2d00f306c | 13 | 13 | 0 | 0 | 0 | 13 / 13 |
| aim-right-fire | 2 | 2 | 0 | 0 | 0 | 4 / 4 |
| cpu-idle-a77f8b3e4821 | 57 | 56 | 0 | 0 | 1 | 57 / 56 |
| cpu-keys-fab5fa0a69eb | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-e0b0290de225 | 15 | 15 | 0 | 0 | 0 | 15 / 15 |
| cpu-keys-3312c30d2cb9 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-a07d1ef64328 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-0f4d0e7a1642 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-38f430d16499 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-9ae8860a1337 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-b405e7bd9417 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-81cb5401ce80 | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-967211a9c368 | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-302d3d756707 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-17818b4cdbfb | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-60ad2e8680f4 | 14 | 14 | 0 | 0 | 0 | 14 / 14 |
| cpu-keys-5dd4a69d33b5 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-389211b43dac | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| aim-right-fire-hold-560712d47c | 1 | 0 | 0 | 0 | 1 | 1 / 0 |
| cpu-keys-f74ef074e994 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-a6cefd2124f0 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-c1b4df05961f | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-63779fc5954c | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| aim-center-fire | 2 | 2 | 0 | 0 | 0 | 4 / 4 |
| aim-left-fire-hold | 2 | 0 | 0 | 0 | 2 | 2 / 0 |
| aim-enemies-fire-long2 | 2 | 0 | 0 | 0 | 2 | 6 / 1 |
| cpu-keys-a49cf5cd95bd | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| aim-right-fire-852f51ec3e | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-b972b43a62a0 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-c59acf010781 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| aim-left-fire-hold-597dad6c21 | 2 | 0 | 0 | 0 | 2 | 2 / 0 |
| cpu-keys-48d81aec1d7b | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-44980bf9ca18 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-335a901aff28 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-db20766a9d8a | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-5bd2143e7c80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-c869fb265f03 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| aim-left-cluster-fire | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-5622c60d06d1 | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-f2003685377b | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| move-right-up-fire | 1 | 0 | 0 | 0 | 1 | 2 / 1 |
| restart-click-play-3e941f7a815d | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| restart-click-play-7ff8c5d8e5e3 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| aim-up-fire-hold-3c7d2a1e | 1 | 0 | 0 | 0 | 1 | 1 / 0 |
| start-click-play-2f9898b9f0e7 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

- `move-right-up-fire` keys=['ArrowRight', 'w'] buttons=[] target=[0.7, 0.5] count=2 consecutive=1 elapsed_s=0.3999999999999986
- `aim-left-cluster-fire` keys=[] buttons=['left'] target=[0.1, 0.45] count=3 consecutive=2 elapsed_s=0.8000000000000043
- `aim-right-fire-852f51ec3e` keys=[] buttons=['left'] target=[0.7, 0.3] count=3 consecutive=2 elapsed_s=0.7999999999999972
- `aim-center-fire` keys=[] buttons=['left'] target=[0.5, 0.4] count=3 consecutive=2 elapsed_s=0.7999999999999972
- `aim-center-fire` keys=[] buttons=['left'] target=[0.5, 0.4] count=3 consecutive=2 elapsed_s=1.0
- `aim-enemies-fire-long2` keys=[] buttons=['left'] target=[0.35, 0.45] count=4 consecutive=3 elapsed_s=2.3999999999999915
- `aim-left-fire-hold` keys=[] buttons=['left'] target=[0.15, 0.45] count=3 consecutive=2 elapsed_s=2.4000000000000057
- `aim-left-fire-hold` keys=[] buttons=['left'] target=[0.15, 0.45] count=3 consecutive=2 elapsed_s=2.5999999999999943
- `aim-right-fire-hold-560712d47c` keys=[] buttons=['left'] target=[0.85, 0.4] count=2 consecutive=1 elapsed_s=1.5999999999999943
- `aim-left-fire-hold-597dad6c21` keys=[] buttons=['left'] target=[0.1, 0.3] count=2 consecutive=1 elapsed_s=2.0

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 29 / 23 / 3 / 0
Latency P50 / P95: 5.358960617508274 / 5.964537636958994 s; request interval P50 / P95: 10.35080932249548 / 11.423655427061021 s
Recommended / registered / executed scripts: 31 / 27 / 0

## blarglike — gga-1:blarglike

- Benchmark raw / normalized: 2.0 / 0.0011098779134295228
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 0 / 1

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-63779fc5954c | 8 | 7 | 0 | 0 | 1 | 8 / 7 |
| cpu-keys-9ae8860a1337 | 20 | 20 | 0 | 0 | 0 | 20 / 20 |
| cpu-keys-60ad2e8680f4 | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-db20766a9d8a | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| nav-down-left-battery | 4 | 4 | 0 | 0 | 0 | 8 / 8 |
| cpu-keys-967211a9c368 | 8 | 8 | 0 | 0 | 0 | 8 / 8 |
| cpu-idle-a77f8b3e4821 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-f74ef074e994 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| restart-r-53c7a96669af | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| nav-down-to-battery | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| nav-down-right-stairs | 1 | 1 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-5dd4a69d33b5 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-5bd2143e7c80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| nav-up-right-flower | 3 | 3 | 0 | 0 | 0 | 6 / 6 |
| nav-up-left-battery | 1 | 1 | 0 | 0 | 0 | 2 / 2 |

### Repeated physical actions

- `nav-down-to-battery` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=5.0

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 35 / 33 / 0 / 0
Latency P50 / P95: 3.3037622784031555 / 5.5141822108998895 s; request interval P50 / P95: 11.204356570437085 / 15.785254943999462 s
Recommended / registered / executed scripts: 71 / 16 / 0

## cavebots — gga-1:cavebots

- Benchmark raw / normalized: 100.0 / 0.16666666666666666
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 2 / 0 / 2

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-5c6589ba9f42 | 10 | 10 | 0 | 0 | 0 | 10 / 10 |
| cpu-idle-a77f8b3e4821 | 90 | 90 | 0 | 0 | 0 | 90 / 90 |
| cpu-keys-60ad2e8680f4 | 25 | 25 | 0 | 0 | 0 | 25 / 25 |
| cpu-keys-5bd2143e7c80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-9c61682da732 | 8 | 8 | 0 | 0 | 0 | 8 / 8 |
| cpu-keys-9ae8860a1337 | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-db20766a9d8a | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-f74ef074e994 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-fab5fa0a69eb | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-c869fb265f03 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-63779fc5954c | 7 | 7 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-67d2d00f306c | 6 | 6 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-335a901aff28 | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-5dd4a69d33b5 | 4 | 3 | 0 | 0 | 1 | 4 / 3 |
| restart-click-play-d3794cd8b6dc | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-81cb5401ce80 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-967211a9c368 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| dig-above-tunnel-6d35fe9659 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-90b738bb6df7 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| dig-left-of-tunnel | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| restart-click-play-edefb9d1fd4c | 2 | 2 | 0 | 0 | 0 | 2 / 2 |
| dig-below-tunnel-0.65 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |
| restart-r-04d3c182e20c | 2 | 2 | 0 | 0 | 0 | 2 / 2 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 28 / 26 / 0 / 0
Latency P50 / P95: 4.1369738929206505 / 5.595525513985194 s; request interval P50 / P95: 10.821881128940731 / 15.465536478091963 s
Recommended / registered / executed scripts: 15 / 13 / 0

## off_line — gga-1:off_line

- Benchmark raw / normalized: 46.0 / 0.058898847631242
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 31 / 0 / 31

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|
| cpu-keys-f74ef074e994 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-idle-a77f8b3e4821 | 135 | 135 | 0 | 0 | 0 | 135 / 135 |
| restart-arrowleft-c19735d0c6ed | 20 | 20 | 0 | 0 | 0 | 20 / 20 |
| restart-arrowright-ef319b2d7c36 | 14 | 14 | 0 | 0 | 0 | 14 / 14 |
| restart-space-5b27ad65936b | 29 | 29 | 0 | 0 | 0 | 29 / 29 |
| restart-arrowup-87da40ae2396 | 20 | 20 | 0 | 0 | 0 | 20 / 20 |
| restart-arrowdown-a647aa0dc2fe | 11 | 10 | 0 | 0 | 1 | 11 / 10 |
| cpu-keys-9ae8860a1337 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-63779fc5954c | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-60ad2e8680f4 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-db20766a9d8a | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-5bd2143e7c80 | 3 | 3 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-5dd4a69d33b5 | 4 | 4 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-967211a9c368 | 5 | 5 | 0 | 0 | 0 | 5 / 5 |
| start-space-165039e8bac4 | 1 | 1 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / pending: 33 / 18 / 0 / 0
Latency P50 / P95: 0.5187124750809744 / 3.4988357350230217 s; request interval P50 / P95: 9.800070264551323 / 11.48809633194469 s
Recommended / registered / executed scripts: 0 / 0 / 0
