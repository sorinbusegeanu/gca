# GCA Roadmap

This roadmap refines the initial sequence in `AGENTS.md` based on the recorded V0/V1
results and the V1.1 architecture review. Each stage begins with a reproducible baseline
and is evaluated against the previous version. Implemented interfaces are distinguished
from completed or experimentally validated capabilities.

| Version | Capability | Status |
|---|---|---|
| V0 | Game2Player baseline | Implemented and measured; `docs/experiments/V0.md` |
| V1 | GGA integration and synchronous GPT baseline | Implemented and measured locally; supplemental Cavebots score backfill gives 4/4 coverage; official-runtime parity remains limited; `docs/experiments/V1.md` |
| V1.1 | Architecture alignment, Cavebots rendering/scoring repair, and standard baseline | Corrected Cavebots evaluator and complete standard four-game baseline recorded; `docs/experiments/V1.1.md` |
| V2 | Autonomous CPU adaptive explorer (F1, F2, F4, F6–F9) | Implemented; 83 tests pass; DS-01 smoke 10/10; standard 4×600 s baseline recorded as V2-final in `docs/benchmark-results.md` and analyzed in `docs/experiments/V2.md` |
| V3 | Asynchronous VLM integration and action arbitration (F5, F7) | Shared hybrid runtime implemented; V3-A 4×600 s baseline complete; V3-B/C profiles configured but local inference unvalidated; `docs/experiments/V3.md` |
| V4 | Compact action language and macros (F6, F7) | Implemented and measured; 4×600 s benchmark complete at 0.113274; GPT emitted no programs; see `docs/experiments/V4.md` |
| V4.1 | Macro activation and discrete input semantics (F4, F6–F8) | Implemented and measured; Blarglike press/restart diagnostic passes; standard 4×600 s benchmark 0.165781; model adherence and navigation remain limitations; see `docs/experiments/V4.1.md` |
| V5 | Temporal visual memory, action effects and persistent strategy (F1–F6, F8–F9) | Implemented and measured; standard 4×600 s aggregate 0.094033; 96.76% structured response validity; `docs/experiments/V5.md` |
| V5.1 | Correctness, execution reliability and regression fixes | Implemented; 132 tests pass; corrected 4×600 s baseline complete at 0.127105; `docs/experiments/V5.1.md` |
| V6 | Runtime-generated closed-loop controllers (F4–F8) | Implemented and measured; corrected standard aggregate 0.130329; `docs/experiments/V6.md` |
| V6.1 | Closed-loop correctness and runtime reliability | Ownership/arbitration, lifecycle, validation and attribution corrections; full unit/regression suite 159 passed. No new gameplay benchmark; `docs/experiments/V6.1.md` |
| V6.2 | Remaining controller correctness fixes | Strategic termination provenance, absolute decision deadlines, same-interval CPU fallback, applicability phases, bounded cleanup and macro lifecycle accounting; unit-test validation only; `docs/experiments/V6.2.md` |
| V6.3 | Local Game2Player-4B compatibility | Native Qwen protocol adapter and constrained structured-response feasibility; benchmark artifacts and compatibility limits in `docs/experiments/V6.3.md` |
| V6.4 | Local response modes and arbitration correctness | Implemented; 196 regression tests and native/compact local smokes pass. Compact model macros remain invalid often enough to defer the standard benchmark; `docs/experiments/V6.4.md` |
| V6.5 | Benchmark observability and trace analysis | Implemented across GGA and automated V0 sessions; 205 tests pass; CPU smoke reports 6.91 ms writer overhead in 10 s; legacy V6.4 artifacts render through marked reconstruction; `docs/experiments/V6.5.md` |
| V6.6 | Live benchmark observability dashboard | Implemented as a separate read-only FastAPI/SSE process with historical replay; V7 remains next gameplay milestone; validation and overhead in `docs/experiments/V6.6.md` |
| V7 | Strategic coaching and event-driven reflection (F5, F8, F9) | Implemented and measured; standard 4×600 s aggregates: Game2Player-4B 0.089392, GPT-6-Luna medium 0.113557; below prior GPT baselines; see `docs/experiments/V7.md` |
| V7.1 | Typed macro response contract and deterministic compilation (F6, F7) | Implementation and regression suite complete; GPT macro smoke passed 2/2; 4B/SGLang did not propose a macro; standard benchmark stopped at owner's request (partial first game only); `docs/experiments/V7.1.md` |
| ABTI (post-V7.1 workflow) | Automated benchmark, trace analysis and improvement recommendations | Initial 300-second V7 reference and historical trace analysis; mandatory evaluation path for subsequent functional development |
| V8.0 | Structured objective understanding (F1) | Development benchmark complete; aggregate regressed against V7.1, with objective correctness and resource-importance gaps; `docs/experiments/V8.0.md` |
| V8.1 | Visual lifecycle management and action rejection feedback (F2, F4, F7–F9) | VLM visual-finding contract and CPU-reusable episode signatures implemented; focused tests pass. Benchmark was stopped at owner's request and was not rerun; impact remains unmeasured. `docs/experiments/V8.1.md` |
| V8 | Reusable visual algorithms and structured world modelling (F2, F3) | Knowledge types established; algorithms/model planned |
| V9 | Mechanics discovery and reusable controller library (F4, F6) | Planned |
| V10 | Objective-aligned reward extraction (F8) | Planned |
| V11 | Controller optimization and cross-game skill transfer (F9) | Planned |

Keep local VLM benchmarking and dataset acquisition as independent workstreams. Model
training is outside the current roadmap. Promote capabilities only through explicit
initiatives. Preserve V0/V1 configurations and recordings so future versions can be
compared under the same game set, model profile, seeds, budgets and scoring protocol.

The independent acquisition initiative follows DS-01–DS-05 without changing these
harness milestones. Its status and commands are in `docs/datasets/roadmap.md` and
`datasets/browser_games_v1/README.md`.
