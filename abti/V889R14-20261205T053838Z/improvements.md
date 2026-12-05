# Improvements

**Counts by category**

CAPABILITY_GAP (3), DEFECT (6), INVESTIGATION (5)

**Counts by severity**

critical (2), high (10), medium (2)

**Counts by target version**

Unresolved (2), V8.3 (1), V8.8.9 (11)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation remains uncertain and recovery can exhaust

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games; especially Off Line

**Evidence**

V889R14 reports lifecycle state uncertain for 100% of Asteroid Capitalist and Cavebots, 99.73% of Blarglike, and recovery_exhausted for 98.6% of Off Line. E-01 flags high uncertainty in the first three; E-02 flags Off Line recovery exhaustion. The register records this issue as open despite prior implementation work.

**Source**

Read-only inspection of V889R14 lifecycle evidence and decisions in `episodes/V889R14-20261205T053838Z_r01_off_line/trace.jsonl`, the supplied per-game evidence, `harnesses/lifecycle.py` (`_capture_metadata`, `_confirm_pending_dispatch`, `observe`), `harnesses/hybrid.py` (visual recognition and lifecycle evidence handoff), and the V8.8.9 roadmap entry. No gameplay or file modifications performed.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In V889R14, lifecycle decisions repeatedly record `capture=None` and no matched lifecycle signatures. The trace explicitly records Off Line transitioning from `title` to `recovery_exhausted` at 4.40s after three start attempts; the exhaustion handler then stops lifecycle actions and returns control to CPU decisions. Off Line’s gameplay later continues to change the evaluator score, but that evaluator-only evidence cannot confirm gameplay to the agent. Asteroid Capitalist and Cavebots likewise had zero recognized signatures and no confirmed active time. The lifecycle confirmation path requires fresh, timestamped visual or OCR evidence, or two changing agent-visible frames after dispatched input. The trace does not establish why capture timestamps are absent or why usable active signatures were not recognized.

**Cause assessment**

Confirmed: lifecycle state remains unresolved because the implemented confirmation logic receives no usable positive lifecycle evidence in these episodes. Off Line exhausts because three start attempts are treated as unconfirmed and hit the retry limit; recovery is then disabled. The underlying cause of the missing capture provenance and absent signatures remains unconfirmed. The score progression is not a valid lifecycle input under the agent/evaluator separation.

**Confidence**

High for the immediate lifecycle behavior and Off Line exhaustion mechanism; low for the underlying source of missing timestamps/signatures.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative V8.8.9 milestone covers fresh post-input lifecycle confirmation and evidence-based gameplay restoration. The benchmark still shows zero confirmed active time and immediate Off Line recovery exhaustion, so the documented progression acceptance remains unmet. This investigation narrows the proximate failure but cannot confirm the missing-provenance/signature source.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The supplied evidence does not reveal why frame timestamps are unavailable to lifecycle evaluation or whether valid active signature templates exist for these gameplay frames. Therefore the concrete code-level source correction and benchmark confirmation remain open. This proposal does not update the persistent issue register.

**Proposed change**

First identify and correct the observation-to-lifecycle provenance handoff so each decision can access the authoritative frame capture timestamp and ID, or explicitly record why that metadata is unavailable. Then ensure active signatures are learned and matched against the current agent-visible frame with valid provenance. Preserve the retry cap, but distinguish an unconfirmed dispatch from a failed dispatch and allow bounded, evidence-driven recovery retries when applicable instructions remain visible. Do not use evaluator score changes as gameplay confirmation.

**Regression test**

Run focused offline regressions using saved trace inputs: (1) a timestamped active signature or two changing post-dispatch frames confirms `active`; (2) missing/uncertain timestamps cannot falsely confirm; (3) a dispatched Off Line start action with visible applicable recovery instructions does not exhaust solely because confirmation metadata is missing; (4) unresolved lifecycle still permits CPU actions. Then, only in an authorized benchmark, verify per-game lifecycle and recovery metrics against acceptance.

**Acceptance criteria**

Offline regressions pass for timestamped active evidence, uncertain provenance, bounded recovery, and CPU fallback. In a subsequent valid four-game benchmark, each episode with positive agent-visible active evidence records nonzero confirmed active time; applicable Off Line recovery instructions produce a successful transition before the retry limit, or trace evidence explains each failed attempt; uncertainty does not suppress ordinary CPU decisions. Record zero unexplained `capture=None` lifecycle evaluations when the observation provides authoritative capture metadata.

### V889-01 — CPU action proposals experience prolonged starvation gaps

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

