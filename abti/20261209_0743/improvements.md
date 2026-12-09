# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

CAPABILITY_GAP (1), DEFECT (1), INVESTIGATION (2)

**Counts by severity**

high (2), low (1), medium (1)

**Counts by target version**

Unresolved (4)

## Current-version corrections

### V887-01 — Objective progress rewards are not attributed to actions

**Consolidated issue IDs**

V887-01

**Related findings / functional areas / groups**

blarglike:objective_reward_unattributed

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F1, F8, F9

**Functional groups**

G1, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The run emitted 3 objective rewards and 3 measurement changes, but 0 attributed rewards and 0 learning updates. One reward stopped with reason reward_has_no_action_execution_or_trial_link. E-06 found no applicable strategic guidance followed by attributed progress in its 20-second horizon; this is temporal association evidence and does not establish causation. Exact supplied reward evidence references include ffcd0e727ac5492998f289550ab7e46b, 70d5af16144640dda2ab2ccf2ce30061, 5731b869578d4196a822ecd508117fd9 and 8728f9f5f0044294af471bc83258a43b.

**Source functions**

`harnesses/rewards.py`, `ObjectiveRewardTracker.process_measurements` (the eligibility filter and uncertain-transition branch around lines 1280–1410); `harnesses/hybrid.py` emits objective reward events and forwards attributed dispatch IDs to learning around lines 4262–4344. Relevant trace: `episodes/20261209_0743_r01_01_blarglike_blarglike/trace.jsonl`, sequences 5062–5088 and 5594–5612. Screenshot inspected: `episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000160.jpg`.

**Root cause**

The supported linkage failure is at the attribution eligibility gate: uncertain capture timing empties the candidate action set before attribution. The trace contains same-observation dispatch/trial records, but capture ordering is not sufficiently certain to tie them to the observed transition. The supplied evidence does not establish why those measurement capture timestamps are marked uncertain, so the upstream timestamp-provenance producer remains unresolved.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "The runtime enforces a conservative attribution rule, but the measurement path records uncertain capture timing without enough provenance to establish ordering and localize why attribution is withheld. This is a corrective defect within the current V10 capability scope; no roadmap scope change is implied. Progression impact is not demonstrated by this one issue investigation.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "V10.2.50"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Instrument the measurement capture path to preserve a trustworthy capture ordering/timestamp provenance alongside each observation. Permit attribution only when the changed observation is demonstrably after the dispatch and the candidate, trial, and physical dispatch references resolve consistently; otherwise continue emitting an explicitly unattributed reward. Add bounded trace evidence for the timestamp uncertainty reason so upstream uncertainty can be localized.

**Regression test**

Add focused unit tests for `ObjectiveRewardTracker.process_measurements`: (1) uncertain capture ordering leaves attribution IDs empty and learning ineligible; (2) a trustworthy post-dispatch measurement attributes the unique candidate, trial, execution, and dispatch; (3) ambiguous multiple candidates remain unattributed. Add a trace-level regression fixture matching the V10.2.50 pattern: dispatch and trial share the changed observation ID while its capture timing is uncertain, and assert no causal attribution is emitted.

**Measurable acceptance criteria**

For the V10.2.50 fixture, all 3 objective rewards remain unattributed while capture timing is uncertain; no learning update occurs from them. For a controlled fixture with a uniquely ordered post-dispatch measurement, 100% of eligible events must carry resolvable candidate, trial, execution, and physical-dispatch IDs, with no cross-observation or duplicate attribution. Emit the uncertainty reason for every withheld attribution. Benchmark gameplay is not required to verify this linkage correction, and score impact remains unvalidated.

**Remaining uncertainties**

The evidence establishes the immediate gate and the three unattributed changes, but not the upstream cause of capture timestamp uncertainty. No exact pre/post screenshot pair is supplied for observations 956 or 1028; the inspected frame 160 cannot establish their visual transitions. No causal gameplay outcome is claimed. This proposal does not change the persistent issue register.

### V10-MACRO-COMPILATION — Generated macros fail typed compilation

**Consolidated issue IDs**

V10-MACRO-COMPILATION

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

CAPABILITY_GAP

**Severity**

medium

**Functional areas**

F6, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

