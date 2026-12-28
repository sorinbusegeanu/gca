# GCA V4 architecture

**Scope:** The independent GCA V4 agent in `agents/_gcav4/`, registered as V4.5.2. This document describes the current runtime architecture; Git records implementation history.

## 1. Purpose and principles

GCA V4 is a **generalist browser-game agent** designed to maximize score from public game rules and screenshots. The strategic LLM interprets the game and supplies persistent behavioural guidance; the CPU observes current frames, chooses and executes individual actions, and learns from outcomes. LLM response latency therefore does not determine movement timing.

- **Independent version:** V4 has its own agent package, copied at inception from V3.x. Both versions may evolve independently. The game runtime, action dispatcher, and ABTI benchmark remain shared infrastructure.
- **Semantic rather than scripted strategy:** The LLM describes what to approach, collect, avoid, attack, or interact with; the CPU decides how to move. Guidance can remain valid across many frames and multiple objects.
- **Current-frame decisions:** The CPU re-detects player and targets after action effects are observed rather than following stale LLM coordinates or movement sequences.
- **Exploration always available:** UCB selects actions before valid guidance exists and contributes to selection thereafter.
- **Game-independent mechanisms:** The same perception, action selection, navigation, and feedback mechanisms apply across games. Blarglike is the initial end-to-end validation game.

## 2. Runtime components

### 2.1 Instructions and memory

- **Public game rules and available controls** come from the runtime's game and player context; the LLM uses these to infer gameplay objectives and semantic key bindings.
- **System, bootstrap, and dynamic prompts:** `prompt_v9.py` defines the V9 system instruction, stable episode-bootstrap template, dynamic user template, structured response schema, and validation. The system message and bootstrap message (game identity, rules, and available controls) form the stable two-message Strata prefix; the dynamic message carries current strategy, visual candidates, measurements, execution feedback, memory, and attached screenshots. `strategy.py` compacts the complete three-message text request to 3,000 tokens; screenshots are budgeted separately. Strata cached-token usage remains part of inference metrics.
- **Persistent strategic state:** V9 returns the complete current guidance, optional named actions and conditional behaviour stages, findings and evidence-bound memory updates. `Strategy` retains measurements; `BehaviourController` holds current guidance, sequence state and short-horizon observations.
- **Episode and semantic memory:** V4 uses `agents/_gcav4/episode_memory.py` for validated, budgeted episode updates and compaction, and `agents/_gcav4/strategic_memory.py` for bounded persistent lessons. Relevant memory is deduplicated in asynchronous V9 requests; verified outcomes are consolidated at episode completion.

### 2.2 Tools

| Tool / mechanism | Responsibility | Current V4.5.2 status |
|---|---|---|
| Screenshot observation | Obtain the current rendered frame and source observation ID | Shared runtime, active |
| OpenCV perception | Named-colour HSV segmentation, confidence-weighted shape/size cues, connected components, learned appearance matching and time-bounded tracking | `perception.py`, active |
| Start/restart recognition | Identify title, restart and recovery controls from visible text and screen evidence | `start_restart.py`, active |
| Tesseract OCR | Recognize start/restart text asynchronously and bind results to source frames | `gameplay.py`, active; requires local Tesseract |
| Strategic LLM | Interpret screenshots, rules, player/target identities, semantic candidate roles, named gameplay actions, HUD readings and failures | `strategy.py` and `prompt_v9.py`, active |
| Native input dispatch | Execute UCB keyboard/mouse actions and target-bound named gameplay actions through the shared GGA runtime | Active; named actions use validated supported keys/buttons |
| Execution verification | Correlate dispatched actions with execution status and before/after observations | Shared GGA action outcome plus V4 movement and target feedback |
| Spatial evaluation | Combine objectives, threats, obstacles, interaction range, priority and uncertainty across detected objects | NumPy grids with SciPy distance transforms and Gaussian filtering |
| Movement dynamics | Learn displacement, velocity, acceleration, deceleration, momentum and rotation from validated movement | Action-conditioned short-horizon trajectories in `behaviour.py` |

