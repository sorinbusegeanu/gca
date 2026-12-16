# GCA Development Roadmap — Revision 2.76

**Revision date:** 2026-12-16
**Status:** Authoritative development roadmap  
**Supersedes:** Revision 2.0 and revision 1.0; prior revisions are preserved in `roadmap-revision-1.0.md` and Git history.

## Revision history

| Revision | Date | Change |
|---|---|---|
| 2.76 | 2026-12-16 | Registers opt-in V10.2.82 standalone and CPU-assisted lifecycle-ownership profiles. Both Lumine modes keep CPU ownership until VisualLifecycleManager confirms active gameplay; startup, uncertain and terminal states continue CPU assessment/action discovery. Lifecycle transitions release gameplay inputs and invalidate pending Lumine decisions, while dispatch feedback remains subject to physical confirmation and bounded retries. The V10.2.80 Asteroid screenshot exposed the underlying cause: standalone Lumine had lifecycle disabled, and its visible Play control lacked Settings/Credits context. Generic OCR now recognizes a visible Play control with public-style movement/aim instructions and extracts its localized coordinates. Screenshot regression and focused tests added; 60-second Asteroid validation pending. V10.2.60 remains the overall default. |
| 2.75 | 2026-12-16 | Registers opt-in V10.2.81-lumine2-cpu-grounded-recovery. CPU recovery now binds intentional waits to the source observation and confirmed empty input state, counts only objective or explicit action-effect progress, selects the highest-ranked grounded candidate, validates mouse coordinates against current targets, retains ownership while the triggering failure remains unresolved, and includes individual-slice mouse direction in ineffective-action signatures. Targeted CPU and adapter regressions added; performance and ABTI remain unvalidated. V10.2.60 remains the overall default. |
| 2.74 | 2026-12-16 | Registers V10.2.80 standalone and CPU-assisted history-recovery profiles. Diagnosed HTTP 409 responses after reasoning compaction as an expired decode checkpoint for the latest action correction. The client delays feedback for the latest submitted observation until a successful indexed turn advances server state; it then resubmits the actual action as an older screenshot/action pair. An explicit expired-checkpoint response also defers the affected correction. Focused regressions pass; the 30-second Asteroid smoke completed with 60 inference attempts and zero 409 responses, but scored zero. Gameplay improvement and ABTI remain unvalidated. V10.2.60 remains the overall default. |
| 2.73 | 2026-12-16 | Registers V10.2.79 standalone and CPU-assisted history-sync profiles. Execution history now prunes server-confirmed action entries and screenshots, sends correction-only records for known observations, and includes screenshots for unseen intermediate frames. Failed requests retain pending entries; successful HTTP responses are the available server receipt because this API exposes no request idempotency key. CPU recovery signatures retain direction, approximate target and interaction intent; intentional waits gate both triggers; all recovery exits apply cooldown; cached candidates are observation/lifecycle scoped. Focused tests pass; gameplay validation and ABTI remain pending. V10.2.60 remains the overall default. |
| 2.72 | 2026-12-16 | Registers opt-in V10.2.78-lumine2-cpu-recovery. Recovery groups ineffective Lumine actions by control intent, counts only fresh action-correlated visual or objective progress, and supports prolonged unproductive inactivity. CPU takeover requires a current screenshot-grounded native alternative validated against public controls and relevant visual targets; intentional waiting and productive gameplay retain Lumine ownership. Focused tests pass; matched gameplay validation and ABTI remain pending. V10.2.60 remains the overall default. |
| 2.71 | 2026-12-16 | Registers opt-in V10.2.77 standalone and CPU-assisted Lumine execution-history profiles. Every GGA screenshot receives an episode-local index; confirmed six-slice action feedback and screenshot pairs accumulate across CPU ownership and pending inference, and only successfully returned requests advance submission state. Focused regression coverage added; gameplay score remains unvalidated pending matched benchmarks and ABTI. V10.2.60 remains the overall default. |
| 2.70 | 2026-12-16 | Registers V10.2.76-lumine2-cpu-verified-recovery. Visual stagnation now prompts assessment only; active-game CPU recovery requires repeated observed failure of a dispatched non-wait Lumine action and a current visually grounded alternative supported by public mechanics. Intentional waits and visually stable gameplay preserve Lumine ownership; recovery returns when progress is observed or justification expires. Regression tests added; four-game 300-second seed-67 benchmark against V10.2.75 pending. V10.2.60 remains the overall default. |
| 2.69 | 2026-12-16 | Registers V10.2.75-lumine2-cpu-arbitration. The CPU-assisted policy generates observation-grounded candidates and arbitrates title/menu, terminal, recovery, repeated-ineffective, empty/unavailable Lumine, and normal gameplay ownership while preserving the Lumine session. Regression tests added; four-game 300-second seed-67 comparison against V10.2.74 pending. V10.2.60 remains the overall default. |
| 2.68 | 2026-12-15 | Records the V9 offline Lumine2 Kaggle deployment validated on the RTX PRO 6000 Blackwell: offline dependencies installed, SASH loaded the Lumine2-EN input, the requested server configuration passed `/health`, and the official GGA adapter returned a protocol-valid physical key action and completed an episode transition/session reset. Kernel version 7 is serving the official inference interface. Competition submission 59938567 is pending scoring; gameplay score remains unvalidated until episodes complete. V10.2.60 remains the overall default. |
| 2.67 | 2026-12-15 | Registers matched V10.2.73-lumine2-force15 and V10.2.74-lumine2-cpu-force15 benchmark profiles. The Lumine2-EN server is restarted with only `force_thinking_steps` changed from 20 to 15; run both four-game 300-second seed-67 benchmarks and compare against the completed 20-step standalone and CPU runs. Results pending. V10.2.60 remains the overall default. |
| 2.66 | 2026-12-15 | Adds V10.2.72-lumine2-cpu to fix the CPU lifecycle monitor assuming `LifecycleDecision.transition` is a mapping when the runtime returns a string. The initial CPU comparison exposed the defect in Off Line; the targeted regression and 250 focused tests pass. The corrected four-game 300-second seed-67 suite completed at aggregate normalized 0.078360 with 4/4 coverage and zero execution errors. ABTI completed with limited investigation status (19/51 supported); long inter-dispatch gaps and lifecycle uncertainty remain unresolved findings. Compared with standalone V10.2.71, the aggregate is lower by 0.065289, with mixed per-game results. V10.2.60 remains the overall default. |
| 2.65 | 2026-12-15 | Advances the standalone dynamic Lumine prompt profile to V10.2.71-lumine2. Adds explicit mapping from resized-image mouse deltas to native viewport movement, public click controls to button action slices, and title-screen initialization; avoids duplicating the public description as objective text. Fixes null previous-execution handling exposed by the first smoke. Focused tests pass. The 30-second Asteroid smoke entered gameplay at 25.8s; the four-game 300-second seed-67 benchmark completed at aggregate normalized 0.143648 (4/4 scores). ABTI completed with limited investigation status: 19/51 checks supported, with long dispatch gaps and visual assessment evidence gaps unresolved. Score improvement is unvalidated against prior runs with different server settings. V10.2.60 remains the overall default. |
| 2.64 | 2026-12-15 | Adds the opt-in V10.2.70-lumine2-cpu mode. Lumine remains the gameplay policy; existing CPU lifecycle recognition, initialization, restart, visual inactivity monitoring and recovery are available through exclusive ownership handoffs. Benchmark CLI, ABTI capability health and Kaggle configuration support both Lumine modes. Focused regression tests pass; no gameplay benchmark was run and score impact is unvalidated. V10.2.60 remains the overall default. |
| 2.63 | 2026-12-15 | Advances the opt-in Lumine profile to V10.2.69-lumine2 for optional observation image/timing fields in official GGA trace fixtures. Focused packaging, Lumine adapter, and GGA adapter tests pass. No gameplay benchmark was run; V10.2.60 remains the overall default. |
| 2.62 | 2026-12-15 | Implements the opt-in V9 standalone Lumine2 Kaggle deployment package and notebook. The source bundle records the current SASH working tree, pinned CPython 3.13/CUDA 13.0 wheels and compiler, and separately staged Lumine2-EN model input. GGA API smoke and bundle tests are implemented; RTX PRO 6000 execution, Kaggle input publication and competition-run dispatch remain pending. Historical gameplay results and the active V10.2.68-lumine2 profile are unchanged. |
| 2.61 | 2026-12-15 | Advances the opt-in Lumine profile to V10.2.68-lumine2. Removes the runtime dependency on per-game prompt files by composing one stable episode prompt from public GGA metadata, with visual-inference fallback for missing fields. Preserves the official English mode templates and adds trace-backed ABTI health for prompt composition. Focused tests and four-game 60-second ABTI validation completed; dynamic prompt composition passed in all four episodes. Scores are recorded with differing server settings, so gameplay improvement is unvalidated. V10.2.60 remains the overall GCA default. |
| 2.60 | 2026-12-15 | Advances the opt-in Lumine profile to V10.2.67-lumine2. Fixes ABTI CLI forwarding so an unset `--lumine2-instruction` is omitted and the new per-game objective is selected. Registers the four-game 60-second seed-67 prompt evaluation; score and nonzero-action rates remain pending run completion. The V10.2.60 default and historical rows remain unchanged. |
| 2.59 | 2026-12-15 | Advances the opt-in Lumine profile to V10.2.66-lumine2. Replaces runtime-generated game prompt text with four static English practice-game prompts based on the official Cyberpunk 2077 prompt body, composes each with byte-identical official Instant or Adaptive Thinking templates, and supplies a concrete objective per game ID. Adds prompt selection, content and version regressions. Gameplay performance is unvalidated; V10.2.60 remains the default and historical results are unchanged. |
| 2.58 | 2026-12-15 | Adds V10.2.65-lumine2 screenshot-path optimization: profile-only current-image observation delivery over a per-run official-runtime overlay, direct in-memory JPEG handling, no hybrid/history preprocessing, async frame-associated ABTI screenshot persistence, and separated observation, frame-age, image-preparation, and persistence metrics. The matched 60-second benchmark is blocked because the configured Lumine endpoint is not listening; no score claim is made. V10.2.60 remains the default; historical results are unchanged. |
| 2.57 | 2026-12-15 | Advances the standalone Lumine correction profile to V10.2.64-lumine2. Adds pre-episode server readiness checks, official key and reasoning-context semantics, sequential observation indices, screenshot-to-viewport mouse mapping, validated wheel dispatch, async sequential inference, attempt-level response/timing evidence, Lumine-aware ABTI selectors, and completed sequence accounting. A 60-second Blarglike run scored 0.0; gameplay performance remains unvalidated as an improvement. V10.2.60 remains the default; historical results are unchanged. |
| 2.56 | 2026-12-15 | Advances the opt-in Lumine profile to V10.2.63-lumine2. Official-runner result aggregation now reads Lumine call and latency counters from persisted agent metrics when generic model events are absent; unreported token usage remains N/A. The retained V10.2.62 run confirms 133 recorded calls where the prior summary said zero. V10.2.60 remains the default; historical results are unchanged. |
| 2.55 | 2026-12-15 | Advances the opt-in Lumine profile to V10.2.62-lumine2. System prompts are constructed once per episode from the official game/mode structure; prompt-changing startup and empty-action retries are removed; image preprocessing and action parsing follow the official client. Functional tests pass; gameplay performance remains unvalidated. V10.2.60 remains the default and historical benchmark records are unchanged. |
| 2.54 | 2026-12-14 | Registers the opt-in V10.2.61-lumine2 standalone Lumine 2 GGA profile. It uses the official Lumine request/session protocol, public prompt inputs, validated six-slice 33 ms action translation and episode session resets; gameplay performance remains unvalidated pending the focused Blarglike run. The V10.2.60 default profile and historical results remain unchanged. |
| 2.53 | 2026-12-09 | Advances the active patch profile to V10.2.60. Native behavior plans now support priority selection and completion-driven sequential execution, including interruption/resumption by higher-priority applicable steps. Plan and behavior conditions can consume fresh spatial relations from tracked entities: distance, offsets, direction, alignment and relative velocity with bounded comparison operators/thresholds. Strategic schema, validation and prompts expose these forms; the CPU candidate selector carries sequence state and bounded plan priority. Regression tests cover progression, failure, interruption/resumption, stale spatial evidence, comparison measures and candidate integration. Gameplay performance is unvalidated. |
| 2.52 | 2026-12-09 | Advances the active patch profile to V10.2.59. Failure signals now route to focused corrective reassessment, with correction outcomes tracked against subsequent evidence. A bounded, per-game store carries validated entity definitions, confirmed mechanics, contextual action effectiveness, productive behaviors/strategies and correction outcomes across episodes; loaded knowledge remains provisional until current observations or action effects corroborate it. Evaluator-derived data is excluded. Functional tests pass; gameplay performance is unvalidated. |
| 2.51 | 2026-12-09 | Advances the active patch profile to V10.2.58 and removes model-generated executable Python controllers and Docker execution from the active runtime. Strategic plans now compose validated native behaviors; V10 spatial capabilities are retained as reusable declarative perception, spatial relations and behavior execution. Historical profiles and experiment records remain unchanged. Gameplay performance is unvalidated. |
| 2.50 | 2026-12-09 | Advances the default patch profile to V10.2.57. ABTI now reports player-position availability across all spatial observations and active-gameplay observations, and classifies sparse localization as degraded even when the final snapshot has a valid position. Historical V10.2.39 evidence shows indicator discovery completed after the 60-second episode; V10.2.56 produced 410 valid measurements and 31 applied reward updates. V10.2.56 matched the V10.2.54 raw score while improving overall position availability from 26/296 to 50/296; sustained active-gameplay localization remains inadequate. |
| 2.49 | 2026-12-09 | Advances the default patch profile to V10.2.56. Preserves a recent confirmed spatial player identity against weaker provisional candidates while withholding stale coordinates; records tactical recommendation influence from matching final arbitration; accepts ABTI `path:function` source references. Deterministic regressions reproduce the V10.2.54 identity loss and stale tactical metric. Gameplay validation pending. |
| 2.48 | 2026-12-09 | Advances the default patch profile to V10.2.55. ABTI now accepts namespaced deterministic finding IDs such as `game:check_name` and maps them to portable escaped artifact paths, fixing classification failure during V10.2.54 analysis. V10.2.54 gameplay still had sparse player localization (26/296 spatial observations); this remains an open G2 defect pending root cause and matched validation. |
| 2.47 | 2026-12-09 | Advances the default patch profile to V10.2.54. Source-grounded template regions are retained when normalized box rounding produces a small overflow beyond the search region; the search expands only within bounded per-edge pixel and area-ratio limits. V10.2.53 showed the player template was rejected for an 8-pixel mismatch; V10.2.54 validated the player signature but localization remained sparse. |
| 2.46 | 2026-12-09 | Advances the default patch profile to V10.2.53 while preserving V10.2.52's tactical parser correction. V10.2.50 demonstrated that compact indicators can register and produce measurements; V10.2.53 additionally removes schema-only attribution fields before strict parsing and matches precise `action:key` constraints to physical dispatches. Attribution and learning remain pending V10.2.53 live verification. |
| 2.45 | 2026-12-09 | Advances the default patch profile to V10.2.52. Tactical structured action responses with a valid action and expected effect can recover a missing behavior label from the action description; other response kinds retain strict validation. Kaggle v26 Qwen preflight evidence exposed this parser compatibility failure. Gameplay impact remains unvalidated. |
| 2.44 | 2026-12-09 | Advances the default patch profile to V10.2.51. Accepts compact progress-indicator attribution metadata through the strict runtime contract and matches discovered canonical action kinds to exact dispatched actions, enabling evidence-based reward attribution. V10.2.50 validated indicator registration and measurement but did not run with the canonical matching correction. |
| 2.43 | 2026-12-09 | Registers V10.2.50 to move compact discovery attribution fields into runtime extraction parameters so objective indicators from entity discovery register. V10.2.50 Blarglike run registered three indicators and recorded 248 measurements and three positive changes; reward attribution remained zero and was traced to unsupported canonical action-kind matching. |
| 2.42 | 2026-12-09 | Advances the default patch profile to V10.2.49. Recognizes the observed 'Press Any Key to Begin!' title objective and retires it when the validated initial objective arrives after active gameplay is already confirmed. V10.2.48 Blarglike evidence showed stale start-objective behavior despite active gameplay; matched V10.2.49 validation pending. |
| 2.41 | 2026-12-09 | Advances the default patch profile to V10.2.48. Retains conservative player localization and unambiguous reward attribution; aligns the V8.1b response/parser situation limits; and applies cardinal input adaptation to follow-target, intercept-target, follow-path and maintain-position with discrete controls. V10.2.47 scored raw 2 / normalized 0.001110 on Blarglike (seed 67, 60 seconds); objective reads and strategic response parse were valid, but selected behavior and score benefit remain unverified. |
| 2.40 | 2026-12-09 | Advances the default patch profile to V10.2.47. Retains conservative current player localization and unambiguous objective-reward grouping, limits follow-target movement to one documented discrete key per action, and aligns minimal coaching's downstream situation parser with its 50-word schema contract. V10.2.47 scored raw 2 / normalized 0.001110 on Blarglike (seed 67, 60 seconds); objective reads and strategic response parse were valid, but selected behavior and score benefit remain unverified. |
| 2.39 | 2026-12-09 | Advances the default patch profile to V10.2.46. Groups reward evidence across changing context keys only when episode/scene, stable candidate, and exact dispatched action remain unambiguous; stores the learning context from the latest dispatch and preserves all contributing contexts. V10.2.44 exposed repeated battery changes with no learning attribution; matched validation pending. |
| 2.38 | 2026-12-09 | Registers V10.2.45 to prevent historical identity scores for absent tracks from being reported as current localization. Current player identity is selected only from a present fresh track or the existing bounded occlusion prediction; stale identity remains available only for reassociation. Deterministic regression coverage added; matched gameplay validation pending. |
| 2.37 | 2026-12-09 | Advances the default patch profile to V10.2.44 after V10.2.43 recorded 103 valid objective indicator measurements but zero action-attributed events. Matches the discovered `arrow_key_step` semantic to confirmed directional key dispatches; matched validation pending. |
| 2.36 | 2026-12-09 | Advances the default patch profile to V10.2.43. Applies OCR-independent regional indicator measurements after confirmed active-state recognition, matches generic movement indicator semantics to directional physical actions, and preserves player identity across input-motion-verified track reassociation. Matched Blarglike validation pending. |
| 2.35 | 2026-12-09 | Advances the default patch profile to V10.2.42. Prioritizes bounded fresh player-template work, corrects lifecycle-entry objective wording and stale coaching-goal replacement, and requires action semantics for compact action-attributed objective indicators. Matched Blarglike validation pending. |
| 2.34 | 2026-12-09 | Advances the current patch profile to V10.2.41. Preserves valid progress-indicator definitions from entity discovery through commit, and keeps lifecycle recovery-macro ownership alive through bounded execution and its terminal outcome. V10.2.40 diagnostic run 20261209_0550 exposed both defects; matched V10.2.41 validation is pending. |
| 2.33 | 2026-12-09 | Advances the current patch profile to V10.2.40. Adds screenshot-grounded progress indicators to compact objective/entity discovery, prioritizes player-template work within the bounded detector schedule, avoids a redundant objective-model request after locally verified lifecycle-entry completion, and accepts fresh same-state lifecycle evidence for recovery arbitration. Matched Blarglike validation is pending. |
| 2.32 | 2026-12-09 | Advances the current patch profile to V10.2.39. Corrects lifecycle-entry objective completion when the initial model arrives after gameplay is already active; retains grounded player position through brief same-scene visual occlusion; permits conservative reward attribution across repeated trials only for one stable candidate/context/target. Matched 60-second Blarglike diagnostics did not show a score gain for V10.2.38; V10.2.39 scored raw 3 / normalized 0.002220 in one exploratory episode, which is not sufficient evidence of improvement. |
| 2.31 | 2026-12-08 | Advances the active patch profile to V10.2.31 after V10.2.30 matched the Blarglike baseline and retained no successful semantic player-template searches; bounds global player matching cost while preserving conservative identity validation. Two matched Blarglike diagnostics demonstrate repeatable player identity/position outputs; the second score matches the V10.2.29/V10.2.30 baseline. |
| 2.30 | 2026-12-08 | Registers V10.2.30 for conservative source-grounded player reacquisition after a detector seed becomes stale, adds spatial identity evidence to traces and G2 summaries, and records matched Blarglike validation. |
| 2.29 | 2026-12-08 | Registers V10.2.29 to ensure the official GGA adapter applies the compact, low-effort initial objective request while retaining medium effort for subsequent strategic requests. Records the focused validation and score limitation. |
| 2.28 | 2026-12-08 | Records V10.2.27 player-position provenance and track-reassociation fixes, prioritizes terminal-banner OCR, and makes V10.2.27 the default benchmark profile. |
| 2.27 | 2026-12-08 | Records V10.2.26 tactical arbitration correction: repeated fresh preferred advice interrupts a different active CPU trial; keeps lifecycle ownership and advisory recommendations authoritative. |
| 1.0 | Date not recorded | Historical version sequence and recorded V0–V8.1 results; preserved verbatim. |
| 2.0 | 2026-12-02 | Restores staged V8.2–V8.8 work, moves reusable visual modelling to V9 and the mechanics/controller library to V10, assigns measurable gates, and aligns ABTI issue classification. |
| 2.1 | 2026-12-03 | Makes V8.3 canonical; combines contextual action learning and active mechanics discovery, consolidates V8.4/V8.5 scope, and renames V9–V11 around spatial modelling, persistent skills and policy optimization. |
| 2.2 | 2026-12-03 | Makes V8.4 canonical and records the deterministic implementation of objective-oriented sustained execution and reactive visual behaviours; preserves V8.3 as a historical milestone. |
| 2.3 | 2026-12-03 | Makes V8.5 canonical; enables strategy reassessment, intermediate objective selection and contextual execution-mechanism recommendations in the default coaching profile. |
| 2.4 | 2026-12-03 | Adds V8.6 real-time event-driven visual processing, bounded continuous frame capture, shared dual representations and independent preprocessing; makes V8.6 canonical. |
| 2.5 | 2026-12-03 | Adds V8.6.1 corrections for immutable frame consistency, RAM-first observations, asynchronous screenshot archival, periodic fallback preprocessing and independent visual consumers. |
| 2.6 | 2026-12-03 | Adds V8.6.2 corrections for asynchronous archive fallback, source-frame evidence consistency, fresh entity snapshots and worker reuse across sequential games. |
| 2.7 | 2026-12-03 | Adds V8.7 fast tactical VLM and dual-model arbitration, with independent local inference, source-frame recommendations and CPU fallback; makes V8.7 canonical. |
| 2.8 | 2026-12-03 | Adds lean/diagnostic benchmark artifact profiles, RAM-first gameplay screenshots, selective asynchronous visual evidence and compact authoritative traces; makes V8.8 canonical. |
| 2.9 | 2026-12-03 | Corrects tactical endpoint fallback, image ownership, request deduplication and lean trace retention; makes V8.8.1 canonical. |
| 2.10 | 2026-12-03 | Corrects tactical objective context, RAM screenshot ownership, physical dispatch accounting, inference lifecycle and prioritized evidence; makes V8.8.2 canonical. |
| 2.11 | 2026-12-03 | Corrects objective/reward discovery starvation, lifecycle evidence freshness, rejection onset attribution and ABTI reporting; validates the local Qwen/SGLang multimodal configuration and makes V8.8.3 canonical. |
| 2.12 | 2026-12-03 | Corrects rejection source-frame attribution, objective discovery retry/reset behavior, tactical model identity readiness, lifecycle HUD arbitration, repeated-run scoring and ABTI raw-evidence/visual-throughput reporting; makes V8.8.4 canonical. |
| 2.13 | 2026-12-03 | Verifies lifecycle transitions against evidence capture times, adds gzip/multipart ABTI readers and value-aware credential scanning, and makes V8.8.5 canonical. The Git-tracked report mirror retains Markdown only; benchmark artifacts stay under data/experiments. |
| 2.14 | 2026-12-04 | Separates objective exploitation from novelty and controllability, unifies finite candidate scoring and rejection eligibility, adds repeated action/entity-effect learning, and makes V8.8.6 canonical for matched gameplay validation. |
| 2.15 | 2026-12-04 | Records V8.8.6 benchmark and ABTI evidence; leaves objective reward, rejection selection and confirmed causal-effect validation open because runtime evidence was unavailable or inconclusive. |
| 2.16 | 2026-12-04 | Adds V8.8.7 strategic objective initialization, fair inference scheduling, durable component-scoped guidance, and ABTI checks for initialization timing and subsequent progress associations. |
| 2.17 | 2026-12-04 | Records the V8.8.7 four-game benchmark and ABTI evidence, including tactical-server fallback, objective timing failures, indicator measurement gaps, and the post-run response-provenance correction. |
| 2.18 | 2026-12-04 | Adds V8.8.8 structured tactical proposals, adaptive multi-view input, contextual authority and outcome learning; adds ABTI checks for tactical stage latency and actual decision influence. |
| 2.19 | 2026-12-04 | Adds V8.8.9 corrective work for repeated CPU action cancellation, lifecycle confirmation, objective indicator measurement, tactical outcome exploration and full-trace ABTI reconciliation. Unit validation is complete; gameplay validation was deliberately not rerun. |
| 2.20 | 2026-12-06 | Reassigns V9 to official Kaggle GGA runtime integration and a shared Kaggle/local agent adapter; moves spatial/world modelling to V10, persistent skills to V11 and policy optimization to V12. Keeps prior benchmark/version identities immutable. |
| 2.21 | 2026-12-06 | Extends V9 to Kaggle `GGAInferenceServer` integration and offline model deployment; specifies cross-game spatial estimation, predictive control, replay-validated skills and adaptive real-time policy acceptance for V10–V12, using the available GGA notebook solvers as references. |
| 2.22 | 2026-12-06 | Records the V10 spatial model, profile serialization correction and corrected four-game benchmark. Marks gameplay-effectiveness and held-out transfer criteria incomplete because the run produced no tracked entities or player identities and scored below V9 and canonical V8.8.9. |
| 2.23 | 2026-12-06 | Moves reusable spatial control primitives and generated-controller replay validation/effectiveness monitoring into V10.2 as requested; retains V11 for persistent retrieval, adaptation and cross-game skill transfer. |
| 2.24 | 2026-12-06 | Activates V10.2 as the default benchmark profile and records capability resolution as derived from `CapabilityConfig` for the runner, agent and ABTI. |
| 2.25 | 2026-12-08 | Advances the active patch profile to V10.2.1 after the Blarglike startup action-starvation correction; preserves V10.2 and V10.2.0 labels and their historical results. |
| 2.26 | 2026-12-08 | Advances the active patch profile to V10.2.25 for objective-indicator validation and physical reward attribution corrections; preserves V10.2.24 and all prior profiles and benchmark artifacts. |

