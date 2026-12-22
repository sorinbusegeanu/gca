# GCA architecture

GCA plays unfamiliar browser games from screenshots and public instructions. Its job is to improve gameplay score, not to maximize model calls, action counts, or enabled capabilities.

**Architecture status:** Sections 1–5 describe the established V1 runtime. Section 6 documents the V3 script-based strategic gameplay architecture; Section 7 describes its six-block agent harness. GCA Starter V3.1.2 keeps score extraction stateless and moves score history and delta calculation into the CPU reward function; gameplay score impact is unvalidated because no V3.1.2 gameplay benchmark was run. GCA Starter V3.0.1 implements lifecycle-first strategic coordination, bounded context evidence, durable findings and script preservation, explicit temporary spatial memory expiry, lifecycle-control filtering, and one configured script limit across catalogue and response validation. No gameplay benchmark was run for V3.0.1, so score impact is unvalidated. Official benchmark action totals use completed execution IDs from trace correlations and deduplicate paired execution and feedback events. CPU `select_action()` returns an executable action for every request, continuing the current arm between UCB reselections; registering a dispatched script no longer resets arm age. Held-step progress uses verified input duration, while idle and non-holding pointer or wheel steps use verified elapsed duration. Start_Restart recovery events are emitted only after the tool acquires input ownership and are correlated by recovery ID; each new owned recovery transition invalidates stale gameplay recommendations and short-term screenshot/execution evidence while preserving durable findings and learned scripts. Lifecycle script IDs include a digest of the selected action so registered scripts cannot substitute coordinates from earlier actions. PP-OCRv5 Mobile processes current screenshots asynchronously through the shared tool path. Visible cumulative score contributes to CPU reward through GetScore; the other OCR capabilities remain debug-only and do not affect gameplay. The CPU explorer's novelty reward and random reselection probability share an exponential 30-second decay that resets at episode initialization. The independent CPU `Start_Restart` feature uses the historical fast OCR pass first, bounded alternative preprocessing for unclear evidence, public controls, learned localized recovery-screen references, and action-correlated transition checks. After a start attempt terminates, gameplay receives input while Start_Restart assesses fresh screenshots. Two fresh changed screens confirm the gameplay transition; if the screen remains unchanged, gameplay still receives input during the assessment interval and the existing retry can reacquire input. Persistent start text is ignored during active gameplay unless the screenshot matches the saved start reference. `--eval-start-restart` runs CPU-only lifecycle evaluation and skips strategic post-game analysis. See the [V2.3.0 feature record](experiments/GCA-Starter-V2.3.0-start-restart.md), [V2.4.0 evaluation record](experiments/GCA-Starter-V2.4.0-eval-start-restart.md), [V2.4.1 recognition and recovery record](experiments/GCA-Starter-V2.4.1-recognition-recovery.md), [V2.4.2 recognition corrections](experiments/GCA-Starter-V2.4.2-start-restart-corrections.md), [V2.4.3 pending-action correction](experiments/GCA-Starter-V2.4.3-pending-gameplay-execution.md), [V2.4.4 active-transition evidence](experiments/GCA-Starter-V2.4.4-active-transition-evidence.md), and [V2.4.5 restart dispatch and correlation](experiments/GCA-Starter-V2.4.5-restart-dispatch-correlation.md). V2.4.6 binds asynchronous OCR results to their submitted screenshot, retains matched deferred execution feedback until recovery processing completes, and preserves lifecycle references across retries. V2.4.7 captures each newly recognized lifecycle opportunity's screenshot before an in-flight execution can delay recovery initialization. V2.5.0 processes execution feedback before learning and selection, updates CPU visual feedback independently of selecting a new action, lets the explorer rank strategic recommendations alongside gameplay scripts, and keeps native execution and lifecycle ownership ahead of new gameplay selection. Recovery candidates exhaust after their existing retries instead of restarting the same cycle; normal CPU selection resumes afterward. No gameplay evaluation was run for V2.5.0.

GCA Starter V3.2.4 ignores isolated OCR score decreases until lifecycle recognition resets the baseline, rejects score readings outside active gameplay, and correlates reward gains with verified execution intervals overlapping the score measurement interval. This corrects false score rewards after transient OCR errors, prevents result and recovery screens from seeding a gameplay baseline, and retains attribution evidence when a script finishes after the score screenshot. No V3.2.4 gameplay benchmark was run, so gameplay impact is unvalidated.

