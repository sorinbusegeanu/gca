# Improvements

**Counts by category**

INVESTIGATION (4), OPTIMIZATION (1)

**Counts by severity**

critical (2), high (3)

**Counts by target version**

Unresolved (5)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

### V887-04 — Strategic objective and actionable guidance initialize late

**Consolidated issue IDs**

V887-04

**Related functional findings**

blarglike:late_objective_initialization, blarglike:visual_quality_not_assessed

**Category**

OPTIMIZATION

**Severity**

high

**Functional areas**

F1, F5

**Functional groups**

G1, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Evidence**

Run 20261208_1235 committed a validated objective at 17.067 s and actionable guidance at 17.069 s; the objective request was scheduled after 0.014 s, but inference took 16.875 s. Finding blarglike:late_objective_initialization cites event 0050b1af27c0489b942eee128f858a02 and first observation gga-1:blarglike:8. The 60-second episode scored 0.0 normalized; this does not establish that initialization delay caused the score.

**Source**

Read-only evidence: data/experiments/V10.2.21/20261208_1235/episodes/20261208_1235_r01_01_blarglike_blarglike/trace.jsonl, events 24f487bc908040e5baac8585895b05fa, 1065bf5c296e4c6eb61b1a1b74a0d1a0, 15302d6696984985b626773d81e6aa2f, de4ec05d004e47348f7cb30a23e64236, 0050b1af27c0489b942eee128f858a02, and subsequent state commits; first-observation screenshot at data/experiments/V10.2.21/20261208_1235/episodes/20261208_1235_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg. Relevant implementation: harnesses/hybrid.py, objective-understanding routing around lines 2952–2955, request construction/routing around lines 10370–10475, prompt contract around line 539, and diagnostic-response commit around lines 6542–6558.

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In run 20261208_1235, observation gga-1:blarglike:8 had a provisional objective by 0.4 s (event 24f487bc908040e5baac8585895b05fa). The objective request was routed at the same time, with about 0.014 s scheduling delay (event 1065bf5c296e4c6eb61b1a1b74a0d1a0), and used GPT-6-Luna through codex_cli (event 15302d6696984985b626773d81e6aa2f). Inference took 16.875 s; the objective was initialized at 17.340 s (event 0050b1af27c0489b942eee128f858a02), and actionable guidance was committed in the same response interval. The inspected first-observation image, data/experiments/V10.2.21/20261208_1235/episodes/20261208_1235_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg, shows a “Press Any Key to Begin!” prompt. Scheduling was prompt; waiting for strategic inference accounts for nearly all of the late validated initialization. The supplied CPU decision windows lack action_screenshot_pair images and are outside this initialization question, so no decision assessments are included.

**Cause assessment**

The strategic objective-understanding request entered the model inference path promptly, but its GPT-6-Luna Codex CLI response took 16.875 s. Validation and commit together took about 0.179 s. This establishes inference latency as the bottleneck for validated objective and guidance availability in this episode; it does not establish that latency caused the 0.0 normalized score or prevented objective-aligned progress.

**Confidence**

High that inference latency dominated initialization delay in this run; low that reducing it would improve objective-aligned progress or normalized score. That outcome remains untested.

**Updated classification proposal**