Revision 2.4 assigns the next development identity V8.6 to real-time event-driven visual processing. The unstarted revision 2.0 V8.6 mechanics experiment had already been consolidated into V8.3 in revision 2.1; completed V8.3–V8.5 experiment identities and historical result rows remain unchanged.

## Project objective

Develop a model-independent generalist gaming agent that learns unfamiliar browser games from public instructions and permitted visual observations, then acts within real-time constraints. Maximize gameplay performance and generalization through reproducible, evidence-driven development. Cloud GPT/Codex and local VLMs remain interchangeable development backends; competition execution must support offline inference. Evaluator state is isolated from gameplay observations and used only for scoring and offline diagnosis.

Each initiative introduces one coherent capability, states a measurable hypothesis, reuses existing interfaces, records the exact configuration, adds focused regression tests, and compares results with a compatible reference. Code completion, correctness validation and demonstrated gameplay benefit are reported separately. The standard four-game 300-second seed-67 GGA benchmark and ABTI run are required for each standard version evaluation. Use controlled repeated-seed or ablation experiments when making causal claims; a single standard run is evidence of an outcome, not proof of causality.

## Functional architecture F1–F9

| Function | Responsibility |
|---|---|
| **F1 — Objective understanding** | Interpret public instructions, constraints, success/failure conditions and intermediate goals; retain supported objective knowledge. |
| **F2 — Visual perception** | Extract meaningful entities, interface elements, motion, events and progress evidence from screenshots. |
| **F3 — World modelling** | Maintain an agent-side, time-aware model of observed state, entities, relations, uncertainty and provenance. |
| **F4 — Mechanics discovery** | Form and test hypotheses about controls, interactions, dynamics and action effects. |
| **F5 — Strategic planning** | Choose and assess objectives and strategies at a slower timescale than the real-time controller. |
| **F6 — Controller development** | Generate, validate, select and reuse action macros and closed-loop controllers. |
| **F7 — Real-time execution** | Schedule observations and actions, arbitrate exclusive input ownership, enforce deadlines and recover safely. |
| **F8 — Performance assessment** | Measure objective-aligned progress, outcomes, reliability and latency while isolating evaluator-only measurements. |
| **F9 — Learning and adaptation** | Improve action selection and reusable behavior from evidence, reward, failures and successful outcomes. |

