# GCA Starter V3.3.28 — Capability-health failure-feedback evidence

## Change

The capability-health selector previously expected the retired strategic failure-assessment event. It now counts OCR gameplay-text observations as opportunities and applied `gcastarter.cpu_failure_feedback` penalties as successful runtime output.

## Validation

- Capability-health and version tests: **57 passed**.
- Retained V3.3.27 Cavebots trace: **154** OCR failure-feedback opportunities, **154** applied-feedback activations, **18** penalty outputs; capability status **PASS**.
- Four-game 100-second run `v3328-20261223_060316-gcastarter`: complete, 4/4 scores, postmortem complete.

| Game | Raw | Normalized |
|---|---:|---:|
| Asteroid Capitalist | 200 | 0.034722 |
| Blarglike | 2 | 0.001110 |
| Cavebots | 99 | 0.165000 |
| Off Line | 30 | 0.038412 |
| **Aggregate** | — | **0.059811** |

The change only corrects capability evidence selectors; it does not alter gameplay decisions. Score impact is not expected. Artifacts: `data/experiments/v3328-20261223_060316-gcastarter/` and `abti/v3328-20261223_060316-gcastarter/`.
