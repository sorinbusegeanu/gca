# Benchmark Report

## Configuration

- Validity: **invalid**
- Version / run: `V10` / `20261206_1553`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `3b92a91479df26700916b6002a52ca20a9406653`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 0 | 0.0 | 300.0 | 26 | 0 | 0 |
| blarglike | complete | 1 | 0.0 | 300.0 | 23 | 0 | 0 |
| cavebots | complete | 90 | 0.15 | 300.0 | 23 | 0 | 0 |
| off_line | complete | 83 | 0.10627400768245839 | 300.0 | 27 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0640685019206146 | 0.0640685019206146 | 0.0640685019206146 | 0.0640685019206146 | None |
| asteroid_capitalist | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 90.0 | 90.0 | 90.0 | 90.0 | None |
| cavebots | normalized_score | 1 | 0.15 | 0.15 | 0.15 | 0.15 | None |
| off_line | raw_score | 1 | 83.0 | 83.0 | 83.0 | 83.0 | None |
| off_line | normalized_score | 1 | 0.10627400768245839 | 0.10627400768245839 | 0.10627400768245839 | 0.10627400768245839 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `N/A`
- lifecycle_state_percent: `N/A`
- lifecycle_transitions: `N/A`
- active_gameplay_s: `N/A`
- lifecycle_owned_s: `N/A`
- longest_lifecycle_without_input_s: `N/A`
- cpu_suppressed_by_lifecycle: `N/A`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `N/A`
- time_to_first_active_s: `N/A`
- death_count: `N/A`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `N/A`
- held_input_control_s: `N/A`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `N/A`
- completed_actions: `0`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `N/A`
- lifecycle_state_percent: `N/A`
- lifecycle_transitions: `N/A`
- active_gameplay_s: `N/A`
- lifecycle_owned_s: `N/A`
- longest_lifecycle_without_input_s: `N/A`
- cpu_suppressed_by_lifecycle: `N/A`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `N/A`
- time_to_first_active_s: `N/A`
- death_count: `N/A`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `N/A`
- held_input_control_s: `N/A`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `N/A`
- completed_actions: `0`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `N/A`
- lifecycle_state_percent: `N/A`
- lifecycle_transitions: `N/A`
- active_gameplay_s: `N/A`
- lifecycle_owned_s: `N/A`
- longest_lifecycle_without_input_s: `N/A`
- cpu_suppressed_by_lifecycle: `N/A`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `N/A`
- time_to_first_active_s: `N/A`
- death_count: `N/A`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 90.0, "time_s": 160.2, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `N/A`
- held_input_control_s: `N/A`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `N/A`
- completed_actions: `0`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `N/A`
- lifecycle_state_percent: `N/A`
- lifecycle_transitions: `N/A`
- active_gameplay_s: `N/A`
- lifecycle_owned_s: `N/A`
- longest_lifecycle_without_input_s: `N/A`
- cpu_suppressed_by_lifecycle: `N/A`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `N/A`
- time_to_first_active_s: `N/A`
- death_count: `N/A`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `29`
- score_resets: `[{"from": 40.0, "time_s": 11.2, "to": 1.0}, {"from": 10.0, "time_s": 16.2, "to": 4.0}, {"from": 8.0, "time_s": 19.2, "to": 2.0}, {"from": 45.0, "time_s": 35.2, "to": 3.0}, {"from": 45.0, "time_s": 43.2, "to": 3.0}, {"from": 45.0, "time_s": 51.2, "to": 3.0}, {"from": 45.0, "time_s": 59.2, "to": 2.0}, {"from": 44.0, "time_s": 67.2, "to": 2.0}, {"from": 44.0, "time_s": 75.2, "to": 2.0}, {"from": 44.0, "time_s": 83.2, "to": 2.0}, {"from": 46.0, "time_s": 101.2, "to": 5.0}, {"from": 46.0, "time_s": 109.2, "to": 5.0}, {"from": 46.0, "time_s": 117.2, "to": 5.0}, {"from": 46.0, "time_s": 125.2, "to": 5.0}, {"from": 83.0, "time_s": 153.2, "to": 4.0}, {"from": 28.0, "time_s": 170.2, "to": 1.0}, {"from": 43.0, "time_s": 178.2, "to": 1.0}, {"from": 43.0, "time_s": 186.2, "to": 1.0}, {"from": 43.0, "time_s": 194.2, "to": 1.0}, {"from": 43.0, "time_s": 202.2, "to": 1.0}, {"from": 43.0, "time_s": 210.2, "to": 1.0}, {"from": 43.0, "time_s": 218.2, "to": 1.0}, {"from": 43.0, "time_s": 226.2, "to": 1.0}, {"from": 46.0, "time_s": 252.2, "to": 1.0}, {"from": 43.0, "time_s": 260.2, "to": 1.0}, {"from": 43.0, "time_s": 268.2, "to": 1.0}, {"from": 43.0, "time_s": 276.2, "to": 1.0}, {"from": 43.0, "time_s": 284.2, "to": 1.0}, {"from": 43.0, "time_s": 292.2, "to": 1.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `N/A`
- held_input_control_s: `N/A`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `N/A`
- completed_actions: `98`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.0640685019206146**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5994, "mean": 0.129453, "p95": 0.1582}, "decision_latency_s": {"count": 5994, "mean": 0.029436, "p95": 0.0407}, "observation_to_action_latency_s": {"count": 5994, "mean": 0.086692, "p95": 0.1179}, "screenshot_capture_latency_s": {"count": 5994, "mean": 0.057255, "p95": 0.0815}}` |
| effective_actions | `5796` |
| effective_actions_per_s | `4.83` |
| model_calls | `99` |
| tokens | `{"completion_tokens": 46105, "prompt_tokens": 1586941, "total_tokens": 1633046}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"controller_development": 1, "indicator_discovery": 5, "lifecycle_recovery": 4, "mechanics_discovery": 5, "minimal_coaching": 9, "objective_understanding": 1, "strategy_reassessment": 1}` |
| asteroid_capitalist strategic request outcomes | `{"controller_development": {"completed": 1}, "indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 4}, "mechanics_discovery": {"completed": 5}, "minimal_coaching": {"completed": 9}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 6, "lifecycle_recovery": 5, "minimal_coaching": 7, "objective_understanding": 1, "strategy_reassessment": 4}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 6}, "lifecycle_recovery": {"completed": 5}, "minimal_coaching": {"completed": 7}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 4}}` |
| cavebots strategic request types | `{"indicator_discovery": 7, "lifecycle_recovery": 4, "mechanics_discovery": 1, "minimal_coaching": 8, "objective_understanding": 1, "strategy_reassessment": 2}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 7}, "lifecycle_recovery": {"completed": 4}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 8}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 2}}` |
| off_line strategic request types | `{"controller_development": 6, "indicator_discovery": 5, "lifecycle_recovery": 1, "mechanics_discovery": 1, "minimal_coaching": 9, "objective_understanding": 1, "strategy_reassessment": 4}` |
| off_line strategic request outcomes | `{"controller_development": {"completed": 6}, "indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 1}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 9}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 4}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V9 | 300.0 | 300.0 | invalid_current_configuration | False | 0.06198279004837104 | 0.002085711872243559 |
| V8.1b | 300.0 | 300.0 | invalid_current_configuration | False | 0.168956 | -0.1048874980793854 |

This benchmark is preserved as historical diagnostic evidence and excluded from controlled comparisons.

Raw evidence publication: `incomplete`; 9 files published; 1 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
