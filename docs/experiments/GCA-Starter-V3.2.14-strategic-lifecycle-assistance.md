# GCA Starter V3.2.14 — Strategic lifecycle assistance

## Change

When StartRestart has exhausted grounded lifecycle candidates or a completed recovery attempt has not confirmed active gameplay, the existing asynchronous strategic inference client can receive a recovery-specific request. The request includes the latest screenshot, public controls, lifecycle assessment and execution outcomes for prior attempts in the current recovery opportunity.

The existing strategic response contract has an optional `recovery_action`, shaped as either a supported key or normalized click coordinates. The response does not directly own or dispatch input. StartRestart matches the recommendation against its current-screen candidates, which already enforce lifecycle state, visible button grounding and supported controls. It then uses the existing native script executor and assesses the resulting screen as before.

Recovery requests carry the current recovery opportunity ID. Responses from a changed or completed opportunity are discarded. The request cadence uses the configured strategic interval. Normal gameplay requests remain restricted to active gameplay, and recovery does not change CPU reward calculation.

ABTI capability health records recovery-specific requests and response errors, and counts a successful output only when StartRestart selects a strategic recommendation for execution.

## Validation

Focused gameplay, StartRestart, observation-tool, capability-health and version tests pass (262 passed). No gameplay benchmark was run; score impact is unvalidated.
