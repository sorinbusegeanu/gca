# GCA Starter V2.1.7 — Runtime evidence and recovery validation

## Scope

Fix the confirmed V2.1.6 runtime evidence, CPU recovery, verification and offline analysis defects. The CPU script architecture, inference scheduling and gameplay selection strategy are unchanged.

## Changes

- The GGA adapter carries confirmed terminal frames from accepted native actions and completed programs into shared execution records. Confirmed terminal frames remain valid when they equal the observation frame.
- Shared verification accepts physically timestamped press/release intervals without requiring a duplicate termination timestamp. Frame-quantized dispatch intervals contribute to native duration, and input states are ordered by physical dispatch time.
- Unexpected wheel input during keyboard or mouse-button holds is a mismatch. Every native dispatch correlated with the current invocation and step requires native completion evidence.
- Sequence wheel actions emit physical dispatch evidence.
- CPU candidates with unsupported controls are skipped safely. Generic lifecycle fallback scripts no longer make ordinary movement keys lifecycle-only.
- Postmortem and script consolidation no longer substitute observation arrival for missing dispatch time. Postmortem held-input intervals use physical dispatch timestamps and confirmed release events.

## Validation

Affected suites: 160 passed across execution verification, standalone V2 scripts, postmortem and script consolidation tests.

No gameplay benchmark was run. Score impact is unvalidated.
