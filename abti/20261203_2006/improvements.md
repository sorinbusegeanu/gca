# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (1), INVESTIGATION (8)

**Counts by severity**

high (5), medium (5)

**Counts by target version**

Unresolved (2), V8.1 (4), V8.8.3 (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation and recovery exhaustion

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games; lifecycle uncertainty in Asteroid Capitalist, Blarglike, and Cavebots; recovery exhaustion in Off Line

**Evidence**

E-01 reports lifecycle uncertainty for nearly all sampled time in three games. E-02 reports Off Line in recovery-exhausted state for 98.6% of sampled time. Per-game telemetry reports zero active gameplay seconds; Off Line had three start attempts and one recovery exhaustion. These findings are consistent with the existing open issue, but do not establish a new cause.

**Source**

Read-only inspection of V8.8.4 episode traces and retained screenshots under data/experiments/V8.8.4/20261203_2006; Off Line startup screenshot in data/experiments/V8.8.5/20261203_2048; lifecycle evidence and retry logic in harnesses/lifecycle.py (MAX_ATTEMPTS=3, RETRY_BACKOFF_S=1.0, TRANSITION_GRACE_S=1.0); roadmap acceptance in docs/roadmap.md. No files modified; no gameplay run.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.3, V8.8.5

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The V8.8.4 trace and retained startup screenshots do not confirm active play: Asteroid Capitalist and Blarglike show loading screens, Cavebots shows its PLAY menu, and Off Line shows “press space to start.” Off Line’s trace records three physically dispatched Space attempts, then recovery_exhausted at about 4.4 s. CPU decisions and inputs continue afterward; the supplied metrics report zero CPU suppression. Across all four games, reported active_gameplay_s is 0. The V8.8.5 Off Line startup screenshot also shows the start prompt. Evaluator score changes are not agent-visible lifecycle evidence.

**Cause assessment**

Positive active evidence was not established from fresh, episode-scoped observations. In harnesses/lifecycle.py, active confirmation requires a current valid gameplay HUD, explicit positive gameplay evidence captured after the relevant dispatch, or another accepted lifecycle signal; the retained startup screens do not provide that confirmation. Off Line recovery is bounded, but its three attempts fail to confirm a transition and the manager latches recovery_exhausted. Ordinary CPU fallback does continue under uncertainty and exhaustion, so that part of the question is demonstrated for this run.

**Confidence**

High that active confirmation is absent in the supplied run and that Off Line recovery exhaustion follows the configured retry limit; high that CPU actions continue after exhaustion. Medium on the precise evidence producer missing in each game: selected intervals and screenshots do not establish the complete per-observation OCR/signature chain.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "V8.1 defines lifecycle confirmation and recovery acceptance, but the authoritative roadmap does not establish a supported association with either candidate V8.8.3 or V8.8.5 for this open issue. Retain Unresolved pending owner review; this proposal does not update the persistent register.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The selected evidence does not establish the full OCR/signature/positive-evidence chain for every observation, so the specific missing producer cannot be identified per game. Screenshots are retained startup evidence and do not alone establish later episode state. Persistent issue-register status remains unchanged.

**Proposed change**

Continue the existing bounded retry behavior and CPU fallback. Add or repair an agent-visible, episode-scoped active-evidence path that preserves source observation ID and capture timestamp, accepts only fresh post-dispatch evidence, and records why candidate evidence was rejected. Do not use evaluator-only score changes to confirm active state. Keep observing lifecycle evidence after retry exhaustion so valid later evidence can resolve the latched state.

**Regression test**

Use saved-trace or deterministic fixture replay to verify that fresh post-dispatch positive gameplay evidence transitions to active, while stale, uncertain-timestamp, or pre-dispatch evidence does not. Verify that Off Line makes no more than three recovery attempts, reaches exhaustion within the configured bound when unconfirmed, and continues ordinary CPU decisions. In an authorized standard benchmark, record per-episode active-confirmation latency and recovery-exhausted seconds; require source-bound active confirmation in the affected episodes and no prolonged exhaustion after valid confirmation.

**Acceptance criteria**

For each affected episode, demonstrate active state from fresh agent-visible evidence captured after the relevant lifecycle dispatch, with observation ID and timestamp traceable. Demonstrate recovery attempts stay within the configured count/time bound and that ordinary CPU decisions continue during uncertainty and after exhaustion. Report active-confirmation latency and recovery-exhausted duration per episode. The supplied run does not meet active-confirmation acceptance; bounded retries and CPU continuation are evidenced, but successful recovery is not.

### V883-01 — Objective and indicator discovery validation

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F8, F9

**Affected games**

All four games

**Evidence**

V82-01 warns that valid objective-linked indicator discoveries were 0/0. V82-02 through V82-10 report insufficient evidence for measurement integrity, temporal consistency, reward semantics and attribution, learning influence, duplicate prevention, evaluator isolation, runtime budget, and offline alignment. The registered implementation remains pending benchmark verification.

**Source**

Read-only inspection of the four episode `trace.jsonl` files in `data/experiments/V8.8.4/20261203_2006`, including raw `model.response`, `strategy.objectives`, and capability validation events; `harnesses/hybrid.py` indicator-discovery instructions and validation path; `harnesses/rewards.py` `ProgressIndicator.from_mapping`; and the V8.2 scope in `docs/roadmap.md`. No gameplay or files were changed.

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The four complete V8.8.4 episodes each committed an objective model and made five indicator discovery attempts. Raw `model.response` events show that discovery did return proposed indicators in many attempts; other attempts returned empty lists. None registered: there are no `reward.indicators_discovered` events, and the run records zero objective reward events or objective reward learning updates. For example, Cavebots’ response for observation `:274` proposed three HUD indicators, but their regions use values such as `[0.01, 0.92, 0.29, 0.98]`. The implementation interprets these as `[x,y,width,height]` and rejects regions extending outside the normalized screenshot. The separate discovery prompt also says objective IDs must be `primary` or accepted objective IDs; proposals must match the objective model. No evaluator-only score is shown entering these agent-side proposals or events.

**Cause assessment**

Indicator discovery and validation do not agree on region coordinates: proposed regions appear to use corner coordinates `[x1,y1,x2,y2]`, while `ProgressIndicator.from_mapping` validates `[x,y,width,height]`. The resulting invalid regions prevent registration and stop the downstream measurement, reward-attribution, and learning chain. Some returned proposals may also fail objective-ID or other contract validation. Zero reward records mean the trace cannot establish how evaluator isolation behaves when the reward pipeline is active.

**Confidence**

High that no objective-to-indicator-to-reward-to-learning chain completed in these episodes; medium-high that region coordinate interpretation is a material rejection cause; lower that it explains every rejected proposal.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "The authoritative roadmap assigns objective-aligned indicator extraction, reward attribution, and optional CPU learning to V8.2. Current traces show the end-to-end capability failing in all four benchmark episodes; a current-version correction is appropriate. This is a proposed classification only and does not modify the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.4"}

