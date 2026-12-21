# GCA Starter V2.7.1 — Start_Restart owns lifecycle recovery

## Changes

- Removed NotebookExplorer's opener sequence, opener state, and visual-stability mode. It now feeds every observation into visual/reward feedback and uses its normal arm selector immediately, including on stable screenshots.
- Removed opener-specific action suppression, script IDs, sources, and arbitration from the V2 execution path. CPU proposals use the ordinary gameplay script registration and execution path.
- Start_Restart remains the independent owner of start/restart detection, recovery candidate selection, and lifecycle input arbitration.

## Validation

Focused CPU, V2 policy, and Start_Restart regression suites pass. No gameplay evaluation or benchmark was run; gameplay impact is unvalidated.
