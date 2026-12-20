---
name: gca-score-optimization
description: Improve GCA Starter V2 gameplay scores through evidence-based post-mortem analysis, script consolidation, targeted corrections and matched FastEval3 iterations.
---

# GCA Starter V2 score optimization

## Objective and scope

Maximize average normalized scores for GCA Starter V2 on Asteroid Capitalist and
Off Line while preserving the simple V2 architecture:

- The CPU executes timed scripts from its persistent library and continues its
  existing adaptive selection.
- The strategic LLM analyses gameplay asynchronously and recommends existing
  scripts or proposes new scripts.
- The CPU validates and executes scripts, and records their effectiveness.

Use gameplay scores as the primary optimization measure. Use traces, screenshots,
model responses, script outcomes and regression tests to explain score changes and
find actionable defects. Do not use the legacy G1-G6 investigation model, tactical
LLM assessment, ABTI benchmark workflow or broad benchmark requirements in this
V2 fast optimization loop.

## 1. Establish the current comparison point

Start from the active GCA Starter version and the available working tree. Do not
require a clean checkout, restore an older version, or create an isolated checkout
just to begin optimization. Do not block work because the current version differs
from an older skill example or because the working tree contains changes. Use the
latest comparable completed evaluation when available; otherwise evaluate the
current implementation and record its actual version, source state and settings.
Treat historical evaluations with different models or configurations as context,
not direct score comparisons.

Read results and the available `postmortem.md` and `script_consolidation.md`
reports for both games. Inspect linked raw traces, screenshots, strategic requests
and responses when a finding could affect implementation or script retention.
Proceed with confirmed fixes and supported library improvements using available
evidence; a missing or failed new baseline does not prohibit independent work.

Review the `Strategic LLM Memory` chapter for every game and repetition. Compare its
claims with that repetition's raw strategic requests, responses, submitted history,
screenshots and later recommendations; identify recurring weaknesses across all
three repetitions rather than acting on one isolated model-review claim.

Keep these conditions fixed across directly comparable iterations:

- Model and provider.
- Reasoning effort.
- Strategic prompt variant (`v1` or `v2`).
- LLM request interval.
- Games, duration, seed, repetition count and score protocol.

Record the effective settings from the run configuration, not only the CLI flags.
The usual FastEval3 run uses 100 seconds per game, seed 67 and three repetitions.
Use the same chosen settings for subsequent comparable versions when practical.
If settings differ, record the difference and interpret the score comparison
accordingly; do not block an evaluation or correction over configuration drift.

## 2. Diagnose and prioritize

Prioritize confirmed causes of poor scores and concrete opportunities shown by the
evidence:

- Delayed or failed start and restart behaviour.
- Repeated scripts without visible effect, unproductive inactivity or missed
  opportunities.
- Strategic recommendations that are irrelevant, redundant or not executed.
- Mismatch between requested and physically executed script steps.
- Excessive request latency, failures or oversized responses.
- Strategic memory that repeats stale beliefs, misreads pixel change as success,
  loses supported discoveries, or fails to update after new screenshot and action
  evidence. Separate findings supported by raw evidence from post-mortem hypotheses.
- Useful, generalizable scripts absent from the persistent library.

Change findings instructions, memory retention or word limits only when recurring
evidence shows a correctable weakness. Preserve prior supported discoveries while
correcting claims contradicted by current observations, and evaluate prompt changes
through the same score-based FastEval3 version selection as code changes.

For each proposed correction, identify the evidence, affected code or library
entry, expected gameplay effect and regression risk. Separate confirmed causes from
hypotheses. Check current source and all relevant repetitions before changing
shared behaviour. Prefer a small general correction over a game-specific script or
hardcoded strategy.

Apply relevant supporting workflows when useful:

- `debugging-and-error-recovery`
- `doubt-driven-development`
- `test-driven-development`
- `code-review-and-quality`
- `performance-optimization`

## 3. Improve the persistent script library

Read `script_consolidation.md` from each of the three repetitions and both games.
Use observed outcomes and actual execution traces to assess recommended scripts.
The report is advisory evidence, and the recommendation list may be empty.

For each candidate:

1. Validate it with the formal V2 script schema and supported controls.
2. Compare its ordered executable steps and applicability with
   `agents/_gcastarter/script_library.json` to detect duplicate behaviour.
3. Retain only scripts with a useful observed outcome and plausible
   generalisability. Preserve the evidence and explain why the behaviour may
   transfer.
4. Keep its `description` concise and faithful to the timed steps. Include
   simultaneous inputs, targets or position changes, ordering and durations as
   applicable. Do not infer the description from the ID or outcome.
5. Preserve the prior library so an unsuccessful addition can be reverted.

