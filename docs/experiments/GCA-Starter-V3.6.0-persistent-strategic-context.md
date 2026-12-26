# GCA Starter V3.6.0 — Persistent strategic text context

## Hypothesis

Keeping accepted strategic text across inference calls will give the V6 controller
continuity for findings, decisions, execution feedback and indicator values without
retransmitting prior screenshots. Stable text precedes the current images in each
Strata Chat Completions request. The request ordering is implemented; actual Strata
KV-cache reuse is not verified.

## Changes

- Register `V3.6.0-GCA-Starter` as the default GCA Starter profile.
- Initialize an episode-local text conversation with game identity, rules, controls,
  episode findings and transferable strategic memory.
- After a response is accepted, append the text prompt and parsed response as one
  user/assistant turn. Screenshots are attached only to the current request and are
  never copied into history.
- Compact context by removing the oldest complete turns while retaining the episode
  bootstrap and newest turns under the existing 3,000-token strategic text budget.
- Reset the conversation when episode state resets.
- Replace stale spatial entries with the newest record for the same target identity.
  When spatial budget is exceeded, retain player state first, then objective-relevant
  targets, then newer observations. Global compaction keeps consolidated findings
  ahead of incidental spatial observations.

## Verification

The affected GCA Starter suite passes (455 tests). The full non-GPU repository suite
passes (2,619 passed, 14 skipped). Coverage exercises Chat Completions message
ordering and image replacement, accepted-turn persistence, bootstrap content, episode
reset, context compaction, same-target spatial replacement, player/objective spatial
priority, and the active version registry. No gameplay benchmark was run for V3.6.0;
gameplay score impact is unvalidated.

## Cache limitation

Putting stable text before changing screenshot content is intended to support prefix
cache reuse. The Strata endpoint's actual cache behavior and reuse rate remain
unverified; this record makes no performance claim.
