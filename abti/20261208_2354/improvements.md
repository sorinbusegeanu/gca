# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (3)

**Counts by severity**

high (2), medium (1)

**Counts by target version**

Unresolved (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V886-01 — Objective-aligned reward does not demonstrate influence on gameplay selection

**Consolidated issue IDs**

V886-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F8, F9

**Functional groups**

G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The run reports 186 objective reward events but only one attributed reward and zero objective-learning updates. V82-10 has zero evaluator alignment pairs; V82-06 and V82-07 have insufficient evidence. The reported objective guidance had no attributable progress within its 20-second horizon. This does not establish that the reward pipeline caused the score result.

**Source functions**

Artifact trace: episodes/20261208_2354_r01_01_blarglike_blarglike/trace.jsonl, lines 582, 597, 614 and 6424. Deterministic evidence supplied in the issue reports V82-10 pairs=0 and V82-06 learning_updates=0. No source references were supplied, and no source files were inspected.

**Root cause**

This episode does not demonstrate reward or strategic guidance changing subsequent selection and progress. For the sampled guidance events, trace fields explicitly show no selection influence. The observed neutral reward was not applied to learning. These facts explain the absence of demonstrated influence in the indexed evidence, but do not establish a defect in the underlying implementation or that the pipeline caused the episode's score.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F5", "F8", "F9"], "justification": "The indexed trace establishes no selection change for sampled guidance events and no learning update for the cited reward, but does not establish a code defect or the causal effect asked about. The permitted evidence did not include an authoritative roadmap lookup or source references, so milestone and corrective version remain unresolved.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

For a controlled follow-up, make valid, attributed objective rewards eligible for a traceable learning update, then compare matched runs with reward-to-selection updates enabled versus disabled. Emit linked evidence for reward event, applied update, candidate scores, selected action and subsequent evaluator progress. Treat guidance as influential only when its recorded counterfactual differs from the selected action or trial duration.

**Regression test**

Add a deterministic regression using a valid attributed reward and competing candidates: assert exactly one learning update, changed candidate score and changed selection when the update is enabled; assert no update and baseline selection when disabled. Include neutral or unattributed reward cases that must not update. Add an integration comparison that preserves the same seed, game, model, duration and initial conditions across enabled and disabled arms.

**Measurable acceptance criteria**

Regression cases pass with duplicate application count zero. In a preregistered matched comparison, collect at least 3 valid evaluator-alignment pairs and show directional agreement of at least 0.5; report per-pair reward, update, pre/post selection and evaluator progress. Keep causal claims unresolved unless the controlled arms show a reproducible difference. No gameplay was run for this investigation.

**Remaining uncertainties**

No controlled enabled/disabled gameplay comparison was present. The provided screenshots are not paired to a verified reward-driven pre/post decision sequence, so semantic decision quality and causal progress were not assessed. Proposal only; no persistent register change.

### V887-01 — Objective reward reaches measurement but produces no learning update

**Consolidated issue IDs**

V887-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F8, F9

**Functional groups**

G1, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

In run 20261208_2354, 202 objective measurements included 63 valid measurements and one attributed objective reward, but objective_learning_updates=0. V82-06 reports zero learning updates; the finding blarglike:objective_learning_not_adapting has frequency 214 and recommends tracing eligibility through application. The single 60-second episode scored 0 normalized; this custom subset is not the standard benchmark.

**Source functions**

Trace: data/experiments/V10.2.38/20261208_2354/episodes/20261208_2354_r01_01_blarglike_blarglike/trace.jsonl, sequences 6424–6427 and 6445; principal event ID 5567f0f6b3784f5bac5cdb7844346d24, decision event ID a4bf7147e99249a097b0615f74d3652b. Source boundaries: harnesses/rewards.py::ObjectiveRewardEngine measurement/attribution eligibility (event construction around line 1377); harnesses/hybrid.py objective reward application loop (around lines 4166–4185); harnesses/cpu/adaptive_explorer.py::apply_objective_reward (around line 1222) rejects zero rewards; harnesses/cpu/adaptive_explorer.py::_score_candidate and _objective_stat (around lines 1860–1930) use stored objective statistics in candidate scoring. Roadmap authority: docs/roadmap.md, V8.2 objective-aligned reward extraction acceptance.

**Root cause**

The event was attributed and passed eligibility, but it was neutral with zero reward. harnesses/cpu/adaptive_explorer.py::apply_objective_reward explicitly returns false when reward == 0, so it does not update CPU reward statistics. This is consistent with the implementation’s stated objective of learning from nonzero objective evidence; the trace does not establish a failure to apply a valid positive or negative reward. The ABTI finding therefore overstates what this event proves by treating an attributed neutral change as a missed learning update.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F8", "F9"], "justification": "This trace resolves why the reported event did not update learning: its attributed battery change was neutral and had reward 0.0, which the learner intentionally rejects. It does not establish the second requested claim that a valid nonzero application changes a later choice. Keep investigation open for a deterministic nonzero-reward influence check; no register change is made.", "roadmap_milestone": "V8.2", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

No runtime correction is supported by this evidence. Correct the investigation interpretation: distinguish an eligible attributed neutral measurement from a nonzero reward eligible for a CPU update. If later evidence finds a nonzero attributed reward that is not applied, trace its eligibility dimensions and return value through harnesses/hybrid.py::objective reward application and AdaptiveExplorer.apply_objective_reward before changing behavior.

**Regression test**

Add or use deterministic unit coverage for both branches: an eligible neutral event with reward 0.0 is not recorded as an objective learning update; an otherwise identical eligible positive or negative event updates the candidate’s objective statistics exactly once. Then verify selection impact with a controlled candidate pair and fixed context: after applying a nonzero reward to one candidate, _score_candidate reports changed objective exploitation and _select chooses that candidate under conditions where the score change reverses the baseline ranking. This investigation ran no tests.

**Measurable acceptance criteria**

For the suspected pipeline defect to be closed as a defect, produce a retained trace or deterministic fixture with a nonzero reward, valid candidate/context/trial/dispatch references, all confidence dimensions meeting configured minima, and exactly one applied learning update. Demonstrate a changed subsequent candidate score and a changed selection in the controlled ranking fixture. Preserve neutral zero-reward cases as zero updates and duplicate applications as no-ops. Gameplay benefit remains unvalidated until a matched benchmark measures it; do not infer causality from score change alone.

**Remaining uncertainties**

No nonzero attributed reward and no applied objective learning update occurred in this episode, so causal influence on a later action is unobservable here. The supplied compact index’s wording “one attributed objective reward” refers to the neutral battery event; it is not evidence of a positive or negative reward. Screenshots available in the index are not exact pre/post captures for that event.

### V81-03 — Blarglike score regression in a nonstandard short run

**Consolidated issue IDs**

V81-03

**Related findings / functional areas / groups**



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

blarglike

**Trace evidence**

The custom 60-second run scored 0.0 normalized, compared with 0.0011098779 in the compatible V10.2.37 reference and 0.1120976693 in the historical V10.2 reference. The run had one episode, so this outcome does not establish a cause or a standard-benchmark regression.

**Source functions**

Trace index: data/experiments/V10.2.38/20261208_2354/abti/deterministic-evidence.json, component_trace_windows for gga-1:blarglike:160 (events at sequence 673 and 678). Source function references were not supplied or retrieved. No source change is justified.

**Root cause**

Unresolved. The supplied evidence supports an ineffective-looking ArrowUp probe in the current run, but provides no matched V10.2.37 behavior interval or evidence connecting this action to the score difference. The one-episode custom run also cannot establish a repeatable regression.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8"], "justification": "The requested matched-reference behavior comparison is unsupported by the available compatible-reference index. The current-run action pair does not establish why scores differed.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

No code correction is supported by this comparison. For a follow-up, capture and compare equivalent pre-action observation, selected action, execution feedback, post-action screenshot, and reward events in both compatible runs; only then correct a confirmed action-selection or execution difference.

**Regression test**

Regression test proposal: add a trace-backed comparison fixture with matched gameplay intervals from both versions. Assert that each selected action is paired to its execution and post-action observation, and that missing reference evidence yields an inconclusive result rather than a causal attribution. If a repeatable ArrowUp selection defect is confirmed, add a focused CPU action-selection test for the reproduced state.

**Measurable acceptance criteria**

Keep V81-03 unresolved until a compatible matched interval identifies a repeatable behavior difference. For any confirmed defect, require the regression test to pass and a fixed-protocol rerun to show the targeted behavior is corrected; record gameplay impact only after that benchmark runs, without attributing score changes from a single episode.

**Remaining uncertainties**

Previously established: The supplied compatible-reference index does not expose an equivalent 8-second action/screenshot pair. No source function can be named from the supplied evidence. The screenshot pair is consistent with no visible movement after ArrowUp, but action attribution to that visual state is associated rather than proven causal.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 4 / 44 | 14 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=8; assessment_returned_unclear=2; not_sampled_within_assessment_budget=30.
