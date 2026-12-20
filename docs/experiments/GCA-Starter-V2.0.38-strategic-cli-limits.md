# GCA Starter V2.0.38 — Strategic CLI parameters

## Change

- Adds `--max-scripts` (default 30) to bound new script proposals per response.
- Adds `--max-words` (default 218) to bound findings per response.
- Adds `--sample-freq SECONDS` (default 0.6) to control strategic screenshot
  sampling cadence.
- CLI values reach runtime screenshot sampling, both prompt variants, the
  generated strict response schema, runtime response validation and benchmark
  configuration records.
- Existing defaults preserve V2.0.37 behavior.

## Validation

Focused tests cover CLI defaults and overrides, benchmark forwarding, dynamic
schema and runtime bounds, prompt interpolation, and configurable screenshot
sampling. No gameplay benchmark was run.
