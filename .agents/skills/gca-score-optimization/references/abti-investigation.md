# Deterministic postmortem investigation reference

Use the deterministic postmortem as the canonical report for each benchmark
artifact. The benchmark writes:

- `<artifact-directory>/postmortem/postmortem.md` — compact score and gameplay summary.
- `<artifact-directory>/postmortem/postmortem.json` — detailed, trace-correlated measurements and evidence references.

The JSON schema is version 4. Read both files for a selected game: Markdown is
the overview; JSON retains the per-episode detail needed to investigate a finding.
The report measures recorded evidence and does not establish causal explanations.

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

## Verify findings against raw evidence

1. Select the highest-impact score or gameplay issue in the Markdown overview and locate its episode in JSON.
2. Follow the invocation, execution, request and observation identifiers to the raw trace and referenced artifacts.
3. Inspect source screenshots around the observation timestamps. Compare the visible state with OCR text, detected indicators and target coordinates.
4. For strategic recommendations, inspect the matching prompt and response, registered script definition, arbitration event and physical execution evidence.
5. Check the current implementation before describing a root cause. Keep ambiguous associations and unavailable artifacts explicit; do not turn correlation into causation.
6. Prioritize a targeted, general-purpose correction by expected score impact, add a focused regression, then use the main skill's matched benchmark and retain/revert loop.

## Interpretation limits

- `evaluator.score` values are benchmark scores. Gameplay score peaks and final OCR/state readings are separate observations and may not match the evaluator.
- Invocation completion requires every known required step to be physically confirmed, or an explicitly verified terminal invocation event. `incomplete` means the trace does not establish completion.
- Proposed new scripts and scripts confirmed by registration events are separate counts. A proposal is not evidence of registration.
- Repeated actions establish physical repetition, not that the action was effective or ineffective. Check indicator changes, lifecycle state, screenshots and failure messages.
- A message linked to multiple executions is ambiguous. Failure text and temporal proximity alone do not prove that an execution caused the message.
- Recommendation registration or physical execution does not prove gameplay benefit. Establish effects from correlated state changes and screenshots, then validate score improvements with comparable runs.