## Version summary

Historical scores below are official normalized aggregates unless marked otherwise. V0 uses its separate 12-task Game2Player suite. GGA historical 600-second records and post-V7.1 300-second records remain distinct in [`benchmark-results.md`](benchmark-results.md). Experiment-specific conditions and limitations are in the linked record.

| Version | Capability | Implementation / validation status |
|---|---|---|
| V0 | Game2Player baseline | 12/12 tasks, 100/100 aggregate after same-protocol recovery; `experiments/V0.md`. |
| V1 | GGA practice integration | 4/4 score coverage; 0.083855 historical 600-second aggregate, including supplemental Cavebots result; `experiments/V1.md`. |
| V1.1 | Architecture alignment and Cavebots evaluator repair | Completed 4/4 standard run; 0.093822 at 600 seconds; `experiments/V1.1.md`. |
| V2 | CPU adaptive explorer | Implemented; final corrected 600-second aggregate 0.125550, 4/4 coverage; `experiments/V2.md`. |
| V3 / V3-A | Asynchronous model guidance and arbitration | V3-A completed at 0.176639, 4/4, 600 seconds. |
| V3-B / V3-C | Local Game2Player-4B/9B hybrid profiles | Configuration and parser validated; local inference was not validated in the V3 experiment. |
| V4 | Compact action DSL and macro execution | Implemented and benchmarked; 0.113274, 4/4, 600 seconds. |
| V4.1 | Macro activation and discrete-control correction | Implemented and benchmarked; 0.165781, 4/4, 600 seconds. |
| V5 | Temporal visual memory and action-effect history | Implemented and benchmarked; 0.094033, 4/4, 600 seconds. |
| V5.1 | Guidance, attribution, learning and lifecycle corrections | Implemented and benchmarked; 0.127105, 4/4, 600 seconds. |
| V6 | Sandboxed generated closed-loop controllers | Implemented and benchmarked; corrected aggregate 0.130329, 4/4. |
| V6.1 | Controller correctness and runtime reliability | 159 tests; preserved V6 benchmark; no new benchmark. |
| V6.2 | Remaining controller correctness fixes | Unit/regression validation only; no gameplay run. |
| V6.3 | Game2Player-4B compatibility | Native adapter and smoke validated; standard run did not yield a valid baseline due context overflow; rerun remains required. |
| V6.4 | Local protocols and arbitration | Implemented; 4B Native 0.130007 and Structured 0.103783, 4/4 each; controlled gain not established. |
| V6.5 | Benchmark observability and trace format | Implemented; 205 tests and short CPU trace smoke; not a standard gameplay version benchmark. |
| V6.6 | Read-only live trace dashboard | Implemented with replay and bounded event access; no standalone gameplay score. |
| V7 | Strategic coaching and event-triggered reflection | Implemented; 600-second aggregates 0.089392 (4B) and 0.113557 (GPT-6-Luna), both 4/4. |
| V7.1 | Typed macro contract and deterministic compilation | Implemented; 300-second completed runs include 0.118993 and 0.063747. The 600-second attempt was stopped; run `20261201_1331` is configuration-invalid. |
| ABTI | Post-V7.1 evaluation workflow | Mandatory benchmark, deterministic analysis, read-only investigation and owner-reviewed improvement recommendations. |
| V8.0 | Structured objective understanding | Implemented; aggregates 0.080851, 0.150060 and corrected 0.124728, all 4/4 at 300 seconds. |
| V8.1 | Visual lifecycle and rejection feedback | Implemented; two completed four-game runs scored 0.055141 and 0.086359. Lifecycle confirmation and rejection effectiveness remain ABTI issues. |
| V8.2 | Objective-aligned reward extraction | Implemented with observe/learn/coach profiles and focused validation; gameplay and ABTI benchmark acceptance pending. |
| V8.3 | Contextual learning and active mechanics discovery | Implemented with deterministic unit coverage; gameplay effect awaits benchmark validation. |
| V8.4 | Sustained execution and reactive visual control | Implemented with deterministic unit coverage; gameplay effect awaits benchmark validation. |
| V8.5 | Adaptive strategy and controller selection | Implemented and unit-tested; gameplay effectiveness remains unmeasured. |
| V8.6 | Real-time event-driven visual processing | Implemented; capture cadence and latency targets require benchmark measurement. |
| V8.6.1 | Correct event-driven visual processing | Implemented and unit-tested; runtime performance awaits benchmark validation. |
| V8.6.2 | Event-driven runtime corrections | Implemented and unit-tested; runtime performance awaits benchmark validation. |
| V8.7 | Fast tactical VLM and dual-model arbitration | Implemented with mocked multimodal backend and deterministic tests; SGLang/model compatibility and gameplay effectiveness await live validation. |
| V8.8 | Lightweight benchmark instrumentation and evidence retention | Implemented and unit-tested; storage reduction and gameplay-thread overhead await measurement in a standard benchmark. |
| V8.8.1 | Runtime reliability and instrumentation corrections | Implemented with mocked regression tests; SGLang compatibility, gameplay storage and latency targets await runtime validation. |
| V8.8.2 | Remaining tactical and lean-runtime corrections | Implemented with deterministic unit coverage; storage, instrumentation overhead and live model behavior await the next authorized benchmark. |
| V8.8.3 | Gameplay capability corrections and ABTI reliability | Implemented with focused regressions; local Qwen multimodal smoke passed. Gameplay effectiveness, four-game lifecycle behavior, rejection attribution and measured Cavebots latency await benchmark evidence. |
| V8.8.4 | Runtime and benchmark correctness | Implemented with deterministic regression tests; full gameplay behavior, visual throughput and score comparisons require a later authorized benchmark. |
| V8.8.5 | Lifecycle correctness and ABTI evidence reliability | Implemented with deterministic lifecycle, artifact-reader, sensitive-field and publication-recovery tests; gameplay validation is unchanged and not part of this initiative. |
| V8.8.6 | Objective-first CPU learning and causal action effects | Implemented; 688 unit tests pass. One 4/4 benchmark completed with tactical SGLang unavailable. ABTI found no objective reward events or confirmed entity/action relationships, so gameplay-effectiveness validation remains open (`experiments/V8.8.6.md`). |
| V8.8.7 | Strategic objective initialization and guidance management | Four-game benchmark and ABTI completed; provisional goals and guidance influence were observed, but objective indicators produced no valid attributed learning. Tactical server was unavailable, so comparison with operational V8.8.5 is historical only. Post-run alias/partial-validation correction is unit-tested (`experiments/V8.8.7.md`). |
| V8.8.8 | Tactical proposals, adaptive visual evidence and outcome-calibrated authority | Implemented and evaluated in matched 4/4 runs. A scored 0.053836, B 0.052586 and C 0.034339. B/C produced few confirmed dispatches and no attributed outcome events; C warmup failed before endpoint recovery and reported unexplained Cavebots execution errors. Tactical benefit is not demonstrated; see `experiments/V8.8.8.md`. |
| V8.8.9 | Restore gameplay execution and correct evidence accounting | Implemented; 740 unit tests pass. Benchmark validation intentionally pending. Historical V8.8.8 traces confirmed 5,984 stagnation-driven trial ends in A, near-total cancellation of action executions, zero active lifecycle time and zero objective measurements. See `experiments/V8.8.9.md`. |
| V9 | Official Kaggle GGA runtime integration | Local adapter and runner implemented. Run `20261206_1136` completed all four episodes, but evaluator scores were unavailable (0/4 coverage). The offline SASH bundle, checkpoint staging and `GGAInferenceServer` notebook are implemented; target GPU, Kaggle publication and competition runtime validation remain pending. |
| V10 | Spatial understanding and world modelling | Spatial model and V10 profile implemented; corrected run `20261206_1618` completed 4/4 with aggregate 0.057780, below V9 (0.061983) and canonical V8.8.9 (0.068684). No player tracks or navigation paths were produced (S-02 insufficient evidence); held-out transfer remains unavailable. Gameplay-effectiveness acceptance is open; see `experiments/V10.md`. |
| V11 | Persistent skills and cross-game reuse | Planned; F4/F6/F9. Adds validated reusable skills, controller replay dry-runs and runtime effectiveness monitoring. |
| V12 | Performance and policy optimization | Planned; F5/F7/F8/F9. Adds gameplay-tempo classification, adaptive reasoning budgets and progress/stagnation-triggered reassessment. |

## Development and validation gates

