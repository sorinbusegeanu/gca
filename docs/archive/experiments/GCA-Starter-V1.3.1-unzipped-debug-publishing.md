# GCA Starter V1.3.1 — Raw debug directory publishing

## Change

Changed `--debug` publishing to copy the raw `gcastarter_debug/` evidence tree
directly into `abti/<run-id>--V1.3.1-GCA-Starter/`, next to `sysout.md`. The
runner no longer creates or copies a ZIP. The offline analyzer accepts the copied
directory directly:

```bash
.venv/bin/python -m tools.gcastarter_analysis abti/<run-id>--V1.3.1-GCA-Starter/gcastarter_debug
```

The default gameplay path is unchanged when `--debug` is omitted. No gameplay
benchmark was run, so score impact is unvalidated.

## Validation

Focused debug runner tests verify raw files are present in both the experiment
output and the ABTI mirror, `sysout.md` is copied alongside them, and no ZIP file
is created by publishing.
