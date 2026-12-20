# Script Consolidation

## Candidate assessments

| Script ID | Decision | Observed outcome | Assessment | Confidence |
|-----------|----------|------------------|------------|------------|
| dive-away-while-firing-up-right | Do not retain | Input was physically confirmed, but the score stayed at $520 and before/during/after screenshots all show the completion screen; no useful gameplay effect is observable. | No distinct useful outcome is demonstrated during this execution. Transferability: WASD movement plus mouse aiming and firing are documented for asteroid_capitalist, but no useful effect was observed and other games may use different mechanics. Dependencies: Depends on Asteroid Capitalist movement, continuous left-button fire, and its mouse-aim convention. Mouse position [0.75,0.25] is screen-relative; gameplay was already complete. Existing equivalents: cpu-firekey-0354f8884c88. | High |
| retreat-and-fire-at-right-flank | Do not retain | Physical input was confirmed and the score increased from $80 to $180. Screenshots show active gameplay around the execution, but the score change cannot be attributed specifically to this short input interval. | The score increase is useful at the game level, but causal attribution to this candidate is unclear; its diagonal movement/aim combination is also specific to the tested game. Transferability: Low across different games: directional movement and firing could generalize in principle, but the observed benefit is not established and off_line has no firing mechanic. Dependencies: Depends on Asteroid Capitalist WASD movement and mouse aiming/firing; uses A with left fire at normalized position [0.83,0.35], so its trajectory and aim are screen/game-state sensitive. Existing equivalents: cpu-firekey-7c9a9c3eb7c3. | Medium |
| sustained-evasive-fire | Do not retain | One execution had confirmed physical input, but score remained $0 and screenshots show the title/instructions screen. A second listed execution was unconfirmed and supplies no outcome evidence. | The confirmed execution did not demonstrate useful gameplay progress; the unconfirmed repeat cannot support retention. Transferability: The movement-and-fire pattern is tied to Asteroid Capitalist controls and was not shown to transfer; off_line uses arrow steering and Space, not mouse fire. Dependencies: Depends on W+D movement and continuous left-button fire with mouse aim at [0.8,0.5]. The screenshot evidence places the game at its title screen, where gameplay action is not established. Existing equivalents: cpu-firekey-f07b0c543ea1. | High |
| sweep-up-fire-center-right | Do not retain | Physical input was confirmed and score rose from $420 to $440, but the before/during/after screenshots show $440 throughout; the score change is outside or not resolved within the visible interval, so the candidate's causal contribution is unclear. | A distinct useful outcome attributable to this execution is not demonstrated, and the action is game-specific. Transferability: Potentially resembles movement plus firing in other shooter games, but no cross-game benefit is evidenced; off_line does not use firing. Dependencies: Depends on Asteroid Capitalist W movement, continuous left-button fire, mouse aiming at [0.7,0.5], and active combat state; trajectory and aim depend on game state and screen-relative targeting. Existing equivalents: cpu-firekey-ac334dad7127. | Medium |

## Recommended scripts

No scripts recommended for retention.

```json
[]
```
