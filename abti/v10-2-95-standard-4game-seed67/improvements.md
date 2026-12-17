# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (2), INVESTIGATION (4)

**Counts by severity**

high (2), low (1), medium (3)

**Counts by target version**

Unresolved (5), V10.2.95-lumine2-cpu-quoted-restart-prompts (1)

## Current-version corrections

### V102-01 — Action totals do not reconcile with traced selections and completions

**Consolidated issue IDs**

V102-01

**Related findings / functional areas / groups**

asteroid_capitalist:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

DEFECT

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

R-12 fails. Effective actions exceed traced completed actions by 1,395 (Asteroid Capitalist), 1,416 (Blarglike), 15 (Cavebots), and 1,098 (Off Line). Asteroid also has 82 completed execution IDs without a matching selected decision; multiple games report completions without physical dispatch. These totals cannot all represent the same completed-action contract.

**Source functions**

`gca/gga_official_benchmark.py::_read_official_run` (completed ID aggregation and `accepted_atomic_actions` addition); `tools/abti/runtime_evidence.py::episode_runtime` (selected/completed/physical ID sets and mismatch derivation); `tools/abti/checks.py` R-12 accounting comparison. Trace: episode `v10-2-95-standard-4game-seed67_r01_01_asteroid_capitalist_asteroid_capitalist`, lines 14751–14753. Event IDs: `a0657b6fdb5c441aadad7885ad96754c`, `a0c857e49b2d4a74960a2c71453a1008`, `bff66ed4529e42fab42c6942a9326d86`. Observation: `gga-1:asteroid_capitalist:1372`. Screenshot: `episodes/v10-2-95-standard-4game-seed67_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001372.jpg`.

**Root cause**

Confirmed metric producer defect: `_read_official_run` adds accepted atomic step count to completed execution-ID count, while the trace’s completion records may already represent those actions. This can double-count completed work and makes `effective_actions` incomparable with the trace completion count. R-12’s selected/completed/physical ID mismatches additionally reflect inconsistent event and identity scopes, but the specific provenance of the unmatched IDs is unresolved from the supplied sample; it does not establish that the runtime failed to dispatch physical input.

**Roadmap milestone**

Unresolved

**Recommended target version**

V10.2.95-lumine2-cpu-quoted-restart-prompts

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7", "F8"], "justification": "A concrete accounting defect is confirmed in the current effective_actions producer. The unmatched-ID subset is not fully explained, and no authoritative roadmap milestone association is supported by the provided issue evidence; the investigation proposes no persistent register change.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "V10.2.95-lumine2-cpu-quoted-restart-prompts"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Use one canonical high-level action unit for `effective_actions`: count each completed execution once by canonical execution ID, with explicit parent/child alias handling where a program and its atomic steps refer to the same work. Do not add accepted step count to completed execution count unless the step is proven to represent a distinct, non-overlapping completed action. Align R-12 reconciliation to the same canonical identity mapping and event contract, and report unmatched IDs by source event type and alias resolution.

**Regression test**

Add a synthetic `_read_official_run` regression fixture where a completed execution and its successful atomic step represent the same action; assert the effective count is one. Include multiple distinct completed actions, a failed step, a skip/sequence step, and an execution with no physical dispatch to ensure each contract is counted correctly. Add an `episode_runtime` regression covering decision, completion and dispatch events with matching execution IDs plus parent/child and physical-dispatch aliases; assert unmatched sets contain only genuinely unlinked records. No tests were run, per read-only scope.

**Measurable acceptance criteria**

On the synthetic regression fixture, `effective_actions` equals the number of distinct completed high-level actions and never double-counts a matching step. R-12 reports zero effective-versus-traced completion delta and zero false unmatched selection/dispatch IDs for fully linked actions; genuinely unlinked completions remain explicitly reported. On a future standard benchmark, publish the same canonical count in per-game results and trace accounting, with all four games covered and no unexplained reconciliation differences. Gameplay score impact remains unvalidated.

**Remaining uncertainties**

The compact index does not provide the individual step and completion records needed to allocate each game’s delta or determine which unmatched IDs are caused by ID aliasing, event scope, or missing producer events. The linked Asteroid sample confirms that a selected action can have matching physical dispatch and completion; it does not establish that every reported completed action was physically dispatched.

### V102-04 — Asteroid Capitalist decision timeouts and failed inference requests

**Consolidated issue IDs**

V102-04

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist

**Trace evidence**

R-05 records 31 decision timeouts across the benchmark, all 15 Asteroid Capitalist and 16 Blarglike. R-06 records seven failed requests in Asteroid Capitalist, one actual timeout, and no parse failures. The supplied evidence does not correlate all decision timeouts with those inference failures or show their effect on physical action availability.