**OCR division of responsibility:** Tesseract handles start/restart; the LLM reads score, resources, and gameplay failure messages. OpenCV handles gameplay objects and movement. PaddleOCR and gameplay-measurement OCR tools are absent from V4.

### 2.3 Execution environment

The official GGA runtime owns game execution, screenshots, allowed controls, action dispatch, and the game clock. The V4 policy is registered separately from the V3 agent. `agents/_gcav4/agent.py` owns the CPU explorer, strategy scheduler, behaviour controller, and episode lifecycle. `agents/_gcav4/gameplay.py` coordinates candidate scoring, action dispatch and score/reward plumbing.

Strategic calls use the configured LLM backend asynchronously; the first request is submitted as soon as active gameplay is established, without waiting for the recurring request interval, and the CPU continues selecting actions during inference. Requests default to four chronological screenshots: the newest frame plus up to three representative earlier frames selected for visual change. The newest screenshot is annotated with candidate boxes tied to current OpenCV detections and tracker IDs. V9 may assign object types, gameplay roles, behaviours and named actions to those candidates, or return a normalized box for a missed object. Candidate references are validated against the originating screenshot before a response is committed. ABTI invokes the game and evaluates raw game score. V4.5.2 gameplay performance is not yet benchmarked.

### 2.4 Control flow

```mermaid
flowchart TD
  G[Game runtime: screenshot and public rules] --> L[Lifecycle recognition: start / restart]
  G --> P[OpenCV: player and targets]
  G --> S[Asynchronous V9 LLM request]
  S --> V[Validate and install persistent guidance]
  V --> B[Behavioural attraction / repulsion]
  P --> B
  L --> A{Active gameplay?}
  A -->|Yes| U[UCB action values]
  B --> C[Blend behavioural and UCB scores]
  U --> C
  C --> E[Select native action]
  E --> X[Shared input dispatcher]
  X --> G
  G --> F[Observed movement, objectives and score]
  F --> U
  F --> S
  A -->|Start / restart| R[Recovery input]
  R --> X
```

1. Receive a current frame, context and previous action result.
2. Recognize lifecycle state and handle a start/restart opportunity when present.
3. While active, update the CPU explorer and OpenCV-based player/target observations.
4. Harvest completed V9 inference and atomically apply guidance, named actions, behavioural stages, measurements and memory updates; prepare later requests asynchronously. Invalidation cancels the obsolete HTTP task and releases its scheduling slot.
5. Build multi-object spatial costs and action-conditioned short-horizon trajectories, then combine their behavioural value with existing UCB scores.
6. Dispatch one native action. Observe completion and fresh visual effects before selecting the next discrete movement.
7. Attribute objective outcomes to their originating action and target; retain uncertain combat/interaction effects until indicator evidence confirms or rejects them.

### 2.5 Checks

- **V9 response validation:** `prompt_v9.validate` checks the schema, named colours, supported controls and action bindings, finite measurements, plan limits, target-bound outcome associations, and bounded declarative conditions and memory operations. Visual localization requires an identity and fixed localization requires an anchor. An uncertain player is normalized to `unknown`, or replaced with prior validated localization, while other valid response fields remain applicable.
- **Visual grounding:** Behaviour scoring depends on locating the controlled player and relevant current-frame targets. Multiple matching objects are tracked locally; action-correlated displacement helps disambiguate the player.
- **Action effectiveness:** The controller separates confirmed input, movement, visual effect, achievement, inconclusive effect and gameplay failure. Resource and combat/interaction evidence is deduplicated and correlated to action, target and measurement interval. The explorer learns from observed reward and verified target outcomes.
- **Lifecycle and source freshness:** Recovery checks use the current scene or validated screenshot evidence. Context changes require a confirmed lifecycle transition. A response crossing a confirmed restart may update reusable guidance, controls and player identity; measurements, screenshot-derived spatial guidance and action feedback stay bound to their source context.
- **Execution synchronization:** For discrete movement, the controller waits for movement completion/stability before generating another guided movement. Continuous motion is adjusted from fresh observations.

