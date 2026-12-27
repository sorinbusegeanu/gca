# GCA architecture

GCA Starter plays unfamiliar browser games from screenshots and public instructions. Its objective is to improve gameplay score. The official GGA runtime owns browser execution, observations, input and the game clock. Local evaluator scores are used for independent benchmark assessment.

## 1. Script-based adaptive gameplay

GCA Starter uses the CPU-owned gameplay runtime in `agents/_gcastarter/agent.py` and `agents/_gcastarter/gameplay.py`, configured through `agents/_gcastarter/config.py`. With prompt V7, the strategic LLM chooses what target to pursue and explains why; the CPU localizes the player and target from current visual observations and chooses each movement. The strategic model is not on the action-dispatch path.

### 1.1 Episode-local scripts and transferable knowledge

- **CPU agent:** Continuously processes screenshots, current visual tracks and objective feedback. With a valid V7 target, it locates the player and matching target, dispatches one short movement, waits for stable displacement, then re-localizes before choosing another step. Movement continues while strategic inference is pending. Existing CPU actions, UCB, learned effectiveness and adaptive exploration remain available when target navigation has no grounded step.
- **Strategic LLM:** Runs asynchronously at the configured `--llm-freq` cadence (10 seconds by default), after the configured initial `--wait-llm-call` delay, and only during confirmed active gameplay. Lifecycle state and context invalidation are processed before responses are harvested or new requests are scheduled. V7 requests contain up to ten screenshots, compact progress feedback, objective indicators, the active target, the current gameplay plan, structured episode memory, and transferable advice from `agents/_gcastarter/memory.md`; V7 does not have a separate execution-history prompt section. Game-time resets clear short-term evidence and restart the initial wait. V7 responses contain a nullable target object (`target_id`, `target_description`, `target_type`, `visual_attributes`, `objective`, `priority`, and `rationale`), gameplay plan, findings, objective indicators, score and indicator values, and gameplay failures. It cannot return scripts or movement recommendations.
- **Episode script library:** Starts empty on each new game episode. Native CPU actions and reusable execution mechanisms remain available for CPU decisions; V7 strategic responses do not register or recommend scripts. The library survives in-game restarts and is discarded when the episode ends. No executable script is loaded from a cross-game file.
- **Lifecycle handling:** Start_Restart is the only lifecycle decision owner. Lifecycle inputs and recommendations are absent from the strategic LLM schema. Dynamic lifecycle actions continue through native execution verification.
- **Shared memory infrastructure:** `agents/_gcastarter/memory.md` is empty. Gameplay prompts continue to read it through the existing shared-memory loader, and the gameplay policy never writes it. `tools/gcastarter.py --train` runs the same gameplay policy one game at a time without automatically accumulating transferable knowledge. The standalone `tools.gcastarter_memory_training` module and `agents/_gcastarter/strategic_memory.py` read/write APIs remain available for future explicitly selected workflows.
- **Standalone configuration:** `GcaStarterV2Config` contains evaluation, strategic model, strategic prompt, script execution and debug settings. `--cpu` sets the strategic model and prompt configuration to `None`, and initializes CPU script execution and lifecycle handling without model setup or inference. Otherwise the selectable strategic backends are Codex app-server and the configured OpenAI-compatible inference endpoint. The same gameplay policy is used in training and competition; `--train` changes only the outer orchestration.
- **Strategic prompt and model selection:** GCA Starter defaults to prompt V1 and GPT-6-Luna through Codex app-server. V1 through V7 remain selectable. `--strategic-prompt v5` selects structured episode memory and a bounded text plan. `--strategic-prompt v7` selects a target-oriented plan: the LLM names and prioritizes a visually described target and states the objective and rationale. The CPU uses current visual observations to navigate and uses score/resource changes as progress feedback.
- **Script registration:** A new script is admitted only after schema validation, unique-ID checking, and validation against the game's public controls, native action interface, and engine-declared lifecycle keys. CPU-generated scripts receive the same lifecycle-key exclusion. An admitted script is available to later CPU selections in the same episode. Recommendations must refer to identifiers already present in that episode's library or admitted from the same response.

### 1.2 Canonical executable script schema