GCA Starter V3.2.3 combines source-fresh Tesseract and PP-OCR StartRestart evidence in the existing lifecycle controller. Recovery evidence from either engine takes priority over generic active-game recognition. PP-OCR results retain their source observation ID and screenshot and are accepted only for that observation or when the existing visual similarity check confirms freshness. Conflicting recognized keys use the existing supported-control filtering. The independent lifecycle evaluator continues to use Tesseract evidence; other PP-OCR capabilities retain their existing roles and consumers. Gameplay impact is unvalidated because no V3.2.3 benchmark was run.

## 1. Runtime boundary

The official GGA runtime owns the browser, game clock, observations, and input execution. [GGAAgentAdapter](../agents/gga_adapter.py) converts public observations and prior action feedback into harness inputs, then translates the selected plan into an official action or sequence. The agent never receives evaluator-only state. Local score readers and [ABTI](trace-analysis/ABTI.md) assess gameplay independently; evaluator scores are not in-game rewards.

Local development runs GCA alone. The competition submission retains the four existing specialists for their designated games and uses GCA for other games. Scores from the specialist route are not evidence for the generalist. See [project boundaries](../AGENTS.md).

## 2. Decision loop

```mermaid
flowchart LR
    O[Public observation and prior input feedback] --> P[Current visual evidence and validated worker results]
    P --> C[CPU proposal or continuing trial]
    C --> A[Final ownership and action arbitration]
    A --> X[Official runtime executes or declines input]
    X --> O
    O --> R[Measure progress and attribute it to confirmed inputs]
    R --> C
    P -. submit background work .-> W[Tactical VLM and strategic LLM]
    W -. applicable result on a later decision .-> P
```

1. **Observe.** The adapter supplies the screen, frame and episode identity, timing provenance, and available execution feedback. Perception combines screen changes, OCR, semantic tracks and spatial estimates. A provisional track is not necessarily a usable player or target.
2. **Propose.** The [CPU explorer](../harnesses/cpu/adaptive_explorer.py) builds candidates from public controls and eligible semantic or spatial state. It can continue an existing trial rather than pick the highest-scoring candidate on every frame. [Tactical advice](../harnesses/tactical.py) can influence selection or trial interruption; it does not dispatch input itself.
3. **Arbitrate and dispatch.** The [hybrid harness](../harnesses/hybrid.py) resolves ownership. The adapter validates the final plan against the official action interface. A proposal, a selected action, and a confirmed dispatch are different events.
4. **Observe the effect.** Subsequent observations carry game-visible effects and available input feedback. [Reward processing](../harnesses/rewards.py) may build a learning update from that evidence. Inference and perception run in the background; the normal decision path does not wait for fresh answers from every worker.

The strategic worker handles objective initialization, entity and indicator discovery, lifecycle recovery and coaching. Results can update knowledge, bias the CPU policy or propose a direct action, typed macro or declarative behavior plan. Behavior plans are validated against the native behavior contract and executed by the CPU selector; the model cannot register executable code. Requests share a worker, so discovery and recovery can delay coaching. Results can arrive after the scene or objective changes. Check source frame, episode, scene, objective and applicable freshness limits as required by the result type; an invalid result does not acquire control.

## 3. Ownership and fallback

| Path | What it can do | When it stops or yields |
|---|---|---|
| CPU explorer | Ordinary gameplay; propose a new action or continue an eligible trial | A trial can end on completion, rejection, regression, invalidation or interruption. A higher-authority path can suppress dispatch. |
| Tactical VLM | Advise the CPU selector with a fresh, applicable candidate | Abstention, expiry or inapplicability leaves CPU control. Scoring a candidate does not guarantee selection. |
| Strategic guidance | Change the objective, knowledge, or CPU candidate preferences | Stale or inapplicable guidance should not affect the current decision. Guidance alone does not own execution. |
| Strategic action, macro or behavior plan | A direct action or typed macro may own execution; declarative behavior plans enter the existing CPU candidate selector | Direct actions end after dispatch; macros can finish, expire or be interrupted. Native behavior steps are re-evaluated against each current observation. Plans support priority selection and resumable sequences with evidence-based completion/failure and fresh spatial predicates. |
| Lifecycle | Override ordinary play for startup or recovery, including a validated recovery program | Verify return to gameplay using fresh post-dispatch evidence. Actionless ownership must be bounded; a terminal label alone does not prove recovery. |