**Source functions**

Trace: `episodes/v10-2-95-standard-4game-seed67_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl` and `episodes/v10-2-95-standard-4game-seed67_r01_02_blarglike_blarglike/trace.jsonl`. Asteroid timeout event IDs and observation IDs: 3022f5355d7b4b588f09e95c96b65117 / gga-1:asteroid_capitalist:3992; a9c94efbf93948c79c10ade3356c5c6b / :4056; 432e395274914b0fb636b4b079036916 / :5260; 259f7665d74a49669b66ad93b1acdab4 / :5356; 3a531f4638ea456692f80bbe1e87fd80 / :5372; f318388581f5468eb6f1d12320123c96 / :5468; 300ef16814b94b8cbe505dd563a1a422 / :5484; 0dc11c3c117948cd986d0506f9cab171 / :5580; b9f60f583d344e0f87eec40a02bd4802 / :5600; e3cd6ea6e6c649e18dd67bee382eaa8e / :5696; 07d26906f520485a81e650882b5b4a18 / :5716; 8569681ad83d427ca08ed5c836221f09 / :5824; a7472e69808447bca3af6f30dd1e88c8 / :5832; ca1a0e7791434fc79673cd6d6c8a67e8 / :5936; 1402e939bb744093ad407a365453c58f / :5952. Blarglike event IDs and observation IDs: 1931c4251e5b4f10ab8338a102a33d2c / gga-1:blarglike:628; c170ada4259e43d0b5b2dafa9087f826 / :708; 9b5d5ede657544a68c209bfac31d9859 / :1364; db4a6ddcb479456283cf6774355c72e8 / :1656; 2c78a2034717442cb71f5194ae558033 / :1724; 0b008982b6374412949ba090ff967a93 / :2340; e0b6a21d92594aa6ba2ad0c4a427e354 / :2424; 1d80c231bfd14bb890eaf0029e4f02a2 / :2968; 20a9804866cd4e29bdc667a6176db8fb / :3652; 59dbc291350e4a0383f561d0ee9d13fe / :3732; 8ee21081b7ef489b88c31c9baf0d2aca / :4340; 76df5fd92a0f46bf9bf6a32ed8d439c6 / :4676; e9245694d26243da8faf30deb476acb3 / :4760; 3d36676dad6a433dbf1107b9745bb942 / :5308; 7cc749d525a047ceb21fadec866ad5d0 / :5392; 838ab6a7214944f882b91cb4e343e31d / :5936. Source functions: `GGAAgentAdapter.step` (`agents/gga_adapter.py:1930`, timeout handling at `:2096–2128`), `_pending_cpu_fallback` (`:1599`), and `_decide` (`:1502`). The timeout emitter is the only `runtime.decision_timeout` site found. No screenshot was needed to assess this execution-path question; supplied screenshot paths do not establish timeout dispatch behavior.

**Root cause**

Confirmed behavior-level defect: when the outer decision future exceeds its deadline, the timeout branch can fall back to a CPU lifecycle wait that releases inputs. This leaves the active episode without a physical input dispatch for that observation. The trace establishes the timeout boundary and fallback behavior, but not the specific internal subphase responsible in every case.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F5", "F7"], "justification": "The timeout branch is within the shared official GGA adapter, and all 31 observed timeouts returned a release-input wait without a physical dispatch for that observation. V9 is the roadmap milestone covering that runtime integration. The proposal does not update the persistent register or establish gameplay impact.", "roadmap_milestone": "V9 — Official Kaggle GGA runtime integration (F1–F9 execution foundation)", "severity": "medium", "target_version": "V10.2.95-lumine2-cpu-quoted-restart-prompts"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

When a decision deadline expires while CPU lifecycle ownership is active, use an independently available, observation-current CPU proposal for the fallback instead of returning the release-input wait when an executable CPU action is available. Preserve the deadline and record an explicit starvation outcome when no executable action can be produced.

**Regression test**

Add a deterministic adapter regression fixture with CPU lifecycle active, a deliberately pending `_decide`, and a valid current-observation CPU proposal. Assert the adapter returns that proposal within the configured deadline and that the trace associates a physical dispatch with the timeout observation. Add a no-proposal case asserting a bounded, explicit starvation record and no false dispatch claim.

**Measurable acceptance criteria**

In deterministic timeout fixtures, every timeout with a valid CPU fallback proposal produces a successful same-observation `input.dispatched` event; none returns a `wait` action with `release_inputs: true`. The adapter remains within its configured 200 ms decision deadline, and cases without a valid proposal are explicitly recorded as starvation. A subsequent benchmark should report timeout and same-observation dispatch counts separately; this investigation makes no gameplay-score claim.

