# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E12` / `V889R12-20261205T045458Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 90.0 | 0.015625 | 300.0 | 24 | 0 | 0 |
| blarglike | complete | 2.0 | 0.0011098779134295228 | 300.0 | 13 | 0 | 0 |
| cavebots | complete | 134.0 | 0.22333333333333333 | 300.0 | 25 | 0 | 0 |
| off_line | complete | 48.0 | 0.06145966709346991 | 300.0 | 29 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.07538196958505819 | 0.07538196958505819 | 0.07538196958505819 | 0.07538196958505819 | None |
| asteroid_capitalist | raw_score | 1 | 90.0 | 90.0 | 90.0 | 90.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.015625 | 0.015625 | 0.015625 | 0.015625 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 134.0 | 134.0 | 134.0 | 134.0 | None |
| cavebots | normalized_score | 1 | 0.22333333333333333 | 0.22333333333333333 | 0.22333333333333333 | 0.22333333333333333 | None |
| off_line | raw_score | 1 | 48.0 | 48.0 | 48.0 | 48.0 | None |
| off_line | normalized_score | 1 | 0.06145966709346991 | 0.06145966709346991 | 0.06145966709346991 | 0.06145966709346991 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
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
- score_reset_count: `3`
- score_resets: `[{"from": 60.0, "time_s": 130.253, "to": 0.0}, {"from": 90.0, "time_s": 214.215, "to": 0.0}, {"from": 70.0, "time_s": 284.988, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1406`
- held_input_control_s: `185.98696900000002`
- dispatch_rate_hz: `4.692920765740476`
- dispatched_actions: `522`
- completed_actions: `464`
- cancelled_actions: `464`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4004, "uncertain": 298.19980000000004}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4004`
- longest_lifecycle_without_input_s: `0.9996`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `3`
- score_resets: `[{"from": 2.0, "time_s": 76.642, "to": 0.0}, {"from": 1.0, "time_s": 154.278, "to": 0.0}, {"from": 2.0, "time_s": 272.123, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1191`
- held_input_control_s: `34.08039500000011`
- dispatch_rate_hz: `3.9752977467972315`
- dispatched_actions: `595`
- completed_actions: `594`
- cancelled_actions: `899`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.60110000000003}`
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
- physical_inputs: `1505`
- held_input_control_s: `205.84187100000014`
- dispatch_rate_hz: `5.02334604245445`
- dispatched_actions: `527`
- completed_actions: `380`
- cancelled_actions: `543`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"active": 29.40029999999996, "recovery_exhausted": 265.9993, "title": 4.200399999999999}`
- lifecycle_state_percent: `{"active": 9.81, "recovery_exhausted": 88.78, "title": 1.4}`
- lifecycle_transitions: `3`
- active_gameplay_s: `29.40029999999996`
- lifecycle_owned_s: `4.200399999999999`
- longest_lifecycle_without_input_s: `1.1999`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [267.15308206604095], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 1}`
- recognized_signatures: `4`
- action_rejections: `0`
- time_to_first_active_s: `270.4003`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `5`
- score_resets: `[{"from": 25.0, "time_s": 82.171, "to": 4.0}, {"from": 48.0, "time_s": 125.261, "to": 2.0}, {"from": 5.0, "time_s": 156.326, "to": 0.0}, {"from": 1.0, "time_s": 189.389, "to": 0.0}, {"from": 30.0, "time_s": 294.6, "to": 1.0}]`
- score_gained_per_active_second: `0.034013258368111934`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1460`
- held_input_control_s: `406.3099680000004`
- dispatch_rate_hz: `4.873164218958612`
- dispatched_actions: `292`
- completed_actions: `293`
- cancelled_actions: `24`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.07538196958505819**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2140, "mean": 0.013339, "p95": 0.028451}, "decision_latency_s": {"count": 5996, "mean": 0.008358, "p95": 0.017844}, "observation_to_action_latency_s": {"count": 1730, "mean": 0.265862, "p95": 0.315743}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.057321, "p95": 0.105965}}` |
| effective_actions | `1731` |
| effective_actions_per_s | `1.4425` |
| model_calls | `91` |
| tokens | `{"completion_tokens": 43443, "prompt_tokens": 1342042, "total_tokens": 1385485}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 5, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 16}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 16}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 6, "lifecycle_recovery": 1, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 3}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 6}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 5, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 17}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 17}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"indicator_discovery": 7, "lifecycle_recovery": 12, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 7}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 7}, "lifecycle_recovery": {"completed": 12}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 7}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889R12-20261205T045458Z_r01/asteroid_capitalist | 9.846083 | 9.839786 | `{"rgb_color_analysis": 9.839787}` | 0.063135 | 0 | `{"rgb_color_analysis": 0}` |
| V889R12-20261205T045458Z_r01/blarglike | 11.14974 | 11.134495 | `{"rgb_color_analysis": 11.139432}` | 0.05559 | 0 | `{"rgb_color_analysis": 0}` |
| V889R12-20261205T045458Z_r01/cavebots | 11.735513 | 11.816355 | `{"rgb_color_analysis": 11.816469}` | 0.053925 | 0 | `{"rgb_color_analysis": 0}` |
| V889R12-20261205T045458Z_r01/off_line | 20.002279 | 19.999684 | `{"rgb_color_analysis": 19.145222}` | 0.037212 | 0 | `{"rgb_color_analysis": 253}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889R12-20261205T045458Z_r01/asteroid_capitalist | 0.08 | 0.08 | 4.996666666666667 | 4.996666666666667 |
| V889R12-20261205T045458Z_r01/blarglike | 0.043333333333333335 | 0.043333333333333335 | 4.996666666666667 | 4.996666666666667 |
| V889R12-20261205T045458Z_r01/cavebots | 0.08333333333333333 | 0.08333333333333333 | 4.996666666666667 | 4.996666666666667 |
| V889R12-20261205T045458Z_r01/off_line | 0.09666666666666666 | 0.09666666666666666 | 4.996666666666667 | 4.996666666666667 |

## Tactical VLM

Server `preexisting_endpoint`; warm-up `complete`; model `Qwen/Qwen3.5-0.8B`; startup error `none`.
Requests `5996`; valid / invalid / expired / abstained `5996` / `2` / `0` / `4421`; errors `0`.
Latency mean / p95 / p99 `0.05642` / `0.071827` / `0.075047` seconds; recommendation age mean / p95 `0.260883` / `0.310896` seconds.
CPU agreement `91`; accepted / selected / dispatched `1574` / `345` / `281`; text / image / output tokens `1371342` / `629580` / `13522`.
Proposal kinds `{"abstain": 224, "candidate": 32}`; CPU decisions changed by tactical input `269` / `1574` (authoritative trace when available); attributed outcomes `{}`.
Abstention reasons `{"no_useful_intervention": 4421}`; visual views `{"overview": 5996}`; validated visual findings `0`.
Processing latency (mean / p95 / p99 seconds): arbitration_to_dispatch_s 0.202811 / 0.217298 / 0.223019; capture_to_arbitration_s 0.260883 / 0.310896 / 0.319737; capture_to_completion_s 0.122167 / 0.181244 / 0.195207; inference_s 0.043993 / 0.056034 / 0.058742; preprocessing_s 0.012279 / 0.018457 / 0.020234; queue_wait_s 0.001872 / 0.00381 / 0.00559
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `188.756 MiB` (197924557 bytes)
- Bytes by category: `{"other": 2346, "recording": 0, "run_metadata": 18560903, "screenshots": 42361960, "trace": 136999348}`
- Instrumentation total / mean per decision: `3.68555 s` / `0.614668 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E11 | 300.0 | 300.0 | historical_context | False | 0.07159077862617357 | 0.0037911909588846243 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.0935740304149418 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
