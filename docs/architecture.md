# GCA Architecture

GCA V0 vendors the Game2Player code needed to run a visual language model player:
catalog loading, the VLM harness and Codex CLI backend, browser/game lifecycle, action
execution, task evaluation, and trajectory recording. The upstream checkout remains
separate and is not a runtime dependency.

## Data flow

1. `SessionRunner` loads a game and task catalog entry and launches the offline bundle
   through `GameLauncher`.
2. `BrowserGameManager` starts Playwright Chromium, captures screenshots, and installs
   the common timing, deterministic random, input, and offline network controls.
3. The VLM harness receives screenshot observations and the public game/task
   instructions. Its existing history retains recent actions, notes, and bounded prior
   screenshots. `CodexCliBackend` sends the screenshot and context to the configured
   GPT model using the authenticated Codex CLI and a structured action schema.
4. `ActionExecutor` validates and applies keyboard/mouse actions. The evaluator reads
   `gameAPI` state on the recorder side, calculates progress/outcome, and writes it to
   the trajectory. The player-facing context omits task evaluator fields and local
   runtime paths; VLM observations do not contain policy state.
5. The recorder stores `video.webm`, `inputs.jsonl`, `states.jsonl`, and `summary.json`.
   Each VLM decision has a separate wall-clock timing record for observation capture,
   model inference, first input dispatch and observation-to-input latency. GCA's
   benchmark runner aggregates these metrics with normalized task/game scores, token
   use and failures into `results.json` and `results.md`.

Playwright video tuning is passed only to the driver process through its generated
environment. It does not mutate process-wide `NODE_OPTIONS`, so parallel benchmark
workers cannot leak or remove one another's preload scripts or affect Codex CLI child
processes. Video probing is optional metadata: if `ffprobe` is unavailable, the
recording and gameplay score are retained and the probe error is recorded.

## Ownership and boundaries

The copied upstream runtime is the V0 implementation baseline. The local game bundles
and their `game_api.js` instrumentation are evaluator inputs; the agent sees only what
the game renders plus permitted instructions and action history. `states.jsonl` and
task evaluator configuration remain on the recording/evaluation side. The V0 runner
uses `SessionRunner` directly instead of Game2Player's POSIX-oriented rollout scheduler
so the same session, browser, agent, and evaluator path works on Windows.

## V1 GGA practice adapter

`gca.gga` loads the four bundled public practice-game definitions and implements the
organizer's score normalization and unweighted aggregate. `gca.gga_benchmark` adapts
those browser bundles to the same `GameDefinition`, `HarnessContext`, `VLMHarness`,
`BrowserGameManager`, `GameLauncher`, and `ActionExecutor` interfaces used by V0. It
serves locally with external networking blocked, uses the published game viewports,
and keeps a real-time episode clock independent of model inference. Inputs remain
active while the model reasons; new action programs replace the prior program and
release held inputs. Empty action responses leave the current program running,
matching GGA skip behavior. Decisions are issued on the 200 ms grid and use the
published 90-second reply deadline. The configured default is ten minutes per game.

The player receives the public brief, controls, current screenshot, recent screenshot
history, recent interaction history, timestamps and remaining game time. Evaluation
readers run separately in the browser page and their state is only written to
`states.jsonl`; it is never placed in `HarnessObservation` or model context. The local
frame number is derived from elapsed real time and the remaining-program duration is
estimated from declared action durations; neither is an authoritative lockstep-host
counter. Score normalization is copied from the public GGA scoring implementation. Asteroid
Capitalist uses a uniquely anchored local evaluator hook into its bundled JavaScript;
Blarglike and Off Line read their public game score variables. Cavebots keeps the
original competition WASM bundle intact and runs a separate, MIT-licensed local
rebuild with minimal Go/WASM evaluator instrumentation. The isolated reader exposes
battle ID, difficulty, terminal outcome and `floor(creepBaseLevel /
creepsEvolutionRate)`; victory scores 600. The sampler retains the best battle and
freezes its clock at defeat/victory, so time spent in the results transition cannot
raise the score. The four-game V1 run predates this reader and remains historically
unscored for Cavebots; its missing value contributes zero to that historical
aggregate.

