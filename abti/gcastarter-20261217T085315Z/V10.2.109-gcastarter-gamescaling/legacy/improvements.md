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

### long_inter_dispatch_gap — Long gaps between physical dispatches need attribution

**Consolidated issue IDs**

long_inter_dispatch_gap

**Related findings / functional areas / groups**

cavebots:long_inter_dispatch_gap, off_line:long_inter_dispatch_gap

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

cavebots, off_line

**Trace evidence**

Cavebots has 65 reported inter-dispatch gaps over one second and a maximum gap of 5.4 seconds; supplied finding references: 9074faf6143446dead88ef33db1c4a17, 3c51ac18365947b0907b7131a77bcb3c, d44a9276650840d68158515808df80d5, e01193f809e14ca3bdfbbbc0d7e2cf95, 2793860837644303b8c8e0d7a620f259, 998229939db943afb4da9314cfe6e1e5, a066f379b1324f7b998442ce38eeb149. Off Line has 17 gaps over one second and a maximum gap of 6.0 seconds; references: 175c7f8ea94a4242aeb0868398523157, 2e2399cd31ab47bb9d6b8278102f1fa6, 6858974273ef4164a30dae8ff1486b57, 1dfac3019e5a4bdb8021a4d6a0cbc43b, 21469c47c1994ef99e97a942fc8f4c7a, 3d0d79104fc144c387694f891ea80b0d, 0b8b032106154235bb2bc062a5170c03, df33b2f917cd4d5fa22ff81ee8185d2a. The supplied summary does not state whether confirmed held actions span these gaps. Runtime reports zero execution errors and zero decision timeouts.

**Source functions**

tools/abti/checks.py (specific function or line reference not supplied); data/experiments/V10.2.109-gcastarter-gamescaling/gcastarter-20261217T085315Z/abti/V10.2.109-gcastarter-gamescaling/staged-investigation/evidence-package.json

**Root cause**

Unknown: gaps may reflect a confirmed held action or a decision path that returned wait or suppressed an executable action. The supplied evidence does not distinguish these causes.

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

### lifecycle_uncertainty_without_runtime_gate_diagnostics — Lifecycle state remains unknown throughout the episodes

**Consolidated issue IDs**

lifecycle_uncertainty_without_runtime_gate_diagnostics

**Related findings / functional areas / groups**

asteroid_capitalist:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

E-01 reports uncertain/unknown lifecycle state for 299.6 of 299.6 seconds in each game. Functional diagnostics report lifecycle_gate_status=missing_runtime_gate_diagnostics in all four, while per-game summaries show lifecycle_state_percent unknown: 100%, zero lifecycle transitions, and no event IDs for E-01 evidence. GCA Starter still completed the episodes and recorded 1,037, 990, 1,020 and 636 completed actions respectively; these counts do not establish whether lifecycle gating behaved correctly.

**Source functions**

Artifact: `data/experiments/V10.2.109-gcastarter-gamescaling/gcastarter-20261217T085315Z/episodes/*/trace.jsonl` (four traces; targeted event-type counts and sampled decisions). Source functions: `agents/gcastarter.py:GcaStarterPolicy.decide`; `agents/gamescaling.py:make_gamescaling_policy`; `harnesses/hybrid.py` lifecycle evaluation and evidence emission around `lifecycle_manager.observe`; `tools/abti/analysis.py:_lifecycle_confirmation_gates`, `analyse` lifecycle state aggregation; `tools/abti/checks.py` E-01 lifecycle uncertainty check.

**Root cause**

