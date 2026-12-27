# **GCA — Real-Time Event-Driven Agent Architecture**

**Version:** 1.0\
**Status:** Agreed conceptual architecture\
**Scope:** Generalist gaming agent runtime\
**Design decisions:** DD_01–DD_30\
**Open questions:** OQ_01–OQ_20 resolved

## **1. Purpose**

GCA provides a generalist gaming agent capable of playing previously unseen games through visual observations, keyboard and mouse interactions, autonomous reasoning and continuous learning.

The architecture combines four complementary decision capabilities:

- CPU-based adaptive gameplay intelligence.
- Reusable execution programs.
- Fast tactical VLM reasoning.
- Strategic VLM reasoning and planning.

These capabilities operate concurrently, at independent frequencies, within a queue-based event-driven architecture. An independent context-aware arbiter evaluates their recommendations and determines the action to execute every 200 ms.

## **2. Architectural assumptions**

| ID   | Assumption                                                                                      |
| ---- | ----------------------------------------------------------------------------------------------- |
| A_01 | Standard CPU visual representation is 160 × 120 pixels, 8-bit grayscale.                        |
| A_02 | Gameplay observations are captured at 20 FPS, with action execution opportunities every 200 ms. |
| A_03 | Individual CPU visual primitives target processing latency below 10 ms.                         |
| A_04 | The CPU decision engine continuously maintains an executable action recommendation.             |
| A_05 | Decision layers operate asynchronously at independent frequencies.                              |
| A_06 | Recommendations carry source timestamps, expiry timestamps and applicability conditions.        |
| A_07 | A single arbiter determines the action to execute.                                              |
| A_08 | Observation, action and outcome information is distributed through queues.                      |
| A_09 | Visual coordinates use a consistent normalized coordinate system.                               |
| A_10 | Executed actions are associated with subsequent observable gameplay changes.                    |
| A_11 | Visual processing algorithms are reusable across games.                                         |
| A_12 | CPU visual primitives execute concurrently as resident workers.                                 |
| A_13 | Visual processing results are timestamped and published immediately.                            |
| A_14 | Each visual primitive operates at an independently configurable frequency.                      |
| A_15 | Real-time processing prioritizes the latest applicable information.                             |
| A_16 | Runtime capabilities are implemented as independent resident workers.                           |
| A_17 | All inter-worker communication takes place through queues.                                      |
| A_18 | Each worker operates at its own sustainable frequency.                                          |
| A_19 | Workers consume information through independent queue subscriptions.                            |
| A_20 | The arbiter determines an executable action every 200 ms.                                       |
| A_21 | Executed actions and observed outcomes are published as feedback events.                        |
| A_22 | Queue capacities and worker-local memory retention are bounded and configurable.                |

## **3. Design principles**

| ID    | Principle                  | Description                                                                                    |
| ----- | -------------------------- | ---------------------------------------------------------------------------------------------- |
| DP_01 | Continuous gameplay        | Gameplay execution continues while reasoning and learning occur asynchronously.                |
| DP_02 | Progressive intelligence   | Decision capabilities provide recommendations at different levels of intelligence and latency. |
| DP_03 | Temporal independence      | Each worker operates at its own frequency.                                                     |
| DP_04 | Queue-based communication  | All information exchange between workers uses queues.                                          |
| DP_05 | Modularity                 | Capabilities can be independently developed, tested and replaced.                              |
| DP_06 | Composability              | Workers combine information published by other workers.                                        |
| DP_07 | Freshness                  | Decisions use the latest applicable information.                                               |
| DP_08 | Generality                 | Algorithms, mechanics and programs are designed for cross-game reuse.                          |
| DP_09 | Single execution authority | The arbiter selects actions and the action executor dispatches them.                           |
| DP_10 | Closed-loop learning       | Observed gameplay outcomes continuously improve decision intelligence.                         |

## **4. Logical architecture**