The runtime contract in `agents/_gcastarter/strategic_scripts.py` is the canonical JSON Schema for storage, prompts, structured responses, validation, and execution. A script has a unique `script_id`, ordered `steps`, optional `description`, and optional capability metadata (`capabilities`, `target_types`, and `risk_level`) for existing library entries. Newly proposed strategic scripts include the capability metadata. Each step holds keys and mouse buttons simultaneously for 1–10,000 ms; mouse coordinates are normalized absolute viewport coordinates or `null` to preserve the pointer; wheel is a signed integer displacement. Scripts contain 1–200 steps, with no aggregate batch time cap. GGA cannot combine scrolling with held keys or buttons in one step, so that combination is rejected during per-script validation. Library-wide ID uniqueness is checked at registration.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://gca.local/schemas/gameplay-script-v2.json",
  "title": "GCA V2 Gameplay Script",
  "type": "object",
  "properties": {
    "script_id": {
      "type": "string",
      "minLength": 1,
      "maxLength": 128,
      "pattern": "^[A-Za-z0-9][A-Za-z0-9_.:-]*$"
    },
    "description": { "type": "string", "minLength": 1, "maxLength": 300 },
    "capabilities": { "type": "array", "items": { "enum": ["movement", "collection", "combat", "exploration", "avoidance", "recovery"] }, "uniqueItems": true },
    "target_types": { "type": "array", "items": { "enum": ["resource", "enemy", "exit", "obstacle"] }, "uniqueItems": true },
    "risk_level": { "type": "string", "enum": ["low", "medium", "high"] },
    "steps": {
      "type": "array",
      "minItems": 1,
      "maxItems": 200,
      "items": { "$ref": "#/$defs/input_step" }
    }
  },
  "required": ["script_id", "steps", "capabilities", "target_types", "risk_level"],
  "additionalProperties": false,
  "$defs": {
    "input_step": {
      "type": "object",
      "properties": {
        "keys": {
          "type": "array",
          "items": { "type": "string", "minLength": 1 },
          "uniqueItems": true
        },
        "mouse_buttons": {
          "type": "array",
          "items": { "type": "string", "enum": ["left", "right", "middle"] },
          "uniqueItems": true
        },
        "mouse_position": {
          "oneOf": [
            { "type": "null" },
            {
              "type": "array",
              "prefixItems": [
                { "type": "number", "minimum": 0, "maximum": 1 },
                { "type": "number", "minimum": 0, "maximum": 1 }
              ],
              "items": false,
              "minItems": 2,
              "maxItems": 2
            }
          ]
        },
        "wheel": { "type": "integer" },
        "duration_ms": { "type": "integer", "minimum": 1, "maximum": 10000 }
      },
      "required": ["keys", "mouse_buttons", "mouse_position", "wheel", "duration_ms"],
      "additionalProperties": false
    }
  }
}
```

The schema defines structural validity. Before execution, the agent also checks that every key and button is supported by the current game's public controls, converts normalized pointer coordinates to the current viewport, preserves pointer position for `null`, and dispatches each step for its declared duration. The same validated script object is stored and passed to the executor; adapters must not maintain a second, divergent script format.

### 1.3 Strategic response

The response returns both recommendations and new scripts. Each new script uses the canonical gameplay-script definition above without translation into a separate model-only representation.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://gca.local/schemas/strategic-response-v2.json",
  "title": "GCA V2 Strategic Response",
  "type": "object",
  "properties": {
    "recommended_script_ids": {
      "type": "array",
      "items": { "type": "string", "minLength": 1 },
      "uniqueItems": true
    },
    "new_scripts": {
      "type": "array",
      "items": { "$ref": "gameplay-script-v2.json" }
    },
    "findings": { "type": "string" }
  },
  "required": ["recommended_script_ids", "new_scripts", "findings"],
  "additionalProperties": false
}
```

The response schema's relative `$ref` resolves to the canonical gameplay-script schema above. The schema sent to the model combines these definitions through that reference; it does not maintain a separately editable copy of the executable script definition.

