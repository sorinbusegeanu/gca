# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9` / `ablation_02`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `241497c8804c39e1ec050f65d0ebb6614dee9089`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 140.0 | 0.024305555555555556 | 300.0 | 28 | 0 | 0 |
| blarglike | complete | 3.0 | 0.0022197558268590455 | 300.0 | 19 | 0 | 0 |
| cavebots | complete | 132.0 | 0.22 | 300.0 | 25 | 0 | 0 |
| off_line | complete | 82.0 | 0.10499359795134443 | 300.0 | 31 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.08787972733343975 | 0.08787972733343975 | 0.08787972733343975 | 0.08787972733343975 | None |
| asteroid_capitalist | raw_score | 1 | 140.0 | 140.0 | 140.0 | 140.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.024305555555555556 | 0.024305555555555556 | 0.024305555555555556 | 0.024305555555555556 | None |
| blarglike | raw_score | 1 | 3.0 | 3.0 | 3.0 | 3.0 | None |
| blarglike | normalized_score | 1 | 0.0022197558268590455 | 0.0022197558268590455 | 0.0022197558268590455 | 0.0022197558268590455 | None |
| cavebots | raw_score | 1 | 132.0 | 132.0 | 132.0 | 132.0 | None |
| cavebots | normalized_score | 1 | 0.22 | 0.22 | 0.22 | 0.22 | None |
| off_line | raw_score | 1 | 82.0 | 82.0 | 82.0 | 82.0 | None |
| off_line | normalized_score | 1 | 0.10499359795134443 | 0.10499359795134443 | 0.10499359795134443 | 0.10499359795134443 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"active": 275.7996, "uncertain": 23.799500000000002}`
- lifecycle_state_percent: `{"active": 92.06, "uncertain": 7.94}`
- lifecycle_transitions: `2`
- active_gameplay_s: `275.7996`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `24.001`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `2`
- score_resets: `[{"from": 30.0, "time_s": 198.297, "to": 0.0}, {"from": 140.0, "time_s": 263.066, "to": 0.0}]`
- score_gained_per_active_second: `0.39884031738987297`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1787`
- held_input_control_s: `19.511294000000014`
- dispatch_rate_hz: `5.964637410459511`
- dispatched_actions: `623`
- completed_actions: `623`
- cancelled_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3999000000000001, "uncertain": 298.1996}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3999000000000001`
- longest_lifecycle_without_input_s: `0.9998`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `6`
- score_resets: `[{"from": 3.0, "time_s": 40.315, "to": 0.0}, {"from": 1.0, "time_s": 73.588, "to": 0.0}, {"from": 1.0, "time_s": 121.111, "to": 0.0}, {"from": 1.0, "time_s": 193.857, "to": 0.0}, {"from": 1.0, "time_s": 218.054, "to": 0.0}, {"from": 1.0, "time_s": 285.698, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1515`
- held_input_control_s: `45.59405200000025`
- dispatch_rate_hz: `5.056750762267628`
- dispatched_actions: `756`
- completed_actions: `762`
- cancelled_actions: `4`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"active": 272.6004, "title": 13.005599999999985, "uncertain": 13.994200000000008}`
- lifecycle_state_percent: `{"active": 90.99, "title": 4.34, "uncertain": 4.67}`
- lifecycle_transitions: `28`
- active_gameplay_s: `272.6004`
- lifecycle_owned_s: `12.204299999999987`
- longest_lifecycle_without_input_s: `0.801099999999991`
- cpu_suppressed_by_lifecycle: `9`
- recovery: `{"confirmed_lifecycle_dispatches": 9, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 2, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [1.3369039969402365, 0.14630338310962543], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 9, "successful_transitions": 2}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `4.4008`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 132.0, "time_s": 238.318, "to": 0.0}]`
- score_gained_per_active_second: `0.22377076482646396`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1127`
- held_input_control_s: `132.17315199999993`
- dispatch_rate_hz: `3.761679731855987`
- dispatched_actions: `469`
- completed_actions: `473`
- cancelled_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"active": 160.60500000000013, "recovery_exhausted": 67.7998, "title": 71.19599999999988}`
- lifecycle_state_percent: `{"active": 53.61, "recovery_exhausted": 22.63, "title": 23.76}`
- lifecycle_transitions: `98`
- active_gameplay_s: `160.60500000000013`
- lifecycle_owned_s: `68.19839999999988`
- longest_lifecycle_without_input_s: `1.2018000000000058`
- cpu_suppressed_by_lifecycle: `74`
- recovery: `{"confirmed_lifecycle_dispatches": 75, "failed_lifecycle_dispatches": 1, "ownership_timeouts": 1, "recovery_exhaustions": 12, "recovery_failures": 12, "recovery_latency_s": [0.9461980817723088, 0.1456195903592743, 0.143153804121539, 0.1459503048681654, 0.14398911141324788, 0.16066436015535146, 0.16276708053192124, 0.16247954324353486, 0.16120741213671863, 0.16261111031053588, 0.15871844079811126, 0.15860076836543158, 0.1579359486931935, 0.15736232115887105, 0.1606518846238032, 0.16034952056361362, 0.1617279557394795, 0.15904914069687948, 0.16126874776091427, 0.15958778018830344, 0.16057996510062367, 0.15752817736938596, 0.1602722890675068, 0.15988971042679623, 0.15910385141614825, 0.1555782442446798, 0.15968765545403585, 0.15888798999367282, 0.1591769661172293, 0.15698959946166724, 0.15629758656723425, 0.15486236294964328, 0.15756820631213486, 0.156309004931245, 0.1578517871676013, 0.15280865330714732, 0.15628089109668508], "recovery_program_attempts": 1, "restart_attempts": 0, "start_attempts": 75, "successful_transitions": 37}`
- recognized_signatures: `87`
- action_rejections: `0`
- time_to_first_active_s: `110.8022`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `37`
- score_resets: `[{"from": 32.0, "time_s": 8.02, "to": 0.0}, {"from": 32.0, "time_s": 16.034, "to": 2.0}, {"from": 32.0, "time_s": 24.047, "to": 3.0}, {"from": 53.0, "time_s": 35.069, "to": 3.0}, {"from": 25.0, "time_s": 40.078, "to": 1.0}, {"from": 25.0, "time_s": 65.125, "to": 3.0}, {"from": 34.0, "time_s": 74.14, "to": 1.0}, {"from": 25.0, "time_s": 80.151, "to": 5.0}, {"from": 25.0, "time_s": 98.184, "to": 5.0}, {"from": 8.0, "time_s": 102.19, "to": 4.0}, {"from": 26.0, "time_s": 109.209, "to": 4.0}, {"from": 18.0, "time_s": 113.216, "to": 1.0}, {"from": 26.0, "time_s": 121.231, "to": 2.0}, {"from": 9.0, "time_s": 125.238, "to": 5.0}, {"from": 10.0, "time_s": 128.244, "to": 0.0}, {"from": 3.0, "time_s": 132.253, "to": 1.0}, {"from": 3.0, "time_s": 141.269, "to": 0.0}, {"from": 55.0, "time_s": 153.291, "to": 1.0}, {"from": 10.0, "time_s": 164.311, "to": 0.0}, {"from": 2.0, "time_s": 168.318, "to": 1.0}, {"from": 9.0, "time_s": 172.324, "to": 2.0}, {"from": 3.0, "time_s": 181.342, "to": 1.0}, {"from": 82.0, "time_s": 201.377, "to": 2.0}, {"from": 2.0, "time_s": 205.385, "to": 1.0}, {"from": 4.0, "time_s": 209.391, "to": 2.0}, {"from": 10.0, "time_s": 218.41, "to": 2.0}, {"from": 4.0, "time_s": 227.43, "to": 0.0}, {"from": 4.0, "time_s": 236.446, "to": 2.0}, {"from": 2.0, "time_s": 240.454, "to": 0.0}, {"from": 3.0, "time_s": 245.465, "to": 2.0}, {"from": 19.0, "time_s": 251.475, "to": 1.0}, {"from": 2.0, "time_s": 255.483, "to": 0.0}, {"from": 5.0, "time_s": 263.496, "to": 0.0}, {"from": 9.0, "time_s": 267.502, "to": 1.0}, {"from": 17.0, "time_s": 273.512, "to": 0.0}, {"from": 5.0, "time_s": 284.533, "to": 1.0}, {"from": 10.0, "time_s": 293.549, "to": 2.0}]`
- score_gained_per_active_second: `0.024905824849786724`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `956`
- held_input_control_s: `322.4641700000001`
- dispatch_rate_hz: `3.190912707843236`
- dispatched_actions: `274`
- completed_actions: `305`
- cancelled_actions: `9`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.08787972733343975**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2155, "mean": 0.018052, "p95": 0.034383}, "decision_latency_s": {"count": 5991, "mean": 0.009557, "p95": 0.017697}, "observation_to_action_latency_s": {"count": 2150, "mean": 0.251178, "p95": 0.295349}, "screenshot_capture_latency_s": {"count": 5991, "mean": 0.040417, "p95": 0.080718}}` |
| effective_actions | `2163` |
| effective_actions_per_s | `1.8025` |
| model_calls | `103` |
| tokens | `{"completion_tokens": 39440, "prompt_tokens": 1515860, "total_tokens": 1555300}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"controller_development": 4, "entity_discovery": 8, "indicator_discovery": 3, "mechanics_discovery": 1, "minimal_coaching": 7, "objective_understanding": 1, "strategy_reassessment": 3}` |
| asteroid_capitalist strategic request outcomes | `{"controller_development": {"completed": 4}, "entity_discovery": {"completed": 8}, "indicator_discovery": {"completed": 3}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 7}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"controller_development": 3, "indicator_discovery": 3, "lifecycle_recovery": 3, "minimal_coaching": 6, "objective_understanding": 1, "strategy_reassessment": 3}` |
| blarglike strategic request outcomes | `{"controller_development": {"completed": 3}, "indicator_discovery": {"completed": 3}, "lifecycle_recovery": {"completed": 3}, "minimal_coaching": {"completed": 6}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}}` |
| cavebots strategic request types | `{"controller_development": 2, "entity_discovery": 8, "indicator_discovery": 3, "lifecycle_recovery": 1, "minimal_coaching": 6, "objective_understanding": 1, "strategy_reassessment": 3}` |
| cavebots strategic request outcomes | `{"controller_development": {"completed": 2}, "entity_discovery": {"completed": 8}, "indicator_discovery": {"completed": 3}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 6}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"entity_discovery": 2, "indicator_discovery": 3, "lifecycle_recovery": 13, "mechanics_discovery": 1, "minimal_coaching": 8, "objective_understanding": 1, "strategy_reassessment": 3}` |
| off_line strategic request outcomes | `{"entity_discovery": {"completed": 2}, "indicator_discovery": {"completed": 3}, "lifecycle_recovery": {"completed": 13}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 8}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| ablation_02_r01/asteroid_capitalist | 19.884129 | 19.885151 | `{"rgb_color_analysis": 17.573853}` | 0.046311 | 0 | `{"rgb_color_analysis": 685}` |
| ablation_02_r01/blarglike | 19.936096 | 19.9459 | `{"rgb_color_analysis": 17.539389}` | 0.038976 | 0 | `{"rgb_color_analysis": 716}` |
| ablation_02_r01/cavebots | 19.799985 | 19.768141 | `{"rgb_color_analysis": 17.535727}` | 0.035911 | 0 | `{"rgb_color_analysis": 668}` |
| ablation_02_r01/off_line | 19.978673 | 19.988409 | `{"rgb_color_analysis": 19.177531}` | 0.03944 | 0 | `{"rgb_color_analysis": 239}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| ablation_02_r01/asteroid_capitalist | 0.09333333333333334 | 0.09333333333333334 | 1.1666666666666667 | 1.1666666666666667 |
| ablation_02_r01/blarglike | 0.06333333333333334 | 0.06333333333333334 | 1.6333333333333333 | 1.6333333333333333 |
| ablation_02_r01/cavebots | 0.08333333333333333 | 0.08333333333333333 | 1.33 | 1.33 |
| ablation_02_r01/off_line | 0.10333333333333333 | 0.10333333333333333 | 1.6266666666666667 | 1.6266666666666667 |

## Tactical VLM

Server `preexisting_endpoint`; warm-up `complete`; model `Qwen/Qwen3.5-0.8B`; startup error `none`.
Requests `1727`; valid / invalid / expired / abstained `582` / `1629` / `0` / `0`; errors `1145`.
Latency mean / p95 / p99 `0.413942` / `0.448062` / `0.458465` seconds; recommendation age mean / p95 `0.651267` / `0.842399` seconds.
CPU agreement `0`; accepted / selected / dispatched `576` / `24` / `9`; text / image / output tokens `131875` / `67119` / `71451`.
Proposal kinds `{"action": 77}`; CPU decisions changed by tactical input `13` / `98` (authoritative trace when available); attributed outcomes `{}`.
Abstention reasons `{}`; visual views `{"crop": 2718, "overview": 1727}`; validated visual findings `369`.
Processing latency (mean / p95 / p99 seconds): arbitration_to_dispatch_s 0.199369 / 0.200933 / 0.200933; capture_to_arbitration_s 0.651267 / 0.842399 / 0.879969; capture_to_completion_s 0.552128 / 0.65262 / 0.694114; inference_s 0.401343 / 0.43114 / 0.439159; preprocessing_s 0.017538 / 0.035917 / 0.042109; queue_wait_s 0.089556 / 0.186944 / 0.193958
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `322.738 MiB` (338415765 bytes)
- Bytes by category: `{"other": 2348, "recording": 0, "run_metadata": 26380171, "screenshots": 46155732, "trace": 265877514}`
- Instrumentation total / mean per decision: `6.176648 s` / `1.030988 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9 | 300.0 | 300.0 | controlled_comparison | True | 0.06868387063783953 | 0.019195856695600227 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
