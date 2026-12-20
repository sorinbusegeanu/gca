# Script Consolidation

## Candidate assessments

| Script ID | Decision | Observed outcome | Assessment | Confidence |
|-----------|----------|------------------|------------|------------|
| line-hold-down-1000ms | Retain | Confirmed ArrowDown physical input during an active OFF LINE run. The displayed score rose from 10 to 15 across the execution interval; the player remained on the green line in the during and after screenshots. | Confirmed execution coincides with a useful score increase and continued survival on the line, supporting a useful movement action rather than mere selection. Transferability: Arrow-key steering is potentially applicable to other games that use directional movement, but value is conditional on their movement mechanics and state; this specific hold direction is not broadly transferable without context. Dependencies: Depends on OFF LINE's vertical steering, the player's position relative to the green line, and active gameplay state. No screen-coordinate dependency. Existing equivalents: cpu-keys-9ae8860a1337, restart-arrow-down, start-arrow-down. | Medium |
| line-hold-up-1000ms | Retain | Confirmed ArrowUp physical input during active OFF LINE gameplay. The score increased from 10 to 15 over the interval; screenshots show the player on the green line during execution and still there afterward. | The confirmed directional input is associated with a useful score gain and continued line contact, supporting gameplay utility. Transferability: Potentially applicable to games with directional movement, though the beneficial direction depends on game mechanics and state; not a general strategy independent of context. Dependencies: Depends on OFF LINE vertical steering, player position relative to the line, and active gameplay state. No screen-coordinate dependency. Existing equivalents: cpu-keys-63779fc5954c, restart-arrow-up, start-arrow-up. | Medium |
| recover-restart-vertical | Do not retain | Space was physically confirmed, but the execution record does not confirm the subsequent ArrowUp input. Score fell from 15 to 5; screenshots show a restart transition and then a hazardous active state, without evidence that this sequence produced a useful recovery. | Outcome is mixed and causally unclear: the restart action is confirmed, but the movement step is not, and the score decreases. The sequence also combines a game-specific start/restart action with movement. Transferability: Low across games because Space is a start/restart control in OFF LINE and the sequence assumes that state transition before movement. Dependencies: Depends on OFF LINE's Space-to-start/restart mechanic, restart state, and subsequent vertical steering. No screen-coordinate dependency. Existing equivalents: start-space, restart-space-hold-500ms, cpu-keys-63779fc5954c, start-arrow-up, restart-arrow-up. | High |

## Recommended scripts

```json
[
  {
    "script_id": "line-hold-down-1000ms",
    "steps": [
      {
        "keys": [
          "ArrowDown"
        ],
        "mouse_buttons": [],
        "mouse_position": null,
        "wheel": 0,
        "duration_ms": 1000
      }
    ]
  },
  {
    "script_id": "line-hold-up-1000ms",
    "steps": [
      {
        "keys": [
          "ArrowUp"
        ],
        "mouse_buttons": [],
        "mouse_position": null,
        "wheel": 0,
        "duration_ms": 1000
      }
    ]
  }
]
```
