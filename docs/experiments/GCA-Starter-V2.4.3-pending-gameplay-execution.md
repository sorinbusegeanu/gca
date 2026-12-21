# GCA Starter V2.4.3 — Lifecycle recovery during pending gameplay execution

## Hypothesis

If a lifecycle screen is recognized while the previous CPU script is still
running, Start_Restart must wait before creating an attempt. Then the integration
can dispatch the first recovery action as soon as native gameplay execution
finishes, and physical feedback remains correlated to an action that was actually
sent.

## Root cause

The V2.4.2 four-game trace showed that Asteroid Capitalist and Off Line each had
an initial recovery opportunity with no attempts through the 60-second episode.
The trace showed a preceding CPU opener script running when the recovery screen
was first recognized. Start_Restart selected and retained a recovery attempt
before the policy's existing pending-native-execution gate withheld dispatch.
Later feedback belonged to the opener script, so the recovery tool correctly
refused to attribute it to its undelivered attempt and stayed blocked.

## Correction

Start_Restart now returns an input-free wait decision whenever a native gameplay
execution is still pending, before it creates or stores a recovery attempt. On
the next observation after that execution completes, normal candidate selection
proceeds and the recovery attempt ID is created alongside the returned action.
The agent integration interface and runtime dispatch behavior are unchanged.

## Validation

A targeted regression verifies that a start/restart observation with pending
gameplay execution creates no attempt, then returns a grounded recovery action
when execution is no longer pending. The requested four-game 60-second
`--eval-start-restart` rerun is pending.