The V7 prompt contains game rules and controls, up to ten screenshots sampled at the configured interval, compact measured progress feedback, the current library, the gameplay plan, and previous strategic findings. It does not add a separate execution-history prompt section. Recommendations must reference library IDs. Each new script is validated independently; invalid scripts are reported and omitted while valid scripts from the same response can still be registered.

The advisory script consolidation review uses confirmed executions, nearby screenshots, score evidence and public game rules to produce `postmortem/script_consolidation.md` for manual review.

### 1.4 Gameplay loop and boundaries

1. CPU selects and executes scripts using adaptive exploration; the first strategic request waits for the configured initial delay.
2. Strategic inference runs asynchronously at the configured cadence while CPU gameplay continues. Overdue requests resume when the previous response is harvested.
3. Newly registered scripts enter the episode library as capabilities. Only scripts in the latest accepted recommendation set enter the strategic candidate pool; a new response replaces pending strategic recommendations. An invocation already in progress may finish.
4. CPU selects among the current strategic candidates and independently generated CPU scripts using current applicability and adaptive exploration. Recommendation membership does not prescribe execution order or transfer action ownership from the CPU.
5. Execution feedback and visual effects inform subsequent CPU selection and strategic reasoning.

`agents/_gcastarter/start_restart.py` implements Start_Restart. It assesses screenshots and public controls, uses asynchronous OCR and visual references to identify recovery actions, and verifies transitions using fresh post-action observations. The gameplay policy dispatches recovery actions through the shared native executor and records correlated lifecycle events. Findings are bounded by `--max-words`.

### 1.5 Strategic planner directing an autonomous CPU agent

The strategic LLM is a planner that directs the autonomous CPU agent. It is not a delayed tactical controller. It reasons about objectives and reusable behaviours using historical observations and measured progress; the CPU interprets the plan against current observations and owns real-time action selection and execution.

#### Five operating principles

1. **LLM = strategic planner.** Understand the game, select objectives and priorities, choose an overall strategy, and define conditions for reassessment.
2. **CPU = autonomous executor.** Continuously interpret current observations, select and execute applicable behaviours, and adapt tactical actions to the current game state. CPU execution continues while strategic inference is pending.
3. **Scripts = reusable capabilities.** Provide behaviours such as navigation, collection, exploration, avoidance, engagement and recovery. The CPU applies them using current observations and controls.
4. **Feedback = measurable progress.** Track score, resource trends, objective completion, actual execution outcomes and gameplay failures. Use this feedback for CPU selection and subsequent strategic planning.
5. **Persistent context = strategic continuity.** Retain the current objective, strategy, prior decisions, findings and execution feedback throughout a game episode. Add recent observations and new feedback to each strategic review; reset context when the episode ends.

#### Responsibility boundary

The strategic planner defines:
- Current objective, priority and high-level strategy.
- Target categories or validated target identities relevant to the objective.
- Preferred reusable behaviours and their parameters.
- Resource priorities and acceptable trade-offs.
- Conditions for continuing, adjusting, abandoning or completing the strategy.
- Expected outcomes and observable success criteria.

The planner does not prescribe immediate keys, mouse coordinates, frame durations or movement sequences. Those depend on the current frame and belong to the CPU executor.

The CPU:
- Uses the latest available observations to ground the player and relevant entities.
- Selects behaviours that are applicable to the current state and advance the active objective.
- Determines immediate movement and interaction actions.
- Continues, adapts or interrupts behaviours as current conditions change.
- Operates autonomously when the strategic plan is absent, stale or awaiting an LLM response.

#### Strategic planning cycle

1. **Observe:** The asynchronous strategic worker receives game instructions and controls, a recent screenshot sample, current indicators, the active plan, and actual execution feedback since the preceding request.
2. **Assess:** Evaluate objective progress, resource consumption, behaviour effectiveness, failures and whether the current strategy remains appropriate.
3. **Plan:** Continue the current strategy, adjust it, select another behaviour or replace the objective.
4. **Validate and publish:** Validate the structured plan and its references to available CPU capabilities. Publish the latest plan with episode identity and source time.
5. **Execute autonomously:** At each CPU decision boundary, evaluate the plan against fresh observations and choose the applicable behaviour and immediate action. The CPU does not wait for another LLM call.
6. **Measure:** Record actual behaviour selection, execution, observed outcome, objective progress and resource changes. Supply this feedback to the next strategic review.

