---
name: gca-score-optimization
description: Improve GCA gameplay scores through controlled experiments, ABTI component effectiveness and outcome analysis, targeted corrections and iterative validation. Use for gameplay optimization, benchmark regressions, ABTI investigations and capability effectiveness improvements.
---

# GCA score-driven development

This is the primary orchestrating skill for gameplay score optimization. Select
the supporting engineering workflows as the work requires:

| Activity | Skill |
|---|---|
| Root-cause investigation | [debugging-and-error-recovery](../debugging-and-error-recovery/SKILL.md) |
| Independent assessment of assumptions and logical correctness | [doubt-driven-development](../doubt-driven-development/SKILL.md) |
| Defect reproduction and implementation | [test-driven-development](../test-driven-development/SKILL.md) |
| Implementation review | [code-review-and-quality](../code-review-and-quality/SKILL.md) |
| Gameplay performance measurement and optimization | [performance-optimization](../performance-optimization/SKILL.md) |

Load only the supporting skills needed for the current experiment. Keep this
skill's normalized-score objective and GCA acceptance criteria authoritative.

## Objective

Maximize normalized gameplay scores and generalization across unfamiliar games. Prioritize changes according to their demonstrated contribution to gameplay performance.

## 1. Establish the baseline

- Read `AGENTS.md`, `docs/benchmark-results.md` and the relevant experiment records.
- Identify the current implementation and best comparable benchmark result.
- Inspect existing code, configuration, screenshots and raw traces.
- Establish reproducible baseline conditions.
- For focused gameplay diagnostics, enable ABTI debug mode by default so the
  run retains targeted visual evidence and functional transitions. Keep debug
  mode consistent across compared baseline and variant runs where possible.

## 2. Identify improvement opportunities

Investigate weaknesses in:

- Game initialization and recovery.
- Player and entity perception.
- Action selection and persistence.
- Strategic and tactical intervention effectiveness.
- Objective progress and reward learning.
- Spatial control and navigation.
- Inference and execution timing.

Prioritize issues by estimated gameplay score impact.

## 3. Formulate a hypothesis

For each experiment, establish:

- Observed problem.
- Supporting evidence.
- Suspected root cause.
- Proposed correction.
- Expected gameplay improvement.
- Most suitable test game.

Isolate one meaningful change per experiment. For uncertain policy choices, compare the baseline with up to two alternatives.

For a suspected defect, use deterministic replay or a focused regression fixture
to reproduce it before implementation. Use a fresh-context reviewer to challenge
non-trivial design assumptions, logical correctness and claims that an
experimental change improves gameplay. Review does not authorize commits, pushes,
uploads, submissions, roadmap changes or other external mutations.

## 4. Implement and validate

Inspect the affected implementation and its integration boundaries.

Implement targeted, game-independent corrections and focused regression tests.

Use existing recorded frames and traces for deterministic validation wherever possible.

Keep functional correctness separate from gameplay effectiveness. Passing tests,
valid ABTI capability evidence, or a successful action trace establishes only the
property each source measures; none alone establishes normalized-score improvement.

## 5. Run short gameplay diagnostics

Select one game relevant to the hypothesis.

Use one worker and a maximum duration of 60 seconds per diagnostic run.
Use the official runtime by default. Preserve the model, seed, capability profile,
game version, scoring protocol and artifact profile across baseline and variant.

```bash
.venv/bin/python -m tools.abti.cli benchmark \
  --games GAME_ID --duration 60 --threads 1 --debug
```

Use shorter runs when sufficient. Omit `--debug` only when the focused run
already has equivalent retained evidence or debug overhead would invalidate the
comparison; document the reason and any evidence-coverage difference.

Keep model, seed, runtime, duration and other experiment conditions consistent across variants.

## 6. Analyse actual gameplay

Inspect ABTI results, raw traces, screenshots, model responses and confirmed physical actions.

Treat normalized evaluator score as the primary performance metric. Use ABTI
traces, recorded screenshots, model outputs and confirmed physical actions as
diagnostic evidence. Keep evaluator state isolated from the gameplay agent.

Evaluate the complete capability chain:

1. Activation.
2. Output correctness.
3. Decision influence.
4. Physical execution.
5. Observed gameplay effect.
6. Score contribution.

Distinguish implementation defects, evidence gaps, ineffective policies and confirmed improvements.

Investigate logical inconsistencies between trace events, capability assessments and visible gameplay.

### G1–G6 functional diagnosis

