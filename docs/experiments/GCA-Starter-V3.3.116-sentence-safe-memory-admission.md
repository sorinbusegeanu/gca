# GCA Starter V3.3.116 — sentence-safe memory admission

## Hypothesis

V3.3.115 admitted over-budget memory batches, but word-prefix truncation could detach a qualifier or leave an unfinished sentence. Keeping complete sentences under the existing category budgets should preserve more usable memory while retaining atomic admission.

## Change

When an overflowing touched entry contains sentence boundaries, V3.3.116 retains the longest consecutive prefix of complete sentences that fits. If its first complete sentence cannot fit, the entry is omitted and reported in `omitted_entry_ids`. Punctuation-free fragments keep the previous whitespace-word fallback. In-budget entries and the existing memory budgets are unchanged.

## Validation

Added regressions for retaining a complete first sentence, omitting a complete sentence that cannot fit, and protecting common abbreviations. Focused episode-memory tests: 4 passed. Broader targeted GCA suite: 248 passed. Independent review found no remaining issue.

## Benchmark

Matched 300-second Cavebots benchmark: raw 121 / normalized 0.201667, artifact `data/experiments/v33116-20261224_224842-gcastarter`. Deterministic comparison with V3.3.115 (raw 129 / normalized 0.215) and V3.3.112 (raw 111 / normalized 0.185) is inconclusive at n=1 per version. Sentence-safe admission ran in 11 compacted batches; 2 entries were omitted. Provisionally retain V3.3.116 as current working for the exercised correctness fix; keep V3.3.112 as best-performing reference and do not claim score improvement. The integrated assessment is in the artifact directory.
