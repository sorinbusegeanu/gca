# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V10.2.9` / `blarg_v1029_complete_tactical_controls_60s`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `60.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d68db45554523aa90de3c5be1f9b6e02173c8b5c`
- Tactical inference: enabled; model `Qwen/Qwen3.5-0.8B`; backend `http_chat`; precision `bfloat16`; thinking `off`; timeout=2.5s; TTL=2.0s; response `structured`; warm-up `pending`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 0 | 0.0 | 60.0 | 0 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |

## Visual lifecycle and action execution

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


Selected-game mean (custom subset): **0.0**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 299, "mean": 0.153334, "p95": 0.1669}, "decision_latency_s": {"count": 299, "mean": 0.028264, "p95": 0.0311}, "observation_to_action_latency_s": {"count": 299, "mean": 0.10578, "p95": 0.1155}, "screenshot_capture_latency_s": {"count": 299, "mean": 0.077516, "p95": 0.0873}}` |
| effective_actions | `0` |
| effective_actions_per_s | `0.0` |
| model_calls | `0` |
| tokens | `{"completion_tokens": 0, "prompt_tokens": 0, "total_tokens": 0}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `60.0` |

## Artifact and instrumentation footprint

- Total: `N/A MiB` (N/A bytes)
- Bytes by category: `{}`
- Instrumentation total / mean per decision: `N/A s` / `N/A ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V10.2.8 | 60.0 | 60.0 | controlled_comparison | True | 0.0 | 0.0 |
| V10.2 | 60.0 | 60.0 | historical_context | False | 0.17649183799982598 | -0.17649183799982598 |

## Capability Health Summary

Catalogue v1; 1 episodes and 2002 trace events assessed.

PASS requires at least one trace-backed successful output. Enabled capabilities with no recorded activation are NOT_EXERCISED; they are not treated as successful. Opportunity and activation counts use the capability-specific trace events listed in each explanation; errors are counted only when attributable to that capability.

### Entire benchmark

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 298 | **PASS** | Produced 298 successful outputs across 1 activations; 298 runtime errors were recorded. Evidence: episode.started, observation.available, runtime.failure. |
| CPU exploration and action execution | Yes | 0 | 75 | 0 | 298 | **FAIL** | Activated 75 times but produced no successful outputs; 298 runtime errors were recorded. Evidence: learning.action_trial, runtime.failure. |
| Visual capture and processing | Yes | 298 | 298 | 3 | 298 | **PASS** | Produced 3 successful outputs across 298 activations; 298 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, runtime.failure. |
| Lifecycle recognition and recovery | Yes | 298 | 0 | 0 | 298 | **FAIL** | Activated 0 times but produced no successful outputs; 298 runtime errors were recorded. Evidence: observation.available, runtime.failure. |
| Strategic LLM scheduling and guidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 0 | 0 | **FAIL** | Activated 297 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 0 | 74 | 0 | 0 | **FAIL** | Activated 74 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.action_trial. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 149 | 75 | 0 | 0 | **FAIL** | Activated 75 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Adaptive tactical visual input | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 297 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 297 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 296 | 0 | **PASS** | Produced 296 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 159 | 0 | **PASS** | Produced 159 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 0 | 0 | **FAIL** | Activated 297 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 278 | 278 | 0 | **PASS** | Produced 278 successful outputs across 278 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 297 | 297 | 0 | **PASS** | Produced 297 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities across configured games, but no matching activation was recorded in the authoritative trace. |

### blarglike

| Capability | Enabled | Activation opportunities | Activations | Successful outputs | Runtime errors | Status | Explanation |
|---|:---:|---:|---:|---:|---:|---|---|
| Runtime initialization | Yes | 1 | 1 | 298 | 298 | **PASS** | Produced 298 successful outputs across 1 activations; 298 runtime errors were recorded. Evidence: episode.started, observation.available, runtime.failure. |
| CPU exploration and action execution | Yes | 0 | 75 | 0 | 298 | **FAIL** | Activated 75 times but produced no successful outputs; 298 runtime errors were recorded. Evidence: learning.action_trial, runtime.failure. |
| Visual capture and processing | Yes | 298 | 298 | 3 | 298 | **PASS** | Produced 3 successful outputs across 298 activations; 298 runtime errors were recorded. Evidence: cpu.visual_assessment, observation.available, runtime.failure. |
| Lifecycle recognition and recovery | Yes | 298 | 0 | 0 | 298 | **FAIL** | Activated 0 times but produced no successful outputs; 298 runtime errors were recorded. Evidence: observation.available, runtime.failure. |
| Strategic LLM scheduling and guidance | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity discovery | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Entity tracking | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: observation.available. |
| Dynamic CPU candidate generation | Yes | 298 | 297 | 0 | 0 | **FAIL** | Activated 297 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation. |
| Objective understanding | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective indicator extraction | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Objective reward learning | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Semantic learning | Yes | 0 | 74 | 0 | 0 | **FAIL** | Activated 74 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.action_trial. |
| Reusable behaviours | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Productive persistence | Yes | 149 | 75 | 0 | 0 | **FAIL** | Activated 75 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: learning.action_trial. |
| Mechanics discovery and experimentation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Tactical inference | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Adaptive tactical visual input | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Local evaluator scoring | Yes | 61 | 61 | 61 | 0 | **PASS** | Produced 61 successful outputs across 61 activations; 0 runtime errors were recorded. Evidence: evaluator.score. |
| Player identification through input-movement correlation | Yes | 297 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 297 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: spatial.world_state. |
| Camera movement estimation and compensation | Yes | 298 | 297 | 296 | 0 | **PASS** | Produced 296 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Entity velocity and trajectory prediction | Yes | 298 | 296 | 159 | 0 | **PASS** | Produced 159 successful outputs across 296 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Predictive interception and collision avoidance | Yes | 595 | 595 | 0 | 0 | **FAIL** | Activated 595 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, spatial.world_state. |
| Spatial world modelling and resource-aware navigation | Yes | 298 | 297 | 0 | 0 | **FAIL** | Activated 297 times but produced no successful outputs; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Multi-frame strategic visual context | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Autonomous CPU object discovery and tracking | Yes | 596 | 594 | 594 | 0 | **PASS** | Produced 594 successful outputs across 594 activations; 0 runtime errors were recorded. Evidence: cpu.dynamic_candidate_evaluation, observation.available, spatial.world_state. |
| Adaptive motion, inertia and camera-follow estimation | Yes | 595 | 278 | 278 | 0 | **PASS** | Produced 278 successful outputs across 278 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Screenshot-based navigation grid reconstruction | Yes | 595 | 297 | 297 | 0 | **PASS** | Produced 297 successful outputs across 297 activations; 0 runtime errors were recorded. Evidence: observation.available, spatial.world_state. |
| Short-horizon multi-threat spatial control | Yes | 298 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 298 activation opportunities, but no matching activation was recorded in the authoritative trace. Evidence: cpu.dynamic_candidate_evaluation. |
| Generated-controller replay validation | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |
| Generated-controller effectiveness monitoring | Yes | 0 | 0 | 0 | 0 | **NOT_EXERCISED** | Enabled with 0 activation opportunities, but no matching activation was recorded in the authoritative trace. |

Raw evidence publication: `complete`; 4 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
