# GCA Starter offline strategic CPU evaluation V0.6.0

## Scope

This increment adds an offline evaluation path for proposing updated exploration arms to the existing `NotebookExplorer`. It does not change runtime scheduling, gameplay configuration, or CPU action selection.

The evaluator uses `gpt-6-luna`, medium reasoning effort, and the existing Codex app-server backend for both recommendation and visual-judge requests. The strategic request follows the owner-provided prompt and JSON schema. Deterministic validation checks arm types and arguments, game controls, normalized coordinates, positive persistence, exploration probability, and conversion through `NotebookExplorer._action()`.

## Recorded dataset

`data/gcastarter-strategic-cpu-v1/` contains eight scenarios, two per game. Each covers 30 seconds from the 30–60 second window of a completed recorded run and attaches 15 retained screenshots nearest to the two-second sample marks. It also includes confirmed physical actions with timestamps and controller identity, available evaluator score snapshots, the arm pool and current `NotebookExplorer` parameters.

Selection and post-action visual-change statistics are reported only for confirmed executions controlled by `gcastarter_cpu`. The traces do not record direct NotebookExplorer arm IDs or learner state, so per-arm action counts can include opener actions and are explicitly qualified in the data. Visual responsiveness is a descriptive grayscale image difference between the source observation and the first retained screenshot within 0.6 seconds after execution; it is not causal proof of action effect. Rebuild the dataset from the same retained traces with:

```bash
./.venv/bin/python tools/build_gcastarter_strategic_dataset.py
```

## Running the evaluation

```bash
./.venv/bin/python -m tools.gcastarter_llm_eval --strategic-cpu --debug
```

Use `--game` or `--scenario` to select a subset, `--timeout-s` to adjust the app-server timeout, and `--output` to choose an output directory. The report includes per-scenario and per-game schema validity, CPU compatibility, 0–3 judge quality, and inference latency. `--debug` retains the complete prompts, screenshot assets, raw responses, parsed configurations, validation outcomes, judge assessment, and latencies.

## Validation

Deterministic unit tests cover accepted arm conversions, `_action()` outputs, malformed responses, invalid coordinates, unsupported controls, mouse permission, parameter bounds, dataset integrity, and a mocked Codex plus vision-judge CLI run. Live LLM quality assessment remains separate from these tests. No gameplay benchmark was run; recommendation quality and any gameplay-score effect remain unvalidated until the strategic evaluation is run and assessed.
