# GCA Starter V3.2.2 Score Reward Debug Events

## Change

Added correlated `gcastarter.score_reward_calculated` events with previous and
current score, applied reward, rewarded script ID, source observation ID,
attribution status and candidate execution IDs. `gcastarter.score_baseline_reset`
events record reset reasons and prior/current scores for explicit context resets
and score decreases. Events go to the existing runtime trace and debug event log.

Score comparison, attribution and reward application are unchanged.

## Validation

Focused CPU and V2 tool tests verify event payloads and trace/debug writer output.
The relevant unit suites passed; no gameplay benchmark was run.
