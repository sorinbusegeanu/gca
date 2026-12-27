# GCA Starter offline evaluator V0.4.0 — Agent57 score reading

## Scope

Add a score-reading evaluation stage to the existing offline gameplay prompt evaluator. Both stages use the same 40 screenshot scenarios and game rules:

- `--llm` evaluates gameplay prompt validity, acceptable action alignment, vision quality and inference latency.
- `--agent57` evaluates visible score extraction with the `agent57_A.json`, `agent57_B.json` and `agent57_C.json` prompt profiles.
- `--all` runs the complete gameplay stage first, then the Agent57 score-reading stage. With no stage flag, the existing gameplay-only behavior remains the default.

The Agent57 stage uses the same configured OpenAI-compatible endpoint and model as gameplay. It sends one score request per selected scenario, variant and repetition; it does not start a game or invoke the vision judge. The structured response requires `score`, `confidence` and `visible_text`. Score matches include the exact numeric score and the expected visible label. A null score is correct only for scenarios annotated as having no identifiable score. Best gameplay and Agent57 configurations are selected independently.

## Dataset annotations

Dataset V2 retains the original screenshots, rules, histories and provenance. It now has schema version 2 and explicit `expected_visible_score` / `expected_score_label` annotations. The values were reviewed against screenshot pixels. Missing score indicators use null for both fields; visible health, energy, inventory, timers and resource counts are not considered scores.

## Artifacts

Each selected stage writes to the normal run directory. `requests.jsonl` contains stage-tagged prompts, screenshot references and schemas. Stage-prefixed files in `responses/` retain raw model responses and parsed outcomes. `results.jsonl` combines the selected stages; `summary.json` separates them; one `summary.md` reports only the selected stage tables and the independent winning configurations.

## Validation

- `.venv/bin/python -m pytest tests/test_gcastarter_offline_eval.py -q` — passed.
- CLI help and scenario listing — passed.
- No endpoint inference or gameplay/ABTI benchmark was run; model accuracy and gameplay performance remain unvalidated.
