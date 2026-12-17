# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (2), INVESTIGATION (1)

**Counts by severity**

high (2), medium (1)

**Counts by target version**

Unresolved (3)

## Current-version corrections

### V102-105 — Player identity remains unresolved in spatial diagnostics

**Consolidated issue IDs**

V102-105

**Related findings / functional areas / groups**

asteroid_capitalist:player_identity_unresolved, blarglike:player_identity_unresolved, cavebots:player_identity_unresolved, off_line:player_identity_unresolved

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F2, F3, F4

**Functional groups**

G2, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

Functional diagnostics report null player position, confidence 0.0 and insufficient input-motion evidence across all four games (spatial snapshots: 347, 1158, 1414 and 891). However, S-02 passes with 841 confirmed motion-identity observations in Asteroid Capitalist, so the evidence does not establish whether runtime grounding failed or diagnostics failed to recognize the identity evidence. Supplied references include G2 events e656ecd154b24609baebd43693f96479, 2e0e95212bf14824ab3269fb13d0d64d, d535fc4ed6064cf1b40c792fe7e1811d, b4c87f2ecd9c4779b182c2f8263fc1a7 (Asteroid Capitalist); 391628bb00ed4145832abe9f431d10dc, 638001059c294512886fa7e60442d214, 31481e41f9fe45fd8bd683c5eeb13e40, f84e4608969c4344b575e58795fa4204 (Blarglike); 49f108706410449a98135d656ac53a35, 3b9e08323ec242b3a1d70aa2e3eb5f8e, cab91424fee24a618e75458c747add97, 60a4672a927a473abdccc21fffdb8251 (Cavebots); ac8f3199929f46a58c177f1cdf8d5421, fb13247bdf744afc8489b9dc3984d73b, 37308bfe26904d7ab3116e1e92a1b84c, 093f0108866c42a88f7fafd0023b0a9c (Off Line).

**Source functions**

tools/abti/analysis.py, functional diagnostics builder that assigns player_identity from latest_spatial; tools/abti/checks.py, S-02 identity check that counts qualifying spatial events across the episode; harnesses/cpu/spatial.py, identity selection and confirmation logic in the spatial snapshot builder. Relevant runtime code includes the selection/retention and confirmation logic around lines 1125–1248, including the repeated-motion threshold and confirmation provenance.

**Root cause**

A temporal aggregation mismatch in the diagnostics: the functional G2 player_identity field is taken from the latest spatial event, while S-02 counts every qualifying spatial event in the episode. Earlier confirmed identity can therefore coexist with a latest snapshot reporting no identity. The supplied compact evidence does not establish why identity was absent at each cited latest snapshot or whether position was available during earlier confirmed observations.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F2", "F3"], "justification": "The evidence identifies a diagnostic aggregation defect within V10 spatial-state reporting. It supports a corrective patch at the current version, but does not establish that runtime identity grounding itself failed or justify blocking progression on that runtime claim.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "V10.2.104-lumine2-cpu-smart-quote-restart-dispatch"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Align the functional diagnostic with S-02 by reporting episode-wide confirmed identity coverage and its most recent confirmed observation separately from the latest spatial state. Include that observation’s ID, track ID, confidence, provenance, position availability and age; keep the latest snapshot fields distinct. This makes it clear whether identity was confirmed earlier but later expired, or was available at the cited snapshot.

**Regression test**

Add synthetic trace tests with (1) an early confirmed identity followed by a latest unidentified snapshot and (2) confirmed identity in the latest snapshot. Assert the functional output reports both episode-wide confirmation and latest-state identity independently, with correct observation IDs, position availability and freshness. Run the tests against a retained benchmark artifact to confirm the diagnostic does not label episode-wide S-02 evidence as latest-state grounding.

**Measurable acceptance criteria**

For each of the four affected games, the report identifies the latest confirmed identity observation, if any, and the latest spatial snapshot separately. The reported observation ID, track ID, confidence, provenance and position availability match the trace exactly. Episode-wide confirmation counts agree with S-02; no historical confirmation is presented as fresh latest-state identity. Existing retained-artifact analysis remains consistent with the authoritative trace.

**Remaining uncertainties**

Previously established: The compact event references and reported counts do not demonstrate whether each cited observation had a fresh confirmed identity/position consumed by downstream spatial candidates. They also do not determine why identity was absent in the latest state for each game. S-02 uses trace provenance and thresholds, not annotated visual fixtures, so it does not establish semantic correctness of the identified player.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

### V102-106 — Asteroid Capitalist completed-action accounting exceeds selected decisions

**Consolidated issue IDs**

V102-106

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist; possible isolated mismatch in off_line

**Trace evidence**

R-12 reports 1,474 completed actions versus 1,470 selected action decisions in Asteroid Capitalist, with five completed execution IDs unmatched to selected decisions: 04c1fdb3b1054a179b29c9a7221ab120, 1894446db8e147769e5bc0c55e813412, 23dbee8a76024eaa9210a528a28d9fa5, b28f82852fe540a8aced0bc1789f1ec9, f6a6cb4e6df54f95bd6acacbd30b9ce4. Off Line reports one unmatched completion, execution 1bea10de8d7a46e4936b9ba561baecb5. The aggregate action metric matches traced completions, but the supplied evidence does not establish whether these are duplicate completions, lifecycle programs, or missing decision events.

**Source functions**

Trace: Asteroid Capitalist trace.jsonl lines 23934, 23936, 23938, 23940, 23942; Off Line trace.jsonl lines 2–4. Source functions: agents/gga_adapter.py::_trace_observation emits action.execution_feedback from execution outcome records (around line 1178); the fallback trace emission is around line 2022. tools/abti/analysis.py contains the relevant action accounting implementation; inspect its completed-action and selected-decision selectors around the accounting logic. Memory note used for distinguishing completed feedback from physical input: MEMORY.md:145.

