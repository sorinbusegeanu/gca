# GCA V4 architecture

**Scope:** The independent V4 agent in `agents/_gcav4/`, registered as V4.2.3. This document records its current implementation and validation status.

## 1. Purpose and principles

GCA V4 is a **generalist browser-game agent** designed to maximize score from public game rules and screenshots. The strategic LLM interprets the game and supplies persistent behavioural guidance; the CPU observes current frames, chooses and executes individual actions, and learns from outcomes. LLM response latency therefore does not determine movement timing.

- **Independent version:** V4 has its own agent package, copied at inception from V3.x. Both versions may evolve independently. The game runtime, action dispatcher, and ABTI benchmark remain shared infrastructure.
- **Semantic rather than scripted strategy:** The LLM describes what to approach, collect, avoid, attack, or interact with; the CPU decides how to move. Guidance can remain valid across many frames and multiple objects.
- **Current-frame decisions:** The CPU re-detects player and targets after action effects are observed rather than following stale LLM coordinates or movement sequences.
- **Exploration always available:** UCB selects actions before valid guidance exists and contributes to selection thereafter.
- **Game-independent mechanisms:** The same perception, action selection, navigation, and feedback mechanisms apply across games. Blarglike is the initial end-to-end validation game.

## 2. Six agent harness building blocks

### 2.1 Instructions and memory

- **Public game rules and available controls** come from the runtime's game and player context; the LLM uses these to infer gameplay objectives and semantic key bindings.
- **System and user prompts:** `prompt_v8.py` defines the V8 instruction, structured response schema, and validation. `strategy.py` sends the public rules, allowed keys/buttons, prior guidance, recent behavioural outcomes, and chronological screenshots.
- **Persistent strategic state:** V8 returns a concise `gameplay_plan`, `strategic_findings`, and complete current guidance. `Strategy` retains its most recent measurements; `BehaviourController` holds the accepted strategy and short-horizon observations.
- **Memory modules:** `episode_memory.py` and `strategic_memory.py` were copied into V4 from V3.x. The active V8 request in `strategy.py` presently passes a compact feedback object rather than those modules' full memory format. Any future V4 memory integration should be explicit and specific to V4.

### 2.2 Tools

| Tool / mechanism | Responsibility | Current V4.2.3 status |
|---|---|---|
| Screenshot observation | Obtain the current rendered frame and source observation ID | Shared runtime, active |
| OpenCV perception | Named-colour HSV segmentation, confidence-weighted shape/size cues, connected components and time-bounded tracking | `perception.py`, active |
| Start/restart recognition | Identify title, restart and recovery controls from visible text and screen evidence | `start_restart.py`, active |
| Tesseract OCR | Recognize start/restart text asynchronously and bind results to source frames | `gameplay.py`, active; requires local Tesseract |
| Strategic LLM | Interpret screenshots, game rules, player/target identities, control semantics, HUD readings and failures | `strategy.py` and `prompt_v8.py`, active |
| Native input dispatch | Execute keyboard and mouse actions through the shared GGA runtime | Active; CPU arms map directly to canonical actions |
| Execution verification | Correlate dispatched actions with execution status and before/after observations | Shared GGA action outcome plus V4 movement feedback |

**OCR division of responsibility:** Tesseract handles start/restart; the LLM reads score, resources, and gameplay failure messages. OpenCV handles gameplay objects and movement. PaddleOCR and gameplay-measurement OCR tools are absent from V4.

### 2.3 Execution environment

The official GGA runtime owns game execution, screenshots, allowed controls, action dispatch, and the game clock. The V4 policy is registered separately from the V3 agent. `agents/_gcav4/agent.py` owns the CPU explorer, strategy scheduler, behaviour controller, and episode lifecycle. `agents/_gcav4/gameplay.py` currently contains the decision coordination and score-reward plumbing.

Strategic calls use the configured LLM backend asynchronously; the CPU continues selecting actions during an in-flight request. ABTI invokes the game and evaluates raw game score. The V4.0.1 end-to-end Blarglike run is retained in its benchmark artifacts and ABTI reports.

### 2.4 Control flow

