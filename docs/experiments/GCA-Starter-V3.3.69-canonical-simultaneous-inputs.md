# GCA Starter V3.3.69 — Canonical simultaneous inputs

## Finding

V3.3.68's exact duplicate comparison treated the order of keys and mouse
buttons inside a step as meaningful. Those controls are held simultaneously,
so `[w, a]` and `[a, w]` represent the same physical action and should share one
CPU effectiveness arm.

## Correction

`_same_executable_steps()` now compares script steps in order, but sorts the
simultaneous key and mouse-button members within each step. Other executable
fields remain exact: target position, wheel displacement and duration. The
persistent script format and execution order are unchanged.

## Verification

- New regression for the same two-key action in reversed order failed before
  the correction and passes afterward.
- Existing exact-duplicate and distinct-duration regressions pass.
- Focused gameplay/script/version suites: 307 passed.
- `git diff --check`: passed.
- Independent read-only code review found no blocking defects.
- Exact-setting FastEval3 completed 3/3: raw 183/150/265, normalized mean
  0.332222 (SD 0.098691), response P50/P95 5.157/7.168s. Artifact:
  `data/experiments/v3369-20261224_034745-gcastarter/`.
- Two repetitions recorded 24 alias-to-canonical mappings; the third had no
  duplicate sequence. Postmortem comparison retained V3.3.69: versus V3.3.68
  n=3 mean 0.331111, delta +0.001111, p=0.505882; versus V3.3.60 best n=6
  mean 0.332778, delta -0.000556, p=0.496852. Neither comparison establishes
  a score change; V3.3.60 remains best-performing.
- Matched confirmation completed 3/3: raw 156/160/163, mean 0.266111 (SD
  0.004717), response P50/P95 5.272/6.759s. Artifact:
  `data/experiments/v3369-20261224_041108-gcastarter/`.
- Pooled V3.3.69 n=6 mean 0.299167 (SD 0.072255). Compared with V3.3.68
  n=3 mean 0.331111, delta -0.031944, p=0.281415; compared with V3.3.60
  n=6 mean 0.332778, delta -0.033611, p=0.229233. Neither comparison shows
  significant deterioration; deterministic decision is retain. The first
  batch's 0.332222 mean was not reproduced, so the score effect is unproven.

## Benchmark configuration

```bash
.venv/bin/python tools/gcastarter.py --strategic-prompt v4 --qwen4 --reasoning off --fasteval3 --max-scripts 10 --max-words 100 --llm-freq 10 --sample-freq 0.4 --llm-img 10 --duration 300 --game cavebots --debug
```

Current working V3.3.69 pooled mean is 0.299167 (n=6), versus V3.3.68 at
0.331111 (n=3). Best-performing remains V3.3.60 at 0.332778 (n=6). Score
impact is inconclusive.
