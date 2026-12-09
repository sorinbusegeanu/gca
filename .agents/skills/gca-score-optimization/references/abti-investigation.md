# ABTI investigation reference

## Evidence sources

For existing benchmark artifacts, regenerate ABTI analysis when necessary:

```bash
.venv/bin/python -m tools.abti.cli analyse <artifact-directory>
```

| Artifact | Evidence |
|---|---|
| `abti/benchmark-report.md` | Scores and benchmark conditions |
| `abti/abti-summary.md` | G1–G6 effectiveness |
| `abti/trace-analysis.md` | Chronological functional and component analysis |
| `abti/improvements.md` | Findings and proposed corrections |
| `abti/analysis.json` | Structured findings and evidence references |
| Raw JSONL traces | Observations, model requests, responses, decisions and outcomes |
| Screenshots | Independent visual assessment |

Use `component_trace_windows` and referenced event identifiers to locate raw evidence.

ABTI implementation: `tools/abti/effectiveness.py` and `tools/abti/analysis.py`.

Functional definitions: `docs/gca-architecture.md` and `docs/trace-analysis/ABTI.md`.

## Component effectiveness

Keep invocation, latency, validity, acceptance, influence, decision changes, physical execution and outcome counts separate.

Assess raw model responses against the original screenshot, objective, available controls and game state. For rejected recommendations, assess the rejection reason and the selected alternative.

Distinguish execution ownership from decision influence using confirmed action feedback.

Classify outcomes using linked evidence:

- **Effective:** Execution produced a beneficial gameplay effect.
- **Ineffective:** Execution failed to achieve its intended effect.
- **Erroneous:** Output, planning or execution was demonstrably incorrect.
- **Inconclusive:** Available evidence is insufficient to establish effectiveness.

## Evidence correlation

Follow observation, request, candidate, trial and execution identifiers across trace events.

Compare pre-action and post-action screenshots with perception results, model recommendations, arbitration and confirmed physical inputs.

Account for elapsed time, autonomous game changes and intervening actions when establishing causality.

For each confirmed finding, retain the artifact path, event identifiers or timestamps, affected source function, gameplay consequence and supporting validation evidence.

## Objective progress and learning

Verify the complete attribution chain:

Indicator discovery → measurement eligibility → valid measurement → observed change → reward → trial/execution attribution → learning update → subsequent decision influence.

Verify reward eligibility and explicit links to trial and execution identifiers.

Assess G5 measurement and attribution separately from G6 learning updates and subsequent decision influence.

Classify missing or ambiguous links as evidence gaps. Establish learning causality through evidence connecting the update to subsequent decisions.

Use evaluator score deltas as post-episode performance evidence. Establish individual component contribution through linked gameplay outcomes or controlled comparisons.
