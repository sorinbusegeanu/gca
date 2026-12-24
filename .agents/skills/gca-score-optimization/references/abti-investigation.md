# Deterministic postmortem investigation reference

Use the deterministic postmortem as the canonical report for each benchmark
artifact. The benchmark writes:

- `<artifact-directory>/postmortem/postmortem.md` — compact score and gameplay summary.
- `<artifact-directory>/postmortem/postmortem.json` — detailed, trace-correlated measurements and evidence references.

The JSON schema is version 5. Read both files for a selected game: Markdown is
the overview; JSON retains the per-episode detail needed to investigate a finding.
The report measures recorded evidence and does not establish causal explanations.

## Statistical version decision

The postmortem compares each candidate game against separately supplied
`current_working` and `best_performing` postmortems. It uses individual normalized
evaluator scores from matching game repetitions and runs SciPy's one-sided Welch
test with `alternative="less"` (candidate score below reference), `equal_var=False`
and threshold `0.05`.

| `score_comparison.decision` | Meaning and action |
|---|---|
| `revert` | At least one reference comparison has p-value below 0.05. Restore the latest retained current working implementation. |
| `retain` | Both references have enough comparable repetitions and neither comparison shows significant deterioration. Advance the current working reference. |
| `inconclusive` | One or more comparisons lack at least two finite repetitions for the same game on each side, or no comparable game exists. Collect additional matched repetitions and rerun the comparison before deciding. |

Each comparison records the reference role/version, candidate version, game,
reference and candidate repetition counts, means, sample standard deviations,
candidate-minus-reference score difference, p-value and per-comparison decision.
With adequate sample counts, an undefined p-value (for example, identical
zero-variance samples) does not establish deterioration and is retained as a
statistically inconclusive difference.
The aggregate decision reverts if either reference comparison detects significant
deterioration; it remains inconclusive if any reference is under-sampled and
neither comparison has already required a revert.

Keep paths to the current working and best-performing reports separate. Pass the
reference postmortem artifact directory or JSON file to the tool. Reference flags
and candidate-repetition flags may be repeated to pool runs of the same version:

```bash
.venv/bin/python -m tools.gga_postmortem <candidate-artifact-directory> \
  --candidate-version <candidate-version> \
  --reference-current <current-postmortem-or-artifact> \
  --reference-current-version <current-version> \
  --reference-best <best-postmortem-or-artifact> \
  --reference-best-version <best-version> \
  --candidate-repetition <additional-candidate-postmortem-or-artifact>
```

Preserve benchmark settings while collecting repetitions. After `retain`, update
the current working reference to the candidate; update the best-performing
reference only when it becomes the highest-performing implementation with
adequate comparable measurements. Always preserve that best implementation and
its artifacts for recovery. Subsequent iterations start from the latest retained
current working implementation.

## Measurements to use

| Report field | What to inspect |
|---|---|
| `games[].benchmark_score` | Repetition count and raw/normalized minimum, maximum, mean and standard deviation. Compare only matched benchmark conditions. |
| `episodes[].benchmark_score` | Timestamped evaluator score progression, final benchmark score, and separate peak/final gameplay score readings. |
| `episodes[].indicator_progression` | Initial, final, minimum and maximum valid score, health and resource readings; timestamped changes with observation and execution IDs. |
| `episodes[].start_restart_metrics`, `lifecycle_transitions` | Starts, restart/recovery attempts, confirmed or unconfirmed recovery and timestamped lifecycle changes. Use linked screenshots and observations to inspect transitions. |
| `episodes[].script_execution_metrics.scripts` | Per-script aggregate invocation, completed, failed, interrupted and incomplete counts; requested and confirmed steps/inputs; execution-duration summary. |
| `episodes[].script_execution_metrics.invocations` | Individual invocation IDs, status, step evidence, execution duration, before/after observations and associated indicator changes. Use these records to diagnose a per-script aggregate. |
| `episodes[].repeated_actions` | Consecutive repeated physically executed actions, including input controls, target coordinates, execution IDs, observations and elapsed time. Singleton actions are omitted. |
| `episodes[].ocr_messages` | Consolidated recognized messages, occurrence counts, timestamps and observation IDs. Inspect `associated_executions` and `association_status`; ambiguous or unassociated evidence must remain unresolved until the trace supports a stronger link. |
| `episodes[].strategic_metrics` | Submitted/completed/failed/pending requests; proposed, registered, recommended and executed scripts; recommendation execution percentage; source-observation/response/execution timing and request latency/interval distributions. |
| `episodes[].evidence_references` | Raw trace, screenshots keyed by observation ID, strategic prompts/responses keyed by request ID, and script definitions. Check each artifact's `available` value before relying on it. |