### 2.6 Enforcement

- The CPU owns action selection and the dispatcher executes only permitted native controls.
- Validated V9 guidance affects native CPU action scores. Named actions are declarative bindings to supported keys or mouse buttons; the LLM does not provide movement sequences or executable code.
- The lifecycle controller determines when recovery inputs have ownership; gameplay actions run when active.
- UCB remains available whenever guidance is absent, ungrounded or ineffective.
- Episode resets invalidate stale strategic requests, player tracks and movement feedback. Debug request records are persisted at dispatch and linked to completion, failure, truncation or cancellation by request ID.
- V4 owns its runtime behaviour and execution path. It reuses validated episode and semantic memory utilities by interface; V3 gameplay controllers are not runtime dependencies.

## 3. V9 strategic response contract

The contract in `prompt_v9.py` currently contains:

| Field | Meaning |
|---|---|
| `player` | `mode` = `visual`, `fixed`, `cursor`, or `unknown`; visual needs an identity and fixed needs an anchor |
| `controls` | Movement keys/directions, discrete/continuous motion, aim, attack/interact/shoot bindings, and optional named key/mouse actions such as dig or construct |
| `guidance` | `collect`, `avoid`, `approach`, `attack`, or `interact` target descriptors with priority 0–1 and an optional named action |
| `resource_associations` | Required list pairing visual target descriptors with the exact objective indicator and a nullable critical threshold in indicator units |
| `outcome_associations` | Optional combat/interaction target mapping to objective indicators and expected change direction (`increase`, `decrease`, or `any`) |
| `behaviour_sequence` | Optional declarative stages with start, success and interruption conditions, bounded attempts and an optional named action; the CPU tracks pending/running/succeeded/failed/skipped stage state |
| `memory_updates` | Optional bounded episode-memory operations applied with the accepted strategy |
| `shoot` | Independent repeated-fire instruction |
| `gameplay_plan` | Short strategy, maximum 50 words |
| `strategic_findings` | Short observations and conclusions |
| `score` | Current numerical score or null when unreadable |
| `objective_indicators` | Score/resource indicator definitions and normalized screen regions |
| `indicator_values` | Current observed resource values, with optional maxima |
| `gameplay_failures` | Visible failure messages |

The LLM returns the **complete updated strategy**, not isolated movement commands. `Strategy.submit` sends the newest screenshot and up to three selected prior screenshots by default; `Strategy.harvest` validates and applies the response. Visual localization requires an identity and fixed localization requires an anchor. If a response cannot establish localization, the controller retains prior validated player information when available and still applies independently valid guidance and measurements.

## 4. CPU perception, navigation and learning

`perception.py` maps named colours to HSV ranges, segments pixels with OpenCV, finds connected components, and uses shape and size as confidence modifiers. Track identity can be reacquired through short visual gaps using the elapsed-time bound. `behaviour.py` locates the player by colour/shape/size, fixed screen anchor or cursor; for multiple visual matches it uses recent movement correlations.

For each action candidate, `BehaviourController.evaluate` scores a four-point predicted trajectory against a shared 2-D cost map. SciPy distance transforms and Gaussian filtering combine attraction to relevant objectives, threat repulsion, interaction range and known blocked locations. Strategic priority, target confidence and Kalman forecast uncertainty weight those costs. The controller also publishes player-relative position, bearing, distance, relative velocity and forecast uncertainty. Confirmed actions update action-conditioned displacement, velocity, acceleration/deceleration, momentum and rotation samples. `combine_scores` retains the existing normalized UCB/behaviour arbitration.

