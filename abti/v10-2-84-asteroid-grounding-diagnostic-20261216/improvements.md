# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (1)

**Counts by severity**

medium (2)

**Counts by target version**

Unresolved (2)

## Current-version corrections

### AST-LONG-DISPATCH-GAP — Long gap between confirmed physical dispatches

**Consolidated issue IDs**

AST-LONG-DISPATCH-GAP, AST-VISUAL-BEHAVIOR-EVIDENCE

**Related findings / functional areas / groups**

asteroid_capitalist:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F7, F3

**Functional groups**

G4, G2

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist

**Trace evidence**

The ABTI finding cites physical-dispatch events 4d3717fe5e984b188b5c0907fcd030bd and ec87d0ac09214d3083feb9bf6af8b6c5 and reports a maximum inter-dispatch gap of 10.8 seconds. The benchmark also records 13 decision timeouts, but supplied evidence does not map those timeouts to the gap or establish whether an input remained held during it. CPU recovery later selected and dispatched ArrowLeft at decision event 334de3c1a7cb40f49eaeae2c30a8757f and physical event ec87d0ac09214d3083feb9bf6af8b6c5, sourced from observation gga-1:asteroid_capitalist:260.

ABTI reports 13 behavior transitions but zero reusable-behavior candidate observations and zero sampled visual assessments. The CPU recovery decision event 334de3c1a7cb40f49eaeae2c30a8757f has a retained pre-action screenshot for observation gga-1:asteroid_capitalist:260, but the supplied component_decision_windows and attached_visual_evidence are empty. The evidence therefore does not provide the required matched action outcome window for behavior effectiveness classification.

**Source functions**

agents/lumine2_cpu.py: Lumine2CPUPolicy._monitor (inactivity trigger and recovery selection around lines 855–883), decide_cpu_while_lumine_pending, decide (around lines 699 and 964–1002), and _arbitration_proposal. Relevant rule: _RECOVERY_INACTIVITY_LIMIT_S=10.0 at line 21. Evidence is from the referenced episode trace lines 82–90, 356–373 and the named event IDs.

Referenced analysis source: tools/abti/analysis.py. Relevant functions observed: _component_trace_windows selects behavior windows; the functional diagnostics aggregation records reusable_behavior_pipeline and visual_assessment_coverage; finding generation emits visual_quality_not_assessed when transitions lack judgments. The available excerpt does not identify the enclosing aggregation function name.

**Root cause**

The gap was not bridged by held input. Repeated decision timeouts and neutral/empty Lumine execution left controls released. At observation :252, a CPU candidate was available, but the pending Lumine decision path selected normal gameplay and the timed-out result was discarded as stale (305634c348fa487481bfdca73bd9d23a, reason=cpu_intervention_requires_latest_observation). Recovery waited until the inactivity trigger at observation :260, then dispatched. Thus the supported cause is delayed CPU recovery arbitration after inactivity, not a stuck or held input. Evidence does not show that the candidate was available before :252.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "Trace evidence identifies a correctable recovery-arbitration delay: a CPU candidate was available at observation :252, but normal Lumine selection and the inactivity threshold deferred CPU dispatch until observation :260. The proposal targets the current corrective patch without asserting earlier candidate availability.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "V10.2.84-lumine2-gameplay-recovery"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

When the latest observation has no confirmed held input and a grounded CPU candidate is available, let a Lumine timeout or valid empty action trigger CPU arbitration on that same fresh observation instead of waiting for the full prolonged-inactivity threshold. Preserve the existing freshness check and avoid dispatching candidates grounded on stale observations.

For future sampled behavior transitions, retain bounded links from candidate availability through CPU selection, final arbitration, execution and confirmed physical dispatch, then attach exact pre-action and post-action screenshots for the same observation/execution window. Keep unsampled transitions explicitly marked as sampling gaps; do not infer behavior effectiveness from selection, dispatch, or score alone.

**Regression test**

Add a focused test in tests/test_lumine2_cpu.py that supplies a fresh observation with no held keys/buttons, a grounded CPU candidate, and a pending/timed-out or valid-empty Lumine result. Assert CPU arbitration selects the candidate on that observation and emits a physical action without first completing the inactivity threshold. Also assert stale-observation candidates remain rejected. Do not run tests as part of this read-only investigation.

