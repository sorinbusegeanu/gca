# GCA Starter V2.1.13 — Runtime frame evidence

## Source and scope

The installed official GGA runtime's `official_kaggle_gga/gga/inputs.py` `schedule()` rounds each cumulative duration in frames with Python's exact rational `round(Fraction(...))`, including ties-to-even. This correction uses that rule for adapter and verifier timing.

## Changes

- Added a shared `quantize_duration_frames(duration_ms, fps)` helper using exact fractions and ties-to-even.
- Applied the helper to canonical input-slice frame offsets, physical dispatch timestamps, total program duration, and termination-frame calculation. Termination is `start_frame + quantized_duration_frames`, so an odd starting frame does not change the requested duration.
- Execution verification now compares native execution and physical hold duration with the same quantized frame count.
- Running execution-feedback rows with held keys/buttons and observation-frame evidence join the physical hold timeline. Contradictory or missing controls during an active combined hold produce a mismatch. A legitimate release at the quantized endpoint remains valid.
- Lifecycle frame duration continues to use FPS from `observation.public_info`.

## Validation

Regression cases cover 75 ms from both odd and even start frames, 225 ms across cumulative chunks, and empty runtime-held input during execution. Adapter, verifier, V2 policy and version-registry suites pass (225 tests). Gameplay score impact is unvalidated; no benchmark was run.
