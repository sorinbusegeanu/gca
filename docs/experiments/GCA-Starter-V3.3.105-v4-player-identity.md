# GCA Starter V3.3.105 — v4 player identity continuity

## Hypothesis

Strategic prompt v4 sometimes labels a target as the controllable player. Asking the model to keep player identity through screenshot position continuity and confirmed movement should reduce routes planned from a reversed player/target assignment.

## Baseline evidence

The exact requested 300-second Blarglike command completed on V3.3.104 (seed 67, raw 1 / normalized 0.0). The baseline assessment is `data/experiments/v33104-20261224_165343-gcastarter/gameplay_assessment.md`. At observation `gga-1:blarglike:2468` (123.2 s), prompt 17 assigned the blue stairs icon as player at ~0.53,0.83 and the yellow player as stairs at ~0.70,0.79. The screenshot shows the reverse. The run finished with score 1 / Floor 1 / Nutrients 1 after one battery-depletion recovery.

## Change

Added a general continuity-based player identity instruction to the strategic v4 system prompt. All requested CLI settings remain the same. Registered V3.3.105 and its profile. The v4 profile now says to distinguish the player from objectives/resources/stairs/decorations, track the same player across screenshots using position continuity and confirmed movement, and state uncertainty instead of inferring directions from uncertain positions.

## Validation and benchmark

Focused prompt and version-registration tests: 2 passed. The unchanged user command is being run for the candidate; results and independent assessment will be appended after completion. Gameplay impact is unvalidated until that run completes.

## Loop 2 candidate result

The requested command completed with raw score **4** / normalized **0.0033296337** versus baseline raw 1 / normalized 0.0. The targeted prompt change was exercised: later prompts repeatedly labeled the yellow avatar and blue stairs separately and updated positions. The final screenshot confirms Floor 2, Nutrients 2, Score 4 and Battery 31. The paired evaluator comparison is **inconclusive** (one run/version; p-value and sample SD unavailable), so the three-point observed gain is promising but not a validated expected-score improvement. Runtime records show 94 effective actions, 126 decision timeouts and zero execution errors (baseline 122 actions, 125 timeouts, zero errors). The deterministic postmortem's final-state fields lag the final screenshot (it reports score 2/nutrients 1 while the final screenshot shows 4/2); evaluator score remains 4.

Independent assessment: `data/experiments/v33105-20261224_170526-gcastarter/gameplay_assessment.md`.

## Loop 3 matched repeat

The unchanged command completed again at raw 4 / normalized 0.0033296337. The final screenshot shows Floor 2, Nutrients 2, Score 4, Battery 0 and `MISSION SUCCESS / Press R to restart`. The player/stairs spatial descriptions remained distinct. At 299.8 s, OCR read `MISSION` but misrecognized `SUCCESS` as `HSUCGESS`, fragmented the restart line, and lifecycle remained `active`; this was at the benchmark duration boundary and did not change the score. The comparison against loop 2 and the V3.3.104 baseline is inconclusive. Full independent assessment is in the run artifact's `gameplay_assessment.md`.

## Loop 4 matched repeat

V3.3.105 scored raw 1 / normalized 0.0 on the third candidate run. Final HUD remained Floor 1/Nutrients 1/Score 1 with Battery 26; zero execution errors, 87 effective actions and 38 model calls. The tracked player and stairs are distinct in the prompt, but this run did not reach stairs. Candidate scores so far are 4, 4, 1 (descriptive mean 3); score comparison remains inconclusive. Independent assessment is in `data/experiments/v33105-20261224_172509-gcastarter/gameplay_assessment.md`.

## Loop 5 matched repeat

Raw score 2 / normalized 0.0011098779; final HUD shows Floor 2, Nutrients 1, Score 2 and Battery 11. The final screenshot also shows a wall collision message. There were 92 effective actions, 128 decision timeouts and zero execution errors. This is partial progress but no nutrient gain. V3.3.105 scores across three repeats are 4, 4, 1, 2; mean 2.75 is descriptive, and the paired comparison remains inconclusive. See the run's independent gameplay assessment.

## Loop 6 matched repeat

Raw score 2 / normalized 0.0011098779. Final HUD: Floor 2, Nutrients 1, Score 2, Battery 22; exit message visible. The episode shows floor progress but no nutrient gain. It recorded 98 effective actions, 41 model calls, 133 decision timeouts and zero execution errors. Candidate scores are 4, 4, 1, 2, 2 (mean 2.6 descriptive); paired comparisons remain inconclusive. See run assessment.

## Loop 7 matched repeat

Raw score 2 / normalized 0.0011098779. Final HUD: Floor 2, Nutrients 1, Score 2, Battery 4. It reached Floor 2 but made no nutrient gain and ended with limited battery. Metrics: 97 effective actions, 36 model calls, 123 decision timeouts, zero execution errors. Candidate scores are 4, 4, 1, 2, 2, 2 (mean 2.5 descriptive); comparison remains inconclusive. Run assessment documents the final screenshot and route opportunity.

## Loop 8 matched repeat

Raw evaluator score 2 / normalized 0.0011098779. Postmortem peak score is 2; final screenshot instead shows Floor 1, Nutrients 1, Score 1, High Score 2, Battery 36 and a wall collision. This run appears to lose peak progress before its final screenshot; causal action/recovery linkage remains uncertain. Metrics: 101 effective actions, 31 model calls, 126 decision timeouts, zero execution errors. Candidate scores now 4, 4, 1, 2, 2, 2, 2 (mean 2.43 descriptive). Independent assessment is in the run artifact.

## Loop 9 matched repeat

Raw evaluator score 3 / normalized 0.0022197558. Peak score was 3; final HUD reads Battery 46, Nutrients 2, Floor 1, Score 2, High Score 3, indicating a later state after the peak. Metrics: 93 effective actions, 32 model calls, 112 decision timeouts and zero execution errors. Candidate scores are 4, 4, 1, 2, 2, 2, 2, 3 (mean 2.5 descriptive). Assessment is in the run artifact; score comparison remains inconclusive.

## Loop 10 matched repeat and ten-run summary

Loop 10 scored raw 1 / normalized 0.0; final screenshot and postmortem agree on Floor 1/Nutrients 1/Score 1/Battery 27. It recorded 95 effective actions, 39 model calls, 115 decision timeouts and zero execution errors. Independent assessment: `data/experiments/v33105-20261224_181348-gcastarter/gameplay_assessment.md`.

Across the nine V3.3.105 runs, raw scores were **4, 4, 1, 2, 2, 2, 2, 3, 1**: mean **2.333**, sample SD **1.118**, median **2**, range **1–4**. Mean normalized score was **0.00147984**. The single V3.3.104 baseline scored raw 1 / normalized 0.0. The existing pooled postmortem comparison is **inconclusive** (baseline n=1, SD and p-value unavailable); do not claim a statistically validated score gain. Keep V3.3.105 current working because it corrects confirmed player/stair identity reversal, while V3.3.104 remains the best-performing reference pending better matched baseline evidence.

The 10-run set includes the V3.3.104 baseline plus nine identical V3.3.105 runs. Candidate traces also confirm OCR's terminal success line can fragment (loop 3), and end-state indicators can lag or differ from peak score after reset (loops 8–9). These did not establish a consistent score cause. Peak VRAM was not logged.
