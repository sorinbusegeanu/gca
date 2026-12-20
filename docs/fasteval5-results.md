# Fast evaluation score history

Five-run fast evaluation averages. Both recorded versions used seed 67, 100
seconds per game, Asteroid Capitalist and Off Line, GPT-6 Luna Medium, and
strategic prompt v2. The aggregate is the unweighted mean of the two game-level
normalized averages.

| Iteration | Version | Change | Asteroid Capitalist avg. | Off Line avg. | Aggregate normalized avg. |
|---:|---|---|---:|---:|---:|
| 1 | V2.0.21 | Added `--fasteval5` five-run reporting | 0.080208 | 0.034315 | 0.057262 |
| 2 | V2.0.22 | Retry lifecycle recovery after a two-second cooldown | 0.084028 | 0.029706 | 0.056867 |

## Evaluation artifacts

- [V2.0.21 five-run results](../data/experiments/GCA-Starter/V2.0.21/v2021-20261220_063304-gcastarter/results.json)
- [V2.0.22 five-run results](../data/experiments/GCA-Starter/V2.0.22/v2022-20261220_070827-gcastarter/results.json)

V2.0.23 changes repeated-run aggregate reporting only and has not been evaluated
with `--fasteval5`, so it has no score row.

The retained V2.0.21 and V2.0.22 run folders contain configurations, traces,
screenshots and reports, but no exact source snapshots. Future self-optimization
iterations must preserve the implementation, prompt files and script library in
a restorable snapshot alongside each evaluated version's artifacts.
