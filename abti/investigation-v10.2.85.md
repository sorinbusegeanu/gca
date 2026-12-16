# Blarglike GCA score investigation

## Scope and result

This report uses the completed GCA benchmark at `data/experiments/V10.2.85-lumine2-cpu-async-execution/20261216_1619`. It is Lumine2 CPU-assisted V10.2.85, not standalone V10.2.86. No new GCA run was needed. The specialist run is not used as a prerequisite for this diagnosis.

Blarglike ended at raw score 1 and normalized score 0.0 after 300 seconds. The same benchmark's aggregate was 0.0748 over four games. The trace therefore supports a clear explanation for Blarglike's near-zero result: the agent earns one point, loses/resets it, and repeatedly re-enters the same low-progress loop instead of accumulating progress.

## Evidence

- `abti/benchmark-report.md` records 17 score resets, each from 1 to 0, at 14.2 through 293.4 seconds. It records 1041 confirmed physical inputs, 1009 dispatched actions, no cancellations, and 1445 completed actions. The score was not low because no commands reached the game.
- ABTI's `abti-summary.md` labels G2 game-state understanding **Degraded**: the player was unidentified, no relevant entity roles or spatial snapshots were recorded, and lifecycle was uncertain 22% of the time. G5 objective progress is **Blocked** because the evidence pipeline could not associate behavior with objective progress. These gaps prevent a trace-only reconstruction of all 17 deaths.
- The retained early screenshot `episodes/20261216_1619_r01_02_blarglike_blarglike/screenshots/frame-000000144.jpg` shows floor 1, score 1, battery 26/50, nutrients 1 and “Ooof! You’ve run into a wall.” This is direct evidence that an early movement attempt contacts an obstacle while consuming substantial battery.
- Later retained screenshots and inference records show the model sometimes understands relevant concepts (battery, enemies, stairs, items), but its proposed controls are inconsistent: a response suggests mouse buttons for movement, then a later response recognizes mouse is ineffective and suggests directional keys. Several valid model responses are empty or arrive too late to guide the current decision.
- The trace records `ArrowDown` as the CPU selected action repeatedly. Source `agents/lumine2_cpu.py` around the CPU arbitration branch returns a grounded CPU proposal immediately; the Lumine request is scheduled only when there is no CPU proposal. This makes the LLM a secondary source of control when the CPU explorer already has an action. In this run the recurring CPU action is not corrected by the visible wall/no-progress evidence.
- The agent does recognize a success screen and issue restart input. The screenshots around 119–143 seconds show the restart returning to active floor 1. Lifecycle/restart is therefore not the main blocker; recovery succeeds at restarting but does not change the policy that led to the reset.
- Execution evidence is healthy: the run reports no action execution errors, and ABTI classifies G4 action execution as Effective. The benchmark reports 19 decision timeouts, but the 17 score resets and persistent floor-1 loop are the stronger direct explanation for the score.

## Where performance is lost

1. **Perception / state model:** the runtime does not establish a grounded player position, obstacle map, traversable route or target relation in its retained capability evidence. The model can read some HUD/text cues, but does not maintain a reliable visual map of where it is and what movement changed.
2. **Action selection:** CPU exploration repeatedly selects a directional action without a trace-backed response to wall collision, battery loss or unchanged objective progress. The agent can therefore keep choosing a locally available action that does not advance the objective.
3. **Reasoning / arbitration:** Lumine's textual hypotheses are sometimes reasonable, but parsed physical controls do not consistently match them. CPU arbitration frequently owns the action while a grounded CPU proposal exists, so those LLM hypotheses do not reliably correct the repeated CPU choice.
4. **Timing:** 19 decision timeouts and occasional stale/empty model outputs reduce strategic influence. They contribute, but do not explain the repeated score resets on their own.
5. **Execution and lifecycle:** physical input dispatch works and restart is detected. No evidence indicates a primary action-transport failure. Restart returns the game to floor 1 but fails to resume with a changed plan.

## Generalist improvements indicated by this run

- Build a reusable screenshot-grounded spatial state that tracks player, obstacles, exits/objectives and HUD resources, with confidence and observation timestamps.
- Compare successive observations after each action to determine whether the player moved, hit a wall, lost health/battery, or gained objective progress. Use that evidence to reject or down-rank a repeated action that demonstrably made no progress.
- Make the controller align its proposed physical action with its stated intent and the game's documented controls; disregard unsupported controls such as mouse movement when the interface exposes keyboard movement.
- Preserve useful state across death/restart and select a changed, observation-grounded recovery plan after repeated resets.
- Ensure strategic proposals can influence action selection promptly when they are grounded in current observations, while retaining safe declarative action validation.

These are reusable perception, progress-evaluation, arbitration and lifecycle capabilities; they do not require adding a Blarglike-specific solver. The benchmark and ABTI do not provide enough spatial evidence to claim the exact route or cause of each death, so route-level claims remain unproven.

## What the Starter specialist does

The embedded Blarglike implementation is notebook cell 5 in `docs/gga-starter.ipynb`. It is byte-for-byte identical to `agents/gga_starter_specialists/blarglike.py` after removing the notebook's `%%writefile` directive (SHA-256 for both code bodies: `620ac29bca4f3e52365d360dc3c6423cbec180c57b3dfa003e89ef6eef283dcd`). This lets the extracted module serve as a line-addressable copy of the original implementation.

Notebook cell 10 registers this class under the `blarglike` game ID. In cell 8, `VLMAgent` constructs that specialist for the game and calls it directly; only after five specialist exceptions does it continue through the general explorer/VLM path. Thus, in normal Blarglike play, the VLM does not choose the specialist's moves.

