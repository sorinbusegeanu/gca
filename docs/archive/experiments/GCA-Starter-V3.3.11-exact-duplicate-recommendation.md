# GCA Starter V3.3.11 — Exact duplicate recommendation handling

## Evidence and root cause

In the V3.3.10 Blarglike trace, the model returned `explore_right` under
`new_scripts` after that ID had already been registered with the same two
150 ms ArrowRight steps. Validation rejected the duplicate. A later batch
returned no valid candidates, leaving its replacement queue empty. Similar
`script_id already exists` rejections occurred in Blarglike (4) and Cavebots
(13).

The ID conflict is a model response error, and rejecting a conflicting
redefinition is correct. The controller also lost usable intent when the
response repeated an existing script exactly. V3.3.11 interprets only exact
same-ID, same-step replays as recommendations. Conflicting definitions remain
rejected.

## Change

- Promote exact replays in `new_scripts` to existing-script recommendations.
- Preserve the existing library definition and reject conflicting same-ID steps.
- Add regression tests for both exact replay and conflicting redefinition.

## Validation

- Focused tests: 176 passed (`test_gcastarter_gameplay_scripts.py` and `test_version_registry.py`).
- Four-game 100-second run: complete, `v3311-20261223_003200-gcastarter`.
- Scores: Asteroid Capitalist 340 raw / 0.059028 normalized; Blarglike 1 / 0; Cavebots 99 / 0.165000; Off Line 61 / 0.078105. Aggregate normalized score: 0.075533.
- Compared with V3.3.10 (0.072745), aggregate improved by 0.002788. Asteroid decreased 40 raw, Blarglike decreased 1, Cavebots was unchanged, and Off Line increased 15 raw.
- Same-ID validation failures fell in Cavebots (13 to 6) but rose in Blarglike (4 to 9). The mixed counts show that the change handles exact step replays while changed definitions under an existing ID still fail as intended; the run does not establish consistent gameplay benefit.
- Full results: [`results.md`](../../data/experiments/v3311-20261223_003200-gcastarter/results.md); postmortem: [`postmortem.md`](../../data/experiments/v3311-20261223_003200-gcastarter/postmortem/postmortem.md).
- A second run with unchanged V3.3.11 settings, `v3311-20261223_004346-gcastarter`, scored 0.061183 aggregate. Across the two runs the mean was 0.068358, below V3.3.10's single-run 0.072745. The apparent first-run improvement is not repeatable evidence.