\#chatgpt-mermaid-\_r_92s\_{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:14px;fill:rgb(255, 255, 255);}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}#chatgpt-mermaid-\_r_92s\_ .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-\_r_92s\_ .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-\_r_92s\_ .error-icon{fill:rgba(255, 255, 255, 0.03137254901960784);}#chatgpt-mermaid-\_r_92s\_ .error-text{fill:rgb(255, 255, 255);stroke:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_92s\_ .edge-thickness-normal{stroke-width:1px;}#chatgpt-mermaid-\_r_92s\_ .edge-thickness-thick{stroke-width:3.5px;}#chatgpt-mermaid-\_r_92s\_ .edge-pattern-solid{stroke-dasharray:0;}#chatgpt-mermaid-\_r_92s\_ .edge-thickness-invisible{stroke-width:0;fill:none;}#chatgpt-mermaid-\_r_92s\_ .edge-pattern-dashed{stroke-dasharray:3;}#chatgpt-mermaid-\_r_92s\_ .edge-pattern-dotted{stroke-dasharray:2;}#chatgpt-mermaid-\_r_92s\_ .marker{fill:rgba(255, 255, 255, 0.4980392156862745);stroke:rgba(255, 255, 255, 0.4980392156862745);}#chatgpt-mermaid-\_r_92s\_ .marker.cross{stroke:rgba(255, 255, 255, 0.4980392156862745);}#chatgpt-mermaid-\_r_92s\_ svg{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:14px;}#chatgpt-mermaid-\_r_92s\_ p{margin:0;}#chatgpt-mermaid-\_r_92s\_ .label{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_92s\_ .cluster-label text{fill:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_92s\_ .cluster-label span{color:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_92s\_ .cluster-label span p{background-color:transparent;}#chatgpt-mermaid-\_r_92s\_ .label text,#chatgpt-mermaid-\_r_92s\_ span{fill:rgb(255, 255, 255);color:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_92s\_ .node rect,#chatgpt-mermaid-\_r_92s\_ .node circle,#chatgpt-mermaid-\_r_92s\_ .node ellipse,#chatgpt-mermaid-\_r_92s\_ .node polygon,#chatgpt-mermaid-\_r_92s\_ .node path{fill:rgb(26, 40, 61);stroke:rgb(31, 78, 148);stroke-width:1px;}#chatgpt-mermaid-\_r_92s\_ .rough-node .label text,#chatgpt-mermaid-\_r_92s\_ .node .label text,#chatgpt-mermaid-\_r_92s\_ .image-shape .label,#chatgpt-mermaid-\_r_92s\_ .icon-shape .label{text-anchor:middle;}#chatgpt-mermaid-\_r_92s\_ .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}#chatgpt-mermaid-\_r_92s\_ .rough-node .label,#chatgpt-mermaid-\_r_92s\_ .node .label,#chatgpt-mermaid-\_r_92s\_ .image-shape .label,#chatgpt-mermaid-\_r_92s\_ .icon-shape .label{text-align:center;}#chatgpt-mermaid-\_r_92s\_ .node.clickable{cursor:pointer;}#chatgpt-mermaid-\_r_92s\_ .root .anchor path{fill:rgba(255, 255, 255, 0.4980392156862745)!important;stroke-width:0;stroke:rgba(255, 255, 255, 0.4980392156862745);}#chatgpt-mermaid-\_r_92s\_ .arrowheadPath{fill:rgba(255, 255, 255, 0.4980392156862745);}#chatgpt-mermaid-\_r_92s\_ .edgePath .path{stroke:rgba(255, 255, 255, 0.4980392156862745);stroke-width:1px;}#chatgpt-mermaid-\_r_92s\_ .flowchart-link{stroke:rgba(255, 255, 255, 0.4980392156862745);fill:none;}#chatgpt-mermaid-\_r_92s\_ .edgeLabel{background-color:rgba(24, 24, 24, 1);text-align:center;}#chatgpt-mermaid-\_r_92s\_ .edgeLabel p{background-color:rgba(24, 24, 24, 1);}#chatgpt-mermaid-\_r_92s\_ .edgeLabel rect{opacity:0.5;background-color:rgba(24, 24, 24, 1);fill:rgba(24, 24, 24, 1);}#chatgpt-mermaid-\_r_92s\_ .labelBkg{background-color:rgba(24, 24, 24, 0.5);}#chatgpt-mermaid-\_r_92s\_ .cluster rect{fill:rgba(255, 255, 255, 0.03137254901960784);stroke:rgba(255, 255, 255, 0.082);stroke-width:1px;}#chatgpt-mermaid-\_r_92s\_ .cluster text{fill:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_92s\_ .cluster span{color:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_92s\_ div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:12px;background:rgba(255, 255, 255, 0.03137254901960784);border:1px solid rgba(255, 255, 255, 0.082);border-radius:2px;pointer-events:none;z-index:100;}#chatgpt-mermaid-\_r_92s\_ .flowchartTitleText{text-anchor:middle;font-size:18px;fill:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_92s\_ rect.text{fill:none;stroke-width:0;}#chatgpt-mermaid-\_r_92s\_ .icon-shape,#chatgpt-mermaid-\_r_92s\_ .image-shape{background-color:rgba(24, 24, 24, 1);text-align:center;}#chatgpt-mermaid-\_r_92s\_ .icon-shape p,#chatgpt-mermaid-\_r_92s\_ .image-shape p{background-color:rgba(24, 24, 24, 1);padding:2px;}#chatgpt-mermaid-\_r_92s\_ .icon-shape .label rect,#chatgpt-mermaid-\_r_92s\_ .image-shape .label rect{opacity:0.5;background-color:rgba(24, 24, 24, 1);fill:rgba(24, 24, 24, 1);}#chatgpt-mermaid-\_r_92s\_ .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}#chatgpt-mermaid-\_r_92s\_ .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}#chatgpt-mermaid-\_r_92s\_ .node .neo-node{stroke:rgb(31, 78, 148);}#chatgpt-mermaid-\_r_92s\_ [data-look="neo"].node rect,#chatgpt-mermaid-\_r_92s\_ [data-look="neo"].cluster rect,#chatgpt-mermaid-\_r_92s\_ [data-look="neo"].node polygon{stroke:url(#chatgpt-mermaid-\_r_92s\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_92s\_ [data-look="neo"].swimlane.cluster rect{filter:none;}#chatgpt-mermaid-\_r_92s\_ [data-look="neo"].node path{stroke:url(#chatgpt-mermaid-\_r_92s\_-gradient);stroke-width:1px;}#chatgpt-mermaid-\_r_92s\_ [data-look="neo"].node .outer-path{filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_92s\_ [data-look="neo"].node .neo-line path{stroke:rgb(31, 78, 148);filter:none;}#chatgpt-mermaid-\_r_92s\_ [data-look="neo"].node circle{stroke:url(#chatgpt-mermaid-\_r_92s\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_92s\_ [data-look="neo"].node circle .state-start{fill:#000000;}#chatgpt-mermaid-\_r_92s\_ [data-look="neo"].icon-shape .icon{fill:url(#chatgpt-mermaid-\_r_92s\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_92s\_ [data-look="neo"].icon-shape .icon-neo path{stroke:url(#chatgpt-mermaid-\_r_92s\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_92s\_ .node text{font-size:14px;font-weight:600;letter-spacing:normal;fill:rgb(232, 232, 232);}#chatgpt-mermaid-\_r_92s\_ .edgeLabels text{font-size:13px;font-weight:600;letter-spacing:-0.08px;fill:rgb(232, 232, 232);}#chatgpt-mermaid-\_r_92s\_ .node tspan[font-weight="normal"],#chatgpt-mermaid-\_r_92s\_ .edgeLabels tspan[font-weight="normal"]{font-weight:600;}#chatgpt-mermaid-\_r_92s\_ .edgeLabel .label rect{opacity:1;rx:13px;ry:13px;fill:rgb(19, 19, 19);stroke:rgb(47, 47, 47);stroke-width:1px;}#chatgpt-mermaid-\_r_92s\_ .node rect,#chatgpt-mermaid-\_r_92s\_ .node circle,#chatgpt-mermaid-\_r_92s\_ .node ellipse,#chatgpt-mermaid-\_r_92s\_ .node polygon,#chatgpt-mermaid-\_r_92s\_ .node path{fill:rgb(24, 24, 24);stroke:rgba(255, 255, 255, 0.1);stroke-width:1px;}#chatgpt-mermaid-\_r_92s\_ .node rect{rx:16px;ry:16px;}#chatgpt-mermaid-\_r_92s\_ .mermaid-decision .label-container{fill:rgb(19, 19, 19);stroke:rgb(47, 47, 47);stroke-dasharray:2,2;}#chatgpt-mermaid-\_r_92s\_ .edgePaths .flowchart-link{stroke:rgba(255, 255, 255, 0.498);stroke-width:1px;stroke-linecap:round;stroke-linejoin:round;}#chatgpt-mermaid-\_r_92s\_ .marker{fill:rgba(255, 255, 255, 0.498);stroke:rgba(255, 255, 255, 0.498);}#chatgpt-mermaid-\_r_92s\_ :root{--mermaid-font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;}Game environmentFrame capture workerFrame preprocessing workerFrame queuesVisual primitive workersVisual result queuesCPU decision engineExecution program workersFast tactical VLMStrategic VLMProgram library managerCPU recommendation queueProgram recommendationqueuesTactical recommendationqueueStrategic context queueContext-aware arbiterSelected action queueAction executorExecuted action queuesAssessment and learningworkerLearning result queuesProgram queues

The diagram represents logical information flows. Each inter-worker connection is implemented through a queue. Logical queue groups represent independent subscriptions for their respective consumers.

Runtime supervision and performance monitoring are cross-cutting capabilities.

## **5. Decision layers**

### **DD_01 — Four asynchronous decision layers**

