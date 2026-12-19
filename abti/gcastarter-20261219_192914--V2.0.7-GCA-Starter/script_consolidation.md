# Script Consolidation

| Script ID | Observed outcome | Reason for retention | Confidence |
|-----------|------------------|----------------------|------------|
| experiment-fire-strafe-right-mid | Confirmed physical input in Asteroid Capitalist: holding D and left mouse while aiming at normalized screen position [0.65,0.45]. Score rose from 510 to 530 across the execution; screenshots show active combat and firing, but cannot attribute the score increase solely to this brief script amid ongoing gameplay. | A useful, physically executed combination of movement and continuous firing coincided with a score increase, though causality is uncertain. Transferability: Potentially applicable to other games with simultaneous directional movement and mouse-aimed continuous fire; no evidence it transfers to games without those mechanics. Dependencies: Requires Asteroid Capitalist-style WASD movement, mouse aiming, and left-button firing. Aim coordinates are screen-relative and may miss targets in other layouts or game states; useful effect depends on active gameplay and target position. Existing equivalents: cpu-firekey-0498628ea3c9. | Low |
| experiment-fire-strafe-right-cluster | Confirmed physical input in Asteroid Capitalist: D and left mouse were registered while aiming at [0.75,0.45]. Score stayed at 360 during the observed interval; screenshots show active play, but no score gain or other useful change is confirmed for this execution. | Not recommended: despite confirmed execution, there is no observable useful outcome attributable to this script. Transferability: Not established by this execution. Dependencies: Would require compatible movement and mouse-fire mechanics; aim point and usefulness would depend on screen layout, target positions, and active-game state. Existing equivalents: cpu-firekey-b820a9f33ca2. | Low |
| off-line-start-then-hold-center | Confirmed Space input in OFF LINE on two executions. In the later run, score increased from 46 to 52, with screenshots showing active play and the player on the green line; however the score rose to 53 after the script window, and the evidence does not isolate causality. The other run's score fell from 8 to 2. | The start portion demonstrably starts or resumes gameplay, but the subsequent idle hold has mixed score outcomes and is not shown to be a useful general strategy. No standalone idle-hold candidate is eligible. Transferability: The Space-to-start/resume behavior may apply to games with that same control, but the hold-center behavior is specific to OFF LINE and cannot be assumed useful elsewhere. Dependencies: Depends on OFF LINE's Space start/restart mechanic and its automatically advancing line gameplay; no steering input is issued, so survival depends on the current player position, obstacles, and game state. Existing equivalents: start-space. | Low |

## Recommended scripts

```json
[
  {
    "script_id": "experiment-fire-strafe-right-mid",
    "steps": [
      {
        "keys": [
          "d"
        ],
        "mouse_buttons": [
          "left"
        ],
        "mouse_position": [
          0.65,
          0.45
        ],
        "wheel": 0,
        "duration_ms": 400
      }
    ]
  },
  {
    "script_id": "experiment-fire-strafe-right-cluster",
    "steps": [
      {
        "keys": [
          "d"
        ],
        "mouse_buttons": [
          "left"
        ],
        "mouse_position": [
          0.75,
          0.45
        ],
        "wheel": 0,
        "duration_ms": 400
      }
    ]
  },
  {
    "script_id": "off-line-start-then-hold-center",
    "steps": [
      {
        "keys": [
          "Space"
        ],
        "mouse_buttons": [],
        "mouse_position": null,
        "wheel": 0,
        "duration_ms": 100
      },
      {
        "keys": [],
        "mouse_buttons": [],
        "mouse_position": null,
        "wheel": 0,
        "duration_ms": 5000
      }
    ]
  }
]
```
