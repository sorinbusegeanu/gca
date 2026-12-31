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

### 5.1 Current architecture

OpenCV perception uses HSV colour segmentation, connected components, geometric shape and size matching, appearance matching and spatial tracking. Frame differences identify changed regions; unchanged detector views are retained in `component_memory`, changed regions are re-extracted and associated, and periodic full-frame reconciliation refreshes detection.

The existing `component_memory` is the authoritative physical-component registry. Raw components are registered and spatially associated once per colour and extraction region before descriptor matching. A descriptor call that arrives before colour registration first completes the colour registry, so descriptor filters see all visible registered components. Frame and colour deltas are combined before registry boundaries expand changed regions, and final regions are cached by colour, frame dimensions and coordinate scale within that observation context. Incremental detector views are stored on component records and scoped by image dimensions, coordinate scale and observation context. Unchanged records retain identity and detection provenance; changed regions are re-extracted and reconciled with existing tracking rules. Registry geometry, size evaluation and appearance crops use original screenshot coordinates, converting working-resolution frames when needed. The colour-level physical tracker supplies one position, displacement and identity to matching descriptor views. Descriptor filters use one geometry and confidence evaluator, with results cached by descriptor, visual revision and frame shape. Appearance fingerprints invalidate cached attributes and descriptor evaluations when component pixels change even if the box and area stay the same. Template-discovered components and elongated fragment groups enter the same identity, tracking, disappearance and reappearance lifecycle as colour-extracted components. Descriptor associations expire independently from physical component tracking; physical expiry removes its tracker aliases and registry references together. Motion discovery reads the same colour-level component observations, and player localization uses their component IDs and observed displacement for action correlation. Gameplay target and outcome state is keyed by persistent component identity.

Player localization combines visual descriptors with action-correlated movement. Camera-motion estimation supports interpretation of observed displacement.

### 5.2 Shared component consumers

The component registry is the authoritative source of physical components for descriptor matching, motion evidence, player localization and gameplay object identification.

```mermaid
flowchart TD
  F[Current screenshot] --> D[Frame delta and changed regions]
  D --> E[Shared component extraction and association]
  E --> R[Persistent component registry]
  R --> P[Player localization and motion evidence]
  R --> O[Descriptor matching and object identification]
  P --> B[Behaviour evaluation]
  O --> B
```

Each physical component has one persistent record:

| Attribute | Meaning |
|---|---|
| Component ID | Physical identity |
| Bounding box | Position and dimensions in screenshot coordinates |
| Colour and shape | Visual attributes |
| Displacement | Observed movement |
| Last seen | Observation and lifecycle information |
| LLM associations | Matching strategic descriptors and object classes |

Existing segmentation, grouping, spatial association, tracking and lifecycle mechanisms maintain the registry. A physical component ID maps to one color-level tracking state, shared by descriptor aliases. Motion localization first consumes components already registered for the current observation, including their source-coordinate displacement and provenance; it discovers colours or regions only when the registry has no current coverage. Full-resolution descriptor consumers and reduced-resolution motion consumers reuse those records rather than extracting the same colour twice. When two IDs reconcile, descriptor and semantic data, cached views, group membership, tracking mappings and spatial references migrate to the retained ID, then the redundant record is removed. Fragment group IDs are based on constituent identities and spatial association, independent of descriptor definitions; matching descriptors share the group position, displacement and physical tracking state. Descriptor evaluation is refreshed independently when definitions or visual attributes change. Template candidates and grouped detections retain their component IDs and update the same registry-owned physical state.

Components are extracted once per required colour and affected region. Unchanged components retain their records and associations; moved or changed components receive updated geometry or visual attributes. New components enter the registry, disappeared components update their lifecycle state, and reappearing components can recover their identity through existing association mechanisms. Periodic full-frame reconciliation maintains consistency.

Descriptor matching and motion detection consume the same registered components. Tracking and association operate on physical identity; multiple strategic descriptors may refer to one component or group. Fragment eligibility is independent of individual descriptor acceptance, and combined geometry is checked against the same shape, size and confidence evaluator as individual components. Two partial contours can form a round object while complete neighbouring round objects remain separate. Descriptor acceptance and downstream localization and behaviour use a shared confidence floor. Action-correlated displacement limits scale with source resolution and the measured observation interval. Player reacquisition reuses component identity and accumulated action evidence across descriptor updates, then advances from fresh observations.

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
