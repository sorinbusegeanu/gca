# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9` / `20261206_2030`
- Scope: `extended_14_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line', '5899365_earth-defender_58cbe54c', '7308302_you-re-the-os_6e4b8ed6', '16718374_screechy-rally_fde1a6fb', '13825660_lonely-paddle_d1bdfc3a', '11196000_frantically-generated_a99de0f8', '575989_shadowsault_079175b0', '710414_the-register-a-paper-campaign_099e8ef4', '2054598_wyrdloom_1e2146e3', '15076798_puzzlepuzzle_e4d53e36', '15058706_beauty-and-the-beast_e48e924e']` / `30.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `92796d398389771e8c185344feaed56b76d81028`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 0 | 0.0 | 30.0 | 5 | 0 | 0 |
| blarglike | complete | 1 | 0.0 | 30.0 | 5 | 0 | 1 |
| cavebots | complete | 29 | 0.04833333333333333 | 30.0 | 5 | 0 | 0 |
| off_line | complete | 15 | 0.019206145966709345 | 30.0 | 2 | 0 | 0 |
| 5899365_earth-defender_58cbe54c | complete | 320 | 0.64 | 30.0 | 0 | 0 | 0 |
| 7308302_you-re-the-os_6e4b8ed6 | complete | None | None | 30.0 | 0 | 0 | 0 |
| 16718374_screechy-rally_fde1a6fb | complete | None | None | 30.0 | 0 | 0 | 0 |
| 13825660_lonely-paddle_d1bdfc3a | complete | 200 | 0.2 | 30.0 | 0 | 0 | 0 |
| 11196000_frantically-generated_a99de0f8 | complete | 600 | 0.0 | 30.0 | 0 | 0 | 0 |
| 575989_shadowsault_079175b0 | complete | 2 | 0.4 | 30.0 | 0 | 0 | 0 |
| 710414_the-register-a-paper-campaign_099e8ef4 | complete | 0 | 0.0 | 30.0 | 0 | 0 | 0 |
| 2054598_wyrdloom_1e2146e3 | complete | None | None | 30.0 | 0 | 0 | 0 |
| 15076798_puzzlepuzzle_e4d53e36 | complete | 75 | 0.75 | 30.0 | 0 | 0 | 0 |
| 15058706_beauty-and-the-beast_e48e924e | complete | 1 | 0.3333333333333333 | 30.0 | 0 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.17077662947381259 | 0.17077662947381259 | 0.17077662947381259 | 0.17077662947381259 | None |
| asteroid_capitalist | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 29.0 | 29.0 | 29.0 | 29.0 | None |
| cavebots | normalized_score | 1 | 0.04833333333333333 | 0.04833333333333333 | 0.04833333333333333 | 0.04833333333333333 | None |
| off_line | raw_score | 1 | 15.0 | 15.0 | 15.0 | 15.0 | None |
| off_line | normalized_score | 1 | 0.019206145966709345 | 0.019206145966709345 | 0.019206145966709345 | 0.019206145966709345 | None |
| 5899365_earth-defender_58cbe54c | raw_score | 1 | 320.0 | 320.0 | 320.0 | 320.0 | None |
| 5899365_earth-defender_58cbe54c | normalized_score | 1 | 0.64 | 0.64 | 0.64 | 0.64 | None |
| 7308302_you-re-the-os_6e4b8ed6 | raw_score | 0 | None | None | None | None | None |
| 7308302_you-re-the-os_6e4b8ed6 | normalized_score | 0 | None | None | None | None | None |
| 16718374_screechy-rally_fde1a6fb | raw_score | 0 | None | None | None | None | None |
| 16718374_screechy-rally_fde1a6fb | normalized_score | 0 | None | None | None | None | None |
| 13825660_lonely-paddle_d1bdfc3a | raw_score | 1 | 200.0 | 200.0 | 200.0 | 200.0 | None |
| 13825660_lonely-paddle_d1bdfc3a | normalized_score | 1 | 0.2 | 0.2 | 0.2 | 0.2 | None |
| 11196000_frantically-generated_a99de0f8 | raw_score | 1 | 600.0 | 600.0 | 600.0 | 600.0 | None |
| 11196000_frantically-generated_a99de0f8 | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| 575989_shadowsault_079175b0 | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| 575989_shadowsault_079175b0 | normalized_score | 1 | 0.4 | 0.4 | 0.4 | 0.4 | None |
| 710414_the-register-a-paper-campaign_099e8ef4 | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| 710414_the-register-a-paper-campaign_099e8ef4 | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| 2054598_wyrdloom_1e2146e3 | raw_score | 0 | None | None | None | None | None |
| 2054598_wyrdloom_1e2146e3 | normalized_score | 0 | None | None | None | None | None |
| 15076798_puzzlepuzzle_e4d53e36 | raw_score | 1 | 75.0 | 75.0 | 75.0 | 75.0 | None |
| 15076798_puzzlepuzzle_e4d53e36 | normalized_score | 1 | 0.75 | 0.75 | 0.75 | 0.75 | None |
| 15058706_beauty-and-the-beast_e48e924e | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| 15058706_beauty-and-the-beast_e48e924e | normalized_score | 1 | 0.3333333333333333 | 0.3333333333333333 | 0.3333333333333333 | 0.3333333333333333 | None |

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
- physical_inputs: `124`
- held_input_control_s: `220.8`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `122`
- completed_actions: `21`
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
- physical_inputs: `140`
- held_input_control_s: `153.0`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `126`
- completed_actions: `19`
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
- physical_inputs: `130`
- held_input_control_s: `244.0`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `130`
- completed_actions: `16`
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
- score_reset_count: `2`
- score_resets: `[{"from": 15.0, "time_s": 12.2, "to": 3.0}, {"from": 8.0, "time_s": 15.2, "to": 2.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `133`
- held_input_control_s: `145.6`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `112`
- completed_actions: `33`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### 5899365_earth-defender_58cbe54c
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
- score_resets: `[{"from": 40.0, "time_s": 9.2, "to": 0.0}]`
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

### unknown-game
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
- physical_inputs: `140`
- held_input_control_s: `56.8`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `140`
- completed_actions: `6`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### 7308302_you-re-the-os_6e4b8ed6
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

### 16718374_screechy-rally_fde1a6fb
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

### 13825660_lonely-paddle_d1bdfc3a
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
- score_resets: `[{"from": 200.0, "time_s": 17.2, "to": 0.0}]`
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

### 11196000_frantically-generated_a99de0f8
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

### 575989_shadowsault_079175b0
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

### 710414_the-register-a-paper-campaign_099e8ef4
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

### 1e2146e3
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

### 15076798_puzzlepuzzle_e4d53e36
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
- score_resets: `[{"from": 75.0, "time_s": 13.2, "to": 62.5}]`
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

### 15058706_beauty-and-the-beast_e48e924e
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

### 2054598_wyrdloom_1e2146e3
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
- restart_count: `N/A`
- score_reset_count: `N/A`
- score_resets: `N/A`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `N/A`
- physical_inputs: `N/A`
- held_input_control_s: `N/A`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `N/A`
- completed_actions: `N/A`
- cancelled_actions: `N/A`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `N/A`


## Extended scope coverage

| Group | Scored | Attempted | Coverage | Mean normalized score |
|---|---:|---:|---:|---:|

Extended 14-game aggregate: **0.17077662947381259**; scoring coverage `{'scored': 11, 'total': 14}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2085, "mean": 0.19107, "p95": 0.3172}, "decision_latency_s": {"count": 2085, "mean": 0.034482, "p95": 0.0747}, "observation_to_action_latency_s": {"count": 2085, "mean": 0.117739, "p95": 0.204}, "screenshot_capture_latency_s": {"count": 2085, "mean": 0.083257, "p95": 0.1393}}` |
| effective_actions | `1467` |
| effective_actions_per_s | `3.492857` |
| model_calls | `17` |
| tokens | `{"completion_tokens": 6909, "prompt_tokens": 202612, "total_tokens": 209521}` |
| execution_errors | `0` |
| decision_timeouts | `1` |
| episodes | `14` |
| duration_s | `420.0` |
| asteroid_capitalist strategic request types | `{"lifecycle_recovery": 1, "mechanics_discovery": 1, "minimal_coaching": 1, "objective_understanding": 1}` |
| asteroid_capitalist strategic request outcomes | `{"lifecycle_recovery": {"completed": 1}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| blarglike strategic request types | `{"lifecycle_recovery": 2, "minimal_coaching": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"lifecycle_recovery": {"completed": 2}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| cavebots strategic request types | `{"lifecycle_recovery": 1, "mechanics_discovery": 1, "minimal_coaching": 1, "objective_understanding": 1}` |
| cavebots strategic request outcomes | `{"lifecycle_recovery": {"completed": 1}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| off_line strategic request types | `{"lifecycle_recovery": 1, "objective_understanding": 1}` |
| off_line strategic request outcomes | `{"lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| unknown-game strategic request types | `{"mechanics_discovery": 1, "objective_understanding": 1}` |
| unknown-game strategic request outcomes | `{"mechanics_discovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10-B | 30.0 | 30.0 | incomplete_current_run | False | 0.022154959163945658 | 0.14862167030986692 |
| experiments | 30.0 | 30.0 | incomplete_current_run | False | 0.05 | 0.12077662947381258 |

## Capability Health Summary

Catalogue v1; 24 episodes and 20393 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 591 | 86 | **PASS** | Produced 591 successful outputs across 4 activations; 86 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 590 | 253 | 616 | 86 | **PASS** | Produced 616 successful outputs across 253 activations; 86 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 591 | 591 | 591 | 86 | **PASS** | Produced 591 successful outputs across 591 activations; 86 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 591 | 36 | 31 | 86 | **PASS** | Produced 31 successful outputs across 36 activations; 86 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 590 | 14 | 272 | 0 | **PASS** | Produced 272 successful outputs across 14 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 1181 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1181 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 591 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 591 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 4 | 4 | 3 | 0 | **PASS** | Produced 3 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 3 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 590 | 249 | 189 | 0 | **PASS** | Produced 189 successful outputs across 249 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 74 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 74 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 1092 | 253 | 193 | 0 | **PASS** | Produced 193 successful outputs across 253 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 21 | 1 | 0 | 0 | **FAIL** | Activated 1 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.mechanics_experiment, strategy.event. |
| Tactical inference | Yes | 590 | 465 | 0 | 86 | **FAIL** | Activated 465 times but produced no successful outputs; 86 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 590 | 233 | 0 | 0 | **FAIL** | Activated 233 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 401 | 401 | 401 | 0 | **PASS** | Produced 401 successful outputs across 401 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 527 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 591 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 591 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 591 | 591 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | No | 591 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 14 | 14 | 0 | 0 | **FAIL** | Activated 14 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | No | 1182 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 591 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 591 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1181 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 590 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 148 | 39 | **PASS** | Produced 148 successful outputs across 1 activations; 39 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 148 | 65 | 145 | 39 | **PASS** | Produced 145 successful outputs across 65 activations; 39 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 148 | 148 | 148 | 39 | **PASS** | Produced 148 successful outputs across 148 activations; 39 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 148 | 1 | 0 | 39 | **FAIL** | Activated 1 times but produced no successful outputs; 39 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 148 | 4 | 90 | 0 | **PASS** | Produced 90 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 148 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 148 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 148 | 64 | 49 | 0 | **PASS** | Produced 49 successful outputs across 64 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 18 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 18 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 277 | 65 | 50 | 0 | **PASS** | Produced 50 successful outputs across 65 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 5 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 5 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 148 | 82 | 0 | 39 | **FAIL** | Activated 82 times but produced no successful outputs; 39 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 148 | 41 | 0 | 0 | **FAIL** | Activated 41 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 124 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 148 | 148 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 147 | 8 | **PASS** | Produced 147 successful outputs across 1 activations; 8 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 146 | 68 | 159 | 8 | **PASS** | Produced 159 successful outputs across 68 activations; 8 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 147 | 147 | 147 | 8 | **PASS** | Produced 147 successful outputs across 147 activations; 8 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 147 | 2 | 0 | 8 | **FAIL** | Activated 2 times but produced no successful outputs; 8 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 146 | 4 | 88 | 0 | **PASS** | Produced 88 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 293 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 293 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 147 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 147 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 146 | 67 | 48 | 0 | **PASS** | Produced 48 successful outputs across 67 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 23 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 23 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 281 | 68 | 49 | 0 | **PASS** | Produced 49 successful outputs across 68 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 7 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 7 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 146 | 186 | 0 | 8 | **FAIL** | Activated 186 times but produced no successful outputs; 8 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 146 | 93 | 0 | 0 | **FAIL** | Activated 93 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 140 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 147 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 147 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 147 | 147 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | No | 147 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | No | 294 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 147 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 147 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 293 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 146 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 148 | 35 | **PASS** | Produced 148 successful outputs across 1 activations; 35 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 148 | 71 | 146 | 35 | **PASS** | Produced 146 successful outputs across 71 activations; 35 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 148 | 148 | 148 | 35 | **PASS** | Produced 148 successful outputs across 148 activations; 35 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 148 | 1 | 0 | 35 | **FAIL** | Activated 1 times but produced no successful outputs; 35 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 148 | 4 | 91 | 0 | **PASS** | Produced 91 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, model.request, strategy.guidance_influence, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 148 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 148 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request, objective.initialized. |
| Objective indicator extraction | Yes | 1 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 1 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: objective.initialized. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 148 | 70 | 58 | 0 | **PASS** | Produced 58 successful outputs across 70 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 21 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 21 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 289 | 71 | 59 | 0 | **PASS** | Produced 59 successful outputs across 71 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 6 | 1 | 0 | 0 | **FAIL** | Activated 1 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.mechanics_experiment, strategy.event. |
| Tactical inference | Yes | 148 | 114 | 0 | 35 | **FAIL** | Activated 114 times but produced no successful outputs; 35 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 148 | 57 | 0 | 0 | **FAIL** | Activated 57 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 130 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 148 | 148 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 4 | 4 | 0 | 0 | **FAIL** | Activated 4 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 148 | 4 | **PASS** | Produced 148 successful outputs across 1 activations; 4 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 148 | 49 | 166 | 4 | **PASS** | Produced 166 successful outputs across 49 activations; 4 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 148 | 148 | 148 | 4 | **PASS** | Produced 148 successful outputs across 148 activations; 4 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 148 | 32 | 31 | 4 | **PASS** | Produced 31 successful outputs across 32 activations; 4 runtime errors were recorded. Evidence: lifecycle.evidence, lifecycle.source_recognition, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 148 | 2 | 3 | 0 | **PASS** | Produced 3 successful outputs across 2 activations; 0 runtime errors were recorded. Evidence: agent.decision, capability.request_outcome, model.request, strategy.state_modified. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 148 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 148 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 1 | 1 | 0 | 0 | **FAIL** | Activated 1 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: capability.request_routed, model.request. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 148 | 48 | 34 | 0 | **PASS** | Produced 34 successful outputs across 48 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 12 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 12 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 245 | 49 | 35 | 0 | **PASS** | Produced 35 successful outputs across 49 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 3 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 148 | 83 | 0 | 4 | **FAIL** | Activated 83 times but produced no successful outputs; 4 runtime errors were recorded. Evidence: agent.decision, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 148 | 42 | 0 | 0 | **FAIL** | Activated 42 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 133 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 148 | 148 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation. |
| Spatial world modelling and resource-aware navigation | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | Yes | 2 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: model.request. |
| Autonomous CPU object discovery and tracking | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 296 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 148 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |

### 5899365_earth-defender_58cbe54c

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU exploration and action execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Visual capture and processing | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Lifecycle recognition and recovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Strategic LLM scheduling and guidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Adaptive tactical visual input | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Camera movement estimation and compensation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity velocity and trajectory prediction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Adaptive motion, inertia and camera-follow estimation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Screenshot-based navigation grid reconstruction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Short-horizon multi-threat spatial control | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### 7308302_you-re-the-os_6e4b8ed6

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU exploration and action execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Visual capture and processing | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Lifecycle recognition and recovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Strategic LLM scheduling and guidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Adaptive tactical visual input | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Local evaluator scoring | Yes | 30 | 30 | 30 | 0 | **PASS** | Produced 30 successful outputs across 30 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Camera movement estimation and compensation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity velocity and trajectory prediction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Adaptive motion, inertia and camera-follow estimation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Screenshot-based navigation grid reconstruction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Short-horizon multi-threat spatial control | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### 16718374_screechy-rally_fde1a6fb

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU exploration and action execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Visual capture and processing | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Lifecycle recognition and recovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Strategic LLM scheduling and guidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Adaptive tactical visual input | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Local evaluator scoring | Yes | 30 | 30 | 30 | 0 | **PASS** | Produced 30 successful outputs across 30 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Camera movement estimation and compensation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity velocity and trajectory prediction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Adaptive motion, inertia and camera-follow estimation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Screenshot-based navigation grid reconstruction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Short-horizon multi-threat spatial control | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### 13825660_lonely-paddle_d1bdfc3a

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU exploration and action execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Visual capture and processing | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Lifecycle recognition and recovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Strategic LLM scheduling and guidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Adaptive tactical visual input | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Camera movement estimation and compensation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity velocity and trajectory prediction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Adaptive motion, inertia and camera-follow estimation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Screenshot-based navigation grid reconstruction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Short-horizon multi-threat spatial control | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### 11196000_frantically-generated_a99de0f8

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU exploration and action execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Visual capture and processing | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Lifecycle recognition and recovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Strategic LLM scheduling and guidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Adaptive tactical visual input | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Camera movement estimation and compensation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity velocity and trajectory prediction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Adaptive motion, inertia and camera-follow estimation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Screenshot-based navigation grid reconstruction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Short-horizon multi-threat spatial control | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### 575989_shadowsault_079175b0

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU exploration and action execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Visual capture and processing | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Lifecycle recognition and recovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Strategic LLM scheduling and guidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Adaptive tactical visual input | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Camera movement estimation and compensation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity velocity and trajectory prediction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Adaptive motion, inertia and camera-follow estimation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Screenshot-based navigation grid reconstruction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Short-horizon multi-threat spatial control | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### 710414_the-register-a-paper-campaign_099e8ef4

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU exploration and action execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Visual capture and processing | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Lifecycle recognition and recovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Strategic LLM scheduling and guidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Adaptive tactical visual input | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Camera movement estimation and compensation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity velocity and trajectory prediction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Adaptive motion, inertia and camera-follow estimation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Screenshot-based navigation grid reconstruction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Short-horizon multi-threat spatial control | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### 2054598_wyrdloom_1e2146e3

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU exploration and action execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Visual capture and processing | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Lifecycle recognition and recovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Strategic LLM scheduling and guidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Adaptive tactical visual input | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Local evaluator scoring | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Player identification through input-movement correlation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Camera movement estimation and compensation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity velocity and trajectory prediction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Adaptive motion, inertia and camera-follow estimation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Screenshot-based navigation grid reconstruction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Short-horizon multi-threat spatial control | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### 15076798_puzzlepuzzle_e4d53e36

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU exploration and action execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Visual capture and processing | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Lifecycle recognition and recovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Strategic LLM scheduling and guidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Adaptive tactical visual input | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Camera movement estimation and compensation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity velocity and trajectory prediction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Adaptive motion, inertia and camera-follow estimation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Screenshot-based navigation grid reconstruction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Short-horizon multi-threat spatial control | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

### 15058706_beauty-and-the-beast_e48e924e

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| CPU exploration and action execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Visual capture and processing | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Lifecycle recognition and recovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Strategic LLM scheduling and guidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Dynamic CPU candidate generation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Adaptive tactical visual input | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Camera movement estimation and compensation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity velocity and trajectory prediction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Adaptive motion, inertia and camera-follow estimation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Screenshot-based navigation grid reconstruction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Short-horizon multi-threat spatial control | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller replay validation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Generated-controller effectiveness monitoring | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |

Raw evidence publication: `incomplete`; 37 files published; 13 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
