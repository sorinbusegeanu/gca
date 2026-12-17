# GCA Starter V1.1.4 — official output and latency metrics

The official-runtime result assembler now carries model-response durations from
each episode's authoritative trace into `model_response_latency_s`. It includes
GameScaling/Qwen `model.response` records and Codex app-server terminal events,
including failed and timed-out calls. The runner aggregates those per-episode
samples into the final nearest-rank P99 line, preventing an empty metric caused by
the official runner omitting client-only fields.

The official episode launcher also invokes the timestamped game-start output hook
immediately before each game starts. Both changes are registered as
`V1.1.4-GCA-Starter`; artifacts use `data/experiments/GCA-Starter/V1.1.4/`.

Targeted official trace extraction, launch-hook and Starter output tests pass. No
gameplay benchmark was run.
