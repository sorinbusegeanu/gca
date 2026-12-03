# GCA Gameplay Improvements — Implementation Tracker

## V8.5 adaptive strategy and controller selection

| Capability | Status | Implementation and evidence | Remaining limitation |
|---|---|---|---|
| Intermediate objective selection | implemented | `objectives.py` selects retained objectives and advances after explicit completion evidence while preserving the primary model | Visual completion detection depends on currently available reward/screenshot evidence |
| Strategy outcome assessment | implemented | `strategy.py` classifies objective progress, completion, regression, sustained stagnation and uncertainty; strategy history is bounded to the episode | Attribution and strategy-quality calibration require gameplay evidence |
| Default-profile reassessment | implemented | `hybrid.py` enables event and periodic strategy reassessment in V8.1b; context includes objective rewards, mechanics, entities, survival, mechanism outcomes and prior strategies | No live intervention latency or inference-cost measurement |
| Execution mechanism recommendations | implemented | Structured reassessment can request CPU, macro, reusable behavior or controller execution; selected mechanism and contextual outcomes are recorded through existing validation/arbitration | Comparative mechanism effectiveness has not been measured; no gameplay run was authorized |
| Canonical V8.5 profile | implemented | `gga/gga_benchmark.py` makes V8.5 current while preserving V8.4 and earlier profiles | Benchmark intentionally not run |
| V8.5 deterministic tests | validated | Focused tests passed (128); full suite passed (562), with one existing Starlette/httpx deprecation warning; results recorded in `docs/experiments/V8.5.md` | Gameplay effectiveness remains unvalidated |

See [`docs/experiments/V8.5.md`](experiments/V8.5.md).

## V8.4 sustained execution and reactive visual control

| Capability | Status | Implementation and evidence | Remaining limitation |
|---|---|---|---|
| Objective-conditioned macro/controller lifecycle | implemented | Program definitions supply objective, expected progress, applicability, completion and failure predicates; current observation evidence updates `ExecutionProgressTracker`; the macro executor interrupts or completes programs and controller ownership hands back to CPU | Live condition quality and progress-based duration adaptation require gameplay validation |
| Productive macro persistence | implemented | Existing repeat queue rechecks original proposal applicability, current scene/objective, completion/failure, accumulated positive/negative reward, repetition limit and remaining cumulative duration; completion terminal state cannot requeue | No live contribution measurement |
| Reactive reusable CPU behaviours | implemented | `AdaptiveExplorer.update_visual_candidates()` resolves current entity tracks for follow, avoid, intercept, maintain-position, repeat-interaction and follow-path behaviours; path state persists between decisions | Detection/control quality has synthetic unit coverage only |
| Survival priority and coaching context | implemented | Fresh survival signal prioritizes avoidance candidates; active behavior, progress, entities and survival state are exposed to coaching context | Live threat response and resume behavior are unmeasured |
| Canonical V8.4 configuration | implemented | V8.4 is the centralized direct-runner and ABTI default; V8.3 historical profile remains available | Benchmark intentionally not run |
| V8.4 unit validation | validated | Focused tests cover current target resolution and stale-track rejection; complete suite result is recorded in `docs/experiments/V8.4.md` | Gameplay validation intentionally deferred |

See [`docs/experiments/V8.4.md`](experiments/V8.4.md) for the experiment record.

V8.4 validation: focused behavior/program/hybrid/profile tests passed (127); the
macro compatibility subset passed (85); the final complete suite passed **557**
tests with one existing Starlette/httpx deprecation warning. `git diff --check`
passed. No gameplay, benchmark, external inference or ABTI execution was run.

## V8.3 contextual learning and mechanics discovery

