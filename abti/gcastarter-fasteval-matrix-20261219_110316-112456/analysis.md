# GCA Starter fast-evaluation matrix — trace analysis

## Scope and setup

Nine sequential fast evaluations completed on 2026-12-19. Each used Qwen3.5-0.8B, seed 67, one 60-second episode per game, and games `asteroid_capitalist` and `off_line`. Gameplay variants were D, F and G; Agent57 was disabled, or enabled with score prompt E or D. This is a single-seed diagnostic matrix, not a statistically conclusive benchmark.

| Run | Gameplay | Agent57 score prompt | Asteroid raw / normalized | Off Line raw / normalized | Overall normalized score |
|---|---|---|---:|---:|---:|
| [110316](../../data/experiments/GCA-Starter/V1.2.11/gcastarter-20261219_110316/results.json) | D | off | 260 / 0.045139 | 107 / 0.137004 | 0.091071 |
| [110602](../../data/experiments/GCA-Starter/V1.2.11/gcastarter-20261219_110602/results.json) | F | off | 190 / 0.032986 | 107 / 0.137004 | 0.084995 |
| [110843](../../data/experiments/GCA-Starter/V1.2.11/gcastarter-20261219_110843/results.json) | G | off | 260 / 0.045139 | 107 / 0.137004 | 0.091071 |
| [111125](../../data/experiments/GCA-Starter/V1.2.11/gcastarter-20261219_111125/results.json) | F | E | 170 / 0.029514 | 68 / 0.087068 | 0.058291 |
| [111406](../../data/experiments/GCA-Starter/V1.2.11/gcastarter-20261219_111406/results.json) | F | D | 150 / 0.026042 | 66 / 0.084507 | 0.055274 |
| [111651](../../data/experiments/GCA-Starter/V1.2.11/gcastarter-20261219_111651/results.json) | D | E | 100 / 0.017361 | 66 / 0.084507 | 0.050934 |
| [111932](../../data/experiments/GCA-Starter/V1.2.11/gcastarter-20261219_111932/results.json) | D | D | 140 / 0.024306 | 66 / 0.084507 | 0.054406 |
| [112214](../../data/experiments/GCA-Starter/V1.2.11/gcastarter-20261219_112214/results.json) | G | E | 190 / 0.032986 | 66 / 0.084507 | 0.058747 |
| [112456](../../data/experiments/GCA-Starter/V1.2.11/gcastarter-20261219_112456/results.json) | G | D | 120 / 0.020833 | 66 / 0.084507 | 0.052670 |

Overall normalized scores by prompt combination:

| Gameplay prompt | Agent57 prompt | Overall normalized score |
|---|---|---:|
| D | off | 0.091071 |
| F | off | 0.084995 |
| G | off | 0.091071 |
| F | E | 0.058291 |
| F | D | 0.055274 |
| D | E | 0.050934 |
| D | D | 0.054406 |
| G | E | 0.058747 |
| G | D | 0.052670 |

Prompt D and G tied for the best no-Agent57 aggregate. F/E was the best Agent57 pair in this matrix. Every Agent57 run scored below every no-Agent57 run: Off Line fell from 107 to 66–68 in all six Agent57 runs; Asteroid was also lower than the D/G no-Agent57 results. Given one run per combination, this is a clear regression signal to investigate, not proof of general causation.

## Top 10 issues and bugs

1. **Agent57 rejects actions that the executor reports as executed. Confirmed.** In all six Agent57 runs, every `agent57.action_confirmation` event says `confirmed=false`, `rejection_reason=no_actions_reported`, and `agent57_action_registered=false`. For example, [run 111932 Asteroid event 30](../../data/experiments/GCA-Starter/V1.2.11/gcastarter-20261219_111932/gcastarter_debug/gcastarter-20261219_111932_r01_01_asteroid_capitalist_Asteroid%20Capitalist/events.jsonl) has a successful sequence result, while the episode trace records `action.execution_feedback` with `actual_input=true`. The confirmation logic and execution-result shape disagree.

2. **Asteroid score reader returns confidently wrong values. Confirmed visually.** In run 111932, at gameplay 50.0s / observation `gga-1:asteroid_capitalist:1000`, extraction returns `530`, confidence 1.0, visible text `$ 530`; the referenced screenshot [observation 1000](../../data/experiments/GCA-Starter/V1.2.11/gcastarter-20261219_111932/gcastarter_debug/gcastarter-20261219_111932_r01_01_asteroid_capitalist_Asteroid%20Capitalist/screenshots/gga-1_asteroid_capitalist_1000.jpg) displays `$30`, and the evaluator score at that time is 30. At observation 680 it reports 95 with confidence 1.0 while the screenshot HUD displays $0. Confidence is not calibrated to correctness.

3. **Asteroid score extraction often abstains or fails validation. Confirmed.** Per 38 extraction requests, invalid responses numbered 24 (F/E), 7 (F/D), 20 (D/E), 1 (D/D), 19 (G/E), and 1 (G/D). E therefore did not solve the frequent missing/invalid reading problem; D was much more reliable in this short sample, though still produced false readings.

