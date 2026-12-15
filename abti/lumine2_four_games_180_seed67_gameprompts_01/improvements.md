# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (2)

**Counts by severity**

high (1), medium (1)

**Counts by target version**

Unresolved (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### LUM-01 — Decision timeouts and action gaps leave execution cause unresolved

**Consolidated issue IDs**

LUM-01

**Related findings / functional areas / groups**

asteroid_capitalist:long_inter_dispatch_gap, blarglike:long_inter_dispatch_gap, off_line:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

The run recorded 322 decision timeouts across four games. R-09 reports 20 prolonged action gaps, including 24.4 s in Blarglike and gaps in each of the other games. Cavebots trace event b191e3d6a26240c5811d269cfe828316 records a 0.2 s decision timeout at observation gga-1:cavebots:8; following event ad37df120db449268e7f1af62b6359de records a neutral pending-decision fallback. The run also reports 0.2165 s p95 inference latency. These facts associate missed deadlines with fallback execution, but do not establish the cause of the long gaps or their score effect.

**Source functions**

artifact_root/episodes/lumine2_four_games_180_seed67_gameprompts_01_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl (events 31f94618b4b24ad68e58502e1d12be5f, 7928cb69a1fa4c8992bb7ebd3232fd73); artifact_root/episodes/lumine2_four_games_180_seed67_gameprompts_01_r01_02_blarglike_blarglike/trace.jsonl (events 978b746f36554c4f8cbb7e6cb4bcc737, 15effd915c2c45349b464ce0d4994765); artifact_root/episodes/lumine2_four_games_180_seed67_gameprompts_01_r01_03_cavebots_cavebots/trace.jsonl (events b191e3d6a26240c5811d269cfe828316 and ad37df120db449268e7f1af62b6359de); artifact_root/episodes/lumine2_four_games_180_seed67_gameprompts_01_r01_04_off_line_off_line/trace.jsonl (events 65a970d4dd0b4e0a9464ff048100ee6a, 2ec785f5b1884328911d65bdc07754f4); agents/gga_adapter.py:_pending_lumine_fallback, step

**Root cause**

Partially resolved: dispatches resume after the sampled gaps, and their actions are brief Lumine chunks rather than evidence of one long action command spanning the whole gap. However, the provided gap observations and excerpts do not show the intervening decision/fallback sequence or input-release state for each gap. The Cavebots timeout sample confirms a neutral fallback was returned but does not establish that it was physically dispatched. Therefore the issue's per-gap cause—decision handling, scheduling, or other runtime delay—and whether controls remained held are still unresolved. No causal gameplay-score effect is established.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7", "F8"], "justification": "Evidence confirms timeout fallback behavior and dispatches at endpoints of selected gaps, but does not identify the intervening cause or establish physical execution and input state for every gap. Corrective scope and authoritative roadmap association remain unsupported.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Add bounded trace correlation from each timeout and fallback result to the returned action's execution ID and subsequent physical dispatch ID, and record validated input state before/after dispatch including releases. For any confirmed unexplained gap, fix the specific scheduler or decision path identified by that evidence; current evidence does not justify choosing one.

**Regression test**

Add adapter regression tests for timeout fallback in both last-validated-action and neutral-state cases. Verify that returned fallback, execution feedback, physical dispatch and input release correlate to the timed-out observation. Add a deterministic trace fixture with a prolonged dispatch interval and assert the report distinguishes dispatched held input, explicit neutral/release, and missing dispatch evidence.

**Measurable acceptance criteria**

In regression fixtures, every timeout fallback is correlated to a physical dispatch or explicitly marked undispatched, and to a validated before/after input state. For a retained four-game trace analysis, classify every reported prolonged gap by confirmed dispatch/release evidence or mark it unresolved; do not infer that gameplay was idle or attribute score impact without matched causal evidence.

**Remaining uncertainties**

Previously established: The supplied compact excerpts do not contain the complete decision/dispatch interval for each of the 20 gaps. No exact pre/post screenshot pair for these decisions was inspected, so semantic appropriateness was not assessed. Score effect remains unproven.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### LUM-02 — Selected behavior quality cannot be assessed from retained decision evidence

**Consolidated issue IDs**

LUM-02

**Related findings / functional areas / groups**

asteroid_capitalist:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F3, F6, F8

**Functional groups**

G2, G3, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

The functional diagnostics report 326, 170, 202, and 124 behavior transitions respectively, but zero reusable-behavior candidates and zero CPU-selected reusable behaviors. The supplied evidence package has component_decision_windows=[] and attached_visual_evidence=[]. It provides no exact paired pre_action/post_action screenshots for representative behavior decisions, so neither selected behavior effectiveness nor tactical/CPU appropriateness can be judged from these records.

**Source functions**

Read-only inspection: tools/abti/analysis.py::_component_trace_windows builds component windows from trace events; tools/abti/staged.py issue-window selection consumes component_trace_windows. Artifact references: abti/deterministic-evidence.json and abti/staged-investigation/evidence-package.json. Indexed trace evidence includes asteroid_capitalist event IDs 9433cd97c37f46adb794c149a88b80ef, dfecd2b136f14947869095c2eb414dbc, 21fbae0c6f3049f7861846d3aa85d9dc and observation IDs gga-1:asteroid_capitalist:16, :44, :64; associated indexed action execution events have null candidate_id. Indexed screenshot paths: episodes/lumine2_four_games_180_seed67_gameprompts_01_r01_02_blarglike_blarglike/screenshots/frame-000000504.jpg; episodes/lumine2_four_games_180_seed67_gameprompts_01_r01_04_off_line_off_line/screenshots/frame-000000008.jpg; episodes/lumine2_four_games_180_seed67_gameprompts_01_r01_04_off_line_off_line/screenshots/frame-000000104.jpg. No exact paired screenshots were identified, so visual appropriateness is unclear.

**Root cause**

The requested quality assessment is unsupported because the retained evidence does not connect a behavior decision to its candidate, arbitration, physical dispatch, outcome observation, and paired screenshots. The null hybrid configuration and null candidate IDs are consistent with reusable behaviors not participating in the indexed decisions, but do not establish why they were unavailable or prove an enabled behavior implementation failed. No semantic behavior judgment or causal outcome claim is supported.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F2", "F3", "F6", "F8"], "justification": "The records support an evidence insufficiency finding only. They do not demonstrate a defect in an enabled capability, an optimization opportunity, or an approved roadmap disposition.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For a future evidence capture, retain a bounded decision window keyed by decision and observation IDs that links candidate availability and scores, CPU selection, arbitration result, physical dispatch/execution feedback, and the first outcome observation, plus exact pre-action and post-action screenshot references. Preserve explicit unavailable or omitted reasons. Do not change behavior policy based on this investigation alone.

**Regression test**

Add synthetic trace regression coverage for a reusable-behavior decision that verifies the evidence window links candidate availability, selection, arbitration, execution, outcome observation, and both screenshot references by exact IDs. Add negative cases for missing candidate, dispatch, outcome, or either screenshot; these must remain inconclusive and must not be assessed as effective or ineffective.

**Measurable acceptance criteria**

On a synthetic linked trace, the generated window contains exact IDs for availability, CPU selection, arbitration, dispatch, outcome observation, and both valid paired screenshots. On each missing-link case, assessment remains inconclusive and identifies the missing evidence. A future retained benchmark can support semantic assessment only when a representative exact window and screenshot pair are available; this investigation makes no score-based or causal claim.

**Remaining uncertainties**

Previously established: The compact index does not identify exact trace locations for all four games, and the package contains no selected decision windows. The indexed screenshots were not paired to decisions; their presence alone cannot establish behavior appropriateness. Whether reusable behaviors were disabled by intended profile configuration or unavailable for another reason is unresolved.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 326 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 170 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 202 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 124 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=326.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=170.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=202.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=124.
