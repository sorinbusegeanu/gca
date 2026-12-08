# GCA — Current system architecture and functional description

Source snapshot: `da019e17109728d96ac32a5f43a3e1eff0961c14` (main, 8 December 2026).
This is a descriptive reference for the V10.2-era implementation, not a new roadmap or acceptance specification. Configuration determines which implemented capabilities are active. Benchmark evidence is revision-specific.

## 1. Purpose and system boundary

GCA is a generalist agent for unfamiliar browser games. It receives public game instructions, permitted controls and visual observations, and produces keyboard/mouse actions. Its objective is normalized gameplay score and generalization. The local default route uses GCA for every game; the separate submission route retains the four existing specialist solvers for their designated games and uses GCA elsewhere.

The official GGA runtime owns browser execution, observations, game timing and input application. The adapter exposes only permitted observations to the agent. Local evaluator readers and post-episode scoring remain isolated from gameplay decisions.

## 2. Component architecture

```mermaid
flowchart TD
    G[Official GGA runtime] --> A[GGAAgentAdapter]
    A --> H[HybridHarness]
    H --> P[Visual processing workers]
    P --> E[Entity tracking and spatial model]
    P --> L[Lifecycle and visual evidence]
    E --> C[CPU adaptive explorer]
    H --> C
    H --> T[Fast tactical VLM worker]
    H --> S[Asynchronous strategic LLM]
    S --> O[Objectives, indicators and semantic definitions]
    O --> E
    O --> R[Objective reward engine]
    S --> M[Guidance, macros and generated controllers]
    T --> C
    R --> C
    C --> D[Final hybrid arbitration]
    M --> D
    L --> D
    D --> A
    A --> G
    G --> F[Execution feedback and next observation]
    F --> H
    G --> V[Isolated evaluator]
    H --> B[Trace and ABTI analysis]
    V --> B
```

| Component | Source | Responsibility |
|---|---|---|
| Official runtime integration | [tools/gga_runtime.py](../tools/gga_runtime.py), [agents/gga_adapter.py](../agents/gga_adapter.py) | Runtime discovery, episode lifecycle, observation conversion, action protocol and feedback |
| Hybrid orchestration | [harnesses/hybrid.py](../harnesses/hybrid.py) | Coordinates workers, strategic state, CPU proposals, execution ownership and arbitration |
| CPU policy | [harnesses/cpu/adaptive_explorer.py](../harnesses/cpu/adaptive_explorer.py) | Candidate generation, contextual exploration, action trials, preferences and reward learning |
| Visual processing | [harnesses/cpu/frames.py](../harnesses/cpu/frames.py), [harnesses/cpu/perception.py](../harnesses/cpu/perception.py) | Frame processing and visual features |
| Entity tracking | [harnesses/cpu/tracking.py](../harnesses/cpu/tracking.py) | Provisional object discovery, semantic detectors and temporal association |
| Spatial model | [harnesses/cpu/spatial.py](../harnesses/cpu/spatial.py) | Camera/motion estimation, player identity, navigation and planning |
| Lifecycle | [harnesses/lifecycle.py](../harnesses/lifecycle.py) | Menu/active/terminal recognition, recovery and rejection evidence |
| Tactical inference | [harnesses/tactical.py](../harnesses/tactical.py) | Asynchronous fast recommendations, request validation and freshness |
| Strategic inference | [harnesses/vlm/](../harnesses/vlm/), [harnesses/hybrid.py](../harnesses/hybrid.py) | Structured model requests, scheduling, validation and state updates |
| Objectives and rewards | [harnesses/objectives.py](../harnesses/objectives.py), [harnesses/rewards.py](../harnesses/rewards.py) | Objective models, indicator registration, extraction and causal reward attribution |
| Execution | [harnesses/actions.py](../harnesses/actions.py), [harnesses/macros.py](../harnesses/macros.py), [harnesses/generated_controller.py](../harnesses/generated_controller.py) | Action contracts, bounded programs and isolated generated controllers |
| Configuration | [harnesses/capabilities.py](../harnesses/capabilities.py) | Capability switches; profile and runtime settings determine actual activation |
| Evaluation | [tools/abti/](../tools/abti/) | Benchmark orchestration, trace analysis, capability health and effectiveness |

