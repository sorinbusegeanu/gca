# Script Consolidation

## Candidate assessments

| Script ID | Decision | Observed outcome | Assessment | Confidence |
|-----------|----------|------------------|------------|------------|
| cpu-engage-enemies | Do not retain | Physical inputs were confirmed. Scores rose by $10, $40, and $90 in three executions, but later executions occurred on the completed/title screen and the score increases cannot be attributed to this script; other executions showed no score change. | Although some executions coincided with score gains, the outcomes are mixed and several occurred after gameplay completion, so a useful causal effect is not established. Transferability: Low: movement plus continuous firing is a broad action pattern, but there is no demonstrated benefit outside this shooter. Dependencies: Requires WASD movement and continuous left-click firing; aim uses fixed normalized screen position (0.75, 0.3), then (0.75, 0.25). Benefit depends on active gameplay, enemy placement, and survival state. Existing equivalents: none identified. | Medium |
| cpu-engage-enemies-left | Do not retain | Physical inputs were confirmed, but score remained $460 during the execution; screenshots show the completed/title screen rather than active play. | No useful gameplay outcome was observed in the only execution. Transferability: The movement-and-fire pattern is superficially portable to shooters, but no useful outcome was demonstrated and it is not relevant to the other supplied game. Dependencies: Requires WASD movement and continuous left-click firing; fixed aim positions (0.25, 0.3) and (0.25, 0.4); depends on active shooter gameplay. Existing equivalents: none identified. | High |
| cpu-evade-and-fire | Do not retain | Physical inputs were confirmed in two executions; score stayed at $460 in both. Screenshots show completed/title state, including one execution without an after screenshot. | No score or other useful gameplay progress was observed during these executions. Transferability: Only conceptually applicable to games combining movement and firing; no cross-game benefit is demonstrated. Dependencies: Requires WASD movement and continuous left-click firing with fixed aim points (0.8, 0.3) and (0.75, 0.2); useful operation depends on active gameplay. Existing equivalents: none identified. | High |
| cpu-sweep-left-fire | Do not retain | Physical inputs were confirmed, but score remained $460 and screenshots show the completed/title screen. | The execution produced no observable gameplay progress. Transferability: A movement-plus-fire pattern may apply to other shooters, but the only evidence is an inactive completed state. Dependencies: Requires A-key movement, continuous left-click firing, and a fixed aim point at (0.2, 0.5); depends on active game state and target layout. Existing equivalents: none identified. | High |
| cpu-sweep-right-fire | Retain | Physical inputs were confirmed. In active gameplay, scores increased from $140 to $180, $200 to $310, and $320 to $400 across three executions; the first observed after screenshot remained active. A later execution on the completed screen showed no change. | Repeated active-play executions coincided with substantial score increases, supporting useful movement-and-continuous-fire behavior in its source game. Transferability: Moderate within games where directional movement and continuous aiming/fire can earn progress; not demonstrated in the line-steering game, so cross-game applicability remains limited. Dependencies: Uses D-key movement and continuous left mouse at normalized position (0.8, 0.25). Requires active shooter gameplay, targets in the firing direction, and usable lives; fixed aiming coordinates and game-specific controls limit transfer. Existing equivalents: cpu-firekey-6ad09a111d98. | Medium |
| cpu-upper-right-chase-fire | Do not retain | Physical inputs were confirmed, but score stayed at $460. Before, during, and after screenshots are all on the completed/title screen. | No useful gameplay outcome was observed in the execution. Transferability: Combined movement and fire is potentially portable among shooters, but there is no demonstrated useful outcome here or evidence for other game genres. Dependencies: Requires simultaneous W+D movement and continuous left-click at fixed normalized position (0.85, 0.2); depends on active gameplay and target availability. Existing equivalents: none identified. | High |
| nav-horizontal-along-line | Do not retain | Physical inputs were confirmed. One execution reduced score from 15 to 3; another increased it from 3 to 4, with screenshots showing the player near the vertical line and later a restart screen. Outcomes are mixed and do not establish useful horizontal steering. | Observed score changes are inconsistent, including a substantial loss, and do not support reliable useful progress. Transferability: Arrow-key steering is broadly portable, but this pattern's horizontal reversal is tied to staying on a line and did not show useful results even there. Dependencies: Requires arrow-key steering and depends on the line's orientation, player position, hazards, and active/restart state; no screen coordinates are specified. Existing equivalents: none identified. | High |
| nav-vertical-along-line | Retain | Physical inputs were confirmed across five executions. Active-play scores rose from 10 to 21, 3 to 13, 21 to 33, and 3 to 20; another execution fell from 15 to 2. Screenshots show the player on or near the vertical green line in several positive runs, but one execution reached a restart screen. | Repeated positive active-play outcomes and visible on-line positioning support useful vertical steering in the line game, despite variability between runs. Transferability: Moderate: short opposite-direction steering can transfer to games where precise vertical adjustment matters, but its benefit is specifically demonstrated only for this line-following game. Dependencies: Uses ArrowUp then ArrowDown for 300 ms each; depends on a vertically oriented line, player position, hazards, health, and active gameplay. No fixed screen coordinates are encoded. Existing equivalents: cpu-keys-63779fc5954c, cpu-keys-9ae8860a1337. | Medium |
| nav-vertical-along-line-slow | Do not retain | Physical inputs were confirmed. Scores increased in several runs (5 to 25, 20 to 36, 3 to 4, 5 to 10, and 3 to 20) but decreased in others (5 to 1 and 3 to 2). The longer 500 ms opposing inputs therefore produced mixed results. | Although some runs gained score, multiple runs lost score and prolonged steering lacks reliable demonstrated value. Transferability: The opposing vertical-steering pattern is conceptually portable, but useful operation depends on the target game's geometry and state; evidence is confined to this line game. Dependencies: Uses ArrowUp then ArrowDown for 500 ms each; depends on vertical-line orientation, player position, hazards, health, and active gameplay. No fixed screen coordinates are encoded. Existing equivalents: cpu-keys-63779fc5954c, cpu-keys-9ae8860a1337. | Medium |

## Recommended scripts

```json
[
  {
    "script_id": "cpu-sweep-right-fire",
    "description": "hold d and hold left mouse at (0.8, 0.25) for 1000 ms; then hold d and hold left mouse at (0.8, 0.25) for 1000 ms",
    "steps": [
      {
        "keys": [
          "d"
        ],
        "mouse_buttons": [
          "left"
        ],
        "mouse_position": [
          0.8,
          0.25
        ],
        "wheel": 0,
        "duration_ms": 1000
      },
      {
        "keys": [
          "d"
        ],
        "mouse_buttons": [
          "left"
        ],
        "mouse_position": [
          0.8,
          0.25
        ],
        "wheel": 0,
        "duration_ms": 1000
      }
    ]
  },
  {
    "script_id": "nav-vertical-along-line",
    "description": "hold ArrowUp for 300 ms; then hold ArrowDown for 300 ms",
    "steps": [
      {
        "keys": [
          "ArrowUp"
        ],
        "mouse_buttons": [],
        "mouse_position": null,
        "wheel": 0,
        "duration_ms": 300
      },
      {
        "keys": [
          "ArrowDown"
        ],
        "mouse_buttons": [],
        "mouse_position": null,
        "wheel": 0,
        "duration_ms": 300
      }
    ]
  }
]
```
