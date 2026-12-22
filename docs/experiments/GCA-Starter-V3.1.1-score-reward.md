# GCA Starter V3.1.1 Score Reward

## Change

GCA Starter now submits current screenshots to the existing asynchronous PP-OCRv5 worker in CPU and strategic V3 gameplay. The worker invokes the typed `GetScore` interface and posts source-correlated results to the main decision loop. Valid cumulative score increases are added to the existing visual responsiveness and novelty reward for confirmed CPU or strategic script execution, then attributed through the existing script statistics and UCB selection.

The first valid score establishes the baseline. Missing or invalid readings leave it unchanged. A score decrease establishes a new baseline without negative reward; StartRestart entering a restart state also clears the baseline. Episode initialization clears it through the explorer reset.

## Validation

Focused score and tool tests: 5 passed. Full GCA Starter regression suite: 349 passed in 8.06s.

No gameplay benchmark was run, so score impact is unvalidated.
