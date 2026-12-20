# GCA Starter V2.0.14 lifecycle recovery

## Change

The CPU now compares each observation with a remembered initial title screen,
keeps start and restart scripts out of normal exploration, and lets a recognized
lifecycle screen preempt an active script and the strategic priority queue. A
lifecycle action is verified by a recent issued input followed by two consecutive
observations that no longer match the title screen. This handles official GGA
`skip` continuation responses and static gameplay frames. If the screen does not
transition, bounded key retries continue. ABTI capability health now uses the V2
script-arbitration trace to assess lifecycle activation and recovery.

## Root cause

The V2.0.11 trace showed a `sequence` physically dispatched at 1.9 seconds, while
the next official GGA observation reported `skip` as the active sequence continued.
The adapter treated that response as a failed lifecycle action. Later, the first
active-game frame differed strongly from the remembered title, but subsequent
frames were nearly static; requiring two high-difference observations prevented
the start transition from being confirmed. This left the CPU cycling in lifecycle
recovery while Off Line was already playable.

The earlier V2.0.10 post-mortem's `8.6–39.6s` restart interval was also
misclassified as continuous. Rechecking its retained screenshots shows alternating
short gameplay rounds and title/death screens: play at 9.0–11.2s, 12.4–16.6s,
17.2–19.4s, 20.6–24.4s, 25.0–27.8s, 28.4–31.2s and 33.4–37.6s, separated by
title-like frames. The screenshots at 8.4s (`frame-000000168.jpg`) and 9.0s
(`frame-000000180.jpg`) show the title and active gameplay respectively. The
31-second span therefore represents repeated short attempts with frequent
death/restart transitions, not one uninterrupted period stuck on a restart
screen. This corrects the earlier sparse-sample interpretation.

## Validation

Focused GCA Starter and ABTI tests pass, including a regression where the official
runtime returns `skip` and the active game screen remains visually unchanged over
the confirming observations. Capability-health tests confirm lifecycle transitions
are visible in ABTI.

The 60-second Off Line diagnostic used Codex app-server with `gpt-6-luna` and
completed with raw score 15 and normalized score 0.019206. Trace states changed
from `start` at 1.4s to `active` at 2.0s; the first restart was recognized at 5.2s
and returned to active by 10.0s. A later restart at 13.8s did not return to active
until 34.6s; another restart began at 39.4s and remained unresolved at episode end.
The run demonstrates start-screen recognition and recovery, but it also shows a
long failed/repeated restart interval and poor score. This is functional evidence,
not a gameplay improvement. The standard four-game benchmark was not run.

The run artifact is `data/experiments/GCA-Starter/V2.0.13/gcastarter-v2-0-13-offline-restart-codex-60s`.
Its ABTI investigation completed with status `limited`; the preserved report and
trace remain the source for further restart analysis.