This table describes authority, not a fixed priority ranking. In the current code, a selected macro clears the ordinary action plan so it cannot execute alongside a CPU action; applicable lifecycle recovery can take over afterward. Startup and verification gates can also defer otherwise valid actions. See [lifecycle](../harnesses/lifecycle.py) and [hybrid arbitration](../harnesses/hybrid.py).

**Trace example:** In the V10.2.39 Blarglike diagnostic, observations `gga-1:blarglike:920` through `:1196` still had action proposals, but lifecycle owned execution and no input was dispatched for 13.8 seconds. The break was between the CPU proposal and dispatch: the final owner suppressed ordinary gameplay. ABTI did not have the exact screenshot needed to independently verify the terminal classification at the onset. See [R-09/R-10 and the investigation](../abti/20261209_0008/improvements.md).

## 4. Progress and learning

The agent's feedback path is:

`public objective → visible indicator → valid measurement → confirmed input/outcome attribution → learning update → changed future decision`

An indicator definition is not a reading. A reading can change for reasons unrelated to the action. A confirmed input is not proof of progress, and an attributed outcome is not proof that the policy improved. Keep visual change and controllability separate from objective progress. When a link is missing, report the missing evidence rather than substituting evaluator truth.

The CPU adapts from trial outcomes and penalties; tactical outcome tracking and strategic reassessment use available evidence on their own timescales. V10.2.59 adds explicit failure-domain corrections and a bounded per-game store at [learning.py](../harnesses/learning.py). Episode-local trials, active lifecycle state, pending rewards and scene identifiers still reset; sufficiently supported entity definitions, confirmed mechanics, contextual action outcomes, productive behavior/strategy records and correction outcomes can persist. Loaded records are marked provisional, enter strategic context as hypotheses, and only receive direct runtime influence after current screenshot/action evidence revalidates them. Evaluator-only scores and state are refused by the store. Offline trace review and development experiments remain separate from online adaptation. In the [V10.2.39 diagnostic](experiments/V10.2.39.md), reusable behaviors reached dispatch, but no valid objective measurements were recorded. That demonstrates execution, not a functioning score-learning loop.

**Simplification to test, not current behavior:** Keep lifecycle as a bounded override and use one selector for ordinary gameplay proposals. Put strategic takeovers behind explicit experiment switches. Before adding new control paths or critique passes, verify one complete chain from behavior selection to visible progress to a changed future decision. Keep additions only if matched gameplay tests justify them.

## 5. Evidence and diagnostics

ABTI's G1–G6 groups locate where the control loop failed. They are not additional engines.

| Group | What to establish |
|---|---|
| **G1 · Objective understanding** (F1) | What objective was in force, and why did it change? |
| **G2 · Game-state understanding** (F2–F3) | Did the agent correctly identify the lifecycle, player, target and relevant spatial state? How fresh was the evidence? |
| **G3 · Behavior selection** (F4–F6) | What did each policy propose, which action won, why, and was it appropriate? |
| **G4 · Action execution** (F7) | What actually reached the game, under whose ownership, and for how long? |
| **G5 · Objective progress** (F8) | What changed on screen, and is there enough evidence to attribute it to the executed behavior? |
| **G6 · Learning and adaptation** (F9) | Did that outcome change a later decision? |

Start with the failed outcome and trace backward. Join the source observation, request, candidate, trial and execution IDs rather than comparing aggregate counters in isolation. Keep **implemented**, **exercised**, and **demonstrated to help score** separate. `--debug` retains targeted visual and functional evidence; missing screenshots or uncertain attribution remain explicit gaps.

The [standard development benchmark](benchmark-results.md) uses four practice games, 300 seconds each, seed 67, one headless run. A short single-game diagnostic is not a standard score comparison. Keep runtime, routing, scoring coverage, model/profile and other protocol conditions explicit when comparing runs.

See [ABTI methodology](trace-analysis/ABTI.md) for evidence collection, the [score-optimization skill](../.agents/skills/gca-score-optimization/SKILL.md) for investigation and validation, and the [roadmap](roadmap.md) for planned work. Historical F1–F9 implementation details and design rationale are preserved in the [previous architecture reference](https://github.com/sorinbusegeanu/gca/blob/0ef993d858b4e0b37843ac0c4559aa1bc38242f7/docs/gca-architecture.md).

## 6. V3 — Script-based adaptive gameplay

GCA Starter V3 uses the independent script-based runtime in `agents/_gcastarter/agent.py` and `agents/_gcastarter/gameplay.py`, configured through `agents/_gcastarter/config.py`. A CPU agent continuously selects and executes scripts from a library. An optional strategic LLM asynchronously analyzes gameplay and supplies recommendations; it is not on the action-dispatch path. The standalone policy does not initialize legacy tactical inference, Agent57 or adaptive-strategy state.

### 6.1 Episode-local scripts and transferable knowledge

- **CPU agent:** Selects and executes one script at a time from the current library. Scripts may be individual actions or ordered multi-step behaviours. CPU execution continues while the strategic request is pending.
- **Strategic LLM:** Runs asynchronously at the configured `--llm-freq` cadence (10 seconds by default), after the configured initial `--wait-llm-call` delay, and only during confirmed active gameplay. Lifecycle state and context invalidation are processed before responses are harvested or new requests are scheduled. Requests include up to ten screenshots and execution history strictly within the preceding ten-second window, the current episode's script catalogue bounded by `--max-scripts`, up to 300 words of cumulative gameplay findings, and transferable advice from `agents/_gcastarter/memory.md`. Game-time resets clear short-term evidence and restart the initial wait. Responses recommend existing episode-local IDs, register new episode-local scripts, and revise cumulative findings. The LLM never sends input directly.
- **Episode script library:** Starts empty on each new game episode. Initial CPU exploration arms are constructed from engine-provided controls; CPU discoveries and validated LLM scripts are registered during play. The library survives in-game restarts and is discarded when the episode ends. No executable script is loaded from a cross-game file.
- **Lifecycle handling:** Start_Restart is the only lifecycle decision owner. Lifecycle inputs and recommendations are absent from the strategic LLM schema. Dynamic lifecycle actions continue through native execution verification.
- **Competition memory:** `agents/_gcastarter/memory.md` is prefilled with non-executable advice about objectives, mechanics, strategy and applicability. Every gameplay prompt reads it alongside episode findings. The gameplay policy never writes this file; game-specific findings reset for each new game and persist through in-game restarts.
- **Training-only memory consolidation:** `tools/gcastarter.py --train` runs the same gameplay policy one game at a time. After each game, it launches `python -m tools.gcastarter_memory_training` as a separate process. That process reviews existing memory, cumulative findings and observed execution outcomes, then atomically writes transferable advice before the next game starts. Competition runs do not invoke the consolidator.
- **Standalone configuration:** `GcaStarterV2Config` contains evaluation, strategic model, strategic prompt, script execution and debug settings. `--cpu` sets the strategic model and prompt configuration to `None`, and initializes CPU script execution and lifecycle handling without model setup or inference. Otherwise the selectable strategic backends are Codex app-server and the configured OpenAI-compatible inference endpoint. The same gameplay policy is used in training and competition; `--train` changes only the outer orchestration.
- **Strategic prompt and model selection:** GCA Starter V3 defaults to prompt V1 and GPT-6-Luna through Codex app-server. `tools/gcastarter.py --strategic-prompt v2` selects the strategy-focused prompt, while `--strategic-prompt v3` selects a score-focused controller prompt with Understand, Evaluate, Decide, Compose and Learn sections and cumulative MECHANICS, EFFECTIVE, INEFFECTIVE and OBJECTIVE findings. All three variants use the same response schema, per-game script library, CPU selection and executor.
- **Script registration:** A new script is admitted only after schema validation, unique-ID checking, and validation against the game's public controls, native action interface, and engine-declared lifecycle keys. CPU-generated scripts receive the same lifecycle-key exclusion. An admitted script is available to later CPU selections in the same episode. Recommendations must refer to identifiers already present in that episode's library or admitted from the same response.

### 6.2 Canonical executable script schema

The runtime contract in `agents/_gcastarter/strategic_scripts.py` is the canonical JSON Schema for storage, prompts, structured responses, validation, and execution. A script has a unique `script_id` and ordered `steps`. Each step holds keys and mouse buttons simultaneously for 1–10,000 ms; mouse coordinates are normalized absolute viewport coordinates or `null` to preserve the pointer; wheel is a signed integer displacement. Scripts contain 1–200 steps, with no aggregate batch time cap. GGA cannot combine scrolling with held keys or buttons in one step, so that combination is rejected during per-script validation. Library-wide ID uniqueness is checked at registration.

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
    "steps": {
      "type": "array",
      "minItems": 1,
      "maxItems": 200,
      "items": { "$ref": "#/$defs/input_step" }
    }
  },
  "required": ["script_id", "steps"],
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

### 6.3 Strategic response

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

The strategic prompt contains game rules and controls, up to ten screenshots sampled at the configured interval from the preceding ten seconds, timestamped execution history and visual effects, the current library, and previous strategic findings. Recommendations must reference library IDs. Each new script is validated independently; invalid scripts are reported and omitted while valid scripts from the same response can still be registered.

After the V2 visual post-mortem, an advisory GPT-6-Luna medium consolidation review
uses confirmed generated-script executions, nearby before/during/after screenshots,
score evidence, public game rules and controls, and the persistent advisory library.
It writes `postmortem/script_consolidation.md` with outcome, retention rationale,
transferability, dependencies, library equivalents and confidence, followed by the
complete definitions of recommended scripts. The report never updates the library;
humans select any entries for later manual addition.

### 6.4 Gameplay loop and boundaries

1. CPU selects and executes scripts using adaptive exploration; the first strategic request waits for the configured initial delay.
2. Strategic inference runs asynchronously at the configured cadence while CPU gameplay continues. Overdue requests resume when the previous response is harvested.
3. Validated recommendations and newly registered scripts enter the CPU preference pool.
4. CPU ranks recommended and other eligible scripts using adaptive exploration at script selection boundaries.
5. Execution feedback and visual effects inform subsequent CPU selection and strategic reasoning.

`agents/_gcastarter/start_restart.py` implements the independent CPU `Start_Restart` feature. It assesses each episode's first screenshot and re-runs OCR only after three sufficiently similar samples. The sample cadence is 200 ms, matching the retained lifecycle OCR startup interval; visual stability is a trigger for reassessment and never alone means a start or restart screen. Similarity uses the historic V2 tile rule: at least 80% of 8×6 pixel tiles have grayscale mean absolute error no greater than 10. OCR detects generic title, play, failure and completion cues, extracts keyboard instructions with straight or typographic quotes, and localizes visible start/restart button text for normalized mouse clicks. Public start/restart controls and supported keys provide keyboard candidates when OCR gives no key. Candidate execution uses the existing native GGA script executor and shared physical execution verifier. A transition requires two fresh observations with active-game evidence after the input. Recovery retains CPU input ownership until that transition; then ordinary script selection resumes. Active stationary gameplay remains active because stability alone does not seize input.

The V2 adapter is the execution boundary, not a second lifecycle classifier: it passes screenshot, public controls and verified prior execution status to `Start_Restart`, dispatches the returned CPU action through the shared script executor, and emits lifecycle timing evidence. The post-mortem includes average verified start, restart and combined recovery duration per game, plus confirmed and unconfirmed recovery counts. Agent57 reward learning and tactical action inference are outside this design. Findings are scoped to an episode and constrained consistently by the configured `--max-words` limit in the prompts, structured response schema and retained memory. Script validation, queue replacement and active-script completion are covered by regression tests. A two-game, 100-second fast evaluation completed on 2026-12-19; gameplay score impact remains unvalidated by the standard four-game benchmark.

### 6.5 Evaluation post-mortem

The official evaluation runner writes `postmortem/postmortem.json` and
`postmortem/postmortem.md` after every completed evaluation. Trace-derived request
latency, failures, input-free intervals, repeated-action candidates, script
validation/execution failures and requested-versus-confirmed input discrepancies
are calculated deterministically. GPT-6-Luna medium classifies sampled screenshots
and reviews candidate gameplay problems; every reported problem cites source
screenshots and executed action IDs. Screenshot-derived states and durations are
approximate. A failed visual request leaves the deterministic trace report intact
and does not change the gameplay score or model-call totals.

## 7. GCA Starter V3 — Agent harness

**Agent = Model + Harness.** The strategic LLM provides reasoning; the harness provides perception, execution, coordination, memory and feedback. This section describes the implemented V3.1.0 harness, including the typed tool interfaces in Section 7.2.

### 7.1 Instructions and memory

