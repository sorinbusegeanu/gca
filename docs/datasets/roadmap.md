# Dataset roadmap

| Milestone | Validated games | Exit criteria |
|---|---:|---|
| DS-01 | 10 | One per category; complete source, build, offline/headless validation and manifest path |
| DS-02 | 30 | Broader engines and mechanics; 3 per category |
| DS-03 | 50 | Stable task metrics, no-action and reference-policy distributions |
| DS-04 | 100 | Expanded mechanics and engine coverage |
| DS-05 | 200 | 14 development + 3 validation + 3 held-out in every category |

DS-01 is in progress: the live campaign currently reports 72 candidates, 12
qualified, six prepared and six validated. It has not met the ten-game exit
criteria, and full-duration baselines remain outstanding. Refresh this status from
`datasets/browser_games_v1/report.json` after each campaign run.

Raise candidate/game targets and quotas in `datasets/browser_games_v1/config.yaml`;
reuse the same stage runner. Never split related versions of one implementation
across development, validation and held-out. Freeze the manifest version/hash for
each evaluation.