Two macros were generated and both passed validation, but neither compiled: macro_compilation_attempts=2, macro_compilation_successes=0, macro_typed_compilation_successes=2, macros_accepted=0. Recorded rejection reasons include response_parse_error:controller_development response must be an object (2 occurrences), alongside scene invalidation and applicability failures. These counts do not establish which rejection reason applies to each macro.

**Source functions**

`agents/codecs.py:215` (`structured_response_arguments`); `agents/client.py:392` (structured response extraction and schema validation); `harnesses/hybrid.py:896` (`adapt_v81_minimal_response`); `harnesses/hybrid.py:1363-1372` (controller-development schema and required fields). The trace events and response payloads are in the referenced episode trace at sequences 4142, 4146, 5776, and 5778.

**Root cause**

Both responses failed the declared controller-development response schema before macro adaptation or compilation. `structured_response_arguments` extracts the named function arguments, and the client validates them against a schema that requires `controller`; the model omitted that field. Schema validation therefore leaves `structured_response` null, after which `adapt_v81_minimal_response` emits the generic “response must be an object” error. The trace confirms these two rejections, but provides no macro IDs linking them to the aggregate compilation counters; those counters alone cannot establish that these were the two counted compilation attempts.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "CAPABILITY_GAP", "functions": ["F6", "F7"], "justification": "The parser enforces its declared schema; both model payloads omit a required field. Evidence supports a response-contract compliance gap, while it does not show a parser defect or a link between these rejections and the aggregate compilation-attempt counters. V10 is the authoritative spatial understanding and world-modelling milestone.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Make controller-development responses reliable against the existing contract: include `"controller": null` in generated macro-mode arguments and in the focused prompt/example, and preserve a specific schema-validation error in the rejection record so omitted required fields are distinguishable from a non-object response. Do not treat these rejected payloads as compiled macros.

**Regression test**

Add a focused test using the two observed argument shapes: assert that omission of `controller` fails schema validation with a missing-required-field diagnostic and is not counted as typed compilation; assert that the same payload with `"controller": null` adapts as macro mode and proceeds to typed macro compilation. Also cover controller mode with a non-null controller.

**Measurable acceptance criteria**

For controller-development macro responses, the model supplies all required schema fields, including `controller: null`; valid arguments produce a non-null structured response and reach typed compilation. Invalid arguments retain a precise schema error. In a matched read-only artifact analysis, each rejection is correlated to its request/observation, and aggregate compilation counts are not attributed to these rejections without matching macro lifecycle IDs.

**Remaining uncertainties**

The two trace rejections are clearly identified, but neither rejection event contains a macro ID or a compilation lifecycle reference. The supplied aggregate claim that two macros were generated and typed-validated cannot be reconciled to these requests from the available trace evidence. No semantic decision or causal gameplay effect is assessed.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10-REUSABLE-BEHAVIOR-EFFECT — Reusable behavior effects remain unverified

**Consolidated issue IDs**

V10-REUSABLE-BEHAVIOR-EFFECT

**Related findings / functional areas / groups**

blarglike:reusable_behavior_effect_unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F3, F6, F8, F9

**Functional groups**

G2, G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The reusable behavior pipeline recorded 23 candidates, 4 CPU selections and 3 behavior dispatches, with 0 progress or completion outcomes. At observation gga-1:blarglike:744, follow_target was available and CPU-selected (event 2d9eb2e21d2f478daa2cec7968aec45a), then physically dispatched (event 03415a252a904623ab8a09378c9c9ed5). Screenshots show leftward movement toward the visible battery, but no supported objective progress is linked. At observation gga-1:blarglike:748, follow_path was CPU-selected (event 8c4648e6c33b40888b920f8efb57b453) and dispatched (event c612d1ba3b2b403ca81b2054e5d62875); its before/after images show leftward movement, but do not establish progress toward the stairs or a resource. At observation gga-1:blarglike:752, follow_target was CPU-selected (event 9e9290d93e6645c59caa08f6820b784d) and dispatched (event 0a4a7561b1ed4e4ea376a1c01ee283a6); the images show leftward movement, but do not establish that the selected target was reached. For these actions, selection, arbitration and dispatch are recorded separately; none establishes the expected behavior effect.

