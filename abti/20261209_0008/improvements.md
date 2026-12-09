# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (2), OPTIMIZATION (1)

**Counts by severity**

high (3), medium (1)

**Counts by target version**

Unresolved (3), V10.2.39 (1)

## Current-version corrections

### V102-01 — Lifecycle-owned action starvation at episode end

**Consolidated issue IDs**

V102-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

R-09 and R-10 report a 13.8-second gap with valid action proposals from 46.0 to 59.8 seconds. The gap begins after execution e46f1b1688694784bf20dca4150bdd67 and spans observations gga-1:blarglike:920–1196. The episode had 205 effective actions but this gap occupied nearly a quarter of its 60-second duration.

**Source functions**

Trace: `data/experiments/V10.2.39/20261209_0008/episodes/20261209_0008_r01_01_blarglike_blarglike/trace.jsonl`, lines 4546–4547 (execution), 4564–4565 (success source/evidence), 4570 and 4587 (ownership and suppressed decision), recurring lifecycle evidence through line 5672 and decision at line 5678. Key IDs: execution `e46f1b1688694784bf20dca4150bdd67`; starvation decision `228894284e5241be80b7169e42c73adf`; observations `gga-1:blarglike:908`, `:916`, `:920`, `:928`, `:1112`, `:1120`, and `:1196`. Source functions: `LifecycleManager.observe` in `harnesses/lifecycle.py` (state cue key, ownership timer and watchdog); hybrid lifecycle arbitration and decision trace construction in `harnesses/hybrid.py` (lifecycle ownership suppresses CPU actions). No exact pre/post screenshot pair for the terminal recognition is supplied; indexed screenshots `frame-000000008.jpg`, `frame-000000160.jpg`, `000001028.jpg`, and `000001088.jpg` do not establish the state at observation 908.

**Root cause**

The confirmed starvation gate is lifecycle terminal-state ownership: `LifecycleManager.observe` keeps `control_required` true for a recognized terminal text/visual state even when no lifecycle action is produced, and the hybrid arbitration then suppresses CPU proposals. The five-second ownership watchdog exists, but its timer is reset whenever the evidence cue key changes; that key includes the full OCR text excerpt, so changing OCR output for the same `success` state can renew ownership. The trace confirms repeated success-state ownership and suppression, but does not expose `_ownership_since` or `_ownership_timed_out`, so the specific watchdog-reset path is strongly supported by source and trace, not directly recorded as a runtime field.

**Roadmap milestone**

V10

**Recommended target version**

V10.2.39

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F8"], "justification": "A current lifecycle ownership defect suppresses CPU action proposals for 13.8 seconds. The narrow correction is a patch to the existing bounded lifecycle ownership behavior; V10 is the authoritative current capability milestone, while the V12 association is not needed to classify this defect.", "roadmap_milestone": "V10", "severity": "high", "target_version": "V10.2.39"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Keep the ownership watchdog deadline stable across OCR text variations that classify to the same lifecycle state; reset it only when the semantic lifecycle state or episode/scene changes. Also release lifecycle ownership after the bounded deadline when the terminal state has no executable lifecycle recovery action or pending recovery program. Retain ownership while a validated recovery action is actively executing, and record the watchdog deadline/expiry and release reason in the trace.

**Regression test**

Add a deterministic `LifecycleManager.observe` regression that feeds successive observations with the same `success` classification but varying OCR excerpts, no executable recovery action and no recovery program. Assert the lifecycle ownership deadline does not move forward, ownership returns to gameplay by the configured five-second limit, and a semantic state or episode change still resets the deadline. Add a hybrid arbitration replay asserting CPU proposals are no longer suppressed after lifecycle ownership expires.

**Measurable acceptance criteria**

