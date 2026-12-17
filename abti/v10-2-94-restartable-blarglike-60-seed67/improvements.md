# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (1)

**Counts by severity**

medium (2)

**Counts by target version**

Unresolved (1), V10.2.94-lumine2-cpu-restartable-attempt-lifecycle (1)

## Current-version corrections

### V10294-02 — Effective-action total does not reconcile with traced completed actions

**Consolidated issue IDs**

V10294-02

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

R-12 reports 579 effective actions versus 289 traced completed actions, a difference of 290, and reports effective actions exceeding the 290 selected action decisions. The run records 224 physical dispatches and zero execution errors. The evidence confirms an accounting inconsistency but does not establish which counter's implementation is incorrect. Relevant trace evidence includes timeout events 21bfa0d9716640c2aedb93d7ebe9b450, db9105466af84cb789f3632d5f4d26b1, and 519b7c6ead524b378c0d8137971a6bee; R-12 has no event IDs for the aggregate mismatch.

**Source functions**

`gca/gga_benchmark.py`: `_execute_program` (action loop and increment, around line 2558), `_replace_program` (program action list), benchmark metrics serialization around lines 4504–4506. `tools/abti/checks.py`: R-12 accounting comparison around lines 1354–1383. Indexed trace: `episodes/v10-2-94-restartable-blarglike-60-seed67_r01_01_blarglike_blarglike/trace.jsonl`, lines 1086–1088 and 1994–1996; timeout event IDs 21bfa0d9716640c2aedb93d7ebe9b450, db9105466af84cb789f3632d5f4d26b1, 519b7c6ead524b378c0d8137971a6bee.

**Root cause**

The counter increments per successfully executed action command in a program, while R-12 compares it with counts at the selected-decision/execution-feedback level. Those are different units, so the observed excess does not by itself establish an erroneous effective-action counter. The source permits multiple commands per program, but the supplied trace excerpts do not establish which commands account for the full difference of 290.

**Roadmap milestone**

V10

**Recommended target version**

V10.2.94-lumine2-cpu-restartable-attempt-lifecycle

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The source confirms R-12 compares a per-action-command counter with decision/execution-level counts, producing an unsupported defect signal. V10 is the supplied association, but an authoritative roadmap label is not established by the provided evidence, so the milestone remains Unresolved. This is an accounting/reporting correction; score impact is unestablished.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V10.2.94-lumine2-cpu-restartable-attempt-lifecycle"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Correct R-12 to compare like units: reconcile effective action-command completions against per-command completion evidence, and report selected decisions and parent execution feedback separately. If per-command trace evidence is unavailable, mark that comparison insufficient rather than flagging a mismatch. Keep the metric definition explicit as successful high-level action commands per episode duration.

**Regression test**

Add a synthetic R-12 regression case where one selected program contains multiple successful action commands: effective command count may exceed selected decisions and parent feedback without producing an accounting fault. Add cases proving a true mismatch between command completions and per-command completion evidence still fails, and missing per-command evidence yields INSUFFICIENT_EVIDENCE.

**Measurable acceptance criteria**

On the supplied V10.2.94 artifact, R-12 no longer reports the 579-versus-289 comparison as an accounting fault solely from unlike units; it either reconciles 579 successful commands to command-level evidence or reports that reconciliation as insufficient. Preserve separate counts for 290 selected decisions and 289 parent feedback completions. Synthetic tests cover valid multi-command programs, a real command-level mismatch, and unavailable evidence. No gameplay-score or causal outcome claim is made.

**Remaining uncertainties**

Previously established: The indexed excerpts do not show per-command completion records for all 579 increments, so they cannot verify the entire delta or prove that every increment corresponds to a physically dispatched input. No semantic decision assessment is supported by exact pre/post screenshot and trace evidence; none is included.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10294-01 — Long gaps between physical dispatches have unresolved causes

**Consolidated issue IDs**

V10294-01, V10294-03

**Related findings / functional areas / groups**

blarglike:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F3, F4, F8

**Functional groups**

G4, G2, G3, G5

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The run records three inter-dispatch gaps over 1 second and three decision timeouts. Timeout events 21bfa0d9716640c2aedb93d7ebe9b450 (observation gga-1:blarglike:948), db9105466af84cb789f3632d5f4d26b1 (observation gga-1:blarglike:1064), and 519b7c6ead524b378c0d8137971a6bee (observation gga-1:blarglike:1140) occurred at 47.4, 53.2, and 57.0 seconds. The supplied evidence does not establish whether a confirmed held action spanned the gaps or whether an executable action was suppressed. Physical dispatches resume at 48.0 seconds (event 53eb6f50ac674e2ebe1a0a2d5b01e834, observation gga-1:blarglike:956).

