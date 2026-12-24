---
name: gca-score-optimization
description: Improve GCA Starter gameplay scores in one selected game through postmortem-driven, evidence-based iterations and matched benchmarks.
---

# GCA Score Optimization

## 1. Objective

Maximize the selected game's benchmark score through iterative, evidence-based improvements to the general-purpose GCA Starter agent.

Use benchmark scores as the primary optimization measure. Use postmortems, traces, screenshots, strategic responses and regression tests to identify opportunities and explain score changes.

## 2. Benchmark configuration

Use the complete benchmark command supplied by the user when invoking the skill.

Preserve its game, duration, model, reasoning, request frequency, seed, repetition count and other settings across comparable iterations.

Maintain two separate postmortem references:

- **Current working version:** the latest implementation retained after a completed comparison.
- **Best-performing version:** the implementation with the best comparable measured score, preserved for recovery.

The **first completed run of the supplied benchmark command is the baseline**. Record its version, score and artifact immediately, and initialize both current-working and best-performing references to that run. Do not require extra repetitions before establishing the baseline or replace it with an earlier run. If statistical comparison later needs more samples, collect matched repetitions under the same supplied settings while keeping the first run identified as the baseline. Keep each reference's version and postmortem artifact path in the execution log.

## 3. Supporting skills

Use the following existing skills selectively during each optimization iteration:

- `debugging-and-error-recovery`: investigate gameplay failures and establish root causes.
- `doubt-driven-development`: challenge assumptions, verify postmortem findings and evaluate proposed corrections.
- `test-driven-development`: implement focused regression tests for confirmed defects and gameplay improvements.
- `code-review-and-quality`: review the implementation and identify introduced defects.
- `performance-optimization`: investigate execution, perception and inference bottlenecks affecting gameplay scores.

The `gca-score-optimization` skill orchestrates these supporting workflows and governs benchmark configuration, score evaluation, iteration management and rollback.

## 4. Mandatory qualitative gameplay assessment

At the beginning of every optimization iteration, assess the latest benchmark
qualitatively before choosing a correction. Read the deterministic postmortem,
then use it as an evidence index to inspect actual screenshots, strategic
prompts and responses, script definitions, execution traces and relevant source
code. Do not infer gameplay quality or causes from summary metrics alone.

Assess all eight areas:

| Area | Required assessment |
|---|---|
| Game understanding | Understanding of mechanics, rules, controls, objectives and scoring opportunities. |
| Perception | Accuracy of gameplay state recognition, OCR, object identification and spatial grounding. |
| Strategic reasoning | Quality, correctness, relevance and applicability of actual LLM responses. |
| CPU decisions | Appropriateness and effectiveness of selected scripts in the observed gameplay context. |
| Execution | Correspondence between intended actions, physical execution and observed gameplay outcomes. |
| Adaptation | Response to failures, ineffective actions, changing conditions and new opportunities. |
| Learning and memory | Discovery, retention and reuse of successful gameplay strategies. |
| Score optimization | Productive behaviours, missed scoring opportunities and causes of limited score progression. |

For each area, describe observed behaviour, assess its quality and identify
evidence-supported improvement opportunities. Inspect actual strategic prompts
and responses to determine whether their context was sufficient, whether the
LLM interpreted gameplay correctly, whether recommendations served score
objectives, and whether they were registered, selected, executed and beneficial.
Check whether later responses use earlier outcomes. Distinguish model reasoning
deficiencies from harness defects.

Before selecting an improvement, write
`<benchmark-artifact-directory>/gameplay_assessment.md` containing:

- Overall gameplay quality.
- Findings for each of the eight areas.
- Successful behaviours and missed scoring opportunities.
- Confirmed defects and suspected issues, labelled separately.
- Supporting screenshot, request, execution and source references.
- Prioritized improvement opportunities with expected score impact.
- Evidence that is unavailable and causes that remain unresolved.

Treat latency, execution counts and other quantitative measurements as
supporting evidence for qualitative conclusions. Preserve the assessment with
the benchmark artifacts. Compare it with the next iteration's assessment and
record observed qualitative improvements or deterioration in the execution log.

## 5. Diagnose and prioritize

Read the latest and relevant historical postmortems for the selected game.

Use the deterministic postmortem's `score_comparison.decision` for version
retention. Generate the report with both references, for example:

```bash
.venv/bin/python -m tools.gga_postmortem <candidate-artifact-directory> \
  --candidate-version <candidate-version> \
  --reference-current <current-postmortem-or-artifact> \
  --reference-current-version <current-version> \
  --reference-best <best-postmortem-or-artifact> \
  --reference-best-version <best-version>
```

