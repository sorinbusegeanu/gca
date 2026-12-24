---
name: gca-gameplay-assessment
description: Independently assess completed GCA gameplay benchmarks, reconstruct decisions from evidence, and identify score-improving opportunities. Required by gca-score-optimization after every completed benchmark.
---

# GCA Gameplay Assessment

## Purpose

Produce an independent, evidence-based assessment of actual gameplay after each completed benchmark. Determine how gameplay could earn a higher score, investigate the decisions and implementation behind missed opportunities, and distinguish confirmed findings from hypotheses. This skill is mandatory within `gca-score-optimization`; it does not replace the benchmark runner, deterministic postmortem or score comparison.

Write `gameplay_assessment.md` in the benchmark artifact directory. Assess every completed run, including the baseline. Keep evidence references precise enough for another investigator to reproduce the finding. Use quantitative metrics to support qualitative conclusions, not as substitutes for them.

## Evidence collection

Inspect the available evidence relevant to the selected game and findings:

- Game rules, controls, objectives, scoring mechanics, prerequisites and resource constraints.
- Deterministic postmortem Markdown and JSON.
- Gameplay screenshots and execution/observation traces.
- Actual strategic LLM prompts and responses.
- Script definitions, CPU selection and decision evidence, physical executions and reward measurements.
- Relevant source code for any suspected harness deficiency.
- Previous gameplay assessments, optimization findings and outcomes of prior corrections.

Treat deterministic reports as evidence indexes. Correlate observation, request, decision and execution identifiers to establish what happened. Inspect raw evidence wherever a summary omits context or links are ambiguous. State which evidence is unavailable and how that limits a conclusion; do not infer behavior from an unobserved field.

## Framework assessment

Assess all ten areas below in every report. For each, describe observed behavior, rate its gameplay quality with evidence, and identify actionable opportunities or state why no supported finding is available.

| Area | Assessment question |
|---|---|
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

## Dynamic investigation and gameplay reconstruction

Generate game-specific questions during every assessment. Derive them from mechanics and constraints, observed successful and unsuccessful gameplay, recurring failures, missed scoring opportunities and unresolved prior findings. Investigate each question until evidence supports a conclusion or a concrete evidence limitation is documented. Use `debugging-and-error-recovery` for root-cause investigation, `doubt-driven-development` to challenge assumptions, and other relevant SDLC skills when an actionable implementation change is being considered.

Reconstruct significant situations by correlating the screenshot/state, objective, strategic prompt and response, available scripts, CPU choice, physical actions, reward/score measurements and resulting state. For each significant decision, record:

1. Actual gameplay state and relevant scoring objective.
2. Actual decision and observed outcome, with evidence references.
3. Expected effective decision and its justification from rules and evidence.
4. Decision quality: **effective**, **partially effective**, **ineffective** or **uncertain**.
5. Deficiency and investigated root cause, clearly marked **confirmed** or **hypothesis**.
6. Potential correction and expected score impact, including uncertainty.

Trace a missed opportunity through perception, strategic reasoning, CPU arbitration, execution, reward feedback, adaptation and memory as applicable. Investigate relevant implementation when evidence indicates a harness deficiency. Do not attribute an outcome to model reasoning when the harness did not deliver, select or execute the recommendation. Do not label correlation as cause.

## Report contents

Write `gameplay_assessment.md` with these sections:

1. Independent understanding of game mechanics and scoring.
2. Expected effective gameplay strategy.
3. Assessment of all ten framework areas.
4. Dynamic investigation questions and evidence-supported findings (or specific limitations).
5. Decision quality analysis for significant reconstructed situations.
6. Successful gameplay behaviors to preserve.
7. Missed scoring opportunities.
8. Confirmed deficiencies and investigated root causes, separate from hypotheses.
9. Proposed corrections ranked by expected score impact.
10. Unresolved questions and evidence limitations.

Use tables where they make decision reconstruction or prioritization clearer. Cite artifact paths, trace IDs, timestamps, screenshot identifiers and source locations inline. Quantify scores, reward and action outcomes where available, but explain what those measurements do and do not establish. Rank proposed corrections by expected score contribution, reachability, evidence strength and generality; include risk or uncertainty where it affects the ranking.

## Use in the optimization loop

Return the assessment to `gca-score-optimization`. Compare it with prior assessments to identify recurring causes, failed approaches and productive behaviors. Select the highest-impact actionable improvement supported by a confirmed root cause; preserve productive gameplay and avoid repeating unsuccessful approaches without new evidence. After a correction is benchmarked, verify whether the changed capability was exercised and assess its gameplay effect separately from functional test results and statistical score comparison.
