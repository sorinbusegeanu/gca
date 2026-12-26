# GCA Starter V3.5.11 — strategic gameplay measurements

## Scope

Move current score, objective-resource measurements, and visible gameplay
failure messages to the existing V6 strategic request. Preserve the V6 plan,
episode findings, indicator definitions, script recommendations, and strategic
request cadence. Keep PP-OCR available for instruction and lifecycle recognition.

## Changes

- Extend the strict V6 schema with nullable score and resource values and a
  bounded list of visible gameplay failure messages.
- Ask the strategic controller to read numeric and graphical indicators from
  the latest screenshot, use preceding screenshots for context, and associate
  values with indicator definitions.
- Queue valid LLM score and indicator values through existing source-correlated
  reward and objective-change handling. Null values do not replace valid score
  or resource baselines. Measurements use the latest screenshot attached to the
  request.
- Feed visible failure messages into the existing failure-event lifecycle.
- Disable PP-OCR score, health/resource, and gameplay-text result consumers in
  the active policy. Keep PP-OCR `ReadInstructions` and `StartRestart` active;
  the service option preserves the former measurement path for reactivation.

## Validation

Focused schema, measurement-provenance, missing-value, PP-OCR lifecycle, ABTI
capability-health, and version tests: passed (562). The retained V3.5.10
Blarglike trace was assessed with the new catalogue entry and correctly reports
`NOT_EXERCISED`: it predates this measurement event and has no matching evidence.

No gameplay benchmark has run. Gameplay score impact is unvalidated.