```mermaid
flowchart TD
  G[Game runtime: screenshot and public rules] --> L[Lifecycle recognition: start / restart]
  G --> P[OpenCV: player and targets]
  G --> S[Asynchronous V8 LLM request]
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
4. Harvest any completed V8 inference and install accepted behavioural guidance; request the next strategic update independently of action selection.
5. Score eligible CPU actions with UCB plus behavioural attraction/repulsion, then dispatch one action.
6. Observe physical completion and visual effects before choosing the next discrete movement; use fresh frames to adjust continuous motion.
7. Apply verified reward evidence, update movement effectiveness, and include compact outcomes in the next strategic request.

### 2.5 Checks

- **V8 response validation:** `prompt_v8.validate` checks the exact JSON fields, named colours, permissible controls, player localization requirements, finite measurements, and a 50-word plan limit.
- **Visual grounding:** Behaviour scoring depends on locating the controlled player and relevant current-frame targets. Multiple matching objects are tracked locally; action-correlated displacement helps disambiguate the player.
- **Action effectiveness:** The controller measures player displacement, changing distances, target disappearance near the player, blocked movement, and physical action status. The explorer learns from observed reward.
- **Lifecycle and source freshness:** Recovery checks use the current scene or validated screenshot evidence. LLM measurements are bound to their originating observation and gameplay context.
- **Execution synchronization:** For discrete movement, the controller waits for movement completion/stability before generating another guided movement. Continuous motion is adjusted from fresh observations.

### 2.6 Enforcement

- The CPU owns action selection and the dispatcher executes only permitted native controls.
- Validated V8 guidance affects action scores rather than directly executing arbitrary LLM-generated movement scripts.
- The lifecycle controller determines when recovery inputs have ownership; gameplay actions run when active.
- UCB remains available whenever guidance is absent, ungrounded or ineffective.
- Episode resets invalidate stale strategic requests, player tracks and movement feedback.
- V4 should rely on its own implementation modules; V3 gameplay modules are not runtime dependencies. Shared game/runtime infrastructure remains reusable.

## 3. V8 strategic response contract

The contract in `prompt_v8.py` currently contains:

| Field | Meaning |
|---|---|
| `player` | `mode` = `visual`, `fixed`, or `cursor`; `identity` = named colour and optional shape/size; `anchor` for fixed position |
| `controls` | Movement keys and directions, discrete/continuous motion, aiming mode and attack/interact/shoot bindings |
| `guidance` | Array of `collect`, `avoid`, `approach`, `attack`, `interact` instructions with visual target descriptors and numeric priority from 0 to 1 |
| `resource_associations` | Required list pairing visual target descriptors with the exact objective indicator and a nullable critical threshold in indicator units |
| `shoot` | Independent repeated-fire instruction |
| `gameplay_plan` | Short strategy, maximum 50 words |
| `strategic_findings` | Short observations and conclusions |
| `score` | Current numerical score or null when unreadable |
| `objective_indicators` | Score/resource indicator definitions and normalized screen regions |
| `indicator_values` | Current observed resource values, with optional maxima |
| `gameplay_failures` | Visible failure messages |

The LLM returns the **complete updated guidance**, not isolated movement commands. The active implementation uses `Strategy.submit` to send the configured number of chronological screenshots and `Strategy.harvest` to validate responses and feed both guidance and observations into gameplay.

## 4. CPU perception, navigation and learning

`perception.py` maps named colours to HSV ranges, segments pixels with OpenCV, finds connected components, and uses shape and size as confidence modifiers. Track identity can be reacquired through short visual gaps using the elapsed-time bound. `behaviour.py` locates the player by colour/shape/size, fixed screen anchor or cursor; for multiple visual matches it uses recent movement correlations.

For each action candidate, `BehaviourController.evaluate` estimates displacement and target-distance improvement against constant-velocity Kalman predictions at the expected execution time. Detected objects retain their measured location for immediate localization and expose filtered position, velocity, and covariance together for future prediction. Prediction uncertainty attenuates guidance confidence. `collect` and `approach` attract the player; `avoid` repels from predicted threat positions; `attack` and `interact` use predicted aim positions and declared bindings. Independent shooting can augment movement. `combine_scores` normalizes UCB and behavioural scores before combining them, with guidance influence controlled by confidence and observed effectiveness.

`Detector.detect` predicts each descriptor-local track with a constant-velocity Kalman state and actual elapsed time between observations. SciPy's global linear assignment first maximizes the number of spatially and size-eligible associations, then minimizes predicted-position and size costs. Its Kalman update maintains a consistent position, velocity and covariance posterior using Joseph covariance stabilization. Track metadata includes persistent ID, position, velocity, confidence, age, last observation time and uncertainty; missed detections remain available for reacquisition within a 2.5-second bound. Action-correlated player identification remains in the behaviour controller.

The persistent detector ID is authoritative in behaviour evaluation. When a selected or failed target is validly reassociated to a new detector ID, target progress, failure, pending evidence and action references move to that ID one-to-one; the `Object` ID is not rewritten. Previously resolved IDs stay resolved, while a newly created detector ID remains a distinct target.

`BehaviourController.observe` tracks completed movement, blocked controls, target movement and outcomes. Reliable player positions become nodes in an episode-local directed transition graph. Confirmed transitions retain their control inputs and observed execution costs; failed transitions mark a local direction blocked. Traversal costs incorporate action duration, accumulated node revisit counts and active obstacle pressure. When adaptive spatial resolution crosses its rebuild threshold, movement edges, blocked directions, frontier visits, oscillation history, and node visit totals are rebuilt against the same cell size; colliding old cells' visit counts are summed. Immediate target-distance change drives per-action progress; cumulative progress is tracked separately, and reversals following an improvement count as no sustained progress. Confirmed input with reliable localization but no displacement is reported as blocked movement and increases the affected target's failure count. Proximity (`reached`) is navigation feedback only and does not resolve collection or clear recovery failures; repeated near-target no-progress actions build toward recovery.

Navigation remains reactive while direct movement makes progress, the target moves, or precise positioning is needed. Moving-target classification uses confidence-weighted velocity in screen units per second rather than per-observation displacement, so the decision is stable across observation rates. After a blocked direction, confirmed stagnation or a repeated closed transition cycle, NetworkX A* searches known traversable transitions toward the selected target. If A* can reach only the current node during recovery, frontier exploration selects a reachable alternative probe even when the player is close to the target; proximity feedback does not clear recovery eligibility or confirm collection. A* excludes active blocked and oscillating controls and penalizes revisited or obstacle-constrained nodes; target attraction ranks reachable target-adjacent goals. Frontier travel costs share one shortest-path traversal per planning cycle and reuse obstacle pressure computed for the graph. Equivalent prediction horizons reuse one navigation plan across CPU candidate actions. Predicted target positions and final mouse coordinates are clamped to the playable viewport. During A* or frontier recovery, CPU arbitration selects among viable actions matching the recovery route, so UCB exploration cannot cancel a recovery decision. Updated movement evidence can invalidate a route and trigger replanning.

V4.2.3 adds regression coverage for animated irregular sprite detection, bounded track reacquisition, route controls reaching the action dispatcher, target failure persistence and measurement-driven recovery, critical-resource priority promotion and restoration, and navigation feedback publication. A matched 120-second Blarglike run is required to assess gameplay score impact.

## 5. Reward and feedback

The CPU explorer maintains UCB statistics and receives game outcome and visual evidence. The LLM supplies nullable score, HUD resource values, and failure messages through V8; `Strategy.harvest` validates and forwards source-bound measurements into existing gameplay reward plumbing. The score is cumulative, with a last valid reading retained when a new measurement is null, subject to episode/context resets.

Behaviour feedback includes immediate and cumulative distance progress, target proximity, target disappearance, ineffective or blocked movement, and confidence in localization. Target failure history survives temporary detection loss; repeated target loss and relevant unconfirmed collection measurements contribute to recovery. A collection is confirmed only when disappearance near the player is paired with a positive change to the exact resource indicator associated with that visual target by the accepted V8 strategy; unrelated measurements preserve recovery state. Indicator deltas remain action- and request-deduplicated. The existing gameplay feedback section reports navigation mode, route availability, repeated blocked transitions, recovery status and selected-target failures. LLM-discovered critical resource thresholds promote their associated collectible while the latest measured value remains critical, then restore the stated strategic priority after recovery. The LLM can update its strategic guidance without entering the per-frame action loop.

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

## 7. Package ownership and V4.0.1 cleanup

| File | Responsibility |
|---|---|
| `agent.py` | Top-level V4 policy, lifecycle, CPU/LLM wiring |
| `prompt_v8.py` | V8 prompt and response validation |
| `strategy.py` | Non-blocking strategic requests and response application |
| `perception.py` | Colour/shape/size detection and tracking |
| `behaviour.py` | Persistent guidance, navigation scoring and feedback |
| `cpu.py` | UCB explorer and reward bookkeeping |
| `gameplay.py` | Gameplay orchestration and shared execution coordination |
| `start_restart.py` | Lifecycle and recovery decisions |
| `observation_tools.py` | Screenshot, lifecycle and visual evidence interfaces |
| `execution_verification.py` | Execution-status verification |
| `episode_memory.py`, `strategic_memory.py` | Copied memory utilities |
| `strategic.py` | Objective-indicator validation, plan retention and asynchronous V8 requests |
| `gameplay.py` | Per-frame observation, lifecycle OCR, native action selection and feedback |

V4.0.1 removes `strategic_scripts.py`, `ppocr_service.py`, and `ppocr_worker.py`. It also removes V4 score/resource/failure OCR paths. V8 measurements update native-action UCB reward; image-based movement and target outcomes continue to adjust behaviour reliability and navigation.

## 8. MVP validation scope

Two 30-second Blarglike smoke runs used V8 strategic LLM inference. One exercised visual grounding and behavioural influence; another verified asynchronous Tesseract start and active-screen recognition through the integrated lifecycle controller. Their scores varied, and the second run did not localize player or target objects. Gameplay performance and full-duration acceptance remain unvalidated under the user's 30-second run limit. See `docs/archive/experiments/GCA-Starter-V4.0.1-native-v8-tesseract.md` for results and limits.