#### Strategic cadence and observation age

Strategic inference is asynchronous. The configured review interval should support 7, 10 and 15 seconds; use 10 seconds as the initial default. This interval controls strategic reassessment, not CPU action frequency.

A request may contain ten screenshots sampled approximately every 0.3–0.5 seconds, representing roughly 3–5 seconds of visual history. The information can be several seconds old when inference completes. This is acceptable for strategic reasoning. Historical coordinates and target positions are evidence for planning, not immediate movement instructions. The CPU refreshes spatial grounding from current perception before position-dependent execution.

#### Strategic plan contract

The V7 response retains the existing `gameplay_plan` string field, bounded to 50 words, and adds optional `required_capabilities` and `preferred_target_types` fields. It represents a durable, replaceable plan rather than an immediate action queue. The plan and capability fields are applied through the existing staged response transaction and remain active when an optional plan is omitted or invalid. A valid replacement is visible to CPU selection and later prompts; episode reset clears it. A new accepted recommendation set advances its generation and grants each recommended script one new execution opportunity; attempts from earlier generations do not consume that opportunity, and an invocation already in progress is unaffected.

Its logical content is:

| Field | Purpose |
|---|---|
| Objective | Desired gameplay outcome, optionally labeled `OBJECTIVE:` |
| Strategy | High-level approach, optionally labeled `STRATEGY:` |
| Progress | Concise status or reassessment condition when useful |

The plan remains active until replaced, completed, invalidated by a lifecycle transition or made inapplicable by current evidence. The planner may revise only the relevant parts while retaining the rest of the accepted plan.

The existing `recommended_script_ids` field defines the strategic script candidates from the latest accepted response; it is not a mandatory ordered execution schedule. A new response replaces pending recommendation IDs. Newly registered scripts that are not recommended remain in the episode library but do not become strategic candidates through registration alone. V7 extracts objective and strategy text from the active `gameplay_plan` and compares it with script IDs, preserved optional descriptions, and structured script capability metadata. Objective relevance and recommendation preference add bounded influence to the existing UCB score; learned effectiveness and adaptive exploration remain active. Non-script exploration actions receive zero script objective relevance. Candidates still pass current applicability and spatial freshness checks before selection and execution, so strategic preference cannot force an unsuitable action. An invocation already in progress may finish after a new response, while later selections follow the latest accepted recommendations.

#### CPU selection and adaptation

At each CPU decision boundary:
- Read the latest applicable plan and current observations.
- Ground relevant entities and refresh their positions and mobility from current-frame evidence.
- Identify behaviours whose preconditions hold.
- Rank eligible behaviours by objective relevance, current conditions, observed effectiveness and resource impact.
- Execute the selected behaviour for a bounded interval.
- Reassess its preconditions and observed effects; continue, adapt or interrupt it as needed.

A behaviour can be interrupted when its preconditions cease to hold, its target is no longer grounded, it repeatedly fails, or current observations show it is no longer useful. Lifecycle and recovery ownership remain with Start_Restart and the existing native execution path.

#### Progress feedback and replanning

The harness maintains episode progress from accepted score and indicator values, objective changes, actual behaviour executions, resource consumption and detected gameplay failures. Feedback is associated with source observations and execution identities. V7 summarizes measured changes and repeated execution without progress in the existing gameplay-feedback section; it does not add an execution-history prompt field.

At each strategic review, assess whether the objective advanced, which behaviours produced measurable progress, whether resources were consumed without progress, whether targets remain relevant and reachable, and whether another behaviour or objective is preferable. Repeated resource consumption without progress triggers strategic reassessment. Preserve attribution uncertainty when multiple actions or autonomous game events could explain an outcome.

#### Persistent episode context

Maintain one strategic text context per game episode. Retain the active plan, prior strategic decisions, consolidated findings, indicator trends and summarized execution feedback. Each new request adds recent screenshots and new feedback. Historical screenshots are not accumulated as persistent session content; only current relevant screenshots are attached to each request.

