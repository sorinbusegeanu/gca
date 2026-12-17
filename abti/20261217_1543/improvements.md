# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (3)

**Counts by severity**

high (2), medium (2)

**Counts by target version**

Unresolved (4)

## Current-version corrections

### V81-05 — Lifecycle remains uncertain during gameplay

**Consolidated issue IDs**

V81-05

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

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

E-01 reports uncertain/unknown lifecycle state for 299.6 of 299.6 observed seconds in each game. The per-game diagnostics also report 100% unknown lifecycle state and missing runtime gate diagnostics. E-01 evidence has no event IDs, timestamps, or episode IDs, so this run does not localize the cause. Earlier issue-register evidence records lifecycle confirmation and recovery exhaustion as unresolved under V81-05.

**Source functions**

`agents/gamescaling.py`: `GameScalingAgent.decide` (around line 1342) calls `VisualLifecycleManager.observe`, routes non-active lifecycle results to `gamescaling-cpu-lifecycle`, and places only the state and owner in `_last_trace` (around lines 1362–1377). `harnesses/lifecycle.py`: `VisualLifecycleManager.observe` (around line 1394) computes `confirmation_gates` and `gate_failures` (around lines 2273–2335). `agents/gga_adapter.py`: `_hybrid_decision_trace` (around line 84) and `_emit_agent_decision_event` (around line 1568) serialize lifecycle data; the inspected decision record contains no gate map.

**Root cause**

The supplied evidence supports missing or unrecorded lifecycle gate diagnostics on the GameScaling trace path; it does not demonstrate that fresh visual lifecycle evidence is ignored. At the inspected observation, title/Play evidence was recognized and used for a click, while active gameplay was not confirmed. Whether each of the other three games similarly recognized lifecycle evidence cannot be established from the inspected bounded sample.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The GameScaling trace path omits structured lifecycle gate diagnostics even though the lifecycle manager computes them. This is a traceability defect that prevents resolution of the high-uncertainty finding; the evidence does not establish that lifecycle recognition itself fails or that gameplay progression is blocked.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "V10.2.114-ordered-collision-path"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Extend the existing GameScaling lifecycle trace boundary to emit a bounded structured lifecycle assessment for each decision: normalized state, transition, evidence identifiers/currentness, confirmation gate outcomes, and gate-failure reasons. Keep it observation-correlated and exclude screenshot/OCR bulk payloads. This allows ABTI to distinguish conservative confirmation from absent or stale evidence without changing lifecycle arbitration.

**Regression test**

Add focused tests for the GameScaling trace serialization: (1) a title screenshot with fresh OCR Play evidence emits the title/uncertain state, the recognized evidence reference and failed active-confirmation gates; (2) fresh post-dispatch active evidence emits successful gate outcomes and active state; (3) stale or out-of-order OCR is explicitly marked stale and cannot confirm active; (4) a GameScaling decision without lifecycle diagnostics fails the trace contract. Use synthetic observations and trace assertions; no gameplay run is implied.

**Measurable acceptance criteria**

For every GameScaling CPU lifecycle decision, the authoritative trace includes an observation-correlated structured assessment with state, evidence freshness and gate outcomes. On the title/Play fixture, Play evidence is present, active confirmation is false, and the blocking gate reasons are recorded. On a fresh post-dispatch active fixture, active confirmation and its supporting gates are recorded. ABTI reports missing gate diagnostics as zero for covered GameScaling decisions; report lifecycle confidence separately from configuration presence. Validate with focused tests and a retained artifact replay, then validate runtime coverage in a benchmark before claiming gameplay acceptance.

**Remaining uncertainties**

Previously established: Only one decision and its screenshot were retrieved for direct semantic review. The supplied index's other listed trace samples do not include lifecycle decision IDs or screenshots, so this evidence does not establish whether the same evidence handling occurs in Blarglike, Cavebots, or Off Line. No causal gameplay outcome is established. Correction is proposed only; no files were modified and no gameplay was run.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-02 — Long gaps between physical dispatches have unresolved causes

**Consolidated issue IDs**

V81-02

**Related findings / functional areas / groups**

asteroid_capitalist:long_inter_dispatch_gap, blarglike:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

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

asteroid_capitalist, blarglike, off_line

**Trace evidence**

The supplied diagnostics report 40 inter-dispatch gaps over 1 second in Asteroid Capitalist, 13 in Blarglike, and 15 in Off Line; maxima are reported as 10.0, 10.0, and 1.6 seconds respectively. The finding recommends checking whether a held action spans the gaps. The evidence does not provide the gap event IDs or paired input/decision records needed to determine whether action suppression, waiting, or held input explains them. Existing issue V81-02 concerns missed decision boundaries, so a shared cause is not established.

**Source functions**

Trace source: episodes/20261217_1543_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl and episodes/20261217_1543_r01_02_blarglike_blarglike/trace.jsonl, at the event IDs listed above. Dispatch event construction/emission: agents/gga_adapter.py functions around input-event construction (lines 446, 505–545) and dispatch emission (around 1184). No source function is established as the gap cause. The supplied evidence index does not name Off Line gap events or screenshots that resolve continuity.

