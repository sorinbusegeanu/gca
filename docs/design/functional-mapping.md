# Functional mapping to F1–F9

This map records implemented and experimentally measured behavior through V6 validation.
Planned work is not reported as implemented merely because compatible interfaces exist.

| Function | Implemented behavior | Current limitation | Next extension |
|---|---|---|---|
| **F1 — Objective understanding** | V5 retains the VLM's episode objective and sub-objective, visible progress evidence, confidence and provenance across requests. | Progress remains a visual/model inference, not trusted scoring; no calibrated objective-progress detector. | Evaluate strategy persistence against game-specific progress signals without exposing evaluator state. |
| **F2 — Visual perception** | `VisualFeatureExtractor` computes bounded grayscale frame differences, coarse translation, changed-pixel fraction, average-hash novelty, scene transitions, static screens and repetitions. | No object detection, semantic recognition or robust optical flow; translation and thresholds are generic. | V8.2 reusable visual algorithms and structured world state. |
| **F3 — World modelling** | V5 keeps bounded 200 ms visual history, representative scene images, landmarks, mechanics and episode-local strategy. | No cross-episode retention; scene labels depend on generic visual change. | V8.2 structured world modelling and reusable visual algorithms. |
| **F4 — Mechanics discovery** | V2 runs bounded trials; V5 associates actual inputs/macros with before/after visual changes, failure, stagnation and terminal macro events; V6 generated controllers can test visual mechanics using closed-loop actions. | Environmental motion can still coincide with action effects; the effect signal is visual, not objective reward. | Test contextual action-effect quality and navigation on repeated seeds. |
| **F5 — Strategic planning** | V5 sends persistent objective/sub-objective, prior intent, actual outcomes and selected historical screenshots through a dedicated structured response contract. | VLM progress and applicability claims are uncalibrated; only GPT-6-Luna live integration has been exercised so far. | Compare structured strategic quality and model portability across V3-B/C. |
| **F6 — Controller development** | V6 can validate and execute model-generated Python controllers against visual observations inside a restricted persistent worker; generated actions and macros return to the shared executor. | Docker isolation is host-dependent; controller benchmark evidence awaits the standard run. | Measure controller contribution and retain successful source/trace provenance. |
| **F7 — Real-time execution** | Observation and CPU decisions continue on the 200 ms grid during background inference and controller operation; each generated decision has a 150 ms deadline and controller lifetime is capped at 120 s. | Chromium remains real-time, not lockstep; generated Python deadlines and sandbox startup add overhead. | Measure missed boundaries and controller latency under standard games. |
| **F8 — Performance assessment** | V5 action-effect history records action completion/errors, screenshot change, input events, scene transitions and macro end reasons; model response validity and usage are counted. | Screen change is not proof of task progress; valid schema does not guarantee useful strategy. | Correlate public visual progress evidence with outcomes while preserving evaluator isolation. |
| **F9 — Learning and adaptation** | Episode-local UCB uses repeated observed stagnation to reduce matched candidate priority; strategy facts persist across VLM requests and clear between episodes. | No cross-episode learning; action matching is exact-shape and visual effects are noisy. | Develop robust generalized effects and transfer in later milestones. |

V5.1 adds request-validated preferred/ineffective candidate IDs and recommended CPU
trial duration (F5/F6), stable execution IDs tied to actual dispatched inputs (F4/F8),
context-specific action-effect penalties (F4/F9), staged strategic-state commits (F1/F3),
and machine-readable macro conditions checked at execution time (F6/F7). Historical
context records actual input events and terminal execution status; it does not infer
objective reward from generic visual change. Positive macro age allows for measured
inference latency within the configured cap, while explicit zero expires immediately.
The model cannot alter memory or active controller state in its background task.

The full V5.1 automated suite passes 132 tests, and live GPT browser checks exercised
structured guidance and completed macros. The corrected standard benchmark scored
0.127105 with 4/4 scoring coverage; per-game scores and lifecycle measurements are in
`../experiments/V5.1.md` and the cumulative results table.

V4.1 measurements and the evaluator-isolated Blarglike input diagnostic are in
[`../experiments/V4.1.md`](../experiments/V4.1.md).

V5 live structured-response validation, temporal memory budgets and the standard
four-game results are in [`../experiments/V5.md`](../experiments/V5.md).

V6 adds API/source validation, a restricted persistent worker with no network and
resource limits, screenshot-driven controller decisions, explicit handoff and CPU
fallback, and execution-owned controller attribution. Verified reward attribution is
profile-scoped to V5.1/V6 so the default V2 explorer retains its historical behavior.
Targeted live results and standard-baseline status are recorded in
[`../experiments/V6.md`](../experiments/V6.md).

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