Asteroid Capitalist, Blarglike, Off Line

**Evidence**

R-09 FAIL reports three action-starvation intervals with valid proposals: 10.599s in Asteroid Capitalist, 17.601s in Blarglike, and 11.001s in Off Line. All are marked lifecycle_owned=false. This is current evidence for the same broad progression issue as repeated trial cancellation/action starvation in the register, but the present trace does not show stagnation-driven cancellation as the cause.

**Source**

Current artifact `data/experiments/V8.8.9-E14/V889R14-20261205T053838Z`, per-game `episodes/*/trace.jsonl` intervals identified by R-09, and retained frames `frame_00000003.jpg`, `frame_00000004.jpg`, and `frame_00000005.jpg`. Relevant implementation: `harnesses/hybrid.py` controller interruption/cleanup and `harnesses/cpu/adaptive_explorer.py` interruption. Historical comparison and V8.8.9 scope: `docs/roadmap.md`, V8.8.9 implementation evidence.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In all three R-09 intervals, the trace records valid CPU decisions at roughly 0.2-second intervals, but 51/53 Asteroid Capitalist, 87/88 Blarglike, and 54/54 Off Line action executions end cancelled. Where cancellation reasons are recorded, they are overwhelmingly `controller_handoff`. Trial records in these intervals repeatedly end as `objective_guidance_changed` or `strategic_guidance_changed`, not `stagnation`. The retained screenshots show Asteroid Capitalist loading, Blarglike at its title screen, and Off Line at its start prompt; they support a persistent scene but do not establish cancellation cause.

**Cause assessment**

The immediate dispatch blocker is repeated controller handoff: the action executor cancels in-flight CPU actions as new decisions hand off control, so valid proposals are continually replaced before they can produce sustained dispatch. Stagnation is present in surrounding traces but is not the recorded interruption reason for these gaps. The trace does not establish why the handoffs occur on each decision, so the deeper trigger remains uncertain.

**Confidence**

High that controller handoff cancellation prevented dispatch during the three gaps; medium that this mechanism is distinct from the historical stagnation-cancellation defect. Historical V8.8.8 evidence describes stagnation-driven trial termination, while the current gap records show handoff cancellations and guidance-change trial endings. Both result in cancellation, but the current trace does not prove the same underlying defect.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F9"], "justification": "The observed gaps are caused immediately by repeated controller-handoff cancellation in the CPU execution path. V8.8.9 explicitly covers action cancellation reporting and restoring gameplay execution. Existing evidence does not justify treating the current trigger as the historical stagnation-cancellation defect itself.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The trace identifies cancellation and its immediate reason but not the deeper source of each repeated handoff. Historical evidence supports a related cancellation outcome, not proof of a shared root cause. No files were modified and no gameplay was run.

**Proposed change**

Inspect the decision-to-executor handoff path and prevent a new decision from cancelling an in-flight CPU action when the selected action remains applicable. Preserve action ownership through its bounded evidence window; interrupt only for a concrete replacement, invalidation, or lifecycle transition. Trace each handoff trigger and link it to the proposal and execution terminal event so repeated cancellations can be diagnosed.

**Regression test**

In a deterministic executor regression, feed valid proposals at the observed 0.2-second decision cadence while an action is in flight. Verify the same applicable action is not cancelled solely by repeated handoffs and that changed or invalid proposals still interrupt it. Then analyze read-only benchmark traces for the same three games and confirm no non-lifecycle-owned valid-proposal gap exceeds 1.0 second.

**Acceptance criteria**

Regression: repeated equivalent decisions cause zero `controller_handoff` cancellations and the selected action reaches physical dispatch/completion. Trace acceptance: across the three affected episodes, no valid CPU proposal remains without dispatch for more than 1.0 second outside lifecycle-owned time; all cancellations have an explicit reason correlated to the replacing proposal. A rerun should show no R-09 occurrence in these games.

### V883-01 — Objective indicators fail to reach measured rewards and learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

V889R14 discovered 21 indicators, but V82-02 through V82-07 report zero measurements, reward events, attributed rewards, or learning updates. V82-10 has zero alignment pairs. Earlier register evidence includes missing indicator measurements and rewards; the present run shows the downstream path remains unverified in live gameplay.

**Source**