**Root cause**

Unresolved. A held control at a sampled dispatch does not show whether it remained held until the next dispatch, and the supplied sample set lacks exact gap boundaries and intervening decision/dispatch lifecycle records for every reported gap. Consequently, neither held-action continuity nor a decision/dispatch stage withholding an executable action is demonstrated.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "Current samples confirm held controls at several dispatch instants, but do not resolve continuity or stage attribution across each reported gap. Evidence is insufficient to classify a defect or assign a roadmap milestone.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For each detected >1-second physical-dispatch gap, persist a compact correlated interval record with prior and next physical_dispatch_id, observation_id, held-control state transitions, action execution lifecycle state, decision/request/proposal terminal state, and timestamps. Attribute a gap to held input only when hold continuity is explicitly confirmed for the full interval; otherwise identify a waiting/suppression stage only when its trace records show an executable action was withheld. Preserve unknown attribution when transitions or lifecycle evidence are missing.

**Regression test**

Add a deterministic trace-fixture regression test covering: a control held continuously across a gap; an explicit release followed by no dispatch; a decision returning wait; an executable decision suppressed before dispatch; and missing transition evidence. Assert that only the first is attributed to held input, each other case is assigned to its evidenced stage, and incomplete records remain unresolved. Include an Off Line fixture and one fixture per reported game.

**Measurable acceptance criteria**

For all 40 Asteroid Capitalist, 13 Blarglike, and 15 Off Line reported gaps, produce an exact pair of boundary event IDs and trace-linked held-state/lifecycle evidence. Every gap must be classified as confirmed held input, an evidenced decision/dispatch wait or suppression stage, or explicitly unresolved due to missing evidence. The regression fixtures must pass, and the trace must not label a gap as held without continuous state evidence. This investigation provides no score-causality claim; any later performance claim requires a benchmark under the fixed standard protocol.

**Remaining uncertainties**

Exact event IDs for the complete gap set, including Off Line, were not available in the supplied compact index. Screenshot evidence does not establish physical input continuity or dispatch-stage causality; no semantic decision assessment is supported.

### SPATIAL-PROVENANCE-20261217 — Spatial identity and observation provenance remain unresolved

**Consolidated issue IDs**

SPATIAL-PROVENANCE-20261217

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F3, F4

**Functional groups**

G2, G3

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

Spatial updates ran 5,957 times, but S-01 failed because source observations were incomplete. The functional diagnostics report unresolved player identity in all four games. S-02 also records 47 motion-confirmed identity observations across Asteroid Capitalist and Blarglike, so the evidence does not establish a uniform localization failure. Exact S-01 event IDs include 9adfa3274a8e45ee8abf50aca7cd8198, ccb5a1cbc8fb4bc5b8cb5645a2ce699a, and 64abba0d71414634aa25df9c263c6c47; S-02 includes 001d703424604c61a5527a4ab2a357b1 and cc31f821c18e4105bef199de2147adc9.

**Source functions**

Trace files: `episodes/20261217_1543_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl` lines 13, 20, 32, and 5173; `episodes/20261217_1543_r01_02_blarglike_blarglike/trace.jsonl` lines 375 and 421, plus nearby observation and semantic events at lines 2–35 and 374–426. Source functions: `agents/lumine2_cpu.py:Lumine2CPU._confirmed_input_events`, `Lumine2CPU._update_spatial_state`, `Lumine2CPU._refresh_exploration_candidates`, and `_apply_spatial_effect`; `harnesses/cpu/spatial.py:SpatialWorldModel.update_frame` and `SpatialUpdateWorker.submit`; `tools/abti/checks.py` S-01 provenance completeness logic. Screenshot paths in the supplied evidence index were not opened: the inspected trace fields resolve the provenance and freshness question, and do not provide exact paired visual evidence for judging the semantic identity decisions.

**Root cause**

The evidence identifies two connected but distinguishable constraints. First, the world model requires visual entity tracks that are current enough to attach a position; confirmed input-motion correlation can identify a track while the corresponding player position remains absent. Second, delayed semantic claims are source-bound and revalidated against matching track, episode, scene, observation and timestamp before use. In the inspected Asteroid Capitalist sample, the semantic response completed for observation `:4` while the spatial update was processing `:16`, and the model correctly did not treat that stale claim as current identity. The evidence does not establish that `_confirmed_input_events` drops complete provenance; it explicitly passes retained confirmed inputs to the worker. Nor does this event sample prove which source-observation completeness predicate caused S-01 to fail across all 5,957 updates. The supported finding is incomplete/lagging visual entity provenance at the world-model input boundary, with downstream position-dependent candidate use gated on current tracks. Causal effect on score is unresolved.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F2", "F3", "F4"], "justification": "The evidence supports an observation-freshness and position-availability investigation under the authoritative V10 spatial understanding and world modelling milestone, but does not isolate a confirmed implementation defect or demonstrate gameplay/score causality. A proposal does not alter the register.", "roadmap_milestone": "V10", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

