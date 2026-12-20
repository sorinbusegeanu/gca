# Script Consolidation

## Candidate assessments

| Script ID | Decision | Observed outcome | Assessment | Confidence |
|-----------|----------|------------------|------------|------------|
| advance_right_fire_upper | Do not retain | Physical ArrowRight, d, and left-button input was confirmed. The score rose from $310 to $410 around this execution, but the supplied evidence does not isolate this script as the cause; nearby fire-only attempts also coincide with score changes, and the screenshot pair does not establish a clear movement benefit. | Although the run overlaps a score increase, its useful contribution is causally unclear and depends on Asteroid Capitalist combat and movement behavior. Transferability: Directional movement plus firing is a broadly recognizable action pattern, but its benefit here is unproven and it is not evidenced in another game. Dependencies: Requires WASD/arrow movement and continuous mouse firing; the aim point (0.8, 0.35) is screen-relative and the action depends on active gameplay with targets. Existing equivalents: cpu-firekey-d097c38b478f, cpu-firekey-b820a9f33ca2, cpu-keys-389211b43dac. | Medium |
| aim_center_sustained_fire | Do not retain | Physical left-button input was confirmed. One execution overlaps a score increase from $210 to $340; another overlaps an increase from $310 to $410, while a later attempt showed no score increase. Thus firing can coincide with useful scoring, but the mixed results and intervening gameplay prevent attributing those gains distinctly to this script. | Outcome is mixed and not distinct from the library's existing sustained-fire actions; no cross-game execution demonstrates transfer. Transferability: Continuous firing may apply to other games with mouse-aimed shooting, but no evidence shows it useful beyond this game's combat mechanic. Dependencies: Requires a game where holding left mouse fires and targets can be hit; uses fixed normalized aim coordinate (0.65, 0.6) and depends on active combat state. Existing equivalents: cpu-fire-45b914f57b24, cpu-fire-88ff33c7c076, cpu-click-5d26b9b18e59. | Medium |
| aim_right_upper_sustained_fire | Do not retain | Physical left-button input was confirmed. A score increase from $170 to $240 overlaps the first execution, but subsequent executions showed no score increase and screenshots show progression to a completed-game title screen. The gain is not uniquely attributable to this fixed aim action. | The apparent benefit is inconsistent and causally unclear; the fixed aim strategy has no demonstrated distinct value or cross-game outcome. Transferability: Aiming and sustained fire are potentially reusable in mouse-shooting games, but this evidence is confined to one game and one screen-relative point. Dependencies: Requires mouse-directed continuous firing, active gameplay, and targets in the upper-right normalized screen region (0.85, 0.25); target positions and game state vary. Existing equivalents: cpu-fire-16d6a7a93f57, cpu-click-054a7f464ee3, cpu-click-361397528186. | Medium |

## Recommended scripts

No scripts recommended for retention.

```json
[]
```
