# Dataset roadmap

| Milestone | Validated games | Exit criteria |
|---|---:|---|
| DS-01 | 10 | One per category; complete source, build, offline/headless validation and manifest path |
| DS-02 | 30 | Broader engines and mechanics; 3 per category |
| DS-03 | 50 | Stable task metrics, no-action and reference-policy distributions |
| DS-04 | 100 | Expanded mechanics and engine coverage |
| DS-05 | 200 | 14 development + 3 validation + 3 held-out in every category |

DS-01 is complete: ten validated and registered games, one per category, with
600-second no-action episodes and a completed real-time GPT-6-Luna/medium baseline
(47.128/100 equal-game task progress; 3/10 task successes). The roughly 300-candidate
discovery target and 200-game dataset are later expansion work, not DS-01 exit
criteria. Detailed results are in `docs/datasets/DS-01.md` and
`datasets/browser_games_v1/report.json`.

Raise candidate/game targets and quotas in `datasets/browser_games_v1/config.yaml`;
reuse the same stage runner. Never split related versions of one implementation
across development, validation and held-out. Freeze the manifest version/hash for
each evaluation.
