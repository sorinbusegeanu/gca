# GCA Starter V2.0.6 Off Line restart recovery

**Date:** 2026-12-19  
**Change type:** Generalist lifecycle recovery  
**Evaluation:** Two-game fast evaluation, 100 seconds per game

## Evidence and correction

The V2.0.5 Off Line post-mortem estimated 20.1 seconds across four restart/title
intervals. The screenshots explicitly show “press space to start,” while the public
game controls say Space starts and restarts after dying. The trace shows steering
keys and movement-plus-Space combinations before a standalone Space action on
restart screens. The cause is that `NotebookExplorer._opener` used a fixed opener
cycle, including clicks and movement probes, without prioritizing a documented
lifecycle key.

V2.0.6 extracts lifecycle keys only from control clauses that mention starting,
restarting, continuing or returning from death. During stagnant-screen recovery,
the CPU repeats these supported keys directly. Ordinary Space gameplay controls
remain in the regular exploration pool and are not treated as lifecycle controls.
Games without a documented lifecycle key retain their existing mouse and keyboard
opener probing, including V2.0.5's screenshot-grounded lower-center click.

## Results

The two-game 100-second fast evaluation completed:

| Game | Raw | Normalized | Strategic requests / responses | Errors / unanswered |
|---|---:|---:|---:|---:|
| Asteroid Capitalist | 770 | 0.133681 | 3 / 2 | 0 / 1 |
| Off Line | 80 | 0.102433 | 3 / 3 | 0 / 0 |
| **Aggregate** | — | **0.118057** | **6 / 5** | **0 / 1** |

GPT-6-Luna medium post-mortem review completed for both games. Off Line restart
screen time was estimated at 4.2s, down from 20.1s in V2.0.5; the screenshot
evidence confirms Space actions resume gameplay. Asteroid startup remained similar
at 5.4s (V2.0.5: 5.8s). Off Line normalized score rose from 0.044814 to 0.102433;
Asteroid rose from 0.092014 to 0.133681. Aggregate rose from 0.068414 to 0.118057.
These are encouraging matched-protocol short-run results, but two games and one
run each do not establish a standard-benchmark improvement. One Asteroid strategic
request was still unanswered at episode end; no request failures or timeouts were
reported.

Run artifacts: `data/experiments/GCA-Starter/V2.0.6/gcastarter-20261219_183500/`.
The ABTI mirror contains `results.md`, `sysout.md` and `postmortem.md`.