## 3. Observation-to-action cycle

The official adapter implements synchronous Agent.step(obs, tools), bridging to a persistent asynchronous event loop. Each episode establishes a public game context and resets episode-local state.

1. The adapter converts the official observation to HarnessObservation, retaining visual frame identity, capture provenance, episode identity and prior action feedback.
2. HybridHarness collects completed strategic work, checks applicability and updates validated state. Visual workers process observations and publish available snapshots.
3. The CPU explorer builds or refreshes legal candidates from controls, visual context and applicable semantic/spatial evidence. It scores candidates and proposes an action or continuing trial.
4. When enabled, the tactical worker supplies applicable recommendations and receives new observation requests. Tactical guidance can influence CPU selection.
5. Temporal memory, mechanics experiments and reward processing consume observed effects and execution evidence. Lifecycle recognition and rejection processing evaluate current visual evidence.
6. Hybrid arbitration resolves strategic immediate actions, macros, generated controllers, CPU proposals and lifecycle ownership into a final executable plan. Startup and verification gates can temporarily defer ordinary actions.
7. The adapter validates and converts the selected plan to official protocol actions or sequences. The runtime executes them and supplies subsequent observations and feedback.
8. Strategic scheduling submits eligible requests asynchronously when the strategic worker is available. Subsequent decisions consume completed results.

The stages overlap in time. A decision may use a current frame with older asynchronous worker results; provenance and freshness checks govern applicability. Official frame ordering is important because physical browser event timestamps are not always exposed; submission timestamps may be uncertain proxies.

## 4. Decision engines and scheduling

### CPU adaptive explorer

The CPU provides the ordinary real-time policy. It enumerates legal actions from public controls, including discrete presses and continuous holds, and can extend the pool with semantic or spatial candidates. It uses contextual action statistics, exploration/exploitation scoring, trial persistence and duration adaptation. Guidance, rejection penalties, mechanics/effect preferences and objective rewards can modify candidate selection. Visual novelty and controllability are distinct from objective progress.

Action trials and execution feedback connect selection to observed effects. The CPU supports objective reward updates and candidate/context attribution. An action proposal alone is not evidence of physical execution.

### Fast tactical VLM

TacticalWorker uses a configurable HTTP inference backend, optionally with adaptive visual input. Requests include objective and observation context. Structured responses can recommend existing or dynamically registered candidates, directions and visual findings. The hybrid harness validates the response, resolves candidate identity and determines its authority. Episode, scene, objective, age and applicability constrain use. The worker has timeout, readiness and episode cleanup handling; ordinary CPU control remains available when tactical results are unavailable.

Tactical selection, change to the CPU choice, final arbitration and dispatch are separate events. Tactical benefit requires linked outcome evidence.

### Strategic LLM

Strategic requests are asynchronous and scheduled by eligibility, priority, missing capabilities and events. Focused request types include objective understanding, lifecycle recovery, entity discovery, indicator discovery and minimal coaching. The hybrid harness assembles public instructions, current/temporal observations, relevant action history and spatial context according to request type. Validated results may update objectives, semantic definitions, progress indicators, strategic guidance, immediate actions, action programs or generated controllers.

Mandatory initialization and discovery compete with routine coaching for the available strategic worker. A pending request may coexist with CPU gameplay, subject to explicit startup/recovery gates. Completed results must remain applicable to the current episode and scene.

## 5. Visual perception and spatial understanding

VisualFrame and visual workers provide frame-backed observations and independently processed features. CPU perception extracts image changes and visual components. The lifecycle subsystem uses visual signatures, OCR and post-input activity evidence to recognize title/menu, active and terminal states; uncertain is a valid state when evidence is inadequate.

AutonomousObjectTracker discovers provisional objects using quantized connected components, appearance, size, position and temporal association. ObjectTracker uses accepted semantic definitions and component/template matching to produce named tracks. Provisional tracks are not automatically actionable game entities. Semantic discoveries can enrich existing tracks after source-grounded validation.

