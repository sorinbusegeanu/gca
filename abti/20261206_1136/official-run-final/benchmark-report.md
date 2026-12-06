# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V9` / `20261206_1136`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `6ca391b9dbf2f1b47945309973e179b50f1e679c`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | None | None | 300.0 | 29 | 0 | 0 |
| blarglike | complete | None | None | 300.0 | 30 | 0 | 1 |
| cavebots | complete | None | None | 300.0 | 25 | 0 | 0 |
| off_line | complete | None | None | 300.0 | 22 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| asteroid_capitalist | raw_score | 0 | None | None | None | None | None |
| asteroid_capitalist | normalized_score | 0 | None | None | None | None | None |
| blarglike | raw_score | 0 | None | None | None | None | None |
| blarglike | normalized_score | 0 | None | None | None | None | None |
| cavebots | raw_score | 0 | None | None | None | None | None |
| cavebots | normalized_score | 0 | None | None | None | None | None |
| off_line | raw_score | 0 | None | None | None | None | None |
| off_line | normalized_score | 0 | None | None | None | None | None |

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
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `N/A`
- held_input_control_s: `N/A`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `N/A`
- completed_actions: `77`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.0**; scoring coverage `{'scored': 0, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5993, "mean": 0.137959, "p95": 0.1837}, "decision_latency_s": {"count": 5993, "mean": 0.034563, "p95": 0.0571}, "observation_to_action_latency_s": {"count": 5993, "mean": 0.096518, "p95": 0.1447}, "screenshot_capture_latency_s": {"count": 5993, "mean": 0.061955, "p95": 0.0917}}` |
| effective_actions | `5826` |
| effective_actions_per_s | `4.855` |
| model_calls | `106` |
| tokens | `{"completion_tokens": 49558, "prompt_tokens": 1635139, "total_tokens": 1684697}` |
| execution_errors | `0` |
| decision_timeouts | `1` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 7, "mechanics_discovery": 1, "minimal_coaching": 12, "objective_understanding": 1, "strategy_reassessment": 3}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 7}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 12}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}}` |
| blarglike strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 6, "mechanics_discovery": 4, "minimal_coaching": 11, "objective_understanding": 1, "strategy_reassessment": 3}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 6}, "mechanics_discovery": {"completed": 4}, "minimal_coaching": {"completed": 11}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}}` |
| cavebots strategic request types | `{"indicator_discovery": 8, "lifecycle_recovery": 4, "mechanics_discovery": 1, "minimal_coaching": 8, "objective_understanding": 1, "strategy_reassessment": 3}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 8}, "lifecycle_recovery": {"completed": 4}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 8}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}}` |
| off_line strategic request types | `{"controller_development": 5, "indicator_discovery": 4, "lifecycle_recovery": 1, "minimal_coaching": 7, "objective_understanding": 1, "strategy_reassessment": 3}` |
| off_line strategic request outcomes | `{"controller_development": {"completed": 5}, "indicator_discovery": {"completed": 4}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 7}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9 | 300.0 | 300.0 | incomplete_current_run | False | 0.08787972733343975 | -0.08787972733343975 |
| V8.1b | 300.0 | 300.0 | incomplete_current_run | False | 0.168956 | -0.168956 |

Raw evidence publication: `incomplete`; 9 files published; 1 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
