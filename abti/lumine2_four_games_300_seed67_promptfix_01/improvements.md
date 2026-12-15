# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (3)

**Counts by severity**

high (2), medium (2)

**Counts by target version**

Unresolved (4)

## Current-version corrections

### LUMINE2-REG-01 — Large score regressions in Asteroid Capitalist, Blarglike, and Off Line have no established cause

**Consolidated issue IDs**

LUMINE2-REG-01

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed, off_line:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Functional groups**

G3, G4, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, off_line

**Trace evidence**

The run scored 0.143648 overall. Relative to the supplied historical V10.2 context, normalized scores fell by 0.494792 in Asteroid Capitalist, 1.0 in Blarglike, and 0.934699 in Off Line. That reference is explicitly incompatible, so the comparison identifies regressions for investigation but does not establish their cause. The V10.2.67 reference is incomplete. Repeated valid-empty model outputs are recorded, but the supplied evidence does not establish whether those decisions were inappropriate for the observed states.

**Source functions**

Artifact trace paths: `episodes/lumine2_four_games_300_seed67_promptfix_01_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl`, `episodes/lumine2_four_games_300_seed67_promptfix_01_r01_02_blarglike_blarglike/trace.jsonl`, and `episodes/lumine2_four_games_300_seed67_promptfix_01_r01_04_off_line_off_line/trace.jsonl` under the provided artifact root. Screenshot: Blarglike `frame-000000160.jpg` at the path recorded above. Relevant source: `agents/lumine2.py`, especially the inference/translation path that records `valid_empty_action` and returns a `Lumine` action chunk; dispatch is represented by the `agent.decision` and `action.execution_feedback` trace events. Experiment context: `docs/experiments/V10.2.71-lumine2.md` documents title-screen click failures and says score impact remains unvalidated.

**Root cause**

Confirmed local failure mode: valid-empty Lumine outputs are translated into executable-looking pointer-position sequences, but they contain no key or button input and result in `actual_input: false`. At the matched Blarglike title screen, the visible instruction called for a key press, so this decision failed to start the game. This supports a specific Blarglike decision defect and a repeated no-input condition across the three games. It does not establish that this condition caused the aggregate score regressions; equivalent screenshot-grounded decision quality and score attribution are not available for Asteroid Capitalist or Off Line.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F5", "F7"], "justification": "The matched Blarglike screenshot and trace establish an inappropriate no-input decision at a screen explicitly requiring a key to begin, so this is more specific than an investigation-only finding. The authoritative roadmap does not name a milestone association for this defect; retain `Unresolved`. V10.2.71-lumine2 is the current benchmark profile and can be used for a corrective patch target. No gameplay-score causality is claimed and the register is unchanged.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "V10.2.71-lumine2"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For visible title/start instructions, make a valid-empty model response trigger a bounded retry/decision path that emits a supported start input only when the current screenshot and public controls support it; do not represent an input-free pointer sequence as gameplay progress. Preserve explicit no-op behavior where the screenshot supports waiting. Treat repeated valid-empty/no-input feedback as a stuck-state signal and request a fresh grounded decision rather than replaying the same no-op.

**Regression test**

Add a deterministic regression fixture pairing the retained Blarglike title-screen screenshot and public “Press Any Key to Begin” instruction with a valid-empty Lumine response. Assert the adapter does not dispatch a no-input sequence as the resulting action, selects a supported start key action (or explicitly requests a grounded retry), and records a resulting execution feedback event with actual input. Add fixtures for ordinary states where waiting is appropriate to ensure the fallback does not invent an input. Keep score claims separate from these functional tests.

**Measurable acceptance criteria**

On the deterministic Blarglike fixture, a valid-empty response at the title screen must not produce a sequence whose steps all have empty keys/buttons; a supported start input must be dispatched and confirmed by feedback. In a matched, same-seed 300-second rerun, record per-game normalized scores and valid-empty/no-input counts for all three games; consider gameplay impact supported only if the relevant per-game score improves over a compatible baseline and the matched trace shows the no-input pattern reduced. The incompatible historical comparisons cannot serve as that baseline.

**Remaining uncertainties**

Previously established: The retained screenshot directly matches Blarglike observation 160 only. The provided compact evidence does not establish screenshot-grounded appropriateness for the sampled Asteroid Capitalist or Off Line no-input decisions, nor whether other active inputs span the reported long dispatch gaps. The task’s incompatible/incomplete reference runs and absent compatible matched rerun leave the causal contribution to score regression unresolved. No persistent issue register was changed.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### LUMINE2-VIS-01 — Selected behavior quality cannot be assessed from this evidence package

