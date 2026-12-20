# GCA Starter V2.0.24 — Qwen4 compact model ID

## Change

Updates the current `--qwen4` backend selection and CLI help text to use
`qwen4-35b-a3b-compact` at the existing Strata endpoint. The Qwen4 selection test
checks the new ID at both model preflight and inference configuration boundaries.

The V2.0.15 record remains unchanged as historical documentation of the model ID
used at that time.

## Validation

- Focused GCA Starter CLI and version-registration tests passed.
- No live `/v1/models` preflight or gameplay run was performed.
- Gameplay score impact is unvalidated.
