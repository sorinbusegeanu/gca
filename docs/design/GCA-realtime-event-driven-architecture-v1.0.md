# GCA — Real-Time Event-Driven Agent Architecture

**Version:** 1.0  
**Status:** Agreed conceptual architecture  
**Scope:** Generalist gaming agent runtime  
**Design decisions:** DD_01–DD_30  
**Open questions:** OQ_01–OQ_20 resolved

## 1. Purpose

GCA plays previously unseen games through visual observations, keyboard and mouse interactions, autonomous reasoning and continuous learning. Four complementary decision capabilities (CPU, execution programs, tactical VLM, strategic VLM) operate concurrently at independent frequencies. An independent context-aware arbiter determines the action every 200 ms.

## 2. Architectural assumptions

| ID | Assumption |
|---|---|
| A_01 | Standard CPU visual representation: 160 × 120 pixels, 8-bit grayscale. |
| A_02 | Capture at 20 FPS; action execution opportunities every 200 ms. |
| A_03 | Individual CPU visual primitives target latency below 10 ms. |
| A_04 | CPU continuously maintains an executable recommendation. |
| A_05 | Decision layers operate asynchronously at independent frequencies. |
| A_06 | Recommendations carry source timestamps, expiry and applicability conditions. |
| A_07 | A single arbiter determines the action. |
| A_08 | Observations, actions and outcomes are distributed through queues. |
| A_09 | Consistent normalized visual coordinates. |
| A_10 | Associate executed actions with subsequent observable gameplay changes. |
| A_11 | Reusable visual processing algorithms. |
| A_12 | Concurrent resident CPU visual workers. |
| A_13 | Timestamped visual results published immediately. |
| A_14 | Independently configurable visual processing frequencies. |
| A_15 | Prioritize latest applicable information. |
| A_16 | Independent resident workers. |
| A_17 | All inter-worker communication through queues. |
| A_18 | Independent sustainable worker frequencies. |
| A_19 | Independent consumer subscriptions. |
| A_20 | Arbiter determines an action every 200 ms. |
| A_21 | Executed actions and outcomes published as feedback events. |
| A_22 | Bounded configurable queues and local memory. |

## 3. Design principles

| ID | Principle |
|---|---|
| DP_01 | Continuous gameplay during asynchronous reasoning and learning |
| DP_02 | Progressive intelligence at different latencies |
| DP_03 | Temporal independence |
| DP_04 | Queue-based communication |
| DP_05 | Modular independently testable workers |
| DP_06 | Composable worker results |
| DP_07 | Information freshness |
| DP_08 | Generality and cross-game reuse |
| DP_09 | Single action selection and execution authority |
| DP_10 | Closed-loop learning |

## 4. Logical architecture

```mermaid
flowchart TD
    GAME[Game environment] --> CAP[Frame capture]
    CAP -->|Queue| PRE[Preprocessing]
    PRE --> FQ[Frame queues]
    FQ --> VIS[Visual primitive workers]
    VIS --> VQ[Visual result queues]
    VQ --> CPU[CPU decision engine]
    VQ --> PROG[Execution programs]
    VQ --> ARB[Context-aware arbiter]
    VQ --> LEARN[Assessment and learning]
    FQ --> FAST[Fast tactical VLM]
    FQ --> SLOW[Strategic VLM]
    VQ --> FAST
    VQ --> SLOW
    CPU --> CQ[CPU recommendations]
    PROG --> PQ[Program recommendations]
    FAST --> TQ[Tactical recommendations]
    SLOW --> SQ[Strategic context queue]
    SQ --> CPU
    SQ --> PROG
    SQ --> FAST
    SQ --> ARB
    SQ --> LIB[Program library manager]
    SQ --> LEARN
    LIB -->|Program queues| PROG
    CQ --> ARB
    PQ --> ARB
    TQ --> ARB
    ARB --> AQ[Selected action queue]
    AQ --> EXE[Action executor]
    EXE --> GAME
    EXE --> EQ[Executed action queues]
    EQ --> LEARN
    EQ --> ARB
    EQ --> CPU
    EQ --> PROG
    EQ --> FAST
    EQ --> SLOW
    LEARN --> LQ[Learning result queues]
    LQ --> CPU
    LQ --> PROG
    LQ --> FAST
    LQ --> SLOW
    LQ --> ARB
```

