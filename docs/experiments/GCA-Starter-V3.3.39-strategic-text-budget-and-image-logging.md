# GCA Starter V3.3.39 — Strategic text budget and image logging

## Change

- Limit the token estimate for strategic system and user prompt text to 1,000.
- Exclude screenshots and the structured response schema from that text-only budget.
- Preserve the selected screenshot list (up to ten) when compacting prompt text.
- Record `prompt_text_tokens`, `attached_image_count`, and a concise
  `request_summary` such as `Prompt 124tok + 5 imgs` at request submission and
  in the debug inference record.

## Validation

- Focused gameplay, debug and version-registry suites: 198 passed.
- 30-second Cavebots run completed with `--qwen4 --reasoning off --strategic-prompt v3
  --max-scripts 10 --max-words 100 --llm-freq 10 --sample-freq 1 --debug
  --no-postmortem --game cavebots`.
- Run: `v3339-20261223_104210-gcastarter`; score 29 / 0.048333.
- One request was submitted at 9.8 s: `Prompt 947tok + 9 imgs`. The trace and
  submission-time debug event agree on 947 text tokens and nine attached images.
  The episode ended before another request completed; response-time summaries
  were `N/A`, as expected for this short smoke.
- The first request attached nine images because only nine screenshots had been
  sampled by 9.8 s. The ten-image limit is a cap, not a requirement to attach ten.
- Gameplay score impact is not assessed by this smoke.
