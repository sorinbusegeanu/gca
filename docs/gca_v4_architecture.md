# GCA V4 architecture

**Scope:** The independent GCA V4 agent in `agents/_gcav4/`, registered as V4.5.2. This document describes the current runtime architecture; Git records implementation history.

## 1. Purpose and principles

GCA V4 is a **generalist browser-game agent** designed to maximize score from public game rules and screenshots. The strategic LLM interprets the game and supplies persistent behavioural guidance; the CPU observes current frames, chooses and executes individual actions, and learns from outcomes. LLM response latency therefore does not determine movement timing.

- **Independent version:** V4 has its own agent package, copied at inception from V3.x. Both versions may evolve independently. The game runtime, action dispatcher, and ABTI benchmark remain shared infrastructure.
- **Descriptor-based strategy:** The strategic LLM defines gameplay object classes by colour, shape and size, and assigns each class a behaviour and priority. The CPU independently detects, localizes and tracks individual instances of those classes, then decides how to move.
- **Current-frame decisions:** The CPU re-detects player and targets after action effects are observed rather than following stale LLM coordinates or movement sequences.
- **Exploration always available:** UCB selects actions before valid guidance exists and contributes to selection thereafter.
- **Game-independent mechanisms:** The same perception, action selection, navigation, and feedback mechanisms apply across games. Blarglike is the initial end-to-end validation game.

## 2. Runtime components

### 2.1 Instructions and memory

- **Public game rules and available controls** come from runtime metadata. The CPU initializes supported controls and executes actions; V9 does not define bindings, movement modes or named actions.
- **System, bootstrap, and dynamic prompts:** `prompt_v9.py` defines V9's strategic responsibilities, four consolidated strategic principles and its five-field incremental contract (`player`, `objects`, `measurements`, `memory`, and `gameplay_failures`). Game identity, rules and controls form the stable episode prompt. The dynamic prompt carries current strategy, recent measurements, execution feedback and memory; chronological screenshots are attached separately. `strategy.py` compacts the complete text request to 3,000 tokens; screenshots are budgeted separately.
- **Persistent strategic state:** V9 returns only changed player/object descriptions, visible measurements and new knowledge. `Strategy` merges object updates and measurements into CPU state; `BehaviourController` evaluates spatial relationships and executes actions using prioritized behaviours.
- **Episode and semantic memory:** V4 uses `agents/_gcav4/episode_memory.py` for validated, budgeted episode updates and compaction, and `agents/_gcav4/strategic_memory.py` for bounded persistent lessons. Relevant memory is deduplicated in asynchronous V9 requests. Evaluation and competition open the transferable memory for reading. Training callers can set `gcastarter_training_memory` to `true` in the agent configuration to consolidate lessons backed by verified outcomes at episode completion.

### 2.2 Tools

| Tool / mechanism | Responsibility | Current V4.5.2 status |
|---|---|---|
| Screenshot observation | Obtain the current rendered frame and source observation ID | Shared runtime, active |
| OpenCV perception | Named-colour HSV segmentation, confidence-weighted shape/size cues, connected components, learned appearance matching and time-bounded tracking | `perception.py`, active |
| Start/restart recognition | Identify title, restart and recovery controls from visible text and screen evidence | `start_restart.py`, active |
| Tesseract OCR | Recognize start/restart text asynchronously and bind results to source frames | `gameplay.py`, active; requires local Tesseract |
| Strategic LLM | Define gameplay object classes by colour, shape and size; assign behaviour and priority; report visible measurements and add useful knowledge | `strategy.py` and `prompt_v9.py`, active |
| Native input dispatch | Execute UCB keyboard/mouse actions and target-bound named gameplay actions through the shared GGA runtime | Active; named actions use validated supported keys/buttons |
| Execution verification | Correlate dispatched actions with execution status and before/after observations | Shared GGA action outcome plus V4 movement and target feedback |
| Spatial evaluation | Score action-conditioned player-target geometry and route feasibility | Direct bounding-box distance, overlap, interaction range and navigation outcomes |
| Movement dynamics | Learn displacement, velocity, acceleration, deceleration, momentum and rotation from validated movement | Action-conditioned short-horizon trajectories in `behaviour.py` |

