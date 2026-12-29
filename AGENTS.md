# AGENTS.md

## 1. Project objective

Develop a generalist gaming agent (GGA) capable of playing unfamiliar browser games in real time using visual observations and keyboard/mouse interactions.

The project targets the Generalist Gaming Agent competition and uses Game2Player as its initial technical foundation.

The primary objective is to maximize gameplay performance and generalization across unseen games through incremental harness improvements.

### Generalist ownership and Kaggle boundary

- GCA is the generalist gaming agent for known and previously unseen games. Gameplay decisions made by GCA must originate from GCA's own decision-making mechanisms, with skills operating as reusable capabilities under GCA's control.
- Local development and benchmark runs use GCA alone as the gameplay agent. Do not use the Kaggle specialist solvers locally.
- Kaggle notebooks and competition submissions retain their four existing specialist game solvers for their designated games and use GCA for all other games. Do not modify, replace, remove, or run those specialists locally unless the project owner explicitly changes this rule.
- Improve gameplay scores by improving GCA's generalist capabilities and skills. Do not add game-specific specialists, hardcoded gameplay strategies, or scripted solutions to GCA.
- Keep local benchmarks and Kaggle submissions on their respective established agent configurations; local benchmark changes must not silently alter Kaggle specialist routing.

## 2. Architectural direction

The architecture should progressively combine:

- Game2Player's browser runtime, environment management, model integration and evaluation infrastructure.
- VISTA-inspired visual memory, inspection and persistent reasoning.
- Typed action macros and declarative, observation-revalidated native gameplay behaviors.
- Asynchronous strategic reasoning and real-time CPU/native behavior execution.
- Reusable visual algorithms, game mechanics and native gameplay behaviors.
- Automated skill acquisition and cross-game knowledge transfer.
- Online learning and behavior-policy optimization.

These capabilities represent the architectural direction. Implement them incrementally according to approved development initiatives.

## 3. Development methodology

Follow an incremental, experiment-driven approach inspired by VISTA.

- Establish a reproducible baseline before introducing architectural improvements.
- Keep implementation changes focused on correctness and confirmed gameplay needs.
- Compare gameplay score with the previous baseline when score optimization is requested.
- Preserve successful implementations and experiment configurations.
- Investigate regressions using recorded gameplay sessions.
- Prioritize improvements supported by measurable results.
- Drive current development from gameplay results, confirmed implementation defects and explicit project-owner requests.
- For gameplay performance improvements, benchmark regressions and iterative ABTI corrective development, use the [`gca-score-optimization`](.agents/skills/gca-score-optimization/SKILL.md) skill. Treat measurable gameplay score improvement as the primary experimental objective and capability validation as supporting evidence.
- Introduce additional abstractions and complexity when justified by demonstrated requirements.
- Use Git commits as the implementation history. Keep benchmark profile identities explicit when a configuration or protocol needs a distinct comparison; preserve older profile labels, configurations, artifacts and result rows, and never rewrite historical results. Record gameplay performance as unvalidated until the corresponding benchmark has actually run.
- Increment the applicable GCA version number for every fix or patch. Each code change must use a new version number, even when no benchmark is run; do not identify patched code with the prior version.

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
- Git-trackable ABTI report mirrors: `abti/<run-id>/`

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
- Observation-driven native behavior execution.
- Continuous observation and action execution.
- Background strategic reasoning.
- Controller interruption and replacement.
- Detection of stagnation, failure and significant environmental changes.

Measure observation latency, inference latency, action latency and behavior execution performance.

Strategic model output remains declarative. Native behavior plans are validated against supported controls and re-evaluated against current observations; executable model-generated code is not part of the runtime.

## 8. Reusable gameplay intelligence

Develop reusable capabilities based on observed requirements across multiple games.

Organize accumulated intelligence into:

- Visual perception algorithms.
- Object detection and tracking.
- Game mechanics and physics models.
- Gameplay behaviors and policies.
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

