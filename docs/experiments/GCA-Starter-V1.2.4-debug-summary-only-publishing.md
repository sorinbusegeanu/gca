# GCA Starter V1.2.4 — summary-only ABTI publishing

## Change

GCA Starter debug mode still writes raw prompts, responses, events and screenshots to the local experiment output. Publishing into `abti/<run-id>--V1.2.4-GCA-Starter/` now copies only `sysout.md` and root-level Markdown files whose names include `summary`. The `gcastarter_debug` evidence tree and its screenshots are not copied into ABTI.

The debug CLI help text now distinguishes local raw evidence from published summaries. Starter and benchmark identifiers advance to V1.2.4 under the project's versioning rule.

## Verification

Targeted publisher tests verify raw debug files remain local and the ABTI directory contains only the selected summary Markdown files. No gameplay benchmark was run; score impact is not applicable to this artifact-publication change.
