# Browser game datasets

The acquisition workstream is independent of model/harness iteration. It uses
Game2Player Scout and Builder through `tools.dataset.pipeline` and stores manifests
and qualification state under `datasets/`.

- [Architecture](architecture.md) describes boundaries and stage contracts.
- [Roadmap](roadmap.md) describes DS-01 through DS-05.
- [DS-01](DS-01.md) records the pilot and its evidence.
- [`browser_games_v1/`](../../datasets/browser_games_v1/README.md) has commands and
  the machine-readable configuration.

Current DS-01 status is in progress. The latest checked ledger contains 77
candidates, 5 qualified, 6 prepared and 6 validated games. The six have completed
600-second no-action baselines; full-duration reference-agent runs and the ten-game
exit criterion remain outstanding. Treat
`datasets/browser_games_v1/report.json` and `report.md` as the live counts.

Do not expose `game_api.js`, evaluator output, internal annotations, or scoring state
to gameplay agents. Keep source licenses and attribution with every acquired game.
