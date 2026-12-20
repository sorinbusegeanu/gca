# GCA Starter V2.0.21 — Five-run fast evaluation

Adds `--fasteval5`, mutually exclusive with `--fasteval`. It uses the same fast
game set (Asteroid Capitalist and Off Line), seed 67, and 100 seconds per game by
default. `--duration` overrides the per-game duration. The benchmark runner runs
five repetitions and the CLI reports mean raw and normalized scores per game plus
the mean normalized score across those games. It does not print individual-run
score lines.

Mocked CLI regressions pass. No gameplay run was started.
