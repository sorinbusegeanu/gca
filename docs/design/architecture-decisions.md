# V1.1 architecture decisions

These decisions align the current V0/V1 runtime to the working reference design in
[`GCA-reference-design-v0.2.md`](GCA-reference-design-v0.2.md). They establish interfaces
and ownership; they do not claim that V2/V3 runtime behavior is implemented.

## AD-01 — Episode orchestration owns the real-time loop (F7)

`AutomatedTrajectoryRecorder` owns the V0 episode loop and `gca.gga_benchmark` owns the
GGA episode loop. Each owns clock, observation acquisition, controller lifecycle and
decision application. V1 remains synchronous: await `AgentHarness.step`, then apply its
`Decision` exactly as today. Future CPU controllers may produce a proposal at each
observation while asynchronous VLM requests run independently. The orchestrator
arbitrates proposals on the next decision boundary. GGA's published 200 ms interval is
the target action boundary; it is not a promise that current model calls complete in
200 ms.

## AD-02 — Observations carry explicit clocks, provenance and public outcomes (F2–F4)

Keep `HarnessObservation.t` as the existing game/episode clock. Add optional
`captured_at_monotonic_s`, `episode_id`, `observation_id`, typed recent frames,
`ActionOutcome` and agent-authored `GameKnowledge`. Existing constructors remain valid.
An action outcome describes injected actions and execution errors only. Evaluator score,
game state, private filesystem/runtime paths and ground-truth labels never enter this
contract. `VLMHistory` remains bounded chronological context; CPU controllers can use
the compact observation on a faster cadence while a VLM receives a smaller frame rate
and history window.

## AD-03 — Controllers propose; only the episode authority injects input (F6–F7)

`GameplayController` lifecycle is `activate -> decide -> interrupt/close`. It may
represent a CPU explorer, existing VLM harness adapter, a macro or generated closed-loop
controller. Every decision is wrapped in `ControllerProposal` with controller ID,
source observation, episode, priority and expiry. Arbitration rejects expired,
future-dated, cross-episode and stale proposals. Safety/release actions take precedence,
then a currently active low-latency controller, then a valid strategic proposal; a
tie is resolved by explicit priority and stable controller ID. The orchestrator is the
only component permitted to call `ActionAuthority`/`ActionExecutor`.

On replacement, the orchestrator interrupts the old controller, cancels its outstanding
reasoning request, cancels its action program, releases held keys and mouse buttons,
then activates the replacement. Cancellation or controller failure follows the same
input-release path before recovery or episode termination. ActionExecutor remains the
single implementation of key validation, timing and browser input state.

## AD-04 — Background model requests are provider-neutral and freshness-checked (F5)

The existing `agents` profile/client/backend abstraction remains the source of model
selection, reasoning effort, context size, request parameters and token usage. V1 calls
it synchronously through `VLMHarness`. V3's `AsyncStrategicReasoner` receives an
immutable `StrategicRequest` with request ID, episode ID, observation ID and monotonic
deadline; it returns a `StrategicProposal` or is cancelled by request ID. The
orchestrator accepts a response only if its episode and source observation are still
fresh and its deadline has not passed. Future Codex app-server and local VLM clients
implement this provider-neutral contract. No backend or concurrent model request is
added in V1.1.

## AD-05 — Evaluator truth and agent evidence stay separate (F1, F8–F9)

The evaluator/recorder owns ground truth and normalized benchmark scoring. The agent
receives only public instructions, pixels, timing metadata, held-input state, action
outcomes and its own structured knowledge. Visual progress/stagnation detectors may
implement `PerformanceAssessor` and emit `AssessmentSignal` from public observations and
action outcomes, but may not read trusted evaluator state. `ControllerFeedback` and
`ControllerSelector` establish the later UCB/contextual-bandit boundary; neither a
visual assessor nor a learner is active in V1.1. Optimization waits until controller
identity, per-game repeat runs and comparable outcomes are recorded.

## AD-06 — Compare versions with a fixed protocol and expose score coverage

Keep V0's six Memory Match / Simon Sequence tasks and V1's four official GGA practice
games/configurations as distinct strata. Hold seed sets, game time/decision budget,
model profile, prompt/history settings, browser viewport and scoring rules constant
within comparisons; use at least three seeds for performance claims and preserve run
artifacts. Report per-game scores, model calls/tokens, observation capture, inference,
action dispatch, observation-to-action latency, failures and recordings.

For GGA, always report (1) official-style unweighted aggregate over all four games,
where unavailable scores contribute zero, and (2) comparable valid-score mean over the
same games scored in every compared version, with the game coverage explicitly listed.
V1's final recorded run is 0.028855 over four games (Cavebots contributes zero) and
0.038474 over the three games with valid scores. Do not compare these aggregates without
their coverage labels.

## Timing and local-runtime evidence

The final V1 run (`data/experiments/V1/v1-final-20261128/`, seed 67, 600 seconds per
game, `gpt-6-luna`, medium) recorded 250 calls and 12,342,363 total tokens. Per-game
mean screenshot-observation preparation was 16.8–108.7 ms; mean first input dispatch
was 2.0–12.9 ms. Mean GPT inference was 7.74–10.55 s and p95 was 12.19–16.77 s. These
latencies miss the 200 ms cadence by a wide margin. The observation measurement
includes Playwright capture and copying the image to persistent and agent-owned files;
it is not a pure browser screenshot call. Only per-game means are persisted in this
run, so capture/action variability percentiles cannot be reconstructed. Future runs
must store each capture start/end, first injected input, action completion, and request
start/end with monotonic timestamps to report p50/p95/max and jitter.

The local adapter runs real-time Chromium with decision-boundary alignment and host
scheduling jitter, samples history at 1 Hz (up to eight frames), estimates frame number
from elapsed time and estimates program duration from declared actions. Official GGA
uses a 20 FPS lockstep stream, a watchdog and up to 200 frame-timed steps. V1's
single-action GPT response, local score readers and external Codex CLI are not official
runtime semantics. The black Cavebots captures were traced to frame-polled input:
the shared `click` executor emitted mouse-down and mouse-up almost simultaneously, so
the Go game could miss PLAY. The GGA adapter now holds Cavebots clicks for 200 ms;
headless screenshots then show the active battle. Its local build exposes the official
creep-base score formula to the evaluator and freezes the value at battle defeat or
victory. This is isolated from the player observation path. The original participant
bundle is retained unchanged; see the Cavebots local evaluator build record for source
revision, checksums, tests and remaining parity limits. The historical V1 benchmark
still correctly reports Cavebots as unscored because it predates that fix.

DS-01 remains an independent acquisition workstream. The current local report records
six acquired, prepared and validated games; campaign reports and artifacts remain under
`datasets/browser_games_v1/`.
