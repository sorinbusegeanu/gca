# Benchmark Report

## Effective configuration

| Field | Value |
|---|---|
| benchmark_version | "V7.1" |
| agent | "hybrid" |
| hybrid_config | null |
| hybrid_response_mode | "strategic" |
| response_contract_version | "N/A" |
| model | "gpt-6-luna" |
| reasoning_effort | "medium" |
| backend | "codex_cli" |
| duration_s_per_game | 300.0 |
| games | ["asteroid_capitalist", "blarglike", "cavebots", "off_line"] |
| runs | 1 |
| seed | 67 |
| headless | true |
| Aggregate normalized score | 0.118993 |
| Configuration validity | configuration_invalid |

## Per-game results

| Game | Status | Raw score | Normalized score | Duration (s) | Model calls | Errors | Decision timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 860.0 | 0.14930555555555555 | 300.0 | 24 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 26 | 0 | 0 |
| cavebots | complete | 196.0 | 0.32666666666666666 | 300.0 | 19 | 0 | 0 |
| off_line | complete | 0.0 | 0.0 | 300.0 | 29 | 0 | 0 |

## Aggregate latency and workload

| Metric | Count | Mean (s) | P95 (s) |
|---|---:|---:|---:|
| screenshot_capture_latency_s | 5982 | 0.075247 | 0.126619 |
| decision_latency_s | 5982 | 0.030758 | 0.043452 |
| observation_to_action_latency_s | 3796 | 0.20091 | 0.204605 |
| action_dispatch_latency_s | 5226 | 0.006101 | 0.018864 |

Model calls: `98`; token usage: `{"completion_tokens": 39851, "prompt_tokens": 6330417, "total_tokens": 6370268}`.

## Historical comparisons

| Reference label | Classification | Compatible protocol | Aggregate score | Delta | Configuration differences |
|---|---|---:|---:|---:|---|
| V7-300s | invalid_current_configuration | False | 0.07875 | 0.040243 | `{"benchmark_version": {"current": "V7.1", "reference": "V7-300s"}, "hybrid_response_mode": {"current": "strategic", "reference": "v7-coaching"}, "enabled_capabilities": {"current": {"agent": "hybrid", "hybrid_config": null, "v51_features": {"temporal_memory": true, "strategic_context": true, "action_effect_adaptation": true, "strategic_guidance": true, "macro_execution": true}, "controller_generation": false, "macro_execution": true, "strategic_response_mode": "strategic"}, "reference": {"agent": "hybrid", "hybrid_config": null, "v51_features": {"temporal_memory": true, "strategic_context": true, "action_effect_adaptation": true, "strategic_guidance": true, "macro_execution": true}, "controller_generation": false, "macro_execution": true, "strategic_response_mode": "v7-coaching"}}}` |

Invalid runs are retained as historical artifacts and scores, but are excluded from controlled version comparisons.
