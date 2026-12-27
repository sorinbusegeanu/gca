# GCA Starter V3.8.0 — Target Oriented Planning and CPU Navigation

## Change

Prompt V7 now asks the strategic model to select a visually described target and explain the objective and rationale. The response contract contains a nullable `target` object and retains the gameplay plan, findings, score, objective indicators, indicator values and gameplay failures. It no longer accepts script recommendations or LLM generated scripts.

The CPU retains the active target between strategic responses. It merges screenshot grounded semantic labels with current CPU visual tracks, computes one cardinal movement from current player and target centers, dispatches a 100 ms step through the existing native action path, and waits for observed movement to stabilize before choosing another step. Directional step IDs remain stable so the existing execution count, reward and learned effectiveness records can accumulate. Three consecutive movement timeouts mark a target unreachable and return control to CPU exploration while strategic reasoning reassesses it. Strategic inference remains asynchronous.

Resource completion requires a positive resource indicator change plus visual proximity or target disappearance near the player. The resulting action uses the existing script execution, verification, reward and learned effectiveness paths.

## Validation

- Target contract, response application, matching, replacement, disappearance, proximity and movement-settle regressions pass.
- The affected GCA Starter, semantic observer, capability health, tracking and version suites passed in focused runs; one visual tracking fixture test initially failed in a batch and passed when run alone.
- Full repository suite with CUDA hidden: **2,420 passed, 13 skipped** in 76.11 seconds. The default full-suite run had 2,419 passed, 13 skipped and one PP-OCR initialization failure caused by CUDA out of memory. That same test passed with CUDA hidden.
- `git diff --check` passed.
- No gameplay benchmark was run. V3.8.0 gameplay score impact remains unvalidated.

## Runtime note

Target localization uses the existing asynchronous visual semantic interface and the episode-local CPU tracker. The configured Codex and GameScaling clients provide semantic annotations. Tracking and action dispatch continue while annotations or strategic responses are pending; movement requires current track positions and a semantic role match.
