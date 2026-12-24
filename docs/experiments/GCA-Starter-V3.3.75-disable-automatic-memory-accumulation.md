# GCA Starter V3.3.75 — Disable automatic transferable-memory accumulation

`agents/_gcastarter/memory.md` is empty. Strategic gameplay still reads transferable knowledge through the existing shared-memory loader, so previously or explicitly supplied advice remains supported. The `--train` orchestrator no longer launches `tools.gcastarter_memory_training` or writes transferable lessons between games; its manifest marks accumulation disabled. The standalone consolidation CLI and `strategic_memory.py` read/write APIs remain available for future explicitly selected workflows.

Focused tests verify that the packaged memory file is empty and that sequential training records disabled consolidation without modifying shared memory. No gameplay benchmark was run; score impact is unvalidated.
