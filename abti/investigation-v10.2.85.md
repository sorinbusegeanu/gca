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