Read-only inspection of V889R14 per-game `trace.jsonl` discovery and skip events, the retained Asteroid Capitalist screenshot, `harnesses/rewards.py` applicability and observation logic, `harnesses/hybrid.py` reward tracing, and V8.2/V8.8.9 scope in `docs/roadmap.md`. No files were changed and no gameplay was run.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.2, V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In V889R14, accepted indicator definitions are registered across all four games, but the traces contain no `reward.indicator_measurement`, objective reward, or learning update events. They do contain `reward.measurement_skipped` events; the sampled reasons are `lifecycle_state_not_applicable:uncertain` for Asteroid Capitalist, Blarglike, and Cavebots, and `required_visual_anchor_missing` for Off Line. All four games spent nearly the full episode in uncertain or recovery-exhausted lifecycle states. The inspected Asteroid Capitalist screenshot at the reported initial evidence frame shows a loading screen, not a measurable HUD.

**Cause assessment**

The immediate observed blocker is indicator applicability: when lifecycle state is uncertain, `ObjectiveRewardEngine._applicability_reason` permits an indicator configured for `active` only if its declared uncertainty anchors or required anchors match the current visible anchors. Otherwise extraction is skipped before measurement. In the sampled trace events, this gate rejects indicators before any valid measurements can reach reward attribution or learning. The evidence does not establish why suitable anchors were unavailable throughout each episode or whether another blocker would occur after applicability passes.

**Confidence**

High for the immediate applicability gate blocking sampled measurements; medium for explaining the whole run because the full per-indicator skip distribution and anchor inputs are not present in the supplied evidence.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F8", "F9"], "justification": "V8.2 is the authoritative objective-reward extraction, attribution, learning, and acceptance milestone. V8.8.9 specifically adds uncertainty-state indicator gating and skip tracing, so it is the relevant target for this run's observed blocker. This is a proposed classification only and does not alter the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The supplied evidence does not include complete per-indicator skip records or the visible-anchor sets passed into applicability checks. It therefore cannot confirm whether correcting anchor evidence alone will yield usable measurements, nor whether OCR, temporal confirmation, action eligibility, attribution confidence, or learning eligibility would then become the next limiting stage.

**Proposed change**

Ensure lifecycle state and visual-anchor evidence are available together at extraction time. For indicators that can be measured during uncertainty, provide a reliable indicator-specific `uncertain_state_anchors` match or correct anchor extraction/normalization so the visible declared anchor matches; otherwise recover a confirmed active state before scheduling extraction. Retain per-indicator skip reasons and anchor evidence so the next run distinguishes missing anchors from OCR/extraction failures. Then verify that measurements pass validity and confidence checks before assessing downstream attribution and learning.

**Regression test**

On deterministic saved-image fixtures, exercise active, uncertain-with-matching-anchor, uncertain-without-matching-anchor, and missing-required-anchor cases. Confirm the first two schedule extraction and the latter two report explicit skips. In a subsequent authorized benchmark, inspect the corresponding per-indicator trace sequence from registration through measurement, reward event, eligible physical-dispatch attribution, and learning update; do not use evaluator-only scores as gameplay input.

**Acceptance criteria**

For each tested indicator, trace evidence links its accepted definition and source observation to either a valid measurement or an explicit skip reason. On fixtures, matching uncertainty anchors produce a valid measurement and missing anchors do not. In benchmark validation, at least one measurement passes confidence/validity checks and a qualifying change produces an attributed reward and exactly one eligible learning update; report all zero stages explicitly if no qualifying transition occurs.

### V886-03 — Visual change does not establish action-effect relationships

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All four games

**Evidence**

The register keeps causal action/entity relationship validation open. Current evidence reports zero objective reward events and zero objective alignment pairs; it does not establish confirmed action/entity relationships. V889R14 records 6,043 contextual-learning events and 984 context reuses, which do not demonstrate causal effect evidence.

**Source**

Issue register V886-03; current benchmark V82-05, V82-10, F9-05

**Roadmap milestone**

V8.3

**Candidate future roadmap associations**

V8.3, V9

**Target version**

V8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Available visual/contextual activity does not establish that a dispatched action caused an observed entity or objective change.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V887-04 — Validated strategic objectives and actionable guidance initialize slowly

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All four games

**Evidence**

Current E-05 shows validated objective delays of 17.0s, 33.0s, 20.0s, and 41.2s; actionable guidance delays are 17.0s, 33.0s, 20.0s, and 41.2s. These exceed the 15-second objective target on three games and the 20-second guidance target on two. E-04 confirms all first committed objectives arrive within 60 seconds.

**Source**

