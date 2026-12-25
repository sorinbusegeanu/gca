---
name: gca-score-optimization
description: Maximize one selected game's benchmark score through evidence-based, iterative improvements to the general-purpose GCA agent.
---

# GCA Score Optimization

## Objective and invocation

Maximize the selected game's benchmark score through continuous, evidence-based
improvements to GCA's general-purpose gameplay capabilities. Preserve the
general-purpose architecture and the supplied benchmark identity.

At invocation, obtain or identify all three inputs:

1. The complete benchmark command.
2. The requested number of implementation iterations.
3. An optional benchmark repetition count.

Preserve every setting in the supplied command. Do not shorten it or change the
game, model, reasoning, duration, seed, cadence, runtime, debug mode or scoring
protocol. A supplied repetition count is the number of complete benchmark runs
per version, including the baseline; if omitted, use one. If the command itself
specifies repetitions, preserve those too and record the actual run count.
Benchmark repetitions are separate from implementation iterations. Every
completed repetition gets its own assessment. Do not add repetitions or
implementation iterations beyond the requested counts.

Maintain two recoverable references:

- **Current working**: the latest correction retained for continued development.
- **Best performing**: the highest-performing implementation supported by
  adequate comparable measurements.

Start with `.agents/skills/gca-score-optimization/references/abti-investigation.md`
for deterministic postmortem fields, statistical comparison semantics and
evidence limits. After every completed benchmark repetition, follow
[`references/gameplay-assessment.md`](references/gameplay-assessment.md) and
write `gameplay_assessment.md` into that run's artifact directory before making
the next implementation decision.

## Benchmark and improvement loop

### Baseline

1. Append the start timestamp, full command, requested implementation iterations
   and repetition count to `abti/YYYYMMDD_skillexecution.log`, using its existing
   structure.
2. Execute the complete benchmark command for the baseline and requested
   repetitions. Preserve settings and record the active source version, actual
   configuration, score and artifact path for each run.
3. After each run, produce or verify the existing deterministic postmortem, then
   complete its integrated gameplay assessment. Do not start a correction until
   all requested baseline repetitions have completed and been assessed.
4. Initialize current-working and best-performing references from the baseline
   measurements. If earlier results are considered, use them only when the
   existing comparison mechanism establishes matched benchmark conditions; keep
   the supplied run as the recorded baseline.

### Each implementation iteration

For each requested iteration:

1. Review the latest gameplay assessment, raw evidence and unresolved findings.
2. Rank actionable deficiencies by expected score impact, reachability, evidence
   strength, generality, implementation risk and prior outcomes. Select the
   largest missed scoring opportunity with a confirmed root cause. If none is
   actionable, record that the findings are exhausted and stop.
3. Trace the cause through relevant screenshots, observations, strategic prompts
   and responses, available scripts, CPU decisions, physical execution, reward
   measurements and source code. Keep hypotheses distinct from confirmed causes.
4. Implement one targeted, general-purpose correction. Preserve effective
   gameplay and avoid repeating a failed approach unless new evidence supports
   it.
5. Add and execute focused regression tests, then review the implementation.
   Use these supporting skills as the work warrants:
   `debugging-and-error-recovery`, `doubt-driven-development`,
   `test-driven-development`, `code-review-and-quality` and
   `performance-optimization`.
6. Increment the GCA version through the existing version mechanism. Do not
   rewrite historical version/profile records or benchmark results.
7. Execute the complete supplied benchmark command for the requested number of
   repetitions. After every completed run, generate `gameplay_assessment.md` and
   inspect the deterministic postmortem and raw evidence.
8. Verify whether the corrected capability ran, whether its intended behavior
   occurred and whether gameplay changed as expected. Assess functional
   correctness, gameplay effectiveness and statistical score evidence
   separately.
9. Compare candidate results with both current-working and best-performing
   references using the existing deterministic score comparison. Preserve the
   baseline and each run as independent evidence. Pool only runs with the same
   version and matched benchmark conditions.
10. Apply the retention policy below, record the result, then proceed from the
    latest retained current-working version to the next confirmed deficiency.

Do not treat the requested implementation count as a fixed number of edits when
findings are exhausted. Stop early and report why if no actionable confirmed
deficiency remains or required user input blocks further work. Otherwise,
complete all requested implementation iterations, including when score
comparisons are inconclusive.

## Comparison and retention policy

Preserve the existing `tools.gga_postmortem` statistical comparison mechanism
and its score-relevant benchmark identity checks. Use distinct current and best
reference reports and versions. The comparison uses individual normalized
evaluator scores per matching game and one-sided Welch tests; see
`references/abti-investigation.md` for exact behavior and CLI flags.

- **Statistically significant deterioration against either reference:** revert
  the candidate to the latest retained current-working implementation.
- **Adequately comparable results without significant deterioration:** retain
  the candidate as current working. Advance best performing only when adequate
  comparable measurements establish a new best.
- **Inconclusive comparison:** keep the result inconclusive. Provisionally
  retain a correction when tests establish functional correctness and the
  gameplay evidence shows that the correction was exercised and addressed the
  confirmed deficiency. Otherwise return to current working. Do not call a
  provisional correction a score improvement or advance best performing based
  on under-sampled evidence.

When a requested repetition count is available, complete those repetitions
before deciding. Do not invent extra repetitions. If results remain
inconclusive, continue with the next actionable deficiency from the retained
current-working implementation. Preserve any provisional candidate and its
artifacts so it remains recoverable.

Use the comparison interface, passing distinct references and candidate
repetitions:

```bash
.venv/bin/python -m tools.gga_postmortem <candidate-artifact-directory> \
  --candidate-version <candidate-version> \
  --reference-current <current-postmortem-or-artifact> \
  --reference-current-version <current-version> \
  --reference-best <best-postmortem-or-artifact> \
  --reference-best-version <best-version> \
  --candidate-repetition <additional-candidate-postmortem-or-artifact>
```

Repeat reference flags only to pool repetitions of the same reference version
under matching conditions. Repeat `--candidate-repetition` for additional runs
of the candidate version. Do not reinterpret the deterministic decision or
overwrite historical results.

## Execution log and completion report

Append to the existing `abti/YYYYMMDD_skillexecution.log`; preserve its structure
and prior content. Record the supplied command and requested counts, timestamps,
version, actual configuration and artifact path for every baseline and
candidate repetition. For every correction, record:

- Assessment findings, missed scoring opportunity and confirmed root cause.
- Implemented change, supporting skills, regression tests and review findings.
- Whether the changed capability was exercised and its functional and gameplay
  effects.
- Every run's raw and normalized score, plus current-working and best-performing
  comparison versions, counts, means, standard deviations, score differences,
  p-values and decisions when available.
- Retain, provisional-retain or revert decision, reference versions afterward,
  and unresolved findings.

At completion report the number of implemented corrections, verified gameplay
improvements, reverted corrections and benchmark runs; initial and final scores;
best observed score and best validated score; final retained and best-performing
versions; total execution time; and remaining actionable findings or blockers.
Use `N/A` for unavailable values. Distinguish observed high scores from
statistically validated best performance. Do not claim unvalidated score effects
as improvements.

Keep the existing benchmark runner, deterministic postmortem, statistical
comparison and version-management mechanisms. Do not change those mechanisms as
part of an optimization run unless the user explicitly requests it.
