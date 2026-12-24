---
name: gca-score-optimization
description: Maximize one selected game's benchmark score through evidence-based, iterative improvements to the general-purpose GCA Starter agent.
---

# GCA Score Optimization

## Objective and scope

Maximize the selected game's benchmark score by improving gameplay effectiveness, scoring opportunity selection and decision quality. Preserve the general-purpose GCA architecture; use the selected game as the evaluation environment. Scores are the primary outcome. Traces, screenshots, tests, latency and capability evidence explain results but do not establish score improvement by themselves.

Keep the existing invocation: the user supplies a complete benchmark command, iteration count and any repetition count. Execute that complete command for every comparable run. Preserve all benchmark settings across iterations. Do not substitute a shortened command, alter the game or silently change model, reasoning, duration, seed, cadence or repetitions. The first completed run is the baseline even if it is a single repetition. Record its version, score and artifact immediately and initialize both references to it.

Maintain separate references:

- **Current working**: the most recent implementation retained after statistical comparison.
- **Best performing**: the highest scoring implementation supported by adequate comparable measurements, with its source/configuration and artifacts preserved for recovery.

Follow the user's requested iteration and repetition counts. If the existing comparison is inconclusive and the user requested repetitions, gather those matched runs before deciding. Do not invent extra iterations or repetitions. Preserve the existing deterministic postmortem generator, benchmark runner, score comparison and version retention mechanisms. Read [`references/abti-investigation.md`](references/abti-investigation.md) for report fields and comparison semantics.

## Mandatory supporting skills

Invoke [`gca-gameplay-assessment`](../gca-gameplay-assessment/SKILL.md) after **every completed benchmark**, including the baseline and each candidate repetition or iteration. It independently assesses gameplay and writes `gameplay_assessment.md` in that benchmark artifact directory. Reuse the latest completed assessment to choose the next improvement.

Use these supporting workflows throughout the loop as relevant:

- `debugging-and-error-recovery` to trace confirmed failures to root causes.
- `doubt-driven-development` to challenge evidence, assumptions and proposed corrections.
- `test-driven-development` to add and execute regression tests for confirmed defects and gameplay improvements.
- `code-review-and-quality` to review the change and prevent regressions.
- `performance-optimization` when runtime bottlenecks plausibly affect gameplay score.

## Iterative workflow

1. Append the execution start timestamp and complete user-supplied benchmark command to `abti/YYYYMMDD_skillexecution.log`. Run the complete command. Treat the first completed run as baseline; record version, score, benchmark configuration and artifact path. Do not start candidate implementation before this baseline exists.
2. Run the mandatory gameplay assessment on the completed run. Inspect its report together with deterministic postmortem evidence and relevant prior assessments.
3. Identify missed scoring opportunities and work backwards through the decision, observation, recommendation, CPU selection, action execution and outcome to the responsible deficiency. Confirm the root cause in traces and implementation. Keep hypotheses distinct from confirmed findings.
4. Rank actionable findings by expected benchmark score contribution, reachability, evidence strength, generalization, implementation risk and prior experiment results. Select the highest-impact confirmed cause. Preserve successful behaviours and reconsider approaches that previously failed.
5. Implement one focused, general-purpose improvement. Add and execute regression tests. Review the implementation. Increment GCA Starter using the repository's existing version mechanism. Do not claim gameplay impact before the matched benchmark.
6. Run the complete supplied benchmark command with the same settings, then run the mandatory gameplay assessment on its artifacts. Confirm whether the changed capability was exercised and compare qualitative gameplay, scores and relevant evidence against both references.
7. Use the existing deterministic postmortem statistical comparison and its decision. `revert` restores the latest retained current-working implementation; `retain` advances current working; `inconclusive` requires the matched repetitions specified by the user before a statistical decision. Advance best performing only when adequate matched measurements establish a new best. Preserve its recoverable source/configuration and artifacts.
8. Append the iteration outcome and retention decision to the execution log. Continue from current working until the requested iteration count is complete. If a confirmed issue cannot be acted on within scope, record the specific blocker and continue with the next actionable finding if the requested count permits.

Use the existing comparison interface, passing distinct current and best reports and versions; pool repetitions only for the same reference version and matched benchmark conditions:

```bash
.venv/bin/python -m tools.gga_postmortem <candidate-artifact-directory> \
  --candidate-version <candidate-version> \
  --reference-current <current-postmortem-or-artifact> \
  --reference-current-version <current-version> \
  --reference-best <best-postmortem-or-artifact> \
  --reference-best-version <best-version>
```

Repeat reference flags to pool same-version repetitions and use the existing `--candidate-repetition` option for additional candidate runs. Preserve the first run as baseline in every comparison and report. Do not reinterpret the deterministic decision or overwrite historical results.

## Execution log

Preserve the existing `abti/YYYYMMDD_skillexecution.log` file and reporting structure; append rather than replace. For each iteration record:

- Version, full benchmark configuration and artifact path.
- Gameplay assessment artifact path and principal findings.
- Scoring opportunities and selected improvement with expected score impact.
- Supporting skills used and confirmed root cause.
- Implemented correction and regression test results.
- Whether the correction was exercised, and observed gameplay improvement or deterioration.
- Benchmark score, baseline difference and existing statistical comparisons against current-working and best-performing references (versions, sample counts, means, standard deviations, score differences, p-values and decision).
- Retention or rollback decision, current-working and best-performing versions, and unresolved findings.

Record failed, incomplete and reverted iterations. Preserve the existing final execution summary, including initial and best validated scores, absolute and percentage improvement where calculable, final retained version, iteration count, elapsed time and remaining actionable gameplay issues. Do not estimate missing measurements or present unvalidated score effects as improvements.

## Assessment and evidence boundaries

The deterministic postmortem is an evidence index and measurement report, not a causal assessment. Correlate its IDs and artifact paths with raw traces, screenshots, actual strategic prompts and responses, scripts, CPU decisions, reward measurements and source. Investigate ambiguous links rather than inferring causality. Preserve missing evidence as a specific limitation. Keep assessment and diagnosis read-only until selecting an authorized code correction; do not alter benchmark runner, deterministic postmortem or version management mechanisms as part of this skill unless the user explicitly requests those changes.
