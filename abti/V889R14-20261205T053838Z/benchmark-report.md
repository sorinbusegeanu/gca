# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E14` / `V889R14-20261205T053838Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 130.0 | 0.022569444444444444 | 300.0 | 25 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 15 | 0 | 0 |
| cavebots | complete | 120.0 | 0.2 | 300.0 | 24 | 0 | 0 |
| off_line | complete | 30.0 | 0.03841229193341869 | 300.0 | 30 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.06524543409446579 | 0.06524543409446579 | 0.06524543409446579 | 0.06524543409446579 | None |
| asteroid_capitalist | raw_score | 1 | 130.0 | 130.0 | 130.0 | 130.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.022569444444444444 | 0.022569444444444444 | 0.022569444444444444 | 0.022569444444444444 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 120.0 | 120.0 | 120.0 | 120.0 | None |
| cavebots | normalized_score | 1 | 0.2 | 0.2 | 0.2 | 0.2 | None |
| off_line | raw_score | 1 | 30.0 | 30.0 | 30.0 | 30.0 | None |
| off_line | normalized_score | 1 | 0.03841229193341869 | 0.03841229193341869 | 0.03841229193341869 | 0.03841229193341869 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.5996}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `2`
- score_resets: `[{"from": 10.0, "time_s": 104.211, "to": 0.0}, {"from": 80.0, "time_s": 224.436, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1363`
- held_input_control_s: `122.20897999999988`
- dispatch_rate_hz: `4.549405272904236`
- dispatched_actions: `552`
- completed_actions: `494`
- cancelled_actions: `558`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 0.8007000000000001, "uncertain": 298.799}`
- lifecycle_state_percent: `{"title": 0.27, "uncertain": 99.73}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0.8007000000000001`
- longest_lifecycle_without_input_s: `0.4013`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `4`
- score_resets: `[{"from": 1.0, "time_s": 76.648, "to": 0.0}, {"from": 1.0, "time_s": 114.964, "to": 0.0}, {"from": 1.0, "time_s": 153.246, "to": 0.0}, {"from": 1.0, "time_s": 229.892, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1213`
- held_input_control_s: `34.552926000000404`
- dispatch_rate_hz: `4.048735696330804`
- dispatched_actions: `606`
- completed_actions: `605`
- cancelled_actions: `890`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.60020000000003}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1394`
- held_input_control_s: `185.74517499999993`
- dispatch_rate_hz: `4.652867387938993`
- dispatched_actions: `554`
- completed_actions: `465`
- cancelled_actions: `540`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.40000000000003, "title": 4.1992}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1992`
- longest_lifecycle_without_input_s: `1.2006999999999999`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `13`
- score_resets: `[{"from": 30.0, "time_s": 61.127, "to": 1.0}, {"from": 13.0, "time_s": 90.184, "to": 0.0}, {"from": 29.0, "time_s": 115.234, "to": 4.0}, {"from": 14.0, "time_s": 123.25, "to": 3.0}, {"from": 26.0, "time_s": 176.354, "to": 5.0}, {"from": 12.0, "time_s": 182.366, "to": 5.0}, {"from": 7.0, "time_s": 197.398, "to": 1.0}, {"from": 12.0, "time_s": 202.412, "to": 5.0}, {"from": 12.0, "time_s": 206.418, "to": 3.0}, {"from": 25.0, "time_s": 228.46, "to": 0.0}, {"from": 7.0, "time_s": 234.471, "to": 3.0}, {"from": 17.0, "time_s": 241.484, "to": 3.0}, {"from": 3.0, "time_s": 286.572, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1360`
- held_input_control_s: `330.473643`
- dispatch_rate_hz: `4.5393979690199435`
- dispatched_actions: `319`
- completed_actions: `322`
- cancelled_actions: `135`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.06524543409446579**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2177, "mean": 0.012576, "p95": 0.026702}, "decision_latency_s": {"count": 5995, "mean": 0.008263, "p95": 0.017782}, "observation_to_action_latency_s": {"count": 1884, "mean": 0.265093, "p95": 0.314823}, "screenshot_capture_latency_s": {"count": 5995, "mean": 0.056684, "p95": 0.106022}}` |
| effective_actions | `1886` |
| effective_actions_per_s | `1.571667` |
| model_calls | `94` |
| tokens | `{"completion_tokens": 41776, "prompt_tokens": 1381853, "total_tokens": 1423629}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 5, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 17}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 17}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 6, "lifecycle_recovery": 1, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 5}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 6}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 5}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 9, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 13}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 9}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 13}}` |
| off_line strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 15, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 7}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 15}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 7}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889R14-20261205T053838Z_r01/asteroid_capitalist | 9.834888 | 9.84881 | `{"rgb_color_analysis": 9.848797}` | 0.061903 | 0 | `{"rgb_color_analysis": 0}` |
| V889R14-20261205T053838Z_r01/blarglike | 11.088315 | 11.054442 | `{"rgb_color_analysis": 11.055968}` | 0.055663 | 0 | `{"rgb_color_analysis": 0}` |
| V889R14-20261205T053838Z_r01/cavebots | 11.814837 | 11.890232 | `{"rgb_color_analysis": 11.890146}` | 0.05207 | 1 | `{"rgb_color_analysis": 0}` |
| V889R14-20261205T053838Z_r01/off_line | 20.002765 | 20.002441 | `{"rgb_color_analysis": 19.163492}` | 0.038502 | 0 | `{"rgb_color_analysis": 246}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889R14-20261205T053838Z_r01/asteroid_capitalist | 0.08333333333333333 | 0.08333333333333333 | 1.4 | 1.4 |
| V889R14-20261205T053838Z_r01/blarglike | 0.05 | 0.05 | 1.4033333333333333 | 1.4033333333333333 |
| V889R14-20261205T053838Z_r01/cavebots | 0.08 | 0.08 | 1.51 | 1.51 |
| V889R14-20261205T053838Z_r01/off_line | 0.1 | 0.1 | 2.02 | 2.02 |

## Tactical VLM

Server `preexisting_endpoint`; warm-up `complete`; model `Qwen/Qwen3.5-0.8B`; startup error `none`.
Requests `1900`; valid / invalid / expired / abstained `790` / `1631` / `0` / `0`; errors `1110`.
Latency mean / p95 / p99 `0.399572` / `0.446152` / `0.464705` seconds; recommendation age mean / p95 `0.641103` / `0.711891` seconds.
CPU agreement `0`; accepted / selected / dispatched `784` / `122` / `42`; text / image / output tokens `224906` / `124225` / `95646`.
Proposal kinds `{"action": 128}`; CPU decisions changed by tactical input `47` / `267` (authoritative trace when available); attributed outcomes `{}`.
Abstention reasons `{}`; visual views `{"crop": 2248, "overview": 1900}`; validated visual findings `447`.
Processing latency (mean / p95 / p99 seconds): arbitration_to_dispatch_s 0.192013 / 0.213439 / 0.231102; capture_to_arbitration_s 0.641103 / 0.711891 / 0.878135; capture_to_completion_s 0.531392 / 0.65564 / 0.704894; inference_s 0.38905 / 0.428957 / 0.447417; preprocessing_s 0.011169 / 0.01669 / 0.025378; queue_wait_s 0.078851 / 0.182769 / 0.19284
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `163.148 MiB` (171073512 bytes)
- Bytes by category: `{"other": 2345, "recording": 0, "run_metadata": 16068274, "screenshots": 44016018, "trace": 110986875}`
- Instrumentation total / mean per decision: `2.69444 s` / `0.449448 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E13 | 300.0 | 300.0 | historical_context | False | 0.06456506081946223 | 0.0006803732750035596 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.10371056590553421 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
