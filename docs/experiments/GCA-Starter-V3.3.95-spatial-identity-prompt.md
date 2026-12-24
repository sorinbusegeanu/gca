# GCA Starter V3.3.95 — Spatial identity prompt

## Finding

The V3.3.94 Blarglike prompt/response sequence repeatedly described the player and stairs at each other's positions. For example, response `answer_000008.json` said the player was near (0.54, 0.87) and stairs near (0.59, 0.56), then recommended moving up. The corresponding screenshot `frame-000001060.jpg` shows the yellow player near (0.60, 0.60) and the white stair marker near (0.54, 0.84). This is a visible object-identity error, not an action-execution failure.

## Correction

The V5 system prompt now instructs the model to identify the player separately from target/objective icons, track identity across screenshots and confirmed movement, and express uncertainty instead of deriving a direction from unverified coordinates. No game-specific terms were added.

## Validation

- Prompt profile and version-registry tests pass; V3.3.95 benchmark run completed.
- Run artifact: `data/experiments/v3395-20261224_115237-gcastarter`; raw score 2, normalized 0.0011098779.
- Responses 5–8 revised the spatial plan after a reported wall bump and correctly described the flower as left of the player. The final screenshot shows a pickup message and Score 2 / Nutrients 2. The floor remained 1.
- The score equals V3.3.92/93's one-run scores and exceeds V3.3.94's one-run score. This is under-sampled and cannot establish statistical significance or isolate prompt causality.
- Qualitative assessment: `data/experiments/v3395-20261224_115237-gcastarter/gameplay_assessment.md`.