Use the G1–G6 definitions in [`docs/gca-architecture.md`](../../../docs/gca-architecture.md)
and [`docs/trace-analysis/ABTI.md`](../../../docs/trace-analysis/ABTI.md) as the
functional map for every gameplay diagnosis. Start from the G1–G6 summary in
`abti/abti-summary.md` and the chronological functional timeline in
`abti/trace-analysis.md`; use them as the primary sources for finding gameplay
weaknesses. Then follow their event, observation, candidate, trial, request and
execution references into `analysis.json`, raw traces and retained screenshots.

Assess the full chain and its correlations across groups:

1. **G1 — Objective understanding:** Was the objective initialized promptly,
   validated, and refined only when evidence justified a change?
2. **G2 — Game-state understanding:** Were lifecycle, player identity, entities
   and spatial relationships correct and fresh at the decision time?
3. **G3 — Behaviour selection:** What effect was intended, why was it selected,
   what was the strongest alternative, and do screenshots support its
   appropriateness?
4. **G4 — Action execution:** Did the selected behaviour reach confirmed
   physical input, persist as intended, and avoid execution failure or
   consequential inactivity?
5. **G5 — Objective progress:** Did an indicator change, and is any outcome
   explicitly attributed to the behaviour and its execution?
6. **G6 — Learning and adaptation:** Did evidence reinforce or reject a
   mechanic or behaviour, and did that update change subsequent decisions?

Investigate significant failures and transitions using existing ABTI trace
evidence, pre/post screenshot assessments, and CPU, tactical LLM and strategic
LLM component effectiveness analysis. Distinguish observed weakness, confirmed
root cause, unresolved alternatives, and missing evidence. Treat temporal
association as non-causal unless the trace links the relevant behaviour,
execution and outcome. Do not recommend policy changes from a low score alone.

After each implementation and diagnostic iteration, compare the affected G1–G6
evidence and actionable findings with the baseline alongside normalized scores.
Record which group improved or regressed, whether evidence coverage changed,
and whether the matched score supports the expected gameplay effect. Capability
health or cleaner traces are supporting evidence; normalized gameplay score
remains the primary optimization objective.

### ABTI component effectiveness and outcome attribution

Use the existing ABTI analysis before drawing gameplay conclusions. For saved
artifacts, prefer `.venv/bin/python -m tools.abti.cli analyse <artifact-directory>`
so analysis does not rerun gameplay. Read `abti/benchmark-report.md`,
`abti/trace-analysis.md`, `abti/improvements.md`, `abti/abti-summary.md`, and the
machine-readable `abti/analysis.json`; inspect cited raw trace events and
`component_trace_windows` when the report identifies a weak pattern. The core
implementation is `tools/abti/effectiveness.py` and its report integration is in
`tools/abti/analysis.py`.

For CPU, tactical LLM and strategic LLM, follow the evidence chain separately:

1. Invocation and latency.
2. Output validity and recommendation acceptance or rejection.
3. Whether the component influenced a decision and changed the selected action.
4. Whether that decision maps to a confirmed physical execution and its outcome.
5. Whether an explicitly linked action trial or objective reward supports an
   effective, ineffective, erroneous or inconclusive classification.

Report invocation, validity, acceptance, influence, decision changes, execution
and outcome counts as distinct stages. A recommendation being accepted does not
prove it changed the action; a changed decision does not prove dispatch; dispatch
does not prove gameplay benefit. Distinguish execution ownership from component
influence using confirmed action feedback.

Use independent action-outcome assessments and evidence references from ABTI.
Classify outcomes as inconclusive when no linked trial, observed effect or reward
supports a conclusion. Treat explicit dispatch/planning errors and invalid,
stale, expired or inapplicable recommendations according to their recorded
evidence. A recommendation rejected by ordinary arbitration without an
independent outcome is not automatically ineffective. Do not infer policy quality
from acceptance rates or score movement alone.

For objective reward attribution, verify the reward event's eligibility and
explicit links to trial/execution IDs, then follow those IDs to the action,
feedback and observation that support the attribution. Report unattributed,
ambiguous or missing links as evidence gaps. Evaluator score deltas are
post-episode diagnostic evidence, isolated from gameplay; they are not a reward
attribution and do not establish that a particular component caused score
movement. Use objective progress only when ABTI's trace correlation supports it.

Turn findings into concrete, evidence-backed code recommendations. For each
material weak pattern, state the affected game and component, frequency, exact
artifact path and event/observation IDs or timestamps, gameplay consequence,
root cause or unresolved alternatives, and the smallest relevant source function
or module to change. Recommend a focused regression or deterministic replay and
specify a measurable acceptance condition, including comparable normalized-score
evaluation when the claim is gameplay improvement. Separate confirmed defects
from capability gaps, policy ineffectiveness and insufficient evidence. Do not
claim a code change will improve score until comparable benchmark evidence shows
the improvement.