Autonomous additions and retention are authorized during self-optimization.
Evaluate changed libraries with a complete matched FastEval3. Keep additions when
they improve aggregate normalized score without an unacceptable per-game
regression; otherwise restore the previous library. Do not update the library from
recommendations alone when the execution evidence does not support them.

### Script consolidation report format

Keep `script_consolidation.md` concise and consistent with the V2 prompt's compact
catalogue (`script_id: compact timed actions`). Include a table with script ID,
observed outcome, reason for retention and confidence (`High`, `Medium` or `Low`).
The `Recommended scripts` section must contain complete JSON definitions, including
`script_id`, accurate `description` and executable `steps`. It may be empty. Never
include a script in that section if the report rejects it or its evidence does not
support retention.

## 4. Implement and version a correction

Make targeted changes, add focused deterministic regression tests, and run the
affected tests before gameplay evaluation. Preserve the CPU execution and
selection mechanisms unless evidence establishes a defect in them.

Increment GCA Starter using its current versioning mechanism. Inspect
`tools/gcastarter.py` and the current V2.0.x experiment conventions; update the
Starter version and benchmark label, `docs/roadmap.md`, and the corresponding
experiment record. Do not use the legacy `DEFAULT_CURRENT_VERSION` mechanism.
Preserve historical source, prompts, library snapshots, run artifacts and result
rows. Retain enough versioned files to restore the exact implementation, prompt
configuration and script library for every evaluated version.

## 5. Run FastEval3

Use the currently configured evaluation profile for the active version. The
following is the present Qwen4 FastEval3 profile; update it when the project owner
changes the intended optimization configuration:

```bash
.venv/bin/python -m tools.gcastarter \
  --fasteval3 --debug --qwen4 --reasoning off \
  --strategic-prompt v2 \
  --wait-llm-call 10 --llm-freq 6 --sample-freq 0.6 \
  --max-scripts 10 --max-words 50
```

Keep these options for comparable runs unless the project owner or active
experiment changes them. Record the effective command with each evaluation.

FastEval3 is complete only when all three repetitions finish successfully for both
games and every expected score is present. If any run or score is missing, mark
the evaluation failed or incomplete; do not calculate or publish an average and do
not count it toward the five-iteration rollback window. Preserve partial artifacts
for diagnosis.

For a complete evaluation, calculate each game's mean raw and normalized score
across its three runs. Calculate aggregate normalized average as the unweighted mean
of the two game-level normalized averages. Review every repetition's post-mortem
and consolidation report, including every `Strategic LLM Memory` chapter. Check
memory-analysis examples against raw prompts, responses, screenshots and execution
history before treating them as confirmed.

## 6. Track versions and scores

Maintain `docs/fasteval3-results.md`. Append exactly one row after each complete
FastEval3 version:

| Iteration | Version | Change | Asteroid Capitalist avg. | Off Line avg. | Aggregate normalized avg. |
|---|---|---|---:|---:|---:|

Record per-game raw and normalized averages in the row or linked run report. Link
to the complete run artifacts and the restorable snapshot containing the exact
source revision, strategic prompt settings and script library. Never rewrite old
rows or label results from an incomplete evaluation as averages.

## 7. Review every five completed iterations

After every five complete, counted FastEval3 versions:

- Compare score evolution and per-game regressions across the five versions.
- Identify which changes improved or degraded aggregate and individual game
  scores.
- Select the highest-scoring version in the window by aggregate normalized
  average.
- If the latest version did not establish a new best, restore the best version's
  source, prompt configuration and script library together as the next baseline.
- Preserve monotonic version history: register restored contents as a new patch
  version and keep every prior version and result row.

Failed or incomplete runs do not advance the five-version window.

## 8. Repeat and report

Continue while confirmed fixable issues or evidence-supported useful script
candidates remain. Each iteration follows:

```text
Read all three-run reports and evidence
    -> verify causes and script candidates
    -> implement targeted fix or library change
    -> increment the GCA Starter version
    -> run focused tests
    -> run matched FastEval3 with debug evidence
    -> record results only if all repetitions completed
    -> every fifth complete version, compare and restore the best when needed
```

Continue useful investigation and implementation when a benchmark is unavailable or
fails. Report that evaluation as unavailable or incomplete and never invent or
publish an average without all required scores. Stop when no actionable issue or
useful candidate remains, or when an external action genuinely requires owner input.
Report the comparison point and new average scores, settings,
completion status, confirmed causes, changes, per-game effects, library additions
or rejections, recurring strategic-memory weaknesses and whether useful knowledge
was retained, remaining problems and artifact paths. Distinguish code/test
correctness from experimentally demonstrated score improvement.
