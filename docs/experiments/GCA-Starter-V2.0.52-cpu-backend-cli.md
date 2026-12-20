# GCA Starter V2.0.52 — CPU backend CLI

## Defect

`tools.gcastarter --cpu` selected backend `cpu`, but the shared benchmark parser accepted only `gamescaling` and `codex_app_server`. FastEval therefore exited with an argparse invalid-choice error before gameplay started.

## Correction

The benchmark parser now accepts `cpu`. CPU-only runs record the CPU backend and omit GameScaling endpoint configuration. The existing `--cpu` behavior remains in GCA Starter: CPU script selection runs without model initialization or inference calls.

## Validation

A focused regression drives `tools.gcastarter.main` with `--cpu --fasteval`, verifies the backend/model arguments and asserts model preflight is never called. Gameplay was not run; score impact is unvalidated.