Read-only inspection of the E14 initial objective request and response intervals in each episode trace, the four cited opening screenshots, relevant scheduling/commit logic in harnesses/hybrid.py, and V8.8.7 scope and E-05 acceptance in docs/roadmap.md. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.7, V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In E14, the objective request started 0.018s, 10.210s, 0.013s and 17.604s after the first observation for Asteroid Capitalist, Blarglike, Cavebots and Off Line. The request-to-validated-objective delays were 17.001s, 22.790s, 19.989s and 23.596s, respectively. Model response latency accounted for 16.849s, 22.648s, 19.878s and 23.504s; context assembly was only 0.038–0.098s, and validation/commit added roughly 0.09–0.14s. Validated objective and initial guidance were committed together, so guidance delay matches objective delay. The retained opening screenshots show a loading screen, a game title screen, a Play menu and an explicit “press space to start” screen. Blarglike and Off Line also logged two objective component validation warnings, but the objective was partially retained and committed.

**Cause assessment**

The dominant delay is strategic model response time through the Codex CLI backend, not context assembly or validation. A second contributor is late request scheduling: Blarglike’s objective request began 10.210s after the first observation and Off Line’s began 17.604s after it. Their initial frames show actionable startup screens, but objective understanding waited for strategic scheduling/inference. The run supports lifecycle-related scheduling as a likely source of that wait, though this trace alone does not establish the scheduler’s exact causal decision for those intervals.

**Confidence**

High that model latency dominates after submission; medium that lifecycle-priority scheduling caused the late submissions. High that the measured targets were missed: objective validation exceeded 15s in all four games; actionable guidance exceeded 20s in three of four (Cavebots was 20.003s). Request-start timing met the 2s target in two of four.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F5"], "justification": "V8.8.7 explicitly owns strategic objective initialization and defines the E-05 2s/15s/20s thresholds for F1/F5. V8.8.9 addresses other capabilities and does not establish an authoritative latency association; the issue’s candidate association with V8.8.9 is unsupported by its stated scope.", "roadmap_milestone": "V8.8.7", "severity": "high", "target_version": "V8.8.7"}

**Remaining uncertainties**

The opening screenshots confirm startup UI was visible but do not establish the precise scheduler arbitration that delayed Blarglike and Off Line objective requests. A corrected implementation and gameplay run are needed to confirm that deterministic startup guidance can meet the targets without sacrificing objective quality.

**Proposed change**

Keep the strategic objective request asynchronous, but prevent lifecycle or diagnostic work from delaying its initial scheduling. Immediately provide a conservative, validated startup objective and actionable first step from public instructions and visible startup-screen evidence, then refine it when the strategic response arrives. Record request queue wait, context assembly, model response, validation and commit as distinct timings. The model response alone exceeded the 15s objective budget in every episode, so scheduling changes by themselves cannot meet that target with the observed backend latency.

**Regression test**

This investigation performed no tests or gameplay. To confirm the correction, run a controlled four-game benchmark and report per-episode queue wait, context assembly, model response, validation/commit, validated-objective delay and actionable-guidance delay. Include evidence that the provisional response is useful and grounded in permitted public instructions and visual observations.

**Acceptance criteria**

Across the four standard games, objective reasoning starts within 2s, a validated objective is available within 15s, and actionable guidance within 20s of the first informative observation, with stage timings recorded separately. Retain current trace correlation and validation evidence. This measurable acceptance is proposed; it has not been verified by a corrected run.

### V889-04 — Action and proposal lifecycles are incompletely reconciled at episode end

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

Asteroid Capitalist, Blarglike

**Evidence**

R-07 reports 32 unmatched lifecycle records, including proposals without acceptance, rejection, or expiry terminal states. R-13 separately reports 2,123 cancellations and 1,886 completions, with a 52.96% cancelled fraction, though its check passes its stated excessive-cancellation criterion. Ten parse failures and the unmatched lifecycle samples occur after configured episode duration; therefore post-episode records should be distinguished from in-episode defects. R-09 starvations are non-lifecycle-owned and are not established as a shared cause.

**Source**

Issue register V889-04; current benchmark R-07, R-09, R-13 and R-06

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Some requests/proposals lack a matching terminal record in the trace. The available evidence does not determine whether this is a true lifecycle failure or expected end-of-episode cancellation for each unmatched record.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V889-05 — Tactical recommendations have delayed arbitration and no attributed outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

T-04 fails: 790/1,900 tactical requests succeeded; capture-to-arbitration p95 is 0.712s, exceeding the configured 2.0s recommendation TTL. T-05 reports 47 changed CPU decisions, 42 dispatched recommendations, and zero outcome records. Thus recommendation influence is observed, but timely arbitration relative to TTL and effectiveness are not established.

