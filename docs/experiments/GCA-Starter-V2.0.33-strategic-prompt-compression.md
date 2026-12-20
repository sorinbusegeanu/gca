# GCA Starter V2.0.33 — Strategic prompt compression

## Change

- Select at most 30 compatible scripts, prioritizing lifecycle, recent execution,
  prior recommendations and newly registered scripts before diverse gameplay fill.
- Derive compact action notation directly from validated steps, preserving sequence,
  coordinates and each duration (for example `d+LMB(0.5,0.5) 200ms`).
- Group consecutive executions of the same script and retain each timestamp,
  confirmation result and observed visual change.
- Truncate previous findings to 100 words and remove duplicated system/user
  instructions while retaining objectives, control restrictions and response shape.
- Keep ten screenshots sampled one second apart and preserve the executable script
  JSON and strategic response schema.

## Validation

Focused tests cover catalogue priority and diversity, compact action descriptions,
history grouping, findings length, prompt contents and unchanged response schema.
No gameplay benchmark was run; input-token reduction is not measured yet.
