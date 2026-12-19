# Script Consolidation

## Candidate assessments

| Script ID | Decision | Observed outcome | Assessment | Confidence |
|-----------|----------|------------------|------------|------------|
| kite-fire-aim-left | Do not retain | Three confirmed physical executions coincided with score increases (330→360, 490→530, 20→40), but the score gains are not attributable to this short action amid continuing gameplay and repeated firing; screenshots show active combat/projectiles, not a distinct causal effect. | Evidence shows the intended inputs occurred, but does not establish a distinct useful outcome from this candidate. Its action pattern is already represented by persistent fire-key scripts, with no demonstrated advantage over those seeds. Transferability: Potentially limited to games where a directional key steers while mouse-left fires; that combined control pattern and aiming relationship are game-specific, so cross-game usefulness is unproven. Dependencies: Requires asteroid_capitalist-style WASD steering and continuous left-click firing. Aims at normalized x=0.25, y=0.5 and moves right with D; depends on active gameplay and target positions. Existing equivalents: cpu-firekey-3a845853297f. | Medium |
| kite-fire-aim-right | Do not retain | Two confirmed physical executions showed no score change (20→20 and 390→390); associated frames show combat continuing, with no distinct visible benefit. Other listed attempts had no confirmed execution and do not count as evidence. | Confirmed instances do not show a useful outcome, and this directional firing pattern is already represented by a persistent fire-key seed; no distinct value is demonstrated. Transferability: The combined steering-and-firing behavior may transfer only to games with compatible controls and aiming semantics; applicability beyond this space shooter is not demonstrated. Dependencies: Requires asteroid_capitalist-style WASD steering and continuous left-click firing. Aims at normalized x=0.75, y=0.5 and moves left with A; depends on active gameplay and target positions. Existing equivalents: cpu-firekey-ef90c9b33ef4. | Medium |
| stay-on-line-2s | Do not retain | Four confirmed idle executions occurred in active off_line gameplay. Scores rose 33→39, 20→26, and 40→52 in three intervals, but stayed at 11 in the first; the screenshots show the player near/on the central line, yet this coincidence does not establish that idling kept the player on the line or caused score gains. | The outcome is mixed and causally unclear. An idle action already exists in the persistent library, and no distinct useful effect beyond the seed is demonstrated. Transferability: Generic waiting could be applicable to some games, but useful effect here depends on the game's automatic movement and scoring while the player remains on the line; broad cross-game usefulness is unsupported. Dependencies: No input is issued. Depends on off_line continuing active play and on the player's current trajectory remaining aligned with the green line; score is time spent on that line. Existing equivalents: cpu-idle-a77f8b3e4821. | Medium |

## Recommended scripts

No scripts recommended for retention.

```json
[]
```
