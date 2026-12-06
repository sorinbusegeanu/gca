# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V9` / `20261206_1454`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `3b92a91479df26700916b6002a52ca20a9406653`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 10 | 0.001736111111111111 | 300.0 | 28 | 0 | 0 |
| blarglike | complete | 1 | 0.0 | 300.0 | 23 | 0 | 1 |
| cavebots | complete | 107 | 0.17833333333333334 | 300.0 | 23 | 0 | 0 |
| off_line | complete | 53 | 0.0678617157490397 | 300.0 | 25 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.06198279004837104 | 0.06198279004837104 | 0.06198279004837104 | 0.06198279004837104 | None |
| asteroid_capitalist | raw_score | 1 | 10.0 | 10.0 | 10.0 | 10.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.001736111111111111 | 0.001736111111111111 | 0.001736111111111111 | 0.001736111111111111 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 107.0 | 107.0 | 107.0 | 107.0 | None |
| cavebots | normalized_score | 1 | 0.17833333333333334 | 0.17833333333333334 | 0.17833333333333334 | 0.17833333333333334 | None |
| off_line | raw_score | 1 | 53.0 | 53.0 | 53.0 | 53.0 | None |
| off_line | normalized_score | 1 | 0.0678617157490397 | 0.0678617157490397 | 0.0678617157490397 | 0.0678617157490397 | None |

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
- score_reset_count: `1`
- score_resets: `[{"from": 10.0, "time_s": 206.2, "to": 0.0}]`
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
- completed_actions: `N/A`
- cancelled_actions: `N/A`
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
- score_resets: `[{"from": 98.0, "time_s": 173.2, "to": 0.0}]`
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
- score_reset_count: `21`
- score_resets: `[{"from": 40.0, "time_s": 11.2, "to": 1.0}, {"from": 10.0, "time_s": 16.2, "to": 4.0}, {"from": 8.0, "time_s": 19.2, "to": 2.0}, {"from": 44.0, "time_s": 39.2, "to": 2.0}, {"from": 44.0, "time_s": 47.2, "to": 2.0}, {"from": 44.0, "time_s": 55.2, "to": 2.0}, {"from": 44.0, "time_s": 63.2, "to": 2.0}, {"from": 44.0, "time_s": 71.2, "to": 2.0}, {"from": 44.0, "time_s": 79.2, "to": 2.0}, {"from": 47.0, "time_s": 99.2, "to": 1.0}, {"from": 9.0, "time_s": 131.2, "to": 3.0}, {"from": 46.0, "time_s": 158.2, "to": 2.0}, {"from": 44.0, "time_s": 166.2, "to": 2.0}, {"from": 44.0, "time_s": 174.2, "to": 2.0}, {"from": 44.0, "time_s": 182.2, "to": 2.0}, {"from": 44.0, "time_s": 190.2, "to": 2.0}, {"from": 44.0, "time_s": 198.2, "to": 2.0}, {"from": 53.0, "time_s": 232.2, "to": 2.0}, {"from": 44.0, "time_s": 240.2, "to": 2.0}, {"from": 23.0, "time_s": 245.2, "to": 5.0}, {"from": 46.0, "time_s": 253.2, "to": 5.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `N/A`
- held_input_control_s: `N/A`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `N/A`
- completed_actions: `66`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.06198279004837104**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5994, "mean": 0.12975, "p95": 0.1595}, "decision_latency_s": {"count": 5994, "mean": 0.029411, "p95": 0.0399}, "observation_to_action_latency_s": {"count": 5994, "mean": 0.08648, "p95": 0.117}, "screenshot_capture_latency_s": {"count": 5994, "mean": 0.057069, "p95": 0.081}}` |
| effective_actions | `5853` |
| effective_actions_per_s | `4.8775` |
| model_calls | `99` |
| tokens | `{"completion_tokens": 46995, "prompt_tokens": 1501709, "total_tokens": 1548704}` |
| execution_errors | `0` |
| decision_timeouts | `1` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 5, "mechanics_discovery": 3, "minimal_coaching": 11, "objective_understanding": 1, "strategy_reassessment": 3}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 5}, "mechanics_discovery": {"completed": 3}, "minimal_coaching": {"completed": 11}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}}` |
| blarglike strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 5, "mechanics_discovery": 4, "minimal_coaching": 7, "objective_understanding": 1, "rejection_investigation": 1}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 5}, "mechanics_discovery": {"completed": 4}, "minimal_coaching": {"completed": 7}, "objective_understanding": {"completed": 1}, "rejection_investigation": {"completed": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 6, "lifecycle_recovery": 4, "mechanics_discovery": 2, "minimal_coaching": 8, "objective_understanding": 1, "strategy_reassessment": 2}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 6}, "lifecycle_recovery": {"completed": 4}, "mechanics_discovery": {"completed": 2}, "minimal_coaching": {"completed": 8}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 2}}` |
| off_line strategic request types | `{"controller_development": 5, "indicator_discovery": 5, "lifecycle_recovery": 1, "mechanics_discovery": 1, "minimal_coaching": 8, "objective_understanding": 1, "strategy_reassessment": 4}` |
| off_line strategic request outcomes | `{"controller_development": {"completed": 5}, "indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 1}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 8}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 4}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9 | 300.0 | 300.0 | historical_context | False | 0.08787972733343975 | -0.025896937285068714 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.10697320995162896 |

Raw evidence publication: `incomplete`; 9 files published; 1 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
