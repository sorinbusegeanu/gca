# GCA Starter V3.2.31 — Strategic memory deduplication

## Change

Moved the four general strategic principles from `agents/_gcastarter/memory.md`
into the system prompts for strategic prompt variants V1, V2 and V3. The memory
file is now empty; game-independent memory can focus on accumulated transferable
knowledge that complements those principles.

Training consolidation now asks for structured candidate lessons and presents
the strategic system prompt principles alongside existing cross-game memory.
Before persistence, candidate lessons are checked against both sources and
against other accepted candidates using normalized semantic token overlap.
Duplicate or paraphrased lessons are discarded. A valid review with no new
knowledge is recorded as `no_new_knowledge` and counts as a successful review.

## Validation

- Focused memory, capability-health, and transferable-memory tests: **8 passed**.
- Full repository test suite: **2,277 passed, 14 skipped, 1 failed**. The
  remaining failure is outside the memory changes:
  `test_ppocr_worker_echoes_request_id_for_server_correlation` expected
  `ppocr_worker.main()` to return `0`, but it returned `None`.
- Gameplay benchmark: not run; score impact is unvalidated.