- Strategic system prompts, public game objectives, rules and controls.
- Short-term screenshot and execution history covering the preceding ten seconds.
- Game-specific strategic findings of up to 300 words, reviewed at each strategic call. Empty responses retain prior findings. Only the explicit `SPATIAL` field is temporary; lifecycle and scene changes clear that field and short-term evidence while retaining durable findings and learned scripts.
- Dynamic game-local script library, seeded from engine controls and expanded through CPU exploration and strategic proposals.
- Cross-game `agents/_gcastarter/memory.md`, containing up to 1,200 complete Markdown words of transferable strategic advice accumulated during training and supplied to strategic prompts. Both loading and consolidation enforce the bound without cutting a lesson in half.

### 7.2 Tools — V3.1.9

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

`agents/_gcastarter/observation_tools.py` exposes the eight named interfaces and common typed `ToolResult`/`SourceEvidence` outputs, including measurements and explicit uncertainty. The existing asynchronous PP-OCRv5 worker processes the latest screenshot using one shared pass. `GetScore` results are returned to the decision loop and contribute cumulative score deltas to the already verified CPU script's visual responsiveness and novelty reward. GetScore returns a numeric cumulative score or `None` without retaining history. The reward function retains the last valid score and source timestamp, treats `None` as zero delta, and resets both after a score drop or lifecycle-context invalidation. Score deltas are credited only when exactly one verified script invocation overlaps the interval between the two score screenshots; multi-execution intervals remain explicitly unattributed. Lifecycle state is assessed before score results are collected and applied, preventing a newly recognized restart context from rewarding an old action. Other OCR capabilities remain diagnostic-only. `StartRestart` wraps the stateful controller without changing lifecycle ownership. It reads lifecycle cues asynchronously on unstable active screens, recognizes contextual Play menus and uses their localized OCR boxes as candidate targets. Cached lifecycle OCR is reused only when both whole-screen similarity and overlapping source-resolution local-region checks show no meaningful change, so small status text can invalidate a visually similar frame. A newly recognized lifecycle transition clears execution confirmation from an earlier recovery opportunity. `DetectVisualChange` uses the CPU explorer's existing thumbnail delta calculation. `DetectScreenStability` and `MatchVisualReference` use the existing tile and localized similarity implementations. Tools do not dispatch gameplay input; script execution and lifecycle ownership remain with their current callers. Postmortem episode duration is anchored to evaluator score time, with observation time as a fallback, so runtime cleanup is excluded.

### 7.3 Execution environment

The official GGA engine owns browser execution, public observations, control definitions and the game clock. The CPU executes gameplay continuously while the strategic backend runs asynchronously. Training and competition use the same gameplay policy.

### 7.4 Control flow

```mermaid
flowchart TD
    O[Observation and prior execution feedback] --> L[Start_Restart assessment]
    L -->|Recovery owns input| X[Native execution]
    L -->|Active gameplay| C[CPU adaptive exploration and selection]
    L -->|Active gameplay| S[Asynchronous strategic reasoning]
    M[Game findings and cross-game memory] --> S
    S --> V[Validate response and context]
    V --> M
    V --> B[Game-local script library and recommendations]
    B --> C
    C --> X
    X --> O
    O --> F[Execution verification and visual feedback]
    F --> C
    F --> S
    F -. training only: after game .-> T[Cross-game consolidation]
    T --> M
```

Start_Restart owns lifecycle decisions. CPU owns ordinary gameplay selection. The strategic LLM discovers mechanics, proposes scripts and reviews findings. Context changes invalidate obsolete recommendations and short-term evidence while retaining durable findings and learned scripts. The training-only consolidation process reviews gameplay findings and observed outcomes after each training game and updates cross-game memory. Competition consumes the prefilled memory and learns game-specific behaviour during play.

### 7.5 Checks

Structured response validation, script and control validation, physical execution verification, visual response and reward assessment, lifecycle transition verification, benchmark scoring and regression tests. Visual change is evidence of interaction; objective progress requires appropriate supporting evidence.

### 7.6 Enforcement

Engine-permitted controls, exclusive lifecycle ownership, CPU gameplay ownership, strategic context-generation checks, bounded memory and observation windows, native action duration constraints and benchmark deadlines.

The six blocks support continuous CPU gameplay, asynchronous strategic reasoning, dynamic script discovery and transferable strategic memory.