| Initiative | Status | Implementation and evidence | Remaining limitation |
|---|---|---|---|
| Contextual action outcomes and constraints | implemented | `harnesses/hybrid.py`, `harnesses/cpu/adaptive_explorer.py`, `harnesses/vlm/temporal_memory.py`; groups actual effects by original trial/context and uses objective, rejection, mechanics and visual evidence through their existing learning paths | Live calibration and expiry behavior require gameplay validation |
| Short action-sequence learning | implemented | `harnesses/cpu/programs.py`, `harnesses/hybrid.py`; bounded 2–5 action history, objective-outcome deduplication, CPU preferences and coaching summary | Attribution to a sequence is indicative; causal contribution of each member is not established |
| Default-profile mechanics discovery and reuse | implemented | `harnesses/hybrid.py`, `harnesses/cpu/programs.py`; routing triggers, context-aware preference before selection, bounded experiment lifecycle and coaching summary | Predicate quality and gameplay benefit remain unvalidated |
| Canonical V8.3 profile and roadmap | implemented | `gca/gga_benchmark.py`, `docs/roadmap.md`, README, benchmark and experiment documentation | Standard benchmark intentionally not run |
| Unit validation | validated | Focused CPU program/hybrid suite: 47 passed; complete `.venv/bin/python -m pytest -q`: 553 passed, one existing Starlette/httpx deprecation warning | No gameplay, benchmark, inference or ABTI benchmark run was authorized |

Statuses are `pending`, `implementing`, `implemented`, `validated`, or `blocked`.
`validated` requires the stated offline/fixture checks; live gameplay acceptance
remains pending until an explicitly authorized benchmark. Historical gameplay
artifacts and scores are preserved.

