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

Establish the best comparable completed benchmark as the baseline. Execute the supplied command to establish a baseline when comparable results are unavailable.

## 3. Supporting skills

Use the following existing skills selectively during each optimization iteration:

- `debugging-and-error-recovery`: investigate gameplay failures and establish root causes.
- `doubt-driven-development`: challenge assumptions, verify postmortem findings and evaluate proposed corrections.
- `test-driven-development`: implement focused regression tests for confirmed defects and gameplay improvements.
- `code-review-and-quality`: review the implementation and identify introduced defects.
- `performance-optimization`: investigate execution, perception and inference bottlenecks affecting gameplay scores.

The `gca-score-optimization` skill orchestrates these supporting workflows and governs benchmark configuration, score evaluation, iteration management and rollback.

## 4. Diagnose and prioritize

Read the latest and relevant historical postmortems for the selected game.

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

## 5. Implement and evaluate

For each iteration:

1. Select the highest-priority actionable postmortem finding.
2. Investigate and confirm its cause using the relevant supporting skills.
3. Implement one targeted, general-purpose gameplay improvement.
4. Add and execute focused regression tests.
5. Review the implementation using `code-review-and-quality`.
6. Increment GCA Starter using the current versioning mechanism.
7. Execute the supplied benchmark command.
8. Read the resulting benchmark scores and postmortem.
9. Compare the score and gameplay evidence against the best validated baseline.
10. Confirm promising improvements through an additional matched run.
11. Retain demonstrated improvements and restore the best validated implementation when a change fails to improve gameplay.

Preserve the source, prompt configuration and script library associated with each evaluated version so the best validated implementation can be restored accurately.

## 6. Execution log

Append results to `abti/YYYYMMDD_skillexecution.log`, using the execution date.

At the beginning of each skill execution, record:

- Start timestamp.
- Complete benchmark command.
- Initial baseline version and score.

For each iteration, append:

- Timestamp and iteration number.
- GCA Starter version.
- Selected postmortem finding.
- Supporting skills used.
- Confirmed cause.
- Implemented correction.
- Regression test results.
- Benchmark score and difference from baseline.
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

## 7. Iteration control

Evaluate each change independently.

Use previous execution logs and postmortems to identify recurring problems and prevent repeated unsuccessful experiments.

Base each new iteration on the best validated implementation.

Continue while evidence supports credible score-improvement opportunities. Stop when those opportunities are exhausted or further progress requires user input.

The optimization cycle is:

Read postmortem → investigate → prioritize → implement → test → review → benchmark → assess score → retain or revert → log → repeat.

Maintain the existing skill path and invocation name as the single authoritative version.
