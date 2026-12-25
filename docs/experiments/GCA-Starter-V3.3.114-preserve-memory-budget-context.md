# GCA Starter V3.3.114 — preserve memory-budget context

## Hypothesis

The V5 memory-budget guidance can only affect decisions if it survives strategic input compaction. The V3.3.113 saved request did not contain its new `Memory budget` section because the hard-limit fallback preserved the memory update contract and episode memory but omitted that section. V3.3.114 carries the complete budget section through that fallback and places the untrusted-memory directive in the system prompt, where user-prompt compaction cannot remove it.

## Change

The hard-limit prompt fitter recognizes `Memory budget`, extracts it as a first-class section and retains it in its final refit loop. Episode-memory admission rules and word limits are unchanged. A regression test constructs an oversized V5 prompt and confirms that both current per-category capacity and the instruction to ignore embedded note directives survive fallback compaction.

## Prior candidate outcome

V3.3.113 scored raw 101 / normalized 0.168333 versus V3.3.112 baseline raw 111 / normalized 0.185. With one run per version the existing statistical comparison was inconclusive. Candidate V3.3.113 was not provisionally retained: its saved first request lacks the `Memory budget` section, 27/32 answers had category-budget rejections, and 13/32 plans exceeded the plan contract. The prompt change was therefore not delivered through fallback compaction and no functional or gameplay improvement was demonstrated.

## Benchmark

The matched 300-second Cavebots V3.3.114 run is pending. Baseline reference remains V3.3.112, raw 111 / normalized 0.185; best-performing reference remains V3.3.112. V3.3.113 is retained as historical candidate evidence only.