Cavebots also polls mouse input once per game frame. A zero-duration Playwright click
can deliver mouse-down and mouse-up between polls, leaving the battle unopened and
producing a black/stale capture that looked like a render failure. The GGA adapter
now maps Cavebots `click` actions to 200 ms `click_hold` actions. That gives the game
at least one frame to observe the press; normal battle rendering then appears. This
game-specific input adaptation does not change V0 or the other three GGA games.
Source revision, build procedure, hashes, and local/official differences are recorded
in [`cavebots/local_evaluator/README.md`](../games/benchmark/gga-practice/cavebots/local_evaluator/README.md).

The local adapter approximates the host runtime but is not a bit-for-bit gateway
implementation. Chromium renders in real time rather than in a 20 FPS lockstep; action
decisions are aligned to 200 ms boundaries, but scheduling jitter can occur. The
history sampler archives one frame per second (the latest eight may be supplied to the
agent) rather than the host's full frame stream. The current Codex cloud backend is
online and suitable for local development only; V1 does not provide an offline
competition-serving model. The shared V0 action schema emits at most one high-level
action per model reply; the adapter and `ActionExecutor` can execute ordered action
lists, but this baseline does not reproduce the official full-input-state program with
up to 200 precisely timed steps. Per-run `config.json`, `results.json`, `results.md`,
screenshots, decision/input/state JSONL, and WebM recordings make the local baseline
inspectable and reproducible.

## Independent browser-game dataset pipeline

`tools.dataset.pipeline` calls the checked out Game2Player Scout and Builder as
subprocesses, writes their game/task output into existing catalog and benchmark
paths, and owns campaign state, qualification, GCA browser validation, grouped split
manifests, and reports under `datasets/`. Validation uses the same launcher, headless
browser, action executor and evaluator as existing environments. Evaluator state
remains isolated from visual-only player observations. See
`docs/datasets/architecture.md` for the stage contracts and provenance boundaries.

## V1.1 contracts and ownership

`HarnessObservation` keeps the legacy game-clock field and adds optional host-clock
capture timestamps, episode/observation IDs, recent typed frames, player-visible
`ActionOutcome`, and structured agent-authored `GameKnowledge`. These values do not
include evaluator state. Existing V0/V1 harness constructors remain valid. The VLM can
consume the optional action outcome, recent frames and knowledge; existing VLM history
and prompt behavior is unchanged when those fields are absent.

`harnesses.runtime` defines common lifecycle and proposal contracts for CPU, VLM, macro
and closed-loop controllers, plus freshness/deadline-bearing strategic model requests.
It also defines agent-visible assessment signals and a future controller-selection
feedback boundary for V2/V11.
They are interfaces for later work: the current V0 `AgentHarness.step` and V1 GGA loop
remain synchronous and retain their existing schedules. Episode orchestration owns
observation timing and proposal arbitration; `ActionExecutor` remains the single
browser-input authority. A replacement must interrupt prior work and release held
inputs before executing the new proposal. See
[`docs/design/architecture-decisions.md`](design/architecture-decisions.md) and the
[`F1–F9 mapping`](design/functional-mapping.md).

## V2 CPU adaptive explorer

`harnesses.cpu.AdaptiveExplorer` implements the V1.1 `GameplayController` contract
without inference. Episode activation parses public game rules and control notes,
limits keyboard candidates to declared controls, and creates a bounded keyboard/mouse
action space. GGA profiles distinguish discrete key presses from continuous holds,
separate lifecycle keys from ordinary exploration, and omit mouse candidates where the
game does not support mouse input. Objective keywords classify likely task types but never manufacture a
progress score. The same controller and defaults serve all four GGA practice games and
the DS-01 smoke suite.

