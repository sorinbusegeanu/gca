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

### LUM-GAP-01 — Repeated long inter-dispatch gaps need causal attribution

**Consolidated issue IDs**

LUM-GAP-01

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

Across the four games, ABTI reports 12 action-starvation windows of 8.0–11.2 seconds and 40, 40, 37, and 40 inter-dispatch gaps over 1 second, respectively. Maximum gaps were 33.2, 28.2, 37.0, and 17.2 seconds. R-09 samples include exact event IDs and first/last observation IDs; for example, Asteroid Capitalist event a61bfa256918416cbacde37a6b6cf51f, observations gga-1:asteroid_capitalist:924–1080. G4 reports 2,050, 3,431, 692, and 14,505 physical inputs and 48, 39, 9, and 113 completed actions. Evidence does not establish whether a held action spans gaps or the decision path returns wait/suppresses action. Source-level cause is not supplied.

**Source functions**

ABTI R-09 and functional diagnostics G4; exact source function/line references are not included in supplied evidence.

**Root cause**

Unresolved: gaps are observed, but the available trace summary does not identify whether input persistence or decision/action scheduling caused them.

**Roadmap milestone**

V10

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

### LUM-FORCE15-01 — Zero scores in Asteroid Capitalist and Blarglike; cause not established

**Consolidated issue IDs**

LUM-FORCE15-01

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike

**Trace evidence**

The benchmark scored 0.0 in both games (raw scores 0 and 1). The supplied current-run summary includes 108 and 118 decision timeouts, while action starvation was observed in both games. But the supplied reference comparisons are marked invalid_current_configuration because model/configuration differs, and no retained behavior windows or screenshots establish a causal action-quality issue. The 15-step force-thinking setting is part of the registered comparison, but evidence does not isolate it as cause.

**Source functions**

Artifact trace lines 118–123 for Asteroid Capitalist and 124–129 for Blarglike, including events 9cf2a4cedafd43ca8c3d6b6e56b3af00, fe1c2ddd1f42471d940ca7af4f429fe0, 0f3720f8290247b0b2eec2a54216e463, and 73f562e7e04d4b01905f58707e552f78. Screenshots: episodes/lumine2_four_games_300_seed67_force15_matched_02_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000136.jpg and episodes/lumine2_four_games_300_seed67_force15_matched_02_r01_02_blarglike_blarglike/screenshots/frame-000000144.jpg. Function-level source attribution is unavailable: the supplied source_references list is empty. The inspected search result identified agents/lumine2.py:Lumine2Policy as a relevant class, but not a verified source function.

**Root cause**

Partially established: at the two screenshot-linked observations, the Lumine policy produced valid empty actions despite visible start prompts, and the resulting actions supplied no key or button input. This associates missed initialization actions with failure to progress at those moments. Evidence does not establish that these moments explain the entire episodes’ zero scores, nor that force-thinking 15 caused the behavior.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7"], "justification": "The linked screenshots and trace entries establish missed start actions at specific observations, but do not establish the episode-wide zero-score cause or identify a source function for correction. The supplied compatible comparisons are invalid, so a defect classification and roadmap milestone cannot yet be supported.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Investigate a reusable start-screen interaction path: when the observation indicates a visible begin/play prompt and the model response is empty, obtain a deliberate valid key or click action through the agent’s visual decision process, then verify progression from the next observation. Preserve trace links between the prompt observation, chosen action, dispatch, and resulting screen so this behavior can be distinguished from a stalled or terminal game state.

**Regression test**

Add a trace-backed regression using retained or synthetic prompt observations for both games: verify that an empty model response at a visible start prompt does not silently resolve to a no-input action, and that the selected start action is dispatched. Include a negative case without a visible start prompt to ensure the fallback does not issue arbitrary input. No test or gameplay was run in this read-only investigation.

**Measurable acceptance criteria**

