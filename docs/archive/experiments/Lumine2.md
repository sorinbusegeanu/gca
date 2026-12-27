# Lumine 2 standalone GGA profile

This is an opt-in gameplay profile. `lumine2` uses the official Lumine 2
OpenAI-compatible request/session protocol as the sole gameplay decision policy
behind the pinned official GGA runtime. `lumine2-cpu` retains Lumine as the gameplay
policy and adds the existing CPU lifecycle, visual monitoring and recovery
capabilities. The existing hybrid profile and Kaggle specialist routing are unchanged.

Run the focused profile with:

```bash
.venv/bin/python -m gca.benchmark \
  --suite gga-practice --agent lumine2-cpu --games blarglike \
  --benchmark-version V10.2.70-lumine2-cpu --lumine2-model Lumine2-EN \
  --seed 67 \
  --duration-s 60 --workers 1 --artifact-profile diagnostic --abti-debug
```

The endpoint comes from `MODEL_API_URL` or `MODEL_BASE_URL`; the default is
`http://localhost:8000`. The profile calls `/health`, resets the server session at
episode start and transition, and holds one official game/mode system prompt constant
for all requests in an episode. Prompt construction uses public metadata from the
first observation (`game_id`, title, genre, description, and controls); no matching
game prompt file or extra model call is required. Missing fields use visible-screen
inference guidance. Each request carries the current screenshot only; the server
retains reasoning history. Screenshots follow the official client policy: preserve
aspect ratio, cap at 1280×720, never upscale, and JPEG encode.
One shared English prompt body from the official Cyberpunk 2077 prompt is composed
with the game's public controls, description and objective. The official English
`instant.en.txt` or `reasoning.en.txt` mode template is appended unchanged, then its
objective and server-reported reasoning-history placeholders are filled. The four
curated game prompt files remain reference material outside the default runtime
path. Prompt composition traces store metadata availability and a prompt fingerprint,
not the full prompt or game description.
This change is registered as V10.2.68-lumine2 and documented in
[V10.2.68-lumine2](V10.2.68-lumine2.md); it does not replace the overall GCA
default agent or benchmark profile.
Benchmark summaries use the adapter's persisted inference-call and HTTP-latency
metrics when generic model trace events are absent. Token usage is reported as N/A
when the Lumine endpoint does not provide it.

Two V10.2.64 regression runs used the running reasoning server (`force_thinking_steps=30`,
`action_window_frames=120`, 15 retained reasoning rounds, BF16 KV). Health was checked
before each game runner started. The first run scored raw 0 and exposed a high empty-action
rate and summary accounting gaps. After fixing trace de-duplication and completed-sequence
accounting, `lumine2_blarglike_60_seed67_corrected2` scored raw 0 (normalized 0.0). It
recorded 126 calls, including 97 valid empty action blocks and 29 blocks with input;
there were 41 GGA decision-budget timeouts and no execution errors. HTTP latency averaged
210 ms (p95 241 ms). The official trace confirmed 251 physical key dispatch events
(`w`, `a`, `s`, `enter`, and `space`) and 7 completed native action chunks. ABTI reports
the profile valid, counts all 126 attempts once, treats empty outputs as successful model
responses, and separates decision timeouts from inference failures. The score and empty
action rate show gameplay performance remains poor.

The pinned GGA protocol exposes wheel input as a standalone `scroll` tool and has no
wheel field in sequence steps. The adapter sends Lumine wheel-only chunks through that
tool and rejects a chunk that combines wheel and keyboard/button input, since the current
GGA interface cannot represent both atomically.

Each native slice becomes one validated official GGA sequence step with a 33 ms
duration. The final held state is retained until the next action replaces it. In
`lumine2-cpu`, CPU lifecycle and recovery actions use public game controls and visual
evidence; a zero-duration neutral sequence step releases the previous owner's input
before a handoff. The CPU monitor runs against the latest screenshot while a Lumine
request is pending. If CPU takes control, the pending Lumine response is discarded
and inference resumes from the latest observation without resetting the Lumine
session. Episode boundaries continue to reset the session as before.

The `lumine2-cpu` working mode is registered as V10.2.70 and documented in
[V10.2.70-lumine2-cpu](V10.2.70-lumine2-cpu.md). Its score is unvalidated until a
separate gameplay benchmark is run.

The 60-second Blarglike run `20261215T113255Z` completed with raw score 1 and
normalized score 0.0. It recorded 133 Lumine inference calls (mean HTTP latency 202 ms,
p95 224 ms), 29 decision timeouts, and no execution errors. The trace shows 108 of 127
agent decisions with empty inputs. ABTI analysis remains pending. The implementation
profile identity is
`V10.2.63-lumine2`; it does not replace the current default benchmark profile. The
previous `V10.2.61-lumine2` and `V10.2.62-lumine2` labels remain available for
historical profile identity.

The V10.2.65 screenshot optimization and blocked matched-run attempt are recorded
in [V10.2.65-lumine2](V10.2.65-lumine2.md). The V10.2.66 prompt refactor is
recorded in [V10.2.66-lumine2](V10.2.66-lumine2.md); the V10.2.67 all-game ABTI
run and action-response counts are recorded in [V10.2.67-lumine2](V10.2.67-lumine2.md).
The V10.2.67 seed-67 four-game run scored aggregate normalized 0.039742 and
recorded 296 non-empty action responses out of 663 raw action responses; ABTI
completed with limited investigation status.
The matched 180-second follow-up scored 0.063103 aggregate and recorded 909
non-empty responses out of 1,963 raw action responses; see the V10.2.67 experiment
record for per-game scores and ABTI findings.
The subsequent 180-second run with server `force_thinking_steps=15` scored 0.089871
aggregate. The server also had VIT FP8 optimizations enabled in that run, so its
score change cannot be attributed to the thinking-step setting alone.
V10.2.68's dynamic prompt smoke scored 0.053713 aggregate and ABTI confirmed prompt
composition in all four episodes; the server settings differed from the earlier
runs, so gameplay improvement remains unvalidated. See its experiment record.
V10.2.71 adds image-coordinate mouse guidance, explicit public click-to-start
handling, and a null-safe first action dispatch. Its 30-second Asteroid smoke
entered gameplay at 25.8 seconds. The standard four-game 300-second seed-67 run
scored 0.143648 aggregate (Asteroid 100, Blarglike 1, Cavebots 299, Off Line 46);
the live server used 20 thinking steps, so this is not a matched comparison with
earlier prompt runs. See [V10.2.71-lumine2](V10.2.71-lumine2.md).
The V10.2.72 CPU-assisted 300-second rerun completed at 0.078360 aggregate
(Asteroid 490, Blarglike 1, Cavebots 94, Off Line 56). CPU assistance improved
Asteroid and Off Line, matched Blarglike, and reduced Cavebots; the aggregate was
below standalone V10.2.71. The run also fixed a lifecycle-transition trace crash
that ended the initial CPU attempt before Off Line completed. See
[V10.2.72-lumine2-cpu](V10.2.72-lumine2-cpu.md).