**OCR division of responsibility:** Tesseract handles start/restart; the LLM reads score, resources, and gameplay failure messages. OpenCV handles gameplay objects and movement. PaddleOCR and gameplay-measurement OCR tools are absent from V4.

### 2.3 Execution environment

The official GGA runtime owns game execution, screenshots, allowed controls, action dispatch, and the game clock. The V4 policy is registered separately from the V3 agent. `agents/_gcav4/agent.py` owns the CPU explorer, strategy scheduler, behaviour controller, and episode lifecycle. `agents/_gcav4/gameplay.py` coordinates candidate scoring, action dispatch and score/reward plumbing.

Strategic calls use the configured LLM backend asynchronously; the first request is submitted as soon as active gameplay is established, without waiting for the recurring request interval, and the CPU continues selecting actions during inference. Requests default to four chronological screenshots: the newest frame plus up to three representative earlier frames selected for visual change. The LLM defines reusable gameplay object classes from visual descriptors (colour, shape and size), behaviour and priority. Independently, the CPU detects, localizes and tracks individual object instances in each current frame and uses those observations to choose supported actions. ABTI invokes the game and evaluates raw game score. V4.5.2 gameplay performance is not yet benchmarked.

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
4. Harvest completed V9 inference and atomically apply player/object updates, measurements and new memory; prepare later requests asynchronously. Context invalidation clears lifecycle-bound prompt state while the single in-flight request finishes; stale-context evidence is filtered before application.
5. Evaluate action-conditioned player-target geometry and short-horizon trajectories, then combine their behavioural value with existing UCB scores.
6. Dispatch one native action. Observe completion and fresh visual effects before selecting the next discrete movement.
7. Attribute objective outcomes to their originating action and target; retain uncertain combat/interaction effects until indicator evidence confirms or rejects them.

### 2.5 Checks

- **V9 response validation:** `prompt_v9.validate` checks the five-field incremental schema, visual descriptors, behaviour priorities, bounded measurements, new knowledge and observed gameplay failures. Unsupported fields such as action bindings and behaviour sequences are rejected.
- **Visual grounding:** Behaviour scoring depends on locating the controlled player and relevant current-frame targets. Multiple matching objects are tracked locally; action-correlated displacement helps disambiguate the player.
- **Action effectiveness:** The controller separates confirmed input, movement, visual effect, achievement, inconclusive effect and gameplay failure. Resource and combat/interaction evidence is deduplicated and correlated to action, target and measurement interval. The explorer learns from observed reward and verified target outcomes.
- **Lifecycle and source freshness:** Recovery checks use the current scene or validated screenshot evidence. Context changes require a confirmed lifecycle transition. A response crossing a confirmed restart may update reusable guidance, controls and player identity; measurements, screenshot-derived spatial guidance and action feedback stay bound to their source context.
- **Execution synchronization:** For discrete movement, the controller waits for movement completion/stability before generating another guided movement. Continuous motion is adjusted from fresh observations.

### 2.6 Enforcement

- The CPU owns action selection and the dispatcher executes only permitted native controls.
- Validated V9 object behaviours and priorities affect native CPU action scores. Controls come from game metadata and the LLM does not provide action bindings or executable code.
- The lifecycle controller determines when recovery inputs have ownership; gameplay actions run when active.
- UCB remains available whenever guidance is absent, ungrounded or ineffective.
- Episode activation clears strategic request state, player tracks, movement feedback, score baselines and lifecycle OCR evidence. The action history prioritizes pending feedback and recent unmeasured executions within its 512-record capacity. Debug request records are persisted at dispatch and linked to completion, failure, truncation or cancellation by request ID.
- V4 owns its runtime behaviour and execution path. It reuses validated episode and semantic memory utilities by interface; V3 gameplay controllers are not runtime dependencies.

## 3. V9 strategic response contract

The five-field contract in `prompt_v9.py` currently contains:

| Field | Meaning |
|---|---|
| `player` | Optional visual identity/descriptor update |
| `objects` | Incremental object class updates keyed by stable ID, with visual descriptors, a behaviour, priority, an indicator-to-expected-change mapping, or removal flag |
| `measurements` | Finite numeric objective values, using null when unreadable |
| `memory` | New useful knowledge as bounded text entries; the CPU deduplicates and retains existing knowledge |
| `gameplay_failures` | Visible failures as bounded descriptions with an `observed` flag; only observed entries enter gameplay feedback |