| TODO | Status | Dependencies | Changed files / implementation evidence | Validation evidence | Remaining issues |
|---|---|---|---|---|---|
| TODO-01 Reward confidence | validated | TODO-35, TODO-07, TODO-09 | `harnesses/rewards.py`, `harnesses/cpu/programs.py`, `harnesses/hybrid.py` | Independent measurement/semantic/relevance/attribution gates; program reward dedupe test; focused reward suite | Thresholds still need labelled gameplay calibration |
| TODO-02 CPU reward integration | validated | TODO-01, TODO-05, TODO-06 | `harnesses/cpu/adaptive_explorer.py` | Component weights normalize over available evidence; hierarchical component counts and actual trial counts covered in CPU learner tests | Gameplay uplift unmeasured |
| TODO-03 Color segmentation | validated | TODO-30, TODO-32 | `harnesses/cpu/perception.py`, reward extractor | `tests/test_cpu_perception.py`: RGB/HSV masks, connected components and monotonic fill | Real HUD ranges need labels |
| TODO-04 Lifecycle-uncertain extraction | implemented | TODO-09, TODO-10, TODO-15 | `harnesses/rewards.py`, hybrid lifecycle integration | Lifecycle applicability states and anchors are evaluated before async extraction | Saved gameplay replay pending; terminal indicator definitions remain game-specific |
| TODO-05 Reward attribution | implemented | TODO-06, TODO-09, TODO-10 | `harnesses/rewards.py`, `harnesses/cpu/adaptive_explorer.py`, `gca/gga_benchmark.py` | Passive progression is kept unattributed; all baseline/change/confirmation timestamp uncertainty suppresses causal claims while preserving reward evidence; held inputs overlapping the measurement interval remain eligible; focused tests pass | Delayed windows default to zero and need labelled gameplay calibration; held-input semantics need broader replay evidence |
| TODO-06 Original execution context | implemented | TODO-02, TODO-05 | Runtime execution events and reward attribution | Dispatch records retain the selection-time context key, trial and scene; delayed reward resolves from that event provenance | Historical traces without provenance cannot update contextual learning |
| TODO-07 Type/method compatibility | validated | TODO-35 | Reward model and registration | Method/value/reward-semantic combinations and target bounds reject invalid definitions | Full Cartesian contract matrix remains to add |
| TODO-08 Event semantics | validated | TODO-07, TODO-09 | Reward interpretation | Appearance and disappearance polarities are independent; unspecified disappearance is neutral; tests cover both | Real event discovery and measurement quality remain unvalidated |
| TODO-09 Indicator applicability | implemented | TODO-07, TODO-15 | Indicator schema and runtime checks | Runtime checks lifecycle, scene, objective, screenshot and required anchors | Live VLM discovery quality remains uncertain |
| TODO-10 Indicator revisions | implemented | TODO-09 | Indicator registry and async result lifecycle | Material revisions cancel pending jobs and establish fresh baselines | Dedicated late-result race test remains |
| TODO-11 Indicator rediscovery | implemented | TODO-10 | `harnesses/rewards.py`, `harnesses/hybrid.py` | Tracks last applicable observation and last successful extraction; differentiates inapplicability from expected-visible failures; discovery context includes stale/obsolete health and bounded retirement frees capacity | Targeted fixtures for availability loss, registry reuse and successful replacement remain desirable |
| TODO-12 Reward-aware coaching | implemented | TODO-05, TODO-06 | Hybrid coaching context | V8.2c coaching separates attributed, passive/unattributed, ambiguous and uncertain outcomes | Prompt impact unmeasured |
| TODO-13 Region-change extraction | implemented | TODO-07, TODO-09 | Reward extraction and perception | Configurable color-channel region difference retained as visual evidence | Labeled transition semantics and objective alignment need fixtures |
| TODO-14 OCR extraction | implemented | TODO-07, TODO-32 | Async OCR extraction | OCR confidence, preprocessing, integer/decimal/percentage/ratio parsing and bounds | Mock TSV ratio parser tested; real OCR fixtures and engine availability remain |
| TODO-15 Lifecycle confirmation | implemented | Existing V8.1 lifecycle code | `harnesses/lifecycle.py`, `harnesses/hybrid.py` | Evidence chain spans learned signature, current-frame match and lifecycle state; focused tests pass | Live gameplay confirmation pending |
| TODO-16 Macro compilation regression | implemented | TODO-18 | `harnesses/runtime.py`, `harnesses/hybrid.py`, macro adapter/admission | Admission reports independent deadline, source-age, episode, scene, recovery-intent and action-applicability failures; episode errors now retain full traceback; macro and lifecycle regressions pass | No live benchmark was run; historical 68 attempts remain pre-compiler admission rejects, so compiler-failure rate is not established |
| TODO-17 Coaching influence | implemented | TODO-02, TODO-18 | Guidance commit, applicability and selection telemetry | Score modification now requires a matching current candidate; counterfactual selector restores candidate-context side effects; full suite passes | Live CPU influence and gameplay effect remain unmeasured |
| TODO-18 Request routing | implemented | TODO-15, TODO-19, V8.2 discovery | `harnesses/hybrid.py` scheduler | Recovery epochs and periodic uncertainty slots; fresh trigger keys; objective-init cooldown/budget; entity refinement attempt bounds; scheduler tests require stable keys for deduplication | Fake-clock coverage for recurring identical cues, retry cooldown and long-lived fairness remains incomplete |
| TODO-19 Rejection discovery/attribution | implemented | TODO-17 | Hybrid rejection routing and physical dispatch matching | Focused requests now require a fresh trigger key; existing union attribution and zero-penalty ambiguity behavior retained | Fresh runtime cue-to-selection validation pending |
| TODO-20 Input cleanup | implemented | None | `env/action_executor.py`, ABTI R-08 | Release result contains per-key/button success; ABTI R-08 reads explicit release outcomes | Runtime evidence pending |
| TODO-21 Inference failure classification | implemented | None | Hybrid request lifecycle / ABTI | Explicit failure classes and request-linked terminal events added | Provider-specific retry/cancellation fixtures remain |
| TODO-22 Correct fill measurement | validated | TODO-03, TODO-30 | Shared color mask and fill primitives | `test_fill_length_is_monotonic_for_left_anchored_bar`; full suite | Real HUD calibration pending |
| TODO-23 Survival assessment | implemented | TODO-04, TODO-24 | `harnesses/cpu/tracking.py`, `harnesses/cpu/adaptive_explorer.py`, `harnesses/hybrid.py` | Health identity/revision baseline, terminal reset, repeated death suppression, same-threat distance and survival duration feed CPU context | Death counting and health association need labelled multi-restart fixtures; no live Cavebots evidence |
| TODO-24 Object detection/tracking | implemented | TODO-03, TODO-30, TODO-32 | `harnesses/cpu/tracking.py`, `harnesses/cpu/perception.py`, `harnesses/hybrid.py` | Structured discovery registers bounded color/edge/template detectors; refresh follows current-scene/lifecycle assessment and precedes selection; template matching preserves template dimensions, applies shape/area limits, NMS and multiple-match retention; focused CPU candidate and template fixtures pass | Template scale coverage and semantic precision remain unmeasured on live screenshots |
| TODO-25 Dynamic CPU candidates | implemented | TODO-23, TODO-24, TODO-27 | `AdaptiveExplorer`, `harnesses/hybrid.py` visual entity configuration | Configured color/region entity descriptions now run on cached screenshots and feed stable target/resource/threat candidates; integrated regression test passes | Detector descriptions are configured from trusted agent knowledge; candidate score impact unmeasured |
| TODO-26 Reactive path following | implemented | TODO-24, TODO-25 | `harnesses/cpu/behaviors.py`, `harnesses/generated_controller_worker.py`, `harnesses/generated_controller.py` | Nearest forward segment, lookahead, progress retention, lateral deviation, typed actions and screenshot centerline extraction are exposed through the isolated vision API; unit suite passes | Curved-path perception and steering need labelled Off Line screenshots and live replay |
| TODO-27 Context-specific learning | implemented | TODO-02, TODO-24, TODO-25 | Context key and hierarchical statistics | Quantized movement, novelty and semantic role context with hierarchical fallback tested using moving visual entities | Context generalization unmeasured |
| TODO-28 Productive execution persistence | implemented | TODO-23–TODO-27, TODO-02 | `harnesses/cpu/programs.py`, `harnesses/hybrid.py` | Macro completion reevaluates pre-completion reward; queued repeats recheck reward balance, completion/failure conditions, original applicability, scene, duration and repetition budget; metrics serialize reward IDs as JSON lists; focused tests pass | Live contribution and reuse effectiveness remain unmeasured |
| TODO-29 Active mechanics discovery | implemented | TODO-05, TODO-07, TODO-28 | `harnesses/cpu/programs.py`, `harnesses/hybrid.py`, `harnesses/cpu/adaptive_explorer.py` | V8.2 minimal profiles route mechanics discovery; prompt names supported predicates; hypothesis preferences can influence CPU selection; experiments bind selected trial, expire without dispatch, confirm expected outcomes immediately and defer contradiction until deadline with evidence; focused tests pass | Full live gameplay confirmation remains unvalidated |
| TODO-30 Multi-resolution perception | implemented | TODO-32 | `harnesses/cpu/perception.py`, `visual.py` | `ImageRepresentation` preserves source dimensions and coordinate transforms | Intermediate/higher resolutions are available but consumer selection is not centrally scheduled |
| TODO-31 Higher-frequency capture | implemented | TODO-32, TODO-38 | `env/browser_manager.py`, `gca/gga_benchmark.py`, `harnesses/base.py` | Per-capture immutable metadata; periodic causal timestamp is RPC start; screencast separates CDP source/local receipt times and marks uncertain mapping; episode frame clearing and stale fallback; capture/attribution fixtures pass | Actual headless FPS/resource use and CDP clock-mapping accuracy require an authorized browser run |
| TODO-32 Shared image processing | implemented | None | `ObservationImageCache` and prepared representations | Bounded image cache reused by visual features, reward extraction and lifecycle templates | Some screenshot consumers still decode independently |
| TODO-33 Matched benchmark preparation | implemented | All implementation batches | `gca/gga_benchmark.py`, V8.2 experiment docs | Existing profile compatibility tests; matched commands documented | Benchmark execution explicitly deferred pending authorization |
| TODO-34 End-to-end reward validation | validated | TODO-01–TODO-14, TODO-35 | Production observation-to-learning tests | Production extraction→measurement→reward→attribution→learning path covered by objective reward fixtures | More delayed/revision/lifecycle cases remain |
| TODO-35 Labelled gameplay measurements | implemented | Existing saved screenshots/traces | `tests/fixtures/labelled_gameplay_measurements.json`, `tests/test_labelled_gameplay_measurements.py` | Four agent-visible screenshots have manual labels for score, health/lives, resources, progress, rejection and spatial cues; region validity and Off Line entity extraction are checked without evaluator data | This compact set verifies selected extraction paths, not statistically meaningful precision/recall across games |
| TODO-36 Gameplay diagnostic metrics | implemented | TODO-04, TODO-23, reward events | `tools/abti/runtime_evidence.py`, `tools/abti/analysis.py` | ABTI derives time to active play, active duration, deaths, recovery latency, score resets and active-time score rate, plus rewards by execution type; trace fixture test passes | No new run; metrics depend on available lifecycle and evaluator-side trace samples |
| TODO-37 Recognition/arbitration latency | implemented | TODO-30, TODO-32 | Hybrid/lifecycle timing attribution | Existing phase timing plus per-decision recognition/arbitration spans retained | Before/after timing requires a gameplay run |
| TODO-38 Screenshot initialization | validated | TODO-32 | `env/browser_manager.py`, `gca/gga_benchmark.py` | Timed runner performs an unscored screenshot warmup before starting the episode clock; capture reports session, RPC, decode, normalize and persistence stages; mocked screenshot tests pass | Live startup latency measurements remain uncollected |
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