Repeat `--reference-current` or `--reference-best` to pool comparable
postmortems from additional repetitions of that same reference version. Use
`--candidate-repetition` for additional runs of the candidate version. Keep the
game, duration, model, reasoning, request frequency, seed and other benchmark
settings matched.

Treat the deterministic postmortem as an index and measurement report, not a
causal assessment. Use its event IDs, observation IDs, request IDs, execution IDs
and artifact paths to inspect the referenced raw traces, screenshots, strategic
prompt and response files, script definitions and current source. Establish the
observed behavior, then confirm or reject its cause in the implementation. Keep
ambiguous associations and unavailable evidence unresolved until raw artifacts or
source establish the link; do not treat a measured correlation as a root cause.
Use [`references/abti-investigation.md`](references/abti-investigation.md) for the
deterministic JSON and Markdown field guide and evidence interpretation limits.

Prioritize gameplay problems according to their expected score impact. Verify findings against current source code, execution traces, screenshots and strategic responses.

Focus on evidence-supported improvements to:

- Failure-driven action adaptation.
- Contextual instruction utilization.
- Spatial grounding and target selection.
- Gameplay outcome verification.
- Objective-driven planning.
- Execution fidelity.
- Strategic recommendation effectiveness.
- Retention of verified successful gameplay strategies.

Distinguish confirmed defects from postmortem hypotheses.

Treat latency, code correctness and diagnostic metrics as supporting evidence for gameplay improvement.

Preserve the general-purpose agent architecture. Use the selected game as the evaluation environment.

## 6. Implement and evaluate

For each iteration:

1. Read the deterministic postmortem and inspect raw gameplay evidence.
2. Complete and save `gameplay_assessment.md` for all eight qualitative areas.
3. Select the highest-priority actionable finding from the postmortem and qualitative assessment.
4. Investigate and confirm its cause using the relevant supporting skills.
5. Implement one targeted, general-purpose gameplay improvement.
6. Add and execute focused regression tests.
7. Review the implementation using `code-review-and-quality`.
8. Increment GCA Starter using the current versioning mechanism.
9. Execute the supplied benchmark command.
10. Read the resulting score, deterministic postmortem and raw gameplay evidence; create the next qualitative assessment.
11. Compare score and qualitative gameplay outcomes against both current working and best-performing references.
12. When `inconclusive`, collect additional matched repetitions for the under-sampled candidate or reference version and regenerate the comparison before deciding.
13. Follow the deterministic `score_comparison.decision`: `revert` restores the latest retained implementation because at least one reference comparison found significant deterioration; `retain` advances the current working reference; `inconclusive` requires additional comparable repetitions before deciding.
14. Retain a candidate only when neither the current working nor best-performing comparison establishes significant deterioration. Keep the best-performing version and its artifacts available even when the current working reference advances.
15. Update the best-performing reference only when adequate matched measurements establish a new highest-performing implementation. Start the next iteration from the latest retained current working implementation.

Preserve the source, prompt configuration and script library associated with each evaluated version so the best validated implementation can be restored accurately.

## 7. Execution log

Append results to `abti/YYYYMMDD_skillexecution.log`, using the execution date.

At the beginning of each skill execution, record:

- Start timestamp.
- Complete benchmark command.
- Initial baseline version and score.

For each iteration, append:

- Timestamp and iteration number.
- GCA Starter version.
- Selected postmortem finding.
- Qualitative assessment artifact path.
- Principal gameplay quality findings and identified scoring opportunities.
- Supporting skills used.
- Confirmed cause.
- Implemented correction.
- Expected gameplay benefit and observed qualitative improvement or deterioration.
- Regression test results.
- Benchmark score and difference from baseline.
- Statistical score comparison against both current working and best-performing references, including versions, repetition counts, means, standard deviations, score differences, p-values and the deterministic decision.
- Benchmark and postmortem artifact paths.
- Decision to retain or revert the change, with justification.
- Best validated version and score.

Record failed, incomplete and reverted iterations. Append entries as each iteration progresses, preserving previous entries.

At the end of the skill execution, record:

- Initial score.
- Best validated score.
- Total absolute and percentage score improvement, where applicable.
- Final retained version.
- Total iterations.
- Execution duration.
- Remaining actionable gameplay issues.

## 8. Iteration control

Evaluate each change independently.

Use previous execution logs and postmortems to identify recurring problems and prevent repeated unsuccessful experiments.

Base each new iteration on the latest retained current working implementation. Keep the best-performing implementation and its source/artifacts as a separate recovery reference.

Continue while evidence supports credible score-improvement opportunities. Stop when those opportunities are exhausted or further progress requires user input.

The optimization cycle is:

Read postmortem → investigate → prioritize → implement → test → review → benchmark → assess score → retain or revert → log → repeat.

Maintain the existing skill path and invocation name as the single authoritative version.
