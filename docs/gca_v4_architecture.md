# GCA V4 architecture

## 1. Purpose and principles

GCA V4 is an independent generalist gaming agent that maximizes game score across unseen games using public game rules, available controls, screenshots and execution feedback.

This document defines the **target architecture** for the action-centric evolution of V4. V4.5.135 is the implementation baseline: it uses descriptor-based V9 strategic guidance, CPU perception, player-relative behaviour evaluation and UCB exploration. The architectural changes described below are agreed target responsibilities, not claims of implemented or experimentally validated capabilities. V3 remains independent and its architecture is unchanged.

- **Strategic reasoning:** The LLM understands the scoring objective and game mechanics, formulates executable gameplay policies, identifies relevant object classes and revises unsuccessful tactics.
- **Native execution:** The CPU selects and executes supported controls, observes gameplay effects and adapts in real time while strategic inference runs asynchronously.
- **Action-centric control:** Gameplay intent determines which capabilities are needed. Player localization and spatial reconstruction are required when the selected behaviour needs them.
- **Generalization:** Spatial and non-spatial gameplay use shared, game-independent mechanisms and public control semantics.
- **Simplification and reuse:** Observation processing, action selection, physical identity and execution feedback each have clear ownership. Work is proportional to the current gameplay policy.
- **Evidence-driven learning:** Confirmed execution, observed effects and objective achievement are distinct. Normalized gameplay score is the primary measure of effectiveness; capability tests and runtime measurements support it.

## 2. Agent harness

| Building block | Responsibility |
|---|---|
| Instructions | Public rules and controls, strategic system prompt, objective interpretation and executable policy response contract |
| Memory | Current gameplay policy, episode knowledge, verified strategic lessons and relevant CPU perception and learning state |
| Tools | Selective visual perception, lifecycle recognition, OCR, spatial and non-spatial gameplay evaluation, execution verification |
| Execution environment | GGA game runtime, screenshot observations, game clock and native input dispatch |
| Checks | Strategic response validation, control feasibility, visual grounding when applicable, source freshness and outcome verification |
| Enforcement | Authoritative gameplay control pool, lifecycle ownership, unified CPU action selection and context boundaries |

The GGA runtime provides observations and executes returned actions. GCA V4 owns its policy and gameplay state independently of V3.

## 3. Runtime architecture

```mermaid
flowchart TD
  G[GGA runtime] --> O[Shared current observation]
  G --> F[Execution feedback]
  O --> L[Lifecycle recognition]
  O --> S[Asynchronous strategic LLM]
  M[Episode and persistent memory] <--> S
  S --> V[Validated gameplay policy]
  V --> P[Selective perception]
  O --> P
  V --> B[Spatial capabilities]
  V --> N[Non-spatial capabilities]
  P --> B
  P --> N
  C[Authoritative gameplay control pool] --> A[Unified CPU action selection]
  B --> A
  N --> A
  U[Learned action effectiveness and UCB exploration] --> A
  L --> A
  A --> G
  O --> E[Outcome verification]
  F --> E
  E --> U
  E --> S
  E --> M
```

Lifecycle recognition determines whether gameplay or recovery owns the controls. The public gameplay controls establish the authoritative action pool, including applicable keyboard and mouse inputs, combinations and intentional waiting. Strategic policy updates determine how these controls are interpreted and prioritized while preserving their availability. Lifecycle-only controls are managed by lifecycle recovery.

During prolonged recovery, the strategic scheduler may request a visual assessment
with current screenshots and lifecycle evidence. Recovery assessments can inform
later recovery dialogue. The CPU retains input ownership, and the recovery
exchange leaves gameplay policy, measurements and rewards unchanged.

During gameplay, spatial and non-spatial capabilities propose or evaluate applicable native actions. One CPU action selection mechanism arbitrates among strategic intent, action feasibility, learned effectiveness and UCB exploration. The final action is dispatched through GGA and associated with its originating observation and execution feedback.

The strategic scheduler consumes published observation snapshots on its own cadence, with a configurable initial wait and one in-flight request. The strategic path prepares requests and validates responses. The CPU applies validated updates at observation boundaries while retaining tracking and learning state. CPU action selection continues during inference. Confirmed lifecycle transitions establish context boundaries for observations, measurements, policy applicability and action feedback.

