# GCA Starter V3.5.6 — preserve the initial LLM wait across lifecycle screens

The first lifecycle scene invalidation no longer moves the ordinary strategic
request deadline to lifecycle observation time plus `--llm-freq`. It preserves
the initial deadline established from `--wait-llm-call` (also exposed as
`--llm-delay`) until the first strategic request is submitted. Later lifecycle
contexts continue to use the configured recurring interval.

A focused regression covers a 5 second initial wait with a 10 second recurring
frequency and verifies the original game-time and monotonic deadlines survive
the first lifecycle invalidation. Existing tests verify later contexts retain
the 10 second cadence. No gameplay benchmark was run; score impact is
unvalidated.