Compact textual history at complete turn boundaries while preserving the current plan and useful decision history within the existing context budget. Reset context when a new game episode begins. An in-game restart follows the existing lifecycle policy and does not create a new episode unless the runtime reports a new episode.

#### Relationship to the current script runtime

The current `strategic_scripts.py` schema stores timed input steps. These timed input scripts are the runtime's current executable capabilities; they are action sequences, not inherently state-aware behaviours. The target strategic architecture distinguishes:

- **Action scripts:** Existing validated timed input sequences used as low-level CPU execution candidates.
- **Reusable behaviours:** Objective-oriented capabilities that use current observations, preconditions, parameters and termination conditions to select or invoke low-level action scripts.

The CPU remains responsible for selecting low-level actions and adapting them to current observations. Strategic recommendations should increasingly reference reusable behaviours. Existing action scripts remain available during this evolution and can be used by behaviours and the CPU selector.

The design builds on the existing asynchronous strategic worker, CPU selector, script library, episode memory, indicator/reward pipeline and execution feedback. It retains one gameplay action-dispatch path and keeps the LLM outside the real-time control loop.

### 1.6 Evaluation post-mortem

The official evaluation runner writes `postmortem/postmortem.json` and
`postmortem/postmortem.md` after every completed evaluation. Trace-derived request
latency, failures, input-free intervals, repeated-action candidates, script
validation/execution failures and requested-versus-confirmed input discrepancies
are calculated deterministically. GPT-6-Luna medium classifies sampled screenshots
and reviews candidate gameplay problems; every reported problem cites source
screenshots and executed action IDs. Screenshot-derived states and durations are
approximate. A failed visual request leaves the deterministic trace report intact
and does not change the gameplay score or model-call totals.

## 2. Agent harness

**Agent = Model + Harness.** The strategic LLM provides reasoning; the harness provides perception, execution, coordination, memory and feedback. The typed tool interfaces are described in Section 2.2.

### 2.1 Instructions and memory

- Strategic system prompts, public game objectives, rules and controls.
- Short-term screenshot and execution history covering the preceding ten seconds for prompt variants that include action history. V7 uses its simplified prompt contract and sends compact progress feedback in the existing gameplay-feedback section instead of an execution-history section.
- Game-specific strategic findings bounded by the configured word limit, reviewed at each strategic call. Empty responses retain prior findings. Only the explicit `SPATIAL` field is temporary; lifecycle and scene changes clear that field and short-term evidence while retaining durable findings and learned scripts.
- Dynamic game-local script library, seeded from engine controls and expanded through CPU exploration and strategic proposals.
- Cross-game `agents/_gcastarter/memory.md`, containing up to 1,200 complete Markdown words of transferable strategic advice accumulated during training and supplied to strategic prompts. Both loading and consolidation enforce the bound without cutting a lesson in half.
- V3.6.0 keeps independent text-only strategic conversation context for each episode through the existing Strata Chat Completions request path. It starts with game rules, controls and existing strategic memory, then retains accepted findings, decisions, execution feedback and indicator values across calls. Each request attaches only its current relevant screenshots after the stable text. Context history is compacted at complete user/assistant turn boundaries under the existing strategic input budget and is reset when a new episode begins. This ordering is intended to make stable text available before changing images; actual Strata KV-cache reuse has not been verified.
- Spatial memory compaction keeps complete target records, replaces older observations for the same target identity, protects the latest player position, prioritizes targets named by the current objective, and then removes older spatial observations before consolidated strategic findings.

### 2.2 Tools

Tools expose game-independent functional capabilities through consistently named Python functions with typed input and output contracts. The harness invokes them directly at the existing cadence to minimize latency. The strategic LLM can consume relevant results in its context.

| Tool | Input | Output |
|---|---|---|
| `GetTextRegions` | Source screenshot and shared OCR result | Text regions, coordinates and recognition confidence |
| `ReadInstructions` | Source screenshot and shared OCR result | Visible gameplay instructions and controls |
| `GetScore` | Source screenshot and shared OCR result | Visible score and supporting evidence |
| `GetHealth` | Source screenshot and shared OCR result | Health and resource indicators and supporting evidence |
| `StartRestart` | Screenshot and lifecycle context | Lifecycle state, recovery instructions, keys and button coordinates |
| `DetectVisualChange` | Previous and current visual thumbnails | Visual change measurement |
| `DetectScreenStability` | Sampled screenshot sequence | Screen stability assessment |
| `MatchVisualReference` | Screenshot and reference image | Similarity and match result |

