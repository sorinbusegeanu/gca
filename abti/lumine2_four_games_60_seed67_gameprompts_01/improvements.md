# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (3)

**Counts by severity**

high (1), medium (2)

**Counts by target version**

Unresolved (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V889-04 — Decision timeouts and action starvation remain unexplained

**Consolidated issue IDs**

V889-04

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

The run recorded 71 decision timeouts. R-09 found six action-starvation gaps: 10.6s in Asteroid Capitalist, 22.4s and 9.2s in Blarglike, 10.0s and 9.0s in Cavebots, and 9.6s in Off Line. The reported gaps are not lifecycle-owned. R-12 reports 135/138/128/262 selected decisions but only 7/3/4/0 completed actions, respectively. The supplied evidence does not establish whether a held action spans the gaps or what decision-path stage suppresses further dispatch.

**Source functions**

Repository source references and function/line locations were not supplied.

**Root cause**

Unresolved: the evidence shows timeouts and prolonged gaps but does not identify their cause. R-07, R-11 and R-13 lack lifecycle or terminal-execution evidence.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

timed_out

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

### asteroid_capitalist:visual_quality_not_assessed — Selected behavior outcomes lack visual assessment

**Consolidated issue IDs**

asteroid_capitalist:visual_quality_not_assessed

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F6, F8

**Functional groups**

G3, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

G3 reports 95, 48, 88 and 73 behavior transitions, respectively, but zero reusable-behavior candidates and zero CPU-selected observations. The supplied component_decision_windows and attached_visual_evidence are empty, and the selected-behavior samples contain placeholder values rather than event IDs. Exact behavior decisions and pre/post frames therefore cannot be assessed from this evidence.

**Source functions**

Artifact: `episodes/lumine2_four_games_60_seed67_gameprompts_01_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl`, lines 15–17, 22–24, 37–39 and 44–46. No source files were referenced in the evidence index, so source functions cannot be confirmed. The applicable ABTI evidence principle is that capability status depends on concrete opportunities, activations, outputs and errors (MEMORY.md:250).

**Root cause**

The evidence index lacks behavior decision windows linking candidate availability, CPU selection, final arbitration, dispatch and pre/post observations. The retrieved asteroid events reinforce that gap: they record Lumine actions, not CPU behavior selections. This establishes insufficient attribution evidence for the sampled windows, not a gameplay behavior defect.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F6", "F8"], "justification": "Evidence remains insufficient to distinguish behavior selection from arbitration and dispatch or to judge paired visual outcomes. No source function or gameplay defect is established, so retain the investigation classification.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For future representative windows, emit or retain bounded trace records that correlate candidate availability, CPU selection, final arbitration winner, physical dispatch and exact pre/post observation IDs. Preserve selected candidate IDs through execution feedback, and ensure both referenced frames are captured. Do not alter policy based on the current samples.

**Regression test**

Add a trace-analysis regression fixture with (1) a fully correlated candidate-to-selection-to-arbitration-to-dispatch window and paired observations, which must be assessable, and (2) null candidate IDs, missing arbitration/dispatch, placeholder IDs or missing paired frames, which must remain insufficient evidence. No tests were run; this was a read-only investigation.

**Measurable acceptance criteria**

For every sampled behavior window in a future investigation, 100% of records identify available candidates, the CPU selection, final arbitration winner, dispatch status and exact pre/post observation IDs; both frames resolve to captured screenshots. The analyzer must report insufficient evidence when any required link is absent. Visual appropriateness can be assessed only for fully paired windows.

**Remaining uncertainties**

The screenshots supplied do not map to the cited asteroid events or to identified CPU behavior windows. The referenced source set is empty. Consequently, candidate availability, selection, arbitration, physical dispatch and behavior-caused visual change remain unresolved. No score-based causal claim is made.

### lumine2_score_regressions — Score regressions against historical context lack causal attribution

**Consolidated issue IDs**

lumine2_score_regressions

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Functional groups**

G3, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike, Off Line

**Trace evidence**

The current aggregate is 0.039742. Compared with the listed V10.2 historical-context reference, normalized scores are lower by 0.178819 in Asteroid Capitalist, 0.112098 in Blarglike, and 0.256082 in Off Line. The report marks that reference incompatible, and V10.2.64 is also historical context with incomplete game coverage. These comparisons do not establish a defect or its cause.

**Source functions**

Artifact configuration in abti/deterministic-evidence.json. Relevant trace locations: Asteroid Capitalist lines 15–17; Blarglike lines 137–142 and 452–457; Off Line line 230. Screenshots: episodes/lumine2_four_games_60_seed67_gameprompts_01_r01_02_blarglike_blarglike/screenshots/frame-000000160.jpg and frame-000000520.jpg; episodes/lumine2_four_games_60_seed67_gameprompts_01_r01_04_off_line_off_line/screenshots/frame-000000136.jpg and frame-000000140.jpg. No implementation source function can be identified from the supplied source references, which are empty.

**Root cause**

Unresolved. The current run uses a different agent/model/backend configuration from the incompatible historical-context comparison, and the supplied evidence lacks compatible matched runs and exact pre/post evidence tying an observed behavior to the score differences.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8"], "justification": "The evidence confirms a configuration-mismatched historical comparison and does not establish that the score deltas persist under compatible conditions or identify a causal implementation change. No persistent register update is made.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

First obtain a compatible benchmark comparison with the same agent, model/backend, prompt/profile, game set, duration, seed, and scoring protocol. If the per-game regressions persist, compare trace-linked decisions and exact pre/post screenshots for those matched episodes; identify and change an implementation behavior only when that evidence supports the link. No corrective code change is supported by this investigation.

**Regression test**

Regression test proposal: add a deterministic fixture comparison that rejects causal attribution when benchmark configurations are incompatible or game coverage differs; for compatible comparisons, require matched trace-linked pre/post observations and a recorded decision rationale before classifying a behavior as erroneous/effective. Then run the same three games under matched configurations and verify the analyzed trace references and screenshot pairs resolve. No test was run because the request was read-only.

**Measurable acceptance criteria**

For each of Asteroid Capitalist, Blarglike, and Off Line, use at least three matched episodes with identical model/backend/profile, game duration, seed policy, and scoring protocol. Report per-game normalized scores and paired differences with uncertainty. Attribute a behavioral cause only when at least one exact trace-linked pre/post screenshot pair and relevant source function support the mechanism, and a controlled comparison reproduces the effect. Otherwise retain the issue as unresolved; do not infer causality from score change alone.

**Remaining uncertainties**

Previously established: The referenced historical configuration details and compatible comparison artifacts were not provided in the compact evidence index. The limited retained screenshots do not supply complete pre/post pairs for the cited decisions, and no implementation source files/functions were identified. Semantic decision effectiveness and causal outcome remain unresolved.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 95 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 48 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 88 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 73 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=95.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=48.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=88.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=73.