In a matched four-game 300-second seed-67 run with the same model/configuration, both games should show a dispatched start action within the first two decision opportunities after a retained visible start prompt, followed by a retained observation showing gameplay progression. Report per-game raw and normalized scores and coverage. Treat score improvement as unvalidated until that run completes; do not infer causality from score change alone.

**Remaining uncertainties**

Previously established: The supplied screenshots and trace records are exact matches for the two cited decisions. They establish the prompt-state and no-input behavior only at those observations; they do not establish what happened throughout the remainder of either episode. The cause of the reported decision timeouts and other long dispatch gaps is not resolved by these retrieved references. The proposal does not change the persistent register.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### LUM-VIS-01 — Behavior transition visual outcomes were not sampled

**Consolidated issue IDs**

LUM-VIS-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F3, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

G3 reports 446, 308, 440, and 290 behavior transitions, but zero candidate records, CPU-selected reusable behaviors, arbitration records, or visual assessment windows. The finding IDs are asteroid_capitalist:visual_quality_not_assessed, blarglike:visual_quality_not_assessed, cavebots:visual_quality_not_assessed, and off_line:visual_quality_not_assessed. Evidence package lists component_trace_windows=[] and visual_assessment_attachments=[]. The supplied evidence does not identify behavior decision event IDs or observation IDs for these transitions; screenshot pairs are absent.

**Source functions**

Trace records under `data/experiments/V10.2.73-lumine2-force15/lumine2_four_games_300_seed67_force15_matched_02/episodes/`; deterministic evidence at `abti/deterministic-evidence.json`. Relevant source functions: `GGAAdapter` action submission and active-program provenance construction in `agents/gga_adapter.py` (around lines 1550–1640); `Lumine2CPU._proposal` and `_visual_progress` in `agents/lumine2_cpu.py` (around lines 120–145); ABTI visual attachment construction in `tools/abti/staged.py` and visual finding classification in `tools/abti/analysis.py`.

**Root cause**

The requested reconciliation is unsupported by retained evidence: the supplied deterministic evidence has no component decision windows, and the cited trace samples are direct Lumine2 decisions with null candidate/proposal provenance. The available screenshot references do not form pre/post pairs. This confirms an evidence gap for those samples; it does not establish why the reported transition windows were not sampled or what happened in other transitions.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F7"], "justification": "The sampled evidence confirms missing candidate provenance and matched visual windows, but it does not show the candidate set, arbitration path, or visual outcome for representative transitions. The supported result is an evidence gap, not a confirmed gameplay defect or score effect. A proposal does not update the persistent register.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For each sampled behavior transition, persist a bounded linked record of candidate set and scores, CPU selection and rationale, final arbitration result, physical dispatch/execution ID, and source observation ID. Retain the exact source screenshot plus the first post-transition screenshot, and attach both by observation ID to the transition record. Have ABTI report missing links or frames as unavailable evidence rather than infer a visual outcome. This is a proposed instrumentation correction; no files were changed.

**Regression test**

Add synthetic trace fixtures covering: candidate selected and dispatched with valid pre/post screenshots; candidate rejected by arbitration; no candidate available; missing source or post screenshot; and mismatched observation/execution IDs. Verify ABTI only assigns a visual assessment when linked screenshot pairs and transition provenance are valid, and reports each missing link explicitly. Do not treat this investigation as evidence that the tests ran.

**Measurable acceptance criteria**

On a retained four-game run, every sampled behavior transition has candidate availability, CPU selection, arbitration outcome, dispatch/execution linkage, and exact pre/post observation IDs; at least one valid screenshot pair per sampled transition is assessable. ABTI reports counts for complete, incomplete, and assessed transition windows, with zero silently inferred outcomes. Gameplay score impact remains unvalidated until a comparable benchmark runs.

**Remaining uncertainties**

Only referenced evidence and targeted source excerpts were inspected. No complete trace, transition screenshot pairs, or candidate/arbitration event records were available in the supplied index. Therefore no semantic decision assessment or causal outcome is supported.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 446 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 308 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 440 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 290 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=446.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=308.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=440.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=290.
