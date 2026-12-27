# GCA Starter V4.0.0 — Independent target-oriented agent

## Hypothesis

An independent CPU controller can keep playing while a strategic vision model interprets game rules and supplies persistent guidance. Current-frame player and target detections make that guidance actionable without putting every input decision on the model's critical path.

## Implementation

- The official adapter selects `agents._gcav4.agent.GcaV4Policy` for `V4.0.0-GCA-Starter`. `V4.0.0` is an alias. The V3.8.0 profile and V3 CLI remain selectable.
- V8 returns visual descriptors, control bindings, persistent instructions, and observable measurements. The CPU uses connected components and motion evidence, validates each current action candidate, and blends normalized UCB and behaviour scores.
- Lifecycle detection and verified execution retain the copied Starter reward path. V4's CPU PP-OCR worker uses Paddle's CPU backend with oneDNN disabled after the initial launch failed on its first OCR inference.
- ABTI has trace-backed capability checks for accepted guidance, player and target localization, and guided execution outcomes.

## Validation

The selected-game protocol is one headless 300-second Blarglike episode, seed 67, official runtime, one worker, diagnostic artifacts and Strategic Prompt V8. The local OpenAI-compatible backend serves `qwen4-35b-a3b-compact` with reasoning off, a 4,096-token budget, and a 120-second model timeout. The selected-game protocol leaves the standard four-game result table untouched.

The first launch produced no effective actions after a PP-OCR worker failure. A second launch ended before the episode finished. A subsequent setup attempt exposed a nullable V8 binding validation failure. The corrected run is `v400-blarglike-verified`.

The corrected episode finished with raw best **3**, normalized **0.00221976**, and **1/1** scoring coverage. It recorded 76 effective actions, 22 model requests, 129 decision timeouts and zero execution errors. The official runtime reached its wall cap at **249.45 seconds of game time** with a 300-second configured budget. Full-episode token totals are unavailable.

Trace-backed checks established CPU exploration before accepted strategy, player and target localization, guidance changing the UCB choice, pursuit and avoidance, gameplay during pending inference, and score and behaviour feedback sent to later requests. The avoidance evidence applies to model-designated threats. The episode did not exercise attack or independent shooting. The movement-settle timer was corrected after the run started and verified in a regression with delayed native completion.

The focused regression suite passed **386 tests**. No matched score-improvement comparison is claimed. The run artifacts and gameplay assessment are under `data/experiments/V4.0.0-GCA-Starter/v400-blarglike-verified/`.

ABTI's original staged report used the generic GPT model expectation for this new profile. The V4-aware configuration check now compares the recorded backend and model configuration and requires Prompt V8. Deterministic replay of the saved episode reports valid configuration and PASS for V8 strategy, CPU visual localization, and guided execution. The replay is published under `abti/v400-blarglike-verified/v4-config-recheck/`. The original investigation remains available with its limited status.
