# V8.1 and V8.2 Gameplay Improvements — Implementation Tracker

Statuses are `pending`, `implementing`, `implemented`, `validated`, or `blocked`.
`validated` requires the stated offline/fixture checks; live gameplay acceptance
remains pending until an explicitly authorized benchmark. Historical gameplay
artifacts and scores are preserved.

| TODO | Status | Dependencies | Changed files / implementation evidence | Validation evidence | Remaining issues |
|---|---|---|---|---|---|
| TODO-01 Reward confidence | implemented | TODO-35, TODO-07, TODO-09 | `harnesses/rewards.py`, `harnesses/hybrid.py`, CPU learner | `tests/test_objective_rewards.py`; dimensions tested independently through `AdaptiveExplorer` | Defaults accepted in unit fixtures; per-game calibration pending |
| TODO-02 CPU reward integration | implemented | TODO-01, TODO-05, TODO-06 | `harnesses/cpu/adaptive_explorer.py` | `test_cpu_learning_applies_objective_component_once_and_changes_preferences`; full suite | Gameplay uplift unmeasured |
| TODO-03 Color segmentation | validated | TODO-30, TODO-32 | `harnesses/cpu/perception.py`, reward extractor | `tests/test_cpu_perception.py`: RGB/HSV masks, connected components and monotonic fill | Real HUD ranges need labels |
| TODO-04 Lifecycle-uncertain extraction | implemented | TODO-09, TODO-10, TODO-15 | `harnesses/rewards.py`, hybrid lifecycle integration | Lifecycle applicability states and anchors are evaluated before async extraction | Saved gameplay replay pending; terminal indicator definitions remain game-specific |
| TODO-05 Reward attribution | implemented | TODO-06, TODO-09, TODO-10 | `harnesses/rewards.py`, `harnesses/cpu/adaptive_explorer.py`, `gca/gga_benchmark.py` | CPU trial IDs now flow from candidate selection into each dispatched trace event; reward tests group repeated physical dispatches from one trial while preserving ambiguity across trials | Long-delay windows and held-input grouping still need labelled gameplay calibration |
| TODO-06 Original execution context | implemented | TODO-02, TODO-05 | Hybrid dispatch and explorer feedback | Dispatch records retain selection context through `context_resolver` | Delayed-context changes need dedicated regression fixture |
| TODO-07 Type/method compatibility | implemented | TODO-35 | Reward model and registration | Registration rejects unsupported value-type/method combinations with diagnostics | Full Cartesian contract matrix remains to add |
| TODO-08 Event semantics | implemented | TODO-07, TODO-09 | Reward interpretation | Event occurrence requires an expected value and explicit reward polarity | Appearance/disappearance fixture coverage remains limited |
| TODO-09 Indicator applicability | implemented | TODO-07, TODO-15 | Indicator schema and runtime checks | Runtime checks lifecycle, scene, objective, screenshot and required anchors | Live VLM discovery quality remains uncertain |
| TODO-10 Indicator revisions | implemented | TODO-09 | Indicator registry and async result lifecycle | Material revisions cancel pending jobs and establish fresh baselines | Dedicated late-result race test remains |
| TODO-11 Indicator rediscovery | implemented | TODO-10 | Per-indicator extraction health | Per-indicator rolling validity now triggers bounded indicator rediscovery routing | Actual refinement quality needs labelled extraction-health fixtures |
| TODO-12 Reward-aware coaching | implemented | TODO-05, TODO-06 | Hybrid coaching context | V8.2c coaching separates attributed, passive/unattributed, ambiguous and uncertain outcomes | Prompt impact unmeasured |
| TODO-13 Region-change extraction | implemented | TODO-07, TODO-09 | Reward extraction and perception | Configurable color-channel region difference retained as visual evidence | Labeled transition semantics and objective alignment need fixtures |
| TODO-14 OCR extraction | implemented | TODO-07, TODO-32 | Async OCR extraction | OCR confidence, preprocessing, integer/decimal/percentage/ratio parsing and bounds | Mock TSV ratio parser tested; real OCR fixtures and engine availability remain |
| TODO-15 Lifecycle confirmation | implemented | Existing V8.1 lifecycle code | `harnesses/lifecycle.py`, `harnesses/hybrid.py` | Evidence chain spans learned signature, current-frame match and lifecycle state; focused existing V8.1 tests and full suite pass | Live gameplay confirmation pending |
| TODO-16 Macro compilation regression | implemented | TODO-18 | Response adapter, macro compiler/admission traces | Raw V8.1d run re-audited: all 68 failed admission before compiler; report corrected and typed-compiler stage now counted separately | No compiler failure was evidenced; valid/invalid compiler fixtures remain |
| TODO-17 Coaching influence | implemented | TODO-02, TODO-18 | Guidance commit, applicability and selection telemetry | Per-decision trace distinguishes accepted, applicable, score-modified and changed selection | Run reported zero CPU decisions influenced; no live impact measurement |
| TODO-18 Request routing | implemented | TODO-15, TODO-19, V8.2 discovery | `harnesses/hybrid.py` scheduler | Shared mandatory/profile routing and bounded lifecycle/rejection budgets added | Expanded fake-clock budget tests remain; no live scheduling measurement |
| TODO-19 Rejection discovery/attribution | implemented | TODO-17 | Hybrid rejection routing and physical dispatch matching | Hint dispatch union and zero-penalty ambiguity handling; source carries cue/action/penalty correlations | Fresh runtime onset validation pending |
| TODO-20 Input cleanup | implemented | None | `env/action_executor.py`, ABTI R-08 | Release result contains per-key/button success; ABTI R-08 reads explicit release outcomes | Runtime evidence pending |
| TODO-21 Inference failure classification | implemented | None | Hybrid request lifecycle / ABTI | Explicit failure classes and request-linked terminal events added | Provider-specific retry/cancellation fixtures remain |
| TODO-22 Correct fill measurement | validated | TODO-03, TODO-30 | Shared color mask and fill primitives | `test_fill_length_is_monotonic_for_left_anchored_bar`; full suite | Real HUD calibration pending |
| TODO-23 Survival assessment | implemented | TODO-04, TODO-24 | `harnesses/cpu/tracking.py`, `harnesses/cpu/adaptive_explorer.py`, `harnesses/hybrid.py` | Health loss, approaching threats, lifecycle failure and active-survival duration feed bounded semantic CPU context; tracking and candidate-pipeline tests pass | Entity and health definitions must be configured; no live Cavebots effectiveness evidence |
| TODO-24 Object detection/tracking | implemented | TODO-03, TODO-30, TODO-32 | Shared CPU perception module | `tests/test_visual_tracking.py`: identity, velocity and brief occlusion | Detection descriptions require VLM/user configuration; general accuracy unmeasured |
| TODO-25 Dynamic CPU candidates | implemented | TODO-23, TODO-24, TODO-27 | `AdaptiveExplorer`, `harnesses/hybrid.py` visual entity configuration | Configured color/region entity descriptions now run on cached screenshots and feed stable target/resource/threat candidates; integrated regression test passes | Detector descriptions are configured from trusted agent knowledge; candidate score impact unmeasured |
| TODO-26 Reactive path following | implemented | TODO-24, TODO-25 | `harnesses/cpu/behaviors.py`, `harnesses/generated_controller_worker.py`, `harnesses/generated_controller.py` | Shared `follow_path_step` is exposed through the isolated controller `vision` API; endpoint, movement, bounded-input and Docker worker tests pass | No Off Line replay or gameplay-effect measurement |
| TODO-27 Context-specific learning | implemented | TODO-02, TODO-24, TODO-25 | Context key and hierarchical statistics | Quantized movement, novelty and semantic role context with hierarchical fallback tested using moving visual entities | Context generalization unmeasured |
| TODO-28 Productive execution persistence | implemented | TODO-23–TODO-27, TODO-02 | `harnesses/cpu/programs.py`, `harnesses/hybrid.py` | Macro/controller progress, expected outcomes, applicability, attributed physical actions and rewards are tracked; repeated confident controller regression terminates ownership and returns CPU fallback; tracker lifecycle tests pass | Macro progress is reward-evidence driven; sustained gameplay benefit pending |
| TODO-29 Active mechanics discovery | implemented | TODO-05, TODO-07, TODO-28 | `harnesses/cpu/programs.py`, `harnesses/hybrid.py` | Candidate-bound mechanics hypotheses are requested, registered, prioritized and updated only from attributed execution evidence; actual-input gate and confidence updates are tested | Hypothesis proposal quality and cross-game reuse unmeasured |
| TODO-30 Multi-resolution perception | implemented | TODO-32 | `harnesses/cpu/perception.py`, `visual.py` | `ImageRepresentation` preserves source dimensions and coordinate transforms | Intermediate/higher resolutions are available but consumer selection is not centrally scheduled |
| TODO-31 Higher-frequency capture | implemented | TODO-32, TODO-38 | CDP screencast adapter and frame buffer | Optional bounded CDP screencast buffer, freshness API and frame acknowledgement covered by mocked test | Not wired to observation source; actual headless FPS requires authorized browser run |
| TODO-32 Shared image processing | implemented | None | `ObservationImageCache` and prepared representations | Bounded image cache reused by visual features, reward extraction and lifecycle templates | Some screenshot consumers still decode independently |
| TODO-33 Matched benchmark preparation | implemented | All implementation batches | `gca/gga_benchmark.py`, V8.2 experiment docs | Existing profile compatibility tests; matched commands documented | Benchmark execution explicitly deferred pending authorization |
| TODO-34 End-to-end reward validation | validated | TODO-01–TODO-14, TODO-35 | Production observation-to-learning tests | Production extraction→measurement→reward→attribution→learning path covered by objective reward fixtures | More delayed/revision/lifecycle cases remain |
| TODO-35 Labelled gameplay measurements | implemented | Existing saved screenshots/traces | `tests/fixtures/labelled_gameplay_measurements.json`, `tests/test_labelled_gameplay_measurements.py` | Four agent-visible screenshots have manual labels for score, health/lives, resources, progress, rejection and spatial cues; region validity and Off Line entity extraction are checked without evaluator data | This compact set verifies selected extraction paths, not statistically meaningful precision/recall across games |
| TODO-36 Gameplay diagnostic metrics | implemented | TODO-04, TODO-23, reward events | `tools/abti/runtime_evidence.py`, `tools/abti/analysis.py` | ABTI derives time to active play, active duration, deaths, recovery latency, score resets and active-time score rate, plus rewards by execution type; trace fixture test passes | No new run; metrics depend on available lifecycle and evaluator-side trace samples |
| TODO-37 Recognition/arbitration latency | implemented | TODO-30, TODO-32 | Hybrid/lifecycle timing attribution | Existing phase timing plus per-decision recognition/arbitration spans retained | Before/after timing requires a gameplay run |
| TODO-38 Screenshot initialization | implemented | TODO-32 | `env/browser_manager.py` CDP capture timings | `CDPScreenshotter.last_capture_timing_s` separates session, RPC, decode, normalize, persist | Initialization is not yet warmed before timed episode; live stage measurements pending |
| TODO-39 ABTI E-02 reporting | implemented | Existing ABTI E-02 result schema | ABTI finding formatting | E-02 reports branch, game, numerator, denominator, fraction and threshold | Full existing ABTI suite passes; historical classifications preserved |

## Batch log

- Validation: the previous implementation pass reported `477 passed`. Current
  focused integration checks cover CPU trial attribution, configured visual entity
  candidates, survival context, isolated-controller path following, execution
  progress, mechanics evidence, labelled screenshots, and ABTI diagnostics. The
  final full suite passed: `489 passed`, with one existing Starlette/httpx
  deprecation warning. `git diff --check` and Python compile checks passed. No
  gameplay benchmark or model inference was started.

- Completion pass: dispatched CPU actions now retain the source candidate trial ID
  for reward attribution; configured tracked entities feed dynamic CPU candidates;
  survival signals enrich the CPU context; isolated generated controllers can use
  the shared bounded `follow_path_step` helper; and macro/controller progress plus
  mechanics hypotheses retain execution evidence. Remaining items are measurement
  limitations and live gameplay validation, not unimplemented tracker rows.
- Gameplay benchmarks and model inference are not started by this initiative;
  benchmark configurations and commands will be prepared for later authorization.
