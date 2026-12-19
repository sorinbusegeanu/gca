# Script Consolidation

## Candidate assessments

| Script ID | Decision | Observed outcome | Assessment | Confidence |
|-----------|----------|------------------|------------|------------|
| off-line-realign-right | Retain | Confirmed ArrowRight press; score increased from 5 to 11 across the execution window. Screenshots show the player near the green line before and slightly right of it afterward, with score rising from 9 to 11. Supports a useful short correction, though the concurrent score change does not establish sole causation. | A confirmed directional input coincided with a visible player repositioning and score increase in a game where staying near the line preserves score. The brief correction pattern may transfer to other games with directional steering. Transferability: Moderate for games where a short directional adjustment corrects position; usefulness is conditional on a target or desired direction and is not a universal movement policy. Dependencies: Arrow-key steering and the line-positioning mechanic are game-specific; the fixed rightward direction only helps when the player is left of the desired path. No screen-coordinate dependence. Existing equivalents: cpu-keys-967211a9c368. | Medium |
| sweep-fire-and-evade | Do not retain | Confirmed physical input for the initial A-plus-fire portion only; score remained 230 before and after, and screenshots show no clear useful state change. The rest of the multi-step script is not confirmed as executed. | The available evidence does not demonstrate a useful gameplay outcome for this candidate. Transferability: Potentially applicable to games combining directional movement and mouse-button firing, but its value is unproven and depends on aiming and movement mechanics. Dependencies: Requires WASD-style movement, hold-left firing, mouse aiming, and suitable target alignment; mouse positions are fixed screen coordinates. Existing equivalents: none identified. | Low |

## Recommended scripts

```json
[
  {
    "script_id": "off-line-realign-right",
    "steps": [
      {
        "keys": [
          "ArrowRight"
        ],
        "mouse_buttons": [],
        "mouse_position": null,
        "wheel": 0,
        "duration_ms": 400
      },
      {
        "keys": [],
        "mouse_buttons": [],
        "mouse_position": null,
        "wheel": 0,
        "duration_ms": 1000
      }
    ]
  }
]
```