### Visual recognition and state

- It detects the 30 by 20 map from blue/navy pixel bounds, checks that the inferred tile geometry is plausible, and requires the same map rectangle on two observations before locking it in (`Grid.find` / `step`, lines 61–76 and 232–238).
- For each tile it samples 144 points and classifies wall, exit, player, battery and flower by color thresholds. The yellow player pixel becomes an explicit `(x, y)` cell; red hues distinguish batteries from flowers (`Grid.parse`, lines 78–98).
- It reads the battery HUD with per-character bitmap templates at the expected viewport scale. If OCR cannot read it, it estimates remaining battery from the number of moves sent (`read_hud`, lines 101–133; `step`, lines 239–260).
- This is a compact, explicit world state rebuilt from each settled image. There is no dependence on a VLM remembering where the player was or inferring a route from prose.

### Objective and route planning

- Breadth-first search computes reachable tile distances and parent links while treating walls as impassable and the exit as a terminal tile (`bfs`, lines 136–151).
- The planner enumerates reachable batteries and flowers, then searches item visitation subsets/orders. It models travel cost, item recharge, flower pursuit overhead and battery left for the exit. It ranks routes first by whether they can reach the exit with a reserve capped at 20, then by flowers collected, then battery remaining (`_plan` / `_tour`, lines 293–310 and 317–369).
- The battery model makes movement cost explicit: each attempted tile step consumes charge, a battery gives +5 and a flower +10, capped at the floor's battery maximum of 50. Route selection therefore balances optional rewards against surviving to the exit.

### Movement and combat

- For a static target it follows the BFS parent path. It batches up to eight moves per action, while approaching a wandering flower it stops three tiles short and replans step by step (`_plan`, lines 299–310).
- When a flower is within six tiles, a depth-three expectimax chooses a direction while modelling the flower's random step after each player move. It accounts for walls, exits and the fact that a wall bump can consume a turn without moving (`chase`, lines 161–209).
- Each direction is sent as an explicit one-frame key pulse followed by a configurable release gap, with a final release. It skips while the sequence is still running, so it does not overlap new decisions with unfinished movement (`step`, lines 224–229 and 261–266).

### Feedback, timing, completion and restart

- It predicts the endpoint of each sent sequence and compares it with the next detected player tile. If the player did not move when movement was expected, it counts a stall and increases the inter-press gap after two stalls, up to four frames. A detected move clears the stall count (`_check`, lines 268–280).
- At battery zero or repeated stalls, it enters the idle/restart path and presses `r`; otherwise, during title, transition or no-target states it presses `Space` every fifth idle observation (`_idle`, lines 282–291). The same deterministic loop handles initial start and restart, with no inference dependency.
- On every settled observation it rereads the grid and HUD and replans. After reaching an exit, the next floor's map is parsed and a new battery-aware route is planned. Carrying up to 20 battery into the next floor is part of route scoring, not a post-hoc heuristic.

## Direct comparison with the GCA failure evidence

| Gameplay need | Starter specialist | Completed GCA run | Why this matters for the observed score |
|---|---|---|---|
| Locate player and walls | Explicit cell map and player coordinate from pixels | ABTI says player unidentified and no spatial snapshots; screenshot shows a wall collision | GCA has no stable position/obstacle state to distinguish a useful move from a wall bump |
| Know what advances the objective | Explicit exits, batteries and flowers; grid distance and reward values | Model reads some HUD cues, but behavior-progress attribution is absent and the 17 score resets show no durable accumulation | Understanding text does not become a reliable route or progress policy |
| Manage movement cost | Plans against one battery per step, +5 per battery, +10 per flower and a 20 reserve | Early screenshot shows battery falling to 26/50 on floor 1; repeated CPU `ArrowDown` is not invalidated by wall/no-progress evidence | GCA can spend its movement budget without reaching reward or exit |
| Pursue moving threats/rewards | Explicit random-motion model and depth-three lookahead inside six tiles | LLM outputs inconsistent controls and CPU selection often owns decisions when a CPU candidate is available | Neither local navigation nor model reasoning reliably handles a moving target |
| Match input timing to game | Pulsed key sequence, non-overlap while active, adaptive release gap based on observed displacement | Physical actions execute, but timeouts and retries occur; no equivalent game-specific two-frame timing model is evidenced | Delivery is functional, but effective movement is not verified and tuned by player displacement |
| Recover after death/stall | Detects battery zero or repeated no-motion, presses R, then re-localizes and replans | GCA restarts successfully, but repeatedly gets only 1 point before score reset; CPU policy resumes without a changed route | GCA's restart works, but its recovery is not policy-changing |

The specialist solves these problems by making visual observations actionable and closed-loop: **image → grid/HUD state → costed objective route → timed key sequence → measured displacement → replan**. The GCA trace mostly records the outside of that loop (observations, chosen controls and successful dispatch), without the map representation or progress attribution needed to demonstrate the same feedback. This identifies the generalist capability gap more precisely than “the LLM reasoned poorly”: GCA lacks a sufficiently grounded spatial/action-effect loop, and its CPU fallback can keep controlling the game without that loop producing a corrective route.

The specialist's thresholds and constants are Blarglike-specific and should remain a reference, not be copied into GCA as a game rule. The transferable parts are grid-like visual state when supported by image evidence, resource-aware path costs, explicit displacement checks, latency-safe action sequencing, and recovery that changes its plan based on observed failure.
