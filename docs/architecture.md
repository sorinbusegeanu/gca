# V0 Architecture

GCA V0 vendors the Game2Player code needed to run a visual language model player:
catalog loading, the VLM harness and Codex CLI backend, browser/game lifecycle, action
execution, task evaluation, and trajectory recording. The upstream checkout remains
separate and is not a runtime dependency.

## Data flow

1. `SessionRunner` loads a game and task catalog entry and launches the offline bundle
   through `GameLauncher`.
2. `BrowserGameManager` starts Playwright Chromium, captures screenshots, and installs
   the common timing, deterministic random, input, and offline network controls.
3. The VLM harness receives screenshot observations and the public game/task
   instructions. Its existing history retains recent actions, notes, and bounded prior
   screenshots. `CodexCliBackend` sends the screenshot and context to the configured
   GPT model using the authenticated Codex CLI and a structured action schema.
4. `ActionExecutor` validates and applies keyboard/mouse actions. The evaluator reads
   `gameAPI` state on the recorder side, calculates progress/outcome, and writes it to
   the trajectory. The player-facing context omits task evaluator fields and local
   runtime paths; VLM observations do not contain policy state.
5. The recorder stores `video.webm`, `inputs.jsonl`, `states.jsonl`, and `summary.json`.
   GCA's benchmark runner adds measured inference duration to each decision and
   aggregates normalized task/game scores, token usage, latency, and failures into
   `results.json` and `results.md`.

## Ownership and boundaries

The copied upstream runtime is the V0 implementation baseline. The local game bundles
and their `game_api.js` instrumentation are evaluator inputs; the agent sees only what
the game renders plus permitted instructions and action history. `states.jsonl` and
task evaluator configuration remain on the recording/evaluation side. The V0 runner
uses `SessionRunner` directly instead of Game2Player's POSIX-oriented rollout scheduler
so the same session, browser, agent, and evaluator path works on Windows.