**Remaining uncertainties**

The trace contains raw indicator responses but the recorded validation events do not provide per-item rejection details for every attempt, so the precise reason for each proposal’s rejection is not fully confirmed. Because no objective reward events were produced, evaluator isolation within an active reward flow remains unverified. Investigation is therefore incomplete.

**Proposed change**

Make the discovery contract explicit and consistent about region format: require normalized `[x,y,width,height]`, with width and height rather than lower-right coordinates. Validate each proposed item with a specific rejection reason in the trace, and keep objective-ID validation against the committed objective model. Preserve the evaluator boundary by allowing reward inputs only from public observations and recorded physical executions; keep evaluator scores confined to offline ABTI analysis.

**Regression test**

Use offline deterministic fixtures for valid xywh regions and common xyxy-shaped proposals, plus invalid bounds and objective IDs. Verify valid indicators register with their objective and source observation; measurements produce bounded reward only from eligible physical dispatches; duplicate event IDs apply at most one learning update. Include an isolation case proving evaluator-only fields cannot enter gameplay reward inputs. No tests were run during this read-only investigation.

**Acceptance criteria**

On the four fixed benchmark episodes, ABTI reports at least one valid committed objective, registered objective-linked indicator, valid tracked measurements, physically attributed reward, and exactly one learning update per reward event in each episode; V82-01 through V82-07 pass. Every rejected proposal has an explicit trace reason. An isolation check confirms evaluator-only values do not reach gameplay reward inputs.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-06 — Rejection cues do not produce verified target-specific penalties

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots historically; no rejection opportunities observed in this run