On that regression, actionless terminal ownership expires no later than `OWNERSHIP_LIMIT_S` (currently 5.0 seconds) after first acquisition despite OCR excerpt variation; the next eligible CPU proposal is not lifecycle-suppressed. In a retained trace replay, no actionless lifecycle-owned starvation gap exceeds 5.0 seconds. Validate any gameplay-score effect separately in a benchmark; this read-only investigation makes no score or causal claim.

**Remaining uncertainties**

No exact screenshot at source observation `gga-1:blarglike:908` is referenced, so whether the game was truly at mission success cannot be visually verified here. The trace establishes that OCR recognized and applied success-state text, and that lifecycle ownership suppressed CPU decisions. It does not directly record watchdog timer resets or expiry state; the OCR-sensitive reset mechanism is inferred from `LifecycleManager.observe` source and the observed persistence.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

### V102-02 — CPU reusable behaviors select actions that do not visibly advance their objective

**Consolidated issue IDs**

V102-02

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

OPTIMIZATION

**Severity**

medium

**Functional areas**

F3, F6, F8, F9

**Functional groups**

G2, G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

At observation gga-1:blarglike:764, CPU selection event 813865f283414b2d81b5c276831feeab selected follow_target for orange battery 7. The supplied linked pair, observations 760 and 764, shows the player remaining in place while the target remains far above and to the left; the selected press_keys action was ArrowLeft+ArrowDown. At observation 860, event 07fa9fd26d944ef880f564749cf4e2bc selected follow_path; its linked 856–860 pair shows no visible player displacement. The aggregate pipeline reports 14 CPU-selected reusable behaviors, 7 physical dispatches, and zero progress/completion events. At observation 632, event 31ea2c77f869427882a1cd01e8f2397a selected avoid_threat with a wait action, but no linked execution is supplied, so its outcome is not judged.

**Source functions**

Trace: data/experiments/V10.2.39/20261209_0008/episodes/20261209_0008_r01_01_blarglike_blarglike/trace.jsonl. Relevant event IDs: 86847660040749469c8fc5a170646603, 28dffd44fbd5459ea4fd715082000b10, 07fa9fd26d944ef880f564749cf4e2bc, fedc32c4cb5e432691bbf0bbe43f2b3f, and 31ea2c77f869427882a1cd01e8f2397a. Source function: harnesses/cpu/adaptive_explorer.py::_score_candidate. The supplied selection ID 813865f283414b2d81b5c276831feeab was not found in the referenced trace; the matching recorded selection for the battery-7 window is 86847660040749469c8fc5a170646603.

**Root cause**

No single implementation defect is established. In harnesses/cpu/adaptive_explorer.py, _score_candidate ranks candidates using objective outcome estimates, exploration, preferences and penalties, but the observed ranking has no explicit target-direction term; both sampled selections have objective_exploitation 0 and exploration_bonus 0.4. This supports a policy-scoring gap as a candidate explanation, while the 5 unassessed dispatches and absent objective outcomes prevent a full dispatch-level conclusion. Dispatch and nonmovement are associated in the two visible windows; they do not prove the behavior alone caused the lack of progress.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "OPTIMIZATION", "functions": ["F3", "F6", "F8", "F9"], "justification": "Evidence suggests a behavior-ranking opportunity but does not demonstrate a contract violation or single defect. A directional and outcome-aware scoring proposal fits the authoritative V12 policy-optimization milestone; this read-only proposal does not change the persistent register.", "roadmap_milestone": "V12 — Performance and policy optimization", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Consider extending candidate scoring with a bounded target-direction/path-alignment estimate and updating it from confirmed post-dispatch movement and objective outcomes. Penalize repeated behavior only when the target and movement evidence are fresh and attributable; otherwise retain an inconclusive outcome rather than treating missing progress measurement as failure.

**Regression test**

Add deterministic tests for candidate ranking when the target lies in each cardinal/diagonal direction, when the suggested action points away, when movement is blocked or absent, and when target/position evidence is stale or unavailable. Include replay fixtures for the two cited Blarglike pre/post windows and the wait-only avoid_threat case.

**Measurable acceptance criteria**