Keep staged ABTI investigation read-only: its issue-register changes are
proposals. Do not edit the roadmap or issue register, alter gameplay code, or
start new gameplay as part of analysis unless separately authorized. If ABTI
coverage is limited, name the missing games, event links, screenshots or outcomes
and constrain recommendations to what the evidence supports.

When a saved ABTI analysis contains multiple independent functional findings,
delegate their root-cause investigations to parallel subagents when delegation
is available. Use the existing investigation workflow: give each investigator
a distinct G1–G6 finding, artifact paths and event/screenshot references, and
request confirmed facts, root cause or unresolved alternatives, affected code
boundary, and a focused validation condition. Keep investigation read-only and
avoid assigning the same finding to multiple investigators unless a deliberate
independent review is useful.

Consolidate the investigations before selecting corrections. Resolve duplicate
or dependent findings, distinguish confirmed causes from hypotheses, and rank
candidate corrections by expected normalized-score improvement across affected
games, frequency, evidence strength, generalization potential and regression
risk. State uncertainty where score impact cannot be estimated from available
evidence. Coordinate implementation assignments around non-overlapping files or
interfaces; agree shared interface changes before parallel edits, and serialize
work when changes would conflict. Integrate and review the combined changes as
one coherent experiment, then validate each root cause and compare gameplay
scores under matched conditions.

## 7. Iterate

After each diagnostic:

- Compare results against the baseline.
- Identify remaining defects and ineffective behaviours.
- Correct their root causes.
- Repeat focused validation.
- Retain promising changes for broader evaluation.
- Revise or revert ineffective experimental changes.

Use the best-performing validated implementation as the next baseline.

For a series of short, matched diagnostic iterations, keep one comparison table
with run ID, source/profile version, game, duration, seed, raw score, normalized
score, and concise G1-G6 status. Compare each patch to the original matched
baseline and the immediately preceding iteration; do not treat a passing test,
improved capability metric, or code change as a score gain. After each run,
read the G1-G6 effectiveness summary first, then inspect the referenced raw
events and screenshots for the highest-impact findings. Record the observed
score effect of each patch as improved, unchanged, regressed, or unresolved.

When changing executable behavior, create a new patch profile and advance
`DEFAULT_CURRENT_VERSION` to that profile. Keep prior profiles and benchmark
artifacts intact. The experiment report should identify the exact source
revision/profile used for every run so concurrent edits cannot be mistaken for
matched comparisons.

## 8. Confirm performance

After successful diagnostic validation, evaluate broader performance using:

- Four-game short regression tests.
- Standard four-game 300-second benchmarks.
- Repeated runs for promising improvements.
- Extended benchmarks for generalization.

Execute broader benchmarks within the owner's authorized scope.

Compare the aggregate only across matching game set, duration, seed, run count,
runtime, model and scoring protocol. If a result is noisy, repeat the same
conditions before accepting the change. Follow `AGENTS.md` and
`docs/benchmark-results.md` for standard 300-second records; preserve historical
version identities and obtain owner review for roadmap scope changes.

Accept performance improvements based on comparable scores, gameplay evidence and regression results.

ABTI root-cause recommendations are implementation-ready only when the
investigation cites an exact trace artifact and event/observation IDs, the
repository-relative source file and function (line range when available), a
focused regression test, and measurable acceptance criteria. For objective
learning, report G5 measurement/attribution separately from G6 update and later
decision influence. A later action change is not proof of learning causation;
consolidate G5/G6 recommendations when both depend on one upstream cause.

## 9. Development principles

- Prefer the simplest effective implementation.
- Preserve reliable continuous gameplay and action ownership.
- Give valid model recommendations meaningful execution influence.
- Base learning on observable objective progress.
- Establish the effectiveness of existing capabilities before introducing additional complexity.
- Maintain evaluator isolation.
- Keep changes within the assigned initiative.

## 10. Report results

Summarize:

- Hypothesis tested.
- Root cause identified.
- Corrections implemented.
- Baseline and resulting scores.
- Gameplay evidence.
- Remaining defects.
- Decision: retain, revise or revert.

Keep reporting concise and evidence-based. Center the report on the highest
expected normalized-score improvements, the corrections made, and the G1–G6
evidence that supports or limits each conclusion. Omit repetitive event detail
when exact trace references preserve the evidence.
