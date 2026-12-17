# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (4)

**Counts by severity**

high (1), medium (4)

**Counts by target version**

Unresolved (5)

## Current-version corrections

### G4-ASTEROID-DISPATCH-GAPS — Asteroid Capitalist has two long inter-dispatch gaps

**Consolidated issue IDs**

G4-ASTEROID-DISPATCH-GAPS

**Related findings / functional areas / groups**

asteroid_capitalist:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F4, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist

**Trace evidence**

The functional diagnostics report two inter-dispatch gaps over one second and a maximum gap of 9.4 seconds, with two gameplay interruptions. Evidence references: eccde334133f4e5db2c565249f014b25, dc41f5ae2bb14e6bb7182b3373a15f88, 932a132cbf0847998caa0578f28d38fb. The supplied evidence does not establish whether a confirmed held action spanned either gap.

**Source functions**

Observed trace events: `eccde334133f4e5db2c565249f014b25`, `dc41f5ae2bb14e6bb7182b3373a15f88`, `932a132cbf0847998caa0578f28d38fb`; intervening decision observations include `gga-1:asteroid_capitalist:1592`, `1596`, `1600`, `1624`, `1628`, and `1632`. Relevant source functions: `agents.lumine2` action-to-input mapping (wait preserves prior held state only when `release_inputs` is false); `agents.gga_adapter` `_emit_decision` (records held-state confirmation); and the hybrid selection path in `harnesses.hybrid` (lifecycle arbitration can replace the selected plan with an empty plan). The trace does not distinguish which policy branch selected each wait. Screenshots referenced by indexed evidence: `episodes/v10-2-92-standard-4game-300-seed67_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001416.jpg`, `frame-000001604.jpg`, and `frame-000001640.jpg`.

**Root cause**

The gaps are caused by repeated wait decisions while no held input is confirmed, followed by sparse actionable selections. This establishes an executable-action coverage problem for these intervals. The trace does not establish why the decision policy chose wait, nor whether an action would have improved gameplay.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F4", "F7"], "justification": "The trace confirms repeated waits without confirmed held input across both gaps, supporting a dispatch/action-coverage defect. The specific policy branch and roadmap milestone are not established, so the milestone remains Unresolved. This proposal does not modify the persistent register.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V10.2.92-lumine2-cpu-preserved-action-coverage"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Ensure that when no input is confirmed held and the current observation permits an actionable controller decision, the selected plan does not silently devolve into repeated waits: record the wait/suppression reason and let the eligible controller produce or explicitly reject an action. Preserve intentional lifecycle baseline waits with an explicit bounded reason.

**Regression test**

Add a regression test for two cases: repeated wait selections with no confirmed held input must surface a reason and permit an eligible action decision; a lifecycle baseline pause must remain bounded and explicitly identified. Include a trace-level fixture matching the two observed gap patterns and assert that held-input state is never inferred from `release_inputs:false` alone.

**Measurable acceptance criteria**

On the trace fixture, both gaps must be classified as unheld wait intervals, not productive held-action coverage. In a future matched benchmark, emit an explicit reason for every wait/suppression in these intervals and demonstrate that no unexplained inter-dispatch gap exceeds 1.0 second while the game is active. Report this as operational coverage evidence; claim score improvement only after a matched benchmark measures it.

**Remaining uncertainties**

Previously established: The supplied compact index lists additional execution-error events, but they are not needed to establish the two gaps and do not by themselves show why wait was selected. Exact screenshot review is not necessary to answer held-input continuity, and no semantic-action quality or causal gameplay outcome is assessed.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### G2-PLAYER-IDENTITY — Spatial player identity remains unresolved

**Consolidated issue IDs**

G2-PLAYER-IDENTITY

**Related findings / functional areas / groups**

blarglike:player_identity_unresolved, cavebots:player_identity_unresolved, off_line:player_identity_unresolved

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F3

**Functional groups**

G2

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike, cavebots, off_line

**Trace evidence**

The enabled spatial world model reports unresolved player identity in all three games. Evidence references: blarglike d70a0d2351304f39994adb8aeaff31ee, 19cb102931e642c1b60ae4f4045952b9, 42b40507660c4041b02c9b0d50f24267, 408c6bc35e9d4b828976195796e847b4; cavebots 1847065aa4484681ac0d6a48783086cd, 97a2f1446c164d98a7dda0ca4d14cafe, 9cdbce029a67417aa448873d5dfa35f5, 5ff3569cdfe546d493480478e285afb7; off_line 950245b5741e46b7a2ebe24256524626, fcaf149c68b54211acb59803af477c53, c0c51fde45664706a507b492d14cb8e1, eeb4825aff2349bd90bd70fb5c4b9adc. Cavebots scored 0.0 and blarglike 0.0; off_line scored 0.0384. The evidence does not identify why identity was unresolved or establish that the implementation violated its contract.

**Source functions**

