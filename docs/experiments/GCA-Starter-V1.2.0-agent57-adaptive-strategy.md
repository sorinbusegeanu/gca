# GCA Starter V1.2.0 — Agent57-inspired adaptive strategy

## Scope

Adds an opt-in four-strategy controller to the generic GCA Starter path. It is
disabled by default and enabled with `--use-agent57` (also accepted by
`python -m gca.benchmark`). When disabled, the existing Starter arbitration
path remains in use.

## Behavior

- Selects CPU explorer, gameplay VLM, existing hybrid arbitration, or repetition
  in five-second windows using UCB statistics over a rolling 60-second window.
- Requests a screenshot-only visible-score reading asynchronously, no more often
  than every 1.5 game seconds, with bounded concurrent requests and capture-order
  result processing. A reading must provide confident numeric evidence matching
  the quoted visible text; absent, ambiguous, low-confidence, or failed readings
  produce no reward.
- Attributes score deltas across five-second strategy intervals that contain
  confirmed executed actions during the screenshot capture span. Positive intervals
  contribute only those confirmed actions to the bounded replay archive.
- Resets strategy statistics and replay memory at each newly activated episode.
- Continues running the existing CPU explorer and asynchronous gameplay inference
  so every selectable strategy remains available. Reasoning memory is unchanged.

Score extraction uses the configured OpenAI-compatible score endpoint and served
model. With the GameScaling/Qwen backends it defaults to their selected model. With
Codex app-server it uses the GameScaling endpoint and `gamescaling` score model
unless `gcastarter_score_model` is configured. No additional gameplay benchmark
was run, so strategy effectiveness and score impact are unvalidated.

## Validation

Targeted tests cover strategy exploration and reward preference, score parsing,
confidence rejection, timestamp attribution, positive action replay, episode
reset, default-off CLI behavior, policy routing, and trace-backed capability
health.