**Evidence**

The issue register keeps V81-06 open pending a fresh cue onset and verification of a target-specific penalty and changed next CPU selection. This run recorded zero action rejections, and F9-04 found no qualifying failure opportunity, so it neither confirms nor resolves the issue.

**Source**

Issue register V81-06; benchmark run 20261203_2006, F9-04 and per-game rejection metrics

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.3

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved; this run contains no qualifying rejection cue.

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

### V883-02 — Lifecycle evidence and transitions remain unverified in gameplay

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line; lifecycle uncertainty also reported for Asteroid Capitalist, Blarglike, and Cavebots

**Evidence**

E-01 and per-game lifecycle metrics show prolonged uncertainty and zero active gameplay seconds. The supplied evidence does not identify stale OCR or prove a cross-episode source leak, so it cannot confirm the specific historical stale-OCR defect. V81-05 remains open for live lifecycle and fallback validation.

**Source**

Read-only inspection of data/experiments/V8.8.4/20261203_2006/episodes/20261203_2006_r01_off_line/trace.jsonl and retained startup screenshot; data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_off_line/trace.jsonl; harnesses/lifecycle.py (observe, OCR source checks, retry exhaustion and ownership watchdog); harnesses/hybrid.py (lifecycle arbitration and CPU plan selection); docs/roadmap.md V8.8.5 milestone. No gameplay run or file changes.

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.5

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The V8.8.4 Off Line trace records a fresh startup decision at observation 0: lifecycle state title, source episode/observation current, and a public Space start action. At observation 21 (~4.40s), it records title→recovery_exhausted with three start attempts and no successful transition. The trace metrics then show recovery_exhausted for 295.4s, active_gameplay_s=0, while decisions and physical inputs continue. The V8.8.5 Off Line reference repeats the same exhaustion at ~4.40s; its event explicitly reports capture=None for observation 21. Early trace decisions show CPU assessment and candidate selection alongside lifecycle ownership, while lifecycle may leave the selected action empty during bounded verification. This supports continued ordinary CPU selection when lifecycle is uncertain/exhausted, but not verified gameplay from that selection. I inspected the linked initial screenshot and only directly relevant trace intervals and implementation.

**Cause assessment**

Lifecycle transitions are not confirmed in these Off Line runs: the start key is dispatched, but the available lifecycle evidence does not establish an active transition; retries exhaust quickly. In the V8.8.5 trace the later evidence has no usable capture timestamp. This is consistent with an evidence capture/timestamp gap and failed start confirmation, but does not prove why the timestamp is absent. Source checks in harnesses/lifecycle.py require current episode and scene identity and valid capture-time ordering for OCR/visual lifecycle evidence; the available trace does not demonstrate either acceptance or rejection of cross-episode OCR. CPU assessment continues, but arbitration assigns lifecycle ownership during unresolved verification and can suppress its selected action.

**Confidence**

High that the supplied runs fail to confirm lifecycle transitions and spend essentially the full Off Line episode outside active state; medium that missing/invalid capture timestamp contributes to the failure; low on cross-episode source-leak behavior because no such OCR source/decision pair appears in the inspected evidence.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The authoritative roadmap assigns lifecycle correctness and evidence freshness to V8.8.5 and explicitly covers F2/F7. Evidence confirms missing transition confirmation but does not resolve live cross-episode OCR handling or the timestamp gap. This is a proposed classification only; the persistent register is unchanged.", "roadmap_milestone": "V8.8.5", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