All versions retain the public-observation/evaluator boundary, a single authoritative input executor, asynchronous reasoning independent of the 200 ms gameplay cadence, configurable model backends and the standard ABTI workflow. A version is **implemented** when its code and focused tests exist; **validated** when tests and required runtime checks pass; and **experimentally supported** only when compatible, recorded benchmark evidence meets its acceptance criteria.

For planned capabilities, each initiative must additionally:

- Define observable behavior, applicable contexts, uncertainty handling and source provenance before implementation.
- Add deterministic fixtures for success, failure, missing evidence, stale evidence and cross-episode isolation where relevant.
- Record model calls, latency, token use, actions, objective/reward evidence, controller ownership and errors in correlated traces.
- Preserve evaluator-side scores for offline correlation only; never feed evaluator state to the agent.
- Run the standard benchmark and ABTI after implementation. Use paired, controlled runs for claims about causal contribution; keep held-out games out of tuning.
- Meet its milestone acceptance tests below and show no input-safety, trace-integrity or benchmark-coverage regression. Report score changes with uncertainty and compatibility limits.

## Historical milestones: V0–V8.1

### V0 — Game2Player baseline

- **Scope:** Reuse upstream VLM Player, Codex CLI, browser runtime, action schema and 12 Memory Match/Simon Sequence tasks; model pauses gameplay while reasoning.
- **Status and evidence:** Initial sweep was 93.75/100 with 11/12 successes; the interrupted Memory Match task was rerun with the same configuration, yielding 12/12 and a combined 100/100. Preserve the initial timeout caveat and recovery artifacts (`experiments/V0.md`).
- **Dependency:** Existing Game2Player checkout and browser/evaluator runtime.
- **Acceptance:** Reproducible task/configuration artifacts and complete task coverage; achieved after recovery.

### V1 — GGA practice integration

- **Scope:** Add the four public GGA games to the V0 `VLMHarness`; sequential 600-second play, public screenshots/instructions, evaluator-only score readers, WebM, timestamped observations, decisions and inputs.
- **Status and evidence:** 4/4 scores and 0.083855 aggregate; Cavebots used a supplemental same-protocol run because the original score was unavailable (`experiments/V1.md`, benchmark table).
- **Dependency:** V0 model/browser/action path.
- **Acceptance:** All four game adapters, scores and reconstructable artifacts; achieved, with Cavebots supplemental coverage clearly marked.

### V1.1 — Architecture alignment and evaluation repair

- **Scope:** Align gameplay/controller contracts and repair Cavebots rendering/scoring; establish complete standard baseline.
- **Status and evidence:** Initial run was interrupted and is not a baseline. The later 4/4 run scored 0.093822 at 600 seconds (`experiments/V1.1.md`).
- **Dependency:** V1 GGA runner and evaluator.
- **Acceptance:** Correct evaluator behavior and four finite scores under one compatible run; achieved by the later completed run.

### V2 — Autonomous CPU adaptive explorer (F1, F2, F4, F6–F9)

- **Scope:** Add episode-local seeded contextual UCB, candidate construction, visual-change/novelty/controllability rewards, bounded 200–800 ms trials, stagnation alternatives and generic screenshot features. Keep evaluator state out of policy.
- **Status and evidence:** Implemented with successive corrected/final runs; V2-final aggregate 0.125550 with 4/4 coverage. DS-01 smoke reached 10/10; see `experiments/V2.md` and benchmark table.
- **Dependency:** V1.1 gameplay controller, `ActionExecutor`, public observation contract.
- **Acceptance:** Deterministic controller tests, 200 ms control loop, episode reset and complete standard benchmark; achieved by V2-final.

### V3 — Asynchronous VLM and action arbitration (F5, F7)

- **Scope:** Keep CPU exploration active during one outstanding model request; validate freshness, episode/scene applicability and candidate IDs; allow only one compatible strategic action to replace CPU selection; otherwise fall back to CPU.
- **Status and evidence:** V3-A GPT-6-Luna/Codex completed four 600-second games at 0.176639 aggregate. V3-B (4B) and V3-C (9B) profile/parser paths exist; inference was not validated without a local SGLang service (`experiments/V3.md`).
- **Dependency:** V2 CPU explorer and the shared action executor.
- **Acceptance:** A slow or invalid model response does not block the 200 ms controller; stale proposals are rejected; all four V3-A games complete. Achieved for V3-A; local V3-B/C remain unvalidated.

### V4 — Compact action language and macros (F6, F7)

- **Scope:** Parse typed textual `tap`, `hold`, `click`, `move`, `drag` and `wait` programs; validate keys, mouse permission, viewport, horizon and freshness; execute through the sole `ActionExecutor` while observations and inference continue; interrupt/release reliably.
- **Status and evidence:** Implemented; 4/4 aggregate 0.113274 at 600 seconds. GPT emitted no program in the standard run (`experiments/V4.md`).
- **Dependency:** V3 asynchronous proposal lifecycle and V2 CPU fallback.
- **Acceptance:** Invalid programs never dispatch, interrupted programs release inputs, and standard-run lifecycle is traceable; achieved. Macro usefulness was not demonstrated in that benchmark.

### V4.1 — Macro activation and discrete controls (F4, F6–F8)

- **Scope:** Add explicit macro-first response contract; preserve the strategic path; use public game-specific continuous/discrete input profiles; correct Blarglike turn presses and restart controls; reconcile scores.
- **Status and evidence:** 4/4 standard 600-second benchmark scored 0.165781; tests and Blarglike input diagnostic passed (`experiments/V4.1.md`).
- **Dependency:** V4 DSL/compiler/executor.
- **Acceptance:** Mode contract is parsed deterministically, game inputs use intended semantics, score coverage is 4/4; achieved. Model macro adherence/navigation remain limitations.

### V5 — Temporal visual memory and action-effect history (F1–F6, F8–F9)

- **Scope:** Maintain bounded screenshot/history memory, observed action and actual-dispatch outcomes, scene changes and strategic state. Penalize repeated stagnant actions in matched episode/scene context; stage model updates until validation.
- **Status and evidence:** Standard 4/4 aggregate 0.094033 and 96.76% structured response validity (`experiments/V5.md`).
- **Dependency:** V4.1 hybrid runtime, proposal checks and macro executor.
- **Acceptance:** Bounded episode-isolated memory, actual-input attribution, validated state commits and complete benchmark; achieved. Visual change remains an imperfect proxy for objective progress.

### V5.1 — Correctness and execution reliability

- **Scope:** Correct guidance-to-UCB plumbing, actual action attribution, contextual penalties, staged knowledge commits, macro freshness/applicability, persistent holds and lifecycle reconciliation.
- **Status and evidence:** 132 tests and corrected 4/4, 600-second aggregate 0.127105 (`experiments/V5.1.md`).
- **Dependency:** V5 episode memory and V4.1 proposal/executor contracts.
- **Acceptance:** Regression suite passes and run reports reconciled action/request lifecycles with full scoring coverage; achieved.

### V6 — Runtime-generated closed-loop controllers (F4–F8)

- **Scope:** Generate, validate and execute persistent Python controllers with initialize/process/terminate lifecycle, current/recent screenshots and bounded public context. Isolate in resource-limited, no-network runtime; validate output; return to CPU on failure, expiry, handoff or invalidation.
- **Status and evidence:** Implemented; corrected standard aggregate 0.130329, 4/4 (`experiments/V6.md`).
- **Dependency:** V5 memory/action effects, V3 arbitration and shared executor.
- **Acceptance:** Invalid source/actions never execute; ownership and cleanup are exclusive and bounded; complete standard benchmark. Achieved for implementation and recorded result.

### V6.1 — Controller correctness and runtime reliability

- **Scope:** Preserve active ownership during replacement, validate lifecycle/deadlines, correct held-input state and ensure CPU fallback/cleanup under failures.
- **Status and evidence:** 159 tests passed; no gameplay benchmark; V6 result 0.130329 preserved (`experiments/V6.1.md`).
- **Dependency:** V6 generated-controller worker and executor.
- **Acceptance:** Focused ownership/replacement/fallback tests pass; historical V6 result remains unmodified. Benchmark effects remain unmeasured.

### V6.2 — Remaining controller correctness fixes

- **Scope:** Bind delayed termination to exact episode/controller/version/scene; share one absolute decision deadline; allow same-interval CPU fallback; separate activation from ongoing conditions; bound cleanup and reconcile macro lifecycle.
- **Status and evidence:** Unit/regression tests only; no browser, inference or benchmark run (`experiments/V6.2.md`).
- **Dependency:** V6.1 ownership and lifecycle corrections.
- **Acceptance:** Delayed/stale termination cannot revoke a different controller, deadline cannot drift, fallback occurs in the same decision interval and cleanup reaches terminal states; validated offline only.

### V6.3 — Game2Player-4B compatibility

- **Scope:** Retain Qwen-native codec and test local multimodal SGLang prompt limits; cap native text/action/image history after context overflow.
- **Status and evidence:** Native Off Line smoke validated; original four-game 4B run exceeded the available context and is not a valid baseline. History cap is implemented; rerun remains required (`experiments/V6.3.md`).
- **Dependency:** V3 model-independent backend and V6 structured hybrid runtime.
- **Acceptance:** Each request fits configured context with complete action bodies and all four games finish with compatible metrics; not yet met for a standard run.

### V6.4 — Local response protocols and arbitration

- **Scope:** Compare native Qwen and compact structured response modes; honor explicit inference settings; reject truncation; resolve runtime ownership/arbitration and input paths.
- **Status and evidence:** Both 4B 64K runs completed 4/4: Native 0.130007, Structured 0.103783. Structured macros controlled only 0.20% of gameplay; a causal gain was not established (`experiments/V6.4.md`).
- **Dependency:** V6.3 native compatibility and V6.2 deadline/arbitration correctness.
- **Acceptance:** Full-run request contracts, no truncation-based action acceptance, complete metrics and arbitration regressions; achieved. Efficacy remains unproven.

### V6.5 — Benchmark observability and trace analysis

- **Scope:** Unified correlated trace schema, bounded asynchronous persistence, artifact reconstruction/rendering and runtime metrics for GGA and automated Game2Player sessions.
- **Status and evidence:** 205 tests; short 10-second CPU smoke with 49 decisions, zero missed boundaries/errors/drops and 6.91 ms writer overhead; no controlled standard benchmark (`experiments/V6.5.md`).
- **Dependency:** V1 observation/action artifacts and V2–V6 execution lifecycle events.
- **Acceptance:** Stable IDs/sequences, bounded writer, persisted drop/error counts and compatibility reconstruction; achieved in tests and smoke.

### V6.6 — Read-only live trace dashboard

- **Scope:** Separate FastAPI/SSE process with bounded tailing/pagination, reconnect cursors, correlated detail on demand, safe screenshot path resolution and legacy replay; never controls the runner or exposes evaluator state to the agent.
- **Status and evidence:** Dashboard is implemented and documented in `experiments/V6.6.md`; historical replay and API tests validate it.
- **Dependency:** V6.5 trace schema and artifacts.
- **Acceptance:** Concurrent readers resume without duplicates/loss, paths remain episode-confined, and evaluator files are excluded from agent-facing data; validated. No separate gameplay benchmark applies.

### V7 — Strategic coaching and event-driven reflection (F5, F8, F9)

- **Scope:** Persistent evidence-grounded coaching; prioritized/coalesced events, cooldowns and periodic review; expected outcomes and reassessment; confidence/provenance mechanics; stage updates until proposal acceptance; measure actual guidance influence.
- **Status and evidence:** 600-second runs completed 4/4 at 0.089392 with 4B and 0.113557 with GPT-6-Luna (`experiments/V7.md`).
- **Dependency:** V5 strategic state, V6 arbitration/controller path and V4 macro path.
- **Acceptance:** One outstanding request, episode/scene freshness, CPU continuity and auditable influence; completed. Aggregate remains below previous GPT baseline in the recorded comparison.

### V7.1 — Typed macro contract (F6, F7)

- **Scope:** Structured typed macro commands, deterministic schema/validation/compilation, independent macro versus strategic validation, clear terminal reasons and reliable executor cleanup.
- **Status and evidence:** Focused contracts/smoke implemented. The 600-second run was stopped by owner request. Later completed 300-second runs scored 0.118993 (`20261201_1610`) and 0.063747 (`20261201_1632`). Run `20261201_1331` is configuration-invalid and remains historical only (`experiments/V7.1.md`, benchmark results).
- **Dependency:** V7 coaching and V4 DSL execution, retaining V6 controller ownership.
- **Acceptance:** Valid typed macros compile and run; malformed ones cannot discard otherwise-valid guidance; 300-second standard protocol has 4/4 scores and ABTI records compatibility. Achieved for completed runs, with substantial score variation and invalid historical configuration disclosed.

