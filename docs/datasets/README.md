# Browser game datasets

The acquisition workstream is independent of model/harness iteration. It uses
Game2Player Scout and Builder through `tools.dataset.pipeline` and stores manifests
and qualification state under `datasets/`.

- [Architecture](architecture.md) describes boundaries and stage contracts.
- [Roadmap](roadmap.md) describes DS-01 through DS-05.
- [DS-01](DS-01.md) records the pilot and its evidence.
- [BENCH-01](../bench_01.md) records the ten-game reference benchmark and outcomes.
- [`browser_games_v1/`](../../datasets/browser_games_v1/README.md) has commands and
  the machine-readable configuration.

DS-01 has ten selected games, one per category, validated through 600-second
headless/offline no-action episodes and evaluated with the real-time GPT-6-Luna/medium
V0 player. The reference run scored 47.128/100 mean task progress with 3/10 tasks
completed. The current manifest and `datasets/browser_games_v1/report.json` /
`report.md` are the live dataset evidence.

Do not expose `game_api.js`, evaluator output, internal annotations, or scoring state
to gameplay agents. Keep source licenses and attribution with every acquired game.