`VisualFeatureExtractor` loads a small grayscale Pillow image and computes mean frame
difference, changed-pixel fraction, coarse translation, average-hash novelty, scene
change, static-screen and repetitive-screen signals. `VisualPerformanceAssessor` emits
these as public evidence and stagnation through `AssessmentSignal`; `progress` remains
unset without reliable visual evidence. `AdaptiveExplorer` updates contextual UCB
rewards from visual change, novelty and coarse action controllability, tries alternatives
on stagnation, resets estimates after scene changes, and adapts action-trial horizons
from 200 to 800 ms. Evaluator state is not read by the controller.

The GGA runner selects `--agent cpu-explorer` without changing its VLM default. CPU
proposals include episode/observation provenance and are freshness-checked immediately
before scheduled execution. Screenshots continue on the 200 ms grid; held key states can
persist across observations, while action replacement and cleanup use the single
`ActionExecutor` and release inputs. Traces include visual evidence, UCB/action-effect
statistics, recovery, scene changes, latency distributions, grid jitter, and missed
boundaries. Pillow supplies native image operations because NumPy/OpenCV are not project
dependencies. `--suite cpu-smoke` exercises the same agent on the ten validated DS-01
bundles; those checks are not normalized performance results.

Local Chromium remains real-time rather than tournament lockstep. Screenshot stalls can
cause missed grid boundaries even when CPU decision computation is much faster than
200 ms.

## V3 asynchronous hybrid controller

`harnesses.hybrid.HybridHarness` composes the unchanged `AdaptiveExplorer` with the
existing `VLMHarness` and catalog-backed inference clients. CPU decisions continue on
the 200 ms grid while a single model request per episode runs in the background. The
model receives the public game brief, screenshots and recent frame/action history,
remaining time, prior guidance and IDs for the CPU action candidates. It emits the
normal one-action computer-use response plus a JSON guidance object in the response
note; a shared parser normalizes canonical-tool and Qwen profile responses.

Guidance biases candidate UCB scores, marks candidates ineffective and can request a
supported explorer trial duration. Scene-dependent guidance is discarded on a visual
scene transition and all guidance expires at its configurable source age (30 seconds
by default). A model action may replace one CPU action only when the response belongs
to the active episode, remains within the 90-second request deadline and the action is
compatible with declared controls and the current CPU action space. Input still flows
only through the episode's `ActionExecutor`. Failed, malformed, late, or incompatible
model responses leave CPU exploration active. CPU action effects are discarded when a
model override executes, preventing false attribution.

V3-A uses GPT-6-Luna with medium reasoning through Codex CLI. V3-B and V3-C resolve
the existing Game2Player-4B/9B Qwen profiles through the same hybrid path. Their
catalog profiles select SGLang and the `tools.serve_model` launcher; the OpenAI
compatible endpoint defaults to `http://127.0.0.1:30000/v1` and can be overridden with
`--model-endpoint` or a profile-specific environment variable. SGLang is installed in
the isolated `.venv-sglang`; no local model server is launched implicitly. The
experiment record distinguishes profile and parser validation from model inference
validation when weights or server resources are unavailable.

Per-decision traces record guidance validity, immediate overrides, the CPU and
selected actions, scene invalidation, outstanding inference, visual assessment and
exploration statistics. Run summaries include proposal counts, background inference
latency, model calls/tokens and missed decision boundaries. A CPU decision is counted as
influenced only when a counterfactual selection with the same controller and random state
changes its action or trial duration; executed immediate overrides are reported separately.

## V4 compact action programs

V4 extends the same hybrid response note with an optional `action_program` source string.
`harnesses.macros.compile_action_program` parses the bounded `tap`, `hold`, `click`,
`move`, `drag`, and `wait` language into canonical `ActionExecutor` commands. Parsing
checks declared keys, mouse permission, screen bounds, syntax, and total configured
horizon (default and maximum five seconds). The running `MacroExecutor` sends each
compiled step through the episode's existing `ActionExecutor`; key holds preserve input
state while they execute and release on completion, cancellation, failure, or horizon
timeout.

The benchmark owns a macro task alongside the 200 ms observation loop. It continues to
sample images and request new strategy during macro execution. A valid new macro replaces
the active one; scene transitions interrupt scene-dependent execution; completion or
interruption returns execution to CPU actions. CPU proposals suppressed by a macro have
their pending outcome discarded so visual change is not credited to an action that did
not run. The agent records macro generation, acceptance, completion, interruption,
rejection, duration, active gameplay fraction, and CPU fallback counts in `macros.jsonl`
and result summaries.