| Layer | Capability          | Target latency       | Responsibility                                                                 |
| ----- | ------------------- | -------------------- | ------------------------------------------------------------------------------ |
| L1    | CPU decision engine | Below 50 ms          | Continuous adaptive gameplay recommendations                                   |
| L2    | Execution programs  | Below 50 ms per step | Reusable, sustained gameplay behaviors                                         |
| L3    | Fast tactical VLM   | 1–2 seconds          | Tactical reasoning and action recommendations                                  |
| L4    | Strategic VLM       | 5–30 seconds         | Objective understanding, mechanics discovery, planning and program development |

All four layers operate concurrently.

The CPU engine continuously maintains an action recommendation and can revise it whenever new observations become available.

Execution programs provide recommendations based on their current state and visual observations.

The fast VLM produces tactical recommendations that become available to the arbiter immediately after inference.

The strategic VLM produces longer-lived gameplay context, conditional recommendations and decision trajectories.

The arbiter independently evaluates information from all relevant queues.

## **6. Visual perception architecture**

### **DD_02 — Standard visual representation**

The standard CPU visual representation is:

| Property                 | Value           |
| ------------------------ | --------------- |
| Width                    | 160 pixels      |
| Height                   | 120 pixels      |
| Color depth              | 8-bit grayscale |
| Frame size               | 19,200 bytes    |
| Capture frequency        | 20 FPS          |
| Raw grayscale throughput | 384 KB/s        |

The original RGB representation is retained as supplementary visual information.

### **DD_03 — Reusable visual primitives**

The visual perception subsystem provides reusable algorithms applicable across games.

| Primitive            | Responsibility                                            |
| -------------------- | --------------------------------------------------------- |
| Frame difference     | Identify changed regions and magnitude of visual changes. |
| Motion estimation    | Determine movement direction and velocity.                |
| Edge detection       | Identify boundaries and geometric structures.             |
| Connected components | Identify spatially connected visual regions.              |
| Object tracking      | Track visual entities across consecutive observations.    |
| Template matching    | Recognize previously identified visual patterns.          |
| Scene similarity     | Identify scene changes and recurring gameplay states.     |
| Color analysis       | Identify color-specific entities and regions.             |

Primitive results provide the foundation for world modelling, reactive behavior, mechanics discovery and action-effect assessment.

### **DD_09 — Continuous frame capture**

Use continuous browser frame streaming through the Chrome DevTools Protocol screencast mechanism.

The frame capture worker:

- Targets 20 FPS.
- Assigns frame identifiers and monotonic timestamps.
- Publishes captured frames immediately.
- Retains frame data in RAM.
- Supports periodic CDP screenshot capture as an alternative capture mechanism.

Actual headless browser capture performance requires validation.

### **DD_10 — Dual visual representation**

Each observation provides two representations:

| Representation      | Primary consumers                                                    |
| ------------------- | -------------------------------------------------------------------- |
| 160 × 120 grayscale | CPU visual primitives, CPU decision engine and execution programs    |
| Original RGB        | VLMs, color analysis and programs requiring additional visual detail |

The preprocessing worker generates the grayscale representation once and distributes immutable frame references through queues.

### **DD_11 — Aspect ratio preservation**

Frame preprocessing preserves the original aspect ratio.

Images are proportionally resized and centered within the standard 160 × 120 canvas using padding.

Frame metadata includes the original viewport dimensions, active image region, scaling factor and coordinate transformations.

This ensures consistent mapping between visual detections and executable mouse coordinates.

### **DD_12 — Independent color analysis**

A dedicated color analysis worker consumes RGB observations and publishes color-related visual features.

Potential results include dominant colors, color-specific regions, color changes and recognized color signatures.

Other workers consume these results through subscriptions.

### **DD_15 — Independent visual processing workers**

Each visual primitive operates as an independent resident worker.

Workers:

- Subscribe to required frame and visual result queues.
- Process observations at independently configurable frequencies.
- Target processing latency below 10 ms per operation.
- Publish results immediately upon completion.
- Maintain the local history required by their algorithms.
- Prioritize the latest available observations.

Visual processing workers may consume results produced by other visual processing workers.

## **7. Runtime and communication architecture**

### **DD_04 — Queue-based worker architecture**

Every runtime capability operates as an independent worker with input subscriptions, output queues and local state.

A worker can publish results to multiple independent consumer subscriptions.

Workers communicate observations, recommendations, control messages, learning results and health information through queues.

Immutable frame references provide efficient distribution of large visual data.

### **DD_05 — Common message envelope**

Messages use a common envelope containing the metadata required for asynchronous processing.

| Field                 | Purpose                                         |
| --------------------- | ----------------------------------------------- |
| `message_id`          | Unique message identity                         |
| `producer_id`         | Producing worker identity                       |
| `producer_generation` | Worker instance or restart generation           |
| `episode_id`          | Gameplay episode identity                       |
| `frame_id`            | Associated source observation, where applicable |
| `captured_at_ms`      | Source observation timestamp                    |
| `created_at_ms`       | Message creation timestamp                      |
| `expires_at_ms`       | Message expiry timestamp, where applicable      |
| `payload`             | Message-specific content                        |

All runtime timestamps use a common monotonic clock.

Message-specific payloads contain the information required by their respective consumers.

### **DD_06 — Source-based recommendation expiry**

Recommendation validity incorporates the age of the source observation.

Inference and processing time consume part of the recommendation's validity period.

Each recommendation carries sufficient temporal and contextual information for the arbiter to determine its current applicability.

DD_21 defines the detailed validity policy.

### **DD_13 — Resident worker threads**

Implement workers as independent resident threads within the agent runtime.

Each worker maintains its own:

- Input subscriptions.
- Output publications.
- Processing frequency.
- Local state and history.
- Lifecycle and health status.

Immutable messages and frame references are transferred through thread-safe queues.

Process isolation remains available for capabilities requiring stronger isolation or recovery guarantees.

### **DD_14 — Free-threaded Python runtime**

Use a free-threaded CPython runtime with the Global Interpreter Lock disabled.

The runtime verifies free-threaded operation and GIL status during initialization.

Dependency compatibility, including native visual processing and inference libraries, requires validation on development and competition environments.

### **DD_16 — Thread-safe bounded queues**

Use Python's standard `queue.Queue` as the initial communication mechanism.

Queue operations support:

- Bounded capacity.
- Independent consumer subscriptions.
- Non-blocking publication and consumption.
- Message-specific retention policies.
- Explicit overflow detection.
- Queue latency and occupancy measurement.

### **DD_17 — Message-specific retention policies**

| Message category         | Initial capacity per subscription | Retention policy        |
| ------------------------ | --------------------------------- | ----------------------- |
| Captured frames          | 2                                 | Replace oldest          |
| Visual results           | 5                                 | Replace oldest          |
| CPU recommendations      | 1                                 | Latest recommendation   |
| Program recommendations  | 1 per program                     | Latest recommendation   |
| Tactical recommendations | 1                                 | Latest recommendation   |
| Strategic context        | 1                                 | Latest context snapshot |
| Selected actions         | 1                                 | Latest unexpired action |
| Execution feedback       | 100                               | Chronological FIFO      |