- Outstanding-correction pass: corrected confidence weighting and program reward
  deduplication; made objective component statistics context-compatible; fixed
  indicator semantic parsing, spatial/event/region-change reward semantics,
  applicability and scene-boundary resets; validated visual-template absence;
  added objective-predicate mechanics confirmation; fixed cropped/edge entity
  recognition and connected opt-in VLM entity discovery to detector registration;
  made CPU trial identity stable across dynamic candidate refresh; improved
  forward path following and screenshot centerline extraction; separated current
  and longest survival and keyed health/threat comparisons; wired optional CDP
  screencast frames through capture with stale periodic fallback and pre-episode
  screenshot warmup; and corrected guidance influence accounting. Focused tests
  and the complete suite pass: `508 passed`, one existing Starlette/httpx
  deprecation warning. Python compilation and `git diff --check` pass.
- Remaining implementation gaps from the correction request: macro admission
  conditions still need the requested separate episode/scene/age/recovery/action
  applicability validation; productive macro repetition and all reusable
  parameterized behavior policies are not connected end-to-end; mechanics
  experiments currently support indicator-change predicates only, without
  bounded execution windows or entity/lifecycle/rejection predicates; detector
  quality, broad dynamic candidate applicability and recognition workload
  bounding need more production hardening. Continuous-capture frame frequency,
  resource use, and gameplay benefit remain unmeasured because gameplay runs
  were explicitly excluded.
