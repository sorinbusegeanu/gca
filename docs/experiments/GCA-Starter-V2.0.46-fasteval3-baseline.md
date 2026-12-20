# GCA Starter V2.0.46 — FastEval3 baseline

## Configuration

- Games: Asteroid Capitalist and Off Line, three repetitions each.
- Duration: 100 seconds per game; seed 67.
- Model: `qwen4-35b-a3b-compact` through Strata at `127.0.0.1:8080/v1`.
- Reasoning: off; strategic prompt: v2; initial wait: 10 seconds; call interval:
  6 seconds; screenshot sample interval: 0.6 seconds; max scripts: 10; findings:
  50 words.
- Runtime agent: GCA Starter V2 script architecture with the GameScaling backend.

## Results

The complete run is
[`v2046-20261220_140355-gcastarter`](../../data/experiments/GCA-Starter/V2.0.46/v2046-20261220_140355-gcastarter/results.md).
All six scores were present. Asteroid Capitalist averaged raw 540 and normalized
0.093750; Off Line averaged raw 29.667 and normalized 0.037985. The aggregate
normalized average was 0.065868.

The Asteroid Capitalist reports show a repeatable lifecycle weakness: after the
game returned to its Play screen, the title matcher did not recognize the screen
because the completion text differed from the initial instructions. Gameplay
scripts then continued. The observed returned-screen similarity was 0.742–0.792,
below the previous 0.80 threshold; sampled active gameplay stayed below 0.76 before
the terminal transition. The standard lifecycle library also lacked a click inside
the observed lower-center Play button region.

Off Line repeatedly returned to its start screen and resumed, with mixed scores.
Its post-mortem does not establish an additional confirmed lifecycle defect.

## Version snapshot

The restorable implementation, script library, CLI, runtime profile registry and
effective evaluation configuration are in
[`snapshots/V2.0.46/`](snapshots/V2.0.46/).

## Validation status

This is the first completed FastEval3 row in the current ledger, so no earlier
FastEval3 score is available for comparison. The run is the baseline for V2.0.47.
