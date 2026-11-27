# AGENTS.md

## 1. Project objective

Develop a generalist gaming agent (GGA) capable of playing unfamiliar browser games in real time using visual observations and keyboard/mouse interactions.

The project targets the Generalist Gaming Agent competition and uses Game2Player as its initial technical foundation.

The primary objective is to maximize gameplay performance and generalization across unseen games through incremental harness improvements.

## 2. Architectural direction

The architecture should progressively combine:

- Game2Player's browser runtime, environment management, model integration and evaluation infrastructure.
- VISTA-inspired visual memory, inspection and persistent reasoning.
- AutoPILOT-inspired action macros and runtime-generated closed-loop Python controllers.
- Asynchronous strategic reasoning and real-time controller execution.
- Reusable visual algorithms, game mechanics and gameplay controllers.
- Automated skill acquisition and cross-game knowledge transfer.
- Online learning and controller optimization.

These capabilities represent the architectural direction. Implement them incrementally according to approved development initiatives.

## 3. Development methodology

Follow an incremental, experiment-driven approach inspired by VISTA.

- Establish a reproducible baseline before introducing architectural improvements.
- Introduce one meaningful capability per experiment.
- Formulate a clear hypothesis for each architectural change.
- Evaluate improvements against the previous baseline.
- Preserve successful implementations and experiment configurations.
- Investigate regressions using recorded gameplay sessions.
- Prioritize improvements supported by measurable results.
- Introduce additional abstractions and complexity when justified by demonstrated requirements.

## 4. Repository guidelines

Inspect the existing Game2Player implementation before designing or modifying components.

Reuse existing capabilities where technically appropriate. Extend established interfaces and maintain compatibility with existing functionality.

The existing repository conventions include:

- Game environments: `games/benchmark/`
- Game definitions: `catalog/games/`
- Task definitions: `catalog/tasks/`
- Policies and probes: `harnesses/policy/`
- Model profiles: `catalog/models/`
- Agent integrations: `agents/`
- Agent development skills: `.agents/skills/`
- Working files and caches: `.cache/`
- Trajectories and datasets: `data/`

Use `env.GameLauncher` and `env.BrowserGameManager` for existing Game2Player environments.

Use the project's Python environment for all commands and dependency management.

Preserve applicable upstream licenses and third-party notices.

Keep credentials, usernames and private endpoints outside committed source files.

Perform commits, pushes and uploads only when explicitly requested.

## 5. Model independence

Maintain a model-independent harness supporting interchangeable inference backends.

Initial development should support:

- Codex CLI and Codex app-server with OpenAI GPT models.
- OpenAI-compatible local inference endpoints.
- Game2Player-4B and Game2Player-9B.
- Additional multimodal models through configurable profiles.

Keep model selection, reasoning effort, context limits and inference parameters configurable.

Cloud models may be used for development, experimentation and automated skill acquisition.

The competition execution environment must support fully offline inference.

## 6. Gameplay interface

Establish a standardized gameplay interface supporting:

- Game descriptions and control instructions.
- Raw visual observations.
- Observation timestamps.
- Keyboard and mouse actions.
- Action durations and sequences.
- Remaining gameplay time.
- Episode lifecycle management.

The competition agent derives its understanding of the environment from permitted visual observations and game instructions.

Internal game state may be used by isolated benchmark evaluators for scoring and validation.

Maintain strict separation between evaluation information and information accessible to the gameplay agent.

## 7. Real-time execution

Treat model reasoning and game execution as independent activities.

The architecture should progressively support:

- Precise input timing.
- Open-loop action sequences.
- Closed-loop visual controllers.
- Continuous observation and action execution.
- Background strategic reasoning.
- Controller interruption and replacement.
- Detection of stagnation, failure and significant environmental changes.

Measure observation latency, inference latency, action latency and controller execution performance.

Runtime-generated code must execute within a controlled environment exposing only permitted capabilities, with resource limits and reliable termination.

## 8. Reusable gameplay intelligence

Develop reusable capabilities based on observed requirements across multiple games.

Organize accumulated intelligence into:

- Visual perception algorithms.
- Object detection and tracking.
- Game mechanics and physics models.
- Gameplay controllers.
- Navigation and planning algorithms.
- Strategy knowledge.
- Reward extraction and optimization.

Components should expose documented interfaces, configurable parameters, applicability conditions and tests.

Promote game-specific solutions into reusable components when their functionality can be generalized and validated across games.

Support retrieval, composition, configuration and adaptation of previously developed capabilities.

## 9. Benchmarking

Maintain a unified evaluation framework supporting:

- Official GGA practice games.
- Game2Player PlayerBench.
- Additional independent browser games.

Maintain separate development, validation and held-out evaluation game collections.

Use consistent model configurations, execution budgets and scoring protocols when comparing harness versions.

Record at minimum:

- Per-game normalized score.
- Aggregate benchmark score.
- Model inference calls and token consumption.
- Observation, inference and action latency.
- Controller execution statistics.
- Failures and recovery events.
- Gameplay recordings and experiment configurations.

Evaluate generalist capabilities using the same agent execution path across games.

Preserve held-out games for independent generalization assessment.

## 10. Engineering standards

- Prefer simple, modular and maintainable implementations.
- Use typed interfaces for core architectural components.
- Centralize configuration and avoid hardcoded environment-specific settings.
- Provide structured logging and actionable error messages.
- Implement automated tests for critical functionality.
- Validate changes through tests and relevant gameplay experiments.
- Document architectural decisions, assumptions and known limitations.
- Maintain backward compatibility where practical.
- Update relevant documentation when functionality changes.

## 11. Initial development roadmap

Implement the project incrementally:

| Version | Capability |
|---|---|
| V0 | Reproducible Game2Player baseline with Codex and GPT |
| V1 | GGA environment integration and standardized evaluation |
| V2 | Local VLM integration and model benchmarking |
| V3 | Persistent reasoning and visual memory |
| V4 | Open-loop action macros |
| V5 | Runtime-generated closed-loop visual controllers |
| V6 | Asynchronous reasoning and controller execution |
| V7 | Reusable visual algorithms |
| V8 | Reusable gameplay controllers and mechanics |
| V9 | Automated skill acquisition and cross-game transfer |
| V10 | Online learning and controller optimization |

Treat this roadmap as an initial architectural direction. Refine priorities based on experimental results.

## 12. Working instructions

For each assigned initiative:

1. Inspect the relevant existing implementation and documentation.
2. Identify reusable components and dependencies.
3. Implement the requested capability within the existing architecture.
4. Add or update tests.
5. Execute relevant validation.
6. Update documentation.
7. Report implementation results, test results, architectural decisions and remaining issues.

Maintain a clear distinction between implemented, experimentally validated and planned capabilities.

Execute only the initiatives requested by the project owner.