## 4. Strategic LLM and memory

The strategic LLM establishes how to play the game from public rules, available controls, screenshots and observed outcomes. Its executable policy describes what the CPU should achieve and which reusable capabilities and control semantics are applicable.

| Strategic responsibility | Information supplied to the CPU |
|---|---|
| Objectives | Scoring mechanics and discovered measurable indicators, including their desired direction of change |
| Gameplay policy | Current tactical intent, priorities, applicable conditions, action semantics, sequences and timing when relevant |
| Player identity | Visual descriptor when a behaviour requires player localization |
| Object classes | Semantic class ID, colour, shape, size, behaviour, priority and expected indicator effects |
| Measurements | Current numeric objective indicators; null represents unreadable values |
| Gameplay failures | Structured observations of visible failures |
| Memory | New reusable mechanics and strategic findings |

V9 expresses executable tactics as ordered behaviour stages. Each stage uses native actions, conditions and timing with optional semantic targets. V9 also supplies player and object descriptors, control bindings, objective indicators, measurements, gameplay failures and memory. The CPU validates each binding against runtime controls and reports stage outcomes in subsequent strategic requests. The exact response schema is defined by the implementation.

Object classes retain their semantic identities independently of visual descriptors. The CPU independently detects, localizes and tracks individual instances when needed. Multiple semantic classes can share appearance characteristics. Applicable behaviours include approach, collect, avoid, attack and interact, together with policies that use timing, direct controls or other non-spatial gameplay capabilities.

The episode context contains game identity, public rules and available controls. Dynamic requests contain current strategy, recent measurements, execution feedback and relevant memory, with chronological screenshots attached separately.

Episode memory retains relevant knowledge within its budget. Persistent strategic memory supplies reusable lessons across episodes; training configuration permits consolidation of lessons supported by verified outcomes. Feedback distinguishes observations, hypotheses and confirmed outcomes so that the LLM can evaluate and revise the current policy.

Failed tactics retain their observed context and consequences through episode
recovery. Training can retain verified failure lessons for the same game.

## 5. CPU perception

Perception supplies current visual evidence for the active gameplay policy. A shared decoded observation provides image representations to lifecycle recognition, perception and visual feedback. Detection, localization and tracking focus on the objects and relationships required by applicable capabilities.

```mermaid
flowchart TD
  F[Shared decoded observation] --> E[Selective visual extraction]
  V[Current gameplay policy] --> E
  E --> R[Physical component registry]
  R --> D[Current semantic target views]
  R --> M[Player localization when required]
  D --> B[Applicable gameplay capabilities]
  M --> B
```

The physical component registry maintains authoritative identity, current geometry, relevant appearance attributes, displacement, tracker state and observation provenance. Semantic descriptor views reference physical identities. HSV segmentation, connected components, shape and size evaluation, appearance matching and tracking remain reusable perception techniques.

### Invariants

- Each tracked physical component has one authoritative identity. Reconciled identities preserve references and provenance.
- The semantic gameplay role of an object is distinct from its visual appearance and physical instance identity.
- Spatial data uses consistent screenshot coordinates and is tied to its source observation.
- Localization and tracking use current visual evidence and applicable action-correlated evidence; uncertain identities remain distinguishable from verified ones.
- Player-relative behaviours require sufficiently reliable player and target geometry. Target-relative or non-spatial behaviours can operate using their own applicable evidence.
- Observation processing and component extraction are shared where possible. Perception work and maintained state focus on current policy requirements and the real-time decision budget.

Camera-motion estimation, broad component discovery and more extensive tracking are reusable capabilities activated where the observed gameplay requires them.

## 6. Behaviour, navigation and learning

### Gameplay capabilities

Spatial capabilities evaluate relevant relationships such as distance, overlap, direction, range and observed movement. Lightweight reactive control handles ordinary spatial movement. Advanced prediction depends on confirmed action-conditioned movement. The CPU builds a scene-local navigation graph from verified transitions when a blocked route requires A* or frontier recovery.

