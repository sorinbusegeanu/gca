# GCA Starter V1.2.2 rollback

## Decision

Restore GCA Starter's V1.2.2 gameplay architecture as the current default at the
owner's request. The V1.3 and V1.4 implementations and their result rows remain
historical; they are not relabeled or treated as the active implementation.

## Restored behavior

- The generic CPU explorer, GameScaling-style asynchronous proposals, Codex
  app-server option, arbitration, and optional Agent57 score-driven strategies
  come from the V1.2.2 snapshot.
- `--duration` controls seconds per game and defaults to 300.
- `--model gamescaling`, `--model qwen3.5-0.8B`, and `--model codex` are
  supported. Qwen uses the existing GameScaling action protocol and inference
  route; the V1.4 dedicated Qwen JSON adapter is removed.
- The V1.2.1 raw debug evidence behavior is retained, including direct directory
  copying into the ABTI run directory without ZIP creation and `sysout.md`.
- Run IDs retain the `YYYYMMDD_HHMMSS` form and CLI output includes the Starter
  version.

## Validation and performance status

Targeted policy, adaptive-strategy, debug, adapter, and capability-health tests
cover the rollback. No gameplay benchmark was run for this restoration, so its
score performance is unvalidated. Historical benchmark rows remain unchanged.