`agents/_gcastarter/observation_tools.py` exposes the eight named interfaces and common typed `ToolResult`/`SourceEvidence` outputs, including measurements and explicit uncertainty. `PPOCRService` in `agents/_gcastarter/ppocr_service.py` manages asynchronous latest-frame processing through one persistent PP-OCRv5 worker and preserves source observation identity and screenshot evidence. The service retains its `GetTextRegions`, `ReadInstructions`, `GetScore`, `GetHealth` and `StartRestart` interfaces. Its gameplay-measurement option can enable full-screen and targeted crop processing for GetScore and GetHealth. PP-OCRv5 is the sole OCR engine used by GCA Starter for the active instruction and lifecycle path; the Tesseract comparison path has been removed.

V3.4.9 preserves each V6 `SPATIAL` finding as a complete target-identity record with normalized coordinates, persistence and screenshot evidence. The 30-word budget keeps or drops complete records, and updates replace only the matching target identity. Targeted numeric OCR validates the complete recognized value; ambiguous separator conventions and malformed signed values remain uncertain. Score-anomaly correction requires distinct, increasing source observations and a consistent trajectory in direction and change magnitude. Recovery tracks its original screen independently from the most recently assessed screen, and initializes candidate state only after pending native execution ends. The strategic scheduler uses the same CPU gameplay eligibility decision as input execution, while recovery assistance remains an asynchronous request and lifecycle controller remains the exclusive recovery input owner. Lifecycle script provenance is carried into trace and postmortem accounting. For spatial applicability, the latest validated evidence per target identity supersedes older coordinates; old request evidence remains available for execution correlation.

V3.4.10 preserves gameplay input yield after a completed start action changes the screen when OCR cannot classify the new scene and no current lifecycle control is grounded. The lifecycle state remains unconfirmed; the controller continues monitoring and can reacquire exclusive input ownership when explicit start or restart evidence appears. Pixel change alone does not confirm active gameplay.

V3.4.11 schedules ordinary strategic gameplay requests whenever gameplay CPU execution is eligible, including when an unconfirmed lifecycle recovery context remains open. Recovery requests retain priority while lifecycle input ownership blocks gameplay.

V3.4.12 keeps evidence eligibility separate from lifecycle confirmation. A physically completed lifecycle action that yields control to gameplay establishes a source-timestamp boundary for score, indicator and gameplay-text OCR. Older and late-arriving pre-boundary evidence remains excluded; a new lifecycle recovery action closes eligibility. This does not change lifecycle state to active.

V3.4.13 permits one short OCR noise token between words of a lifecycle phrase while retaining ordered phrase matching and existing bounded token typo checks. This handles a confirmed terminal screen where OCR split “MISSION SUCCESS” with an isolated glyph; lifecycle classification remains grounded in the recognized phrase.

V3.4.14 limits each targeted resource OCR region to the named indicator. If an enlarged crop also contains neighboring HUD labels, their values are excluded from that crop and can still be read from independent full-screen or target regions.

V3.4.15 correlates an OCR failure screenshot only with physically verified input executions completed within 0.5 seconds before the screenshot source time. Older actions outside that short interval do not make a recent action ambiguous; two recent input actions remain ambiguous and receive no penalty.

V3.4.16 preserves recovery candidate progression across equivalent screens and yields gameplay after a completed start input produces a changed, unclassified screen. A same-screen strategic recovery recommendation cannot replay an exhausted action. Verified gameplay executions after a lifecycle handoff enter score, objective and failure attribution immediately; reacquiring lifecycle ownership invalidates old gameplay recommendations, temporary spatial evidence and score/resource attribution while retaining durable findings, learned scripts and the recovery opportunity identity. Targeted resource OCR contributes only the named indicator, all numeric measurements require complete valid values, and explicitly registered score indicators accept currency-formatted values. Malformed memory operations are isolated from otherwise valid strategic output. Postmortem execution counts use lifecycle and gameplay provenance and report CPU, strategic, recommendation-influenced and lifecycle executions separately.