### ABTI — Mandatory post-benchmark evaluation

- **Scope:** Run deterministic checks and a read-only Codex investigation against benchmark traces, screenshots, source and compatible references; produce reports and proposed cumulative issue updates. Project-owner review remains required before updating issue status or implementing recommendations.
- **Status and evidence:** CLI supports standard gameplay-plus-analysis and artifact-only analysis. `docs/trace-analysis/ABTI.md` documents checks, investigation and staged resume; `docs/abti-issues.md` preserves stable issue IDs.
- **Dependency:** V6.5 trace/artifact format, V6.6 viewer, benchmark result records and reference design.
- **Acceptance:** Every standard run retains gameplay results even if analysis fails; status, evidence limits and configuration are explicit; issue proposals are not auto-applied.

### V8.0 — Structured objective understanding (F1)

- **Scope:** Represent primary objective, success/failure conditions, prioritized intermediate objectives, resources, constraints, progress indicators and unknowns as evidence/provenance/confidence-bearing data. Preserve objective identity/consistency and episode isolation; use only public instructions and screenshots.
- **Status and evidence:** Implemented and benchmarked in 300-second runs: 0.080851, 0.150060, and corrected 0.124728, all 4/4. The V8.0 report documents objective evidence and unresolved correctness/importance representation limits.
- **Dependency:** V7.1 structured coaching, temporal memory and staged strategic state.
- **Acceptance:** Objective model validates, claims include support/confidence, updates preserve stable identities, and evaluator data stays excluded. Tests and runs meet structural gates; objective-enabled causal gameplay gain is not established.

### V8.1 — Visual lifecycle management and action rejection feedback (F2/F4/F7/F8/F9)

- **Scope:** Recognize lifecycle states and visible rejection cues; learn bounded visual signatures with VLM and reuse through CPU matching; discover controls from public instructions; correlate cues with dispatched input; apply contextual penalties; retain bounded recovery, asynchronous inference and exclusive input ownership.
- **Status and evidence:** Implemented; two completed 300-second 4/4 runs scored 0.055141 and 0.086359. ABTI register V81-01–V81-06 retains parser, cadence, gameplay regression, lifecycle recovery and rejection-effectiveness evidence. Later targeted corrections have offline validation, but their isolated gameplay contribution remains unmeasured (`experiments/V8.1.md`, `abti-issues.md`).
- **Dependency:** V8.0 objectives, V6.5 traces, V6 controllers and V7 asynchronous coaching.
- **Acceptance:** Menus/loading/death/success/active states are distinguished using evidence; lifecycle actions are public, dispatched and verified; uncertainty permits safe CPU play; confirmed rejection is attributable and changes matching action selection only. Progression requires closing blocking V81-05/V81-06 criteria in ABTI and benchmark validation.

## Planned capability sequence

### V8.2 — Objective-aligned reward extraction (F8/F9)

- **Scope:** VLM-discover bounded visible progress indicators tied to V8.0 objectives; extract numeric OCR, color fill, connected components, region changes, spatial measurements and learned visual states asynchronously; retain episode-local temporal evidence and classify bounded progress as beneficial, detrimental, neutral or uncertain. Attribute only to recorded physical executions, optionally update CPU contextual estimates, and expose compact reward context to coaching. Evaluator values are used only in ABTI offline diagnostics.
- **Dependencies:** V8.0 objective schema; V8.1 visual signatures and actual-input correlation; V5/V5.1 action-effect history. Do not consume evaluator state in gameplay.
- **Implementation:** `harnesses/rewards.py`, `harnesses/hybrid.py`, and `harnesses/cpu/adaptive_explorer.py`; ABTI checks V82-01–V82-10. Canonical V8.2 enables the implemented capabilities and objective reward coaching. Optional V8.2a is observation-only, V8.2b adds objective-weighted CPU learning, and V8.2c adds compact reward-aware coaching. All use the corrected V8.1b runtime and default weights objective .35, exploration .40, controllability .25. The standard run count is one; use explicit repetitions for variance analysis.
- **Status and evidence:** Code and focused tests implemented; full unit suite status is recorded in `experiments/V8.2.md`. No gameplay benchmark has been run for V8.2, so extraction accuracy on the four games and gameplay benefit are not established. See `experiments/V8.2a.md`, `V8.2b.md`, and `V8.2c.md` for the frozen evaluation protocol and pending results.
- **Implementation correction:** Confidence dimensions and actual trial counts are kept separate from delayed objective evidence. V8.2c distinguishes attributed action evidence from passive, ambiguous, and uncertain progress. Offline status and gaps are tracked in `docs/todo.md`; these changes do not constitute gameplay acceptance.
- **Follow-on implementation:** Saved-screen entity descriptions can configure shared CPU tracking and dynamic target/resource/threat actions; survival evidence contributes to contextual learning, and generated controllers have a bounded `vision.follow_path_step` helper. These reusable F2/F6/F7/F9 mechanisms support V8.2–V8.4 experiments without claiming gameplay improvement or changing their separate acceptance gates.
- **Acceptance:** Labelled screenshot/action fixtures establish extraction precision, recall and calibration; uncertainty and scene resets are handled; attribution is supported by actual dispatch records; objective rewards measurably affect applicable CPU estimates without duplicate credit; ABTI's offline alignment uses evaluator values only after gameplay. A matched repeated benchmark demonstrates any claimed gameplay improvement. Passing code/tests alone is not gameplay validation.

### V8.3 — Contextual learning and active mechanics discovery (F4/F8/F9)

- **Scope:** Use objective progress/regression, explicit rejection, confirmed mechanics, observable controllability and repeated stagnation in that evidence order. Attribute learning to executed trial, scene, objective, stable action, target and original semantic context. Learn context-bound constraints with positive/negative evidence and contradiction-aware confidence. Recognize two-to-five action sequences, reinforce objective-supported productive patterns, suppress regressive or repeatedly ineffective patterns, and expose them to coaching/macros. Form bounded mechanics hypotheses with observable predicates; select informative applicable experiments before CPU action selection, verify physical dispatch, confirm matching outcomes, and defer contradiction until the evidence window closes. Preserve alternatives and exploration.
- **Implementation:** `harnesses/cpu/programs.py`, `harnesses/cpu/adaptive_explorer.py`, `harnesses/vlm/temporal_memory.py`, `harnesses/rewards.py`, and `harnesses/hybrid.py`. The V8.3 version profile enables all capabilities, uses objective reward mode `coach`, V8.1b minimal coaching, GPT-6-Luna medium, four official games, 300 seconds, one run, seed 67 and headless execution. V8.2 remains a historical profile.
- **Validation status:** Contextual learning, short-sequence memory, mechanics scheduling, trial attribution and response routing have deterministic unit coverage. The complete unit-suite result is recorded in `experiments/V8.3.md`. No V8.3 gameplay benchmark was run by this initiative; learned constraints' gameplay value is not experimentally established.
- **Dependencies:** V8.1 action-rejection and lifecycle evidence; V8.2 objective rewards; V5.1 temporal action effects; V6 CPU/controller arbitration.
- **Acceptance:** Tests show correct-context positive/negative preference, no leakage to unrelated scenes/targets/objectives, confidence weakening under contradictory evidence, sequence-level decision changes, mechanically predicted detrimental outcomes counted as correct predictions, and no learning from proposals or duplicate observations. A matched benchmark and ABTI report must show per-game score, action-loop reduction, false-suppression rate, mechanics precision/discovery cost and 200 ms cadence before claiming gameplay improvement.

### V8.4 — Sustained execution and reactive visual control (F2/F6/F7)

- **Status:** Implemented and unit-tested; gameplay effectiveness not experimentally validated.
- **Implementation:** `harnesses/cpu/programs.py`, `harnesses/cpu/behaviors.py`, `harnesses/cpu/adaptive_explorer.py`, `harnesses/hybrid.py`, and `gca/gga_benchmark.py`.
- **Scope:** Accepted program definitions carry an objective, expected progress, applicability, completion and failure predicates. Current observations drive continuation, completion, regression, stagnation and applicability decisions. Productive macros repeat only while applicable, incomplete, positively supported and within cumulative duration/repetition budgets.
- **Reusable behaviours:** Follow-target, threat avoidance, interception, position maintenance, repeated interaction and path following are integrated into CPU candidate selection. Current entity tracks are resolved on each decision, and path/behavior state is maintained across observations. Strategic coaching receives the active behavior, objective, progress, survival and relevant entity context.
- **Survival:** Fresh health and threat evidence prioritizes avoidance. Confirmed deterioration can interrupt generated-controller ownership and return execution to CPU control.
- **Validation:** Deterministic tests cover program outcomes, repeat guards, completion predicates, current-track behavior actions and path updates. Full suite results are recorded in `docs/experiments/V8.4.md`. No gameplay benchmark or external inference was run, so gameplay impact remains unmeasured.
- **Dependencies:** V8.2 reward evidence, V8.3 contextual learning/mechanics, typed V4/V7.1 macros and V6 sandboxed controllers, visual-tracking foundations.
- **Acceptance:** Deterministic tests cover controller and macro lifecycle, reactive behavior, target/path loss, ownership, duration budgets, cancellation and CPU fallback. Trace lifecycle is reconciled. Matched tests report effective utilization, reliability, objective progress, score and decision latency.

### V8.5 — Adaptive strategy and controller selection (F5/F6/F8/F9)

- **Status:** Implemented and unit-tested; gameplay effectiveness remains unmeasured.
- **Implementation:** `harnesses/objectives.py`, `harnesses/strategy.py`, `harnesses/hybrid.py`, `gca/gga_benchmark.py`.
- **Scope:** Retains the current intermediate objective, selects retained alternatives after explicit completion evidence, and preserves accumulated objective definitions across strategic updates. Strategy trials track objective, approach, applicable scene, execution mechanisms, expected outcomes, progress/reward totals and reassessment status. Productive outcomes remain active; sustained stagnation, regression, failure or completion trigger reassessment.
- **Adaptive planning:** The default V8.1b coaching profile can request strategy reassessment on meaningful events and periodic review. The bounded context includes the current objective/strategy, attributed reward evidence, confirmed mechanics, current entity/survival evidence, mechanism outcome summaries and recent strategy history. Structured responses can continue, adjust, replace or explore, select a retained objective, and request CPU, macro, behavior or controller execution through existing arbitration and validation.
- **Intervention timing:** Review cadence lengthens during productive progress and shortens when evidence is uncertain. The existing event cooldown, deduplication, asynchronous single-request scheduler and CPU execution remain authoritative.
- **Validation:** Focused tests cover objective selection, strategy outcome classification, review cadence, default-profile routing, and strategy response schema/adaptation. Full suite results are recorded in `docs/experiments/V8.5.md`. No gameplay benchmark or external inference was run; strategy quality and controller-selection benefit remain unmeasured.
- **Dependencies:** V8.0 structured objectives, V8.2 rewards, V8.3 contextual learning/mechanics, V8.4 execution and V7 asynchronous event-driven coaching.
- **Acceptance:** Matched benchmarks should report objective progress, strategy intervention latency/inference cost, execution mechanism reliability and contribution, switching behavior, score and cadence. Request/proposal lifecycles must reconcile, with single input ownership, CPU fallback and evaluator isolation preserved.

### V8.6 — Real-time event-driven visual processing (F2/F3/F7)

- **Status:** Implemented with deterministic frame preprocessing and capture integration; runtime performance awaits gameplay benchmark validation.
- **Scope:** Uses headless CDP screencast at a 20 FPS target with periodic capture fallback. Keeps only two source frames in the capture buffer and preserves frame identity, episode identity, monotonic capture/receipt times and timestamp uncertainty. A resident bounded worker produces 160×120 8-bit grayscale and original-resolution RGB pixel representations from the original compressed frame. The grayscale representation preserves aspect ratio by proportional resize and centered padding; normalized detections can be mapped back to game viewport coordinates.
- **Integration:** `VisualFrame` is attached to `HarnessObservation`; CPU visual assessment and entity recognition consume the in-memory representation when present. Screencast JPEG data is archived in its original compressed format and file persistence/copies run off the asyncio event loop. Existing 200 ms decision scheduling and authoritative execution remain unchanged. Frame queue occupancy, drops, observed capture FPS, frame age and preprocessing duration are exposed in capture metadata.
- **Validation:** Synthetic fixtures cover grayscale conversion, aspect-ratio padding, coordinate mapping, latest-value bounded queues, preprocessing worker freshness, episode isolation and asynchronous archive persistence. The standard benchmark is required to measure actual headless capture rate, decision cadence, age and processing latency before asserting achievement of the 20 FPS, 5 ms preprocessing, 10 ms visual primitive and 5 Hz action opportunity targets.
- **Dependencies:** V8.1–V8.5 shared gameplay runtime and `docs/design/GCA-realtime-event-driven-architecture-v1.0.md` DD_02, DD_09–DD_12, DD_15–DD_18.
- **Acceptance:** Capture and visual result streams remain bounded and episode-safe; consumers use the freshest applicable frame; image transforms preserve viewport geometry; archive references reconcile with observations/actions; benchmark traces report capture FPS/age, preprocessing and primitive latency, queue occupancy/drop counts, missed 200 ms boundaries and observation-to-action latency.

