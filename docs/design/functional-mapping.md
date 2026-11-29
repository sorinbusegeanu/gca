# Functional mapping to F1–F9

This map describes implemented repository behavior as inspected for V2. Planned work is
not reported as implemented merely because compatible interfaces exist.

| Function | Implemented behavior | Current limitation | Next extension |
|---|---|---|---|
| **F1 — Objective understanding** | `AdaptiveExplorer` classifies public brief cues into survival, collection, navigation, combat and puzzle categories, and limits candidates to documented controls. | No subgoal parser or reliable visual objective-progress detector; `AssessmentSignal.progress` remains unset. | V8 structured world state; V10 objective-aligned reward extraction. |
| **F2 — Visual perception** | `VisualFeatureExtractor` computes bounded grayscale frame differences, coarse translation, changed-pixel fraction, average-hash novelty, scene transitions, static screens and repetitions. | No object detection, semantic recognition or robust optical flow; translation and thresholds are generic. | V8 reusable visual algorithms and structured world state. |
| **F3 — World modelling** | VLM history and optional typed observations remain available; V2 keeps a bounded episode-local image/action-effect history. | No persistent structured world model or cross-episode memory. | V5 temporal memory; V8 structured world modelling. |
| **F4 — Mechanics discovery** | V2 conducts bounded action trials and updates per-context UCB estimates from visual change, novelty and coarse controllability. | Autonomous motion may be attributed to an action; exploration reward is not objective progress. | V9 reusable mechanics discovery with stronger causal trials. |
| **F5 — Strategic planning** | Existing synchronous `VLMHarness` remains unchanged; the V1.1 background reasoning request/proposal contracts remain available. | V2 does not add asynchronous reasoning. | V3 asynchronous VLM requests and proposal arbitration. |
| **F6 — Controller development** | V1.1 `GameplayController` and `ControllerProposal` contracts are implemented by the VLM path and V2 CPU explorer; `ActionPlan` remains canonical. | No macros, generated-code sandbox or reusable controller library. | V4 macros; V6 runtime-generated controllers; V9 controller library. |
| **F7 — Real-time execution** | GGA accepts CPU proposals beside VLM decisions, freshness-checks them, records 200 ms scheduling jitter/missed boundaries, and uses one `ActionExecutor` for inputs and cleanup. | Local Chromium is real-time rather than lockstep; screenshot stalls can miss boundaries. | V3 asynchronous reasoning and arbitration. |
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
