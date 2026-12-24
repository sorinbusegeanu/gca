# GCA Starter V3.3.86 — Prompt budget fallback

## Baseline and evidence

The supplied Blarglike configuration was run twice with V3.3.85 to establish a matched baseline (60 seconds, Qwen4, V5, reasoning off, 8-second frequency, 0.4-second screenshot sampling, ten images). Scores were raw 2 / normalized 0.0011098779 and raw 1 / normalized 0.0; mean normalized score was 0.00055493896.

Both traces show repeated `request_preparation_failed` events after initial submissions. Estimated text input exceeded the 2,000-token cap, reaching 2,506 tokens. The final fallback in `_fit_strategic_input_budget()` rebuilt its compact request from the original prompt, restoring histories and episode memory already removed by the section-compaction pass.

## Correction

The final fallback now uses the already compacted prompt. It still takes the prioritized script catalogue from the original prompt and retrieves newest indicator, failure and objective records from the untrimmed source so their order and recency are retained.

## Validation status

The prompt-budget regression and focused budget suite pass. The full gameplay-script file has four unrelated existing failure-feedback assertions failing. V3.3.86 matched benchmark repetitions and score comparison are pending; no improvement is claimed.
