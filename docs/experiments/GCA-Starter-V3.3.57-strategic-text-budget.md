# GCA Starter V3.3.57 — Strategic text input budget

## Change

Raised `STRATEGIC_TEXT_INPUT_TOKEN_LIMIT` in `agents/_gcastarter/gameplay.py`
from 1,000 to 2,000 estimated non-image input tokens. The existing section-aware
compaction remains active, and screenshot selection/image payload handling is
unchanged. V3.3.57 is the active default profile.

## Reason

The V3.3.56 confirmation trace recorded 57 ordinary strategic request preparation
failures across three Cavebots episodes. Estimated requests ranged from 1,074 to
1,112 text tokens, exceeding the hard 1,000-token cap by 74–112 tokens. They
failed before HTTP submission. The episodes submitted only five ordinary
strategic requests total, so configured LLM intervals could pass without an
ordinary gameplay request; recovery requests were more likely to fit their
smaller context.

The 1,000-token limit was an application-side text budget, not the model's context
limit. The 2,000-token setting provides room for the observed minimum prompt plus
additional execution/game context. Images remain outside this text budget.

## Verification

- Added a regression covering prompts between 1,000 and 2,000 tokens.
- Updated budget and version assertions for V3.3.57.
- No gameplay benchmark was run; score impact is unvalidated.