### V8.6.1 — Correct event-driven visual processing (F2/F3/F7)

- **Status:** Implementation and regression validation in progress; no gameplay performance claims are made.
- **Scope:** Make each observation a reference to one immutable, fully preprocessed source frame; keep RGB, 160×120 grayscale, original compressed bytes, frame/episode identity and capture time aligned. Publish gameplay observations from RAM and archive observation, agent and viewer copies through a bounded background worker. Send screencast and periodic fallback captures through the same preprocessing path. Run visual assessment and entity recognition independently and consume only fresh results tied to their source frame.
- **Integration:** Keep the existing 200 ms authoritative action loop and V8.5 capabilities. Materialize screenshots only when path-based VLM interfaces need them; flush archival work on episode shutdown and report failures/drops.
- **Validation:** Deterministic tests cover source-frame identity and timestamps, delayed preprocessing, stale frames, periodic fallback, slow archival, in-memory processing, episode isolation and worker shutdown.
- **Dependencies:** V8.6 frame structures, preprocessing and worker primitives; existing benchmark archive layout and hybrid action arbitration.
- **Acceptance:** No observation combines metadata and pixels from different frames; gameplay capture does not wait for disk; async analysis results preserve source identity and freshness; screenshots and references are materialized by episode completion; all unit tests pass. Capture FPS and latency targets require later benchmark validation.

### V8.6.2 — Event-driven runtime corrections (F2/F3/F7)

- **Status:** Implemented with deterministic regression coverage; benchmark performance remains unmeasured.
- **Scope:** Archive from immutable compressed frame bytes and retain bounded RAM fallback for queue overflow or transient write failure. Materialize files asynchronously when VLM or controller interfaces require paths.
- **Evidence consistency:** Tag visual assessments with source frame identity, consume duplicate worker results once, clear stale features and gate scene/stagnation/learning updates on new evidence. Use the source capture timestamp when correlating action evidence.
- **Entity freshness:** Copy published entity rows before viewport conversion. Use fresh episode/scene-specific worker snapshots for mechanics, behavior and candidate logic; expire dynamic candidates when results are stale or unavailable.
- **Worker ownership:** Browser managers own capture and preprocessing workers; the harness owns subscribed visual workers. Episode reset clears worker queues/results, and dead workers are recreated before reuse.
- **Validation:** Focused synthetic tests cover duplicate visual results, archive overflow fallback and sequential episode processing with the same worker instances. The complete unit suite validates integration.
- **Acceptance:** Four sequential games can use one harness without terminated or cross-episode workers; gameplay does not wait for disk; stale evidence cannot alter learning or candidate state; archive failures remain visible and path consumers either receive complete files or an explicit failure.
- **Dependencies:** V8.0 structured objectives, V8.2 rewards, V8.3 learning/mechanics, V8.4 execution, V7 asynchronous event-driven coaching.
- **Acceptance:** Paired ablations report objective correctness and initialization/churn metrics, strategy intervention latency and inference cost, controller selection quality, switch cost, reliability and gameplay scores. Request and proposal lifecycles are trace-reconciled; CPU cadence, single input ownership and evaluator isolation do not regress.

### V8.7 — Fast tactical VLM and dual-model arbitration (F2/F5/F7/F8/F9)

- **Status:** Implemented with mocked-backend tests. Model/server compatibility and gameplay benefit are not experimentally validated.
- **Scope:** Adds a separate asynchronous Qwen/Qwen3.5-0.8B OpenAI-compatible worker for current-frame tactical action selection. It sends one <=384x384 RGB JPEG, a fixed short system prompt, bounded compact context and at most 12 numeric candidate aliases; constrained output is validated locally. The worker holds one request and one replaceable latest observation, with a bounded timeout and 2-second source-capture validity.
- **Arbitration:** Recommendations carry request, episode, frame, timestamp, scene, objective and candidate provenance. At the existing scene-aware CPU selection callback, a valid tactical candidate becomes a bounded preference in `AdaptiveExplorer`; fresh dynamic candidate identity resolves current coordinates. Lifecycle recovery, active programs/controllers and applicable strategic immediate actions retain existing arbitration priority. Tactical inference never owns input and failures leave CPU execution intact.
- **Runtime:** Retains GPT-6-Luna medium Codex strategic reasoning and existing capabilities. Catalogued `qwen3.5-0.8b-tactical` SGLang profile uses BF16 and thinking disabled. Start the resident local endpoint with `python -m tools.serve_model --model qwen3.5-0.8b-tactical --port 30001`, or set `GCA_TACTICAL_ENDPOINT` / `--tactical-endpoint` for an externally managed endpoint. The benchmark warms the endpoint before timed gameplay and keeps it resident across game transitions.
- **Evidence and measurement:** Per-request events retain compact prompts, candidate mappings, response/validation, timing and reported token usage. Benchmark and ABTI summaries include request latency mean/p95/p99, recommendation age, validity/expiry/abstention, CPU agreement, selected/dispatched actions, text/image/output token counts and GPU telemetry availability. Image token counts remain unavailable when the endpoint does not report them separately.
- **Validation:** Tests cover profile metadata, mocked multimodal HTTP payload and template options, prompt/candidate limits, numeric parsing, freshness and context rejection, one-shot consumption, failure fallback and episode isolation. No SGLang process or external model was started. Installed SGLang support for Qwen3.5 multimodal input, `chat_template_kwargs`, and regex-constrained decoding remains a live compatibility check.
- **Dependencies:** V8.6 immutable RGB frames; V8.3 contextual preferences; V8.4/V8.5 arbitration and execution persistence; existing `tools.serve_model` local serving command.
- **Acceptance:** Matched enabled/disabled runs should report tactical latency, image/text tokens, actual dispatch contribution and per-game objective progress while preserving 200 ms boundaries and CPU fallback. Compare with V8.6.2 at equal model, duration, games and seeds before claiming gameplay benefit.

### V8.8 — Lightweight benchmark instrumentation and evidence retention (F2/F7/F8)

- **Status:** Implemented with deterministic tests; artifact size and gameplay overhead have not been benchmark-measured.
- **Profiles:** `lean` is default; `diagnostic` restores detailed screenshot/video/model artifacts. Both benchmark CLIs accept `--artifact-profile lean|diagnostic`. Historical runs without a profile are treated as diagnostic.
- **Gameplay images:** Lean capture avoids persistent screenshot writes. A bounded tmpfs ring supplies existing path-based consumers; tactical inference uses the immutable in-memory frame. At most 100 unique selected JPEGs per episode are retained for initial/final states, lifecycle changes, objective outcomes, failures and selected strategic decisions.
- **Trace:** `trace.jsonl` is authoritative. Lean mode routes observations, decisions, evaluator samples, inputs, model lifecycle and capability events into bounded asynchronous batches, omits redundant JSONL sidecars and per-decision cumulative metric snapshots, and does not build a timeline automatically. `python -m tools.trace.render` can build the timeline on demand.
- **Pressure and metrics:** Essential events can replace queued nonessential diagnostics; the gameplay thread never writes trace files synchronously. Trace metrics record enqueue overhead, serialization, writer utilization, queue peak, drop counts, bytes and flush status. Storage totals are reported by category after gameplay.
- **Validation:** Tests cover lean/diagnostic ABTI inventory, no-persistence capture, bounded trace queuing, compact model events, JPEG evidence resolution and historical artifact access. No benchmark was run, so the 200 MiB, 90% reduction and <1 ms targets remain unverified.
- **Dependencies:** V8.6 RAM frames and asynchronous archive writer; V8.7 tactical in-memory image input; ABTI trace-based checks.
- **Acceptance:** Standard four-game results report storage and instrumentation overhead; target <200 MiB, >90% reduction from the 2.4 GiB baseline, <1 ms mean enqueue overhead per decision and zero essential event loss under normal load, without score or capability changes.

### V8.8.1 — Runtime reliability and instrumentation corrections (F2/F5/F7/F8)

- **Status:** Implemented with deterministic unit coverage; no gameplay or live inference was run.
- **Tactical fallback:** Managed SGLang accepts an explicit Python interpreter. Failed startup/warm-up disables tactical requests while CPU/program/strategic paths continue; a bounded endpoint health check is required before recovery. Startup errors preserve interpreter, command and log location.
- **Image lifecycle:** HTTP inference consumes the current immutable frame bytes directly. Missing optional historical screenshots no longer block inference, VLM history does not delete capture-store-owned paths, and per-episode RAM frame storage is released after episode consumers finish.
- **Trace and model records:** Lean request/response identities are deduplicated, queued payloads are deep snapshots, write/flush failures and essential event loss are counted, tactical events enter the authoritative trace, and tactical metrics in benchmark results are bounded summaries.
- **Evidence:** Lean strategic screenshot references point to frame/observation identities instead of writing a second copy. Selected screenshot retention reports success only after the asynchronous archive confirms the file exists, and reserves part of the 100-image budget for prioritized events.
- **Validation:** Mock tests cover profile selection, tactical disabled/failure/recovery state, interpreter override, in-memory HTTP image encoding, capture-path ownership, lean record deduplication and payload snapshots. Runtime SGLang compatibility, actual tactical dispatch effectiveness, slow-storage behavior, and storage/overhead targets remain for a later authorized benchmark.

### V8.8.2 — Remaining tactical and lean-runtime corrections (F1/F2/F5/F7/F8/F9)

- **Status:** Implemented with deterministic unit coverage; no gameplay benchmark, ABTI run or live inference was performed.
- **Tactical context:** Prompts read objective text from the validated objective schema, use strategic/public-goal fallbacks, describe actions and observed outcomes in natural language, and include only confirmed mechanics relevant to the current scene and objective.
- **Image ownership:** Lean observations retain compressed frames in a bounded RAM store. Active VLM requests, proposals and controllers lease required frames; path-only consumers materialize on demand. Missing optional history is filtered before inference, and virtual screenshot paths no longer assume membership under the episode artifact directory.
- **Dispatch and inference:** Tactical dispatch metrics originate in the authoritative physical-input callback and deduplicate per child execution. Submitted requests receive terminal records; unavailable endpoint probes and skipped work have distinct events, and episode cleanup drains active inference before reset.
- **Lean instrumentation and evidence:** Lean decision records retain phase and image-materialization timing without copying cumulative snapshots. The evidence queue remains bounded and allows higher-priority final/failure evidence to replace lower-value images while keeping published references tied to successful files.
- **Validation:** Full unit suite recorded in `docs/experiments/V8.8.2.md`. SGLang compatibility, multi-game gameplay behavior, storage reduction, and measured instrumentation targets require later authorized runtime evaluation.

### V8.8.3 — Gameplay capability corrections and ABTI reliability (F1/F2/F4/F7/F8/F9)

- **Status:** Implemented with focused tests. A local multimodal Qwen smoke passed; no gameplay benchmark or full ABTI run was made.
- **Tactical model:** The managed server now launches with the selected interpreter's `bin` directory on `PATH`, so the cached isolated SGLang environment can invoke `ninja` for FlashInfer warm-up. It serves instruction-tuned `Qwen/Qwen3.5-0.8B` in BF16 with thinking disabled. Keep the runtime server configuration and smoke details in `experiments/V8.8.3.md`.
- **Objective/reward discovery:** Screenshot-backed objective claims with omitted provenance are bound to the current request observation before strict validation; explicit stale IDs remain rejected. Objective initialization and indicator discovery precede non-urgent lifecycle/rejection investigations, use bounded retries, and send prior validation/extraction failures back to the next request. Missing, invalid and scheduled capability outcomes now have trace evidence.
- **Lifecycle/rejection:** Numeric HUD evidence can confirm active gameplay only when its OCR source is fresh and from the current episode. Repeated rejection cues deduplicate against the physical dispatch/cue pair. The retained Off Line title/active frames and representative frames from the other games are committed as small local regression fixtures.
- **ABTI:** The B-03 checker accepts only six-decimal historical aggregate presentation rounding; F1-01 follows the actual objective reward capability; incomplete references are excluded; reports include storage, instrumentation, tactical runtime and per-request-type counts. Zero qualifying failures are not reported as a failure.
- **Performance evidence:** The 73 missed Cavebots boundaries in `20261203_1738` have no per-phase spans in that historical trace, so their cause cannot be assigned to recognition, CPU selection, arbitration or writing. Current decision records carry these spans for the next run. No speedup is claimed without new measurements.
- **Validation:** Focused lifecycle/objective/ABTI/tactical tests passed before the full suite; final count is recorded in `experiments/V8.8.3.md`. A standard gameplay benchmark and full ABTI analysis remain separate validation activities.