`Detector.detect` predicts each descriptor-local track with a constant-velocity Kalman state and actual elapsed time between observations. SciPy's global linear assignment first maximizes the number of spatially and size-eligible associations, then minimizes predicted-position and size costs. Its Kalman update maintains a consistent position, velocity and covariance posterior using Joseph covariance stabilization. Track metadata includes persistent ID, position, velocity, confidence, age, last observation time and uncertainty; missed detections remain available for reacquisition within a 2.5-second bound. Action-correlated player identification remains in the behaviour controller.

The persistent detector ID is authoritative in behaviour evaluation. When a selected or failed target is validly reassociated to a new detector ID, target progress, failure, pending evidence and action references move to that ID one-to-one; the `Object` ID is not rewritten. Previously resolved IDs stay resolved, while a newly created detector ID remains a distinct target.

`BehaviourController.observe` tracks completed movement, blocked controls, target movement and outcomes. Reliable player positions become nodes in an episode-local directed transition graph. Confirmed transitions retain their control inputs and observed execution costs; failed transitions mark a local direction blocked. Traversal costs incorporate action duration, accumulated node revisit counts and active obstacle pressure. When adaptive spatial resolution crosses its rebuild threshold, movement edges, blocked directions, frontier visits, oscillation history, and node visit totals are rebuilt against the same cell size; colliding old cells' visit counts are summed. Immediate target-distance change drives per-action progress; cumulative progress is tracked separately, and reversals following an improvement count as no sustained progress. Confirmed input with reliable localization but no displacement is reported as blocked movement and increases the affected target's failure count. Proximity (`reached`) is navigation feedback only and does not resolve collection or clear recovery failures; repeated near-target no-progress actions build toward recovery.

Navigation remains reactive while direct movement makes progress, the target moves, or precise positioning is needed. Moving-target classification uses confidence-weighted velocity in screen units per second rather than per-observation displacement, so the decision is stable across observation rates. After a blocked direction, confirmed stagnation or a repeated closed transition cycle, NetworkX A* searches known traversable transitions toward the selected target. If A* can reach only the current node during recovery, frontier exploration selects a reachable alternative probe even when the player is close to the target; proximity feedback does not clear recovery eligibility or confirm collection. A* excludes active blocked and oscillating controls and penalizes revisited or obstacle-constrained nodes; target attraction ranks reachable target-adjacent goals. Frontier travel costs share one shortest-path traversal per planning cycle and reuse obstacle pressure computed for the graph. Equivalent prediction horizons reuse one navigation plan across CPU candidate actions. Predicted target positions and final mouse coordinates are clamped to the playable viewport. During A* or frontier recovery, CPU arbitration selects among viable actions matching the recovery route, so UCB exploration cannot cancel a recovery decision. Updated movement evidence can invalidate a route and trigger replanning.

Conditional V9 stages are declarative. The CPU checks their start, success and interruption conditions against fresh observations, measurements and verified outcomes, then routes target-bound named key/mouse actions through the existing UCB/behaviour arbitration and dispatcher. Actions are restricted to supported inputs; retry counts are bounded by the response contract. When the player is not localized, a visible target-bound named action can still be dispatched at that object's current visual position.

## 5. Reward and feedback

The CPU explorer maintains UCB statistics and receives game outcome and visual evidence. The LLM supplies nullable score, HUD resource values, and failure messages through V9; `Strategy.harvest` validates and forwards source-bound measurements into existing gameplay reward plumbing. The score is cumulative, with a last valid reading retained when a new measurement is null, subject to episode/context resets.

Behaviour feedback includes immediate and cumulative distance progress, proximity, blocked movement, localization confidence and target-specific outcomes. Equivalent outcomes are sent as counts while recent achievements, failures and recovery state remain available. Collection requires disappearance near the player plus positive evidence for its exact associated resource. For combat and interaction, target disappearance is only a visual effect; an associated, action-attributed indicator change confirms achievement. Opposite changes count as failure when an expected direction is declared. Ambiguous evidence remains pending. Resource deltas and target rewards are deduplicated by request/action identity. Critical-resource urgency remains separate from ordinary strategic priority. V9 guidance and evidence-backed adaptation run asynchronously while the CPU continues acting.