V4 additionally validates source age using the current monotonic clock at arbitration
and execution, and records a per-episode scene generation on strategic requests.
Coordinate-bearing programs are limited to one second of source age and tied to that
scene; key-only strategic programs may remain valid for up to 30 seconds. Guidance trace
fields show whether it actually changed the chosen candidate or trial duration.
Provider-specific codecs still map the shared JSON response to the existing
computer-use contract; the DSL compiler and execution semantics are provider-neutral.

## V4.1 macro-first control semantics

V4 retains its strategic response contract. `--hybrid-response-mode macro-first`
selects V4.1's explicit contract: a response must choose `mode: macro` with a non-empty
program or `mode: cpu` with a reason and no program; both modes include the same
structured strategic guidance. The computer-use action is an inert wait. Malformed
notes, provider failures, expired proposals and unusable programs leave the CPU controller
active and have separate counters.

The GGA control descriptions map to game-specific input semantics: Blarglike arrows are
discrete presses and `R` is a lifecycle/restart key; Off Line arrows are continuous and
Space is a lifecycle key; Cavebots preserves documented mouse controls plus keyboard
scroll/build semantics; Asteroid Capitalist uses continuous movement and mouse
aiming/firing. Lifecycle keys stay available to model programs but are excluded from the
ordinary CPU action pool. Macro `tap KEY COUNT` uses a default 200 ms key-down to next
key-down cadence (50 ms pressed plus 150 ms released), counts release gaps toward the
five-second horizon, and accepts an explicit interval override via
`--discrete-key-interval-ms`.

The V4.1 benchmark and seeded Blarglike control diagnostic are recorded in
[`docs/experiments/V4.1.md`](experiments/V4.1.md). The diagnostic's evaluator score,
health and move count remain in evaluator-side files and never reach the agent.

## V5 temporal memory and structured strategy

V5 keeps the same `HybridHarness`, `AdaptiveExplorer`, proposal arbitration and single
`ActionExecutor` path. `TemporalVisualMemory` observes each 200 ms decision, maintains a
bounded recent window plus scene/novelty representatives, and sends at most six selected
images per request including the current screenshot (up to five historical images). It
marks each strategy-request source as strategically relevant; selection retains relevant
screens alongside recent frames and temporally spaced representatives. It uses persistent archived
observation images so VLM scratch-history cleanup cannot invalidate memory paths. Recent
actual executor input events, action outcomes, perceptual frame changes, scene changes,
and macro completion/interruption reasons form a bounded action-effect history.
Repeated visually stagnant effects demote matching CPU action candidates.

Episode-local strategic state retains objective, sub-objective, visible progress evidence,
mechanics, landmarks, confidence/provenance, last action assessment, and the previous
intended program. The next request receives this state together with historical screenshots,
actual executed inputs/effects, prior guidance, public instructions, and current timing.
All memory clears on episode activation. Evaluator state and trusted score readers remain
outside these types and paths.

`--hybrid-response-mode v5-structured` uses the dedicated `gameplay_response` function
contract. GPT through Codex CLI receives its strict JSON Schema via the CLI's
`--output-schema`, and OpenAI-compatible function-call profiles receive the same schema.
Provider decoders also extract the provider-neutral response from Qwen-style tool-call
text; deterministic shared validation checks field sets, mode, confidence, program source,
freshness request and applicability. The gameplay action is an inert `wait`, never a JSON
container in `note`. V3 strategic and V4.1 macro-first modes remain selectable.

V5 context limits are configurable through the existing VLM history settings, with V5
reserving image selection for temporal memory. Selected screenshot bytes, image count,
context text size, response validity, objective continuations, model usage, and actual
input effects are included in episode traces and run metrics. The 30-second strategic
source-age ceiling remains bounded by tighter coordinate freshness and scene checks.
See [`docs/experiments/V5.md`](experiments/V5.md) for live validation and the standard
benchmark record.

## V5.1 correctness and execution lifecycle

V5.1 selects the `v5.1-structured` response contract. Its guidance references stable
candidate IDs from the originating request; exact ID validation prevents unsupported
actions, and the existing CPU UCB selector applies preferences, penalties and the
recommended trial duration. V5 and earlier contracts remain versioned.

The benchmark assigns an execution ID before dispatch and records state transitions
(`scheduled`, `running`, `completed`, `cancelled`, `failed`) with originating observation,
controller, candidate and actual input events. `TemporalVisualMemory` only attributes
effects to dispatched inputs and shares one serializer for recent and historical context.
Contextual action-effect penalties apply only to comparable episode/scene/visual context
and successful evidence clears the matching penalty.

Strategic updates remain inside the proposal until episode, provenance, freshness, scene
and applicability checks pass. Applicability conditions are deterministic and checked at
macro arbitration and execution. A positive source age receives a bounded inference-time
allowance, never above 30 seconds; explicit zero remains immediate expiry. Expiration of
already accepted guidance does not mark the originating proposal rejected a second time.
Unique request, proposal and macro IDs are reconciled to terminal events in run metrics.

`MacroExecutor` treats its configured horizon timer as a normal terminal condition and
releases held inputs in all outcomes. Its event distinguishes horizon completion from
source completion and actual execution failure. This prevents a `wait 5000` program's
expected cancellation at the five-second limit from inflating execution error counts.
V5.1 capabilities are independently configurable through the `--v51-*` flags; the
named profile enables all corrections. See
[`docs/experiments/V5.1.md`](experiments/V5.1.md) for regression evidence and measured
results.

## V6 generated closed-loop controllers

V6 adds `controller` as a fourth VLM response mode beside autonomous CPU, strategic CPU
guidance and open-loop macro. The V6 schema stages controller source and applicability
inside a proposal. The harness validates the source, creates an isolated runtime and
smoke-processes a public screenshot before activation. Stale, cross-episode, scene-invalid
or failed proposals leave CPU exploration available. An active controller receives a
fresh screenshot and actual recent execution outcomes every decision; it can emit at most
one validated keyboard/mouse action, an existing five-second macro, or an explicit
handoff. The model remains asynchronous and can replace or interrupt a controller while
the CPU explorer and browser timing grid continue.

`IsolatedControllerRuntime` uses one persistent Docker container per active controller.
The worker has no network, a read-only root filesystem, a read-only bind-mounted runner,
64 MB noexec tmpfs, an unprivileged UID, all Linux capabilities dropped, a 2 CPU quota,
1 GB memory limit and 16-process limit. Controller decisions have a 150 ms deadline;
controllers are capped at 120 seconds. Only the JSON-lines protocol, public game brief,
controls, viewport, screenshots, public timing and actual input outcomes cross the
boundary. The controller process never receives evaluator state or browser handles.
Its output is revalidated against public controls and viewport dimensions before the
existing `ActionExecutor` can dispatch it. Timeouts terminate the runtime and request
CPU fallback. The controller API is `gca.controller.v1`; see
[`harnesses/generated_controller.py`](../harnesses/generated_controller.py) and
[`harnesses/generated_controller_worker.py`](../harnesses/generated_controller_worker.py).

Verified reward attribution is enabled for V5.1 and V6 structured profiles. The default
CPU explorer retains its historical visual-learning behavior so V2 experiments remain
reproducible. The benchmark separates controller ownership time, active input time and
waiting time, and records generated source, activation/termination events, decision
latency, handoff reason and attribution IDs in run artifacts. See
[`docs/experiments/V6.md`](experiments/V6.md) for host-specific isolation limitations
and the measured validation/benchmark results.

