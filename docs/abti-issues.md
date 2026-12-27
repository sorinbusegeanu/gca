# ABTI issue register

This register contains unresolved actionable defects and capability gaps.
Completed or superseded findings remain available in their original ABTI reports.
A code fix with only offline evidence stays open until its listed runtime evidence
is established. ABTI findings do not independently authorize development work.

| Issue | Category | Current evidence | Next action |
|---|---|---|---|
| V81-05 · Lifecycle confirmation and exhausted recovery | Capability gap | Lifecycle scheduling and timestamp handling have offline fixes; active-play confirmation and bounded recovery are not established in a complete run. | Validate active confirmation, bounded recovery and CPU fallback in a complete benchmark. |
| V81-06 · Rejection cue attribution | Defect | Attribution logic has offline coverage; no fresh runtime cue has confirmed target-specific penalty and changed CPU selection. | Capture a fresh cue-to-dispatch-to-penalty-to-selection chain in a run. |
| V883-01 · Objective and indicator discovery validation | Defect | Response provenance and partial-objective validation were corrected; end-to-end benchmark verification is pending. | Verify accepted objective and indicator discovery through measurement and reward learning. |
| V883-02 · Stale lifecycle OCR across episodes | Defect | Episode provenance checks have offline tests; cross-episode live rejection is unverified. | Verify stale OCR is rejected and current episode lifecycle evidence is accepted. |
| V886-01 · Objective regression masked by visual novelty or control | Defect | Selector changes are unit-tested; live objective reward influence was not observed. | Verify objective reward availability and its effect on candidate ranking. |
| V886-02 · Candidate scoring bypasses rejection eligibility | Defect | Eligibility changes are unit-tested; live rejection attribution and selection effect are unverified. | Verify rejected targets are excluded after an attributable cue. |
| V886-03 · Visual difference treated as action-effect evidence | Capability gap | Entity-effect learning requires causal evidence; retained run had no confirmed action/entity relationship. | Collect reliable action-correlated entity evidence and verify unsupported changes stay unlearned. |
| V887-01 · Objective indicators do not reach healthy measurement and reward learning | Capability gap | Indicator registrations occurred, but the cited run had no valid measurements, attributed rewards or CPU updates. | Verify the complete discovery-to-measurement-to-reward-to-learning path. |
| V887-02 · Focused requests dominate routine coaching | Defect | Request counts show routine coaching remained low despite fairness slots. | Measure current request mix and correct persistent starvation if it remains. |
| V887-03 · Diagnostic responses affect persistent gameplay guidance | Defect | State isolation tests pass; objective-progress effectiveness is unverified. | Verify diagnostic responses cannot replace or expire persistent guidance. |
| V887-04 · Strategic objective and guidance initialize slowly | Performance | The retained run exceeded initialization targets in one of four episodes. | Measure current initialization latency and correct any remaining target violations. |
| V889-01 · Stagnation cancels CPU execution | Defect | Arbitration correction is regression-tested; live completion and effective-control time are unverified. | Verify actions complete without stagnation-driven premature cancellation. |
| V889-02 · Lifecycle remains uncertain during interactive play | Capability gap | Generic post-input visual confirmation is unit-tested; live lifecycle duration remains unverified. | Verify active-state confirmation and CPU fallback under uncertainty. |
| V889-03 · Objective indicators receive no measurements or rewards | Defect | Fresh indicator-specific anchors are required; end-to-end reward attribution remains unverified. | Verify valid measurements, attributed rewards and downstream learning. |
| V889-04 · ABTI action opportunity and cancellation accounting | Defect | Trace accounting corrections are unit-tested; historical result-side Cavebots errors cannot be reconciled. | Verify opportunity, dispatch and cancellation counts reconcile in a new trace. |
| V889-05 · Tactical recommendations lack outcome evidence | Capability gap | Bounded outcome exploration is unit-tested; no attributed live outcomes establish benefit. | Verify recommendation dispatch and attributed outcomes in an operational tactical run. |

Issue IDs and detailed historical evidence remain in the corresponding ABTI
reports under `abti/`. Remove an entry when its acceptance evidence is established
or when later evidence supersedes it.