No trace pair shows OCR sourced from another episode being presented to lifecycle.observe, so fresh-current-episode sourcing and cross-episode rejection are not confirmed in runtime. The cause of capture=None in the V8.8.5 trace is not isolated. Although CPU plans are assessed during lifecycle ownership, the examined evidence does not establish that selected CPU actions execute after uncertainty/watchdog fallback. No screenshot interval or implementation evidence was available for Asteroid Capitalist, Blarglike or Cavebots; conclusions about those games are not confirmed.

**Proposed change**

Preserve the existing episode, scene and capture-time gates. Instrument every lifecycle evidence decision with source/current episode, observation, capture timestamp and validity, plus a clear accept/reject reason. Diagnose why Off Line evidence later has capture=None and why the current start sequence is not confirmed; tie each bounded start attempt to physical dispatch and fresh post-dispatch evidence. Ensure uncertainty relinquishes action ownership after the configured watchdog so CPU-selected actions can execute, and record whether they were actually dispatched.

**Regression test**

Add deterministic cases for OCR from episode A observed in episode B, stale same-episode OCR predating a lifecycle dispatch, valid fresh post-dispatch evidence, and missing capture time. Verify cross-episode/stale evidence cannot confirm transitions and logs explain rejection. In a future controlled Off Line trace, verify each start dispatch has a correlated result and fresh evidence, and observe either confirmed active state or explicit bounded failure with ordinary CPU actions dispatched after ownership yields.

**Acceptance criteria**

Zero cross-episode or pre-dispatch OCR accepted as transition/dispatch-confirmation evidence in deterministic cases, with source identity and rejection reason recorded. In controlled Off Line evidence, each start attempt correlates to a physical dispatch and result; the run either records a fresh confirmed active transition or a bounded terminal failure. When lifecycle evidence remains uncertain beyond the ownership limit, CPU action selection remains enabled and at least one valid CPU action is physically dispatched; trace must distinguish selection from dispatch.

### V883-04 — Cavebots missed-boundary cause unmeasured

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

This run reports 44 missed decision boundaries in R-04 and zero decision timeouts or execution errors. The supplied evidence has no phase timings identifying the dominant cause. The register records the same unresolved attribution issue from an earlier run.

**Source**

V8.8.4 run `20261203_2006`, Cavebots trace and R-04 deterministic evidence; phase instrumentation in `harnesses/hybrid.py` and attribution logic in `tools/abti/scheduling.py`; roadmap entries V8.8.4 and V8.8.5.

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.4

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In R-04 for Cavebots, 44 missed boundaries were recorded across 27 events. Summing the saved `phase_overlap` counts gives recognition: 23 and CPU selection: 21. Thus visual signature recognition is the most frequently overlapping measured phase, by two boundary overlaps. Some events overlap both phases, so these are not exclusive attributions. The shown interval includes repeated recognition-only overlaps at observations 1418–1420, 1423–1424, and CPU-plus-recognition overlaps from 1425 onward. The timing evidence is in `data/experiments/V8.8.4/20261203_2006/abti/deterministic-evidence.json`; phase recording and boundary attribution are implemented in `harnesses/hybrid.py` and `tools/abti/scheduling.py`.

**Cause assessment**

Visual signature recognition is the leading measured phase associated with missed boundaries in this run, but only narrowly: 23 overlaps versus 21 for CPU selection. The evidence supports a leading association, not a sole or proven causal bottleneck, because the phases can overlap and the difference is small.

**Confidence**