V6.1 stages replacement controllers without transferring ownership early: the active
controller remains authoritative until a fresh live runtime initializes successfully.
Validation runs in a separate disposable process. Termination revokes authority and
releases input immediately; bounded process/container cleanup runs asynchronously. The
runner computes controller time from the actual next 200 ms boundary, and action
validation is centralized across CPU, model, macro and generated-controller sources.
Held-input transitions consult executor state and ownership rather than replay history.
Coordinate-sensitive programs are checked against their relevant current screenshot
region. Assessment continues during controller ownership, while CPU action selection stays
suppressed. See [`docs/experiments/V6.1.md`](experiments/V6.1.md) for regression scope,
the pinned NumPy/OpenCV runtime dependencies and deployment caveats.

V6.4 keeps native Qwen computer-use output and structured strategic output as distinct
protocols. `V6.4-4B-Native` uses the upstream Game2Player `<tool_call>` format; the
compact structured profile uses a candidate-constrained JSON schema with an objective,
preferred/ineffective CPU candidate IDs and an optional action macro. Both are decoded
into the existing provider-neutral proposal and arbitrate through the same CPU explorer
and `ActionExecutor`. Structured schemas are cached by contract version and candidate
vocabulary. Final executable plans are selected after ownership arbitration, so a newly
activated or running generated controller suppresses competing CPU/model actions. Docker
cleanup verifies container absence independently of the Docker CLI's exit state. See
[`docs/experiments/V6.4.md`](experiments/V6.4.md) for exact resolved profiles and live
compatibility results.

V6.5 adds a shared bounded asynchronous trace writer to automated V0 and GGA benchmark
episodes. Each event carries stable identity, UTC/monotonic time, episode context and
correlation identifiers. Existing JSONL artifacts remain available; trace events are
incrementally persisted and accompanied by model request/response JSONL, screenshot
aliases, lifecycle records, a Markdown diagnostic report and a self-contained local
timeline viewer. Image bytes are redacted from request payloads and referenced by
ordered screenshot paths. The viewer can reconstruct older runs from their legacy
artifacts and marks missing historical telemetry rather than inferring it. See
[`docs/experiments/V6.5.md`](experiments/V6.5.md) for schema, smoke overhead and limits.

V6.6 runs the read-only FastAPI/SSE dashboard as a process separate from gameplay. Its
discovery layer groups episode traces under run directories, polls appended JSONL bytes
without consuming partial records, deduplicates by event ID and orders API pages by
trace sequence. The memory window is bounded; every SSE connection owns a byte-offset
cursor so late out-of-order appends and simultaneous browsers do not lose events.
Reconnects resume after the last complete record, and historical requests page by
sequence. The API confines screenshot paths to
their episode directories. Event lists and live streams omit large prompt/response and
controller-source fields; selecting an event loads those fields and correlated events
on demand. Legacy episodes use the same interface with reconstructed labels. The server
binds to loopback by default, and it never reads evaluator `states.jsonl` for live
agent context. See [`docs/experiments/V6.6.md`](experiments/V6.6.md).

## V7 event-driven strategic coaching

V7 adds an episode-local strategic event detector and trial lifecycle around the shared
hybrid harness. Episode start, scene transitions, stagnation, repeated candidate loops,
mechanic evidence, controller handoff/failure, visible progress and periodic review are
prioritized, deduplicated and coalesced while one asynchronous inference is active. A
10-second minimum request cooldown and 60-second periodic interval are configurable;
the CPU explorer and browser executor continue on the established 200 ms grid.

The provider-neutral coaching contract returns an objective, a continue/adjust/replace/
explore decision, candidate-constrained preferred and ineffective actions, candidate
combinations, a trial horizon, observable outcomes, reassessment conditions and
confidence/provenance-bearing mechanic updates. It can return an optional DSL macro or a
V6-compatible generated controller. Validated updates are staged until proposal
freshness and scene checks pass. Persistent mechanic facts merge by confidence and
provenance; scene-specific strategy state is separate. Strategy trials consume only
verified execution outcomes. Visual movement is recorded separately from objective
progress, which requires explicit evidence from the visual assessor.

The V7 context builder uses the current screenshot, up to four selected historical
screenshots, recent actual execution effects, pending trigger events and a bounded
strategic summary. The configured default is a 32,768-token approximate total context
budget with separate text caps; model usage and context assembly time are recorded.
V7's local benchmark profile is `game2player-4b` through SGLang, thinking off, 1,024
output tokens, and the observed 65,536-token server capacity. Earlier response modes
remain selectable and retain their existing parsing/arbitration paths. See
[`docs/experiments/V7.md`](experiments/V7.md) for live smoke evidence, benchmark results
and known event-signal limitations.

