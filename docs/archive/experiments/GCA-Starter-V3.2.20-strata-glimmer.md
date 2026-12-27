# GCA Starter V3.2.20 — Strata Glimmer model

GCA Starter adds `--glimmer` as an opt-in strategic model selector for Meta Muse-Glimmer 1.5 30B. The runner uses the Strata OpenAI-compatible endpoint at `http://127.0.0.1:8080/v1` and Strata's local model ID `glimmer-nvfp4`. It uses the existing Gamescaling client and strategic prompt configuration. The default strategic model, CPU mode, and existing Qwen and Codex selectors are unchanged.

Strata's local model registry lists `glimmer-nvfp4` as present. During validation, the currently running `/v1/models` endpoint advertised only Qwen4, so model preflight will correctly reject `--glimmer` until Strata serves the Glimmer profile.

Validation: focused CLI, model-client, runner endpoint-selection and version-registry tests pass. No gameplay evaluation was run; gameplay score and model quality are unvalidated.