**Remaining uncertainties**

Previously established: The precise inner work that exceeded the outer decision deadline remains unresolved for observations without a same-observation inference event; no causal gameplay effect is established. The trace demonstrates missing physical dispatch at the timeout observation, not that score or episode outcome changed because of it. No semantic decision assessment is supported by exact paired screenshots.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V102-02 — Long gaps between physical dispatches have unresolved causes

**Consolidated issue IDs**

V102-02

**Related findings / functional areas / groups**

asteroid_capitalist:long_inter_dispatch_gap, blarglike:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist, blarglike

**Trace evidence**

Asteroid Capitalist has four inter-dispatch gaps over one second, a maximum gap of 128.6 seconds, and four gameplay interruptions. Blarglike has 26 such gaps, a maximum of 5.8 seconds, and 26 interruptions. Supplied findings recommend checking whether a confirmed held action spans the gaps, but provide no exact event linkage or retained decision windows that establish the cause.

**Source functions**

Trace source: agents.gga_adapter._trace_observation emits input.dispatched and action.execution_feedback (agents/gga_adapter.py:1159); agents.gga_adapter._trace_decision records the selected action, lifecycle owner/state and held-state confirmation (agents/gga_adapter.py:1563). CPU fallback constructs a wait with release_inputs=true while CPU lifecycle owns execution (agents/gga_adapter.py:1605). Lifecycle proposals select wait when no lifecycle action exists (agents/lumine2_cpu.py:1323).

**Root cause**

The evidence rejects confirmed held input as a general explanation for the inspected gaps: dispatched actions are short pulses, and relevant feedback/decision evidence reports empty or unconfirmed held state. Gaps include intervals with selected decisions but no corresponding physical dispatch, and Asteroid’s largest interval crosses into title lifecycle state. This points to an unresolved combination of wait/dispatch suppression and lifecycle or interruption handling; the traces retrieved here do not establish which specific path accounts for every gap or the long elapsed time. No causal gameplay effect is demonstrated.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7"], "justification": "The trace narrows the cause but does not identify one confirmed defect across all gaps. Keep the issue investigative; proposing a patch version or roadmap association is unsupported.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

No implementation correction is justified by this read-only evidence. For a corrective patch, correlate each physical dispatch with the selected execution and completion, record explicit held-input state transitions and lifecycle ownership changes throughout the gap, and retain exact endpoint screenshots. Use this evidence to distinguish intentional lifecycle waits from lost or suppressed executable actions before changing dispatch behavior.

**Regression test**

Add focused trace-fixture regressions for: a short press followed by wait decisions and no dispatch; an explicit held-input interval followed by release; lifecycle ownership transition into title/failure and back to active; and a delayed CPU fallback. Assert exact execution/observation correlation, held-state transitions, selected owner/action, and next dispatch timing. Include a fixture for the observed 128.59 s Asteroid sequence and one Blarglike reset-key interval.

**Measurable acceptance criteria**

For every gap over 1 s in a retained matched benchmark trace, report the last confirmed physical key/button state, selected decision and observation ID, lifecycle owner/state, and next dispatch event ID. At least 99% of gaps must have complete dispatch-to-execution linkage; all remaining gaps must be explicitly marked unlinked. Regression fixtures must prove that unconfirmed held state is never reported as confirmed. On rerun of the four-game 300 s benchmark, preserve exact endpoint screenshots and reduce unexplained gaps over 1 s to zero; any intentional wait must carry a traceable reason and lifecycle owner. Gameplay-score impact remains unvalidated until benchmarked.

**Remaining uncertainties**

Previously established: The supplied long-gap evidence references the two traces but does not include retained decision windows or exact screenshot pairs for all 31 spans. The event neighborhoods inspected establish selected actions, owners and dispatch states for examples, not a complete per-gap causal account. The supplied gap count for Blarglike conflicts with the trace-derived count. No semantic decision assessment is made because exact pre/post screenshot evidence for these gap endpoints is unavailable. No persistent issue register was changed.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V102-03 — Spatial player grounding is absent in Asteroid Capitalist and Cavebots

**Consolidated issue IDs**

V102-03

**Related findings / functional areas / groups**

asteroid_capitalist:player_identity_unresolved, cavebots:player_identity_unresolved

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F3

**Functional groups**

G2

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist, cavebots

**Trace evidence**

