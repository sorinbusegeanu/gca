# Script Consolidation

## Candidate assessments

| Script ID | Decision | Observed outcome | Assessment | Confidence |
|-----------|----------|------------------|------------|------------|
| evasive-fire-sweep | Do not retain | Physical input was confirmed in repeated executions. Score changes occurred during the episode, including $400 to $420 and $130 to $140 near executions, but most sampled execution windows showed no score change; broader gameplay and concurrent actions make attribution to this script unclear. Screenshots show active combat in some windows and a reward/title screen in later ones. | The execution evidence does not establish a distinct useful outcome caused by this sequence, and comparable fire-and-movement inputs already exist in the starter library. Transferability: Limited evidence for cross-game usefulness: alternating lateral movement while firing could apply to games with simultaneous directional movement and continuous shooting, but supplied controls only confirm those mechanics for asteroid_capitalist. Dependencies: Requires active gameplay, WASD lateral movement, and left-button continuous firing; it also uses fixed normalized aim positions [0.25,0.5] and [0.75,0.5], whose usefulness depends on target positions and screen layout. Existing equivalents: cpu-firekey-62b15370b4fc, cpu-firekey-ef90c9b33ef4. | Low |

## Recommended scripts

No scripts recommended for retention.

```json
[]
```
