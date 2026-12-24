# GCA Starter V3.3.82 — Concise postmortem

## Change

Removed the redundant `Evidence references` chapter from rendered postmortem Markdown. Structured evidence references remain in `postmortem.json` for programmatic analysis.

## Validation

The postmortem regression verifies that the chapter and its screenshot/path dump are absent from Markdown while evidence references remain in JSON. Focused postmortem and version-registry tests pass.

No gameplay benchmark was run; gameplay behaviour is unchanged.