GCA Starter's selected path does not run the lifecycle manager. `GcaStarterPolicy.decide` in `agents/gcastarter.py` selects an action from its CPU explorer or a fresh GameScaling proposal, then emits an arbitration event; it does not assess lifecycle state or gate the action. Lifecycle assessment and `lifecycle.evidence` emission exist in the other adapter path, including `GameScalingCPUAdapter` in `agents/gamescaling.py` and the evaluation/emission code in `harnesses/hybrid.py`, but those are not the GCA Starter decision path. Separately, ABTI treats the absence of lifecycle samples as unknown duration: `tools/abti/analysis.py` builds state durations from lifecycle events or decisions, while `tools/abti/checks.py` flags unknown/uncertain duration. Thus “unknown throughout” is a report-level representation of missing instrumentation, not evidence that a runtime lifecycle assessment repeatedly returned unknown.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The investigation resolves why the evidence is absent, but does not establish an approved roadmap initiative to add lifecycle behavior to GCA Starter or change the current milestone scope.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Represent absent lifecycle samples as unavailable/not exercised in ABTI instead of attributing the entire episode duration to unknown lifecycle state. If GCA Starter is expected to have lifecycle gating, add it to that policy path and emit bounded lifecycle assessment and gate evidence correlated to observation and decision IDs. Treat that integration as a separately approved runtime change; this investigation does not establish that the benchmark path was intended to include it.

**Regression test**

Add a synthetic ABTI regression case with an episode containing decisions and dispatched actions but no lifecycle events or lifecycle fields: assert lifecycle state duration is unavailable, E-01 does not report 100% unknown, and diagnostic status indicates lifecycle was not observed. If lifecycle support is added to GCA Starter, add a policy-path test asserting each evaluated lifecycle state is traced with its observation ID and that non-active states gate action selection according to the declared policy.

**Measurable acceptance criteria**

For traces without lifecycle samples, ABTI reports lifecycle coverage as unavailable/not exercised and does not calculate an unknown-state duration fraction. For a lifecycle-enabled GCA Starter run, lifecycle assessment events correlate to observations and decisions, gate outcomes are recorded, and tests verify that gated actions are suppressed or explicitly allowed according to state. No gameplay score impact is established by this investigation.

**Remaining uncertainties**

The traces establish that this GCA Starter path emitted no lifecycle assessment or gate evidence. They cannot show whether the lifecycle manager would have classified the screenshots correctly or how lifecycle gating would have changed actions. The title-screen screenshot and later gameplay screenshot are not paired with lifecycle assessments; no causal conclusion about action or score outcomes follows.

### visual_quality_not_assessed — Reusable-behavior outcomes lack visual assessment

**Consolidated issue IDs**

visual_quality_not_assessed

**Related findings / functional areas / groups**

asteroid_capitalist:visual_quality_not_assessed, blarglike:visual_quality_not_assessed, cavebots:visual_quality_not_assessed, off_line:visual_quality_not_assessed

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F3, F7, F8

**Functional groups**

G2, G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

ABTI reports 1,172, 1,308, 1,228 and 1,353 behavior transitions respectively, but zero reusable-behavior candidate observations, zero sampled assessments, and no assessment windows with pre/post screenshots. The listed finding references are 1bc144e29de24fdc96f9cd3eeaaa7839, f2c2dfee406d463aa5b648344e9c0a62, a1a6c3999b9a4a73acd04e2cb71cbffd, 39e1d78972774246998afcf22edf41ca (Asteroid); ac333c459a1644b2a37dfd827a28a4e6, ca0adc2477d94d42b5abac4d5c7381f9, 37ddad750910420db075769a915cca85, e21713631b4e46a5ac04fc2fcc1abb1e (Blarglike); 88012538db444050bc73c89fd0067bab, 5ecc6c00ecda4f31bb6b0dc2d276de8f, 162d830ebb0e4ec4ab4cfd6318720e95, c5ee8bded8154595bf27bffb26a50715 (Cavebots); b7ff7666e9c94421beaf614bb74d6cf3, 301f27404ad84bf683a77089d4ec6ea0, 6e0b22d127634c8485825666580f7455, bdb92a5e14f24fe8989b6a819d2f9158 (Off Line). No supplied decision windows or screenshots support judging behavior quality.

**Source functions**

tools/abti/checks.py (specific function or line reference not supplied); data/experiments/V10.2.109-gcastarter-gamescaling/gcastarter-20261217T085315Z/abti/V10.2.109-gcastarter-gamescaling/staged-investigation/evidence-package.json

**Root cause**

The supplied evidence does not establish whether reusable behaviors were available, selected by CPU, accepted in final arbitration, physically dispatched, or followed by progress. The ABTI finding describes missing assessment evidence, not demonstrated poor behavior or a runtime defect.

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

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 1172 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 1308 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 1228 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 1353 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1172.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1308.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1228.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1353.
