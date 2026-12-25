# GCA Starter V3.4.7 — Qwen4 notebook settings

## Scope

Align the Qwen4 Kaggle notebook's strategic configuration with the requested
local GCA Starter settings. Fix the standalone policy's ignored reasoning and
history configuration so the notebook values reach the GameScaling client.

## Changes

- Set prompt V6, reasoning off, 10 scripts, 100 findings words, 12-second
  strategic cadence, 0.6-second screenshot sampling, and 10 images per request.
- Make the standalone policy read `gamescaling_reasoning` and
  `gamescaling_history_len` instead of hard-coding both client options.
- Package the policy in source dataset `zodrak/gcastarter-v3-4-7-source` and
  update the V3.4.7 notebook's source reference and integrity metadata.

## Validation

The focused regression reproduced reasoning being forced on, then passed after
the policy fix. Policy construction and notebook/source-manifest contract tests
pass. No Kaggle execution, submission, or gameplay benchmark was run; gameplay
impact is unvalidated. The prepared source dataset remains local and has not
been uploaded to Kaggle.
