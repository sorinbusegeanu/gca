# GCA Starter V3.3.68 — Reuse exact executable scripts

## Finding

Strategic response corpora from the two V3.3.67 FastEval3 batches contained
322 proposed scripts. Normalizing to canonical executable steps found 27
duplicates under different IDs. Since CPU effectiveness is associated with
script IDs, exact duplicates create separate arms for the same behavior and
fragment the evidence used by UCB selection.

## Change

Strategic response validation now maps a new script ID to an existing library
ID when the validated ordered steps are exactly equal. Duplicate scripts are
not registered as new arms. The response trace records each duplicate-to-canonical
ID mapping. Different actions, sequences, coordinates, controls or durations
remain distinct. The persistent library schema is unchanged.

## Verification

- A focused regression checks that an exact duplicate reuses the existing
  canonical script while a distinct-duration action is registered separately.
- Focused gameplay, script and version suites: 306 passed.
- `git diff --check`: passed.
- Exact-setting Cavebots FastEval3 completed 3/3: raw scores 223/224/149,
  normalized mean 0.331111 (SD 0.071693), response P50/P95 5.390/7.361s.
  Artifact: `data/experiments/v3368-20261224_032628-gcastarter/`.
- The three traces recorded 18 duplicate-to-canonical aliases, confirming the
  runtime path was exercised. Postmortem comparison retained V3.3.68: versus
  V3.3.67 pooled n=6 mean 0.285278, delta +0.045833, p=0.806524; versus
  V3.3.60 best n=6 mean 0.332778, delta -0.001667, p=0.487989. No score
  improvement is established; V3.3.60 remains best-performing.
- Review found a low-priority gap: permuted key or button arrays could still
  represent the same simultaneous inputs but compare unequal. V3.3.69 now
  normalizes simultaneous input order before duplicate comparison.

## Benchmark configuration

```bash
.venv/bin/python tools/gcastarter.py --strategic-prompt v4 --qwen4 --reasoning off --fasteval3 --max-scripts 10 --max-words 100 --llm-freq 10 --sample-freq 0.4 --llm-img 10 --duration 300 --game cavebots --debug
```

Current working candidate V3.3.68 has mean 0.331111 (n=3), compared with
V3.3.67 pooled mean 0.285278 (n=6). Best-performing remains V3.3.60 at
0.332778 (n=6). V3.3.58 baseline is 0.265000 (n=3). A score improvement is
not established.
