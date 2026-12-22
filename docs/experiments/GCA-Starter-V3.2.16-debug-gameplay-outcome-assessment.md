# GCA Starter V3.2.16 — Debug gameplay outcome assessment

## Change

When debug mode is enabled, GCA Starter now adds recent script invocation evidence to its existing strategic request. The evidence links the invocation and script ID to shared physical execution verification, pixel-change readings, source-correlated score changes, health/resource indicator changes, and before/after screenshot observation IDs already present in the request.

The response schema has an optional `execution_assessments` array. Each assessment contains a script ID, invocation ID, one of `effective`, `ineffective`, `neutral` or `uncertain`, a brief explanation, and supporting screenshot observation IDs. Runtime validation accepts an assessment only when the invocation, script and screenshots match the evidence submitted in that request. Accepted assessments are emitted through existing debug trace writers. They do not feed CPU learning, reward calculation, script selection, lifecycle recovery or strategic queue decisions.

The postmortem deduplicates repeated trace records by script invocation, reports assessed/executed coverage per game, counts and percentages by outcome, and effective/ineffective counts per script.

## Validation

Focused gameplay, postmortem, capability-health and version-registry suites pass (200 passed). `compileall` and `git diff --check` pass. No gameplay benchmark was run; gameplay score impact is unvalidated.
