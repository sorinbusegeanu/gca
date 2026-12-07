# Benchmark Report

## Configuration

- Validity: **invalid**
- Version / run: `V10.2` / `20261206_2202`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['asteroid_capitalist']` / `30.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `9a2288afe1ba13db8016d9182f20073a5e136caa`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 120 | 0.020833333333333332 | 30.0 | 0 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.020833333333333332 | 0.020833333333333332 | 0.020833333333333332 | 0.020833333333333332 | None |
| asteroid_capitalist | raw_score | 1 | 120.0 | 120.0 | 120.0 | 120.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.020833333333333332 | 0.020833333333333332 | 0.020833333333333332 | 0.020833333333333332 | None |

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
- physical_inputs: `121`
- held_input_control_s: `208.8`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `118`
- completed_actions: `26`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.020833333333333332**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 149, "mean": 0.092408, "p95": 0.1017}, "decision_latency_s": {"count": 149, "mean": 0.056228, "p95": 0.07}, "observation_to_action_latency_s": {"count": 149, "mean": 0.108681, "p95": 0.1235}, "screenshot_capture_latency_s": {"count": 149, "mean": 0.052452, "p95": 0.0574}}` |
| effective_actions | `117` |
| effective_actions_per_s | `3.9` |
| model_calls | `0` |
| tokens | `{"completion_tokens": 0, "prompt_tokens": 0, "total_tokens": 0}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `30.0` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9 | 30.0 | 30.0 | invalid_current_configuration | False | 0.17077662947381259 | -0.14994329614047924 |
| V8.8.9 | 30.0 | 30 | invalid_current_configuration | False | 0.20807617066032558 | -0.18724283732699223 |

This benchmark is preserved as historical diagnostic evidence and excluded from controlled comparisons.

## Capability Health Summary

Catalogue v1; 1 episodes and 1801 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 148 | 21 | **PASS** | Produced 148 successful outputs across 1 activations; 21 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 145 | 59 | 147 | 21 | **PASS** | Produced 147 successful outputs across 59 activations; 21 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 148 | 148 | 148 | 21 | **PASS** | Produced 148 successful outputs across 148 activations; 21 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 148 | 1 | 0 | 21 | **FAIL** | Activated 1 times but produced no successful outputs; 21 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 145 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 145 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 293 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 293 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 148 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 148 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 145 | 58 | 48 | 0 | **PASS** | Produced 48 successful outputs across 58 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 12 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 12 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 262 | 59 | 49 | 0 | **PASS** | Produced 49 successful outputs across 59 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 3 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 145 | 100 | 29 | 21 | **PASS** | Produced 29 successful outputs across 100 activations; 21 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 145 | 50 | 0 | 0 | **FAIL** | Activated 50 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 269 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 269 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 148 | 148 | 0 | 0 | **FAIL** | Activated 148 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 148 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 148 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 296 | 296 | 0 | 0 | **FAIL** | Activated 296 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 148 | 148 | 0 | 0 | **FAIL** | Activated 148 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 296 | 12 | 12 | 0 | **PASS** | Produced 12 successful outputs across 12 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 293 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 293 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 145 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 145 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

### asteroid_capitalist

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 148 | 21 | **PASS** | Produced 148 successful outputs across 1 activations; 21 runtime errors were recorded. Evidence: episode.started, observation.available, tactical.response. |
| CPU exploration and action execution | Yes | 145 | 59 | 147 | 21 | **PASS** | Produced 147 successful outputs across 59 activations; 21 runtime errors were recorded. Evidence: action.execution, agent.decision, input.dispatched, learning.action_trial, tactical.response. |
| Visual capture and processing | Yes | 148 | 148 | 148 | 21 | **PASS** | Produced 148 successful outputs across 148 activations; 21 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, tactical.response. |
| Lifecycle recognition and recovery | Yes | 148 | 1 | 0 | 21 | **FAIL** | Activated 1 times but produced no successful outputs; 21 runtime errors were recorded. Evidence: lifecycle.evidence, observation.available, tactical.response. |
| Strategic LLM scheduling and guidance | Yes | 145 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 145 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 293 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 293 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, observation.available. |
| Dynamic CPU candidate generation | Yes | 148 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 148 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 145 | 58 | 48 | 0 | **PASS** | Produced 48 successful outputs across 58 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Reusable behaviours | Yes | 12 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 12 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Productive persistence | Yes | 262 | 59 | 49 | 0 | **PASS** | Produced 49 successful outputs across 59 activations; 0 runtime errors were recorded. Evidence: agent.decision, learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 3 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 3 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: strategy.event. |
| Tactical inference | Yes | 145 | 100 | 29 | 21 | **PASS** | Produced 29 successful outputs across 100 activations; 21 runtime errors were recorded. Evidence: agent.decision, tactical.recommendation, tactical.request, tactical.response. |
| Adaptive tactical visual input | Yes | 145 | 50 | 0 | 0 | **FAIL** | Activated 50 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: agent.decision, tactical.request. |
| Local evaluator scoring | Yes | 31 | 31 | 31 | 0 | **PASS** | Produced 31 successful outputs across 31 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 269 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 269 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: input.dispatched, spatial.world_state. |
| Camera movement estimation and compensation | Yes | 148 | 148 | 0 | 0 | **FAIL** | Activated 148 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 148 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 148 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Predictive interception and collision avoidance | Yes | 296 | 296 | 0 | 0 | **FAIL** | Activated 296 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 148 | 148 | 0 | 0 | **FAIL** | Activated 148 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation, observation.available. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 296 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 296 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 296 | 12 | 12 | 0 | **PASS** | Produced 12 successful outputs across 12 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 293 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 293 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision, cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 145 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 145 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: agent.decision. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
