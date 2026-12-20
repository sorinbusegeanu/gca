# GCA Starter V2.0.30 — Script consolidation descriptions

## Change

Fixed post-run consolidation for the persistent V2 script library. The shared
script schema accepts its optional `description` field, and consolidation
revalidates executable steps and derives the canonical description rather than
trusting stale metadata. The seed comparison now includes the complete shared
lifecycle script set as well as gameplay scripts derived from NotebookExplorer.
Loaded library entries are returned in stable `script_id` order.

## Validation

Regression coverage verifies description acceptance and regeneration, exact seed
library agreement and post-mortem consolidation. No gameplay benchmark was run.
