# Deterministic gameplay postmortem

Episodes: 12

## Benchmark scores

Benchmark scores come only from `evaluator.score` trace events. Gameplay score peaks and final readings are separate.

| Game | Repetitions with scores | Raw min / mean / max / SD | Normalized min / mean / max / SD |
|---|---:|---:|---:|
| asteroid_capitalist | 3 | 240.0000 / 263.3333 / 290.0000 / 20.5480 | 0.0434 / 0.0463 / 0.0503 / 0.0030 |
| blarglike | 3 | 1.0000 / 1.6667 / 2.0000 / 0.4714 | 0.0000 / 0.0007 / 0.0011 / 0.0005 |
| cavebots | 3 | 77.0000 / 96.6667 / 109.0000 / 14.0554 | 0.1283 / 0.1611 / 0.1817 / 0.0234 |
| off_line | 3 | 42.0000 / 50.0000 / 62.0000 / 8.6410 | 0.0538 / 0.0640 / 0.0794 / 0.0111 |

## Reference comparison

Decision: **inconclusive** — insufficient_comparable_measurements
Test: one-sided Welch t-test; alternative: `candidate < reference`; significance threshold: 0.05

| Reference | Reference version | Candidate version | Game | Repetitions (reference / candidate) | Means (reference / candidate) | SD (reference / candidate) | Difference | p-value | Decision |
|---|---|---|---|---:|---:|---:|---:|---:|---|

## asteroid_capitalist — gga-1:asteroid_capitalist

- Benchmark raw / normalized: 260.0 / 0.04513888888888889
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 0 / 1

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Partial | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|---:|
| cpu-click-1a1418380a36 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-7d913f8a47d2 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| restart-d-793c32f5643e | 49 | 48 | 0 | 0 | 0 | 1 | 49 / 48 |
| cpu-keys-0f4d0e7a1642 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-63779fc5954c | 3 | 3 | 0 | 0 | 0 | 0 | 3 / 3 |
| cpu-firekey-ac334dad7127 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-e7a6b1a4b0d8 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-ef90c9b33ef4 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-e0d839eee59e | 4 | 4 | 0 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-e0b0290de225 | 15 | 15 | 0 | 0 | 0 | 0 | 15 / 15 |
| cpu-click-a7cd31e645f4 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-fire-f7c23f45d82d | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-c1b4df05961f | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-81cb5401ce80 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-click-511782e89a46 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-0498628ea3c9 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-fire-2760c3f9c837 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| start-click-play-2f9898b9f0e7 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-967211a9c368 | 10 | 10 | 0 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-a07d1ef64328 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-fire-fae35c8d8632 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-92935f92d1d5 | 3 | 3 | 0 | 0 | 0 | 0 | 3 / 3 |
| cpu-firekey-d6d5f209e38c | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-772a5102a79c | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-c9bef3386178 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-ec54e7664e8f | 3 | 3 | 0 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-db20766a9d8a | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| cpu-firekey-547782cf5a6c | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| aim-enemies-right | 1 | 0 | 0 | 0 | 0 | 1 | 1 / 0 |
| cpu-firekey-d097c38b478f | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-fire-88ff33c7c076 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-c59acf010781 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-67d2d00f306c | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-62b15370b4fc | 3 | 3 | 0 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-01d93dc6c1a4 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-fab5fa0a69eb | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / invalidated / pending: 13 / 12 / 0 / 1 / 0
Scripts selected / dispatched / completed: 203 / 203 / 201; partial / in-progress / failed / interrupted: 0 / 1 / 0 / 0; completed CPU / strategic / recommendation-influenced: 151 / 0 / 6
Latency P50 / P95: 4.98073555494193 / 7.602230167016387 s; request interval P50 / P95: 5.459319547517225 / 7.933398662949912 s
Recommended / registered / executed scripts: 24 / 22 / 39

## blarglike — gga-1:blarglike