### Standard GGA version benchmark

Preserve the historical 600-second results. Starting after V7.1, the standard
development benchmark is four official practice games once for 300 seconds each,
seed 67, headless. Use the model and reasoning settings registered for the
benchmark version; record the actual agent/model configuration. Keep game set,
duration, seed, run count and scoring protocol fixed for version comparisons. Use
ABTI after each standard benchmark.

The mandatory per-version record is `docs/benchmark-results.md`. Add one cumulative
row after each standard run with per-game raw/normalized score, official unweighted
aggregate, scoring coverage, screenshot-capture mean/p95, decision mean/p95,
observation-to-action mean/p95, effective actions/second, model-call count, total
tokens, and execution-error/decision-timeout counts. Record times in seconds except
screenshot latency in milliseconds. Use `N/A` when historical or backend data is not
available; do not estimate missing measurements. Keep per-game traces and evidence
under `data/experiments/<version>/<run-id>/`, preserve all prior table rows, and
compare the new version with its predecessor. Benchmark artifact profile `lean` is
the default: it writes one authoritative asynchronous trace and selected screenshots
while keeping gameplay frames in a bounded RAM ring. `diagnostic` enables video,
continuous screenshots, detailed sidecars and full request records. Optional lean
artifacts must be marked intentionally omitted in ABTI; historical runs without a
profile use diagnostic compatibility rules.

Use the shared metric definitions: screenshot latency spans capture request through
agent-available image (RAM in lean mode); decision latency spans agent decision start to
decision result; observation-to-action spans screenshot capture start to scheduling
the first successful high-level action; effective actions/second counts successfully
completed high-level action commands divided by episode duration. Skipped decisions
have no observation-to-action sample. CPU-only agents report zero model calls/tokens;
unavailable token accounting is `N/A`. Scoring coverage is finite evaluator raw
scores / attempted game episodes. Missing game scores contribute zero to the official
unweighted aggregate, and must remain explicitly uncovered. Episode-duration expiry
is expected; report decision deadline timeouts and execution errors separately.

Run the standard GGA suite with `--benchmark-version Vx.y --duration-s 300` to append
the generated row to the 300-second section. A 600-second duration remains supported
for historical protocol runs and writes to the original section. The writer rejects
duplicate labels within a section. Run `python -m tools.abti.cli benchmark --version
Vx.y` for gameplay plus complete ABTI analysis, or `python -m tools.abti.cli analyse
<artifact-directory>` to analyse saved gameplay without rerunning it. Use ABTI
reports for experimental evidence and comparisons.

Evaluate generalist capabilities using the same agent execution path across games.

Preserve held-out games for independent generalization assessment.

## 10. Engineering standards

- Prefer simple, modular and maintainable implementations.
- Use typed interfaces for core architectural components.
- Centralize configuration and avoid hardcoded environment-specific settings.
- Provide structured logging and actionable error messages.
- Implement automated tests for critical functionality.
- Validate changes through tests and relevant gameplay experiments.

### Test execution

Run the retained V4 and shared-runtime suite from the repository root with:

```bash
.venv/bin/python -m pytest -q
```

The suite covers V4 policy behavior, browser/runtime interfaces, inference,
perception, action execution, lifecycle handling, benchmark reporting, ABTI and
trace persistence. It excludes tests for retired agent generations and unrelated
dataset or training workflows.
- Maintain backward compatibility where practical.
- Maintain `docs/gca_v4_architecture.md` as a concise description of the current
  architecture. Update it only when architectural components, responsibilities,
  interfaces or interactions materially change. Integrate those changes into the
  relevant existing sections and replace outdated descriptions. Use Git commits
  as the implementation history; do not append version-specific changes, bug
  fixes, implementation summaries or chronological change logs to the architecture
  documentation.
- Update `README.md` when installation, configuration or execution instructions change.