Queue capacities are configurable.

Execution feedback overflow is explicitly detected because missing feedback affects action-effect attribution.

Strategic context is published as a complete current snapshot so consumers can recover the latest applicable context.

### **DD_18 — Timestamp-based asynchronous fusion**

Consumers combine the latest applicable information from their subscribed queues.

Each consumer defines acceptable message age and temporal skew according to its responsibilities.

Exact frame alignment is used when an algorithm requires results from the same observation.

The arbiter operates at its independent 200 ms decision frequency, evaluating available information at each execution boundary.

## **8. Decision arbitration**

### **DD_07 — Periodic arbitration**

The arbiter operates at 5 Hz.

At every 200 ms execution boundary, it:

1. Polls its subscribed queues.
2. Updates its local gameplay context.
3. Evaluates recommendation freshness and applicability.
4. Evaluates relationships between recommendations.
5. Selects an executable action.
6. Publishes the selected action.
7. Records the decision and supporting evidence.

### **DD_08 — Execution feedback**

The action executor publishes events describing actual dispatched actions.

Execution feedback includes action identity, source recommendation, dispatch timestamp, execution status and relevant input state.

These events support performance assessment, learning and subsequent arbitration.

### **DD_19 — Independent context-aware decision arbiter**

The arbiter maintains its own global view of the current gameplay situation across its subscribed queues.

Decision producers provide recommendations based on their individual capabilities. The arbiter independently determines their relative relevance and effectiveness.

#### **Arbiter inputs**

| Source             | Information                                                         |
| ------------------ | ------------------------------------------------------------------- |
| Visual primitives  | Movement, objects, boundaries, scene changes                        |
| CPU engine         | Immediate action recommendation                                     |
| Execution programs | Next action, program state and expected outcome                     |
| Fast VLM           | Tactical recommendation and intended outcome                        |
| Strategic VLM      | Objectives, mechanics, conditional recommendations and trajectories |
| Action executor    | Actual executed actions and current input state                     |
| Learning worker    | Action effectiveness, progress and discovered mechanics             |

#### **Initial arbitration logic**

| Situation                                                | Arbitration behavior                                   |
| -------------------------------------------------------- | ------------------------------------------------------ |
| Multiple recommendations agree                           | Reinforce the common recommendation.                   |
| Active program produces expected outcomes                | Continue the applicable behavior.                      |
| Visual evidence indicates changed circumstances          | Reassess available recommendations.                    |
| Recent actions repeatedly produce ineffective outcomes   | Select an applicable alternative.                      |
| Tactical recommendation advances the strategic objective | Consider adopting the tactical recommendation.         |
| Strategic context introduces a new objective             | Reassess current tactical and program recommendations. |
| Only CPU recommendation is available                     | Execute the applicable CPU recommendation.             |

The initial arbiter uses computationally inexpensive, context-aware rules.

Future arbitration improvements may incorporate measured recommendation effectiveness and learned selection models.

### **DD_21 — Context-dependent decision validity**

Recommendation validity depends on both temporal freshness and current gameplay applicability.

| Recommendation type | Initial maximum validity | Applicability                           |
| ------------------- | ------------------------ | --------------------------------------- |
| Immediate reflex    | 200 ms                   | Current visual conditions               |
| Tactical movement   | 2 seconds                | Relevant target and gameplay state      |
| Execution program   | 5 seconds                | Program conditions remain satisfied     |
| Strategic guidance  | 60 seconds               | Relevant objective and gameplay context |
| Discovered mechanic | Episode duration         | Supporting evidence remains consistent  |

The arbiter independently evaluates applicability at each decision boundary.

Strategic knowledge, program state and executable recommendations have independent lifetimes.

Changes in gameplay conditions trigger reassessment.

The numerical validity periods are configurable initial defaults.

## **9. CPU decision intelligence**

### **DD_22 — Adaptive CPU decision engine**

The CPU decision engine continuously generates an executable recommendation using visual results, strategic context and accumulated action-effect knowledge.

It operates at up to 20 Hz and updates its recommendation whenever relevant information becomes available.

#### **CPU algorithms**

| Algorithm                   | Responsibility                                                       |
| --------------------------- | -------------------------------------------------------------------- |
| Contextual bandit using UCB | Learn effective actions in different gameplay contexts.              |
| Target following            | Move towards a recognized target.                                    |
| Object avoidance            | Increase distance from recognized threats.                           |
| Interception                | Predict movement and intercept moving objects.                       |
| Action persistence          | Continue actions producing useful outcomes.                          |
| Stagnation recovery         | Explore alternatives when gameplay progress stops.                   |
| Conditional behavior        | Apply strategic recommendations when their conditions are satisfied. |

The CPU engine maintains contextual action-effect statistics and learns from execution feedback.

Its effectiveness assessment incorporates controllability, expected outcomes and objective progress.

The CPU engine provides the continuously available baseline decision capability.

## **10. Execution programs**

### **DD_23 — Reusable execution program library**

Maintain a library of validated, parameterized gameplay programs.

Programs implement reusable behaviors that can operate across different games through game-specific configuration.

#### **Initial program categories**

| Program                   | Example parameters                                     |
| ------------------------- | ------------------------------------------------------ |
| Follow target             | Target identifier, movement controls, desired distance |
| Avoid object              | Threat identifier, minimum distance, movement controls |
| Intercept target          | Target position, velocity and movement capabilities    |
| Navigate towards location | Destination and obstacle information                   |
| Repeat action             | Action, interval and termination condition             |
| Maintain position         | Target region and permitted deviation                  |

#### **Program lifecycle**

