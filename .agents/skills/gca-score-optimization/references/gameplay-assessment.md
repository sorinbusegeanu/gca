# Integrated Gameplay Assessment

Produce an independent, evidence-based assessment after every completed
benchmark repetition, including baseline and candidate runs. Write
`gameplay_assessment.md` inside that benchmark artifact directory. Assess actual
gameplay and scoring effectiveness; do not treat the deterministic postmortem as
a causal assessment or quantitative counts as substitutes for inspecting
evidence.

## Evidence to inspect

Use the available evidence relevant to the selected game and findings:

- Game rules, controls, objectives, scoring mechanics, prerequisites and
  resource constraints.
- Deterministic postmortem Markdown and JSON.
- Actual gameplay screenshots, observation and execution traces.
- Strategic prompts and responses as sent and received, not summaries alone.
- Script definitions, CPU decisions, physical execution results and reward or
  score measurements.
- Relevant source code for suspected harness deficiencies.
- Previous assessments, unresolved findings and earlier correction outcomes.

Correlate observation, request, decision and execution IDs. Inspect raw evidence
where summaries omit context or links are ambiguous. State unavailable evidence
and the conclusions it prevents. Never infer unobserved behavior from a summary
field.

## Ten assessment areas

Assess every area in every report. For each, describe observed behavior, rate its
gameplay quality with evidence, and identify supported opportunities or explain
why no finding is available.

| Area | Assessment question |
| --- | --- |
| Objectives | What determines score, and which behaviors maximize it under the rules and constraints? |
| Strategy | What gameplay strategy is effective, and did the agent follow it? |
| Perception | Did the agent correctly understand the current visual gameplay state? |
| Strategic reasoning | Were actual LLM recommendations correct, relevant and effective for scoring? |
| CPU selection | Did the CPU select the most promising available scripts for the observed state? |
| Execution | Did executed actions achieve their intended objectives and produce the expected state change? |
| Reward | Did reward measurements or feedback favor behaviors that improve gameplay outcomes? |
| Adaptation | Did the agent respond effectively to failures, changed conditions and new opportunities? |
| Memory | Did it discover, retain and reuse successful strategies appropriately? |
| Opportunities | Which alternative decisions could plausibly produce a higher score? |

## Dynamic investigation questions

Generate game-specific questions during every assessment. Derive them from game
mechanics and constraints, observed successes and failures, missed scoring
opportunities, recurring patterns and unresolved prior findings. Investigate
each question until evidence supports a conclusion or a concrete evidence
limitation is documented.

Trace each missed opportunity through the relevant stages: perception, strategic
reasoning, CPU arbitration, execution, reward feedback, adaptation and memory.
Separate model reasoning deficiencies from harness defects. Do not blame model
reasoning when the harness did not deliver, select or execute the recommendation.
Use `debugging-and-error-recovery` for root-cause investigation and
`doubt-driven-development` to challenge assumptions. Use other supporting
skills when an implementation change is being considered.

## Reconstruct significant decisions

For each significant scoring decision, correlate the gameplay screenshot/state,
objective, prompt and response, available scripts, CPU choice, physical actions,
reward or score measurements, and resulting state. Record:

1. Actual gameplay state and relevant scoring objective.
2. Actual decision and observed outcome, with evidence references.
3. Expected effective decision and its justification from game rules and
   observed evidence.
4. Decision quality: **effective**, **partially effective**, **ineffective** or
   **uncertain**.
5. Deficiency and investigated root cause, marked **confirmed** or
   **hypothesis**.
6. Potential general-purpose correction and expected score impact, including
   uncertainty and implementation risk.

For strategic recommendations, inspect the exact request context and response.
Trace recommendations through registration, CPU selection, execution and
outcome. Inspect later requests to determine whether earlier results informed
subsequent recommendations. Inspect relevant implementation before identifying
a harness cause. Keep ambiguous associations and unverified causal claims
explicitly unresolved.

## Report contents

Write `gameplay_assessment.md` with these sections:

1. Independent understanding of game mechanics and scoring.
2. Expected effective gameplay strategy.
3. Assessment of all ten areas in the table above.
4. Dynamic investigation questions and evidence-supported findings, or specific
   evidence limitations.
5. Decision-quality analysis for significant reconstructed situations.
6. Successful gameplay behaviors to preserve.
7. Missed scoring opportunities.
8. Confirmed deficiencies and investigated root causes, separate from
   hypotheses.
9. Proposed corrections prioritized by expected score impact.
10. Unresolved questions and evidence limitations.

State overall gameplay quality and cite concrete artifact paths, trace IDs,
timestamps, screenshot/observation identifiers, request and execution IDs, and
source locations inline. Quantify evaluator scores, gameplay indicators, reward
and action outcomes when available; explain what each measurement establishes
and what it does not. Rank corrections by expected score contribution,
reachability, evidence strength and generality; include risk and uncertainty
where they affect the ranking.

## Interpretation limits

- Evaluator scores are benchmark scores. Gameplay score peaks and final OCR or
  state readings are separate observations and may differ from evaluator
  results.
- Invocation completion requires every known required step to be physically
  confirmed, or an explicitly verified terminal invocation event. `incomplete`
  means the trace does not establish completion.
- Proposed scripts and scripts confirmed by registration events are separate;
  a proposal does not prove registration.
- Repeated actions establish physical repetition, not effectiveness. Check
  indicator changes, lifecycle state, screenshots and failure messages.
- A message linked to multiple executions is ambiguous. Failure text and
  temporal proximity alone do not prove causation.
- Recommendation registration or physical execution does not prove gameplay
  benefit. Establish effects from correlated state changes and screenshots,
  then use comparable benchmark runs to assess score effects.
- Deterministic metrics locate evidence and measure recorded events; they do not
  independently establish qualitative effectiveness or causality.
