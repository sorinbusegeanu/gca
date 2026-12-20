# Script Consolidation

## Candidate assessments

| Script ID | Decision | Observed outcome | Assessment | Confidence |
|-----------|----------|------------------|------------|------------|
| move_down_only | Do not retain | Confirmed physical s input during active Asteroid Capitalist play; screenshots bracket the action, but the score remained $150. No specific useful gameplay effect is attributable to this brief action. | Input execution is confirmed, but the recorded interval does not demonstrate a distinct useful outcome. Its observed outcome is insufficient to justify a cross-game seed. Transferability: The directional key may be portable to games with compatible directional movement, but no useful outcome is demonstrated here or in the other supplied game. Dependencies: WASD movement controls; active gameplay state. No screen coordinate dependency. Existing equivalents: cpu-keys-0f4d0e7a1642, cpu-firekey-2d7ee03bc4b0. | High |
| move_left_only | Do not retain | Confirmed physical a input during active Asteroid Capitalist play; score remained $150 across the supplied before/during/after samples. | The input was confirmed, but no useful effect is distinguishable from ongoing gameplay and the score did not change in the sampled interval. Transferability: A directional key could apply in other games with compatible movement, but there is no demonstrated benefit in either supplied game's evidence. Dependencies: WASD movement controls; active gameplay state. No screen coordinate dependency. Existing equivalents: cpu-keys-38f430d16499, cpu-firekey-62b15370b4fc. | High |
| move_right_only | Do not retain | Confirmed physical d input during Asteroid Capitalist play. Score rose from $140 to $150 in the surrounding interval, but this increase is not causally attributable to the brief movement; the second listed execution failed verification. | Although one execution confirms physical input and nearby score gain, the score change is causally unclear and the repeated execution is unverified. It does not establish distinct useful value for retention. Transferability: Directional movement is potentially reusable in games with compatible controls, but the observed benefit is not established and no outcome is shown in OFF LINE. Dependencies: WASD movement controls; active Asteroid Capitalist gameplay. No screen coordinate dependency. Existing equivalents: cpu-keys-e0b0290de225, cpu-firekey-0498628ea3c9. | High |
| move_up_only | Do not retain | Confirmed physical w input during active Asteroid Capitalist play; score remained $150 across the supplied before/during/after samples. | Execution is confirmed, but the sampled outcome shows no distinct useful gameplay effect to support retention. Transferability: A directional key may transfer to games with compatible movement, but the evidence does not show a useful result in Asteroid Capitalist or OFF LINE. Dependencies: WASD movement controls; active gameplay state. No screen coordinate dependency. Existing equivalents: cpu-keys-67d2d00f306c, cpu-firekey-e50c283d3e6a. | High |

## Recommended scripts

No scripts recommended for retention.

```json
[]
```