On a labeled set of at least 20 dispatched behavior windows with valid target and player positions, report directionally aligned actions / assessed actions and objective-progress outcomes / eligible dispatches separately. Require at least 90% agreement between the alignment score's direction label and the replay-derived displacement label, no scoring penalty when direction evidence is missing or stale, and zero duplicate reward attribution. Gameplay benefit remains unvalidated until a matched Blarglike score comparison is run.

**Remaining uncertainties**

Only 2/7 dispatched windows have the supplied exact pre/post screenshots, so directionality cannot be quantified for the other 5. The aggregate records no objective progress/completion events, but the supplied evidence also identifies objective-measurement failures; zero recorded events therefore does not prove that all dispatched behaviors produced no underlying progress. The sampled actions may have been blocked or affected by other runtime/game conditions. No causal score effect is established.

## Required investigations

### V889-03 — Objective indicators produce no measurements or attributed rewards

**Consolidated issue IDs**

V889-03

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Functional groups**

G1, G2, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The objective pipeline registered four indicator definitions but recorded zero measurements, zero valid measurements, zero objective rewards, zero attributed rewards, and zero learning updates. Four measurement skips were reported; the evidence gives stop reasons including lifecycle_state_not_applicable:success. ABTI finding blarglike:no_valid_objective_measurements identifies four skips but does not establish the extraction or applicability cause.

**Source functions**

Trace: data/experiments/V10.2.39/20261209_0008/episodes/20261209_0008_r01_01_blarglike_blarglike/trace.jsonl, lines 5048–5051 (skip event IDs above), line 5043 (indicators discovered), lines 1609–1610 (success recognition and lifecycle transition). Source function: harnesses/rewards.py, RewardEngine._applicability_reason; it rejects disallowed lifecycle states before anchor checks. Screenshot paths: episodes/20261209_0008_r01_01_blarglike_blarglike/screenshots/frame-000000592.jpg is retained; screenshots/000000352.jpg is referenced by the lifecycle record but its availability was not established; no screenshot for observation 1044 was found.

**Root cause**

Confirmed for these four skips: the measurement applicability gate rejected every indicator because lifecycle state was success, before visual-anchor checks or numeric extraction. Thus the empty visible_anchors fields do not show anchor detection or OCR failure. The broader zero-measurement outcome is not fully explained by these skips alone: the trace shows indicators were accepted from source observation gga-1:blarglike:592, but this evidence does not establish whether an applicable measurement was ever scheduled against that source observation before the terminal state.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F2", "F8", "F9"], "justification": "The four skips are explained by the active-only applicability gate after success, but the evidence does not establish why no measurement was attempted against an applicable source observation. V8.2 is the authoritative objective-reward extraction milestone; this finding does not confirm a defect or authorize a register change.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Preserve and use the lifecycle/applicability context of the observation from which an indicator measurement is scheduled, so a delayed asynchronous discovery or extraction result is not evaluated solely against a later terminal state. Keep measurements from observations actually captured in success state inapplicable. This is a corrective hypothesis; the trace does not yet prove the scheduling path that produced the episode-wide zero.

**Regression test**

Add a deterministic regression with an indicator discovered from an active source observation and its asynchronous result processed after a success transition: verify the source observation is measured using its captured applicability context. Add a paired case where the source observation itself is terminal and verify it is skipped with lifecycle_state_not_applicable:success. Assert anchors and extraction results are recorded only when their respective stages run.

**Measurable acceptance criteria**

In the regression, the active source observation produces one valid measurement despite later completion of extraction after the terminal transition; the terminal source observation produces no measurement and the expected lifecycle skip reason. On a retained replay with the same lifecycle ordering, each supported indicator has a source-observation measurement attempt, with every skip tied to its source observation and reason. Gameplay impact remains unvalidated until benchmark evidence exists.

**Remaining uncertainties**