SpatialWorldModel combines visual motion, camera compensation and input-motion correlation to estimate player identity, entity motion, acceleration, inertia and input delay. It maintains a bounded navigation representation with unknown areas and observed traversability. Spatial planning supports approach, avoidance, interception and short-horizon movement proposals when suitable fresh player and target evidence exists. The CPU candidate builder consumes eligible spatial outputs; the hybrid harness can merge independently confirmed spatial player identity into its entity evidence.

The spatial worker is asynchronous. A successful spatial update does not establish semantic correctness, target availability or successful navigation.

## 6. Objective understanding and learning

The objective model represents the game goal and current objective using public instructions and visual evidence. Indicator discovery proposes observable progress signals and extraction definitions. ObjectiveRewardEngine registers accepted indicators, checks applicability, extracts measurements, records execution evidence and constructs reward events.

```mermaid
flowchart LR
    A[Public objective] --> B[Validated objective model]
    B --> C[Indicator discovery]
    C --> D[Registered indicator]
    D --> E[Fresh measurement]
    F[Confirmed execution and trial] --> G[Reward attribution]
    E --> G
    G --> H[Eligible CPU learning update]
    H --> I[Future candidate scores]
```

Each link requires appropriate provenance and validation. Indicator registration is not measurement success; measurement is not necessarily attributable reward. Reward eligibility, trial/execution correlation and learning application are separate stages. Evaluator scores are post-episode assessment, not gameplay rewards.

## 7. Execution ownership and recovery

The hybrid harness begins with a CPU proposal and evaluates applicable strategic immediate actions, compiled macros and generated-controller proposals. It resolves execution ownership before producing the final plan. Macro ownership uses the runtime sequence path; generated controllers provide bounded visual feedback control through an isolated worker. Lifecycle recovery can override ordinary gameplay ownership when required. Recovery completion is checked against fresh post-dispatch observations.

Generated controllers support reusable visual/spatial primitives, replay validation on recent chronological screenshots and monitoring for stagnation or regression after input. Their activation and effectiveness depend on configuration and actual generated proposals.

The adapter converts key presses, holds, mouse actions and supported sequences to the official protocol, validates them and tracks subsequent feedback. Episode termination cleans up pending inference, programs and controller resources.

## 8. Functional capability status

Implemented means a code path exists; exercised means relevant runtime evidence exists in a particular run; effective means an attributable gameplay benefit has been demonstrated. These are distinct.

| Capability | Implementation status | Published evidence and limits |
|---|---|---|
| Official runtime and adapter | Implemented | Four-game execution and local scoring demonstrated |
| CPU exploration and physical actions | Implemented | Effective actions recorded; action quality varies |
| Visual lifecycle and recovery | Implemented | Active recognition demonstrated in some games; Blarglike remained uncertain for most of the cited 2B episode |
| Strategic objective and guidance | Implemented | Validated results recorded; initialization can consume substantial episode time |
| Tactical recommendations | Implemented, configurable | Selection and dispatch demonstrated in Off Line diagnostics; beneficial objective reward attribution remains unestablished |
| Semantic discovery and tracking | Implemented | Registration and some tracks demonstrated; reliable actionable tracks remain inconsistent |
| Autonomous tracking and spatial model | Implemented, configurable | Spatial updates and some player identity evidence recorded; live navigation effectiveness remains unestablished |
| Objective reward learning | Implemented, configurable | Recent cited runs lack a complete demonstrated measurement-to-learning chain |
| Macros and generated controllers | Implemented, configurable | Historical execution and deterministic tests exist; current profile-specific effectiveness requires trace evidence |
| Persistent cross-game skills and policy optimization | Roadmap direction | V11/V12 scope should be read from the authoritative roadmap; no completion claim is made here |

## 9. Benchmarking and current evidence

ABTI separates gameplay score from component activation, output validity, decision influence, physical dispatch and observed outcome. The standard development protocol is four official games, 300 seconds each, seed 67, one run, headless. Short single-game diagnostics are useful for targeted investigations and are not standard-version comparisons.

