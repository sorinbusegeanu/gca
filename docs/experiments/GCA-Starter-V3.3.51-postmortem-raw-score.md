# GCA Starter V3.3.51 — postmortem raw score

The V3.3.50 Cavebots report used the final `current_score` (141) as its benchmark raw score, although the same final `evaluator.score` event recorded `best=150` and the runner reported raw 150. This made deterministic postmortem score summaries inconsistent with benchmark results.

V3.3.51 now selects explicit `raw_score`, then evaluator `best` / `reading.best_value`, then the reading's value and legacy fallbacks. Gameplay, reward, selection, prompts and runtime configuration are unchanged.

Regression: `test_benchmark_raw_score_uses_evaluator_best_not_final_current_score` reproduces the mismatch. The retained V3.3.50 trace was reprocessed to verify that postmortem raw scores now agree with `results.md`. No new gameplay benchmark was run because this is a deterministic report-only correction.
