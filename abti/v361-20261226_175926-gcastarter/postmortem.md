# Deterministic gameplay postmortem

Episodes: 1

## Benchmark scores

Benchmark scores come only from `evaluator.score` trace events. Gameplay score peaks and final readings are separate.

| Game | Repetitions with scores | Raw min / mean / max / SD | Normalized min / mean / max / SD |
|---|---:|---:|---:|
| blarglike | 1 | 4.0000 / 4.0000 / 4.0000 / 0.0000 | 0.0033 / 0.0033 / 0.0033 / 0.0000 |

## Reference comparison

Decision: **inconclusive** — insufficient_comparable_measurements
Test: one-sided Welch t-test; alternative: `candidate < reference`; significance threshold: 0.05

| Reference | Reference version | Candidate version | Game | Repetitions (reference / candidate) | Means (reference / candidate) | SD (reference / candidate) | Difference | p-value | Decision |
|---|---|---|---|---:|---:|---:|---:|---:|---|

## blarglike — gga-1:blarglike

- Benchmark raw / normalized: 4.0 / 0.003329633740288568
- Peak / final gameplay score: None / None
- Recovery attempts / confirmed / unconfirmed: 1 / 1 / 0

### Indicators

| Indicator | Initial | Final | Minimum | Maximum | Changes |
|---|---:|---:|---:|---:|---:|

### Script execution

| Script | Invocations | Completed | Failed | Interrupted | Partial | Incomplete | Requested / confirmed steps |
|---|---:|---:|---:|---:|---:|---:|---:|
| move_left_2 | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| move_up_2 | 2 | 2 | 0 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-9ae8860a1337 | 8 | 8 | 0 | 0 | 0 | 0 | 8 / 8 |
| cpu-keys-63779fc5954c | 3 | 3 | 0 | 0 | 0 | 0 | 3 / 3 |
| cpu-keys-60ad2e8680f4 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| cpu-keys-f74ef074e994 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| cpu-keys-5bd2143e7c80 | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| move_left_3 | 2 | 2 | 0 | 0 | 0 | 0 | 6 / 6 |
| cpu-keys-967211a9c368 | 5 | 5 | 0 | 0 | 0 | 0 | 5 / 5 |
| move_down_4-817372fca3 | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| restart-r-04d3c182e20c | 2 | 2 | 0 | 0 | 0 | 0 | 2 / 2 |
| move_left_4 | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| move_down_2 | 5 | 4 | 0 | 0 | 1 | 0 | 10 / 9 |
| move_down_left_path | 3 | 2 | 0 | 0 | 1 | 0 | 12 / 9 |
| cpu-keys-5dd4a69d33b5 | 3 | 3 | 0 | 0 | 0 | 0 | 3 / 3 |
| move_right_up_2 | 3 | 2 | 0 | 0 | 1 | 0 | 6 / 5 |
| nav_player_to_battery | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| cpu-keys-db20766a9d8a | 3 | 3 | 0 | 0 | 0 | 0 | 3 / 3 |
| move_down_1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| nav_player_to_stairs | 1 | 0 | 0 | 0 | 0 | 1 | 4 / 0 |
| move_to_stairs | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| grab_battery_near | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| move_down_3 | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| move_up_2-107f7951dd | 1 | 0 | 0 | 0 | 1 | 0 | 4 / 3 |
| move_right_to_stairs | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| move_down_4 | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| move_right_2 | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| nav_player_to_flower | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |

### Repeated physical actions

- `move_down_2` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=1.200000000000001
- `move_down_4` keys=['ArrowDown'] buttons=[] target=None count=4 consecutive=3 elapsed_s=3.599999999999998
- `move_down_3` keys=['ArrowDown'] buttons=[] target=None count=3 consecutive=2 elapsed_s=2.6000000000000014
- `move_left_4` keys=['ArrowLeft'] buttons=[] target=None count=4 consecutive=3 elapsed_s=3.0
- `move_left_2` keys=['ArrowLeft'] buttons=[] target=None count=2 consecutive=1 elapsed_s=1.6000000000000014
- `move_down_left_path` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.8000000000000043
- `move_right_2` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.0
- `move_up_2` keys=['ArrowUp'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.0
- `move_up_2` keys=['ArrowUp'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.3999999999999986
- `move_left_3` keys=['ArrowLeft'] buttons=[] target=None count=3 consecutive=2 elapsed_s=3.6000000000000085
- `move_left_3` keys=['ArrowLeft'] buttons=[] target=None count=3 consecutive=2 elapsed_s=4.799999999999997
- `move_down_2` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.3999999999999915
- `move_down_2` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.4000000000000057
- `move_down_2` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=2.4000000000000057
- `nav_player_to_flower` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=6.199999999999989
- `nav_player_to_flower` keys=['ArrowRight'] buttons=[] target=None count=4 consecutive=3 elapsed_s=8.399999999999977
- `nav_player_to_flower` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=4.0
- `move_down_1` keys=['ArrowDown'] buttons=[] target=None count=2 consecutive=1 elapsed_s=4.199999999999989
- `move_to_stairs` keys=['ArrowDown'] buttons=[] target=None count=4 consecutive=3 elapsed_s=9.200000000000017
- `move_to_stairs` keys=['ArrowLeft'] buttons=[] target=None count=2 consecutive=1 elapsed_s=4.400000000000006
- `move_down_4-817372fca3` keys=['ArrowDown'] buttons=[] target=None count=8 consecutive=7 elapsed_s=14.400000000000034
- `nav_player_to_battery` keys=['ArrowDown'] buttons=[] target=None count=4 consecutive=3 elapsed_s=10.199999999999989
- `nav_player_to_battery` keys=['ArrowLeft'] buttons=[] target=None count=4 consecutive=3 elapsed_s=10.600000000000023
- `move_right_to_stairs` keys=['ArrowRight'] buttons=[] target=None count=2 consecutive=1 elapsed_s=5.0

### OCR messages

No OCR messages were measured.

### Strategic requests

Submitted / completed / failed / invalidated / pending: 57 / 54 / 0 / 2 / 1
Scripts selected / dispatched / completed: 61 / 61 / 56; partial / in-progress / failed / interrupted: 0 / 4 / 0 / 0; completed CPU / strategic / recommendation-influenced: 30 / 24 / 14
Latency P50 / P95: 3.6023443719604984 / 4.774037522030994 s; request interval P50 / P95: 6.676609476504382 / 12.159648554050364 s
Recommended / registered / executed scripts: 76 / 29 / 38