`harnesses/cpu/spatial.py` — `SpatialWorldModel` identity selection and publication logic (around lines 1070–1241), especially candidate eligibility, recent-identity retention, confirmation reasons, and the final player position. Related regression coverage: `tests/test_spatial_world_model.py` around lines 400–460. Trace references are the supplied event IDs; no full trace was loaded. Screenshots inspected are listed in confirmed_evidence.

**Root cause**

The sampled evidence points to conservative identity confirmation: candidate tracks were unknown, semantic claims were absent, and the motion-based path required repeated responses before publishing identity. In the sampled Cavebots and Off Line frames, gameplay identity could not be established from the visible terminal/start screens. Blarglike shows a dense scene with multiple plausible entities and no motion response in the sampled candidates. The Off Line event where internal confirmation is reported alongside unavailable top-level identity is an inconsistency worth targeted investigation, but these samples do not establish whether it violates the freshness/identity contract or whether the relevant track was eligible for publication.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F2", "F3"], "justification": "The evidence explains why the sampled scenes lacked publishable identity evidence but does not prove a contract violation or authorize classifying this as a defect. The Off Line diagnostic/publication mismatch needs targeted investigation before assigning a corrective version or roadmap milestone.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Keep conservative confirmation for ambiguous candidates. Investigate and, if the trace/source contract confirms a defect, correct the mismatch between `identity_diagnostics.confirmed_track_id` and published `player_track_id`/position. Add bounded trace evidence for why a confirmed internal track is ineligible for publication, including freshness, episode/scene match, and current entity presence. For a capability improvement, evaluate repeated, observation-aligned input-motion evidence over a longer active-play window and avoid treating start or defeat screens as gameplay identity evidence.

**Regression test**

Add a deterministic regression using an episode with an internally confirmed track that is stale or absent, verifying that diagnostics explain why public identity/position is withheld. Add paired cases where repeated fresh causal motion responses do publish identity and where a single high correlation or ambiguous multiple candidates do not. Include a test that a start/defeat screen alone does not establish gameplay identity.

**Measurable acceptance criteria**

In synthetic tests, a single correlated response never confirms identity; repeated fresh causal responses confirm the same track and publish a position tied to the source observation; stale, absent, cross-episode, or ambiguous tracks remain unpublished with an explicit reason. On a matched benchmark, report per-game identity-confirmation coverage and false-confirmation rate from traces; accept a gameplay correction only if the false-confirmation rate does not increase and identity coverage improves on active-play observations. Gameplay score impact remains unvalidated until that benchmark is run.

**Remaining uncertainties**

Only the supplied identity event samples and selected screenshots were examined. The samples do not establish what visual or input-motion evidence was available across the full episodes, nor whether the Off Line internal confirmation was fresh and eligible for publication. Score coincidence does not establish that unresolved identity caused the episode outcomes.

### G3-BEHAVIOR-VISUAL-EVIDENCE — Behavior outcome quality was not assessed from retained screenshot pairs

**Consolidated issue IDs**

G3-BEHAVIOR-VISUAL-EVIDENCE

**Related findings / functional areas / groups**

asteroid_capitalist:visual_quality_not_assessed, blarglike:visual_quality_not_assessed, cavebots:visual_quality_not_assessed, off_line:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F3, F4, F7

**Functional groups**

G2, G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

The diagnostics report zero reusable-behavior candidates and zero assessment windows with pre/post screenshots. Behavior-transition observations were recorded (Asteroid Capitalist 655, Blarglike 27, Cavebots 1,435, Off Line 676), but selected-behavior samples contain null event and behavior fields. Evidence references: Asteroid Capitalist 850682863c6d43aba72ba2d6c16e37dd, b58d428c590a478d8de31dd095334851, 88df9f36cc6c4c29ba89eb7ce4c1a826, c2d475b3b45149d8a2c15989722a633d; Blarglike 34ee07fb08804f679bcf9220665e3f87, 6acdf367ce8a4adf8db5e07b6d64db95, 9a7a8578a1aa418a8fd456e0e706d4c2, be11be09ba5148b68b055c2861fd77fb; Cavebots b2ddc6be585940e095d599c7126fe0ee, 50ddd5f0a0f4435ab2bc976108fdf6de, bbb210cd2a644ae2a4c12d673841ab84, 27e6ba3b296a462292d7737afa8d6643; Off Line 552d12b23e2546218d5d722ea6cf9159, 9b4c2dd508ad466db7c91dd961042ae3, a85f96a2d05548519146e1afff4598c3, 868570cec2ad4f768c7474d26c775902.

**Source functions**

