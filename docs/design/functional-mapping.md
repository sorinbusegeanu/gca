# Functional mapping to F1–F9

This map records implemented and experimentally measured behavior through V4.1.
Planned work is not reported as implemented merely because compatible interfaces exist.

| Function | Implemented behavior | Current limitation | Next extension |
|---|---|---|---|
| **F1 — Objective understanding** | `AdaptiveExplorer` classifies public brief cues into survival, collection, navigation, combat and puzzle categories, and limits candidates to documented controls. | No subgoal parser or reliable visual objective-progress detector; `AssessmentSignal.progress` remains unset. | V8 structured world state; V10 objective-aligned reward extraction. |
| **F2 — Visual perception** | `VisualFeatureExtractor` computes bounded grayscale frame differences, coarse translation, changed-pixel fraction, average-hash novelty, scene transitions, static screens and repetitions. | No object detection, semantic recognition or robust optical flow; translation and thresholds are generic. | V8 reusable visual algorithms and structured world state. |
| **F3 — World modelling** | VLM history and optional typed observations remain available; V2 keeps a bounded episode-local image/action-effect history. | No persistent structured world model or cross-episode memory. | V5 temporal memory; V8 structured world modelling. |
| **F4 — Mechanics discovery** | V2 conducts bounded action trials and updates per-context UCB estimates from visual change, novelty and coarse controllability. V4.1 maps public controls to discrete presses or continuous holds. | Autonomous motion may be attributed to an action; exploration reward is not objective progress. Blarglike reached only 2/902. | Improve screenshot-grounded navigation and measure repeat-run scores. |
| **F5 — Strategic planning** | V3/V4.1 run model reasoning asynchronously beside the CPU explorer. V4.1 accepts explicit macro or CPU choices and structured strategic guidance. | V4.1 had 73 non-JSON/invalid notes; all valid mode responses chose macro, none chose explicit CPU. Counterfactual guidance influence was zero. | Improve structured-output adherence and strategic grounding. |
| **F6 — Controller development** | V4.1 activates bounded action programs; 82/90 programs were accepted and completed through the shared `ActionExecutor`. Discrete taps default to a 200 ms down-to-down cadence. | Macro control covered 1.38% of standard gameplay; the five-second open-loop limit remains, and objective scores did not improve in Asteroid or Off Line. | Improve freshness-compatible macro generation, navigation and objective alignment; then advance memory and closed-loop controllers. |
| **F7 — Real-time execution** | The standard run kept observations, asynchronous inference and CPU decisions on the 200 ms grid; freshness, scene, episode, control and coordinate validity are checked at execution. | Ten missed decision boundaries and eight source-age expirations; Chromium is real-time, not lockstep. | Reduce missed boundaries and background inference stalls. |
| **F8 — Performance assessment** | `VisualPerformanceAssessor` emits screenshot-derived change, stagnation, evidence and confidence; trusted score readers remain outside the agent path. | No reliable visual objective-progress detector; quiet gameplay can look stagnant. | V10 objective-aligned reward extraction. |
| **F9 — Learning and adaptation** | Episode-local contextual UCB balances exploration/exploitation, adjusts trial horizons, recovers from stagnation, and resets between games. | No persistent policy or cross-game transfer; visual action-effect estimates are noisy. | V11 controller optimization and cross-game skill transfer. |

V4.1 measurements and the evaluator-isolated Blarglike input diagnostic are in
[`../experiments/V4.1.md`](../experiments/V4.1.md).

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
