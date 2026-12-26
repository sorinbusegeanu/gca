# GCA Starter V3.5.7 — fill the shared screenshot buffer before the first LLM call

The shared strategic screenshot buffer now records screenshots throughout
lifecycle transitions and survives the initial lifecycle context invalidation.
Before the first ordinary or recovery LLM request, the scheduler waits until
the buffer holds the configured number of images, capped by the buffer's
capacity and `--llm-img`. Screenshot sampling still follows `--sample-freq`.
The initial strategic delay remains a lower bound; the first call can occur
later when the image batch has not filled yet.

Focused regressions cover lifecycle screenshot retention and withholding the
first request until all six configured images are present. No gameplay benchmark
was run; score impact is unvalidated.
