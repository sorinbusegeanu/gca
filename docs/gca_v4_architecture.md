# GCA V4 architecture

## 1. Purpose and principles

GCA V4 is an independent generalist gaming agent that maximizes game score using public game rules, available controls, screenshots and execution feedback.

- **Strategic reasoning:** The LLM interprets objectives, identifies gameplay object classes and supplies behavioural guidance.
- **Native execution:** The CPU localizes objects, selects supported actions and learns from observed outcomes while strategic inference runs asynchronously.
- **Generalization:** Perception, navigation, learning and execution use shared game-independent mechanisms.
- **Simplification and reuse:** Shared state and existing mechanisms serve multiple consumers. Each physical component has one authoritative identity in the target perception architecture.
- **Evidence-driven decisions:** Current observations and confirmed execution outcomes guide actions and strategic updates.

## 2. Agent harness

| Building block | Responsibility |
|---|---|
| Instructions | Public rules, available controls, strategic system prompt and response contract |
| Memory | Episode knowledge, persistent strategic lessons, current strategy and CPU perception state |
| Tools | Visual perception, lifecycle recognition, OCR, spatial evaluation and execution verification |
| Execution environment | GGA game runtime, screenshot observations, game clock and native input dispatch |
| Checks | Strategic response validation, visual grounding, source freshness and action-effect verification |
| Enforcement | Supported controls, lifecycle ownership, CPU action selection and context boundaries |

The GGA runtime provides observations and executes returned actions. GCA V4 owns its policy and gameplay state independently of V3.

## 3. Runtime architecture

```mermaid
flowchart TD
  G[GGA runtime] --> O[Current observation and action feedback]
  O --> L[Lifecycle recognition]
  O --> P[CPU perception]
  O --> S[Asynchronous strategic LLM]
  S --> V[Validated strategic state]
  V --> B[Behaviour evaluation]
  P --> B
  O --> U[UCB exploration and reward]
  B --> A[CPU action selection]
  U --> A
  L --> A
  A --> G
  O --> F[Outcome verification]
  F --> U
  F --> S
  M[Episode and persistent memory] <--> S
```

Lifecycle recognition determines whether gameplay or recovery owns the controls. During gameplay, the CPU combines behavioural guidance with UCB action values. UCB provides exploration when guidance is unavailable or ineffective. The runtime returns execution feedback and fresh observations for subsequent decisions.

Strategic inference uses configurable scheduling, including an initial wait, and a single in-flight request. The CPU continues acting during inference. Confirmed lifecycle transitions establish context boundaries for observations, measurements and action feedback.

## 4. Strategic LLM and memory

V9 is the default strategic prompt. The episode context contains game identity, rules and controls. Dynamic requests contain current strategy, measurements, execution feedback and relevant memory, with chronological screenshots attached separately.

| V9 response field | Responsibility |
|---|---|
| `player` | Visual player descriptor: colour, shape and size |
| `objects` | Incremental object-class definitions and updates by class ID, including visual descriptors, behaviour, priority and expected indicator effects |
| `measurements` | Current numeric objective indicators; null represents unreadable values |
| `memory` | New reusable gameplay knowledge |
| `gameplay_failures` | Structured visible failure observations |

Object behaviours are approach, collect, avoid, attack and interact. Validated incremental updates merge into persistent strategic state. The CPU resolves individual instances and selects native controls.

Episode memory retains relevant knowledge within its budget. Persistent strategic memory supplies reusable lessons across episodes; training configuration permits consolidation of lessons supported by verified outcomes.

## 5. CPU perception

HSV segmentation, connected-component extraction, shape and size evaluation, appearance matching, and spatial tracking feed one authoritative `component_memory` registry. Frame deltas scope incremental extraction; periodic full-frame reconciliation refreshes coverage. Registry geometry and displacement use original screenshot coordinates, with provenance tied to the source observation.

```mermaid
flowchart TD
  F[Current screenshot] --> E[Shared extraction and association]
  E --> R[Physical component registry]
  R --> D[Descriptor matching]
  R --> M[Motion and player localization]
  D --> B[Behaviour evaluation]
  M --> B
```

`component_memory` owns physical identity, geometry, appearance attributes, displacement, observation provenance, tracker state, and semantic associations. Descriptor views reference this record; they do not own physical identity.

### Invariants

- One persistent ID and physical tracker represent each component; reconciled IDs migrate aliases and references to the retained record.
- Multiple descriptors may reference one component. Group IDs depend on constituent IDs and spatial association, not descriptor definitions.
- Motion and player localization consume current registry records first. Extraction runs only for uncovered colours or regions; changed regions are re-associated and unchanged records retain provenance.
- Individual and grouped geometry use the same descriptor evaluator. Fragment eligibility is separate from individual size acceptance; grouping preserves distinct complete neighbours.
- Localization and behaviour share the descriptor confidence floor. Motion bounds use source resolution and measured observation intervals; reacquisition reuses persistent identity and action evidence, then advances on fresh observations.

Camera-motion estimation provides context for interpreting registered displacement.

## 6. Behaviour, navigation and learning

The CPU evaluates current player-target geometry, observed movement and strategic priorities to score supported action candidates. Approach, collection, avoidance, attack and interaction use the relevant distance, overlap, range and expected effects. Action-conditioned movement models estimate displacement and short-horizon trajectories.

Reactive navigation handles ordinary movement. Confirmed transitions form an episode-local navigation graph; blocked movement and stagnation can trigger A* route recovery or frontier exploration. Current observations validate movement and target positions.

UCB and behavioural scores jointly determine the selected action. Execution feedback distinguishes confirmed input, displacement, visual effects and objective outcomes. Reward incorporates valid score measurements and verified target effects. The last valid score is retained when a measurement is unreadable, subject to context resets.

## 7. Tools, checks and enforcement

| Mechanism | Responsibility |
|---|---|
| Visual perception | Identify and track physical components and gameplay objects |
| Lifecycle recognition | Recognize start, restart and recovery opportunities |
| Tesseract OCR | Asynchronous lifecycle text recognition tied to source observations |
| Strategic visual interpretation | Read score, resources and gameplay failures |
| Spatial evaluation | Evaluate player-target relationships and action effects |
| Execution verification | Associate dispatched actions with observed outcomes |

Strategic responses are validated before application. Visual grounding uses current component observations and action-correlated evidence. Source-bound measurements and feedback respect confirmed lifecycle boundaries. The CPU selects supported native controls, with lifecycle recovery taking ownership when required. Discrete movement uses execution feedback before subsequent guided movement; continuous movement uses fresh observations.

## 8. Package ownership

| File | Responsibility |
|---|---|
| `agent.py` | Policy, configuration, lifecycle and component wiring |
| `gameplay.py` | Observation processing, action selection, lifecycle coordination and reward plumbing |
| `perception.py` | Component extraction, visual matching, tracking and registry |
| `behaviour.py` | Player localization, movement models, spatial evaluation, navigation and target feedback |
| `cpu.py` | UCB exploration and reward statistics |
| `strategy.py` | Asynchronous strategic requests and validated state updates |
| `prompt_v9.py` | Default strategic instructions and response contract |
| `start_restart.py` | Lifecycle recognition and recovery |
| `episode_memory.py` | Episode knowledge and compaction |
| `strategic_memory.py` | Persistent strategic knowledge |
