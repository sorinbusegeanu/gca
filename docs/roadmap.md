# GCA Roadmap

This is the initial sequence from `AGENTS.md`. Each stage should begin with a
reproducible baseline and be evaluated against the previous version.

| Version | Capability | Status |
|---|---|---|
| V0 | Game2Player VLM baseline, Codex/GPT, two bundled browser games, reproducible evaluation | Implemented in this initiative; results recorded in `docs/experiments/V0.md` |
| V1 | Four GGA practice games, standardized interface, timing and score baseline | Implemented locally; Cavebots evaluator reader and offline competition backend remain blockers (see `docs/experiments/V1.md`) |
| V2 | Local VLM integration and model benchmarking | Planned |
| V3 | Persistent reasoning and visual memory | Planned |
| V4 | Open-loop action macros | Planned |
| V5 | Runtime-generated closed-loop visual controllers | Planned |
| V6 | Asynchronous reasoning and controller execution | Planned |
| V7 | Reusable visual algorithms | Planned |
| V8 | Reusable gameplay controllers and mechanics | Planned |
| V9 | Automated skill acquisition and cross-game transfer | Planned |
| V10 | Online learning and controller optimization | Planned |

Promote capabilities only through explicit initiatives. Preserve V0 configuration and
recordings so future changes can be compared against the same tasks, model settings,
seed, and decision budget.

The independent acquisition initiative follows DS-01–DS-05 without changing these
harness milestones. Its status and commands are in `docs/datasets/roadmap.md` and
`datasets/browser_games_v1/README.md`.
