# GCA V4 architecture

**Scope:** The V4 agent in `agents/_gcav4/`. This document describes the independently evolving, target-oriented design and distinguishes the current V4.0.0 implementation from the V4.0.1 cleanup that has been specified but is not yet implemented.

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

| Tool / mechanism | Responsibility | Current V4.0.0 status |
|---|---|---|
| Screenshot observation | Obtain the current rendered frame and source observation ID | Shared runtime, active |
| OpenCV perception | Named-colour HSV segmentation, optional shape/size filtering, connected components and short-range tracking | `perception.py`, active |
| Start/restart recognition | Identify title, restart and recovery controls from visible text and screen evidence | `start_restart.py`, active; currently supplied by **PaddleOCR** |
| Tesseract OCR | Recognize start/restart text as the V4-specific lifecycle OCR backend | **Planned V4.0.1 replacement**, not present in active V4.0.0 lifecycle path |
| Strategic LLM | Interpret screenshots, game rules, player/target identities, control semantics, HUD readings and failures | `strategy.py` and `prompt_v8.py`, active |
| Native input dispatch | Execute keyboard and mouse actions through the shared GGA runtime | Active, currently wrapped in a legacy one-step script mechanism |
| Execution verification | Correlate dispatched actions with execution status, before/after evidence | `execution_verification.py`; inherited script-oriented interface |

**OCR division of responsibility after V4.0.1 cleanup:** Tesseract handles start/restart; the LLM reads score, health, resources, and gameplay failure messages. OpenCV handles gameplay objects and movement. PaddleOCR and its worker are not part of the intended V4 architecture.

### 2.3 Execution environment

The official GGA runtime owns game execution, screenshots, allowed controls, action dispatch, and the game clock. The V4 policy is registered separately from the V3 agent. `agents/_gcav4/agent.py` owns the CPU explorer, strategy scheduler, behaviour controller, and episode lifecycle. `agents/_gcav4/gameplay.py` currently contains the decision coordination and score-reward plumbing.

Strategic calls use the configured LLM backend asynchronously; the CPU can continue selecting actions during an in-flight request. ABTI invokes the game and evaluates raw game score. V4 should be tested initially with one 300-second Blarglike episode and V8 inference enabled.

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
| `guidance` | Array of `collect`, `avoid`, `approach`, `attack`, `interact` instructions with visual target descriptors |
| `shoot` | Independent repeated-fire instruction |
| `gameplay_plan` | Short strategy, maximum 50 words |
| `strategic_findings` | Short observations and conclusions |
| `score` | Current numerical score or null when unreadable |
| `objective_indicators` | Score/resource indicator definitions and normalized screen regions |
| `indicator_values` | Current observed resource values, with optional maxima |
| `gameplay_failures` | Visible failure messages |

The LLM returns the **complete updated guidance**, not isolated movement commands. The active implementation uses `Strategy.submit` to send up to three chronological screenshots and `Strategy.harvest` to validate responses and feed both guidance and observations into gameplay.

## 4. CPU perception, navigation and learning

`perception.py` maps named colours to HSV ranges, segments pixels with OpenCV, finds connected components, filters optional shapes and sizes and associates objects across nearby frames. `behaviour.py` locates the player by colour/shape/size, fixed screen anchor or cursor; for multiple visual matches it uses recent movement correlations.

For each action candidate, `BehaviourController.evaluate` estimates displacement and target-distance improvement. `collect` and `approach` attract the player; `avoid` repels from nearby threats; `attack` and `interact` use declared bindings and position as available. Independent shooting can augment movement. `combine_scores` normalizes UCB and behavioural scores before combining them, with guidance influence controlled by confidence and observed effectiveness.

`BehaviourController.observe` tracks completed movement, blocked controls, target movement and outcomes. Discrete actions can enter a settling interval; blocked directions temporarily lose preference. When no reliable visual guidance is available, the CPU explorer remains the action source. This is reactive local navigation; it does not currently implement a persistent spatial map or global pathfinding.

## 5. Reward and feedback

The CPU explorer maintains UCB statistics and receives game outcome and visual evidence. The LLM supplies nullable score, HUD resource values, and failure messages through V8; `Strategy.harvest` validates and forwards source-bound measurements into existing gameplay reward plumbing. The score is cumulative, with a last valid reading retained when a new measurement is null, subject to episode/context resets.

Behaviour feedback includes improved/worsened distances, target disappearance near the player, ineffective or blocked movement, and confidence in localization. `strategy.py` sends a compact recent-outcome summary to the next LLM call. The LLM can then update its strategic guidance without entering the per-frame action loop.

## 6. Design decisions D01–D09

| Decision | V4 rule |
|---|---|
| D01 — Object descriptions | Use named colours with optional shape/size; CPU resolves HSV ranges and multiple matches. |
| D02 — Player location | Support `visual`, `fixed`, and `cursor` modes; use action correlation when visual matches are ambiguous. |
| D03 — Reliability | Continuously validate player, targets and controls; attenuate repeatedly ineffective guidance. |
| D04 — Arbitration | Blend normalized UCB and behavioural scores; use UCB throughout gameplay. |
| D05 — Guidance | LLM supplies `collect`, `avoid`, `approach`, `attack`, `interact`, and independent `shoot` guidance without an LLM priority hierarchy. |
| D06 — Controls | LLM interprets rules into supported controls; CPU learns action effects from observed frames. |
| D07 — Navigation | Move reactively towards nearest useful targets and away from threats, re-evaluating after each action; explore alternatives when blocked. |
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
| `strategic_scripts.py` | **Legacy V3 script implementation; slated for extraction/removal in V4.0.1** |
| `ppocr_service.py`, `ppocr_worker.py` | **Legacy OCR service, currently active for lifecycle; slated for replacement with Tesseract in V4.0.1** |

**Current implementation limitation:** The V4.0.0 code still runs PP-OCR by default for lifecycle recognition, registers CPU movements as script objects, and retains a large V3 script-queue and scheduler implementation in `gameplay.py`. These are documented as current facts, not intended V4 design. V4.0.1 is the planned correction: Tesseract for lifecycle, direct native CPU action representations, and removal of unused strategic script machinery while preserving V8, UCB, OpenCV, reward, memory, and asynchronous scheduling.

## 8. MVP validation scope

The first benchmark is one **300-second Blarglike** run using V4 and strategic LLM inference with prompt V8. The end-to-end path should exercise lifecycle recovery, immediate CPU exploration, asynchronous V8 responses, visual grounding, behavioural influence, native input dispatch, movement synchronization and score/indicator feedback. The same generalist implementation is intended for the other supported games.