### V8.8.4 — Runtime and benchmark correctness (F1/F2/F4/F7/F8/F9)

- **Status:** Implemented with unit and integration-path regression coverage. No gameplay benchmark, ABTI inference, model training or live inference was run.
- **Rejection evidence:** Recognition events preserve the source OCR observation/frame/timestamp or the current visual signature frame. Dispatch history covers asynchronous recognition delay and attribution considers only physical inputs before the cue capture boundary; ambiguous matches remain unattributed.
- **Objective scheduling:** Indicator discovery requires a committed objective model. Objective and indicator attempts have independent bounded retry counts; successful registration, material objective changes and scene transitions reset indicator discovery. Lifecycle intervention remains urgent while fair scheduler turns leave other capabilities reachable.
- **Tactical readiness:** `/models` must advertise the configured tactical model for both initial and recovery readiness checks. Child PATH uses the configured interpreter's actual virtual-environment directory, including symlinked Python executables.
- **Lifecycle arbitration:** Numeric gameplay HUD evidence cannot override fresh terminal, loading or overlay evidence. Evidence remains bound to source frames and lifecycle transitions after inputs require post-dispatch observations.
- **Benchmark and ABTI:** Completion and coverage are checked per repetition; repeated comparisons retain every eligible episode and full precision, while historical six-decimal aggregates remain compatible. Tactical operational status requires successful gameplay inference. Reports include capture/preprocessing/worker throughput, frame age, drops and inference frequencies. The Git-tracked `abti/<run-id>/` mirror contains Markdown reports only; raw config/results and authoritative episode traces/metrics remain under `data/experiments/`.
- **Validation:** The complete unit-suite result is recorded in `experiments/V8.8.4.md`. Performance and live-game recognition claims remain unmeasured until a separately authorized benchmark.

### V8.8.5 — Lifecycle correctness and ABTI evidence reliability (F2/F7)

- **Lifecycle evidence:** Lifecycle transitions use the source capture timestamp, observation, frame and episode of the evidence. Delayed OCR captured before a newer physical lifecycle action cannot confirm the transition. Current visual, OCR and positive gameplay evidence share freshness, confidence, specificity and source-identity arbitration; current terminal, loading and overlay evidence takes precedence over generic gameplay signals.
- **Compressed artifacts:** Deterministic analysis, investigation retrieval and reference discovery support raw JSON/JSONL, gzip and ordered multipart gzip. Published manifests, when present, are verified against decompressed SHA-256; absent chunks, corrupt streams and incomplete manifests are reported explicitly.
- **Report mirror:** The Git-tracked `abti/<run-id>/` directory stores Markdown reports only. Analysis JSON and raw traces remain in the benchmark artifact directory. Legacy report Markdown was copied from 23 retained local runs; no raw traces were retained in the mirror.
- **Sensitive data:** The raw-artifact publication helper evaluates credential fields together with their values. Empty, null, boolean, redacted and environment-reference values are allowed; detected values are reported with field paths and categories only. Automatic raw-artifact publication is disabled.
- **Backfill:** Retained local benchmark evidence is republished with compact gzip/multipart representations, prioritizing `20261203_1844`; individual reports record the actual backfill coverage and any withheld or missing evidence.
- **Validation:** Deterministic tests cover delayed OCR, lifecycle evidence arbitration, gzip/multipart integrity, harmless credential fields, interrupted publication and partial-to-complete updates. The full unit-suite result is recorded in `experiments/V8.8.5.md`. No gameplay or inference validation is part of this milestone.

### V8.8.6 — Objective-first CPU learning and causal action effects (F4/F8/F9)

- **Objective reward:** Objective progress, controllability and visual exploration are separate evidence components. Unknown objective evidence remains explicit; bounded novelty, controllability and advice cannot rescue a confirmed objective regression. Objective reward can rank dynamic candidates without visual trial counts. Positive, negative, neutral and unknown outcomes are counted independently, and repeated observations of one trial update one normalized trial estimate.
- **Action selection:** All CPU, mechanics, survival, behavior, tactical and stagnation choices share finite UCB scoring and candidate rejection eligibility. Confirmed strong rejection excludes a candidate while applicable alternatives exist; if all candidates are penalized, the least-penalized alternative remains selectable. Decision traces expose objective, exploration, controllability, strategic, tactical, mechanics, causal and rejection score terms.
- **Causal effects:** Episode-local learning compares tracked entity snapshots across observations, uses idle intervals as environmental-motion evidence, requires physical dispatch provenance and unique trial attribution, preserves ambiguous effects as unknown, and increases confidence only with repeated support. Confirmed relationships influence future candidate ranking and action duration. Indicator changes continue through the objective reward attribution pipeline.
- **Dependencies:** V8.2 objective indicators and reward attribution; V8.3 contextual action identities; V8.6 frame/entity provenance; V8.8.5 lifecycle/action evidence timestamps.
- **Validation:** Focused regressions cover objective progress versus regression, unknown outcomes, no-visual-trial ranking, finite scoring, rejection in normal and stagnation selection, repeated outcome accounting, idle animation, attributable and ambiguous entity effects, delayed capture provenance, and learned preferences. Four-game benchmark evidence and ABTI comparison with V8.8.5 are in `experiments/V8.8.6.md`; score changes are associations, not causal proof. The explicitly requested `20261204_0754` report mirror also publishes checksummed raw config, results and episode traces; this is a run-specific exception to the Markdown-only mirror policy for prior runs.

### V8.8.7 — Strategic objective initialization, fair scheduling and guidance management (F1/F5/F8)

- **Hypothesis:** Initializing an agent-visible provisional objective before the first decision, scheduling validated objective understanding early, and keeping diagnostic findings separate from active gameplay strategy will reduce unproductive startup time and prevent capability investigations from erasing or starving useful guidance.
- **Scope:** Adapt the initial strategic response to preserve independently valid objective, sub-objective, approach, action guidance, indicator claims and mechanics hypotheses. Register indicator definitions only after objective association, current observation provenance and extraction contract validation. Correlate discovery, registration, measurement, reward, attribution and learning with their originating request. Keep bounded objective/indicator retries, indicator health confirmation, diagnostic low-yield ranking, request fairness, persistent strategy and independently fresh tactical guidance. Record expected deliverables and validation criteria for all strategic requests.
- **ABTI:** Adds E-05 startup timing thresholds (provisional objective before first decision, objective request within 2s, validated objective within 15s, actionable guidance within 20s) and E-06 temporal association between applicable strategic guidance and subsequent attributed beneficial progress. E-06 reports association only and does not claim causality.
- **Dependencies:** V8.8.5 strategic minimal-coaching integration and the V8.8.6 objective/reward evidence pipeline.
- **Acceptance:** Production adapter and component-validation regressions pass. Run `20261204_0917` provided a provisional objective before each first decision, recorded 87 strategic requests, and showed 2,942 candidate-score changes and 1,753 changed selections. It did not meet startup timing consistently and produced zero valid attributed objective rewards or CPU reward updates. The tactical server failed to start, making V8.8.5 comparison historical rather than controlled. The post-run provenance/partial-validation fix awaits a subsequent authorized gameplay validation.

### V8.8.8 — Tactical action proposals, adaptive visual evidence and outcome-calibrated arbitration (F2/F5/F7/F8/F9)

- **Hypothesis:** Letting the fast tactical model add safe action candidates, inspect high-resolution crops, and earn authority from verified outcomes will improve immediate gameplay decisions beyond fixed CPU candidate selection and static tactical preference.
- **Scope:** Keep numeric candidate selection as the low-latency control. Add a discriminated structured response for candidate, keyboard/mouse action, tracked entity, normalized target, movement direction, optional corroboration findings and reasoned abstention. Validate against the live controls, scene, target freshness, viewport, duration and action contract before registering proposals in the shared CPU pool. Provide a 384px overview, up to four 512/768px target and UI crops, normalized coordinates, fresh entity identifiers and optional temporal evidence. Adjust advisory/preferred/intervention authority using contextual, physically dispatched outcomes, target evidence, recommendation age, CPU alternative confidence, mechanics and urgency. Keep the CPU executor authoritative and inference asynchronous.
- **Experiments:** A disables tactical inference; B uses the numeric 384px baseline; C uses structured proposals and adaptive overview/crop inputs with up to 768px detail. All other profile fields, games, duration, seed, run count, strategic model, artifact profile and implementation revision are matched. B/C are considered operational only when the local model server is ready and successful gameplay inference is recorded.
- **ABTI:** T-04 reports queue, preprocessing, inference, capture-to-completion, capture-to-arbitration and arbitration-to-dispatch latency against a 200ms p95 capture-to-arbitration target. T-05 separates CPU agreement from changed selection, dispatch, attributed outcome class, abstention reasons, visual findings and view counts.
- **Dependencies:** V8.6 immutable frame provenance and visual workers; V8.7 local tactical HTTP/SGLang inference; V8.8 bounded lean trace and benchmark artifacts; V8.8.6 objective/causal learning; V8.8.7 provisional objective and durable guidance.
- **Validation:** Unit fixtures cover all proposal types, invalid controls, crop coordinate transforms, target freshness, authority adaptation/interruption, outcome attribution and abstention. A local cached-model SGLang smoke validates BF16 multimodal structured decoding with HF offline mode. The A/B/C four-game reports determine score, progress, latency, GPU and decision effects. Resolution effects are mixed within C's overview-plus-crops policy; standalone 512-versus-768 causal effects are not inferred from this three-profile comparison.

### V8.8.9 — Restore gameplay execution and correct evidence accounting (F2/F4/F7/F8/F9)

- **Hypothesis:** Keeping CPU action trials alive long enough to observe outcomes, confirming active play from fresh post-input visual change, measuring independently anchored indicators during lifecycle uncertainty, and reconciling full-trace decisions with execution records will restore effective control and make ABTI evidence trustworthy.
- **Scope:** Defer stagnation-driven trial termination to unified action arbitration; keep directional `set_keys` ownership for a minimum 0.8-second evidence window and avoid releasing unchanged held input at a decision boundary. Confirm active gameplay only after two changing agent-visible frames following actual dispatched/held input, unless higher-specificity title/terminal evidence applies. Allow objective extraction during lifecycle uncertainty only when current OCR/visual anchors support that specific indicator; trace skip reasons. Preserve tactical recommendation provenance and periodically allow fresh, applicable recommendations to influence execution for outcome collection. Add full-trace action-cancellation reporting, top-level decision-action opportunity accounting, full-trace tactical decision influence, and held-input control-time reporting. Include cancellation reason in executor outcomes.
- **Dependencies:** V8.8.5 immutable evidence, V8.8.6 CPU objective/rejection learning, V8.8.7 persistent objectives/guidance and V8.8.8 tactical recommendations.
- **Implementation evidence:** V8.8.8 trace reconstruction found 5,984 `sustained_stagnation` trial ends in A; 5,955 of 5,971 terminal action executions were canceled, with 16 completed. All four games recorded zero confirmed active gameplay and no indicator measurements/rewards. ABTI read `hybrid.cpu_action` although the actual selected action was at the decision payload's top level, and bounded tactical metrics hid decisions present in the trace.
- **Validation status:** Focused deterministic regressions and the complete unit suite validate code paths. Per owner instruction, no benchmark was rerun. Therefore restored gameplay control, lifecycle time, objective reward attribution, tactical effectiveness, score impact and runtime latency remain unverified. The historical Cavebots error/result mismatch cannot be reconstructed from missing trace events; new cancellation reasons improve future evidence.

### V9 — Official Kaggle GGA runtime integration (F1–F9 execution foundation)