**Consolidated issue IDs**

LUMINE2-VIS-01

**Related findings / functional areas / groups**

asteroid_capitalist:long_inter_dispatch_gap, cavebots:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F3, F7, F8

**Functional groups**

G2, G4, G5

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

The supplied G3 diagnostics report 496, 313, 442, and 134 behavior transitions respectively, but zero reusable-behavior candidate observations and zero CPU-selected observations. No component decision windows or attached visual evidence were supplied, and the diagnostics report zero windows with retained pre/post screenshots. The transition samples have no event IDs or behavior details, so selection, arbitration, physical dispatch, and progress cannot be reconciled.

**Source functions**

Artifact traces: asteroid episode, sequences 292–308; cavebots episode, sequences 2561–2569. Relevant source functions: `GGAAdapter.step`, `GGAAdapter._is_lumine2_controller`, `Lumine2Policy` decision path, and `translate_lumine_actions` in `agents/gga_adapter.py` and `agents/lumine2.py`.

**Root cause**

The evidence gap is confirmed: the sampled decisions are recorded as `lumine2` with null candidate IDs, and the traces contain no candidate-set, CPU-selection, or arbitration record for these windows. The selected behavior’s availability and quality therefore remain unknown. This does not establish a defect in reusable-behavior selection.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F7", "F8"], "justification": "The requested investigation confirms direct model decisions and dispatches in the inspected examples, but lacks candidate availability and CPU/final arbitration evidence. No behavior-selection defect or roadmap milestone is established.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Add bounded trace evidence at the decision boundary recording eligible reusable-behavior candidates, CPU choice, final arbitration choice and rationale, controller/mode, and links to the selected action’s execution and dispatch IDs. Preserve exact pre/post observation and screenshot references. This would make candidate absence distinguishable from candidates that were available but not selected.

**Regression test**

Add a synthetic trace regression test with (1) multiple available behavior candidates, (2) a CPU selection, (3) a different final arbitration choice, and (4) correlated physical dispatch and paired observations. Assert all four stages and screenshot references are recoverable by observation/execution ID. Add a no-candidate case and assert it is explicitly recorded as an empty candidate set rather than omitted.

**Measurable acceptance criteria**

For every sampled behavior decision window, the trace reports candidate availability (including explicit empty sets), CPU selection, final selection, and dispatch linkage, with exact pre/post observation IDs and retained screenshot paths. A saved-trace analysis test recovers these fields without loading full traces. Keep behavior quality unclassified where the candidates or decision chain remain unavailable.

**Remaining uncertainties**

Previously established: The two sampled windows cannot establish candidate availability or generalize to the four games. The asteroid action is visually ineffective in the paired frames and associated with no visible screen progress; the evidence does not prove causality. The cavebots click is associated with a new Patrol bot tooltip and is consistent with a successful inspection, but does not establish a gameplay objective benefit. No decision-quality conclusion is made about reusable behaviors.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### R-09 — Action starvation intervals occur across all four games

**Consolidated issue IDs**

R-09

**Related findings / functional areas / groups**

off_line:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F9

**Functional groups**

G4, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

ABTI reports 21 starvation intervals across the run, with durations up to 20.2 seconds in the supplied samples. For example, event 6b70eedf1cc742dcbaa82609ea92b024 identifies an Asteroid Capitalist interval from 143.2 to 152.2 seconds, with first and last observations gga-1:asteroid_capitalist:2864 and gga-1:asteroid_capitalist:3036. Event 8e1b6b10fe81432db80229349639f7a3 identifies an Off Line interval beginning at 0.8 seconds. ABTI recommends checking whether held actions span the gaps; the supplied summary does not provide that reconciliation.

**Source functions**

