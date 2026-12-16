# Benchmark Report

## Configuration

- Validity: **invalid**
- Version / run: `V10.2.76-lumine2-cpu-verified-recovery` / `lumine2-cpu_four_games_300_seed67_verified_recovery_01`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `lumine2-cpu` / `strategic`
- Artifact profile: `lean`
- Model: `Lumine2-EN` / `None`; backend `official Lumine 2 HTTP API`
- Source revision: `d062b317eff2c5690aff4d9e88b025f58a3ceea3`
- Tactical inference: disabled

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 0 | 0.0 | 300.0 | 625 | 0 | 168 |
| blarglike | complete | 1 | 0.0 | 300.0 | 671 | 0 | 149 |
| cavebots | complete | 107 | 0.17833333333333334 | 300.0 | 585 | 0 | 240 |
| off_line | complete | 46 | 0.058898847631242 | 300.0 | 1027 | 0 | 78 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.05930804524114384 | 0.05930804524114384 | 0.05930804524114384 | 0.05930804524114384 | None |
| asteroid_capitalist | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 107.0 | 107.0 | 107.0 | 107.0 | None |
| cavebots | normalized_score | 1 | 0.17833333333333334 | 0.17833333333333334 | 0.17833333333333334 | 0.17833333333333334 | None |
| off_line | raw_score | 1 | 46.0 | 46.0 | 46.0 | 46.0 | None |
| off_line | normalized_score | 1 | 0.058898847631242 | 0.058898847631242 | 0.058898847631242 | 0.058898847631242 | None |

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
- physical_inputs: `1328`
- held_input_control_s: `2241.4`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `203`
- completed_actions: `61`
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
- physical_inputs: `2003`
- held_input_control_s: `5232.599999999999`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `207`
- completed_actions: `58`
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
- physical_inputs: `5550`
- held_input_control_s: `752.6000000000001`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `330`
- completed_actions: `146`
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
- score_reset_count: `32`
- score_resets: `[{"from": 46.0, "time_s": 9.8, "to": 1.0}, {"from": 46.0, "time_s": 19.2, "to": 1.0}, {"from": 46.0, "time_s": 28.6, "to": 2.0}, {"from": 46.0, "time_s": 37.4, "to": 1.0}, {"from": 46.0, "time_s": 47.0, "to": 4.0}, {"from": 46.0, "time_s": 55.4, "to": 3.0}, {"from": 46.0, "time_s": 65.0, "to": 5.0}, {"from": 46.0, "time_s": 73.6, "to": 2.0}, {"from": 46.0, "time_s": 83.0, "to": 4.0}, {"from": 46.0, "time_s": 91.4, "to": 1.0}, {"from": 46.0, "time_s": 101.2, "to": 4.0}, {"from": 46.0, "time_s": 110.0, "to": 4.0}, {"from": 46.0, "time_s": 118.2, "to": 1.0}, {"from": 46.0, "time_s": 128.0, "to": 4.0}, {"from": 46.0, "time_s": 137.2, "to": 4.0}, {"from": 46.0, "time_s": 146.0, "to": 2.0}, {"from": 46.0, "time_s": 155.0, "to": 1.0}, {"from": 46.0, "time_s": 164.8, "to": 4.0}, {"from": 46.0, "time_s": 173.4, "to": 2.0}, {"from": 46.0, "time_s": 183.2, "to": 5.0}, {"from": 46.0, "time_s": 192.0, "to": 5.0}, {"from": 46.0, "time_s": 200.8, "to": 3.0}, {"from": 46.0, "time_s": 210.0, "to": 2.0}, {"from": 46.0, "time_s": 219.2, "to": 1.0}, {"from": 46.0, "time_s": 228.4, "to": 3.0}, {"from": 46.0, "time_s": 237.0, "to": 2.0}, {"from": 46.0, "time_s": 246.2, "to": 1.0}, {"from": 46.0, "time_s": 255.8, "to": 3.0}, {"from": 46.0, "time_s": 265.2, "to": 4.0}, {"from": 46.0, "time_s": 274.8, "to": 4.0}, {"from": 46.0, "time_s": 283.2, "to": 1.0}, {"from": 46.0, "time_s": 293.0, "to": 4.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `15769`
- held_input_control_s: `1653.8000000000002`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `572`
- completed_actions: `155`
- cancelled_actions: `9`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.05930804524114384**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 3961, "mean": 0.149569, "p95": 0.2718}, "adapter_observation_materialization_latency_s": {"count": 3961, "mean": 0.007856, "p95": 0.013942}, "browser_capture_latency_s": {"count": 3961, "mean": 0.02727, "p95": 0.049555}, "browser_frame_age_s": {"count": 3961, "mean": 0.0, "p95": 0.0}, "decision_latency_s": {"count": 3961, "mean": 0.132924, "p95": 0.2137}, "lumine_image_preparation_latency_s": {"count": 2908, "mean": 0.00524, "p95": 0.010799}, "observation_to_action_latency_s": {"count": 3961, "mean": 0.188501, "p95": 0.2816}, "official_observation_delivery_latency_s": {"count": 3961, "mean": 0.055576, "p95": 0.0726}, "screenshot_capture_latency_s": {"count": 3961, "mean": 0.055576, "p95": 0.0726}, "screenshot_persistence_latency_s": {"count": 3126, "mean": 0.001538, "p95": 0.004188}}` |
| effective_actions | `489` |
| effective_actions_per_s | `0.4075` |
| model_calls | `2908` |
| tokens | `{"completion_tokens": null, "prompt_tokens": null, "total_tokens": null}` |
| execution_errors | `0` |
| decision_timeouts | `635` |
| episodes | `4` |
| duration_s | `1200.0` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.75-lumine2-cpu-arbitration | 300.0 | 300.0 | invalid_current_configuration | False | 0.06247321365059041 | -0.00316516840944657 |
| V10.2 | 300.0 | 300.0 | invalid_current_configuration | False | 0.7510210156138853 | -0.6917129703727415 |