4. **Reward attribution receives no confirmed action intervals. Confirmed.** Across the six Agent57 runs, every game episode's reward events either skip for `no_overlapping_confirmed_actions`, have no previous baseline, or (especially Asteroid) skip for missing/unreliable score. No nonzero reward reaches a strategy. This follows directly from issue 1 and the score quality in issues 2–3.

5. **Experience replay never becomes available. Confirmed.** Each Agent57 game episode logs 75 `agent57.replay_action` attempts and zero available replays. The reason is `no_positive_reward_sequences`; no successful action sequence is stored because no reward is registered. Replay is present in configuration but functionally inert in these runs.

6. **Strategy selection cannot learn which strategy works. Confirmed.** All strategies receive zero attributed reward, so the 3-second selection windows do not contain useful performance feedback. Each 60-second episode still selects strategies (typically CPU 6, VLM 5, Hybrid 4, Repetition 5), but this is exploration without a learning signal. The Agent57 learning loop is therefore not operating despite its selection events.

7. **Agent57 arbitration changes the action mix while reducing scores. Observed; causal mechanism not isolated.** In no-Agent57 runs, the raw trace records 147 GameScaling and 4 CPU executions in Off Line. With Agent57 enabled, Off Line has roughly 69–79 GameScaling versus 56–68 CPU executions. Asteroid similarly shifts from 69 GameScaling and 24–27 CPU to about 40–43 GameScaling and 60–66 CPU. The repeated score regression accompanies this substantial arbitration change. This is consistent with strategy scheduling displacing productive model control, but the matrix does not isolate that effect from the broken reward loop.

8. **Debug `events.jsonl` omits action execution events. Confirmed instrumentation gap.** All 18 per-game debug event files contain zero `action.execution` events, even though the corresponding episode `trace.jsonl` files contain execution and feedback events. The raw episode traces allowed the mismatch in issue 1 to be found, but the requested consolidated debug stream alone cannot reconstruct confirmed execution/action-source timelines.

9. **Agent57 adds substantial inference traffic and shared-endpoint load. Confirmed load; impact likely but not isolated.** Each 60-second Agent57 episode issues about 37–38 score-reading requests in addition to gameplay requests (roughly 34–78). Gameplay responses are mostly valid, but some are empty (0–6 per episode); no 404 or failed response was recorded in these nine runs. Recorded gameplay-call P95 latency is about 1.50–1.63s. Score extraction at 1.5-second intervals roughly doubles calls, creating contention risk for timely gameplay proposals.

10. **Prompt choice is not the main demonstrated failure yet.** D/G tie without Agent57 and F/E leads the Agent57 combinations, but all three prompts produce weak short-run scores. The live trace evidence shows more fundamental blockers: broken action confirmation/reward feedback, plus unreliable Asteroid score readings. The matrix is too small to conclude that F/E is the best general prompt pair.

## Findings by game

- **Asteroid Capitalist:** Results range from 100 to 260 raw. The best results are D/G without Agent57 (260); all Agent57 runs score 100–190. Score reading has substantial invalid/missing responses and screenshot-verified false positives. No strategy receives useful reward attribution.
- **Off Line:** All no-Agent57 prompts tie at 107 raw; all Agent57 runs produce only 66 or 68. Score extraction is structurally valid in these runs, but reward attribution still fails because action confirmation reports no actions. The shift toward CPU/repetition-family execution is correlated with the lower score.
- **Inference service:** Requests succeeded; the observed failure is not the prior 404 endpoint issue. There are no recorded failed/error VLM responses in the debug events for this matrix.

## Recommended order of correction

1. Fix Agent57 confirmation to use the executor's actual executed-input evidence and add a regression test from the observed `execution_feedback` shape.
2. Validate score extraction against the screenshot crop/HUD and evaluator labels; do not treat confidence 1.0 as trustworthy without calibration. Specifically address Asteroid currency parsing and false numbers from unrelated UI text.
3. Re-run a short paired check to verify that rewards are attributed, positive sequences register, replay becomes available, and strategy reward means change.
4. Only then compare gameplay prompt variants with Agent57 enabled; the present run matrix cannot fairly rank prompts under a nonfunctional learning loop.

## Evidence locations

- Run result/config files: `data/experiments/GCA-Starter/V1.2.11/gcastarter-20261219_<runid>/results.json`.
- Asynchronous debug events, prompts, answers and screenshots: each run's `gcastarter_debug/` directory.
- Authoritative action execution/feedback: each run's `episodes/*/trace.jsonl`.
- ABTI mirrors for individual runs: `abti/gcastarter-20261219_<runid>--V1.2.11-GCA-Starter/`.

## Follow-up correction in V1.2.12

The code correction registered after this matrix fixes the confirmed action-source
crediting flaw: explorer rewards and static penalties now require a clean prior
CPU-source action. It also accepts the runtime's successful `sequence` tool
result when confirming Agent57 actions, and fixes debug event import for episode
directories that include a display-title suffix. Regression tests cover these
cases. These changes have not been benchmarked; the score-reading false positives
and their gameplay impact remain unresolved and require a separate score-quality
investigation.