**Source functions**

Supplied trace evidence: cpu.action_selection events 2d9eb2e21d2f478daa2cec7968aec45a, 8c4648e6c33b40888b920f8efb57b453, 9e9290d93e6645c59caa08f6820b784d; dispatch references 03415a252a904623ab8a09378c9c9ed5, c612d1ba3b2b403ca81b2054e5d62875, 0a4a7561b1ed4e4ea376a1c01ee283a6; observations gga-1:blarglike:744, :748, :752 and corresponding supplied pre/post screenshots.

**Root cause**

The supplied evidence does not establish whether missing outcomes reflect ineffective behaviors, unsuitable targets, or incomplete outcome attribution.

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

### V10-DECISION-TIMEOUT — One decision timed out during the episode

**Consolidated issue IDs**

V10-DECISION-TIMEOUT

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

low

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The run reports one decision timeout and no execution errors. R-05 cites event d2d81b6a388a497eaca2632e2766816f at elapsed gameplay time 27.6 seconds. The supplied evidence does not include its decision phase details or an associated screenshot pair.

**Source functions**

Trace: episodes/20261209_0743_r01_01_blarglike_blarglike/trace.jsonl, lines 2435–2436, 2456, 2464 and 2470. Adapter functions: GGAAgentAdapter.step and _emit_decision_timing in agents/gga_adapter.py. Screenshot: episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000552.jpg.

**Root cause**

The adapter’s whole harness decision call exceeded its deadline. The recorded inner CPU assessment and selection took about 0.011 s, while the measured decision phases total about 0.019 s (hybrid_total was 0.092 s); approximately 0.377 s is unattributed. The evidence identifies the timed-out phase as the complete harness decision, but does not localize the excess wait to a specific internal operation.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "A single deadline breach and suppressed selection are confirmed, but the latency source and gameplay usefulness are not. The evidence supports further investigation, not a registered defect correction or a version assignment.", "roadmap_milestone": "V10", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Instrument and isolate the time spent inside the harness decision call, including waits around asynchronous or shared work, so the unattributed interval can be assigned to a concrete operation. Preserve the existing bounded-deadline fallback; avoid dispatching a late proposal for a stale observation. Consider a corrective change only after the delayed operation is identified.

**Regression test**

Proposed regression test in tests/test_gga_adapter.py: inject a decision coroutine whose CPU selection completes quickly but whose remaining work is delayed beyond the configured deadline. Assert that step returns the safe timeout action within the deadline, emits one timeout and a completed_late timing record with phase accounting that locates the delay, does not dispatch the late action, and safely processes the next observation.

**Measurable acceptance criteria**

In the deterministic delayed-decision test, timeout is emitted at the configured 0.15 s budget (allowing 20 ms scheduling tolerance), the selected late action has zero dispatches, and recorded phase plus explicitly attributed wait time accounts for at least 95% of total decision latency. In a matched benchmark, decision_timeouts should be zero for the affected workload; gameplay usefulness must be evaluated separately with repeated matched runs and action-linked evidence.

**Remaining uncertainties**

Previously established: The roughly 0.377 s unattributed interval is not explained by the recorded decision phases. Although the timeout prevented the selected ArrowRight from being dispatched for observation 552, screenshot and trace evidence do not establish that repeating it would have produced useful progress. No decision-quality classification is warranted.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 23 | 4 | 4 | 16 | 0 | 3 / 49 | 22 | 2 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=12; assessment_returned_unclear=9; confirmed_execution_not_linked_to_decision=4; not_sampled_within_assessment_budget=25.
- Candidate-pool count mismatch at episode `20261209_0743_r01_01_blarglike_blarglike`, observation `gga-1:blarglike:1004`: reported `0`, score evidence lists 1 behavior candidates; refs: c789d52f36e84c6db448af5e46d34d1f, action:semantic:behavior:follow_path:region:primary:general.
- Candidate-pool count mismatch at episode `20261209_0743_r01_01_blarglike_blarglike`, observation `gga-1:blarglike:1004`: reported `0`, score evidence lists 1 behavior candidates; refs: 450ae57371244e80b0793627eb89caa0, action:semantic:behavior:follow_path:region:primary:general.