The configured `--max-words` budget applies to cumulative new `memory` text. Structured player and object definitions, measurements, and gameplay failures use their own field limits.

The LLM returns incremental class and strategy updates, not isolated movement commands or instance coordinates. `Strategy.submit` sends the newest screenshot and up to three selected prior screenshots by default; `Strategy.harvest` validates and applies valid response items independently. Each object update defines or changes a class using its visual descriptor (colour, shape and size), behaviour and priority, with optional indicator-to-expected-change mapping or removal. The CPU independently matches those class descriptors against current frames and maintains instance detections and tracks for navigation. Repeated definitions with the same visual descriptor and behaviour consolidate into one CPU guidance class. Invalid descriptors and measurement entries are discarded individually while valid updates remain applicable.

## 4. CPU perception, navigation and learning

### 4.1 Component-centric perception — target architecture

**Status:** Planned implementation. The existing runtime description below remains applicable until the refactoring is implemented.

**Principles:** Simplification and reuse. Make the existing `component_memory` the primary perception data structure. Reuse existing colour segmentation, component extraction, grouping, spatial association, frame-delta processing and lifecycle mechanisms.

The registry holds one record per physical component: persistent component ID, bounding box in screenshot coordinates, colour, shape, observed displacement, last seen and associated LLM descriptors. Existing tracking and cached visual attributes support these records.

```mermaid
flowchart TD
  F[Current screenshot] --> D[Frame delta and changed regions]
  D --> E[Extract and associate affected components]
  E --> R[Persistent component registry]
  R --> P[Player localization and motion evidence]
  R --> O[Descriptor matching and object identification]
  P --> B[Existing behaviour evaluation]
  O --> B
```

Implementation stages:

1. **Shared component extraction:** Extract physical components once per required colour and region for an observation. Populate the existing registry before descriptor filtering. Reuse existing grouping and association.
2. **Incremental registry updates:** Reuse unchanged records and identities directly. Update moved, changed, newly visible and disappeared components using existing frame-delta and lifecycle mechanisms. Retain periodic full-frame reconciliation.
3. **Shared consumers:** Descriptor detection and motion detection consume the same registered components and observed displacement. Consolidate overlapping descriptor-specific detection, tracking and cache responsibilities into the registry.

Validate each stage against the matched four-game baseline using P00–P10 and the existing gameplay effectiveness metrics. P00 measures elapsed time from GGA providing the screenshot to GCA returning the action to GGA.

Shape recognition, fragment grouping and player-localization accuracy improvements follow separately after the shared pipeline is operational and benchmarked.

### 4.2 Existing perception, navigation and learning


`perception.py` maps named colours to HSV ranges, segments pixels with OpenCV, finds connected components, and uses shape and size as confidence modifiers. It incrementally reuses detections in unchanged screenshot regions and periodically reconciles the full frame. Component IDs are shared across matching descriptors; the behaviour controller uses them for player continuity and duplicate-target consolidation. Track identity can be reacquired through short visual gaps using the elapsed-time bound. `behaviour.py` locates the player by colour/shape/size, fixed screen anchor or cursor; for multiple visual matches it uses recent movement correlations and shared component displacement. Camera phase correlation runs when grayscale frame-delta coverage indicates widespread movement.

For each action candidate, `BehaviourController.evaluate` scores a predicted trajectory against direct player-target geometry. Distance to target bounds drives attraction, threat repulsion and interaction range; approach scoring favours entering a target region, while avoid scoring measures displacement from the occupied region and player footprint. Strategic priority, target confidence and Kalman forecast uncertainty weight each target's direct action effect. Navigation independently handles known blocked locations. The controller also publishes player-relative position, bearing, region distance, relative velocity and forecast uncertainty. Confirmed actions update action-conditioned displacement, velocity, acceleration/deceleration, momentum and rotation samples. `combine_scores` retains the existing normalized UCB/behaviour arbitration.