The spatial world model and robust spatial correlation are enabled. Functional diagnostics report no player track or position in Asteroid Capitalist (719 spatial snapshots) or Cavebots (1,432 snapshots). The same diagnostics show input-motion-correlated provisional identities in Blarglike and Off Line, so the evidence does not establish a general failure of the enabled capability. ABTI S-02 validates identity evidence counts but explicitly says accuracy requires annotated fixtures.

**Source functions**

`harnesses/cpu/spatial.py`, `SpatialWorldModel.update_frame` (input-motion candidate formation and identity winner/threshold); `agents/lumine2_cpu.py`, `_update_spatial_state` (input history handoff and trace emission), and the fresh-snapshot consumer around lines 691–723 (only accepts a player position when a sufficiently confident player track exists).

**Root cause**

The confirmed stopping point is player identity confirmation in the spatial model: the cited snapshots contain unknown provisional entities, no accepted semantic player claims, and no repeated input-correlated motion evidence, so no player position reaches the spatial consumer. The underlying cause—insufficiently visible player evidence versus a tracking or evidence-association failure—cannot be distinguished from these terminal screenshots and late trace samples.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F2", "F3"], "justification": "The evidence confirms missing player identity in the cited late snapshots and identifies the model's evidence gate, but does not show whether an identifiable player or correlated movement was available during active gameplay. Preserve investigation status pending annotated active-game evidence; V10 is the authoritative spatial/world-modelling milestone.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Capture annotated active-game observation sequences for both affected games and use them to determine whether player-like visual tracks are detected and persist across frames. If an avatar is visible, correct the generic tracking or dispatch-to-observation association so repeated directional inputs can be correlated with that same track; retain the existing confidence gates and require explicit negative examples to avoid labeling autonomous objects as the player.

**Regression test**

Add deterministic spatial-model regression fixtures with annotated active-play frames, distractor objects, and timestamped directional dispatches, plus terminal/no-player frames. Assert that a visible annotated player is tracked and confirmed only from fresh semantic evidence or repeated aligned input-motion evidence; assert that distractors and terminal screens do not produce player identity or position.

**Measurable acceptance criteria**

For each game, on an annotated active-play fixture, identify the player on at least 5 consecutive visible observations, keep identity precision at 100% over the annotated player and distractor tracks, and associate at least 3 of 3 directional input-response examples with the player track at correlation ≥0.75. On terminal/no-player fixtures, emit no player track or position. Confirm these outcomes with synthetic traces and retained screenshot-backed evidence; do not claim gameplay-score impact without a benchmark.

**Remaining uncertainties**

The supplied screenshot references are terminal-state frames, not active gameplay. Thus they cannot establish whether a player was visually identifiable or moved in response to inputs earlier in either episode. Runtime telemetry alone does not validate visual identity accuracy. No decision-quality or causal-outcome judgment is supported.

### V81-03 — Historical score regressions remain causally unexplained

**Consolidated issue IDs**

V81-03

**Related findings / functional areas / groups**



**Category**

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

The compatible V10.2.94 comparison shows aggregate score rising by 0.0177335, with Asteroid Capitalist and Cavebots unchanged, Blarglike lower by 0.0033296, and Off Line higher by 0.0742638. V10.2 is explicitly historical and incompatible; its per-game declines cannot be used to attribute a regression to this version. The current evidence does not establish a gameplay cause for the Blarglike difference.

**Source functions**

Supplied references V10.2.94 and V10.2, per-game scores, and the issue register entry V81-03. No repository-relative implementation reference or line number was supplied.

**Root cause**

No controlled evidence in the supplied material explains the Blarglike difference. The incompatible V10.2 comparison does not establish cause.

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

### V102-05 — Selected behavior quality cannot be judged from supplied windows

**Consolidated issue IDs**

V102-05

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F3, F4, F7

**Functional groups**

G2, G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

The four G3 diagnostics report 638, 169, 1,434, and 550 behavior transitions, respectively, but reusable-behavior candidate and CPU-selected counts are zero; behavior samples contain null values. The supplied component_decision_windows and attached_visual_evidence are empty. There are no exact pre_action/post_action screenshots or event-observation pairs to assess candidate availability, selection, arbitration, dispatch, or progress. Selection totals and evaluator scores do not establish behavior effectiveness.

**Source functions**

Supplied component_decision_windows, attached_visual_evidence, and each game's functional_diagnostics G3 reusable_behavior_pipeline and visual_assessment_coverage.

**Root cause**

The evidence package contains no sampled behavior windows or retained screenshot pairs. The cause and quality of the reported behavior transitions cannot be determined.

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 638 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 169 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 1434 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 550 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=638.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=169.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1434.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=550.
