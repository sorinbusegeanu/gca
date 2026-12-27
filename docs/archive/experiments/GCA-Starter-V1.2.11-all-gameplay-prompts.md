# GCA Starter V1.2.11 — All configured gameplay prompts

GCA Starter now accepts gameplay prompt variants A through G, matching `tools/_gcastarter_eval/configs/`.

- A uses its configured single-action JSON schema and is adapted to the existing six-slice execution interface.
- B through G use their configured six-step schemas.
- Variant C enables model thinking and uses its configured token limit; the other variants keep thinking disabled.
- Each variant's runtime prompt and schema are mirrored under `agents/_gcastarter/prompt_profiles/` and are regression-checked against evaluator configs.
- D remains the default. Model, prompt selection, Agent57, debug, and fast-evaluation options remain combinable.

Focused tests cover variant/config parity, A action conversion, and C reasoning settings. Gameplay performance is unvalidated; no benchmark was run.
