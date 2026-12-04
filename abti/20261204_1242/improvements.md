# Improvements

No actionable proposals were recorded. See `trace-analysis.md`.

## Post-run runtime finding

B ended early in three games after a tuple-form objective-indicator region caused tactical prompt construction to raise AttributeError. This was a harness bug, not a model/server failure. The fix accepts list/tuple/mapping region representations and is unit-tested after the run; no gameplay rerun was performed.

Follow-up code correction after this run: selected tactical recommendation provenance is now retained by CPU action trial ID so the authoritative executor can reconcile dispatches after a recommendation is consumed. This is covered by deterministic tests; the saved run metrics are unchanged and live validation remains open.