- **Hypothesis:** Running one shared GCA `Agent.step(obs, tools)` adapter through both the official local runner and Kaggle `GGAInferenceServer` will align local experiments and submissions on observation/action semantics. Shipping the model and dependencies for offline inference will make that adapter usable in the network-isolated competition environment.
- **Scope:** Pin the official runtime source/API and use its actual observation/action types, browser, lockstep clock, action-program lifecycle and scoring. Provide a shared adapter that builds GCA context dynamically from public game descriptions, controls, viewport and tools; keeps asynchronous GCA workers alive behind the synchronous agent API; and exposes `gca-only` and starter-specialist `submission` routing. Make the official local runner the default ABTI path while retaining the legacy runner for migration comparisons. Package a Kaggle `agent.py` entry point that imports this same adapter and is loaded by the official `GGAInferenceServer`. Define an offline deployment bundle for model weights, tokenizer/configuration, Python dependencies and any local inference server; startup must not require internet access. Keep model selection configurable and preserve the model-independent harness.
- **Runtime pin:** Kaggle starter notebook `docs/gga-starter.ipynb`; public harness revision `5069720c6bd5b522081fedc2257be4952b14ae92`, described as `v0.1.3-266-g5069720`; protocol API `1.3`. The 1.1 GB local checkout is provided as `official_kaggle_gga/` or `GCA_GGA_RUNTIME_PATH` and excluded from Git; `catalog/gga_runtime.json` records the pin.
- **Routing:** `gca-only` is the default across all games. `submission` routes the four published IDs to the original starter solvers and other IDs to GCA. Solver source is retained from the starter notebook with its credits; it is imported lazily.
- **Acceptance:** Automated tests use the pinned runtime's real `Observation`, `Action`, tool schemas, validator and starter specialists. The same adapter loads through both the local official runner and `GGAInferenceServer`; a consecutive multi-game test confirms episode reset and worker cleanup. A Kaggle-format bundle loads the selected model and agent with internet disabled, and its dependency/model manifest is reproducible. The local runner completes all four public games; finite score coverage is required for gameplay-performance acceptance. Agent observations and prompts exclude evaluator state. Artifacts record runtime/model identity and measured startup, inference, decision and action latency. Compare with the legacy path only where scoring and metrics are compatible, and label other comparisons as contextual.
- **Current status:** Runtime discovery/pinning, shared adapter, default ABTI runner and starter-specialist routing are implemented. Protocol and adapter tests pass. Run `20261206_1136` completed four local official episodes, but the participant checkout omits `gga.readers`, so score coverage was 0/4 and the aggregate is not a gameplay-performance result. Kaggle `GGAInferenceServer` execution, offline model/dependency packaging, finite-score local evaluation and cross-interpreter packaging remain open. The repository's Python >=3.15 environment and Kaggle's supplied interpreter must be reconciled before submission readiness.

### V10 — Spatial understanding and world modelling (F2/F3/F6/F7)

- **Scope:** Build game-independent image algorithms and confidence/provenance-aware episode world state. Identify the player by correlating confirmed physical inputs with subsequent entity motion; estimate global camera motion with phase correlation and compensate entity tracks before estimating velocity, direction and trajectories. Track entities and relative spatial relations, adapt estimates of movement speed, acceleration, inertia and input delay, predict interceptions/collisions, and plan collision avoidance. Reconstruct grids or navigable regions where visual evidence supports them; perform resource-aware pathfinding from observed costs, goals and constraints. Simulate bounded alternative movement sequences over short horizons. Expose reusable parameterized movement, steering, pursuit, interception, evasion, alignment, position-maintenance and navigation behaviors to the CPU selector. Strategic requests may compose these existing behaviors using validated conditions, priorities and sequences; the runtime does not execute model-generated code. Supply strategic reasoning with bounded recent frames and optional difference images when temporal change is decision-relevant.
- **Reference implementations:** The available notebook `docs/gga-starter.ipynb` contains a CPU adaptive explorer, an `ArcadeTracker` using simple motion priors, an Off Line visual horizon planner, a Blarglike grid/battery pathfinder, and a Cavebots visual builder. Use these as algorithm and fixture references; generalize their image evidence, motion estimation and cost models across games. Do not carry their game-ID-specific policies into the shared perception/world-model interfaces.
- **Dependencies:** V8.1 visual signatures, V8.2 indicators, V8.3 action context and V8.4 tracking/control primitives; V6.5 trace artifacts; validated V9 observation timestamps, viewport transforms and action semantics.
- **Acceptance:** Annotated multi-game fixtures establish player-identification accuracy from action/motion correlation, camera-motion error, entity detection/tracking precision and recall, ID stability, velocity/trajectory error, prediction horizon quality, grid/navigation reconstruction, path cost and short-horizon threat avoidance. Declarative behavior-plan tests prove that model output is validated, preconditions are checked, actions come only from native behavior implementations, and execution is re-evaluated or interrupted on fresh evidence. Tests cover moving cameras, uncertain associations, occlusion, scene changes, resource budgets and missing motion evidence. Processing stays within the measured real-time budget, temporal context remains bounded and evaluator fields remain isolated. Demonstrate transfer on games not used for tuning.
- **Current evidence and remaining gate:** V10.1–V10.2 spatial algorithms and native behavior interfaces have deterministic fixtures. The corrected V10 gameplay run emitted spatial updates below 12 ms P95, but the existing entity-discovery path produced no entity definitions, player identities or navigation outputs, so gameplay effectiveness was not exercised. The V10.2.58 declarative detector/behavior regression demonstrates the Off Line sequence-8675 control logic using a synthetic frame matching the recorded color rules; the original screenshot was not retained. V10 must not be treated as performance-validated until source-grounded tracks are produced, score regressions are investigated, and held-out transfer is measured. See `experiments/V10.md`.

### V11 — Persistent skills and cross-game reuse (F4/F6/F9)

- **Scope:** Persist validated mechanics, action sequences, macros, native reusable behaviors and visual skills with provenance, applicability, required controls, expected outcomes, confidence and measured performance. Build on the reusable movement, steering, interception, evasion and navigation primitives established in V10. Retrieve, adapt and compose relevant skills for unfamiliar games with versioning, expiry, contradiction handling and removal paths.
- **Dependencies:** V8.3 validated mechanics and contextual learning, V8.4 execution programs, V8.5 controller assessment, V10 world models and V9 execution/observation parity.
- **Acceptance:** Held-out evaluation reports skill retrieval precision, adaptation success/cost, native behavior execution reliability, reuse frequency, objective progress, score and negative transfer against a no-library baseline. Persisted skills remain bounded, provenance-backed, removable and compatible with V10's behavior applicability and outcome monitoring interfaces.

### V12 — Performance and policy optimization (F5/F7/F8/F9)

- **Scope:** Identify real-time, frame-driven and turn-based interaction from timing, control-response and observation evidence, with confidence and a safe fallback. Select corresponding execution policies (input holds, discrete actions, observation/wait cadence and batching) without violating the official GGA action grid or input-safety rules. Adapt strategic reasoning depth and model token budgets to situation complexity, uncertainty, urgency and recent model utility while preserving asynchronous CPU control. Reuse V8.3/V8.5 visual progress and stagnation evidence to tune reassessment triggers, separating verified objective movement from animation and noise. Optimize controller parameters, action policies, strategic intervention and exploration/exploitation using accumulated objective evidence; transfer only demonstrated applicable skills and measure learning efficiency. Model training remains outside this roadmap.
- **Dependencies:** Validated V8.2–V11 reward, contextual learning, strategy/controller selection, spatial models and persistent skills; V9 timing and action semantics.
- **Acceptance:** Paired held-out comparisons report tempo-classification accuracy and calibration, policy choice, missed decision boundaries, input/action reliability, reassessment precision/recall and delay, model-call/token use, objective progress, score distributions, transfer frequency, learning efficiency, coverage and runtime cost. Demonstrate repeatable aggregate benefit without material per-game regressions, preserve the 200 ms official execution contract where required, and maintain offline competition execution.

## Milestone migration from revision 1.0 to revision 2.0

| Previous milestone | Revision 2.0 disposition |
|---|---|
| V8.0 structured objectives | Preserved as V8.0; implementation and historical benchmarks retained. |
| V8.1 lifecycle/rejection | Preserved as V8.1; stable ABTI IDs and historical evidence retained. |
| V8.2 visual algorithms/world modelling | Reassigned to V9 to allow reward, learning, objective evaluation and control milestones to be tested incrementally first. |
| V9 mechanics discovery/controller library | Split: active mechanics hypothesis testing moves to V8.6; reusable library moves to V10. |
| V10 objective-aligned rewards | Moved earlier to V8.2; it becomes a dependency for V8.3, V8.5, V8.7 and V8.8. |
| V11 controller optimization/transfer | Preserved as V11, dependent on validated V8.2–V10 capabilities. |
| V8.2–V8.5 staged sequence | Restored: rewards (8.2), context learning (8.3), objective programs (8.4), independent objective evaluation (8.5). |
| New staged milestones | Added V8.6 mechanics experimentation, V8.7 adaptive strategy and V8.8 evidence-based controller selection. |

Version labels in completed runs, experiment directories, benchmark rows and issue IDs are historical identities and must not be renamed. The revision 2.0 mapping above remains the record of that plan; revision 2.1 consolidates its uncompleted capability scopes as follows.

## Milestone consolidation from revision 2.0

| Revision 2.0 milestone | Revision 2.1 disposition |
|---|---|
| V8.2 objective-aligned rewards | Preserved as completed V8.2 and the reward foundation for V8.3 onward. Historical configuration and results are unchanged. |
| V8.3 context-specific learning | Expanded into canonical V8.3 contextual learning and active mechanics discovery. |
| V8.4 sustained objective macros/controllers | Preserved and expanded with reactive visual control as V8.4. |
| V8.5 independent objective evaluation | Incorporated into V8.5's objective-quality and strategy evaluation criteria. |
| V8.6 active mechanics experimentation | Moved into canonical V8.3 to pair hypothesis testing with contextual learning. |
| V8.7 adaptive strategic planning | Consolidated into V8.5. |
| V8.8 evidence-based controller selection | Consolidated into V8.5. |
| V9 reusable visual algorithms/world modelling | Renamed spatial understanding and world modelling; scope remains V9. |
| V10 reusable mechanics/controller library | Reframed as persistent skills and cross-game reuse; scope remains V10. |
| V11 controller optimization and cross-game transfer | Renamed performance and policy optimization; skill transfer remains included. |

Completed run labels and experiment identities remain immutable. V9 and later milestones are explicit profiles with their own benchmark histories. The unversioned ABTI benchmark command follows the central default profile, currently V10.2.60; historical V10.2 and V10.2.0 artifacts and comparisons remain unchanged.

## Roadmap-aware ABTI and progression

ABTI distinguishes **DEFECT** (incorrect existing behavior), **CAPABILITY_GAP** (implemented behavior does not meet its declared function), **ROADMAP** (a capability not yet in scope), **OPTIMIZATION** (measurable efficiency opportunity) and **INVESTIGATION** (cause unresolved). Each finding retains its stable ID, evidence, first/latest run, current/future milestone association, owner-reviewed status and verification evidence. A broader capability gap must not be disguised as a current implementation defect; conversely a confirmed defect in an existing capability is fixed and verified before relying on it as a later milestone dependency.

Current V8.1 evidence remains in [`abti-issues.md`](abti-issues.md): V81-01 is implemented pending benchmark verification; V81-02 and V81-03 remain under investigation; V81-05 lifecycle progression and V81-06 rejection effectiveness remain progression blockers until their documented acceptance criteria are demonstrated. Their stable IDs and original evidence are preserved. ABTI may propose associations and target versions but does not edit this roadmap, change blocker status or approve scope. Project-owner review is required for roadmap changes.

New ABTI classifications should associate evidence with the narrowest applicable milestone: V8.2 objective reward extraction; V8.3 contextual action learning and mechanics experiments; V8.4 sustained/reactive execution; V8.5 strategy and controller selection; V9 official runtime compatibility; V10 spatial/world modelling; V11 persistent cross-game skills; V12 performance/policy optimization. If a finding is a current defect, retain the current-version correction target and record a later milestone only as a dependency or follow-on capability.

## Independent workstreams

- **Dataset acquisition:** DS-01–DS-05 remain independent of the harness roadmap. DS-01 has ten validated games, one per category; later quotas and gates are in [`datasets/roadmap.md`](datasets/roadmap.md) and [`experiments/DS-01.md`](experiments/DS-01.md) (see also `docs/datasets/roadmap.md` where maintained).
- **Local VLM benchmarking:** local model/profile, context and runtime compatibility work remains separate, tracked in `experiments/V3.md`, `experiments/V6.3.md` and `experiments/V6.4.md`. Successful local inference can enable harness experiments but is not itself a gameplay capability milestone.
- **Model training:** outside the current roadmap.
