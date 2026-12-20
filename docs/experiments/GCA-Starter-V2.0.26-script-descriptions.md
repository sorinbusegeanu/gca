# GCA Starter V2.0.26 — Script descriptions

## Change

The standard JSON script library now includes a concise `description` for each
script. `ScriptLibrary` accepts optional description metadata and derives the
stored description from the normalized ordered input steps, correcting stale
text. LLM-generated scripts keep the existing strict response shape with only
`script_id` and `steps`; runtime registration derives their descriptions too.

Strategic prompts receive a compact catalogue containing only each `script_id`
and its step-derived `description`. CPU selection and execution continue to use
script IDs and executable steps.

Both strategic prompt variants now document this catalogue and unchanged response
contract. The score-optimization skill requires descriptions to be maintained,
checked against executable steps and used when identifying duplicate behaviours.

## Validation

- Regenerated descriptions for all 150 standard library scripts from their steps.
- Added tests for description derivation, stale-description correction and compact
  prompt contents.
- Focused tests pass; no gameplay benchmark was run.