`Detector.detect` predicts each descriptor-local track with a constant-velocity Kalman state and actual elapsed time between observations. A spatial index proposes nearby tracks; deterministic local matching consumes the lowest-cost eligible candidate-track edges, using predicted distance, bounding-box overlap, size and available appearance similarity. Its Kalman update maintains a consistent position, velocity and covariance posterior using Joseph covariance stabilization. Track metadata includes persistent ID, position, velocity, confidence, age, last observation time and uncertainty; missed detections remain available for reacquisition within a 2.5-second bound. Action-correlated player identification remains in the behaviour controller.

The persistent detector ID is authoritative in behaviour evaluation. When a selected or failed target is validly reassociated to a new detector ID, target progress, failure, pending evidence and action references move to that ID one-to-one; the `Object` ID is not rewritten. Previously resolved IDs stay resolved, while a newly created detector ID remains a distinct target.

`BehaviourController.observe` tracks completed movement, blocked controls, target movement and outcomes. Reliable player positions become nodes in an episode-local directed transition graph. Confirmed transitions retain their control inputs and observed execution costs; failed transitions mark a local direction blocked. Traversal costs incorporate action duration, accumulated node revisit counts and active obstacle pressure. When adaptive spatial resolution crosses its rebuild threshold, movement edges, blocked directions, frontier visits, oscillation history, and node visit totals are rebuilt against the same cell size; colliding old cells' visit counts are summed. Immediate target-distance change drives per-action progress; cumulative progress is tracked separately, and reversals following an improvement count as no sustained progress. Confirmed input with reliable localization but no displacement is reported as blocked movement and increases the affected target's failure count. Proximity (`reached`) is navigation feedback only and does not resolve collection or clear recovery failures; repeated near-target no-progress actions build toward recovery.

Navigation remains reactive while direct movement makes progress, the target moves, or precise positioning is needed. Moving-target classification uses confidence-weighted velocity in screen units per second rather than per-observation displacement, so the decision is stable across observation rates. After a blocked direction, confirmed stagnation or a repeated closed transition cycle, NetworkX A* searches known traversable transitions toward the selected target. If A* can reach only the current node during recovery, frontier exploration selects a reachable alternative probe even when the player is close to the target; proximity feedback does not clear recovery eligibility or confirm collection. A* excludes active blocked and oscillating controls and penalizes revisited or obstacle-constrained nodes; target attraction ranks reachable target-adjacent goals. Frontier travel costs share one shortest-path traversal per planning cycle and reuse obstacle pressure computed for the graph. Equivalent prediction horizons reuse one navigation plan across CPU candidate actions. Predicted target positions and final mouse coordinates are clamped to the playable viewport. During A* or frontier recovery, CPU arbitration selects among viable actions matching the recovery route, so UCB exploration cannot cancel a recovery decision. Updated movement evidence can invalidate a route and trigger replanning.

The CPU revalidates current object positions against each observation, evaluates spatial relationships and selects supported actions using behavioural priorities and learned action values.

## 5. Reward and feedback

The CPU explorer maintains UCB statistics and receives game outcome and visual evidence. V9 reports visible objective measurements; `Strategy.harvest` validates and forwards source-bound values into gameplay reward plumbing. The score is cumulative, with a last valid reading retained when a new measurement is null, subject to episode/context resets. The LLM does not report gameplay failures as a separate text field.

Behaviour feedback includes immediate and cumulative distance progress, proximity, blocked movement, localization confidence and target-specific outcomes. Equivalent outcomes are sent as counts while recent achievements, failures and recovery state remain available. Collection and interaction outcomes use current visual evidence and objective changes. Resource deltas and target rewards are deduplicated by request/action identity. Critical-resource urgency remains separate from ordinary strategic priority. V9 evaluates this feedback asynchronously while the CPU continues acting.

The CPU's gameplay perception independently detects, localizes and tracks individual object instances from each current frame; strategic class descriptors guide class-specific behaviour and priority weighting without supplying instance locations. Fresh detections and tracks supply locations for navigation. Expected indicator changes are evaluated only against measurement deltas correlated with target actions, and unevaluable effects do not remove otherwise valid guidance. Gameplay perception, navigation and controls remain CPU driven.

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
| `prompt_v9.py` | V9 prompt, five-field incremental response contract and validation |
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

V4.5.2 has focused regression coverage for V9 incremental response application, first-active request scheduling, screenshot selection and feedback aggregation. Named actions remain available only through V8. Gameplay score impact for the V9 prompt simplification has not been benchmarked.