At the observation-to-spatial boundary, carry an explicit provenance record per entity and player claim: source observation ID, capture timestamp, episode/scene, and whether its geometry belongs to the current frame or is retained prediction. Reject stale semantic claims as today, but preserve them as historical evidence rather than silently presenting them as current; attach current visual tracks to the exact image observation processed by the worker. Ensure worker replacement/coalescing cannot emit a result as current without exposing its actual source observation. Downstream candidate refresh should use player position only when it is current or explicitly allowed as a bounded prediction, and report which case it consumed. Do not weaken identity confidence or freshness checks to increase identity counts.

**Regression test**

Add deterministic regressions for (1) delayed semantic response from an older observation while the current frame has no matching entity, asserting no current player position is emitted; (2) valid input-motion identity with absent/stale entity position, asserting confirmed identity remains distinct from position availability and spatial candidate refresh does not consume a position; (3) worker frame coalescing, asserting each result’s source observation and timestamp match the image/entities actually processed; and (4) fresh matched semantic plus entity evidence, asserting the exact source observation is retained through world-state emission and candidate refresh. Synthetic trace cases should separately test S-01 completeness for current, stale, and missing provenance.

**Measurable acceptance criteria**

On these regressions, every spatial entity/player position carries a nonempty source observation ID and capture time; a current-position claim must match the image/entity observation actually processed, and any stale/predicted position must be explicitly marked with age and source. S-01 must fail on missing or mismatched provenance and pass only when all emitted updates meet its declared provenance condition and measured processing P95 is within its 200 ms limit. On a paired, fixed-seed benchmark comparison after a correction, report player identity/position availability and candidate selection differences with exact traces; make no score-causality claim unless controlled repeated runs support it. Score effect remains unestablished in this investigation.

**Remaining uncertainties**

The supplied evidence does not identify the aggregate S-01 failure event set or whether it comes from missing `source_observation_id`, evaluator exclusion flags, or processing-latency availability. Motion-confirmed identity does not establish visually correct player identity without exact paired image and trace evidence. Candidate selections and score response to corrected provenance were not established; no decision-quality assessment is warranted from the examined events.

### V81-03 — Score regressions against historical runs are not causally attributable

**Consolidated issue IDs**

V81-03

**Related findings / functional areas / groups**

asteroid_capitalist:visual_quality_not_assessed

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

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

The current aggregate is 0.046281. Reported historical deltas are negative, including against V10.2.112 (aggregate 0.072440), but both references are explicitly marked incompatible historical context. The run therefore establishes scores, not a comparable regression or its cause. The prior issue register has V81-03 for score regressions; this run does not supply matched trace comparisons to resolve causal attribution.

**Source functions**

Current artifact: /home/zodrak/gca/data/experiments/V10.2.114-ordered-collision-path/20261217_1543/config.json and the supplied compact index excerpts for episodes/20261217_1543_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl. Reference configurations: /home/zodrak/gca/data/experiments/V10.2.112-gcastarter-notebook-parity/gcastarter-20261217T141216Z/config.json and /home/zodrak/gca/data/experiments/V10.2/20261207_v102_submission_routing_300/config.json. No implicated source function identified.

**Root cause**

Unresolved. Configuration evidence confirms that the historical runs are not capability-compatible with the current benchmark. The available evidence cannot isolate behavior associated with per-game score differences or attribute the differences causally. No source function is implicated by this investigation.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8"], "justification": "The evidence resolves why the reported historical deltas cannot establish a comparable regression: the runs use materially different agents, capabilities, and—in one reference—model and source revision. It does not identify a specific behavioral cause or support a corrective patch or roadmap association.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For an attributable comparison, run the same four games under a fixed harness/source revision, agent and model configuration, enabled capability set, game duration, seed, and scoring protocol. Compare each game's trace in matched observation/action intervals, using exact retained pre/post screenshots and aligned trace events to identify candidate behavior differences. Repeat the matched comparison across seeds before attributing consistent differences to a behavior. Preserve the historical runs as incompatible context; do not infer a correction from their aggregate score deltas.

**Regression test**

Regression test proposal: a comparison validator rejects or labels as incompatible any pair of runs whose source revision, agent/model configuration, capability flags, per-game duration, seed, or scoring protocol differ. For a compatible pair, verify that each reported behavioral comparison cites aligned trace event IDs and observation IDs, and exact pre/post screenshot paths. This investigation did not run tests or gameplay.

**Measurable acceptance criteria**

A future comparison is eligible for behavioral attribution only when all listed benchmark configuration fields match and its per-game trace intervals are aligned by observation/action evidence. Any claimed decision-quality difference must cite exact pre/post screenshots and trace IDs. A causal defect claim additionally requires a controlled repeat showing the behavior difference persists across seeds; score changes alone do not meet acceptance.

**Remaining uncertainties**

Previously established: No exact matched current/reference trace interval or cross-run screenshot pair was available to explain per-game behavior differences. The supplied current-run screenshots do not support comparison against the references. No source function or confirmed defect can be identified from this evidence.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 266 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 1027 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 1271 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 128 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=266.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1027.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1271.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=128.
