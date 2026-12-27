# GCA Starter V2.0.31 — Qwen4 reasoning off

## Change

`--reasoning off` now passes `reasoning_effort: "off"` to Qwen4 through Strata.
The CLI also exposes Qwen4's supported `xhigh` level. Qwen4 `medium` is rejected,
as it is not in the Qwen4 Strata template's effort set. `off` and `xhigh` are
rejected for Qwen3.8 and Codex, where this Qwen4-specific support is not
established. Qwen4 still defaults to `low` when `--reasoning` is omitted.

## Validation

CLI tests cover option parsing, backend restrictions, explicit `off` forwarding
and the existing Qwen4 default. The client transmits the selected effort in the
OpenAI-compatible request body. No gameplay benchmark was run.