**Root cause**

The action accounting check treats completed lifecycle wait feedback as completed actions even though these records have no candidate and report actual_input=false. The five Asteroid Capitalist waits lack matching selected non-skip action decisions; Off Line’s startup wait is explicitly represented as a runtime decision fallback. This is an accounting-category mismatch, not evidence of duplicate completions. The evidence does not establish whether lifecycle waits should be included in a separate lifecycle-program count.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7", "F8"], "justification": "The trace confirms lifecycle wait completions are being compared against selected non-skip decisions as if they were gameplay actions. This supports a corrective accounting patch at the current version, but the authoritative roadmap association is not established by the supplied evidence.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V10.2.104-lumine2-cpu-smart-quote-restart-dispatch"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Revise R-12 accounting to distinguish selected non-skip gameplay decisions from lifecycle wait/fallback completions. Do not count actual_input=false lifecycle waits as selected action decisions or effective physical actions; report them separately as lifecycle completions. Preserve completion totals where useful, but compare like-for-like categories and retain the execution ID and controller attribution.

**Regression test**

Add a synthetic accounting regression with (1) a selected non-skip decision and matching completion, (2) a lifecycle wait fallback with completed feedback and actual_input=false, and (3) an unmatched duplicate completion. Assert that lifecycle feedback is reported separately, does not inflate selected-action or effective-input counts, and that a true duplicate completion remains detectable. Recheck the supplied run’s six IDs using the same accounting path.

**Measurable acceptance criteria**

On this artifact, R-12 reports zero unmatched selected-action completions after lifecycle waits are excluded or categorized separately; all six IDs appear in lifecycle-completion accounting with their controller and observation IDs; effective physical action count is unchanged; and a synthetic duplicate still fails reconciliation.

**Remaining uncertainties**

Previously established: The trace supports classification as lifecycle waits but does not reveal whether the existing completed_programs metric is intended to include these waits, nor identify the exact R-12 selector implementation without additional narrowly targeted source inspection. No gameplay consequence or score effect is established. No screenshot-based semantic assessment applies.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V102-107 — Matched four-game score declined from V10.2.100

**Consolidated issue IDs**

V102-107

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F3, F4, F7, F8

**Functional groups**

G2, G3, G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

The compatible V10.2.100 comparison scored 0.0755817639422393 versus 0.06903570015508921 for this run (delta -0.006546063787150086). Asteroid Capitalist declined from 0.1232638888888889 to 0.09375; Blarglike rose from 0 to 0.003329633740288568; Cavebots and Off Line matched their reference scores. This single-run comparison identifies a regression but does not attribute its cause. The supplied R-05 identifies 30 decision timeouts (1 Asteroid Capitalist, 19 Blarglike, 10 Cavebots), but provides no causal link to score changes.

**Source functions**

Trace lines are in episodes/20261217_0620_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl and episodes/20261217_0620_r01_02_blarglike_blarglike/trace.jsonl, referenced by the event IDs and observation IDs above. Relevant runtime source is agents/gga_adapter.py: the decision-timeout handling block emits runtime.decision_timeout, invokes _pending_cpu_fallback, and emits the fallback decision; the late-result guard discards stale results. No source references were supplied in the compact index, so the precise enclosing function name is unresolved.

**Root cause**

Unresolved for the Asteroid Capitalist score decline and for whether any timeout changed the final game outcome. The Blarglike observation 4428 shows a CPU candidate not reflected in the emitted decision, but no indexed pre/post screenshot or reward evidence establishes its gameplay effect. The 30 timeout count and score delta remain associated evidence, not a causal link.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F2", "F3", "F4", "F7", "F8"], "justification": "The score regression is confirmed, but no evidence attributes it to a specific decision or timeout. A Blarglike timeout window shows a possible runtime fallback defect, yet its gameplay consequence is unproven and it does not explain the Asteroid Capitalist decline.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Review and correct timeout fallback handling so an already selected, current, grounded CPU action is emitted and dispatched when a model decision times out, while preserving stale-observation and lifecycle guards. Add trace evidence linking timeout, chosen fallback, dispatch, and execution feedback. Separately compare matched Asteroid Capitalist decision windows against V10.2.100 before attributing its score decline.

**Regression test**

Add a deterministic adapter test where a model decision exceeds the configured 0.2-second budget while a grounded CPU action is available. Assert that the CPU action, rather than wait, is returned and dispatched once; assert stale CPU candidates are rejected after observation or scene changes; assert late model results are discarded after CPU intervention. Use a retained Asteroid Capitalist trace comparison with exact pre/post screenshots and outcome evidence to test any proposed score attribution.

**Measurable acceptance criteria**

In the deterministic timeout test, every current grounded CPU candidate selected before timeout yields one matching action decision, dispatch, and completion, with zero duplicate dispatches and zero stale-candidate executions. For benchmark attribution, require matched decision windows with exact pre/post screenshots and trace-linked outcome evidence; absent that evidence, keep score causality unresolved. Gameplay score improvement remains unvalidated until a comparable benchmark runs.

**Remaining uncertainties**

Only the indexed timeout samples and screenshot paths were used. The remaining timeout windows are not individually resolved here; no exact Asteroid timeout screenshot pair or causal outcome evidence is indexed. No semantic decision assessments are reported because the required exact pre/post screenshot evidence is absent.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 352 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 160 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 1419 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 306 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=352.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=160.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1419.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=306.