\#chatgpt-mermaid-\_r_933\_{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:14px;fill:rgb(255, 255, 255);}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}#chatgpt-mermaid-\_r_933\_ .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-\_r_933\_ .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-\_r_933\_ .error-icon{fill:rgba(255, 255, 255, 0.03137254901960784);}#chatgpt-mermaid-\_r_933\_ .error-text{fill:rgb(255, 255, 255);stroke:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_933\_ .edge-thickness-normal{stroke-width:1px;}#chatgpt-mermaid-\_r_933\_ .edge-thickness-thick{stroke-width:3.5px;}#chatgpt-mermaid-\_r_933\_ .edge-pattern-solid{stroke-dasharray:0;}#chatgpt-mermaid-\_r_933\_ .edge-thickness-invisible{stroke-width:0;fill:none;}#chatgpt-mermaid-\_r_933\_ .edge-pattern-dashed{stroke-dasharray:3;}#chatgpt-mermaid-\_r_933\_ .edge-pattern-dotted{stroke-dasharray:2;}#chatgpt-mermaid-\_r_933\_ .marker{fill:rgba(255, 255, 255, 0.4980392156862745);stroke:rgba(255, 255, 255, 0.4980392156862745);}#chatgpt-mermaid-\_r_933\_ .marker.cross{stroke:rgba(255, 255, 255, 0.4980392156862745);}#chatgpt-mermaid-\_r_933\_ svg{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:14px;}#chatgpt-mermaid-\_r_933\_ p{margin:0;}#chatgpt-mermaid-\_r_933\_ .label{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_933\_ .cluster-label text{fill:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_933\_ .cluster-label span{color:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_933\_ .cluster-label span p{background-color:transparent;}#chatgpt-mermaid-\_r_933\_ .label text,#chatgpt-mermaid-\_r_933\_ span{fill:rgb(255, 255, 255);color:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_933\_ .node rect,#chatgpt-mermaid-\_r_933\_ .node circle,#chatgpt-mermaid-\_r_933\_ .node ellipse,#chatgpt-mermaid-\_r_933\_ .node polygon,#chatgpt-mermaid-\_r_933\_ .node path{fill:rgb(26, 40, 61);stroke:rgb(31, 78, 148);stroke-width:1px;}#chatgpt-mermaid-\_r_933\_ .rough-node .label text,#chatgpt-mermaid-\_r_933\_ .node .label text,#chatgpt-mermaid-\_r_933\_ .image-shape .label,#chatgpt-mermaid-\_r_933\_ .icon-shape .label{text-anchor:middle;}#chatgpt-mermaid-\_r_933\_ .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}#chatgpt-mermaid-\_r_933\_ .rough-node .label,#chatgpt-mermaid-\_r_933\_ .node .label,#chatgpt-mermaid-\_r_933\_ .image-shape .label,#chatgpt-mermaid-\_r_933\_ .icon-shape .label{text-align:center;}#chatgpt-mermaid-\_r_933\_ .node.clickable{cursor:pointer;}#chatgpt-mermaid-\_r_933\_ .root .anchor path{fill:rgba(255, 255, 255, 0.4980392156862745)!important;stroke-width:0;stroke:rgba(255, 255, 255, 0.4980392156862745);}#chatgpt-mermaid-\_r_933\_ .arrowheadPath{fill:rgba(255, 255, 255, 0.4980392156862745);}#chatgpt-mermaid-\_r_933\_ .edgePath .path{stroke:rgba(255, 255, 255, 0.4980392156862745);stroke-width:1px;}#chatgpt-mermaid-\_r_933\_ .flowchart-link{stroke:rgba(255, 255, 255, 0.4980392156862745);fill:none;}#chatgpt-mermaid-\_r_933\_ .edgeLabel{background-color:rgba(24, 24, 24, 1);text-align:center;}#chatgpt-mermaid-\_r_933\_ .edgeLabel p{background-color:rgba(24, 24, 24, 1);}#chatgpt-mermaid-\_r_933\_ .edgeLabel rect{opacity:0.5;background-color:rgba(24, 24, 24, 1);fill:rgba(24, 24, 24, 1);}#chatgpt-mermaid-\_r_933\_ .labelBkg{background-color:rgba(24, 24, 24, 0.5);}#chatgpt-mermaid-\_r_933\_ .cluster rect{fill:rgba(255, 255, 255, 0.03137254901960784);stroke:rgba(255, 255, 255, 0.082);stroke-width:1px;}#chatgpt-mermaid-\_r_933\_ .cluster text{fill:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_933\_ .cluster span{color:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_933\_ div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:12px;background:rgba(255, 255, 255, 0.03137254901960784);border:1px solid rgba(255, 255, 255, 0.082);border-radius:2px;pointer-events:none;z-index:100;}#chatgpt-mermaid-\_r_933\_ .flowchartTitleText{text-anchor:middle;font-size:18px;fill:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_933\_ rect.text{fill:none;stroke-width:0;}#chatgpt-mermaid-\_r_933\_ .icon-shape,#chatgpt-mermaid-\_r_933\_ .image-shape{background-color:rgba(24, 24, 24, 1);text-align:center;}#chatgpt-mermaid-\_r_933\_ .icon-shape p,#chatgpt-mermaid-\_r_933\_ .image-shape p{background-color:rgba(24, 24, 24, 1);padding:2px;}#chatgpt-mermaid-\_r_933\_ .icon-shape .label rect,#chatgpt-mermaid-\_r_933\_ .image-shape .label rect{opacity:0.5;background-color:rgba(24, 24, 24, 1);fill:rgba(24, 24, 24, 1);}#chatgpt-mermaid-\_r_933\_ .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}#chatgpt-mermaid-\_r_933\_ .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}#chatgpt-mermaid-\_r_933\_ .node .neo-node{stroke:rgb(31, 78, 148);}#chatgpt-mermaid-\_r_933\_ [data-look="neo"].node rect,#chatgpt-mermaid-\_r_933\_ [data-look="neo"].cluster rect,#chatgpt-mermaid-\_r_933\_ [data-look="neo"].node polygon{stroke:url(#chatgpt-mermaid-\_r_933\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_933\_ [data-look="neo"].swimlane.cluster rect{filter:none;}#chatgpt-mermaid-\_r_933\_ [data-look="neo"].node path{stroke:url(#chatgpt-mermaid-\_r_933\_-gradient);stroke-width:1px;}#chatgpt-mermaid-\_r_933\_ [data-look="neo"].node .outer-path{filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_933\_ [data-look="neo"].node .neo-line path{stroke:rgb(31, 78, 148);filter:none;}#chatgpt-mermaid-\_r_933\_ [data-look="neo"].node circle{stroke:url(#chatgpt-mermaid-\_r_933\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_933\_ [data-look="neo"].node circle .state-start{fill:#000000;}#chatgpt-mermaid-\_r_933\_ [data-look="neo"].icon-shape .icon{fill:url(#chatgpt-mermaid-\_r_933\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_933\_ [data-look="neo"].icon-shape .icon-neo path{stroke:url(#chatgpt-mermaid-\_r_933\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_933\_ .node text{font-size:14px;font-weight:600;letter-spacing:normal;fill:rgb(232, 232, 232);}#chatgpt-mermaid-\_r_933\_ .edgeLabels text{font-size:13px;font-weight:600;letter-spacing:-0.08px;fill:rgb(232, 232, 232);}#chatgpt-mermaid-\_r_933\_ .node tspan[font-weight="normal"],#chatgpt-mermaid-\_r_933\_ .edgeLabels tspan[font-weight="normal"]{font-weight:600;}#chatgpt-mermaid-\_r_933\_ .edgeLabel .label rect{opacity:1;rx:13px;ry:13px;fill:rgb(19, 19, 19);stroke:rgb(47, 47, 47);stroke-width:1px;}#chatgpt-mermaid-\_r_933\_ .node rect,#chatgpt-mermaid-\_r_933\_ .node circle,#chatgpt-mermaid-\_r_933\_ .node ellipse,#chatgpt-mermaid-\_r_933\_ .node polygon,#chatgpt-mermaid-\_r_933\_ .node path{fill:rgb(24, 24, 24);stroke:rgba(255, 255, 255, 0.1);stroke-width:1px;}#chatgpt-mermaid-\_r_933\_ .node rect{rx:16px;ry:16px;}#chatgpt-mermaid-\_r_933\_ .mermaid-decision .label-container{fill:rgb(19, 19, 19);stroke:rgb(47, 47, 47);stroke-dasharray:2,2;}#chatgpt-mermaid-\_r_933\_ .edgePaths .flowchart-link{stroke:rgba(255, 255, 255, 0.498);stroke-width:1px;stroke-linecap:round;stroke-linejoin:round;}#chatgpt-mermaid-\_r_933\_ .marker{fill:rgba(255, 255, 255, 0.498);stroke:rgba(255, 255, 255, 0.498);}#chatgpt-mermaid-\_r_933\_ :root{--mermaid-font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;}Select or generateValidateRegisterConfigureActivatePublish recommendationsAssess effectivenessTerminate or suspendReuse

