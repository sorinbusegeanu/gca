# GCA Starter V2.0.5 lifecycle probe

**Date:** 2026-12-19  
**Change type:** Generic CPU lifecycle recovery  
**Evaluation:** Two-game fast evaluation, 100 seconds per game

## Evidence and correction

The V2.0.2 post-mortem found about 30 seconds on Asteroid Capitalist's start
screen. Its screenshot shows a centered Play button. V2.0.4's sparse-pixel-change
recovery correctly caused more lifecycle probes despite the animated background,
but its normalized `y=0.7` click landed below the visible button in the 1600x1000
frame. The button center is approximately `(0.5, 0.625)`.

V2.0.5 aligns the lower-center opener, script-library candidate and general CPU
click arm with that normalized target. The sparse-change detector remains so
ambient background motion does not suppress lifecycle recovery. The behavior is
generic: it is an additional central click probe in the existing opener/exploration
space and does not add a game-specific solver.

The Off Line post-mortem shows repeated death/restart screens followed by resumed
play, with Space inputs physically confirmed. The trace does not establish a
correctable restart cause, so no additional Off Line policy change is inferred.

## Results

The two-game 100-second fast evaluation completed with scores:

| Game | Raw | Normalized | Strategic requests | Response errors |
|---|---:|---:|---:|---:|
| Asteroid Capitalist | 530 | 0.092014 | 3 | 0 |
| Off Line | 35 | 0.044814 | 3 | 0 |
| **Aggregate** | — | **0.068414** | **6** | **0** |

GPT-6-Luna medium post-mortem review completed for both episodes. It estimated the
Asteroid start-screen interval at 5.8s, compared with 21.8s in V2.0.4 and 30.2s in
V2.0.2. This is direct evidence the screenshot-grounded click plus sparse-motion
recovery improved startup. Asteroid normalized score was 0.092014 (V2.0.4:
0.098958; V2.0.2: 0.093750), so this short run does not show a score improvement for
that game. Off Line scored 0.044814 (V2.0.4: 0.023047; V2.0.2: 0.024327), raising
the aggregate. Its post-mortem still estimates 20.1s on restart screens; these
intervals are followed by active play and the evidence does not establish a
specific cause to correct. The aggregate change is promising short-run evidence,
not a standard benchmark result.

Run artifacts: `data/experiments/GCA-Starter/V2.0.5/gcastarter-20261219_182046/`.
The ABTI mirror contains `results.md`, `sysout.md` and `postmortem.md`.