`BehaviourController.visual_candidates()` publishes screenshot-scoped IDs, pixel boxes, centres and tracked motion from the existing HSV/contour detector, including a localized player candidate. `visual_annotation.py` draws candidate marks on the matching screenshot in asynchronous request preparation. V9 can attach object type, gameplay role, behaviour, priority and named action to a candidate, or identify a missed object with a normalized box and target descriptor. Candidate IDs cannot be reused against another screenshot. Accepted semantics commit with the strategy and teach the CPU detector from the original unannotated crop. Track-specific roles, priorities and actions follow detector identities into target selection; ambiguous descriptor-wide roles are not applied to new tracks. `Detector` retains up to four appearance examples for each of at most twelve descriptors, combines colour histogram, template and shape similarity with confidence, and adds template matches to the existing gated Hungarian/Kalman association path for changed appearances and reacquisition. Gameplay perception and navigation remain CPU driven.

## 6. Design decisions D01–D09

| Decision | V4 rule |
|---|---|
| D01 — Object descriptions | Use named colours with optional shape/size; CPU resolves HSV ranges and multiple matches. |
| D02 — Player location | Support `visual`, `fixed`, and `cursor` modes; use action correlation when visual matches are ambiguous. |
| D03 — Reliability | Continuously validate player, targets and controls; attenuate repeatedly ineffective guidance. |
| D04 — Arbitration | Blend normalized UCB and behavioural scores; use UCB throughout gameplay. |
| D05 — Guidance | LLM supplies `collect`, `avoid`, `approach`, `attack`, `interact`, and independent `shoot` guidance; each behavioural target carries a 0–1 priority used immediately by CPU scoring. |
| D06 — Controls | LLM interprets rules into supported controls; CPU learns action effects from observed frames. |
| D07 — Navigation | Use reactive movement for sustained progress and moving targets, NetworkX A* over confirmed transitions with visit/obstacle costs, and frontier exploration when no known route is available. During recovery, choose a viable route control and validate each executed transition visually. |
| D08 — Progress | Use observed distance, disappearance, score/resource, combat and interaction changes to assess effectiveness; continue persistent goals after individual successes. |
| D09 — Synchronization | Observe, select, execute and re-observe; synchronize discrete movement, adjust continuous movement and shooting using current feedback. |

## 7. Package ownership

| File | Responsibility |
|---|---|
| `agent.py` | Top-level V4 policy, lifecycle, backend and episode-memory wiring |
| `prompt_v9.py` | V9 prompt, named action/condition contract and response validation |
| `strategy.py` | Asynchronous requests, atomic response application, outcome attribution and memory updates |
| `perception.py` | OpenCV colour/shape/size detection, global association and Kalman tracks |
| `behaviour.py` | Spatial costs, learned movement dynamics, navigation, sequence execution and verified target feedback |
| `cpu.py` | Native UCB explorer and reward bookkeeping |
| `gameplay.py` | Per-frame lifecycle coordination, candidate scoring, native dispatch and reward measurement |
| `start_restart.py` | Lifecycle recognition and recovery decisions |
| `episode_memory.py` | Validated episode entries, budgets, deduplication and compaction |
| `strategic_memory.py` | Persistent semantic lesson retrieval and consolidation |

V4 consumes only permitted screenshot observations, public controls and execution feedback for gameplay decisions. It does not import V3 gameplay controllers or generated script executors.

## 8. Validation status

V4.5.2 has focused regression coverage for V9 localization fallback and response application, named actions, first-active request scheduling, screenshot selection, feedback aggregation and appearance-template integration. Gameplay score impact has not been benchmarked for this version.