GetScore and GetHealth remain available as typed observation interfaces. V3.5.11 disables their PP-OCR gameplay consumers, along with PP-OCR gameplay-text failure detection, in the active policy. V6 strategic responses measure numeric score and named resource values from screenshots and identify visible gameplay failure messages. Score and resource readings enter the existing reward and objective-change paths with the source timestamp and observation ID of the latest screenshot attached to that request; null readings preserve prior valid values. Visible failure messages enter the existing failure-event lifecycle. PP-OCR remains active for ReadInstructions and StartRestart. Earlier PP-OCR measurement consumers can be re-enabled through the service option.

StartRestart wraps the independent stateful recovery controller and consumes source-correlated PP-OCRv5 lifecycle evidence. Recovery classifications take precedence over generic active evidence, with supported-control filtering and source screenshot freshness checks. Whole-screen and local-region similarity checks govern cached lifecycle OCR reuse. Recovery currently uses operational states unknown, start, active and restart; success and defeat cues can map to restart. V3.2.12 preserved input ownership across retries and active-state confirmation, refreshed controls from changed current screenshots even when lifecycle classification was unchanged, and combined lifecycle evidence from two OCR engines. V3.3.77 removes that dual-engine path: the agent and evaluator now use the PP-OCRv5 result from `PPOCRService` as their only textual lifecycle source. Sequential lifecycle screens share one recovery opportunity ID and produce one terminal outcome.

V3.2.14 allows the asynchronous strategic model to assist when StartRestart has exhausted its grounded controls or a completed recovery attempt has not confirmed active play. A recovery request contains the latest screenshot, supported controls, current lifecycle assessment and attempts in the current recovery opportunity. An optional key or normalized click recommendation is returned through the existing response schema; StartRestart accepts it only if it matches a candidate grounded on the current screenshot and supported controls. StartRestart remains the only recovery input owner and executor. It reassesses screenshots after execution and can request further assistance while recovery remains unresolved. Gameplay reasoning resumes only after active gameplay is confirmed.

V3.2.15 retains the source screenshot reference for each strategic recovery recommendation. StartRestart uses its existing global and local visual similarity checks to compare that source against the current recovery screenshot before grounding or executing the recommendation. A changed screen invalidates the recommendation even within the same lifecycle state and recovery opportunity; the existing scheduler can request fresh assistance for the current screen.

V3.2.23 corrects the V3.2.22 scheduler handoff and recovery edge cases. Prepared work is accepted across same-context observations and invalidated only when episode, context generation or recovery identity changes. Monotonic deadlines wake the independent scheduler, which does not wait for gameplay to harvest a response; responses remain request-correlated and recommendations are applied at a gameplay decision boundary. Cancellation is reconciled during episode reset, request preparation carries its own execution evidence and timing, and strategic mouse recovery is grounded with the actual permission and classified as consumed when executed. V3.2.26 rearms the scheduler after inference completion or cancellation, spaces preparation and submission retries by the configured monotonic interval, and measures P07 against the intended inference deadline. V3.2.27 adds `--ppocr-off`; PP-OCR remains enabled by default, and Tesseract lifecycle recognition is unaffected. V3.2.28 connects standalone PP-OCR score extraction to CPU reward readings and selects `gpu:0` when the isolated Paddle build exposes CUDA, otherwise using CPU. Its worker remains a persistent asynchronous subprocess, outside the gameplay decision deadline.

DetectVisualChange uses the CPU thumbnail delta calculation. DetectScreenStability and MatchVisualReference reuse existing tile and localized similarity implementations. Tools supply evidence; the lifecycle controller and CPU retain input ownership. Postmortem duration uses evaluator score timestamps with observation timestamps as fallback, excluding cleanup.

### 2.3 Execution environment

The official GGA engine owns browser execution, public observations, control definitions and the game clock. The CPU executes gameplay continuously while the strategic backend runs asynchronously. Training and competition use the same gameplay policy.

### 2.4 Control flow

