# GCA Starter V3.3.24 — Preserve valid script ID collisions

## Evidence

The V3.3.23 Cavebots trace recorded repeated strategic script validation failures because the model reused IDs already assigned to different executable definitions. V3.3.24 leaves the original entry untouched and registers each valid changed definition under a deterministic content-derived ID. Exact replays still resolve to the original script.

## Validation

- Focused gameplay-script and version-registry tests: **180 passed**.
- Run `v3324-20261223_050138-gcastarter`: complete, postmortem complete.

| Game | Raw | Normalized |
|---|---:|---:|
| Asteroid Capitalist | 390 | 0.067708 |
| Blarglike | 2 | 0.001110 |
| Cavebots | 99 | 0.165000 |
| Off Line | 44 | 0.056338 |
| **Aggregate** | — | **0.072539** |

The run trace recorded 26 ID remappings and 48 registered Cavebots scripts, with 11 script arbitration events selecting remapped strategic scripts. Cavebots remained at raw 99, equal to the preceding V3.3.23 run. The aggregate was 0.004074 below V3.3.23 (0.076613), driven by lower scores in Asteroid Capitalist and Off Line. This one-run result neither shows a score improvement nor establishes that remapping caused a score regression; it confirms that otherwise-valid proposals survived validation and entered arbitration.

## Decision

Keep the collision-safe registration behavior because it preserves valid proposals without overwriting persistent scripts. Treat score impact as unproven and continue evaluating gameplay feedback defects separately.