**Source**

Issue register V889-05; current benchmark T-04 and T-05

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.8, V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Most submitted tactical requests did not succeed and the successful path has long capture-to-arbitration latency relative to the 2.0s TTL; no attributed outcome events were recorded. The evidence does not identify a specific stage as the cause of low success or absent outcomes.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V889-07 — Strategic initialization exceeds request, objective, and guidance timing targets

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All four games

**Evidence**

Current E-05 warns: objective-request delays are 0.018s, 10.210s, 0.013s, and 17.604s against 2s; validated-objective delays are 17.001s, 33.000s, 20.003s, and 41.200s against 15s; actionable-guidance delays are 17.001s, 33.000s, 20.003s, and 41.200s against 20s. This is the current observation for the already registered strategic initialization issue V887-04 and should reuse that ID rather than introduce a duplicate.

**Source**

Current benchmark E-05; issue register V887-04

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.7, V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Timing gaps are measured, but their underlying processing stages are not identified.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V889-06 — Tactical recommendation processing exceeds recommendation freshness target

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7

**Affected games**

All four games

**Evidence**

T-04 reports capture-to-arbitration p95 and mean recommendation age of 0.711891s and 0.641103s, respectively, against a configured recommendation TTL of 2.0s. This is below the configured TTL, so the supplied data alone does not demonstrate that the age check fails; the check is FAIL but its explanation states the measured age rather than an explicit freshness violation.

**Source**

Current benchmark T-04; no separate issue ID for this observation in the supplied register excerpt

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.8

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. The check marks failure despite reported recommendation age below configured TTL; threshold semantics or another stage criterion may account for it, but evidence is not supplied.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-06 — Rejection cues do not produce demonstrated target-specific penalties

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

The register says live confirmation of cue-to-penalty attribution and changed next CPU choice remains pending. The current run records zero action rejections in Cavebots; F9-04 is not applicable because no qualifying failure opportunities were observed, and E-03 has no cue evidence.

**Source**

Issue register V81-06; current benchmark Cavebots action_rejections, F9-04 and E-03

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No qualifying rejection onset was observed in this run; the underlying runtime attribution and selection effect remain unresolved.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V887-02 — Focused strategic requests may crowd out routine coaching

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

All four games

**Evidence**

The register documents 87 requests with only four routine coaching requests and leaves fairness unresolved. Current config enables strategic cooldown and periodic scheduling, but the supplied current-run evidence does not include request-class distribution to determine whether the issue persists.

**Source**

Issue register V887-02; current run configuration and absence of request-class measurements in supplied evidence

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.7, V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established for the current run. Prior evidence suggests focused request classes dominated routine coaching; current persistence is unmeasured.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V887-03 — Diagnostic responses may disrupt persistent gameplay guidance

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All four games

**Evidence**

The register records state isolation passing tests but leaves gameplay-guidance effectiveness unverified. Current E-06 reports 3,734 applicable guidance events and zero guidance-followed-by-attributed-progress associations; the report explicitly says this is temporal association evidence and not causal proof. No objective reward events were available.

**Source**

Issue register V887-03; current benchmark E-06 and V82-05

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.7, V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No attributable progress evidence is available to evaluate the influence of guidance; the supplied evidence does not show that diagnostic responses replaced or expired guidance in this run.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V81-02 — Decision boundary overruns and missed action opportunities

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots, Asteroid Capitalist; current run also Cavebots

**Evidence**

The register records 64 missed boundaries in Cavebots and one in Asteroid Capitalist historically. In V889R14, R-04 reports one missed Cavebots boundary with a decision-phase overlap. Scores are lower than historical references on several games, but run comparisons are capability-incompatible and do not establish cause.

**Source**

Issue register V81-02 and V883-04; current benchmark R-04 and per-game regression comparisons

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.8.9

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. Historical and current evidence differ; current evidence attributes one miss to the decision phase but does not show a broader cause.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V81-03 — Score regressions against historical benchmarks

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

V889R14 aggregate is 0.0652454341. Compared with historical context, per-game normalized scores are lower on Asteroid Capitalist, Blarglike, Cavebots, and Off Line versus V8.1b, and lower on Asteroid Capitalist versus V8.8.9-E13; Cavebots and Off Line are higher versus V8.8.9-E13. References are explicitly capability-incompatible, so these differences do not establish a regression cause or controlled version effect.

**Source**

Issue register V81-03; current benchmark references and regressions

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unknown; available score references are historical-context comparisons with incompatible capabilities.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable
