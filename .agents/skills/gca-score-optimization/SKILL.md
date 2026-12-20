---
name: gca-score-optimization
description: Maximize GCA gameplay scores through end-to-end causal investigation, targeted corrections, controlled gameplay experiments and iterative validation.
---

# GCA score optimization

## Objective

Maximize normalized gameplay scores and generalization across unfamiliar games.

Prioritize corrections by expected score impact. Establish the gameplay effectiveness of existing capabilities before introducing additional complexity.

Maintain evaluator isolation and prefer the simplest effective implementation.

## 1. Establish the baseline

- Read `AGENTS.md`, `docs/benchmark-results.md` and relevant experiment records.
- Identify the current implementation and best comparable benchmark result.
- Inspect existing ABTI reports, raw traces, screenshots, model responses and relevant source code.
- Establish reproducible baseline conditions.

## 2. Investigate gameplay failures

Start from observed gameplay failures, ineffective behaviours, missed opportunities, consequential inactivity and insufficient objective progress.

Use the G1–G6 functional definitions in `docs/gca-architecture.md` and `docs/trace-analysis/ABTI.md`.

Trace failures backwards through the gameplay control loop:

- **G6 — Learning:** Did observed outcomes improve subsequent decisions?
- **G5 — Progress:** Was objective progress measured and attributed correctly?
- **G4 — Execution:** Did the intended behaviour reach physical execution?
- **G3 — Selection:** Was the most appropriate behaviour selected?
- **G2 — Perception:** Was the relevant game state understood correctly?
- **G1 — Objective:** Was the correct objective established?

Identify the earliest causal failure, its root cause and downstream consequences. Consolidate dependent findings into coherent corrections.

For CPU, tactical LLM and strategic LLM, establish:

1. Invocation and response latency.
2. Output correctness and appropriateness for the observed game state.
3. Influence on behaviour and action selection.
4. Confirmed physical execution.
5. Observed gameplay effect.
6. Objective progress and score contribution.

Inspect actual screenshots, raw model responses, candidate decisions and execution outcomes. Use explicit trace correlations to establish causality.

Distinguish confirmed defects, ineffective policies, unresolved hypotheses and evidence gaps.

Use `references/abti-investigation.md` for detailed investigation and attribution procedures.

## 3. Prioritize and coordinate corrections

Rank findings by expected normalized-score impact, frequency, evidence strength, generalization potential and regression risk.

For each correction, establish the observed failure, supporting evidence, root cause, affected implementation, proposed change and expected gameplay effect.

Delegate independent root-cause investigations to parallel subagents when available. Consolidate findings before implementation, coordinate shared interfaces and review integrated changes.

Prioritize upstream corrections that resolve multiple downstream failures.

## 4. Implement corrections

Implement targeted, game-independent corrections.

Reproduce suspected defects using recorded evidence, deterministic replay or focused regression fixtures.

Validate the affected implementation and its integration boundaries. Use independent review for significant design assumptions and correctness claims.

Select supporting skills as needed:

- `debugging-and-error-recovery`
- `doubt-driven-development`
- `test-driven-development`
- `code-review-and-quality`
- `performance-optimization`

Isolate meaningful changes per experiment. Combine corrections when they address a shared root cause. Compare the baseline with up to two alternatives for uncertain policy choices.

When executable behaviour changes, create a new patch profile and advance `DEFAULT_CURRENT_VERSION`. Preserve historical profiles and benchmark artifacts.

## 5. Validate through gameplay

Select one game relevant to the correction.

Use the official runtime, one worker and the shortest duration sufficient to exercise the affected gameplay loop. Start with 60 seconds and extend when necessary to observe strategic responses, execution, objective progress and adaptation.

```bash
.venv/bin/python -m tools.abti.cli benchmark \
  --games GAME_ID --duration DURATION --threads 1 --debug
```

Maintain comparable model, seed, runtime, duration, capability profile, game version, scoring protocol and artifact conditions.

Use ABTI debug mode by default to retain visual and functional evidence.

Validate the correction through its downstream effects across G1–G6. Assess actual gameplay effectiveness using screenshots, model outputs, confirmed actions and attributed outcomes.

Treat normalized evaluator score as the primary performance metric. Functional correctness and capability health provide supporting evidence.

## 6. Iterate until resolved

After each diagnostic:

- Compare gameplay outcomes and normalized scores against the original baseline and preceding iteration.
- Identify the highest-impact remaining gameplay failures.
- Investigate their complete causal chains.
- Correct root causes and validate downstream effects.
- Retain promising changes and revise or revert ineffective changes.

Continue investigating critical failures until their root causes are established, corrected and validated, or a concrete blocker prevents further progress.

Obtain missing evidence and resolve competing causal hypotheses through focused diagnostics.

Use the best-performing validated implementation as the next baseline.

### Script consolidation descriptions

When producing `script_consolidation.md`:

- Include a concise description for every assessed existing or newly generated
  script, derived from its actual ordered timed steps.
- Verify that descriptions preserve simultaneous keys, mouse buttons and target or
  position semantics, step ordering, and durations. Do not infer behavior from a
  script ID or observed outcome.
- Compare executable steps and applicability to identify duplicate behaviours;
  descriptions are a compact catalogue, not a substitute for step-level checks.
- Keep retained library descriptions synchronized with the executable steps.
- Runtime strategic prompts receive only `script_id` and `description`; keep the
  existing structured LLM response schema unchanged. Runtime derives descriptions
  for newly registered LLM scripts from their validated steps.

### Autonomous optimization loop

When invoked for self-optimization, continue iterating while actionable gameplay
issues or useful script candidates remain.

For each iteration:

1. Read per-run results, `postmortem.md` and `script_consolidation.md` for all
   five repetitions and every evaluated game. When reports combine runs, verify
   findings against the evidence and run IDs for each repetition.
2. Identify and prioritize:
   - Confirmed bugs.
   - Incorrect gameplay behaviours.
   - Strategic prompt weaknesses.
   - Useful, non-duplicate scripts recommended for retention.
3. Verify findings against source code and debug evidence.
4. Implement targeted corrections and evaluate eligible script library additions.

#### Autonomous script library improvement

- Read `script_consolidation.md` from all five evaluation repetitions.
- Identify recommended scripts with useful observed outcomes and potential
  generalisability.
- Validate candidates against the formal script schema, supported controls and
  `agents/_gcastarter/script_library.json`.
- Deduplicate candidates against existing scripts using their executable behavior
  and applicability, not just their identifiers.
- Maintain a concise `description` for every persistent script, including existing
  entries and newly retained candidates. Derive each description from the ordered
  timed steps; verify that it accurately states simultaneous inputs, mouse target
  or position behavior, and durations. Keep the description synchronized whenever
  executable steps change.
- Compare descriptions alongside normalized executable steps to identify duplicate
  behaviours. Descriptions support catalogue review but do not replace step-level
  validation or deduplication.
- In self-optimization mode, qualifying additions to the persistent script library
  are authorized. Preserve a restorable version snapshot before each change.
- Evaluate additions with `--fasteval5`, keeping model, prompt, games, duration,
  seed and other scoring conditions matched to the baseline.
- Retain additions that improve mean normalized score without an unacceptable
  per-game regression. Restore the prior library when additions fail to improve
  performance or introduce a regression.

#### Version and score tracking

Create and maintain `docs/fasteval5-results.md`. Append one row after every
evaluated version using this table:

| Iteration | Version | Change | Asteroid Capitalist avg. | Off Line avg. | Aggregate normalized avg. |
|---|---|---|---:|---:|---:|

Compute per-game raw-score and normalized-score means across all five runs. The
aggregate normalized average is the unweighted mean of the two game-level
normalized averages. Link each row to its run artifacts and preserve the exact
implementation, prompt configuration and script library associated with each
version in a restorable snapshot under its experiment artifacts. Do not rewrite
historical rows or version identities.

#### Five-iteration version analysis

After every five completed optimization iterations:

- Analyse score evolution across the five evaluated versions.
- Identify which changes improved or degraded performance and select the
  highest-scoring version using aggregate normalized average.
- If the latest version has not established a new best score within the window,
  restore the best-performing version's implementation, prompts and script
  library as the next baseline.
- Preserve monotonic version history: register the restored contents as a new
  patch version and retain all historical version identities and result rows.

#### Continuous optimization cycle

```text
Analyse post-mortem and script consolidation
    ↓
Fix issues / add useful scripts
    ↓
Increment version
    ↓
Run unit tests
    ↓
Run --fasteval5 --debug
    ↓
Record aggregated scores
    ↓
Every fifth iteration: version analysis and rollback if needed
    ↓
Repeat
```

Continue autonomously while confirmed fixable issues or useful script candidates
remain. Stop when neither remains, or when a concrete blocker requires human
intervention. Normalized gameplay score remains the primary optimization
criterion; functional improvements, script quality and regression tests support
the optimization process.

## 7. Confirm performance

After successful focused validation, perform broader evaluation within the authorized scope:

- Four-game short regression tests.
- Standard four-game 300-second benchmarks.
- Repeated matched runs when results are noisy.
- Extended benchmarks for generalization.

Accept gameplay improvements based on comparable normalized scores, observed gameplay effectiveness and regression results.

## 8. Report results

Maintain a concise comparison of diagnostic runs, including run ID, source revision, profile, game, duration, seed, raw score, normalized score and G1–G6 status.

Summarize confirmed root causes, implemented corrections, gameplay evidence, score changes, remaining failures and blockers.

Classify each correction as improved, unchanged, regressed or unresolved.

Keep implementation, benchmark execution and external mutations within the authorized scope.