Non-spatial capabilities execute applicable policies such as timing, deliberate waiting, direct target interaction, action sequences, firing and resource-related actions. They use their own required evidence and supported native controls.

### Unified action selection

The CPU owns the final native action. A unified selection mechanism evaluates feasible actions from the authoritative control pool using strategic priorities, applicable behaviour evaluation, learned effectiveness and UCB exploration.

The action identity used for execution and learning represents the final native action, including any behaviour-selected keys, buttons, position and timing. The CPU credits verified execution rewards to native-action, behaviour and semantic-context statistics. Action selection reuses broader statistics when evidence in the current context is sparse. Physical target coordinates remain in the execution record. Target-directed learning can transfer across instances of the same semantic class. Exploration evaluates available alternatives when guidance is unavailable or ineffective.

### Execution feedback and reward

Execution feedback maintains three distinct levels of evidence:

| Evidence | Responsibility |
|---|---|
| Physical execution | Establish whether the selected native input was dispatched and completed |
| Gameplay effect | Establish observable consequences, such as movement, interaction, collection or another relevant state change |
| Objective achievement | Establish progress toward scoring or other relevant measurable objectives |

Verified short-term effects support action learning. Longer measurement intervals support evaluation of the gameplay policy or tactic; ambiguous intervals remain distinct from causally verified individual action outcomes. Visual novelty and geometric progress provide supporting evidence of exploration or behaviour effectiveness, while score and verified objective effects establish gameplay effectiveness.

Repeated unsuccessful execution against the same objective and sustained measured
lack of progress can trigger a strategic reassessment. Feedback binds the attempts
and their consequences to the observations that support them.

One reward and learning authority maintains action statistics and applies source-bound evidence with consistent action identities and attribution semantics. The last valid score is retained when a current measurement is unreadable, subject to confirmed context boundaries.

## 7. Tools, checks and enforcement

| Mechanism | Responsibility |
|---|---|
| Visual perception | Detect and track relevant physical components and semantic gameplay objects |
| Lifecycle recognition | Recognize start, restart and recovery opportunities |
| Tesseract OCR | Asynchronous lifecycle text recognition tied to source observations |
| Strategic visual interpretation | Discover and read relevant objectives, score, resources and gameplay failures |
| Gameplay evaluation | Evaluate the applicability and expected effects of spatial and non-spatial actions |
| Execution verification | Associate final dispatched actions with physical input, gameplay effects and objective evidence |

Strategic responses are validated before application. Public gameplay controls establish action feasibility. Visual grounding and localization checks apply to the capabilities that require them. Source-bound measurements, actions and feedback respect confirmed lifecycle boundaries. Lifecycle recovery retains input ownership when required. Discrete movement uses execution feedback before subsequent guided movement; continuous movement uses fresh observations.

## 8. Package ownership

The following responsibilities describe the existing V4 package's target ownership as it evolves.

| File | Responsibility |
|---|---|
| `agent.py` | Policy lifecycle, configuration and component wiring |
| `gameplay.py` | Shared observation processing, lifecycle coordination, native dispatch and execution feedback routing |
| `perception.py` | Selective component extraction, visual matching, localization and authoritative physical tracking |
| `behaviour.py` | Applicable spatial and non-spatial capability evaluation, reactive control, conditional navigation and observable gameplay effects |
| `cpu.py` | Unified action selection, UCB exploration, reward attribution and learning statistics |
| `strategy.py` | Asynchronous strategic requests and validated gameplay policy updates |
| `prompt_v9.py` | Current V9 strategic instructions and response contract; baseline for the evolving compact policy contract |
| `start_restart.py` | Lifecycle recognition and recovery |
| `episode_memory.py` | Episode knowledge and compaction |
| `strategic_memory.py` | Persistent strategic knowledge |

## 9. Architectural validation

Evaluate the proposed architecture by comparing the current implementation, lightweight CPU exploration and action-centric strategic execution under matched benchmark conditions. Normalized gameplay score is the primary criterion for retaining capabilities; localization, latency, action effectiveness, verified objective outcomes and test results support diagnosis. The target architecture's gameplay benefit remains unvalidated until demonstrated by comparable benchmark results.
