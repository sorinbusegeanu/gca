# Ablation follow-up 02 — benchmark and capability status

## Summary

After the F07 and F09 validations, the canonical V8.8.9 full-system profile was run across all four official games. The run completed with 4/4 scoring coverage and an aggregate normalized score of **0.0878797273**. Against the preceding V8.8.9 run (`20261205_1452`, aggregate **0.0686838706**), this is a single-run increase of **0.0191958567** (+27.95% relative). This is an observed comparison, not a causal ablation result: the source revisions differ, and each configuration has only one seed-67 run.

F09 passed its objective-understanding criterion: a provisional objective was available before the first gameplay decision, and the validated objective model was committed at 19.51 seconds. F07 remains **FAIL**: the recent Cavebots runs still do not establish reliable, accurate player tracking and live identity-preserving movement/disappearance/reacquisition.

## Full benchmark comparison

| Game | Previous raw | Previous normalized | Follow-up raw | Follow-up normalized | Delta (pp) |
|---|---:|---:|---:|---:|---:|
| Asteroid Capitalist | 110 | 0.01909722 | 140 | 0.02430556 | +0.5208 |
| Blarglike | 2 | 0.00110988 | 3 | 0.00221976 | +0.1110 |
| Cavebots | 112 | 0.18666667 | 132 | 0.22000000 | +3.3333 |
| Off Line | 53 | 0.06786172 | 82 | 0.10499360 | +3.7132 |
| **Unweighted aggregate** | — | **0.06868387** | — | **0.08787973** | **+1.9196** |

Both runs used the four official games, one 300-second episode per game, seed 67, headless execution, lean artifacts, GPT-6-Luna medium and tactical Qwen3.5-0.8B structured/adaptive input. The follow-up was recorded at source revision `241497c8804c39e1ec050f65d0ebb6614dee9089`; the reference used `25dec4650d9ad7d873903021d784f268893e313b`. The results therefore do not isolate source changes from run variability.

## Runtime and ABTI findings

- Scoring: 4/4 episodes; no execution errors or decision timeouts.
- Effective actions: 2,163 (1.8025/s), versus 2,112 (1.76/s) in the reference.
- Decision latency: mean 9.56 ms, p95 17.70 ms. Observation-to-action latency: mean 251 ms, p95 295 ms.
- Capture/preprocessing throughput was about 19.8–20.0 FPS per game. Mean consumed frame age was 36–46 ms. The RGB color worker ran about 17.5–19.2 FPS and dropped intermediate work as expected by its bounded queue.
- Strategic model: 103 calls and 1,555,300 tokens, versus 101 calls and 1,433,309 tokens in the reference.
- Tactical model: warm-up and endpoint were available. There were 1,727 submitted requests, 582 valid recommendations, 24 selected and 9 physically dispatched. ABTI found no attributed tactical outcomes. The recommendation capture-to-arbitration p95 was 842 ms, above the 200 ms target; ABTI check T-04 failed. Request, validity, error and selection counters describe different lifecycle stages and should not be summed as mutually exclusive counts.
- Lifecycle remains uneven: Blarglike was classified uncertain for 99.53% of the episode; Off Line reached active for 53.61%, with 22.63% in recovery-exhausted. Asteroid Capitalist and Cavebots were active for 92.06% and 90.99% respectively.
- Objective reward attribution remained unavailable in the full run (`objective_rewards_by_execution_type` was empty). ABTI marked reward learning checks insufficient evidence. Discovery activity alone is not evidence of measured or attributed objective progress.
- Storage was 322.738 MiB, above the 200 MiB target. Trace files accounted for 265,877,514 bytes and screenshots 46,155,732 bytes. Instrumentation averaged 1.031 ms/decision, slightly above the 1 ms target. No essential trace events were dropped and video recording was disabled.
- ABTI checklist: 31 pass, 9 warning, 2 fail, 5 insufficient evidence and 1 not applicable. Besides T-04, F7-07 dispatch reconciliation failed for 1 of 1,873 eligible samples. Five decision boundaries were missed.
- ABTI's staged issue classification was limited: it rejected the legacy combined issue identifier `V81-05 / V889-02` as invalid, so the staged report marks classification freshness unavailable. The deterministic trace checks and benchmark report were still produced; issue-register investigation was not completed.

## F09 — Objective understanding

Run: [`F09-20261205-objective-understanding`](../data/experiments/V1/F09-20261205-objective-understanding/). Asteroid Capitalist, 60 seconds, seed 67, slow LLM enabled, tactical and optional gameplay capabilities disabled.

- `objective.provisional` was recorded at 0.201 seconds and marked available before the first gameplay decision, sourced from the public instructions and first observation.
- Objective-understanding request `a82130f0acca42ff920db22a93440e80` used observation `...:0`, including screenshot frame 7. The public task text, controls and current visual loading state were supplied.
- A validated primary objective was committed at 19.510 seconds (18.600 seconds after the request): fly home, destroy rival ships, stay alive and maximize dollars earned from kills. The response also supplied an actionable loading/Play intermediate objective, score/lives progress indicators, success/failure conditions and mechanics hypotheses.
- The committed model and guidance were published into runtime strategic state and were available to later decisions/requests. An indicator-discovery request followed.
- The episode completed with raw score 160, normalized score 0.0277778, five model calls, zero execution errors and zero decision timeouts.

**F09 status: PASS.** The objective was source-grounded in public instructions and visual context and entered runtime state within 60 seconds. This establishes objective initialization; it does not establish objective-indicator measurement or reward attribution, which remain open based on the full benchmark evidence.

## F07 status

The latest F07 evidence is recorded in [`docs/experiments/V8.8.9-capability-ablation.md`](../docs/experiments/V8.8.9-capability-ablation.md), including R17/R18. R17’s apparent player track was a terrain false positive; the R18 template requirement prevented that invalid player registration but did not produce a usable player detector. The 120-second runs therefore do not demonstrate reliable player movement tracking or live disappearance/reacquisition with identity preservation.

**F07 status: FAIL.** Do not interpret the improved full-benchmark Cavebots score as proof that F07’s entity-tracking acceptance criteria are satisfied.

## Artifacts

- New complete results: [`data/experiments/V8.8.9/ablation_02/results.json`](../data/experiments/V8.8.9/ablation_02/results.json)
- New benchmark report: [`abti/ablation_02/benchmark-report.md`](ablation_02/benchmark-report.md)
- New ABTI summary: [`abti/ablation_02/abti-summary.md`](ablation_02/abti-summary.md)
- New trace analysis: [`abti/ablation_02/trace-analysis.md`](ablation_02/trace-analysis.md)
- Published compressed raw traces and metrics: [`abti/ablation_02/episodes/`](ablation_02/episodes/)
- Published compressed results and evidence manifest: [`abti/ablation_02/results.json.gz`](ablation_02/results.json.gz), [`abti/ablation_02/raw-evidence-manifest.json`](ablation_02/raw-evidence-manifest.json)
- Reference results: [`data/experiments/V8.8.9/20261205_1452/results.json`](../data/experiments/V8.8.9/20261205_1452/results.json)
- Benchmark history row: [`docs/benchmark-results.md`](../docs/benchmark-results.md) (`V8.8.9 (run ablation_02)`).

## Recommended follow-up

Treat the score increase as promising but unconfirmed at one seed. Before claiming full-system effectiveness, resolve tactical recommendation latency and dispatch attribution, improve lifecycle recognition in Blarglike and Off Line, and establish measured/attributed objective rewards. Continue F07 only with the targeted perception and source-frame evidence needed to prove its outstanding acceptance criteria.