All inter-worker connections are queues; logical queue groups represent independent consumer subscriptions. Supervision and performance monitoring are cross-cutting.

## 5. Decision layers

### DD_01 — Four asynchronous decision layers

| Layer | Capability | Target latency | Responsibility |
|---|---|---|---|
| L1 | CPU | Below 50 ms | Continuous adaptive gameplay recommendations |
| L2 | Execution programs | Below 50 ms per step | Sustained reusable behavior |
| L3 | Tactical VLM | 1–2 s | Tactical recommendations |
| L4 | Strategic VLM | 5–30 s | Objectives, mechanics, planning and programs |

The CPU continuously maintains and revises its recommendation. Programs publish next actions based on observations and program state. Fast VLM results are published immediately. Strategic context and trajectories guide decisions. The arbiter independently evaluates all relevant queues.

## 6. Visual perception

### DD_02 — Standard visual representation

160 × 120 8-bit grayscale, 19,200 bytes per frame, 384 KB/s at 20 FPS. Original RGB remains available.

### DD_03 — Reusable visual primitives

| Primitive | Responsibility |
|---|---|
| Frame difference | Changed regions and magnitude |
| Motion estimation | Direction and velocity |
| Edge detection | Boundaries and geometry |
| Connected components | Spatially connected regions |
| Object tracking | Track entities across observations |
| Template matching | Recognize visual patterns |
| Scene similarity | Scene changes and recurring states |
| Color analysis | Color-specific entities and regions |

### DD_09 — Continuous frame capture

Continuous CDP screencast is the primary mechanism, targeting 20 FPS. Assign frame IDs and monotonic capture timestamps, acknowledge screencast frames and publish immediately. Periodic CDP screenshots provide fallback. Frame data remains in RAM. Validate headless performance.

### DD_10 — Dual visual representation

Standard grayscale for CPU primitives and programs; original RGB for VLMs, color analysis and programs needing detail. Convert once and distribute immutable references.

### DD_11 — Aspect ratio preservation

Proportional resize, centered padding, original viewport dimensions, active region, scale and coordinate transforms. Map normalized detections to original viewport mouse coordinates.

### DD_12 — Independent color analysis

Dedicated RGB worker publishes dominant colors, color-specific regions, changes and signatures.

### DD_15 — Independent visual processing workers

Each primitive is a resident worker with independent subscriptions, configurable frequency, local history and immediate publication. Target 10 ms per operation; prioritize latest frames. Workers may consume other primitives' results.

## 7. Runtime and communication

### DD_04 — Queue-based worker architecture

Independent resident workers with input subscriptions, output queues and local state. Fan-out through independent consumer subscriptions. All inter-worker communication uses queues. Immutable frame references minimize duplication.

### DD_05 — Common message envelope

| Field | Purpose |
|---|---|
| message_id | Unique identity |
| producer_id | Producing worker |
| producer_generation | Worker restart generation |
| episode_id | Episode identity |
| frame_id | Source observation where applicable |
| captured_at_ms | Source observation timestamp |
| created_at_ms | Message creation timestamp |
| expires_at_ms | Expiry where applicable |
| payload | Message-specific content |

Common monotonic clock; message-specific typed payloads.

### DD_06 — Source-based expiry

Processing and inference time consume source-based validity. Arbiter checks temporal and contextual applicability. See DD_21.

### DD_13 — Resident worker threads

Independent threads with own subscriptions, publications, frequency, state, history and lifecycle. Immutable messages and thread-safe queues. Process isolation where stronger isolation or recovery is necessary.

### DD_14 — Free-threaded Python

Free-threaded CPython with GIL disabled. Verify runtime GIL status and native dependency compatibility at startup on development and competition environments.