This benchmark is preserved as historical diagnostic evidence and excluded from controlled comparisons.

## Capability Health Summary

Catalogue v1; 4 episodes and 62559 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 4 | 4 | 3961 | 0 | **PASS** | Produced 3961 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 217 | 38 | 38 | 0 | **PASS** | Produced 38 successful outputs across 38 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 3961 | 7499 | 4753 | 0 | **PASS** | Produced 4753 successful outputs across 7499 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 3961 | 511 | 434 | 0 | **PASS** | Produced 434 successful outputs across 511 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 2950 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 6911 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 2950 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 2950 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 2950 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 2950 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 797 | 797 | 797 | 0 | **PASS** | Produced 797 successful outputs across 797 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 24650 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 3961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 3961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 3961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 3961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 3961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 3961 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 2950 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 2908 | 2908 | 2908 | 0 | **PASS** | Produced 2908 successful outputs across 2908 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 4 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 950 | 950 | 24612 | 0 | **PASS** | Produced 24612 successful outputs across 950 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 3538 | 3538 | 3538 | 0 | **PASS** | Produced 3538 successful outputs across 3538 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| CPU and Lumine action arbitration | Yes | 6446 | 2908 | 2908 | 0 | **PASS** | Produced 2908 successful outputs across 2908 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 3514 | 3514 | 4 | 0 | **PASS** | Produced 4 successful outputs across 3514 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 875 | 0 | **PASS** | Produced 875 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Visual capture and processing | Yes | 875 | 1629 | 965 | 0 | **PASS** | Produced 965 successful outputs across 1629 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 875 | 37 | 31 | 0 | **PASS** | Produced 31 successful outputs across 37 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 578 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 1453 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 578 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 578 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 578 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 578 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 176 | 176 | 176 | 0 | **PASS** | Produced 176 successful outputs across 176 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 1328 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 875 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 875 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 875 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 875 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 875 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 875 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 578 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 625 | 625 | 625 | 0 | **PASS** | Produced 625 successful outputs across 625 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 153 | 153 | 1328 | 0 | **PASS** | Produced 1328 successful outputs across 153 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 754 | 754 | 754 | 0 | **PASS** | Produced 754 successful outputs across 754 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| CPU and Lumine action arbitration | Yes | 1379 | 625 | 625 | 0 | **PASS** | Produced 625 successful outputs across 625 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 749 | 749 | 0 | 0 | **FAIL** | Activated 749 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 829 | 0 | **PASS** | Produced 829 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 6 | 4 | 4 | 0 | **PASS** | Produced 4 successful outputs across 4 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 829 | 1555 | 948 | 0 | **PASS** | Produced 948 successful outputs across 1555 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 829 | 2 | 0 | 0 | **FAIL** | Activated 2 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 633 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 1462 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 633 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 633 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 633 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 633 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 167 | 167 | 167 | 0 | **PASS** | Produced 167 successful outputs across 167 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 2003 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 829 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 829 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 829 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 829 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 829 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 829 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 633 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 671 | 671 | 671 | 0 | **PASS** | Produced 671 successful outputs across 671 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 160 | 160 | 1999 | 0 | **PASS** | Produced 1999 successful outputs across 160 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 726 | 726 | 726 | 0 | **PASS** | Produced 726 successful outputs across 726 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| CPU and Lumine action arbitration | Yes | 1397 | 671 | 671 | 0 | **PASS** | Produced 671 successful outputs across 671 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 714 | 714 | 4 | 0 | **PASS** | Produced 4 successful outputs across 714 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |

### cavebots

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 915 | 0 | **PASS** | Produced 915 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 52 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 915 | 1632 | 963 | 0 | **PASS** | Produced 963 successful outputs across 1632 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 915 | 40 | 37 | 0 | **PASS** | Produced 37 successful outputs across 40 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 597 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 1512 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 597 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 597 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 597 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 597 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 184 | 184 | 184 | 0 | **PASS** | Produced 184 successful outputs across 184 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 5550 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 915 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 915 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 915 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 915 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 915 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 915 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 597 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 585 | 585 | 585 | 0 | **PASS** | Produced 585 successful outputs across 585 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 186 | 186 | 5549 | 0 | **PASS** | Produced 5549 successful outputs across 186 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 717 | 717 | 717 | 0 | **PASS** | Produced 717 successful outputs across 717 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| CPU and Lumine action arbitration | Yes | 1302 | 585 | 585 | 0 | **PASS** | Produced 585 successful outputs across 585 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 712 | 712 | 0 | 0 | **FAIL** | Activated 712 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |

### off_line

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 1342 | 0 | **PASS** | Produced 1342 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: episode.started, observation.available. |
| CPU exploration and action execution | Yes | 159 | 33 | 33 | 0 | **PASS** | Produced 33 successful outputs across 33 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| Visual capture and processing | Yes | 1342 | 2683 | 1877 | 0 | **PASS** | Produced 1877 successful outputs across 2683 activations; 0 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available. |
| Lifecycle recognition and recovery | Yes | 1342 | 432 | 366 | 0 | **PASS** | Produced 366 successful outputs across 432 activations; 0 runtime errors were recorded. Evidence: lifecycle.source_recognition, lifecycle.transition, observation.available. |
| Strategic LLM scheduling and guidance | No | 1142 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Entity discovery | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Entity tracking | No | 2484 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective understanding | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective indicator extraction | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Objective reward learning | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Semantic learning | No | 1142 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Reusable behaviours | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Productive persistence | No | 1142 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Mechanics discovery and experimentation | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Tactical inference | No | 1142 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Adaptive tactical visual input | No | 1142 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Local evaluator scoring | Yes | 270 | 270 | 270 | 0 | **PASS** | Produced 270 successful outputs across 270 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Grounded player identity and fresh position | No | 15769 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: input.dispatched. |
| Camera movement estimation and compensation | No | 1342 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Entity velocity and trajectory prediction | No | 1342 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Predictive interception and collision avoidance | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Spatial world modelling and resource-aware navigation | No | 1342 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Multi-frame strategic visual context | No | 0 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. |
| Autonomous CPU object discovery and tracking | No | 1342 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Adaptive motion, inertia and camera-follow estimation | No | 1342 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Screenshot-based navigation grid reconstruction | No | 1342 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: observation.available. |
| Short-horizon multi-threat spatial control | No | 1142 | 0 | 0 | 0 | **DISABLED** | Configuration disables this capability. Evidence: agent.decision. |
| Standalone Lumine inference | Yes | 1027 | 1027 | 1027 | 0 | **PASS** | Produced 1027 successful outputs across 1027 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt. |
| Lumine dynamic public-metadata prompt composition | Yes | 1 | 1 | 1 | 0 | **PASS** | Produced 1 successful outputs across 1 activations; 0 runtime errors were recorded. Evidence: lumine.prompt_composition. |
| Lumine validated physical input execution | Yes | 451 | 451 | 15736 | 0 | **PASS** | Produced 15736 successful outputs across 451 activations; 0 runtime errors were recorded. Evidence: agent.decision, input.dispatched. |
| CPU visual monitoring alongside Lumine gameplay | Yes | 1341 | 1341 | 1341 | 0 | **PASS** | Produced 1341 successful outputs across 1341 activations; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |
| CPU and Lumine action arbitration | Yes | 2368 | 1027 | 1027 | 0 | **PASS** | Produced 1027 successful outputs across 1027 activations; 0 runtime errors were recorded. Evidence: lumine.inference_attempt, lumine_cpu.arbitration, lumine_cpu.assessment. |
| Evidence-gated CPU recovery takeover | Yes | 1339 | 1339 | 0 | 0 | **FAIL** | Activated 1339 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: lumine_cpu.assessment. |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
