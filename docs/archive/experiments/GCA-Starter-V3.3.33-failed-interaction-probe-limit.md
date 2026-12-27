# GCA Starter V3.3.33 — Limit repeated failure probes

## Evidence and hypothesis

V3.3.32 Cavebots postmortems repeatedly report several similar spatial probes
following explicit `can't dig here` / `Unreachable block` messages. One run
contained 14 left-clicks in 6.36 seconds; generated responses contained repeated
coordinate variants and the run did not establish a verified economy or defense
loop. V3.3.32 already told the model not to create near-coordinate variants,
but the model treated each proposed position as a new target.

Hypothesis: limiting the response to one new probe from a failed interaction
family before reassessment will reduce repeated ineffective input bursts across
games while preserving CPU execution and the existing recommendation schema.

## Change

The V3 strategic system prompt now says that after explicit failed interaction
feedback it may propose at most one new probe using that action family, then
must wait for its result; it must not emit a coordinate sweep. No game-specific
logic, runtime action filtering, response schema, controls, scheduling, or CPU
selection was changed.

## Validation

- Focused prompt and version registry tests: 2 passed.
- Benchmark command: `.venv/bin/python tools/gcastarter.py --strategic-prompt v3 --qwen4 --reasoning off --max-scripts 10 --max-words 100 --llm-freq 10 --sample-freq 1 --duration 300 --debug --game cavebots`
- V3.3.32 matched scores so far: raw 296, 179, 194; mean normalized 0.3711111111111111. V3.3.31 baseline: raw 191 / 0.31833333333333336 (one run).
- V3.3.33 matched run: pending.

## Version

- GCA Starter version: `V3.3.33`
- Benchmark profile label: `V3.3.33-GCA-Starter`

## Result

The supplied run completed at raw 168 / normalized 0.28, below the V3.3.31
baseline (191 / 0.318333) and V3.3.32 three-run mean (223 / 0.371111). It
recorded two confirmed restarts, but no verified economy/build loop. Raw responses
continued to return multiple left-click variants after failure feedback (for
example answers 1–3, 6 and 10); the one-probe instruction was not followed.

Decision: revert this added prompt restriction. V3.3.34 restores the V3.3.32
prompt, retaining its action/control consistency correction. The exact V3.3.34
run will confirm the rollback state; V3.3.33 remains registered with its actual
run and is not relabeled.
