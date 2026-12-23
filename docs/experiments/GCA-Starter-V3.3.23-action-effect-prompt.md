# GCA Starter V3.3.23 — Action-effect prompt guidance

## Hypothesis

Strategic recommendations may repeat movement or interactions after the intended outcome fails to appear. A prompt instruction to use a materially different, grounded action after such repetition and to compare verified progress with resource cost may reduce repeated low-yield behavior without changing CPU selection or execution.

## Change

The V3 strategic system prompt now says to change repeated movement or interaction when it did not achieve the intended result, and to weigh verified objective progress against resource cost. Runtime behavior, script validation, model settings, and the response schema are unchanged.

## Validation

- Focused prompt, version-registry and postmortem tests: **188 passed**.
- Four-game 100-second run `v3323-20261223_044704-gcastarter`: complete, postmortem complete.

| Game | Raw | Normalized |
|---|---:|---:|
| Asteroid Capitalist | 210 | 0.036458 |
| Blarglike | 1 | 0.000000 |
| Cavebots | 99 | 0.165000 |
| Off Line | 82 | 0.104994 |
| **Aggregate** | — | **0.076613** |

V3.3.22 scored 0.074752 on its first run and 0.068241 on a repeat. V3.3.23 is 0.001861 above the first V3.3.22 run and 0.005117 above the mean of those two V3.3.22 runs (0.071496). One V3.3.23 run cannot establish a prompt-caused improvement.

## Evidence and next action

The postmortem reports Blarglike remained on floor 1 at raw score 1 despite repeated directional exploration; Cavebots stayed at raw score 99 with zero Iron and Stone and repeated invalid/unreachable digging; Asteroid Capitalist reached 210 before long flat-score periods; Off Line scored 82 but repeatedly died and restarted. The added prompt guidance is directionally relevant, but outcome assessments were unavailable for all eligible executions, so action-level benefit is uncertain.

The V3.3.23 trace also shows repeated Cavebots proposals reusing existing IDs such as `move_core_forest` and `dig_toward_east`; the registration layer rejected those duplicates. This is evidence of model contract noncompliance, not yet a confirmed validator defect. Investigate whether the prompt sufficiently distinguishes recommending an existing script from generating a new script before changing registration semantics.

Gameplay performance is **experimentally measured but not shown to improve reliably**. Continue with one evidence-backed change at a time.