The strategic VLM selects, configures or generates programs.

Newly generated programs are validated before registration.

Active programs operate as resident workers that consume relevant observations, strategic context and learning results.

Each program publishes its next action recommendation, execution state and expected outcome.

The arbiter independently evaluates program recommendations alongside other available recommendations.

Program activation, interruption and termination are communicated through queues.

Measured program effectiveness supports future selection and cross-game reuse.

## **11. Fast tactical VLM**

### **DD_24 — Model-independent tactical inference worker**

The tactical VLM provides relatively fast visual reasoning and action recommendations.

| Property                 | Initial configuration                           |
| ------------------------ | ----------------------------------------------- |
| Model                    | Qwen3.5-0.8B                                    |
| Target inference latency | 1–2 seconds                                     |
| Inference concurrency    | One active request per worker                   |
| Execution frequency      | Continuous, at sustainable inference throughput |
| Future development       | Gameplay-specific fine-tuning                   |

The tactical worker uses model-independent input/output contracts and interchangeable inference backends.

#### **Tactical inputs**

- Latest applicable RGB observation.
- Relevant visual primitive results.
- Current strategic objective and guidance.
- Recent executed actions and observed outcomes.
- Available gameplay controls.

#### **Tactical outputs**

- Recommended action.
- Intended outcome.
- Applicability conditions.
- Source observation identity and timestamp.
- Recommendation expiry.

The worker publishes recommendations immediately upon inference completion.

The arbiter evaluates each recommendation against current gameplay conditions.

Model-specific prompt formatting, inference configuration and response decoding are encapsulated within the inference backend.

## **12. Strategic VLM**

### **DD_20 — Structured strategic context publication**

The strategic VLM provides machine-evaluable gameplay context to the arbiter and other decision workers.

#### **Strategic context**

| Element                     | Purpose                                                           |
| --------------------------- | ----------------------------------------------------------------- |
| Current objective           | Defines the current gameplay goal.                                |
| Gameplay state              | Identifies the current situation.                                 |
| Relevant entities           | Describes objects, enemies, resources and visual characteristics. |
| Known mechanics             | Describes relationships between actions and outcomes.             |
| Preferred behaviors         | Identifies behaviors appropriate to the objective.                |
| Conditional recommendations | Associates observable conditions with recommended behaviors.      |
| Expected outcomes           | Defines observable evidence of successful execution.              |
| Reassessment conditions     | Defines when the current strategy requires revision.              |
| Validity                    | Defines temporal and contextual applicability.                    |

Strategic recommendations reference observable visual primitives, recognized entities and available execution programs.

The arbiter evaluates these conditions using current information from its subscribed queues.

For example:

| Observable condition         | Recommended behavior         | Expected outcome              |
| ---------------------------- | ---------------------------- | ----------------------------- |
| Threat approaching from left | Move right                   | Increase distance from threat |
| Target aligned with player   | Attack                       | Target disappears             |
| Health decreasing            | Evasive movement             | Health stabilizes             |
| Gameplay progress stops      | Explore alternative behavior | Progress resumes              |

The strategic VLM provides game-specific knowledge. The arbiter applies generalist decision logic to that knowledge.

### **DD_25 — Conditional strategic decision trajectories**

The strategic VLM generates structured sequences of intermediate objectives and conditional behaviors.

Each trajectory step contains:

- Intermediate objective.
- Activation conditions.
- Recommended behavior or execution program.
- Expected observable outcome.
- Completion conditions.
- Conditional transitions.
- Reassessment conditions.

Example trajectory:

| Step | Objective        | Behavior                | Completion condition  |
| ---- | ---------------- | ----------------------- | --------------------- |
| 1    | Approach target  | Follow target           | Target within range   |
| 2    | Engage target    | Attack                  | Target disappears     |
| 3    | Collect reward   | Navigate towards reward | Reward collected      |
| 4    | Find next target | Explore                 | New target identified |

The arbiter independently evaluates trajectory progression using current gameplay evidence.

The strategic VLM revises trajectories based on observed outcomes and newly discovered mechanics.

The strategic worker supports model-independent inference interfaces.

The initial strategic model remains to be selected.

## **13. Performance assessment and learning**

### **DD_27 — Independent action-effect assessment and learning worker**

An independent learning worker consumes executed actions, visual observations, visual primitive results and strategic context.

It associates observed gameplay changes with actual executed actions using timestamps, action identifiers and configurable observation windows.

#### **Assessment dimensions**

| Dimension             | Assessment                                                                 |
| --------------------- | -------------------------------------------------------------------------- |
| Controllability       | Whether an action produced the intended movement or interaction            |
| Effectiveness         | Whether the expected outcome occurred                                      |
| Objective progress    | Whether the outcome advanced the current objective                         |
| Negative consequences | Whether health, resources or position deteriorated                         |
| Repeatability         | Whether similar actions produce consistent outcomes in comparable contexts |

The learning worker maintains contextual action-effect statistics and accumulates evidence about gameplay mechanics.

It publishes assessments to the CPU engine, arbiter, execution programs and VLMs.

Learning results include attribution uncertainty when multiple actions or autonomous gameplay events could explain an observed outcome.

Repeated observations under comparable conditions strengthen the evidence supporting discovered mechanics.

The initial learning approach uses temporal action-effect attribution. Predictive world models represent a potential future extension.

## **14. Resource allocation**

### **DD_26 — Configurable resource allocation and latency protection**

Workers receive configurable resource budgets and target frequencies according to their responsibilities.