Add a synthetic trace regression covering candidate_available → CPU selection → final arbitration → correlated dispatch → post-action screenshot association, plus cases where each link or screenshot is missing. Verify the analyzer reports each pipeline stage separately and classifies visual outcome as inconclusive when the matched screenshot pair is incomplete.

**Measurable acceptance criteria**

In the focused regression, the fresh grounded candidate is selected on the timeout/empty-result observation, with no neutral fallback decision delaying it; stale candidates are never dispatched. In a matched benchmark rerun, report inter-dispatch gaps and require no-input gaps with a grounded candidate and Lumine timeout/empty result to be at most 1.0 s. Report score separately; do not treat score change alone as proof of this cause.

For every sampled transition with complete trace links, report candidate availability, CPU selection, final arbitration, and physical dispatch with correlated IDs; attach the exact pre/post screenshots for the same action window. Report a visual judgment only when both images are retained and linked. Missing evidence must be reported by stage and remain inconclusive rather than being counted as effective or ineffective.

**Remaining uncertainties**

Previously established: The trace does not prove when before observation :252 the ArrowLeft candidate first became available or grounded. The 13 timeouts are associated with the interval, but only the cited :252 timeout is directly tied to the candidate-available arbitration state. No semantic effectiveness or causal score outcome is assessed.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### AST-UNCERTAIN-LIFECYCLE — Lifecycle uncertainty during startup and early gameplay

**Consolidated issue IDs**

AST-UNCERTAIN-LIFECYCLE

**Related findings / functional areas / groups**

asteroid_capitalist:lifecycle_uncertainty

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist

**Trace evidence**

Lifecycle transition event 0acbef593b0c4bb194b409f5f0dd49e7 records unknown->uncertain at observation gga-1:asteroid_capitalist:4. The report says lifecycle remained uncertain for 2.0 seconds, then title and active states were observed; it also reports missing runtime gate diagnostics. This short run does not establish which gate delayed confirmation or whether the delay reduced score.

**Source functions**

Trace evidence: episode trace line 4, event 0acbef593b0c4bb194b409f5f0dd49e7; line 5, event b70569037a45487682c91571fa788fcc. Later action reference: line 81, event 6c0aed8ec4c04dc0a0ebfc2b99ef81f7. Screenshot path as given above. The artifact index references tools/abti/analysis.py for finding generation, but no runtime gate source function is established by this evidence. Runtime source functions: unresolved.

**Root cause**

Unresolved. The evidence establishes that positive lifecycle evidence was not accepted despite a frame showing the title screen, but does not identify which freshness or confirmation gate rejected it. The later click is consistent with delayed startup interaction, but the available evidence does not show that the uncertainty state suppressed that action or establish a causal effect.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The trace and screenshot demonstrate uncertainty alongside a visible title screen, but omit gate-level results and do not establish action suppression. Keep the issue as an investigation; a defect classification and patch version are unsupported.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Add bounded lifecycle diagnostics at the decision boundary that record each confirmation gate’s result and relevant input: frame age and timestamp confidence, episode/scene match, post-dispatch ordering, activity streak, OCR freshness, and stronger terminal evidence. For the retained title-screen frame, identify and correct the first rejecting gate only if the frame meets its intended source and freshness requirements; preserve lifecycle confirmation rather than bypassing it.

**Regression test**

Add a regression test using the retained observation :4 screenshot and matching trace context. Assert the gate timeline explains every rejection and that a fresh, source-valid title-screen observation can produce the intended lifecycle state and an eligible Play interaction. Include stale-frame and unmatched-scene cases to verify confirmation remains blocked when evidence is invalid. Do not claim a behavioral result until those tests run.

**Measurable acceptance criteria**

For the retained observation :4 case, runtime diagnostics name the gate and its evidence that determines the lifecycle result; the reproduced case confirms the title-screen lifecycle state and makes the Play interaction eligible within the first fresh observation. Stale or unmatched evidence remains unconfirmed. To establish whether the prior delay suppressed a useful action, a paired replay must show the pre/post lifecycle state and action eligibility at the same observations; no score-based causal claim is accepted without controlled comparison.

**Remaining uncertainties**

No semantic decision assessment is included: the supplied evidence has a screenshot at observation :4 and a later click at :44, but lacks exact paired pre/post screenshots and trace evidence to assess that decision’s appropriateness or causal outcome. Relevant prior context used: earlier GCA ABTI investigations also found lifecycle uncertainty without confirmed root causes.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 1 / 13 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=12.
