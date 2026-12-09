# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (2)

**Counts by severity**

high (1), low (1), medium (1)

**Counts by target version**

Unresolved (3)

## Current-version corrections

### V102-47-01 — CPU-selected reusable behaviors repeatedly fail to show useful progress

**Consolidated issue IDs**

V102-47-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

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

Benchmark finding blarglike:reusable_behavior_not_arbitrated reports 16 CPU-selected reusable behaviors, 15 final-arbitrated, and 68 dispatched candidates overall, but zero behavior progress/completion outcomes. In the supplied windows, CPU-selected follow_path at observation gga-1:blarglike:648 is arbitrated and dispatched (event 2ddd6d7e1ad04cab9d1e6bc082d81292; execution 5226c2f7e52b4f838f9fc60524b08c7c). The paired frames show no clear movement toward an objective. At observation gga-1:blarglike:656, follow_target is CPU-selected and dispatched (event e48d30d1f4664d52bddc2cd38485bdd8; execution 4d8f15aad50c426babb479fb6a1c54e3); frames show no player movement. At observation gga-1:blarglike:688, follow_target is selected and dispatched (event d6e42281c59e458eaf4d37c1a806c1bf; execution 30ecaeab723247de9e82def69562faa1); paired frames show the robot unchanged. At observation gga-1:blarglike:696, follow_target is selected and dispatched (event 6cc20c64790e4956bed72ab1fcccb0e0; execution dbe81c3b59ce47248673a23bb5b7a8c2); frames again show no movement. At observation gga-1:blarglike:716, the selected intercept_target is physically dispatched from observation 712 (event 49901f4a142e4d39a5c85c7603054571; execution 89ad94404ab648af83ab0d3a3e22a7d6); the paired frames show movement from near the lower flower toward the right, but not clear target approach. At observations gga-1:blarglike:776 and :804, follow_path is selected and dispatched (events 7b64f60cf45c474db14e1c8567c68287 and 15275bc3f6a5430985f6038680e94ff6; executions b809226737df49198dd7624256ffde2d and 10b46cb135514d1d9d47e65e556c9178); frames show no robot movement, while battery falls to zero by the latter post-action frame. At observation gga-1:blarglike:976, follow_target is selected and dispatched (event 4afd315683cd474ab7b9cc5bf2da17c1; execution 277a7437aca14dc2bcf68948f38e9887); paired frames show no movement. Visual evidence is associated with observed decisions and does not establish why the avatar failed to move or that the selected behavior caused the broader score outcome.

**Source functions**

`harnesses/cpu/behaviors.py::reusable_behavior_step` (target-following and path action generation); `harnesses/cpu/adaptive_explorer.py::update_visual_candidates` (behavior candidate generation); `harnesses/hybrid.py::_trace_behavior_dispatches` (physical dispatch lifecycle tracing); `harnesses/hybrid.py::_evaluate_active_reusable_behavior` (progress/completion evaluation limited to active reusable behavior state); `tools/abti/analysis.py` behavior pipeline aggregation (counts lifecycle `progress`/`completed` outcomes).

**Root cause**

The evidence supports a progress-attribution gap as the confirmed explanation for the zero recorded behavior outcomes. CPU opportunity behaviors are generated and dispatched as observation-scoped actions, while `HybridHarness._evaluate_active_reusable_behavior` evaluates the separate active reusable-behavior state and emits terminal lifecycle outcomes only for that state. `_trace_behavior_dispatches` records physical inputs but does not evaluate or emit progress for each dispatched CPU behavior trial. Thus the deterministic behavior-outcome count cannot establish that these one-step trials made no progress. The evidence does not establish generally inappropriate target/path direction, and the recorded dispatches do not support input-delivery failure as the common cause.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F3", "F5", "F6"], "justification": "The confirmed issue is missing outcome attribution for dispatched, observation-scoped CPU behaviors, which prevents the implemented spatial behavior pipeline from being assessed reliably. The evidence does not establish a general targeting or input-delivery defect, so those remain unresolved.", "roadmap_milestone": "V10 — Spatial understanding and world modelling", "severity": "medium", "target_version": "V10.2.47"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

For each dispatched CPU behavior trial, compare fresh pre-action and post-action spatial state and relevant objective indicator measurements, using the trial, candidate, source observation, execution, and episode IDs for correlation. Emit `progress`, `completed`, `failed`, or an explicitly inconclusive outcome for that trial. Keep physical dispatch separate from evidence that movement or objective progress occurred; do not infer progress from input dispatch alone.

**Regression test**

Add synthetic trace regression cases for a dispatched behavior with (1) confirmed player movement toward its target, (2) unchanged player position, (3) objective-indicator increase without a position change, and (4) missing or stale post-action evidence. Verify each produces the appropriate attributed outcome, that dispatch alone never counts as progress, and that missing evidence is inconclusive. Exercise the ABTI aggregation against a retained artifact without rerunning gameplay.

**Measurable acceptance criteria**

In repeated matched Blarglike traces, report per-trial dispatch and outcome coverage. At least 95% of dispatched behavior trials with fresh usable before/after evidence must receive an attributed outcome; trials lacking usable evidence must remain explicitly inconclusive. Require zero false progress labels in synthetic cases where position and objective indicators are unchanged. Report objective-indicator changes and player-to-target distance changes per trial; do not claim gameplay improvement until a comparable benchmark demonstrates it.

**Remaining uncertainties**

The supplied windows do not establish whether target/path direction was inappropriate across repeated trials. Some execution feedback reports successful completion, but that is not proof of movement. Complete paired screenshots and trial-linked pre/post spatial and objective evidence are needed to judge behavior quality and its gameplay effect.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V102-47-02 — Strategic guidance has no attributed objective progress in this episode

