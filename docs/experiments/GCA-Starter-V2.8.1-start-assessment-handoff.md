# GCA Starter V2.8.1 — Start assessment handoff

## Root cause

Off Line keeps the `press space to start` instruction visible during active
play. After dispatching Space, Start_Restart retained input ownership throughout
its transition-confirmation window. It could therefore both block CPU gameplay
and reinterpret the persistent start instruction as a new recovery opportunity.

## Changes

- After a start attempt reaches terminal feedback, Start_Restart yields input to
  CPU gameplay while it assesses fresh screenshots.
- Two fresh changed screens confirm the active transition. An unchanged screen
  keeps gameplay input available during the existing retry wait; a subsequent
  recovery candidate reacquires input when dispatched.
- During active gameplay, persistent start text alone does not trigger recovery.
  The controller still accepts explicit restart cues and a return to the saved
  start-screen reference.
- The V2 integration keeps the current recovery context during the yield, so
  Start_Restart continues assessing and can retry without starting a duplicate
  recovery opportunity.

## Validation

Focused regressions cover changed and unchanged post-start screens, the
persistent Off Line start prompt, recovery-context retention and CPU action
selection during lifecycle assessment. The focused Start_Restart and V2 script
test suites pass (159 passed, with one unrelated stale memory assertion excluded). The unfiltered combined run exposed that assertion because it conflicts with the V2.8.0 documented memory-consolidation behavior. No gameplay benchmark was run; score impact is unvalidated.