Previously established: No screenshot for observation 1044 was retained in the supplied index, so its visual contents and anchors cannot be assessed. The evidence confirms the terminal gate caused all four reported skips but does not establish whether late asynchronous discovery, measurement scheduling, or another path caused the episode-wide absence of valid measurements. No causal gameplay effect is demonstrated.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V889-05 — Strategic guidance has no attributed objective progress

**Consolidated issue IDs**

V889-05

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F8, F9

**Functional groups**

G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

E-06 reports 82 applicable guidance events and zero followed by attributed objective progress within its 20-second horizon. The supplied finding blarglike:no_valid_objective_measurements also reports zero reward and progress measurements, so this run cannot separate ineffective guidance from absent progress instrumentation. The current score was 0.002220 versus 0.112098 in the contextual V10.2 reference; the controlled V10.2.38 comparison scored 0.0. These are single-run comparisons and do not establish guidance as the cause.

**Source functions**

Trace: data/experiments/V10.2.39/20261209_0008/episodes/20261209_0008_r01_01_blarglike_blarglike/trace.jsonl, lines 540, 541, 1181, 1182, and 5048–5051. Screenshots: episodes/20261209_0008_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg and frame-000000160.jpg. Source functions: harnesses/hybrid.py response adaptation and indicator registration around lines 11401–11510; ObjectiveRewardEngine.observe and _applicable in harnesses/rewards.py, including terminal-state and lifecycle applicability handling. Roadmap reference: V8.8.7.

**Root cause**

Objective progress could not be used to answer whether guidance led to progress: no indicator definitions were registered and no valid objective measurements or attributed reward events were recorded. The later response for observation gga-1:blarglike:160 proposed no indicators despite the screenshot showing numeric HUD fields. Why indicator discovery returned none is unresolved. Guidance effectiveness and whether selected actions were semantically consistent with guidance therefore remain undetermined.

**Roadmap milestone**

V8.8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F5", "F8", "F9"], "justification": "The trace confirms missing objective measurements and empty indicator discovery, but does not establish why discovery returned none or whether guidance was effective. The requested strategic assessment cannot be resolved from this run.", "roadmap_milestone": "V8.8.7", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Make indicator discovery reliably propose and register screenshot-grounded HUD measures when visible, measurable indicators are present; retain the source observation and objective association through extraction. Keep terminal lifecycle gating, but ensure active observations can produce valid measurements before terminal state. Record guidance text, applicable candidate actions, selected action, and whether guidance changed selection so later effectiveness checks can distinguish advice from action influence.

**Regression test**

Add a replay regression using the retained active-HUD screenshot and its observation provenance: verify discovery proposes and registers at least one valid numeric indicator, extraction produces a valid measurement under active lifecycle, and an invalid current_id cannot silently erase otherwise valid objective/indicator components. Add an ABTI fixture with valid measurements and guidance events to verify progress association is computed over the configured horizon and action influence is reported separately. Do not treat temporal association as causal proof.

**Measurable acceptance criteria**

On the replay fixture, at least one visible supported HUD indicator must be registered and yield a valid measurement; zero valid measures must produce an explicit discovery or extraction failure reason. On a subsequent evidence-bearing run, E-06 must report its denominator and any observed progress associations, while guidance/action consistency must be assessed only for decisions with exact pre-action and post-action screenshots. The investigation remains incomplete until valid measurements permit the requested assessment.

**Remaining uncertainties**

The trace's guidance influence events show accepted/applicable guidance with no candidate-score change or action-selection change, and the initialized tactical guidance has no preferred actions. This establishes no recorded selection influence for those events, not that the chosen actions were inconsistent with the guidance. The provided screenshots are not exact pre/post pairs for those decisions, so semantic appropriateness is not assessed. Score comparisons do not establish causality.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 100 | 14 | 14 | 36 | 0 | 1 / 76 | 15 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=19; assessment_returned_unclear=4; confirmed_execution_not_linked_to_decision=18; not_sampled_within_assessment_budget=52.
