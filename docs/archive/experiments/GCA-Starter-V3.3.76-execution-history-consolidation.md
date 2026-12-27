# GCA Starter V3.3.76 — Execution history consolidation

Strategic execution history now aggregates nonconsecutive script-step records by script and unique execution ID. Invocation completion requires verified completed evidence for every defined step; incomplete invocations remain partial/failed and interruptions remain distinct. Both CPU and strategic gameplay script outcomes are retained, while lifecycle-only controls stay outside gameplay history.

Objective indicator changes, score changes and OCR failure feedback are selected from the actual interval between consecutive strategic observations. Objective attribution remains explicit and uncertain changes are not assigned to a script based on timing alone. Physical completion remains separate from score or objective effectiveness.

The request trace stores the exact execution-history section extracted from the final fitted prompt and the raw step evidence separately. Final emergency prompt compaction preserves this section. Focused validation: `tests/test_gcastarter.py` and `tests/test_gcastarter_gameplay_scripts.py` (303 passed). No gameplay benchmark was run; score impact is unvalidated.
