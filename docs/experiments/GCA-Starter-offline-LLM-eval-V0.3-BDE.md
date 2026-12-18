# GCA Starter offline LLM evaluator V0.3 — B/D/E and Variant B failure analysis

## V0.2 response review

Reviewed all 40 Variant B response records and their independent GPT-6-Luna vision assessments from `data/experiments/GCA-Starter/offline-eval/V0.2/20261218_144459/`.

- 25/40 responses failed the dataset's acceptable-action check. All 25 passed JSON schema and supported-control validation, so this is action selection/grounding rather than output-format failure.
- The failures were Asteroid Capitalist 10/10, Cavebots 10/10, Off Line 5/10, and Blarglike 0/10.
- Asteroid Capitalist: six menu/restart cases did not click visible PLAY; four combat cases used movement keys without firing or mouse aiming.
- Cavebots: seven responses had all-empty steps and three had key-only steps; none used mouse buttons or pointer movement for digging, Core movement or the visible defeat dialog. The judge repeatedly cited ignored “can't dig here” / “Unreachable block” feedback.
- Off Line: three start/restart cases ignored the visible Space instruction; two active-course cases continued ineffective downward steering or combined Space with Down instead of changing direction around hazards.
- All 25 had zero relative mouse displacement. 17 repeated one identical step action throughout all six slices; the rest used only two or four distinct step patterns. Failure-case vision quality averaged 1.08/5 (intention 1.12, spatial 1.00, press/hold/release 1.20, recovery 1.00).
- Blarglike had no deterministic inappropriate responses in this run; the new prompt variants are not tailored to it.

Image review found annotation errors that could bias spatial assessment: Asteroid Capitalist PLAY is centered near (800,625), outside the V1 target regions, and Cavebots' defeat-dialog OK is near (800,595), below the V1 region. V2 corrects these target bounds while preserving V1 and the V0.2 run artifacts. The behavior patterns are confirmed; whether they arise from prompt wording, visual interpretation or model limitations remains a hypothesis for the B/D/E comparison.

## Experiment profiles

V0.3 adds D and E while retaining A/B/C. The default experiment is B/D/E, each with reasoning disabled, temperature 0, max output tokens 256 and the same six-step 33 ms schema. D is the shorter focused prompt. E explicitly asks the model to compare prior visual outcomes, identify targets and obstacles, and choose corrective actions including relative mouse displacement.

The summary reports mean vision quality (/5) alongside valid responses, acceptable actions, ineffective repetitions and P99 latency. V1 scenario data remains available for reproducing V0.2; V2 is the current dataset default.

## Validation and limits

Targeted evaluator tests cover D/E prompt configuration, six-step schema parity, default B/D/E selection, V2 annotations and summary output. No full ABTI benchmark was run. The B/D/E offline results must be measured before drawing conclusions about prompt improvement.

## B/D/E offline results

Ran all three variants on the 40 corrected V2 scenarios with Qwen3.5-0.8B and the default GPT-6-Luna medium Codex app-server judge; one repetition each. No gameplay benchmark was run.

| Variant | Valid | Appropriate | Vision quality (/5) | Ineffective repeats | P99 (ms) |
|---|---:|---:|---:|---:|---:|
| B | 100.0% | 37.5% | 1.26 | 7.5% | 678.4 |
| D | 87.5% | 47.5% | 1.60 | 2.5% | 855.4 |
| E | 67.5% | 45.0% | 1.35 | 5.0% | 872.3 |

D is the offline winner on mean vision quality, with a 10-point lift in acceptable-action rate and fewer repeated ineffective actions versus B. Its 87.5% valid-response rate and 47.5% appropriate-action rate are not ready for gameplay validation. E underperformed D and had the most invalid responses.

All invalid D and E responses ended with `finish_reason=length` at the shared 256-token cap. D had 5/40 truncations and E had 13/40. This confirmed output-token truncation is a major protocol failure in those profiles, not a schema design difference. The next experiment should rerun B/D/E with a shared 512-token output cap, preserving reasoning-off and the six-step schema, then reassess action quality before ABTI.

Per-game appropriate-action rates were: Asteroid Capitalist B/D/E 0/30/40%; Blarglike 100/90/70%; Cavebots 0/20/20%; Off Line 50/50/50%. D improved on B in the difficult Asteroid and Cavebots sets but those rates remain low. The independent judge scores remained modest overall; the winner is a relative offline comparison, not evidence of expected gameplay score improvement.