{"blocks_progression": false, "category": "OPTIMIZATION", "functions": ["F1", "F5"], "justification": "The trace supports an optimization opportunity in strategic inference latency, but does not demonstrate a score or progress effect. No corrective patch or roadmap-scope change is justified by this investigation alone.", "roadmap_milestone": "V8.8.7 — Strategic objective initialization and guidance management", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

No matched-run comparison was performed. The supplied CPU decision windows have no pre/post action screenshot pair, and were not used to judge action appropriateness or causal outcomes. The single episode cannot show whether earlier validated guidance would have changed decisions, physical actions, objective progress, or score.

**Proposed change**

Test a faster, compact initialization path for objective and immediate guidance, such as routing this request to a lower-latency configured backend/model while preserving the same validation and commit checks. Keep the existing provisional objective available to gameplay while that response runs. Treat this as an optimization hypothesis, not a confirmed defect or score fix.

**Regression test**

Run at least 10 matched 60-second Blarglike pairs with identical seeds, runtime, controls, and scoring; vary only the strategic initialization path. Record validated-objective and actionable-guidance latency, explicitly attributed agent-visible objective progress per active gameplay minute, and normalized score. Accept a demonstrated improvement only if the variant reduces median validated-objective latency by at least 50%, meets the ABTI 15 s objective and 20 s guidance limits, and the paired normalized-score improvement has a 95% confidence interval above zero. Report objective-progress attribution separately; do not substitute evaluator score deltas for attribution.

**Acceptance criteria**

The investigation remains incomplete until matched runs determine whether faster initialization changes objective-aligned progress and normalized score. Existing evidence confirms a latency bottleneck, but neither gameplay benefit nor score causality.

## Required investigations

### V886-01 — Objective reward influence remains unverified

**Consolidated issue IDs**

V886-01, V887-01

**Related functional findings**

blarglike:late_objective_initialization

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F8, F9, F2

**Functional groups**

G1, G5, G6, G2

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike; previously observed across all games in the issue register

**Evidence**

The current run recorded zero objective rewards, attributed rewards, and objective-learning updates; G5 reports four eligibility checks, including one blocked because the objective model was unavailable and two because another strategic request was selected. Checks V82-01–V82-10 mostly report no measurements or insufficient evidence. No causal score effect is established.

This run produced zero indicator definitions, measurements, attributed objective rewards, and objective-learning updates. V82-01 reports no discovery events; V82-02–V82-10 report insufficient evidence or zero qualifying samples. This matches the previously observed unresolved issue but does not establish a new implementation defect.

**Source**

Primary trace: `data/experiments/V10.2.21/20261208_1235/episodes/20261208_1235_r01_01_blarglike_blarglike/trace.jsonl`, particularly events `8ac7f39086d5431599feb30a0aee30f77` (actual exact ID: `8ac7f39086d5431599feb30a0aee30f77`), `de4ec05d004e47348f7cb30a23e64236`, `a5fd382c12f140198a016937dc465fda`, `6f8d5f229cf842c98594c88ed452cf62`, `53dc3d5e3bfc4939bfe8f8813771b7e9`, and `6fccf7ebc4a74b75a94d460084a38cd3`; exact discovery source image `.../screenshots/frame-000000724.jpg`. Implementation inspected: `harnesses/hybrid.py`, especially `_select_v81c_request_type`, `_emit_indicator_discovery_eligibility`, request routing and indicator registration/response handling around lines 2860–3039, 9720–9745, and 10920–10970. Roadmap V8.2 calls out objective-aligned reward extraction in `docs/roadmap.md` lines 276–282.

Evidence-package functional diagnostic G5 and checks V82-01–V82-10; trace episodes/20261208_1235_r01_01_blarglike_blarglike/trace.jsonl. Exact source function or line was not supplied.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the 60-second Blarglike episode, usable objective indicators were visibly present in screenshot `episodes/20261208_1235_r01_01_blarglike_blarglike/screenshots/frame-000000724.jpg` for observation `gga-1:blarglike:724`: readable Battery, Nutrients, Floor, Score and High Score HUD fields, plus visible flowers and stairs. The screenshot shows Battery 19/50, Nutrients 1, Floor 1, Score 1. The indicator-discovery eligibility event `6f8d5f229cf842c98594c88ed452cf62` found an objective model, no registered or healthy indicators, and selected discovery; routed request `53dc3d5e3bfc4939bfe8f8813771b7e9` was request `a4a950ba7bf947458724a8b70cdcfb76`, sourced from that observation at 36.2 gameplay seconds. It remained pending until `model.response` event `6fccf7ebc4a74b75a94d460084a38cd3` cancelled it at 79.6 seconds due to episode-end process exit. No discovery response, registered indicator, measurement, reward attribution or learning update was recorded. Thus visual discoverability is confirmed; whether the pending model would have identified and registered any indicator is unconfirmed.

**Cause assessment**

The observed pipeline stop is request scheduling and inference latency. Indicator discovery was blocked first while the mandatory initial objective-understanding request ran: eligibility event `8ac7f39086d5431599feb37c36a76c68` at observation `gga-1:blarglike:8` records `objective_model_unavailable`. That objective request (`b16e08f6156f45a1b53a361ea4f59fc1`) took 16.875 seconds of inference and returned at 17.16 seconds (`de4ec05d004e47348f7cb30a23e64236`). Then discovery remained unselected behind entity discovery and lifecycle recovery, as eligibility events `a5fd382c12f140198a016937dc465fda` and `3382f268336b4b...` show; the latter event ID is `6f8d5f229cf842c98594c88ed452cf62` at observation `gga-1:blarglike:568` and records lifecycle recovery selected. Discovery finally ran at 36.2 seconds, leaving only 23.8 seconds of episode time, less than its observed request duration. The evidence does not demonstrate a failure in extraction, registration, measurement, attribution, or learning because the discovery response never arrived.

**Confidence**

High for the scheduling/latency stop stage and visible indicators; moderate for the claim that this prevented measurement during this episode. Model discovery quality and downstream stages remain untested here.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F8", "F9"], "justification": "Confirmed discovery is delayed until late in the episode after initial objective inference and competing strategic requests; the outstanding request is cancelled by episode end. This is a correctable scheduling/latency defect within objective reward extraction and learning scope. The lack of discovery output does not establish any downstream extraction, attribution, or learning defect. The classification is a proposal only; no register was modified.", "roadmap_milestone": "V8.2", "severity": "medium", "target_version": "V10.2.21"}

**Remaining uncertainties**

Previously established: The indicator-discovery response artifact was not present because the request was cancelled; the model’s actual indicator candidates, validation result, and potential measurement quality therefore cannot be assessed. No causal relationship between objective reward influence and score was established. Score deltas alone were not used to infer causality. The supplied component decision windows lacked linked pre/post screenshots; no semantic CPU decision assessments are returned.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

**Proposed change**

For the current patch, let initial indicator discovery use the discovery prompt’s already supported provisional objective context (or otherwise guarantee it the next strategic slot immediately after objective initialization), so it is not gated behind a slow objective-understanding response and subsequent entity/lifecycle requests. Preserve eligibility, provenance and registration validation. Do not treat an accepted discovery as success until a visible indicator is registered and a valid measurement follows; separately retain trace stages for request queue/wait, inference, registration, measurement, attribution and applied learning. Do not infer that this episode requires changing extraction or reward semantics.

**Regression test**

Read-only investigation only; no tests or gameplay were run. Measurable acceptance for a corrective patch: in retained trace evidence, the first screenshot visibly exposes at least one candidate indicator; its discovery becomes eligible and is routed within 2 seconds of that informative observation; the pending request receives a terminal success/failure record rather than episode-end cancellation; if a definition is returned, it references the source observation and valid objective, is registered, and yields at least one finite, confidence-bearing measurement with source region/provenance. Claim attribution and learning only when trace events establish a dispatch-linked reward and applied candidate update. Repeat on at least one retained or approved benchmark artifact; normalized score impact remains unvalidated until a benchmark is run.

**Acceptance criteria**

Investigation question resolved for this episode: indicators were visible and discoverable in principle; objective initialization latency followed by strategic-request contention delayed discovery until 36.2s, and the discovery inference was cancelled at episode end before its result could be evaluated. Registration, measurement, attribution, learning and any causal score effect remain unconfirmed. Useful partial result is preserved in this response with precise trace/image references; no persistent register was changed.

### V889-01 — CPU action trial stagnation and cancellation correction lacks runtime confirmation

**Consolidated issue IDs**

V889-01

**Related functional findings**



**Category**

INVESTIGATION

**Severity**

critical

**Functional areas**

F7, F9

**Functional groups**

G4, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike; previously observed across all four games in the issue register

**Evidence**

The current run has 272 completed actions, zero execution errors, 39.2 seconds active gameplay, and zero recovery exhaustion time, unlike the historical cancellation evidence cited in the register. However, supplied CPU windows still report repeated_stagnation and lack linked screenshots; the supplied summary does not include cancellation counts sufficient to confirm the correction's behavior.

**Source**

Inspected only the supplied trace intervals and linked pre-action screenshots for observations gga-1:blarglike:472 and gga-1:blarglike:936, plus harnesses/cpu/adaptive_explorer.py (_select_from_assessment, _end_active_trial) and agents/gga_adapter.py (release_inputs handling). Screenshot paths inspected: data/experiments/V10.2.21/20261208_1235/episodes/20261208_1235_r01_01_blarglike_blarglike/screenshots/frame-000000472.jpg and frame-000000936.jpg. No post-action screenshot was supplied for either window; frame-000001088.jpg was not present.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the supplied blarglike windows, trial 1dbcb5d51cbe4ce8b6481a25264120df completed at maximum_duration and trial 265678b83cf943adac2bad4310cc4441 started (events 84f7cf096bbb4cf4ad69535a94b8c3e4 and e393d5764d234e80b22848243feccf21). The action selected from observation gga-1:blarglike:472 was physically dispatched (9bba578475dc43dfb06e4ae8dd33c496) and its execution feedback reports state=completed, actual_input=true (dc590e0c814e4c68aab347080b692180). At observation gga-1:blarglike:936, trial 7c3226c02e5c421d8bfdc07c6d03222e also completed at maximum_duration and the next trial started (9752bb07fd1a43a9ab0ec1a73cfb107a, a33179d59862454b90e944242911671e). The linked decision's action was dispatched and feedback reported completed (72565fa6208440fdbc2f6a038a6b81c8, a201b4845d5341eeb074e1c59750950f). The action_sequence events 9959cddf2d2e482ca12b0be882305b68, 2973ad40123c409d9aa195c87b9ca87c and 7e8e598a66cc498da61a2d55fb529921 report repeated_stagnation over lists of trial IDs; they do not identify a cancellation of either directly evidenced execution. The supplied summary reports zero cancelled actions, but check R-13 says terminal execution accounting was insufficient, so this is not episode-wide proof of zero cancellations.

**Cause assessment**

The runtime distinguishes ending an action trial from cancelling an already-dispatched action. In harnesses/cpu/adaptive_explorer.py, a trial is interrupted for sustained stagnation only after the useful-effect window reaches 0.8 seconds; _end_active_trial then sets release_inputs for the next proposal. In agents/gga_adapter.py, an empty proposal with release_inputs is converted to a wait action that releases held inputs. Thus stagnation can end a trial and release held input at a subsequent decision boundary, while a dispatched short action can still complete. The supplied direct execution feedback confirms completion in two examples; the repeated_stagnation sequence records alone do not establish which actions were released or cancelled.

**Confidence**

High for the runtime behavior described by the inspected implementation and the two directly linked completed executions; medium for episode-wide behavior because the supplied trace accounting does not establish all terminal execution states or directly link a stagnation event to a cancelled execution.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7", "F9"], "justification": "The question is partially resolved: direct events show actions completing while trials complete at maximum duration, and source shows stagnation interrupts trials by scheduling release for the next proposal. The current artifact does not supply a direct stagnation-to-release-to-terminal-execution chain or reliable episode-wide cancellation accounting, so the persistent issue should remain an investigation rather than be reclassified as a confirmed defect or closed.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

Previously established: The trace excerpt does not directly correlate either repeated_stagnation sequence with the trial/execution pairs above. The supplied action_screenshot_pair entries have no post-action image, so visual appropriateness is unclear. Episode-wide cancellation behavior is not confirmed because R-13 reports insufficient terminal execution evidence.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

**Proposed change**

No corrective code change is supported by this investigation. For a future confirmation run, retain a direct correlation chain from stagnation-triggered trial interruption through the next release proposal and action execution feedback, including terminal state and physical dispatch IDs. Keep trial termination and execution cancellation as separate trace outcomes.

**Regression test**

Read-only trace inspection and source inspection only. No gameplay or tests were run, as requested.

**Acceptance criteria**

For a confirming trace, each stagnation-interrupted trial must link to its subsequent proposal and execution feedback. Report separately: number of stagnation-triggered trial endings, dispatched actions completed, dispatched actions cancelled, and held-input releases. Acceptance for the correction is zero cancellation of an already-dispatched short action solely because its trial ended, with any intended release recorded at the following proposal boundary; verify this over at least 20 stagnation-triggered trial endings and report the counts and correlation coverage.

### V889-02 — Lifecycle confirmation still needs cross-game runtime validation

**Consolidated issue IDs**

V889-02

**Related functional findings**



**Category**

INVESTIGATION

**Severity**

critical

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike; previously observed across all four games in the issue register

**Evidence**

Blarglike spent 65.99% of the episode active and 8.08% in success, with 23.91% uncertain; lifecycle checks did not report recovery exhaustion. This supports improvement for this episode but does not establish lifecycle confirmation accuracy or validate the correction across previously affected games.

**Source**

Current trace: `data/experiments/V10.2.21/20261208_1235/episodes/20261208_1235_r01_01_blarglike_blarglike/trace.jsonl`. Inspected screenshots: `.../screenshots/frame-000000472.jpg` and `.../screenshots/frame-000000936.jpg`. Relevant decision events: `e47f2c938dd646ecbefc0678cc21bdc5` (observation `gga-1:blarglike:472`), `1ccfe70b58f9408abc23e6707a1c8915` (observation `gga-1:blarglike:936`), and `cb0990e8ded246ea9c3b4abfdd0d09f9` (observation `gga-1:blarglike:1088`). Lifecycle implementation inspected in `harnesses/lifecycle.py`, particularly `VisualLifecycleManager` and its activity confirmation and recovery bounds. Roadmap scope inspected at V8.8.9 in `docs/roadmap.md`.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V10.2.21 blarglike episode, the supplied trace windows show lifecycle state `active` at observations `gga-1:blarglike:472` and `gga-1:blarglike:936`; those decisions cite fresh gameplay HUD text. I inspected their pre-action screenshots: both visibly show the game HUD and dungeon playfield with the player present. At observation `gga-1:blarglike:1088`, the trace also reports `active`, but with confidence 0.2 and continuity from previously confirmed gameplay. The run summary reports 65.99% active, 23.91% uncertain, and no recovery exhaustion. This confirms some active-play recognition in this episode, but does not establish lifecycle accuracy or bounded recovery across the previously affected games. The supplied component windows have no linked pre/post screenshot pair (`confirmed_execution_not_linked_to_decision`), so those individual action outcomes cannot be visually judged.

**Cause assessment**

The investigation remains limited by missing cross-game runtime evidence and incomplete action-to-screenshot linkage. The current artifact supports active-play recognition in one blarglike episode, but cannot confirm whether fresh visual-activity evidence behaves correctly across the affected games or whether recovery remains bounded there. No implementation defect is established by this evidence.

**Confidence**

High that cross-game confirmation is unavailable from the supplied artifacts; moderate that active play was recognized in the inspected blarglike frames; low for any conclusion about lifecycle accuracy or bounded recovery across games.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The single-game artifact provides partial evidence of active-play recognition and no recovery exhaustion, but cannot answer the cross-game investigation question. No supported defect or roadmap association beyond the issue's existing V8.8.9 scope is established.", "roadmap_milestone": "V8.8.9", "severity": "critical", "target_version": "Unresolved"}

**Remaining uncertainties**

Cross-game runtime artifacts and linked post-action screenshots were not supplied for the previously affected games. The decision windows' screenshot pairs are explicitly missing, so causal action outcomes and per-decision visual appropriateness remain undetermined.

**Proposed change**

No code correction is supported yet. To resolve the issue, validate V8.8.9 lifecycle behavior on each previously affected game using retained, correctly linked screenshots around lifecycle decisions and trace records for fresh activity evidence, dispatches, retries, recovery exhaustion, and state transitions. Preserve the existing bounded recovery behavior while collecting that evidence.

**Regression test**

No gameplay or tests were run, as requested. Existing retained evidence is insufficient for cross-game confirmation. The inspected implementation describes active confirmation after two qualifying visual frames and bounds recovery attempts at three, but code inspection alone does not verify runtime behavior.

**Acceptance criteria**

For every previously affected game, retained runtime traces and paired screenshots must show that two distinct, fresh agent-visible frames following actual input confirm active play when explicit title/loading/terminal evidence does not take precedence. Trace data must demonstrate recovery attempts remain bounded at three and report exhaustion when that bound is reached without confirmation. Report per-game confirmation outcomes and linked evidence; do not mark the cross-game issue resolved until all affected games meet these criteria.

### V886-02 — Rejection eligibility and selection effect remain unverified

**Consolidated issue IDs**

V886-02, V886-03, NEW-T04-20261208

**Related functional findings**

blarglike:visual_quality_not_assessed

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F4, F7, F9, F2, F3, F8, F5

**Functional groups**

G3, G4, G6, G2, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike; previously observed across all games in the issue register

**Evidence**

The current episode recorded 12 rejection-attributed learning events, 260 rejection-penalty applications, and 14 rejection selections, but E-03 reports one covered cue and that cue was unattributed. The supplied evidence does not link a cue to a uniquely supported physical dispatch and subsequent changed selection.

The current spatial diagnostic reports two confirmed player-identity observations but no player position; relevant entities are mostly missing, and no objective reward or action-effect attribution is recorded. Three sampled CPU windows are labelled ineffective due to repeated stagnation, but their screenshot pairs are absent with reason confirmed_execution_not_linked_to_decision, so they do not establish visual action appropriateness or a causal action/entity relationship.

Check T-04 reports 30 submitted requests, 3 successful, and one capture-to-arbitration sample of 1.372 s. Tactical inference p95 was 1.332 s. The report also says current_tactical_operational=false. No tactical decision window with linked screenshots was supplied to establish whether a recommendation changed an action or whether the short-lived recommendations were timely.

**Source**

Evidence-package functional diagnostic G6 and check E-03; trace episodes/20261208_1235_r01_01_blarglike_blarglike/trace.jsonl. Exact source function or line was not supplied.

Evidence-package functional diagnostic G2; component_decision_windows for observations gga-1:blarglike:472, :936, and :1088; trace episodes/20261208_1235_r01_01_blarglike_blarglike/trace.jsonl. Exact source function or line was not supplied.

Evidence-package check T-04; tactical trace path episodes/20261208_1235_r01_01_blarglike_blarglike/trace.jsonl. Repository function or line references were not supplied.

**Roadmap milestone**

V8.6

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied episode evidence does not establish target-specific cue attribution or its effect on later CPU selection.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**



**Regression test**



**Acceptance criteria**