| Worker              | Primary resource      | Scheduling target       |
| ------------------- | --------------------- | ----------------------- |
| Frame capture       | CPU                   | 20 Hz                   |
| Frame preprocessing | CPU                   | 20 Hz                   |
| Visual primitives   | CPU                   | Independent frequencies |
| CPU decision engine | CPU                   | Up to 20 Hz             |
| Execution programs  | CPU                   | Independent frequencies |
| Arbiter             | CPU                   | 5 Hz                    |
| Action executor     | CPU                   | 5 Hz                    |
| Fast tactical VLM   | GPU                   | Continuous inference    |
| Strategic VLM       | GPU or remote backend | Asynchronous inference  |
| Learning worker     | CPU                   | Independent frequency   |

Frame capture, arbitration and action execution receive priority appropriate to their real-time requirements.

Both VLMs remain resident in memory where hardware capacity permits.

When models share a GPU, inference scheduling protects tactical inference latency.

Resource allocation is configurable for local development and competition environments.

The initial approach uses dedicated resource budgets. Dynamic resource allocation can be introduced based on measured performance.

## **15. Runtime reliability**

### **DD_28 — Independent worker supervision and graceful degradation**

A dedicated runtime supervisor monitors worker health through status queues.

Workers publish heartbeat, health and failure events.

The supervisor detects failures and excessive processing delays and initiates independent worker recovery where possible.

| Failure                   | Recovery behavior                                                                                  |
| ------------------------- | -------------------------------------------------------------------------------------------------- |
| Visual primitive failure  | Restart affected worker; continue using available visual results.                                  |
| CPU decision failure      | Use remaining applicable recommendations or predefined fallback while restarting.                  |
| Execution program failure | Invalidate affected recommendations and restart or terminate the program.                          |
| Tactical VLM timeout      | Continue gameplay using CPU and program recommendations.                                           |
| Strategic VLM timeout     | Retain applicable strategic context and retry inference.                                           |
| Frame capture failure     | Activate alternative capture mechanism.                                                            |
| Arbiter failure           | Action executor watchdog applies predefined fallback behavior and supervisor restarts the arbiter. |

Restarted workers receive a new generation identifier.

Consumers evaluate message freshness and producer availability.

The action executor maintains an independent watchdog to manage held inputs and execution continuity.

Worker recovery uses cooperative cancellation, bounded backend timeouts and process isolation where required.

## **16. Runtime memory**

### **DD_29 — Bounded worker-local runtime memory**

Each worker maintains its own configurable in-memory history.

| Worker              | Initial retention                                                           |
| ------------------- | --------------------------------------------------------------------------- |
| Frame capture       | Latest 2 frames                                                             |
| Visual primitives   | 1–5 seconds                                                                 |
| CPU decision engine | 10 seconds of observations and actions                                      |
| Execution programs  | Relevant history since activation                                           |
| Arbiter             | 10 seconds of recommendations and execution feedback                        |
| Tactical VLM        | Latest observation and 5 executed actions                                   |
| Strategic VLM       | 60 seconds of summarized gameplay history and accumulated episode knowledge |
| Learning worker     | Episode-wide statistics and recent detailed evidence                        |

Runtime observations, visual results, recommendations, execution feedback and performance measurements remain in RAM.

Immutable frame references support efficient memory reuse.

Recent observations retain detailed information. Older information is progressively summarized into gameplay knowledge and statistics.

Episode-wide knowledge is distributed through output queues.

## **17. Performance requirements**

### **DD_30 — Independent performance budgets and continuous latency measurement**

Each worker operates within its own configurable performance budget.

#### **Initial performance targets**

| Component                           | Target       |
| ----------------------------------- | ------------ |
| Frame capture                       | 20 FPS       |
| Frame preprocessing                 | ≤ 5 ms       |
| Individual visual primitive         | ≤ 10 ms      |
| CPU decision generation             | ≤ 10 ms      |
| Execution program step              | ≤ 10 ms      |
| Queue publication and consumption   | ≤ 1 ms       |
| Arbitration                         | ≤ 5 ms       |
| Action dispatch                     | ≤ 10 ms      |
| CPU frame-to-recommendation latency | Below 50 ms  |
| Action execution interval           | 200 ms       |
| Tactical VLM inference              | 1–2 seconds  |
| Strategic VLM inference             | 5–30 seconds |

Workers operate asynchronously, allowing processing times to overlap.

A CPU recommendation becomes eligible for execution at the next applicable action boundary.

#### **Performance measurements**

| Category            | Metrics                                                                       |
| ------------------- | ----------------------------------------------------------------------------- |
| Frame capture       | Effective FPS, capture latency, dropped frames                                |
| Worker processing   | Mean, p95 and p99 processing latency                                          |
| Worker scheduling   | Effective frequency and missed processing intervals                           |
| Queues              | Occupancy, message age, publication latency, consumption latency and overflow |
| Decision generation | Frame-to-recommendation latency                                               |
| Execution           | Frame-to-action latency and missed 200 ms execution boundaries                |
| Arbitration         | Recommendation selection, expiry and rejection rates per source               |
| Inference           | Mean, p95 and p99 latency, token consumption and throughput                   |
| Resources           | CPU utilization, RAM consumption, GPU utilization and VRAM consumption        |

Performance measurements are collected throughout gameplay and retained in RAM.

All numerical performance targets represent initial engineering budgets requiring empirical validation.

## **18. Functional capability mapping**

The architecture supports the existing GCA functional framework F1–F9.

| ID | Functional capability   | Primary architectural components                                                 |
| -- | ----------------------- | -------------------------------------------------------------------------------- |
| F1 | Objective understanding | Strategic VLM, strategic context                                                 |
| F2 | Visual perception       | Frame capture, preprocessing, visual primitive workers                           |
| F3 | World modelling         | Visual tracking, strategic context, worker-local memory                          |
| F4 | Mechanics discovery     | Strategic VLM, CPU exploration, learning worker                                  |
| F5 | Strategic planning      | Strategic VLM, conditional decision trajectories                                 |
| F6 | Controller development  | Strategic VLM, execution program library                                         |
| F7 | Real-time execution     | CPU engine, execution programs, tactical VLM, arbiter, action executor           |
| F8 | Performance assessment  | Action-effect assessment worker, arbiter                                         |
| F9 | Learning and adaptation | Learning worker, contextual bandits, strategic refinement, program effectiveness |

Cross-cutting capabilities include queue-based orchestration, memory, reusable program knowledge, runtime supervision and performance monitoring.

## **19. Existing implementation foundations**

The architecture builds on capabilities already developed within GCA.

