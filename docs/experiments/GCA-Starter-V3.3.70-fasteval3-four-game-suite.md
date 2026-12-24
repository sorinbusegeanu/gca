# GCA Starter V3.3.70 — FastEval3 uses all four official games

## Change

`--fasteval3` now defaults to three repetitions for all four official practice
games: Asteroid Capitalist, Blarglike, Cavebots and Off Line. An explicit
`--game <id>` still narrows the suite to one game. `--fasteval` and
`--fasteval5` retain their existing two-game default set.

## Verification

- The FastEval3 runner regression failed before the change because its selected
  game IDs were only `asteroid_capitalist,off_line`; it now asserts all four
  games and their per-game averages.
- Related FastEval, FastEval5 and version registration tests: 5 passed.
- No gameplay benchmark was run; this is evaluation-suite selection behavior.

## Example

```bash
.venv/bin/python tools/gcastarter.py --strategic-prompt v4 --qwen4 --reasoning off --fasteval3 --max-scripts 10 --max-words 100 --llm-freq 10 --sample-freq 0.4 --llm-img 10 --duration 300 --debug
```

This runs 12 episodes: three repetitions per game. Add `--game cavebots` to
run only Cavebots three times.