## ABTI post-benchmark analysis

`tools.abti` retains the standard four-game GGA benchmark runner and reads its
configuration, score results, native traces and historical JSONL artifacts. A compact
15-check deterministic pass validates benchmark configuration/coverage/scoring,
trace integrity/persistence, latency, missed boundaries, execution/inference failures,
lifecycle reconciliation and input ownership. One read-only Codex investigation then
inspects the original traces, screenshots, recordings, prompts/responses, references,
source code and F1–F9 reference design. ABTI writes the benchmark, trace-analysis and
improvement reports beside the run artifacts and to `abti/<run-id>/`. It preserves the
historical benchmark data and does not expose evaluator values to the gameplay agent.
See [`docs/trace-analysis/ABTI.md`](trace-analysis/ABTI.md).

## V7.1 typed macro contract

V7 remains on its historical free-text DSL response path. V7.1 introduces the separate
`v7.1-coaching` response mode and `gca-v7.1-coaching-v1` schema. The shared command
specification in `harnesses/macros.py` generates the runtime-bounded JSON schema,
validation rules and coaching reference for `tap`, `hold`, `click`, `move`, `drag` and
`wait`. `compile_typed_macro` lowers validated commands to the existing canonical
`CompiledActionProgram`; millisecond inputs become seconds only at that boundary.
The V7 DSL normalizer and generated-controller `macro_source` remain available.

The hybrid harness validates strategic guidance independently from the macro. An
invalid macro retains applicable guidance, emits validation or compilation telemetry,
and leaves execution with the existing CPU/controller arbitration. The next request
includes a bounded list of recent macro failures. `ActionExecutor` remains the single
browser-input authority and retains cleanup on completion and interruption. Codex
strict output rejected a literal quote as a keyboard enum value; the shared schema
conservatively excludes quote, backslash and control-character key strings. These
remain valid only through pre-existing non-typed paths. See
[`docs/experiments/V7.1.md`](experiments/V7.1.md) for backend validation, historical
failure replay and standard benchmark status.

## V9 official GGA runtime and shared agent adapter

V9 makes the pinned Kaggle GGA runtime the default execution authority for local
ABTI runs and the future Kaggle path. `tools.gga_runtime` resolves the official
checkout at `official_kaggle_gga/` or `GCA_GGA_RUNTIME_PATH`, verifies the clean
harness revision/API against `catalog/gga_runtime.json`, and imports the actual
`gga.protocol` types and validator. The large competition checkout and bundled
game assets remain local and are ignored by Git.

`agents.gga_adapter.Agent.step(obs, tools)` is the shared synchronous entry point.
It maps official API 1.3 observations into GCA `HarnessObservation`, constructs a
game context from the public description, controls, viewport and tools, and runs
the asynchronous harness on a persistent event loop. It validates translated
keyboard/mouse actions with the official protocol and returns official GGA
`Action` objects. The official runner owns browser lifecycle, screenshot timing,
lockstep scheduling, input state, action-program execution and scoring. The
adapter excludes evaluator-only fields from GCA context and stores GCA trace events
under the official episode artifact tree.

Routing defaults to `gca-only`. Optional `submission` routing lazily loads the
four specialist solvers retained from `docs/gga-starter.ipynb` for their published
game IDs and uses GCA for other games. Local ABTI uses `python -m gga.runner`
from the pinned checkout. `--runtime legacy` temporarily selects the previous
GCA-owned browser runner for migration comparisons. The official runtime's game
clock and action programs differ from historical V1–V8.8.9 measurements; runtime
identity is recorded for new runs, and cross-runtime comparisons are contextual.

Protocol and adapter tests use the checked-out official implementation. Gameplay
scores, browser startup, model/backend behavior, runtime latency and Kaggle Python
packaging remain unvalidated until an authorized official-runtime game run.