Unavailable numeric measurements are `null`; a measured zero is `0`. Do not replace
missing data with zero or infer an event from a count that lacks supporting IDs.

## Qualitative gameplay assessment

Before choosing a correction in each optimization iteration, create
`<benchmark-artifact-directory>/gameplay_assessment.md`. Use the deterministic
report to locate evidence; form conclusions by inspecting the actual evidence.
Cover each area below and state observed behaviour, quality, evidence and
improvement opportunities:

1. **Game understanding:** mechanics, rules, controls, objectives and scoring
   opportunities.
2. **Perception:** state recognition, OCR, object identification and spatial
   grounding.
3. **Strategic reasoning:** correctness, relevance and applicability of actual
   model responses.
4. **CPU decisions:** whether selected scripts fit the current gameplay state
   and objective.
5. **Execution:** correspondence between requested actions, confirmed physical
   inputs and subsequent outcomes.
6. **Adaptation:** response to failure, ineffective actions, changing states and
   new opportunities.
7. **Learning and memory:** discovery, retention and reuse of successful
   strategies.
8. **Score optimization:** productive behaviours, missed opportunities and
   supported explanations for limited score progression.

Inspect the exact request context and response for each strategic conclusion.
Trace recommendations through registration, CPU selection, execution and
observed outcomes. Inspect later requests to see whether prior results informed
subsequent recommendations. Separate model reasoning deficiencies from harness
defects. Label confirmed defects and hypotheses separately. If an artifact is
missing or a cause cannot be established, say so.

The assessment should state overall gameplay quality, successful behaviours,
missed scoring opportunities and prioritized improvement opportunities with
expected score impact. Cite concrete screenshot, observation, request,
execution and source references. Quantitative latency and counts support the
assessment but do not establish qualitative effectiveness or causality. Keep
this assessment separate from the deterministic postmortem and preserve it in
the benchmark artifact directory.

## Verify findings against raw evidence

1. Select the highest-impact score or gameplay issue in the Markdown overview and locate its episode in JSON.
2. Follow the invocation, execution, request and observation identifiers to the raw trace and referenced artifacts.
3. Inspect source screenshots around the observation timestamps. Compare the visible state with OCR text, detected indicators and target coordinates.
4. For strategic recommendations, inspect the matching prompt and response, registered script definition, arbitration event and physical execution evidence.
5. Check the current implementation before describing a root cause. Keep ambiguous associations and unavailable artifacts explicit; do not turn correlation into causation.
6. Write the required qualitative gameplay assessment before selecting a fix.
7. Prioritize a targeted, general-purpose correction by expected score impact,
   add a focused regression, then use the main skill's matched benchmark and
   retain/revert loop. After benchmarking, compare the new assessment with the
   reference assessment and record whether the observed gameplay changed as
   expected.

## Interpretation limits

- `evaluator.score` values are benchmark scores. Gameplay score peaks and final OCR/state readings are separate observations and may not match the evaluator.
- Invocation completion requires every known required step to be physically confirmed, or an explicitly verified terminal invocation event. `incomplete` means the trace does not establish completion.
- Proposed new scripts and scripts confirmed by registration events are separate counts. A proposal is not evidence of registration.
- Repeated actions establish physical repetition, not that the action was effective or ineffective. Check indicator changes, lifecycle state, screenshots and failure messages.
- A message linked to multiple executions is ambiguous. Failure text and temporal proximity alone do not prove that an execution caused the message.
- Recommendation registration or physical execution does not prove gameplay benefit. Establish effects from correlated state changes and screenshots, then validate score improvements with comparable runs.