### DD_16 — Thread-safe bounded queues

Initially use Python queue.Queue, independent subscriptions, bounded capacity, nonblocking publication and consumption, explicit overflow detection and latency/occupancy measurements.

### DD_17 — Message-specific retention

| Category | Initial capacity per subscription | Policy |
|---|---:|---|
| Captured frames | 2 | Replace oldest |
| Visual results | 5 | Replace oldest |
| CPU recommendations | 1 | Latest |
| Program recommendations | 1 per program | Latest |
| Tactical recommendations | 1 | Latest |
| Strategic context | 1 | Latest complete snapshot |
| Selected actions | 1 | Latest unexpired |
| Execution feedback | 100 | Chronological FIFO |

Configurable capacities. Detect feedback overflow explicitly because missing events affect attribution.

### DD_18 — Timestamp-based asynchronous fusion

Consumers combine latest applicable results with consumer-specific age and skew limits. Exact frame alignment where required. Arbiter operates independently every 200 ms.

## 8. Decision arbitration

### DD_07 — Periodic arbitration

Every 200 ms, poll subscriptions, update local context, assess freshness and applicability, evaluate relationships between recommendations, select action, publish selection and record supporting evidence.

### DD_08 — Execution feedback

Publish actual dispatch identity, source recommendation, dispatch timestamp, status and input state. Support subsequent arbitration, learning and assessment.

### DD_19 — Independent context-aware arbiter

The arbiter has its own global gameplay view across visual, CPU, program, tactical, strategic, execution and learning queues. Producers provide recommendations based on their individual capabilities. The arbiter independently assesses their relevance, agreement, conflicts and observed effectiveness.

| Situation | Initial rule |
|---|---|
| Recommendations agree | Reinforce common recommendation |
| Active program achieves expected outcomes | Continue applicable behavior |
| Visual circumstances change | Reassess recommendations |
| Actions repeatedly ineffective | Select applicable alternative |
| Tactical recommendation advances objective | Consider adopting recommendation |
| Strategic objective changes | Reassess tactical and program recommendations |
| Only CPU available | Execute applicable CPU recommendation |

Start with computationally inexpensive generalist context-aware rules. Measured effectiveness can inform later adaptive selection. Concrete conflict resolution, tie-breaking and action consumption semantics require detailed design.

### DD_21 — Context-dependent validity

| Recommendation | Initial maximum validity | Applicability |
|---|---|---|
| Immediate reflex | 200 ms | Current visual conditions |
| Tactical movement | 2 s | Relevant target and state |
| Program | 5 s | Program conditions satisfied |
| Strategic guidance | 60 s | Relevant objective and context |
| Discovered mechanic | Episode duration | Consistent supporting evidence |

Check applicability at every boundary. Strategic knowledge, program state and executable recommendations have independent lifetimes. Gameplay changes trigger reassessment. All defaults configurable.

## 9. CPU intelligence

### DD_22 — Adaptive CPU decision engine

Continuously maintain an executable recommendation, updating up to 20 Hz using visual results, strategic context and action-effect knowledge.

| Algorithm | Responsibility |
|---|---|
| Contextual bandit (UCB) | Learn effective actions in context |
| Target following | Move towards target |
| Object avoidance | Increase distance from threat |
| Interception | Predict motion and intercept |
| Action persistence | Continue effective actions |
| Stagnation recovery | Explore alternatives |
| Conditional behavior | Apply applicable strategic guidance |

Maintain contextual statistics; learn from actual executed actions and feedback. Reward includes controllability, expected outcomes and objective progress.

## 10. Execution programs

### DD_23 — Reusable execution program library

Maintain validated parameterized programs for cross-game reuse.

| Program | Example parameters |
|---|---|
| Follow target | Target ID, controls, distance |
| Avoid object | Threat ID, minimum distance, controls |
| Intercept | Target position, velocity, movement capabilities |
| Navigate | Destination, obstacles |
| Repeat action | Action, interval, termination |
| Maintain position | Region, permitted deviation |

Strategic VLM selects, configures or generates programs. Validate generated programs before registration. Active programs are resident workers consuming visual, strategic and learning queues, publishing next action, state and expected outcome. Arbiter evaluates their recommendations independently. Activation, interruption and termination use queues. Record effectiveness for subsequent selection and reuse.

Lifecycle: select/generate → validate → register → configure → activate → publish recommendations → assess → continue or terminate/suspend → reuse.

## 11. Tactical VLM

### DD_24 — Model-independent tactical inference worker

Initial model **Qwen3.5-0.8B**, target 1–2 s, one active request, continuous sustainable inference. Future gameplay-specific fine-tuning. Interchangeable model-independent backends encapsulate prompt formatting, inference configuration and decoding.

Inputs: latest RGB observation, relevant visual primitives, strategic objective/guidance, recent executed actions and outcomes, available controls.

Outputs: recommended action, intended outcome, applicability conditions, source observation ID/timestamp and expiry. Publish immediately on completion; arbiter evaluates current applicability.

## 12. Strategic VLM

### DD_20 — Structured strategic context publication

| Element | Purpose |
|---|---|
| Current objective | Gameplay goal |
| Gameplay state | Current situation |
| Relevant entities | Objects, enemies, resources, visual characteristics |
| Known mechanics | Action-outcome relationships |
| Preferred behaviors | Objective-appropriate behaviors |
| Conditional recommendations | Observable conditions and behaviors |
| Expected outcomes | Observable success evidence |
| Reassessment conditions | When strategy requires revision |
| Validity | Temporal/contextual applicability |

Conditions reference visual primitives, recognized entities and available programs. Arbiter evaluates them against fresh queue information. Strategic VLM supplies game-specific knowledge; arbiter applies generalist decision logic.

Example: threat approaching from left → move right → increase distance; target aligned → attack → target disappears; health decreasing → evade → health stabilizes; progress stops → explore → progress resumes.

### DD_25 — Conditional strategic decision trajectories

Structured intermediate objectives, activation conditions, recommended behavior/program, expected observable outcome, completion conditions, conditional transitions and reassessment conditions.

| Step | Objective | Behavior | Completion |
|---|---|---|---|
| 1 | Approach target | Follow target | Within range |
| 2 | Engage target | Attack | Target disappears |
| 3 | Collect reward | Navigate | Reward collected |
| 4 | Find next target | Explore | New target identified |

Arbiter independently evaluates trajectory progression. Strategic worker revises trajectories from feedback, using model-independent interfaces. Initial strategic model remains to be selected.

## 13. Assessment and learning

### DD_27 — Independent action-effect assessment and learning worker

Consume executed actions, observations, visual results and strategic context. Associate changes with actual action IDs and timestamps using mechanic-specific observation windows.

| Dimension | Assessment |
|---|---|
| Controllability | Intended movement or interaction |
| Effectiveness | Expected outcome occurred |
| Objective progress | Advance current goal |
| Negative consequences | Health, resources or position deteriorated |
| Repeatability | Consistency in comparable contexts |

Maintain contextual action-effect statistics, discovered mechanics and program effectiveness. Publish assessments to CPU, arbiter, programs and VLMs. Represent attribution uncertainty when multiple actions or autonomous game events could explain changes. Repeated comparable observations strengthen evidence. Temporal attribution initially; predictive world models are a future extension.

## 14. Resource allocation

### DD_26 — Configurable resource allocation and latency protection

| Worker | Resource | Frequency |
|---|---|---|
| Capture/preprocessing | CPU | 20 Hz |
| Visual primitives | CPU | Independent |
| CPU engine | CPU | Up to 20 Hz |
| Programs | CPU | Independent |
| Arbiter/executor | CPU | 5 Hz |
| Tactical VLM | GPU | Continuous |
| Strategic VLM | GPU or remote backend | Asynchronous |
| Learning | CPU | Independent |

Prioritize capture, arbitration and execution. Keep both models resident where capacity permits; coordinate shared GPU scheduling to protect tactical latency. Configure local and competition hardware separately. Monitor resource utilization; introduce dynamic allocation when measurements justify it.

## 15. Reliability

### DD_28 — Independent worker supervision and graceful degradation

Supervisor consumes health, heartbeat and failure queues, detects failures/delays and restarts independent workers where possible.

| Failure | Recovery |
|---|---|
| Visual primitive | Restart; continue with other results |
| CPU | Remaining recommendations or predefined fallback |
| Program | Invalidate recommendations, restart or terminate |
| Tactical timeout | Continue CPU and programs |
| Strategic timeout | Retain applicable context and retry |
| Capture | Alternative capture mechanism |
| Arbiter | Executor watchdog fallback, restart arbiter |

New generation identifier on restart; consumers check freshness and availability. Executor watchdog manages held inputs. Cooperative cancellation, bounded backend timeouts and process isolation where required; Python threads cannot safely be forcibly terminated.

## 16. Runtime memory

### DD_29 — Bounded worker-local runtime memory

| Worker | Initial retention |
|---|---|
| Capture | Latest 2 frames |
| Visual primitives | 1–5 s |
| CPU | 10 s observations/actions |
| Programs | Relevant history since activation |
| Arbiter | 10 s recommendations/feedback |
| Tactical | Latest observation and 5 executed actions |
| Strategic | 60 s summarized history and accumulated episode knowledge |
| Learning | Episode statistics and recent detailed evidence |

All runtime data and measurements remain in RAM. Immutable references support efficient reuse. Summarize older information; publish episode knowledge through queues. Configurable retention.

## 17. Performance requirements

### DD_30 — Independent performance budgets and continuous latency measurement

| Component | Initial target |
|---|---|
| Capture | 20 FPS |
| Preprocessing | ≤5 ms |
| Individual primitive | ≤10 ms |
| CPU decision generation | ≤10 ms |
| Program step | ≤10 ms |
| Queue publication/consumption | ≤1 ms |
| Arbitration | ≤5 ms |
| Dispatch | ≤10 ms |
| CPU frame-to-recommendation | Below 50 ms |
| Action interval | 200 ms |
| Tactical inference | 1–2 s |
| Strategic inference | 5–30 s |

Asynchronous processing overlaps. CPU recommendations become eligible at the next applicable action boundary.

Measure capture FPS/latency/drops; mean, p95 and p99 worker latency; effective frequencies and missed intervals; queue occupancy, message age, latency and overflow; frame-to-recommendation and frame-to-action latency; missed execution boundaries; selection, expiry and rejection rates per source; inference latency/tokens/throughput; CPU, RAM, GPU and VRAM. Measurements remain in RAM. Targets are provisional engineering budgets.

## 18. Functional capability mapping

| ID | Capability | Components |
|---|---|---|
| F1 | Objective understanding | Strategic VLM/context |
| F2 | Visual perception | Capture, preprocessing, primitives |
| F3 | World modelling | Tracking, strategic context, local memory |
| F4 | Mechanics discovery | Strategic VLM, CPU exploration, learning |
| F5 | Strategic planning | Strategic VLM, trajectories |
| F6 | Controller development | Strategic VLM, program library |
| F7 | Real-time execution | CPU, programs, tactical VLM, arbiter, executor |
| F8 | Performance assessment | Learning worker, arbiter |
| F9 | Learning and adaptation | Learning, bandits, strategy refinement, program effectiveness |

Cross-cutting: queues, memory, reusable knowledge, supervision and performance monitoring.

## 19. Existing implementation foundations

| Component | Required evolution |
|---|---|
| env/browser_manager.py | Continuous streaming and RAM frame distribution |
| env/action_executor.py | Queue consumption, feedback and watchdog |
| harnesses/cpu/visual.py | Independent primitives and standard representation |
| harnesses/cpu/adaptive_explorer.py | Objective-aware learning and continuous publication |
| harnesses/runtime.py | Message envelopes and worker contracts |
| harnesses/objectives.py | Computable objectives and progress conditions |
| harnesses/macros.py | Parameterized program library |
| harnesses/strategy.py | Independent strategic worker |
| harnesses/lifecycle.py | Integrate lifecycle evidence with arbitration |
| harnesses/hybrid.py | Independent decision workers and context-aware arbitration |

## 20. Design decision register

| ID | Decision |
|---|---|
| DD_01 | Four asynchronous decision layers |
| DD_02 | Standard visual representation |
| DD_03 | Reusable visual primitives |
| DD_04 | Queue-based worker architecture |
| DD_05 | Common message envelope |
| DD_06 | Source-based recommendation expiry |
| DD_07 | Periodic arbitration |
| DD_08 | Execution feedback |
| DD_09 | Continuous frame capture |
| DD_10 | Dual visual representation |
| DD_11 | Aspect ratio preservation |
| DD_12 | Independent color analysis |
| DD_13 | Resident worker threads |
| DD_14 | Free-threaded Python |
| DD_15 | Independent visual processing workers |
| DD_16 | Thread-safe bounded queues |
| DD_17 | Message-specific retention |
| DD_18 | Timestamp-based asynchronous fusion |
| DD_19 | Independent context-aware arbiter |
| DD_20 | Structured strategic context |
| DD_21 | Context-dependent validity |
| DD_22 | Adaptive CPU engine |
| DD_23 | Reusable program library |
| DD_24 | Model-independent tactical worker |
| DD_25 | Conditional strategic trajectories |
| DD_26 | Configurable resource allocation |
| DD_27 | Independent assessment and learning |
| DD_28 | Independent supervision and degradation |
| DD_29 | Bounded worker-local memory |
| DD_30 | Performance budgets and measurements |

## 21. Resolved architectural questions

| ID | Question | Resolution |
|---|---|---|
| OQ_01 | Capture | DD_09 |
| OQ_02 | Representation | DD_10 |
| OQ_03 | Aspect ratio and coordinates | DD_11 |
| OQ_04 | Color | DD_12 |
| OQ_05 | Concurrency | DD_13, DD_14 |
| OQ_06 | Visual frequencies | DD_15 |
| OQ_07 | Queues | DD_16 |
| OQ_08 | Retention | DD_17 |
| OQ_09 | Temporal consistency | DD_18 |
| OQ_10 | Arbitration | DD_19, DD_20 |
| OQ_11 | Validity | DD_21 |
| OQ_12 | CPU intelligence | DD_22 |
| OQ_13 | Programs | DD_23 |
| OQ_14 | Tactical VLM | DD_24 |
| OQ_15 | Strategic VLM | DD_25 |
| OQ_16 | Resources | DD_26 |
| OQ_17 | Learning | DD_27 |
| OQ_18 | Reliability | DD_28 |
| OQ_19 | Memory | DD_29 |
| OQ_20 | Performance | DD_30 |

## 22. Expected benefits

Continuous gameplay, reduced decision latency through parallel processing, tactical responsiveness, sustained objective-oriented behavior, contextual arbitration, cross-game reuse, continuous adaptation, configurable resource utilization, graceful recovery, model portability, incremental development and performance transparency.

## 23. Remaining implementation and validation activities

- Sustain 20 FPS headless CDP capture.
- Verify free-threaded Python and dependencies.
- Measure primitive latency and concurrent CPU utilization.
- Validate Qwen3.5-0.8B tactical effectiveness and latency.
- Select strategic model and validate concurrent inference.
- Define machine-evaluable condition and entity vocabulary.
- Specify concrete arbitration rules, conflict resolution, ties and action consumption.
- Validate generated programs and cross-game applicability.
- Define objective-aware rewards and causal attribution.
- Validate cancellation, restart and watchdog behavior.
- Measure queue capacity, retention and end-to-end latency.

## 24. Document status

All 30 conceptual design decisions are agreed. Numerical budgets, queue capacities, validity and retention periods are initial configurable defaults requiring measurement. Episode and generation identifiers and complete strategic snapshots are consolidation choices supporting reliability and retention. Existing implementation mapping reflects prior code reviews; complete repository revalidation and implementation remain pending.