The 60-second run scored raw 1 and normalized 0.0. The compatible V10.2.92 60-second reference also scored 0.0; the 0.1121 historical V10.2 score is explicitly marked incompatible and cannot establish a regression. CPU movement actions were physically dispatched, including ArrowLeft at event 60c3e3fbb6b8401ab958f088743cffe9 (observation gga-1:blarglike:288) and ArrowRight at event 53eb6f50ac674e2ebe1a0a2d5b01e834 (observation gga-1:blarglike:956). The supplied behavior assessment windows and screenshot attachments are empty, so these actions' appropriateness and effect cannot be judged from the provided evidence.

**Source functions**

`gca/gga_benchmark.py::_run_game` (timeout handling around lines 3610–3627); `gca/gga_benchmark.py::input_event_confirms_action_dispatch` (dispatch confirmation helper). Relevant trace IDs: `21bfa0d9716640c2aedb93d7ebe9b450`, `db9105466af84cb789f3632d5f4d26b1`, `519b7c6ead524b378c0d8137971a6bee`, `53eb6f50ac674e2ebe1a0a2d5b01e834`. Observations: `gga-1:blarglike:948`, `:956`, `:1064`, `:1140`. Screenshot references include `.../screenshots/frame-000000956.jpg`, `frame-000001064.jpg`, and `frame-000001140.jpg`; no visual semantic assessment was needed or made.

Artifact root: `/home/zodrak/gca/data/experiments/V10.2.94-lumine2-cpu-restartable-attempt-lifecycle/v10-2-94-restartable-blarglike-60-seed67`. Relevant trace lines: 1086–1087 and 3184–3185; screenshot references are in trace lines 4105, 4106, 4266 and 4267. Source references were empty, so no source functions can be confirmed from this package.

**Root cause**

Partially resolved. The timeout path produces a wait decision that requests input release while held-input state is unconfirmed. However, CPU arbitration and physical dispatch continue around all three timeout observations. This evidence does not identify why the reported long gaps occur or prove that the timeout fallback caused them.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The trace establishes an unconfirmed-held-state timeout fallback but also shows CPU arbitration and dispatch continuing at the timeout observations. The mechanism responsible for the reported long inter-dispatch gaps remains unproven, so neither a defect classification nor a roadmap association is supported.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

For a future corrective change, preserve the timeout and fallback decision as distinct trace outcomes, and record whether any confirmed input was held immediately before and after fallback. Correlate each timeout observation with the next and previous physical dispatch IDs and timestamps so a gap can be attributed to timeout, arbitration, execution, or ordinary dispatch cadence. Do not change runtime behavior based on this evidence alone.

Keep the issue open. In a future evidence-producing run, retain exact pre-action and post-action screenshots for representative repeated movement decisions and record visible player displacement or objective progress across a defined observation window. Only then adjust the reusable CPU action-selection logic if evidence identifies a specific failure; do not infer a Blarglike-specific strategy from these two pairs.

**Regression test**

Add a deterministic trace-level regression fixture for each of the three observed patterns: a timeout with a selected CPU candidate and subsequent dispatch; a timeout with an action dispatched at the same gameplay timestamp; and a timeout followed by a wait with no confirmed held input. Assert that the analyzer distinguishes these cases and does not label the timeout as the cause of a dispatch gap without confirming the intervening dispatch sequence.

Proposed regression test: using retained traces and screenshots, verify each sampled dispatched movement has a resolvable pre-action observation, matching screenshot, bounded post-action observation, and matching screenshot; compare image-level player displacement and visible objective indicators without treating dispatch alone as success. Include a blank or missing post-frame case and require it to classify as inconclusive.

**Measurable acceptance criteria**

On the fixture, every timeout is linked to its observation and adjacent physical dispatches; held-input status is reported as unknown when `held_state_confirmed` is false; and the gap is marked unresolved unless an interval and suppressing path are evidenced. On a future retained benchmark trace, the same analysis must account for all three reported gaps without inferring causality from timeout coincidence.

For a future diagnostic sample of at least 20 dispatched movement decisions, 100% must have exact trace-linked pre/post screenshot references or an explicit missing-evidence classification. For decisions with valid pairs, report displacement and visible objective change; require the test to distinguish unchanged, changed, and inconclusive cases. Any gameplay correction should be accepted only after a matched benchmark shows normalized-score improvement against its compatible baseline; no score improvement is claimed here.

**Remaining uncertainties**

The compact evidence does not identify the exact dispatch interval boundaries underlying all three reported gaps or establish what execution state persisted between the adjacent physical dispatches. The supplied screenshot references are not exact pre/post pairs for semantic assessment, so no decision-quality or causal-outcome judgment is made. This is an investigation proposal only; no persistent register was changed.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 22 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=22.