- Benchmark raw / normalized: 2.0 / 0.0011098779134295228
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 0 / 0 / 0

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Partial | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|---:|
| cpu-keys-f74ef074e994 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-63779fc5954c | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-9ae8860a1337 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| move-right-2 | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-to-flower1 | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-967211a9c368 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| move-down-left-repeat | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-down-3 | 2 | 2 | 0 | 0 | 0 | 0 | 6 / 6 |
| move-left-1-a1b2c3 | 1 | 0 | 0 | 0 | 1 | 0 | 2 / 1 |
| move-up-3 | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| move-left-3 | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| move-to-stairs | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-5bd2143e7c80 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-up-1 | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-right-3-fa60052c3a | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| move-left-2-down-1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| move-right-2-7915d0ed19 | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| move-right-up-to-flower | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| move-left-2 | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |

### Repeated physical actions

- `move-down-3` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=1.4000000000000021
- `move-to-stairs` keys=['ArrowLeft'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.1999999999999993
- `move-down-3` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.400000000000002
- `move-right-2` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.6000000000000014
- `move-left-3` keys=['ArrowLeft'] buttons=[] target=None count=3 consecutive=2 elapsed_s=2.5999999999999943
- `move-up-3` keys=['ArrowUp'] buttons=[] target=None count=3 consecutive=2 elapsed_s=2.6000000000000014
- `move-right-up-to-flower` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.0
- `move-right-up-to-flower` keys=['ArrowUp'] buttons=[] target=None count=2 consecutive=1 elapsed_s=1.5999999999999943
- `move-right-2-7915d0ed19` keys=['ArrowRight'] buttons=[] target=None count=4 consecutive=3 elapsed_s=7.799999999999997
- `move-up-1` keys=['ArrowUp'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.1999999999999886
- `move-left-2-down-1` keys=['ArrowLeft'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.200000000000003
- `move-left-2-down-1` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.3999999999999915
- `move-left-2` keys=['ArrowLeft'] buttons=[] target=None count=4 consecutive=3 elapsed_s=9.799999999999997
- `move-right-3-fa60052c3a` keys=['ArrowRight'] buttons=[] target=None count=4 consecutive=3 elapsed_s=7.200000000000003

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / invalidated / pending: 28 / 27 / 1 / 0 / 0
Scripts selected / dispatched / completed: 33 / 33 / 32; partial / in-progress / failed / interrupted: 0 / 1 / 0 / 0; completed CPU / strategic / recommendation-influenced: 18 / 14 / 4
Latency P50 / P95: 3.8680295690428466 / 4.3945030809845775 s; request interval P50 / P95: 5.6405981089919806 / 8.203606683993712 s
Recommended / registered / executed scripts: 41 / 35 / 21

## cavebots — gga-1:cavebots

- Benchmark raw / normalized: 104.0 / 0.17333333333333334
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 0 / 1

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Partial | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|---:|
| cpu-click-b4b8ba65072c | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-873e5eafc76e | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-8c279005085f | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-99a549f61505 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-00a21aa847ac | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-click-a123052cec20 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-054a7f464ee3 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-03385e2d2c00 | 3 | 3 | 0 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-db20766a9d8a | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-90b738bb6df7 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-5f5de4bbd4d9 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-967211a9c368 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| cpu-click-4a394fc30004 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-click-1037d1d20853 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-click-46f0f5839a95 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-click-d5cc3f155439 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-click-5adca2af703f | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-idle-a77f8b3e4821 | 4 | 4 | 0 | 0 | 0 | 0 | 4 / 4 |
| restart-click-play-d3794cd8b6dc | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-click-f72c1b0e8088 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| restart-r-04d3c182e20c | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / invalidated / pending: 19 / 17 / 1 / 1 / 0
Scripts selected / dispatched / completed: 72 / 72 / 72; partial / in-progress / failed / interrupted: 0 / 0 / 0 / 0; completed CPU / strategic / recommendation-influenced: 69 / 0 / 4
Latency P50 / P95: 4.671889947028831 / 5.947788188001141 s; request interval P50 / P95: 7.038015645986889 / 9.963144034030847 s
Recommended / registered / executed scripts: 28 / 38 / 22

## off_line — gga-1:off_line

- Benchmark raw / normalized: 42.0 / 0.05377720870678617
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 0 / 1

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Partial | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|---:|
| cpu-keys-967211a9c368 | 21 | 20 | 0 | 0 | 0 | 1 | 21 / 20 |
| cpu-keys-5bd2143e7c80 | 19 | 19 | 0 | 0 | 0 | 0 | 19 / 19 |
| cpu-keys-60ad2e8680f4 | 21 | 21 | 0 | 0 | 0 | 0 | 21 / 21 |
| cpu-keys-5dd4a69d33b5 | 20 | 20 | 0 | 0 | 0 | 0 | 20 / 20 |
| cpu-keys-f74ef074e994 | 23 | 23 | 0 | 0 | 0 | 0 | 23 / 23 |
| cpu-keys-63779fc5954c | 19 | 19 | 0 | 0 | 0 | 0 | 19 / 19 |
| cpu-keys-9ae8860a1337 | 20 | 20 | 0 | 0 | 0 | 0 | 20 / 20 |
| start-space-165039e8bac4 | 21 | 21 | 0 | 0 | 0 | 0 | 21 / 21 |
| cpu-keys-db20766a9d8a | 20 | 20 | 0 | 0 | 0 | 0 | 20 / 20 |
| cpu-idle-a77f8b3e4821 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / invalidated / pending: 15 / 1 / 1 / 13 / 0
Scripts selected / dispatched / completed: 185 / 185 / 184; partial / in-progress / failed / interrupted: 0 / 0 / 0 / 0; completed CPU / strategic / recommendation-influenced: 163 / 0 / 1
Latency P50 / P95: 2.5556364209624007 / 3.684160036034882 s; request interval P50 / P95: 6.089392050052993 / 19.231471635983326 s
Recommended / registered / executed scripts: 1 / 0 / 9

## asteroid_capitalist — gga-1:asteroid_capitalist

- Benchmark raw / normalized: 240.0 / 0.043402777777777776
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 0 / 1

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Partial | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|---:|
| cpu-firekey-ac334dad7127 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-c9bef3386178 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-62b15370b4fc | 3 | 3 | 0 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-c1b4df05961f | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-967211a9c368 | 13 | 13 | 0 | 0 | 0 | 0 | 13 / 13 |
| cpu-keys-f74ef074e994 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-335a901aff28 | 4 | 4 | 0 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-e0b0290de225 | 30 | 30 | 0 | 0 | 0 | 0 | 30 / 30 |
| cpu-click-d5cc3f155439 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-07699405de06 | 4 | 3 | 0 | 0 | 0 | 1 | 4 / 3 |
| cpu-click-a123052cec20 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-b09824ed2dec | 4 | 4 | 0 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-f2003685377b | 3 | 3 | 0 | 0 | 0 | 0 | 3 / 3 |
| cpu-firekey-e0d839eee59e | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-fire-16d6a7a93f57 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-8fa558513cf2 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-60ad2e8680f4 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-1a1418380a36 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-74615bc8619a | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-38f430d16499 | 10 | 10 | 0 | 0 | 0 | 0 | 10 / 10 |
| cpu-firekey-093da8824ac0 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-fire-2b1f2caa1d38 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-2a25e77a3119 | 4 | 4 | 0 | 0 | 0 | 0 | 4 / 4 |
| cpu-fire-2760c3f9c837 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-c869fb265f03 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-81cb5401ce80 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-44980bf9ca18 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-67d2d00f306c | 4 | 4 | 0 | 0 | 0 | 0 | 4 / 4 |
| cpu-firekey-4d9fe0859878 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-5d26b9b18e59 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-fire-45b914f57b24 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-3a845853297f | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-f07b0c543ea1 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-fire-fae35c8d8632 | 4 | 4 | 0 | 0 | 0 | 0 | 4 / 4 |
| cpu-fire-ecbfe04897e2 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| cpu-firekey-3e7d9f51e494 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-f569cb9f91ba | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-db20766a9d8a | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-63779fc5954c | 3 | 3 | 0 | 0 | 0 | 0 | 3 / 3 |
| cpu-firekey-772a5102a79c | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-68889bd8ae4b | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| start-click-play-2f9898b9f0e7 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-389211b43dac | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-01d93dc6c1a4 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / invalidated / pending: 20 / 18 / 1 / 1 / 0
Scripts selected / dispatched / completed: 225 / 225 / 224; partial / in-progress / failed / interrupted: 0 / 0 / 0 / 0; completed CPU / strategic / recommendation-influenced: 222 / 0 / 12
Latency P50 / P95: 5.090292772976682 / 6.538804849027656 s; request interval P50 / P95: 5.977287564077415 / 7.685685024014674 s
Recommended / registered / executed scripts: 37 / 33 / 55

## blarglike — gga-1:blarglike

- Benchmark raw / normalized: 2.0 / 0.0011098779134295228
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 0 / 0 / 0

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Partial | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|---:|
| cpu-keys-9ae8860a1337 | 6 | 6 | 0 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-f74ef074e994 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| move-up-2-107f7951dd | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-63779fc5954c | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| move-right-2-stairs | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-967211a9c368 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| move-left-1-68360c7379 | 1 | 0 | 0 | 0 | 0 | 1 | 3 / 0 |
| move-left-1 | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-down-left-4 | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| move-up-1 | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-right-3 | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| move-down-left-3 | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| move-right-to-flower | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-right-4 | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| collect-flower-and-stairs | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| move-up-2 | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-left-2-fe805a3c59 | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| move-right-2 | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-left-2 | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-5bd2143e7c80 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| move-down-2 | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-left-down-3 | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| move-down-2-c9039b4dd8 | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |

### Repeated physical actions

- `move-right-4` keys=['ArrowRight'] buttons=[] target=None count=4 consecutive=3 elapsed_s=3.8000000000000043
- `move-right-3` keys=['ArrowRight'] buttons=[] target=None count=3 consecutive=2 elapsed_s=2.3999999999999986
- `move-right-2` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.3999999999999986
- `move-right-2-stairs` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.200000000000003
- `move-down-2` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=4.199999999999989
- `move-up-2` keys=['ArrowUp'] buttons=[] target=None count=2 consecutive=1 elapsed_s=3.4000000000000057
- `move-up-2-107f7951dd` keys=['ArrowUp'] buttons=[] target=None count=2 consecutive=1 elapsed_s=5.799999999999997
- `move-left-2` keys=['ArrowLeft'] buttons=[] target=None count=2 consecutive=1 elapsed_s=4.0
- `move-down-2-c9039b4dd8` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=4.599999999999994
- `move-left-2-fe805a3c59` keys=['ArrowLeft'] buttons=[] target=None count=2 consecutive=1 elapsed_s=5.3999999999999915

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / invalidated / pending: 26 / 26 / 0 / 0 / 0
Scripts selected / dispatched / completed: 36 / 36 / 35; partial / in-progress / failed / interrupted: 0 / 1 / 0 / 0; completed CPU / strategic / recommendation-influenced: 18 / 17 / 2
Latency P50 / P95: 3.386069522413891 / 4.912444596993737 s; request interval P50 / P95: 6.08968726801686 / 8.069494829978794 s
Recommended / registered / executed scripts: 36 / 22 / 23

## cavebots — gga-1:cavebots

- Benchmark raw / normalized: 77.0 / 0.12833333333333333
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 1 / 0

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Partial | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|---:|
| cpu-click-eca17902bed3 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| restart-arrowup-87da40ae2396 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| restart-e-62af616534ef | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-click-d05d29bb9996 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| restart-arrowdown-a647aa0dc2fe | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-click-46f0f5839a95 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-click-00a21aa847ac | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-a123052cec20 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| dig-below-core-7a6798100c | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| restart-click-play-d3794cd8b6dc | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| cpu-idle-a77f8b3e4821 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-click-1a1418380a36 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| dig-left-of-core-d13c2f7f8c | 3 | 3 | 0 | 0 | 0 | 0 | 3 / 3 |
| cpu-click-d5cc3f155439 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| dig-right-of-core-e2f3g4 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| restart-q-adb9dda22316 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| dig-above-core | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-click-f72c1b0e8088 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| cpu-click-084ba08a9e15 | 1 | 0 | 0 | 0 | 0 | 1 | 1 / 0 |
| cpu-click-6b0f44245236 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| restart-r-04d3c182e20c | 3 | 3 | 0 | 0 | 0 | 0 | 3 / 3 |
| cpu-click-03385e2d2c00 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-db20766a9d8a | 3 | 3 | 0 | 0 | 0 | 0 | 3 / 3 |
| restart-arrowright-ef319b2d7c36 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-967211a9c368 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| dig-below-core | 2 | 2 | 0 | 0 | 0 | 0 | 4 / 4 |
| restart-click-play-edefb9d1fd4c | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| dig-right-of-core | 1 | 0 | 0 | 0 | 1 | 0 | 2 / 1 |

### Repeated physical actions

- `dig-below-core` keys=[] buttons=['left'] target=[0.47, 0.62] count=2 consecutive=1 elapsed_s=2.6000000000000014

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / invalidated / pending: 19 / 16 / 1 / 2 / 0
Scripts selected / dispatched / completed: 59 / 59 / 57; partial / in-progress / failed / interrupted: 0 / 2 / 0 / 0; completed CPU / strategic / recommendation-influenced: 33 / 9 / 3
Latency P50 / P95: 4.067754867952317 / 5.159702459000982 s; request interval P50 / P95: 6.795034209499136 / 10.35704194905702 s
Recommended / registered / executed scripts: 27 / 31 / 20

## off_line — gga-1:off_line

- Benchmark raw / normalized: 46.0 / 0.058898847631242
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 0 / 1

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Partial | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|---:|
| cpu-keys-f74ef074e994 | 21 | 21 | 0 | 0 | 0 | 0 | 21 / 21 |
| cpu-keys-db20766a9d8a | 18 | 18 | 0 | 0 | 0 | 0 | 18 / 18 |
| cpu-keys-5dd4a69d33b5 | 23 | 23 | 0 | 0 | 0 | 0 | 23 / 23 |
| cpu-keys-9ae8860a1337 | 20 | 20 | 0 | 0 | 0 | 0 | 20 / 20 |
| cpu-keys-63779fc5954c | 23 | 23 | 0 | 0 | 0 | 0 | 23 / 23 |
| cpu-keys-967211a9c368 | 20 | 20 | 0 | 0 | 0 | 0 | 20 / 20 |
| start-space-165039e8bac4 | 20 | 20 | 0 | 0 | 0 | 0 | 20 / 20 |
| cpu-keys-60ad2e8680f4 | 19 | 19 | 0 | 0 | 0 | 0 | 19 / 19 |
| cpu-keys-5bd2143e7c80 | 19 | 18 | 0 | 0 | 0 | 1 | 19 / 18 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / invalidated / pending: 12 / 0 / 1 / 11 / 0
Scripts selected / dispatched / completed: 183 / 183 / 182; partial / in-progress / failed / interrupted: 0 / 1 / 0 / 0; completed CPU / strategic / recommendation-influenced: 162 / 0 / 0
Latency P50 / P95: 2.883490807027556 / 3.870186834014021 s; request interval P50 / P95: 7.806421844987199 / 19.404301877017133 s
Recommended / registered / executed scripts: 0 / 0 / 8

## asteroid_capitalist — gga-1:asteroid_capitalist

- Benchmark raw / normalized: 290.0 / 0.050347222222222224
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 0 / 1

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Partial | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|---:|
| cpu-firekey-d6d5f209e38c | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-db20766a9d8a | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-60ad2e8680f4 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-38f430d16499 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-0354f8884c88 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-fire-2760c3f9c837 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| restart-arrowdown-a647aa0dc2fe | 37 | 36 | 0 | 0 | 0 | 1 | 37 / 36 |
| cpu-click-091175f2c67e | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-967211a9c368 | 7 | 7 | 0 | 0 | 0 | 0 | 7 / 7 |
| cpu-keys-67d2d00f306c | 7 | 7 | 0 | 0 | 0 | 0 | 7 / 7 |
| cpu-click-23bc049fffd1 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-ac334dad7127 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-fire-88ff33c7c076 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-daa1ca2e9c87 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-d3e829536726 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-ec54e7664e8f | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-f569cb9f91ba | 4 | 4 | 0 | 0 | 0 | 0 | 4 / 4 |
| cpu-firekey-772a5102a79c | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-e0b0290de225 | 4 | 4 | 0 | 0 | 0 | 0 | 4 / 4 |
| cpu-click-873e5eafc76e | 4 | 4 | 0 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-389211b43dac | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-ef90c9b33ef4 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| cpu-firekey-62b15370b4fc | 3 | 3 | 0 | 0 | 0 | 0 | 3 / 3 |
| cpu-click-e7a6b1a4b0d8 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-92935f92d1d5 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-01d93dc6c1a4 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-fire-16d6a7a93f57 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-firekey-1a196cca51cd | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-1a1418380a36 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-f2003685377b | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-0f4d0e7a1642 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| restart-click-play-60bb1b191e01 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| start-click-play-2f9898b9f0e7 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / invalidated / pending: 11 / 10 / 0 / 1 / 0
Scripts selected / dispatched / completed: 171 / 171 / 170; partial / in-progress / failed / interrupted: 0 / 0 / 0 / 0; completed CPU / strategic / recommendation-influenced: 132 / 0 / 4
Latency P50 / P95: 5.324526170967147 / 9.973745706956834 s; request interval P50 / P95: 5.987051718519069 / 10.300838889088482 s
Recommended / registered / executed scripts: 24 / 26 / 34

## blarglike — gga-1:blarglike

- Benchmark raw / normalized: 1.0 / 0.0
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 0 / 0 / 0

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Partial | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|---:|
| cpu-keys-967211a9c368 | 6 | 6 | 0 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-9ae8860a1337 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| move-right-2x | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| move-right | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-f74ef074e994 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| move-down | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-down-right | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-down-right-seq | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| move-up-right-seq | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-up-right-be3338b390 | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| move-down-2x | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| move-up-right | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-right-seq | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-right-down-seq | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| move-up-left | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| move-up-left-seq | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-down-seq | 1 | 0 | 0 | 0 | 1 | 0 | 4 / 1 |
| move-down-left | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| move-left | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move-up | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-keys-63779fc5954c | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| move-down-left-2 | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |

### Repeated physical actions

- `move-right-seq` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=3.0
- `move-right-2x` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=5.3999999999999915
- `move-down-2x` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=3.3999999999999915

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / invalidated / pending: 26 / 25 / 1 / 0 / 0
Scripts selected / dispatched / completed: 35 / 35 / 34; partial / in-progress / failed / interrupted: 0 / 1 / 0 / 0; completed CPU / strategic / recommendation-influenced: 17 / 17 / 1
Latency P50 / P95: 4.029423104017042 / 4.600309662986547 s; request interval P50 / P95: 6.396306526963599 / 8.64020849193912 s
Recommended / registered / executed scripts: 45 / 27 / 22

## cavebots — gga-1:cavebots

- Benchmark raw / normalized: 109.0 / 0.18166666666666667
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 0 / 1

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Partial | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|---:|
| cpu-click-f72c1b0e8088 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-db20766a9d8a | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| dig-above-core | 13 | 13 | 0 | 0 | 0 | 0 | 13 / 13 |
| cpu-click-0e4fb7c04bbd | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| dig-below-core | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-idle-a77f8b3e4821 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-click-a123052cec20 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-1bf5cef4e3db | 4 | 4 | 0 | 0 | 0 | 0 | 4 / 4 |
| dig-below-core-482a42bfef | 6 | 3 | 0 | 0 | 3 | 0 | 12 / 9 |
| cpu-click-5d26b9b18e59 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-click-2539831aa84c | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-click-46f0f5839a95 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| cpu-click-daa1ca2e9c87 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-90b738bb6df7 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-click-7d913f8a47d2 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| restart-click-play-d3794cd8b6dc | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| restart-r-04d3c182e20c | 1 | 0 | 0 | 0 | 0 | 1 | 1 / 0 |
| cpu-keys-9c61682da732 | 10 | 10 | 0 | 0 | 0 | 0 | 10 / 10 |
| cpu-keys-967211a9c368 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| move-core-left | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| cpu-click-d5cc3f155439 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| cpu-click-5adca2af703f | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

- `dig-below-core-482a42bfef` keys=[] buttons=['left'] target=[0.35, 0.55] count=3 consecutive=2 elapsed_s=9.399999999999999
- `dig-below-core-482a42bfef` keys=[] buttons=['left'] target=[0.35, 0.55] count=2 consecutive=1 elapsed_s=4.0

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / invalidated / pending: 20 / 19 / 1 / 0 / 0
Scripts selected / dispatched / completed: 75 / 75 / 71; partial / in-progress / failed / interrupted: 0 / 3 / 0 / 0; completed CPU / strategic / recommendation-influenced: 48 / 22 / 14
Latency P50 / P95: 4.230402863002382 / 5.401712601073086 s; request interval P50 / P95: 5.88459138199687 / 9.39455601805821 s
Recommended / registered / executed scripts: 38 / 36 / 32

## off_line — gga-1:off_line

- Benchmark raw / normalized: 62.0 / 0.0793854033290653
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 0 / 1

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Partial | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|---:|
| cpu-keys-9ae8860a1337 | 19 | 18 | 0 | 0 | 0 | 1 | 19 / 18 |
| start-space-165039e8bac4 | 20 | 20 | 0 | 0 | 0 | 0 | 20 / 20 |
| cpu-keys-60ad2e8680f4 | 19 | 19 | 0 | 0 | 0 | 0 | 19 / 19 |
| cpu-keys-5dd4a69d33b5 | 20 | 20 | 0 | 0 | 0 | 0 | 20 / 20 |
| cpu-keys-63779fc5954c | 19 | 19 | 0 | 0 | 0 | 0 | 19 / 19 |
| cpu-keys-db20766a9d8a | 19 | 19 | 0 | 0 | 0 | 0 | 19 / 19 |
| cpu-keys-f74ef074e994 | 23 | 23 | 0 | 0 | 0 | 0 | 23 / 23 |
| cpu-keys-967211a9c368 | 20 | 20 | 0 | 0 | 0 | 0 | 20 / 20 |
| cpu-keys-5bd2143e7c80 | 22 | 22 | 0 | 0 | 0 | 0 | 22 / 22 |
| cpu-idle-a77f8b3e4821 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |

### Repeated physical actions

No repeated physical action sequence was measured.

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / invalidated / pending: 16 / 1 / 1 / 14 / 0
Scripts selected / dispatched / completed: 182 / 182 / 181; partial / in-progress / failed / interrupted: 0 / 1 / 0 / 0; completed CPU / strategic / recommendation-influenced: 161 / 0 / 1
Latency P50 / P95: 2.7060938559588976 / 4.092336099012755 s; request interval P50 / P95: 6.0724900889908895 / 13.086713172029704 s
Recommended / registered / executed scripts: 1 / 0 / 9