Trace records under data/experiments/V10.2.71-lumine2/lumine2_four_games_300_seed67_promptfix_01/episodes/*/trace.jsonl; R-09 interval records in abti/deterministic-evidence.json. Source function names are unavailable in the supplied evidence index, which contains no source references. The trace identifies decision and dispatch events but does not establish which runtime function caused each gap.

**Root cause**

Unresolved. The trace evidence inspected does not reconcile continuous physical input state against every interval, and the available screenshots do not show exact pre/post states for the intervals. A no-release flag on a dispatched chunk is not sufficient evidence that the control remained held until the interval ended.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7", "F9"], "justification": "The available trace records show some correlated chunk dispatches and mixed feedback but do not prove continuous held input or establish that executable actions were suppressed. Source function attribution and per-interval reconciliation remain unsupported.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Instrument the F7/F9 action lifecycle to correlate each interval with physical key/button-down and key/button-up events, execution start/terminal feedback, and any suppressed or omitted executable proposal. Use that evidence to correct the specific lifecycle or dispatch path shown to leave an interval without active input. Do not change gameplay behavior based only on the current interval report.

**Regression test**

Add a deterministic regression test replaying representative trace windows from all four games. Assert that each interval is classified as either covered by a confirmed active input state throughout, or as uncovered with an identifiable decision/dispatch suppression reason. Include terminal feedback and missing-preceding-execution cases; verify that no-release alone is not treated as proof of continuous hold.

**Measurable acceptance criteria**

On replay of all 21 recorded intervals, every interval has a trace-backed classification with correlated input-down/up and execution lifecycle evidence; zero intervals remain ambiguous. Any uncovered executable proposal is dispatched or has an explicit, validated suppression reason. Re-run the fixed standard benchmark before claiming gameplay improvement; report R-09 interval counts and do not infer causality from score changes.

**Remaining uncertainties**

The trace evidence summarized here does not establish physical input continuity between dispatch events, and no exact pre/post screenshot pair is provided for the intervals. The source function names cannot be reliably identified from the supplied evidence references. No semantic decision assessment is supported by the available screenshot and trace pairing.

### R-05 — Decision timeouts occur repeatedly in all four games

**Consolidated issue IDs**

R-05

**Related findings / functional areas / groups**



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

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

The run records 489 decision timeouts and zero execution errors. Supplied examples include event 6402032893e54b26933e8477a211680b at 0.4 seconds in Asteroid Capitalist and event aa647c35ffdc468abb06ed17063fe7fb at 8.8 seconds. The aggregate counts are 112, 150, 154, and 73 per game. The supplied evidence does not establish the timeout cause or whether each timeout affected a gameplay action.

**Source functions**

Source function `GGAAdapter.__call__` in `agents/gga_adapter.py:1784-1809` submits `_decide`, waits for `decision_timeout_s`, records `runtime.decision_timeout`, and returns a Lumine fallback when available. `_pending_lumine_fallback` at `agents/gga_adapter.py:1409-1437` builds a 200 ms state-hold action. Trace evidence is in the two lines and observation-linked records listed above.

**Root cause**

For the two supplied examples, the adapter’s overall decision future exceeded its 200 ms deadline while Lumine HTTP inference was still running; the decision later completed successfully. This identifies the timed-out stage as end-to-end decision execution, with Lumine HTTP inference accounting for most observed latency. The first example shows a fallback action was produced, but the indexed trace evidence does not establish that the fallback or late proposal reached physical input dispatch. The cause and action consequences of the remaining aggregate timeouts are unresolved.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7"], "justification": "The supplied examples establish a 200 ms end-to-end decision deadline exceeded during Lumine HTTP inference, but do not establish whether those fallback outputs or late decisions caused missed or delayed physical actions. The 489 aggregate timeouts also exceed the two indexed timeout trace events. Further per-event reconciliation is needed before a defect or milestone can be assigned.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Instrument and reconcile each timeout from observation through terminal decision and physical dispatch: record decision stage, fallback proposal/execution IDs, dispatch result, and whether a late result was accepted or discarded. Then evaluate an appropriate decision budget or faster inference path against those measured stages; do not change the timeout threshold based only on these two examples.

**Regression test**

Add a deterministic adapter regression test with a decision future that completes after the configured deadline. Assert the timeout event references the originating observation, the fallback is returned when available, the eventual decision is recorded as late, and dispatch success or failure is separately observable. Add a companion case where fallback is unavailable and verify the decision is reported as skipped without a fabricated dispatch.

**Measurable acceptance criteria**

In a retained four-game benchmark artifact, every timeout must reconcile to exactly one originating observation and a terminal status. Report per-game counts for fallback returned, physical dispatch succeeded/failed, late result accepted/discarded, and no action. No timeout may be counted as a physical action failure unless dispatch evidence records that failure; the aggregate timeout count must match reconciled trace records.

**Remaining uncertainties**

Previously established: No exact pre/post screenshot pair is associated with the two timeout observations, so semantic decision quality is unassessed. The supplied screenshot paths are `episodes/lumine2_four_games_300_seed67_promptfix_01_r01_02_blarglike_blarglike/screenshots/frame-000000160.jpg` and `episodes/lumine2_four_games_300_seed67_promptfix_01_r01_03_cavebots_cavebots/screenshots/frame-000000212.jpg`; neither is linked by the supplied index to these timeout events. Physical input dispatch and gameplay consequences remain unproven, as do timeout-stage details for the other 487 aggregate records.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 496 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 313 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 442 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 134 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=496.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=313.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=442.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=134.