Trace: episodes/v10-2-92-standard-4game-300-seed67_r01_02_blarglike_blarglike/trace.jsonl (event be11be09ba5148b68b055c2861fd77fb, observation gga-1:blarglike:24; dispatch 4e9b8f3d0e1e4952a389964a60014c7c; feedback 51647ee4a8a949988c96daefb109d3cd). Cavebots trace: event 50ddd5f0a0f4435ab2bc976108fdf6de at gga-1:cavebots:68, dispatch ca2517988b424eda8175bf48625679e9, feedback 917f180f571144f49e2c200018c6ff80; subsequent selected decision bbb210cd2a644ae2a4c12d673841ab84 at gga-1:cavebots:76 and completion 74d97348b57449bead528080191ad252. Off Line trace: event 868570cec2ad4f768c7474d26c775902 at gga-1:off_line:32, dispatch 9be3773f13074f1a8bda233f250a1d10, feedback 6ae34d71b4ad45668c59025bf5aadf7a. Screenshots: episodes/v10-2-92-standard-4game-300-seed67_r01_02_blarglike_blarglike/screenshots/frame-000000024.jpg; episodes/v10-2-92-standard-4game-300-seed67_r01_03_cavebots_cavebots/screenshots/frame-000000076.jpg; episodes/v10-2-92-standard-4game-300-seed67_r01_04_off_line_off_line/screenshots/frame-000000032.jpg. Source functions: Lumine2CPUPolicy._record_arbitration and _arbitration_proposal in agents/lumine2_cpu.py; GGAAgentAdapter._selected_screenshot, _retain_pre_action_screenshot, and _trace_observation in agents/gga_adapter.py. The adapter’s paired-post selection condition is at agents/gga_adapter.py:1972-1976; arbitration emission is at agents/lumine2_cpu.py:1860-1879.

**Root cause**

The evidence gap is confirmed: traces establish candidate selection, arbitration, dispatch, and execution status for representative CPU actions, but the retained windows lack the exact linked screenshot pairs needed to assess observed progress. The source has paired-post capture logic, but this artifact does not establish why those windows failed to retain a post frame; that implementation-level cause remains unresolved.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F4", "F7"], "justification": "Trace evidence resolves selection, arbitration, dispatch, and execution status for representative CPU actions, but screenshot pairs do not resolve visual outcome quality. No gameplay defect or score effect is established.", "roadmap_milestone": "V10 Spatial understanding and world modelling", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For sampled behavior/action assessments, persist and trace the exact pre-action and first post-action screenshots, each linked to observation ID, frame ID, candidate/behavior ID, execution ID, and physical dispatch ID. Record a grounded visual progress signal against that pair; mark the window unassessable if either image or correlation is missing.

**Regression test**

Add a synthetic trace regression fixture covering candidate availability, CPU selection, final arbitration, physical dispatch, execution feedback, and a linked pre/post screenshot pair. Assert the pair uses the dispatched execution’s source observation and the subsequent observation; assert missing or mismatched images produce an unassessable result rather than a progress judgment.

**Measurable acceptance criteria**

For each of the four affected games, retain at least one representative selected-behavior window with exact linked pre/post screenshots and trace records for candidate availability, final selection, physical dispatch, feedback, and observed progress. Require 100% of windows included in semantic assessment to pass these linkage checks; otherwise report them as unassessable. This is an evidence-coverage criterion, not a gameplay-score claim.

**Remaining uncertainties**

Previously established: The run does not show why the adapter’s paired-post capture condition did not yield linked post-action screenshots for these windows. The available screenshots and execution feedback do not establish whether the selected actions produced useful progress. No semantic decision assessment is made without exact pre/post evidence.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### R-05 — Three decision timeouts occurred in Asteroid Capitalist

**Consolidated issue IDs**

R-05

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist

**Trace evidence**

R-05 reports three decision timeouts at events 9c1ca32ea10b49cca4891bb7aaf05966 (81.6s), 1095ef7c710944f4828a09633a4275ef (89.8s), and cac2d2180c3c4563a9d58084ee928959 (96.8s). No execution errors were reported. The run recorded three decision timeouts overall.

**Source functions**

Supplied ABTI R-05 evidence; no repository source function or line reference was included.

**Root cause**

Unresolved. The events establish timeouts but do not show the phase or mechanism that caused them.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

failed

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

### R-12 — Action accounting disagrees with traced decisions and dispatches

**Consolidated issue IDs**

R-12

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

R-12 fails: effective-action totals exceed selected non-skip decisions in Asteroid Capitalist (2,975 vs 1,488) and Blarglike (2,975 vs 1,491); traced completed actions also differ from effective totals in all four games. Cavebots has 15 more effective actions than traced completions; Off Line has 1,067 more. The supplied R-12 evidence entries have null event IDs and paths, so no exact trace event can be cited.

**Source functions**

Supplied ABTI R-12 observed counts; no repository source function or line reference was included.

**Root cause**

Unresolved. The aggregate accounting mismatch is established, but the supplied evidence does not identify the producer or reconciliation path responsible.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

deferred

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 655 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 27 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 1435 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 676 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=655.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=27.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1435.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=676.