Medium for recognition being the most frequent overlap in this run; low-to-medium that it is the dominant causal bottleneck.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The evidence resolves which phase overlaps the most missed boundaries in this run: recognition, narrowly ahead of CPU selection. It does not establish a causal bottleneck or demonstrate an improvement. V8.8.4 is the roadmap's runtime and benchmark correctness milestone, which includes F7; retain the issue as an investigation until comparable measurements support a correction.", "roadmap_milestone": "V8.8.4", "severity": "high", "target_version": "V8.8.4"}

**Remaining uncertainties**

The overlap totals count boundaries touched by each phase, so joint CPU-and-recognition boundaries contribute to both totals. No screenshot-based evidence can distinguish timing contribution; the available phase spans are the relevant evidence. No files were modified and no gameplay was run. The classification is a proposal only; the persistent register remains unchanged.

**Proposed change**

For follow-up performance work, prioritize measuring and reducing visual signature recognition time, while retaining per-decision CPU and recognition spans and reporting exclusive versus joint overlaps. The code already uses Pillow-native image-difference and chroma operations, documented under V8.8.5; this trace does not establish whether that change reduced latency.

**Regression test**

In a future authorized fixed-protocol Cavebots benchmark, report per-phase duration and missed-boundary overlaps for every decision, separating recognition-only, CPU-only, joint, and unresolved cases. Compare against the same run configuration and retained trace evidence.

**Acceptance criteria**

The investigation question is answered when a saved benchmark reports complete per-boundary phase attribution and a reproducible phase-duration summary. For a performance correction, require fewer missed boundaries than the 44 recorded here, with the recognition overlap and duration both reduced and no increase in CPU-only or unresolved misses. Do not claim benchmark validation from this read-only investigation.

### R06-INFERENCE-FAILURES — Inference or response parsing failures at episode boundaries

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

Asteroid Capitalist and Cavebots

**Evidence**

R-06 reports inference failure, unexpected cancellation, or response parsing failure events near episode completion. The run has 95 model calls and zero decision timeouts, but the supplied evidence does not distinguish failure types or show gameplay impact.

**Source**

Benchmark run 20261203_2006, check R-06 event records

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.4, V8.8.5

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved; evidence groups inference failures, cancellation, and parsing failures without identifying which occurred.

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

### R08-INPUT-CLEANUP — Final held-input state is unverified

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

R-08 says legacy cleanup was marked complete without per-input release outcomes; final held-input state is unverified. R-12 confirms action accounting but does not establish release outcomes.

**Source**

Benchmark run 20261203_2006, checks R-08 and R-12

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.5

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The recorded cleanup evidence does not include per-input release results or a verified final held-input state.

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

### V81-02 — Decision boundary overruns

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots; 44 missed decision boundaries in this run

**Evidence**

R-04 reports 44 missed boundaries. The supplied evidence does not identify the phase or cause for the misses.

**Source**

Benchmark run 20261203_2006, check R-04

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.4

**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved; this run does not provide causal timing attribution.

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

### V81-03 — Score regressions

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Off Line; Cavebots improved against the compatible reference

**Evidence**

Against compatible V8.8.5, the aggregate increased by 0.00715. Asteroid Capitalist decreased by 0.00868, Blarglike by 0.00111, and Off Line by 0.03329; Cavebots increased by 0.07167. One episode per game does not establish a cause. Historical V8.1 regressions also remain recorded in the register.

**Source**

Benchmark run 20261203_2006, controlled comparison with V8.8.5; issue register V81-03

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.5, V11

**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved; per-game score differences do not identify behavioral causes.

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

### V883-05 — Persistent rejection cue deduplication remains unverified

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F4, F9

**Affected games**

Cavebots historically; no rejection cues in this run

**Evidence**

The register records cue/physical-dispatch deduplication as implemented but awaiting benchmark verification. This run has zero action rejections and no qualifying failure opportunity, so it supplies no evidence about persistent-cue deduplication.

**Source**

Issue register V883-05; benchmark run 20261203_2006, F9-04 and per-game rejection metrics

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.3

**Target version**

V8.8.3

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved validation status; no qualifying cue was observed.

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