The published V10.2 Qwen3.5-2B 60-second four-game report records:

| Game | Raw score | Normalized score |
|---|---:|---:|
| Asteroid Capitalist | 500 | 0.086806 |
| Blarglike | 2 | 0.001110 |
| Cavebots | 59 | 0.098333 |
| Off Line | 53 | 0.067862 |
| Aggregate | — | 0.063528 |

This is historical evidence from source revision 33bd6e7799088c1c6d4d1dca10e8b128cdcb5b26, not a measurement of the source snapshot documented here. Its main weaknesses include Blarglike lifecycle uncertainty and action starvation, delayed strategic initialization, missing objective reward measurements, tactical errors and incomplete visual evidence. Subsequent code changes require matched validation before claiming resolution or score improvement.

## 10. Reference documents and scope

- [Project instructions](../AGENTS.md): objective, boundaries and development rules.
- [Roadmap](roadmap.md): authoritative milestone scope and acceptance.
- [V9](experiments/V9.md): official runtime migration.
- [V10](experiments/V10.md) and [V10.2](experiments/V10.2.md): spatial capabilities and runtime corrections.
- [Benchmark results](benchmark-results.md): historical standard performance.
- [ABTI methodology](trace-analysis/ABTI.md) and [issue register](abti-issues.md).
- [Published 2B diagnostic](../abti/v102_tactical_on_qwen35_2b_fourgame_60_retry/benchmark-report.md).
- [Score optimization skill](../.agents/skills/gca-score-optimization/SKILL.md).

This reference was assembled from the main-branch source interfaces, hybrid decision flow and existing implementation/benchmark records. It is not an exhaustive audit of every function or profile. No new gameplay run or test execution was performed for this documentation snapshot.


## 11. Functional mapping (F1–F9)

| Function | Current implementation |
|---|---|
| F1 Objective understanding | Structured objectives, sub-objectives, visual evidence and indicator discovery |
| F2 Visual perception | Frame features, OCR, visual signatures, semantic and provisional object tracking |
| F3 World modelling | Temporal memory, entity identity, camera compensation and spatial/navigation state |
| F4 Mechanics discovery | Bounded experiments, execution-linked effects and reusable behaviors |
| F5 Strategic planning | Asynchronous structured reasoning, guidance and applicability checks |
| F6 Controller development | Validated macros, isolated generated controllers and replay checks |
| F7 Real-time execution | Official runtime, asynchronous workers, final ownership arbitration and input cleanup |
| F8 Performance assessment | Visual indicators, execution-linked rewards and isolated ABTI evaluation |
| F9 Learning and adaptation | Contextual CPU statistics, reward updates, trial adaptation and episode-local knowledge |

The G1–G6 functional grouping and ABTI reporting are documented in section 14.
They diagnose the existing decision and execution path; they are not additional
decision engines.

## 12. Architectural decisions

- The official runtime owns observation acquisition, game clock and physical input execution.
- Observations carry explicit identity, clocks, provenance and public execution feedback.
- Controllers propose actions; final arbitration resolves ownership, applicability and release requirements.
- Background inference uses configurable model backends and freshness-checked structured responses.
- Evaluator truth remains isolated from agent observations and learning.
- Performance comparisons use matched protocols and explicit score coverage. Historical benchmark configurations remain distinct from the current standard.

## 13. Historical design records

The following historical records are preserved at the immutable commit preceding consolidation. They contain the original F1–F9 implementation mapping through V6, V1.1 architectural decisions, timing evidence, historical benchmark coverage and source boundaries. Their implementation descriptions apply to their stated historical versions.

- [Historical functional mapping](https://github.com/sorinbusegeanu/gca/blob/0d0e26f30adb2e60b46e314cc0645b8ea9554ca3/docs/design/functional-mapping.md)
- [Historical V1.1 architecture decisions](https://github.com/sorinbusegeanu/gca/blob/0d0e26f30adb2e60b46e314cc0645b8ea9554ca3/docs/design/architecture-decisions.md)

The V1 final run recorded 250 calls and 12,342,363 tokens; mean inference ranged from 7.74 to 10.55 seconds and p95 from 12.19 to 16.77 seconds across games. Its four-game aggregate was 0.028855 with three scored games (valid-score mean 0.038474). V5.1 subsequently recorded 0.127105 with full coverage and 132 passing tests. These are historical protocol-specific results; see the corresponding experiment records for interpretation.

Additional superseded design records, preserved at the pre-cleanup revision:

- [Incremental architecture V0–V9](https://github.com/sorinbusegeanu/gca/blob/bcd0390eb1ce30bb226566e674df896a34c73bfd/docs/architecture.md): historical runtime, protocol, tracing and controller evolution.
- [Reference design v0.2](https://github.com/sorinbusegeanu/gca/blob/bcd0390eb1ce30bb226566e674df896a34c73bfd/docs/design/GCA-reference-design-v0.2.md): reconstructed V1.1 working design, superseded by the current F1–F9 mapping and roadmap.

The independent dataset acquisition architecture remains documented in [docs/datasets/architecture.md](datasets/architecture.md). Historical legacy runtime details remain in the experiment records and immutable architecture history above.

## 14. Functional diagnostic groups (G1–G6)

ABTI organizes gameplay evidence into six functional groups. These groups combine
the existing F1–F9 capability map with correlated runtime events; they do not
introduce new gameplay policies or bypass evaluator isolation.

| Group | Functions | Diagnostic information |
|---|---|---|
| G1 — Objective understanding | F1 | Initial and validated objective, timestamped refinements, and reasons for changes. |
| G2 — Game-state understanding | F2, F3 | Lifecycle, player identity and position, relevant entities, spatial relationships, update frequency and freshness. |
| G3 — Behaviour selection | F4, F5, F6 | Selected behaviour, intended effect, selection rationale, decision source, strongest alternative and independent visual appropriateness. |
| G4 — Action execution | F7 | Confirmed physical actions, persistence, execution failures and inter-dispatch inactivity candidates. |
| G5 — Objective progress | F8 | Objective indicators, measured progress and explicitly attributed behaviour outcomes. |
| G6 — Learning and adaptation | F9 | Learned mechanics, reinforced or rejected behaviours and resulting decision changes. |

`analysis.json` stores per-game summaries and a chronological significant-event
timeline. Timeline entries retain event, observation, candidate, trial, request
and execution references so repeated trace events can be aggregated without
losing source evidence. The Markdown reports include a compact group summary,
chronological evolution and findings ranked by qualitative expected
normalized-score impact. A qualitative tier is a prioritization aid, not a
numeric score-gain estimate; causal impact still requires matched gameplay
benchmarks.

The ordinary ABTI benchmark analysis always generates the compact G1–G6 summary.
`tools.abti.cli benchmark --debug` enables extra chronological functional
transition events and bounded targeted screenshots for objective, state,
behaviour, execution, progress and learning transitions. Debug retention does
not change agent decisions. Exact screenshot pairs and independent assessments
are used when available; missing images, uncertain causality and absent
telemetry remain explicit evidence gaps.

## 15. Reflection cycles (L1–L5)

GCA has five architectural reflection levels: three within gameplay and two
outside gameplay. Reflection uses evidence from previous decisions to assess
and refine subsequent decisions. Gameplay reflection primarily follows an
observe–assess–adapt pattern; explicit multi-pass critique before delivery
is most evident in the external optimization workflow.

| Level | Scope | Reflection cycle | Implementation |
|---|---|---|---|
| L1 — CPU action reflection | Gameplay | Select action → execute → observe effect → update candidate statistics | Deterministic feedback and adaptation |
| L2 — Tactical decision reflection | Gameplay | Recommend → validate → arbitrate → assess outcome | Partial; recommendation validation and outcome tracking |
| L3 — Strategic reflection | Gameplay | Plan → observe outcomes → reassess → refine or replace strategy | Explicit strategy reflection and reassessment |
| L4 — Episode reflection | Post-episode | Analyze traces → assess effectiveness → identify failures → investigate causes | ABTI staged analysis |
| L5 — System reflection | Development | Form hypothesis → critique → implement correction → benchmark → reassess | Score optimization skill |

```mermaid
flowchart TD
    L5["L5 System reflection"] --> L4["L4 Episode reflection"]
    L4 --> L3["L3 Strategic reflection"]
    L3 --> L2["L2 Tactical reflection"]
    L2 --> L1["L1 CPU action reflection"]
    L1 --> E["Physical execution and observed effects"]
    E --> L1
    E --> L2
    E --> L3
    E --> L4
    L4 --> L5
```

### 15.1 Gameplay reflection

**L1 — CPU action reflection.** The adaptive explorer maintains contextual
candidate statistics, action trials, rejection penalties and objective reward
updates. Execution-linked observations inform subsequent candidate selection.
This is algorithmic reflection implemented in
[`harnesses/cpu/adaptive_explorer.py`](../harnesses/cpu/adaptive_explorer.py).

**L2 — Tactical decision reflection.** Tactical recommendations are validated
and arbitrated against CPU candidates and strategic guidance. Recommendation
selection, dispatch and outcome evidence support assessment. This level is
partial: the inspected tactical path has no dedicated LLM critique-and-revision
pass before dispatch. See [`harnesses/tactical.py`](../harnesses/tactical.py)
and [`harnesses/hybrid.py`](../harnesses/hybrid.py).

**L3 — Strategic reflection.** The hybrid harness maintains strategy trials,
objectives, expected outcomes, reassessment conditions and prior outcomes.
Stagnation, repetitive actions, controller failure, visible progress and
objective completion can trigger reassessment. Strategy outcomes are assessed
as productive, completed, failed, stagnant, regressing or uncertain, and review
frequency adapts to productivity and uncertainty. The `strategy_reflection`
knowledge fact supplies previous objectives, current strategy and recent
outcomes to subsequent strategic requests. The agent can continue, refine or
replace its strategy. See [`harnesses/hybrid.py`](../harnesses/hybrid.py).

### 15.2 External reflection

**L4 — Episode reflection.** ABTI evaluates completed episodes through
deterministic checks, component effectiveness assessment, G1–G6 functional
diagnostics, issue classification and staged root-cause investigation.
Independent visual assessments supplement trace evidence when available.
See [ABTI](trace-analysis/ABTI.md).

**L5 — System reflection.** The
[`gca-score-optimization` skill](../.agents/skills/gca-score-optimization/SKILL.md)
uses benchmark evidence to formulate hypotheses, challenge them with a
fresh-context reviewer, implement targeted corrections and validate them
through controlled gameplay experiments. Subsequent results inform whether
corrections are retained, revised or reverted.

### 15.3 Relationship to G1–G6

| Functional group | Reflection contribution |
|---|---|
| G1 — Objective understanding | Objective refinement through strategic reassessment |
| G2 — Game-state understanding | Continuous perception updates and validation |
| G3 — Behaviour selection | Tactical arbitration, strategic reassessment and CPU candidate adaptation |
| G4 — Action execution | Execution feedback and failure recovery |
| G5 — Objective progress | Measurement and assessment of observed outcomes |
| G6 — Learning and adaptation | Reinforcement, rejection, acquired knowledge and strategy adaptation |

G5 and G6 provide the feedback needed to improve subsequent gameplay decisions.
L4 and L5 use episode evidence to improve the system itself.

### 15.4 Effectiveness and validation status

The levels describe implemented mechanisms and their architectural scope,
rather than demonstrated effectiveness. The
[V10.2.16 run](../abti/blarg_v10216_physical_dispatch_trace_60s/abti-summary.md)
reported zero attributed objective rewards, zero confirmed tactical outcomes,
validated objective initialization after 35.4 seconds and zero completed
root-cause investigations. Reliable objective measurement and outcome
attribution are therefore central to improving gameplay reflection.

A dedicated pre-execution LLM critique-and-refinement cycle, particularly
for strategic decisions, remains a potential extension rather than a
confirmed implemented capability.