- No gameplay, browser gameplay session, benchmark, external inference, or ABTI
  benchmark run was performed.

- Remaining-corrections pass: screenshot captures now carry per-result immutable
  provenance, including RPC-start attribution boundaries and separate completion,
  frame-age, decode, persistence, and uncertain screencast-clock data. Passive
  indicator changes no longer reinforce nearby actions without declared causal
  semantics; gradual numeric changes accumulate against a confirmed baseline.
  Mechanics experiment scheduling is independent of objective-reward collection
  and is suppressed while a generated controller owns execution. Template
  recognition has bounded multi-match coverage with source dimensions and
  constraints. Full unit suite: 532 passed; one existing Starlette/httpx
  deprecation warning. Focused suite: 128 passed. Python compilation and diff
  checks pass. No gameplay or inference workflow was run.
- Correction pass: program outcome metrics now serialize reward event IDs as
  sorted JSON lists; failed episodes retain Python tracebacks. V8.2 minimal
  profiles can route mechanics discovery and controller development under their
  capability switches. Mechanics hypotheses influence CPU candidate selection,
  bind to the selected trial, expire without dispatch, confirm predicted outcomes
  immediately, and only contradict after the evidence window closes. Macro
  completion checks earlier rewards; queued repetition rechecks reward balance,
  completion/failure conditions and original applicability before refreshing
  provenance. Reward attribution rejects uncertain baseline, transition and
  confirmation timestamps while preserving observational reward events, and
  includes held inputs overlapping the measurement interval. Focused suite:
  71 passed. Complete suite: 547 passed with one existing Starlette/httpx
  deprecation warning. Python compilation and `git diff --check` passed. No
  benchmark, gameplay, inference or ABTI workflow was run.