## 11. Historical documentation

Historical roadmaps, experiment notes, design proposals and review logs are
preserved under `docs/archive/` for reference. They are not active scope or
maintenance requirements. Do not create or update per-version experiment documents
under `docs/experiments/`, including `docs/experiments/V4.2.1.md`. Use Git commits
for implementation history and ABTI reports for experimental evidence. Choose
current work from gameplay results, confirmed implementation defects and explicit
project-owner requests.

## 12. Working instructions

### Skill routing

Automatically apply the relevant skills under `.agents/skills/` during GCA
development, debugging and gameplay optimization. For gameplay score work,
[`gca-score-optimization`](.agents/skills/gca-score-optimization/SKILL.md) is the
primary orchestrator and selects supporting workflows as needed:

| Work | Skill |
|---|---|
| Gameplay score optimization and ABTI corrective development | [`gca-score-optimization`](.agents/skills/gca-score-optimization/SKILL.md) |
| Root-cause investigation | [`debugging-and-error-recovery`](.agents/skills/debugging-and-error-recovery/SKILL.md) |
| Fresh-context challenge of non-trivial assumptions and claims | [`doubt-driven-development`](.agents/skills/doubt-driven-development/SKILL.md) |
| Defect reproduction and behavioral implementation | [`test-driven-development`](.agents/skills/test-driven-development/SKILL.md) |
| Structured GCA harness architecture review | [`gca-harness-code-review`](.agents/skills/gca-harness-code-review/SKILL.md) |
| Implementation review | [`code-review-and-quality`](.agents/skills/code-review-and-quality/SKILL.md) |
| Measured gameplay/runtime performance work | [`performance-optimization`](.agents/skills/performance-optimization/SKILL.md) |

Load only the supporting skills relevant to the assigned work. Skills supplement
these instructions and never expand the requested initiative, benchmark scope,
external access or mutation authority. Preserve the rule below that commits,
pushes and uploads require explicit authorization. Keep normalized gameplay score
as the primary optimization metric; tests and capability evidence support
functional correctness but do not alone demonstrate score improvement.

For each assigned initiative:

1. Inspect the relevant existing implementation and documentation.
2. Identify reusable components and dependencies.
3. Implement the requested capability within the existing architecture.
4. Add or update tests.
5. Execute relevant validation.
6. Update relevant documentation when the change affects its documented subject.
7. Report implementation results, test results, architectural decisions and remaining issues.

Maintain a clear distinction between implemented, experimentally validated and planned capabilities.

### Capability health assessment

The version-independent catalogue and trace-backed assessment in
`tools/abti/capability_health.py` is part of the standard ABTI benchmark report.
Every new or materially modified runtime capability must update its catalogue
configuration mapping, activation opportunity/activation/success/error selectors,
and regression tests in the same change. Emit bounded authoritative trace evidence
at the capability's runtime boundary when existing events cannot establish those
facts. A capability must never receive PASS from configuration alone; PASS needs
at least one successful output in the trace. Confirm assessment behaviour against
synthetic cases and at least one retained benchmark artifact. Keep catalogue
entries independent of GCA version numbers and document intentional evidence gaps
as `NOT_EXERCISED` or `FAIL`, rather than inferring success.

Execute only the initiatives requested by the project owner.

### Staged ABTI investigation

ABTI persists deterministic evidence before issue classification, then investigates
selected issues independently and consolidates persisted results.
Resume a saved run with `python -m tools.abti.cli analyse <artifact-directory>
--report-label <label>`. Set `--timeout-s`, `--total-investigation-budget-s`,
and `--max-issues` to control the analysis. Use `--refresh-classification` or
`--rerun-issue <issue-id>` for targeted reruns. The versioned manifest and
stage artifacts reside under the run's `abti/<label>/staged-investigation/`.
Investigations are read-only and propose issue-register updates. Confirmed defects can guide corrective work when requested by the project owner.
