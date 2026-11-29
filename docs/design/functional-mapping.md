# Functional mapping to F1–F9

This map describes implemented repository behavior as inspected for V2. Planned work is
not reported as implemented merely because compatible interfaces exist.

| Function | Implemented behavior | Current limitation | Next extension |
|---|---|---|---|
| **F1 — Objective understanding** | `AdaptiveExplorer` classifies public brief cues into survival, collection, navigation, combat and puzzle categories, and limits candidates to documented controls. | No subgoal parser or reliable visual objective-progress detector; `AssessmentSignal.progress` remains unset. | V8 structured world state; V10 objective-aligned reward extraction. |
| **F2 — Visual perception** | `VisualFeatureExtractor` computes bounded grayscale frame differences, coarse translation, changed-pixel fraction, average-hash novelty, scene transitions, static screens and repetitions. | No object detection, semantic recognition or robust optical flow; translation and thresholds are generic. | V8 reusable visual algorithms and structured world state. |
| **F3 — World modelling** | VLM history and optional typed observations remain available; V2 keeps a bounded episode-local image/action-effect history. | No persistent structured world model or cross-episode memory. | V5 temporal memory; V8 structured world modelling. |
| **F4 — Mechanics discovery** | V2 conducts bounded action trials and updates per-context UCB estimates from visual change, novelty and coarse controllability. | Autonomous motion may be attributed to an action; exploration reward is not objective progress. | V9 reusable mechanics discovery with stronger causal trials. |
| **F5 — Strategic planning** | V3 runs model reasoning asynchronously beside the CPU explorer and parses scene interpretation, immediate objective, mechanics, candidate preferences and trial-duration guidance. | On the standard run guidance influenced 964 decisions, concentrated in Asteroid Capitalist (950); influence was low or absent in the other games and does not establish score benefit. | Improve grounding and measure repeat-run score changes across games. |
| **F6 — Controller development** | V4 adds a deterministic action DSL and compiled bounded macros to the shared hybrid controller; canonical `ActionPlan` and the `ActionExecutor` remain the execution path. | GPT emitted zero action programs in the 4×600 s run; a deterministic Off Line smoke completed one forced macro. Macro plans are open-loop for at most five seconds. | Improve program generation/adherence and measure repeated-run score impact; then V5 visual memory and V6 generated closed-loop controllers. |
| **F7 — Real-time execution** | The standard run kept observation, asynchronous inference and CPU decisions running on the 200 ms grid; age, scene, episode, control and coordinate validity are checked at execution. The 5 s macro task uses the same executor and can interrupt safely. | Standard run had zero macro control time, five missed decision boundaries, and one background inference timeout. Local Chromium is real-time rather than lockstep. | Reduce missed decision boundaries and validate macro interruption during real model-generated programs. |
| **F8 — Performance assessment** | `VisualPerformanceAssessor` emits screenshot-derived change, stagnation, evidence and confidence; trusted score readers remain outside the agent path. | No reliable visual objective-progress detector; quiet gameplay can look stagnant. | V10 objective-aligned reward extraction. |
| **F9 — Learning and adaptation** | Episode-local contextual UCB balances exploration/exploitation, adjusts trial horizons, recovers from stagnation, and resets between games. | No persistent policy or cross-game transfer; visual action-effect estimates are noisy. | V11 controller optimization and cross-game skill transfer. |

## Source boundaries

- Runtime and contracts: `harnesses/base.py`, `harnesses/actions.py`,
  `harnesses/runtime.py`, `harnesses/cpu/`.
- Browser execution and benchmark: `env/browser_manager.py`,
  `env/action_executor.py`, `gca/gga_benchmark.py`.
- Scoring and trusted state remain in evaluator-side benchmark code and are never
  included in `HarnessObservation`, controller assessment, or UCB rewards.
- DS-01 acquisition remains independent in `tools/dataset/pipeline.py`.
- Hybrid inference uses existing catalog profiles and model backends; only the shared
  response contract and asynchronous arbitration are V3-specific.