| Existing component                   | Architectural relevance                     | Required evolution                                                      |
| ------------------------------------ | ------------------------------------------- | ----------------------------------------------------------------------- |
| `env/browser_manager.py`             | Browser observation capture                 | Continuous frame streaming and RAM-based frame distribution             |
| `env/action_executor.py`             | Gameplay action execution                   | Queue consumption, execution feedback and watchdog                      |
| `harnesses/cpu/visual.py`            | Visual feature extraction                   | Independent visual primitive workers and standard visual representation |
| `harnesses/cpu/adaptive_explorer.py` | Adaptive CPU action selection               | Objective-aware learning and continuous recommendation publication      |
| `harnesses/runtime.py`               | Controller, strategy and feedback contracts | Common message envelopes and queue-based worker interfaces              |
| `harnesses/objectives.py`            | Structured objective representation         | Computationally evaluable objective and progress conditions             |
| `harnesses/macros.py`                | Typed execution programs                    | Parameterized reusable program library                                  |
| `harnesses/strategy.py`              | Strategic reasoning orchestration           | Independent strategic inference worker                                  |
| `harnesses/lifecycle.py`             | Gameplay lifecycle recognition              | Integration with visual results, strategic context and arbitration      |
| `harnesses/hybrid.py`                | Hybrid CPU/VLM orchestration                | Independent decision workers and context-aware arbitration              |

Existing capabilities provide implementation foundations. Their integration into the new architecture requires explicit interface and runtime changes.

## **20. Design decision register**

| ID    | Agreed decision                                                    |
| ----- | ------------------------------------------------------------------ |
| DD_01 | Four asynchronous decision layers                                  |
| DD_02 | Standard visual representation                                     |
| DD_03 | Reusable visual primitives                                         |
| DD_04 | Queue-based worker architecture                                    |
| DD_05 | Common message envelope                                            |
| DD_06 | Source-based recommendation expiry                                 |
| DD_07 | Periodic arbitration                                               |
| DD_08 | Execution feedback                                                 |
| DD_09 | Continuous frame capture                                           |
| DD_10 | Dual visual representation                                         |
| DD_11 | Aspect ratio preservation                                          |
| DD_12 | Independent color analysis                                         |
| DD_13 | Resident worker threads                                            |
| DD_14 | Free-threaded Python runtime                                       |
| DD_15 | Independent visual processing workers                              |
| DD_16 | Thread-safe bounded queues                                         |
| DD_17 | Message-specific retention policies                                |
| DD_18 | Timestamp-based asynchronous fusion                                |
| DD_19 | Independent context-aware decision arbiter                         |
| DD_20 | Structured strategic context publication                           |
| DD_21 | Context-dependent decision validity                                |
| DD_22 | Adaptive CPU decision engine                                       |
| DD_23 | Reusable execution program library                                 |
| DD_24 | Model-independent tactical inference worker                        |
| DD_25 | Conditional strategic decision trajectories                        |
| DD_26 | Configurable resource allocation and latency protection            |
| DD_27 | Independent action-effect assessment and learning worker           |
| DD_28 | Independent worker supervision and graceful degradation            |
| DD_29 | Bounded worker-local runtime memory                                |
| DD_30 | Independent performance budgets and continuous latency measurement |

## **21. Resolved architectural questions**

| ID    | Question                     | Resolution   |
| ----- | ---------------------------- | ------------ |
| OQ_01 | Frame capture mechanism      | DD_09        |
| OQ_02 | Visual representation        | DD_10        |
| OQ_03 | Aspect ratio and coordinates | DD_11        |
| OQ_04 | Color information processing | DD_12        |
| OQ_05 | Worker concurrency model     | DD_13, DD_14 |
| OQ_06 | Visual processing frequency  | DD_15        |
| OQ_07 | Queue implementation         | DD_16        |
| OQ_08 | Queue retention              | DD_17        |
| OQ_09 | Temporal consistency         | DD_18        |
| OQ_10 | Decision arbitration         | DD_19, DD_20 |
| OQ_11 | Decision validity            | DD_21        |
| OQ_12 | CPU intelligence             | DD_22        |
| OQ_13 | Execution programs           | DD_23        |
| OQ_14 | Tactical VLM                 | DD_24        |
| OQ_15 | Strategic VLM                | DD_25        |
| OQ_16 | Resource contention          | DD_26        |
| OQ_17 | Learning and attribution     | DD_27        |
| OQ_18 | Runtime reliability          | DD_28        |
| OQ_19 | Runtime memory               | DD_29        |
| OQ_20 | End-to-end performance       | DD_30        |

## **22. Expected architectural benefits**

| Benefit                          | Architectural mechanism                                          |
| -------------------------------- | ---------------------------------------------------------------- |
| Continuous gameplay              | Independent CPU decision capability and periodic arbitration     |
| Reduced decision latency         | Parallel visual processing and asynchronous reasoning            |
| Improved tactical responsiveness | Small dedicated tactical VLM                                     |
| Sustained goal-oriented gameplay | Strategic context and conditional trajectories                   |
| Improved action selection        | Context-aware arbitration across decision sources                |
| Cross-game generalization        | Reusable visual algorithms, mechanics and execution programs     |
| Continuous adaptation            | Objective-aware action-effect learning                           |
| Efficient resource utilization   | Independent worker frequencies and configurable resource budgets |
| Runtime resilience               | Independent supervision and graceful degradation                 |
| Model portability                | Model-independent inference interfaces                           |
| Incremental development          | Modular workers and stable message contracts                     |
| Performance transparency         | Continuous worker and end-to-end latency measurements            |

## **23. Remaining implementation and validation activities**

The conceptual architecture is agreed. Detailed implementation and empirical validation are required in the following areas.

| Area                 | Required validation or detailed design                                             |
| -------------------- | ---------------------------------------------------------------------------------- |
| Frame capture        | Sustained 20 FPS using CDP screencast in headless mode                             |
| Python runtime       | Free-threaded Python and dependency compatibility                                  |
| Visual processing    | Actual latency and concurrent CPU utilization                                      |
| Tactical inference   | Qwen3.5-0.8B gameplay effectiveness and 1–2 second inference target                |
| Strategic inference  | Initial strategic model selection                                                  |
| Concurrent inference | Tactical latency protection during strategic inference                             |
| Strategic context    | Machine-evaluable condition and entity vocabulary                                  |
| Arbitration          | Concrete rules, conflict resolution, tie-breaking and action consumption semantics |
| Program library      | Generated program validation and cross-game applicability                          |
| Learning             | Objective-aware reward calculation and action-effect attribution                   |
| Reliability          | Worker cancellation, restart and watchdog behavior                                 |
| Runtime memory       | Actual queue capacities and history retention requirements                         |
| Performance          | End-to-end latency and sustained 5 Hz execution                                    |

## **24. Document status**

All 30 architectural design decisions have been consolidated into this document.

The architecture establishes the target design for subsequent incremental implementation and experimentation.

Numerical latency budgets, queue capacities, validity periods and memory retention periods are initial configurable defaults.

**Consolidation notes:** The message envelope incorporates episode identity and worker generation identity to support the agreed reliability and validity requirements. The strategic context queue uses complete snapshots to support its agreed latest-message retention policy. These are detailed design choices made during consolidation.

The architecture remains conceptual. The existing implementation mapping is based on previously reviewed GCA code; a complete repository revalidation and implementation have yet to be performed.

**Suggested repository location:** `docs/design/GCA-realtime-event-driven-architecture-v1.0.md`
