# GCA Starter V3.3.8 — Section-aware input compaction

## Change

Converted objective-indicator, gameplay-feedback and current-objective evidence to line-delimited records and added them to the existing request-budget section compactor. The latest objective reading is retained when the current-objective section must be reduced.

## Evaluation

Run: `v338-20261222_235111-gcastarter`, same V3/Qwen4 100-second settings.

| Game | Raw | Normalized | Preparation failures |
|---|---:|---:|---:|
| Asteroid Capitalist | 360 | 0.062500 | 0 |
| Blarglike | 1 | 0.000000 | 3 |
| Cavebots | 99 | 0.165000 | 9 |
| Off Line | 46 | 0.058899 | 0 |

Aggregate normalized score: 0.071600, versus 0.066451 in V3.3.7.

The nine Cavebots failures and three Blarglike failures still exceeded the 3,000-token limit by up to 832 tokens. The ordinary section reductions did not resolve this. V3.3.9 adds a final fallback that retains rules, controls, latest screenshot identity and recent objective evidence while removing optional prose.
