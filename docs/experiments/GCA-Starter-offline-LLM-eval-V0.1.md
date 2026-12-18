# GCA Starter offline LLM evaluator V0.1

## Purpose

Provide a repeatable, engine-free loop for comparing prompt, action-protocol and inference changes using recorded Starter observations. This is an offline development tool; it does not change the gameplay policy or active Starter version and its results are not gameplay benchmark scores.

## Dataset

`data/gcastarter-llm-eval/` contains 40 visually reviewed scenarios, ten for each practice game. It uses screenshot observations from ABTI debug artifacts for Starter V1.4.6, V1.4.7, V1.4.8 and the full 300-second V1.2.3 run `gcastarter-20261218_120741`. The builder copies screenshots once by SHA-256, takes up to five preceding screenshot/action pairs from the corresponding official `steps.jsonl` trace where `ok=true` and the step is not a skip, and retains original prompt/response evidence when available. Each scenario records game rules and controls, expected intention, acceptable action criteria, visual review notes, and ABTI run/observation provenance.

The labels describe the selected screenshots, including menu/start, navigation, interaction, active asteroid combat, ineffective-action feedback, restart and defeat recovery. Some source model responses are unavailable or failed in the original run; these are preserved as absent/failed evidence rather than fabricated examples.

Rebuild from the retained local artifacts with:

```bash
.venv/bin/python -m tools._gcastarter_eval.build_dataset
```

## Evaluator

Run `python -m tools.gcastarter_llm_eval` through the project environment. The CLI sends recorded images and history directly to an OpenAI-compatible chat-completions endpoint. It does not launch a game, call the CPU explorer, or run benchmark scoring. Configuration can select endpoint/model, prompt/schema files, JSON schema or JSON-object response mode, reasoning, temperature, token cap, game/scenario IDs, repetitions, and a separate vision judge endpoint/model.

Three editable profiles live in `tools/_gcastarter_eval/configs/`:

- **A:** V1.4.8 single-action JSON protocol; reasoning disabled.
- **B:** six independent 33 ms steps; one relative mouse displacement and scroll per whole action; reasoning disabled.
- **C:** B with model reasoning enabled.

Deterministic checks report JSON/schema validity, supported controls, acceptable-action alignment, repeated ineffective action patterns, step counts/transitions and inference latency. An optional independent vision model scores intention alignment, target accuracy, press/hold/release quality and recovery on a 1–5 scale. When no judge is configured, qualitative judge fields remain `N/A`.

Each run stores its configuration, prompt/request snapshots, raw model responses, parsed actions, per-response results, aggregate JSON and a concise `summary.md` under `data/experiments/GCA-Starter/offline-eval/V0.1/<run-id>/`. The summary uses the winner rule recorded in `summary.json`; with vision scores it ranks the mean of intention, spatial targeting, action sequencing and recovery scores among protocol-valid variants. Without a vision judge it uses deterministic acceptable-action rate, then fewer ineffective repetitions and lower P95 latency, and identifies visual quality as unscored. P99 latency is computed from successful inference calls. Run IDs use `YYYYMMDD_HHMMSS`; callers can choose an explicit output directory.

Example, with model names and endpoints supplied by the operator:

```bash
.venv/bin/python -m tools.gcastarter_llm_eval \
  --endpoint http://127.0.0.1:8000/v1 \
  --model Qwen/Qwen3.5-0.8B \
  --variants A B C --repetitions 1 \
  --judge-model <vision-model> --judge-endpoint http://127.0.0.1:8001/v1
```

Use `--list-scenarios` to inspect IDs without any endpoint request. No LLM endpoint was queried and no gameplay benchmark was run while implementing V0.1. Functional tests validate the dataset, prompt/image assembly, structural/control validation, action assessment, endpoint payload, CLI artifacts, and result summaries; gameplay score impact is unvalidated.