```mermaid
flowchart TD
    O[Observation and prior execution feedback] --> L[Start_Restart assessment]
    L -->|Recovery owns input| X[Native execution]
    L -->|Active gameplay| C[CPU adaptive exploration and selection]
    L -->|Active gameplay| S[Asynchronous strategic reasoning]
    M[Game findings and cross-game memory] --> S
    S --> V[Validate response and context]
    V --> M
    V --> B[Active strategic target and objective]
    B --> C[CPU visual localization and one-step navigation]
    C --> X
    X --> O
    O --> F[Execution verification and visual feedback]
    F --> C
    F --> S
    F -. training only: after game .-> T[Cross-game consolidation]
    T --> M
```

Start_Restart owns lifecycle decisions. CPU owns ordinary gameplay selection and navigation. The strategic LLM identifies objectives and targets, and reviews findings. Context changes invalidate stale target evidence and short-term findings. The training-only consolidation process reviews gameplay findings and observed outcomes after each training game and updates cross-game memory. Competition consumes the prefilled memory and learns game-specific behaviour during play.

### 2.5 Checks

Structured response validation, script and control validation, physical execution verification, visual response and reward assessment, lifecycle transition verification, benchmark scoring and regression tests. Visual change is evidence of interaction; objective progress requires appropriate supporting evidence.

V3.6.1 defines an indicator's `direction` as the desirable direction of value change. Increasing a beneficial remaining resource (health, lives, battery, fuel or similar) earns positive progress; its depletion earns negative progress. The existing generic indicator reward paths apply this signed delta, and unchanged values earn zero. A decrease is desirable only when reducing that measured quantity is itself part of the objective.

V3.6.2 replays the episode's stable textual history in each Strata Chat Completions request, marks the invariant system prompt and episode bootstrap as a shared prefix, and includes only the current screenshot set. This uses Strata's server-side KV prefix cache; it does not continue a server-side conversation session. Strata must start with `--prompt-cache 3` or higher for its pinned prefix to remain resident; `--conversation-cache-mib` separately bounds parked conversation state. The client records `usage.prompt_tokens_details.cached_tokens` so cache reuse is observable. No client session ID is required: reuse depends on exact matching prompt tokens and images at the cached boundary.

### 2.6 Enforcement

Engine-permitted controls, exclusive lifecycle ownership, CPU gameplay ownership, strategic context-generation checks, bounded memory and observation windows, native action duration constraints and benchmark deadlines.

The six blocks support CPU gameplay, asynchronous strategic reasoning, dynamic script and indicator discovery, and transferable strategic memory.


V3.2.29 keeps strategic gameplay requests focused on game rules and controls, current screenshots and objective indicators, compact tool-extracted gameplay feedback, recent execution history, scripts and transferable memory. Debug-only OCR regions and outcome assessment inputs stay in correlated debug evidence for GPT Luna postmortem analysis and are not sent as diagnostic request fields. The screenshot and history window follows `--llm-freq`. Before submission, the harness estimates the complete strategic input, including system instructions, user text, response schema and images, and compacts older screenshots and historical prompt text until it fits the 3,000-token cap.

V3.2.33 removes standalone PP-OCR server discovery and FIFO communication. The agent starts one local asynchronous PP-OCR subprocess and reuses it across game episodes, draining completed OCR work before switching episode-scoped debug and trace sinks. The subprocess closes when the agent closes. `--ppocr-off` disables PP-OCR processing.

## 3. Harness code review

The `gca-harness-code-review` skill uses Section 2 of this document as its architectural reference and reviews the current implementation against the six harness components, in their defined order.

For each component, define its expected responsibilities, assess the actual source code, investigate suspected defects using code, tests and available execution evidence, specify corrections for confirmed defects, and record them in a cumulative `harness_review_fix_log.md`.

The skill executes one complete review pass. Review all six components before implementing the accumulated confirmed fixes. Run regression tests after implementation and update the fix log. A later invocation reassesses the current implementation, unresolved defects and potential regressions.

Each fix-log entry records a unique fix ID, review pass, component, priority, defect, supporting evidence, required correction, and implementation and verification status.

The final report presents verified fix counts for each component and an overall total. It also identifies unresolved defects and final regression test results.

Invocation: `Use skill gca-harness-code-review`.
