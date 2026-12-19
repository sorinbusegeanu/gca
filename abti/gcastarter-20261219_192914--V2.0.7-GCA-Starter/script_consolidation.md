# Script Consolidation

**Human review:** No scripts from this run are retained. The three candidates below are assessments; none is a recommendation.

**Generation novelty:** The run generated seven scripts. Five Asteroid Capitalist scripts varied one-step movement-plus-fire actions by direction and aim point, resembling the CPU fire-and-move arm family. Two OFF LINE scripts tested Space-plus-idle and idle-only sequences, resembling existing start and idle behaviors. These were variations of seed behaviors rather than clearly new transferable action sequences.

## Candidate assessments

| Script ID | Decision | Observed outcome | Assessment | Confidence |
|-----------|----------|------------------|------------|------------|
| experiment-fire-strafe-right-mid | Do not retain | Score rose by 20 during the observed interval, but the change cannot be attributed to this brief execution. | Do not retain: the score change is inconclusive and an equivalent CPU fire-and-move script already exists. Transferability: Not established beyond games with simultaneous directional movement and mouse-aimed firing. Dependencies: Depends on Asteroid Capitalist controls, active combat, and a screen-relative aim position. Existing equivalents: cpu-firekey-0498628ea3c9. | Low |
| experiment-fire-strafe-right-cluster | Do not retain | Score remained at 360; no useful change was confirmed. | Do not retain: no observable useful outcome was found and an equivalent CPU fire-and-move script exists. Transferability: No positive transferability evidence from this execution. Dependencies: Requires compatible movement and mouse-fire controls; usefulness depends on target position and gameplay state. Existing equivalents: cpu-firekey-b820a9f33ca2. | Low |
| off-line-start-then-hold-center | Do not retain | Space starts or resumes OFF LINE, but the five-second idle portion had mixed score outcomes. | Do not retain: the start action is already represented by the generic start-space seed, while the idle hold has no consistent useful outcome. Transferability: The Space start behavior applies only where that documented control is used; the idle behavior is not shown to transfer. Dependencies: Depends on OFF LINE start/restart behavior and autonomous line gameplay during the idle interval. Existing equivalents: start-space. | Low |

## Recommended scripts

No scripts recommended for retention.

```json
[]
```