**Consolidated issue IDs**

V102-47-02

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F1, F5, F8, F9

**Functional groups**

G1, G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

E-06 reports 121 applicable guidance events and zero guidance-followed-by-attributed-progress associations within its 20-second horizon. It reports 32 temporal associations with no objective progress events. The episode scored raw 2 and normalized 0.0011098779134295228. Those aggregate results do not establish whether guidance was inappropriate, execution ineffective, or reward attribution incomplete. E-06 cites events 677a91d1601b40338d47f87004ea648b and 51a69b451c2b449caa8d9e5e22f72a82 among its samples; the supplied evidence does not include paired strategic-decision screenshots or exact objective-progress observation IDs.

**Source functions**

`harnesses/hybrid.py`: guidance influence is recorded around the `strategy.guidance_influence` emission (near line 5871); the record includes whether scores, selection, or duration changed. `harnesses/rewards.py`: `RewardEvent` construction carries attributed execution IDs, dispatch IDs, and attribution confidence (around lines 1347–1385).

**Root cause**

Unresolved as to the issue’s broader lack of attributed progress. The sampled applicable guidance was a no-op continuation, so counting it as followed guidance conflates applicability with influence. A separate CPU action was demonstrably ineffective against a wall. Missing attributed reward events do not distinguish absent objective progress from incomplete measurement or attribution.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8"], "justification": "Evidence resolves the sampled guidance as non-influential and demonstrates a separate ineffective CPU action, but does not resolve whether episode-wide objective progress was absent or missed by extraction/attribution. A roadmap association and corrective defect target are therefore unsupported.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Keep the issue as an investigation. Refine the effectiveness check so applicable guidance is considered followed only when it changes candidate scoring, selected action, or trial duration; report no-op `continue` guidance separately. To resolve attribution uncertainty, correlate registered indicator changes and skipped measurements with exact dispatches and emit evidence distinguishing no visible progress from progress that could not be attributed.

**Regression test**

Add a synthetic trace regression where applicable `continue` guidance leaves candidate/action/duration unchanged and must not count as followed guidance; verify changed-action guidance still qualifies. Include paired dispatch and indicator-change fixtures for attributed, unmatched, and skipped measurements. Re-run the checks on a retained artifact without gameplay.

**Measurable acceptance criteria**

Synthetic tests show no-op guidance is excluded from the followed-guidance denominator and changed guidance is included. For retained traces, each measured progress event is either linked to an unambiguous dispatched execution or explicitly classified as unmatched/skipped; no claim of strategic effectiveness is made from temporal proximity alone.

**Remaining uncertainties**

Only the cited guidance samples and one paired CPU action were visually reviewed. The objective model initialized without progress indicators; later measurements and lifecycle-state skips exist, but the supplied evidence does not establish complete indicator coverage across the episode. No causal effect of strategic guidance on reward or score is demonstrated.

### V102-47-03 — A strategic model request failed during the run

**Consolidated issue IDs**

V102-47-03

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

low

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

R-06 records one failed request among five submitted, four completed requests, no parse failures, and event 0b43ea01b3f54891ae24d9fbecd18641 at elapsed gameplay time 80.47 seconds. This is after the configured 60-second episode duration, so the supplied summary does not establish an in-episode gameplay impact.

**Source functions**

`harnesses/hybrid.py`: `propose()` records submission and awaits the strategic inference; `finish_episode()` cancels unfinished reasoning; `_mark_inference_cancelled()` emits the terminal cancellation event and capability outcome. The trace's event IDs and observations are cited above.

**Root cause**

This was lifecycle cancellation of a pending request, not a model inference failure. `finish_episode()` cancels unfinished reasoning; `_mark_inference_cancelled()` records the cancellation and its expected-episode-end reason. The request was relevant when routed during the episode, with 7.4 seconds remaining, but evidence does not show it would have completed in time or affected an arbitrated decision. The cancellation itself occurred after the configured 60-second episode duration.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7"], "justification": "The requested lifecycle question is resolved as expected post-episode cancellation. The evidence does not establish a runtime defect or support assigning an authoritative roadmap milestone. This is a proposed classification only; it does not alter the persistent register.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

No runtime correction is supported by this evidence. Correct the issue interpretation and ensure ABTI distinguishes expected post-episode cancellations from inference failures. Keep the request as an expected cancellation, while noting that entity discovery was requested during the episode and its potential timely usefulness is unproven.

**Regression test**

Proposed regression: create a pending strategic `entity_discovery` request, finish the episode after its duration, and assert exactly one terminal outcome with state `cancelled` and the expected episode-end reason; assert it is not counted as a backend or parsing failure. Also cover a genuine in-episode backend failure to ensure it remains classified as a failure.

**Measurable acceptance criteria**

For a pending request cancelled by episode cleanup, emit exactly one terminal cancellation with an explicit episode-end reason; report it separately from inference failures and parse failures. For this artifact, the request must be counted as a post-episode expected cancellation, with zero associated parse failures and no claim that it affected gameplay. Validate these conditions in a regression test and a retained-artifact analysis.

**Remaining uncertainties**

Previously established: Although routed with 7.4 seconds remaining for a capability intended to address missing actionable entities, no evidence establishes that the request could have completed or influenced an in-episode decision. No screenshot review was needed to resolve the request lifecycle.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 79 | 16 | 15 | 68 | 0 | 8 / 89 | 24 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=16; not_sampled_within_assessment_budget=65.
