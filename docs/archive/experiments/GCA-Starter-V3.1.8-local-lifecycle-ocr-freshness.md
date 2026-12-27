# GCA Starter V3.1.8 Local Lifecycle OCR Freshness

## Change

The asynchronous Start_Restart OCR cache previously reused a result whenever
coarse whole-screen similarity was at least 0.80. On the retained Blarglike
transition from frame 412 to frame 416, that matcher returned 1.0 despite the
message changing from a wall collision to `MISSION SUCCESS - Press R to
restart!`.

Cache reuse and OCR-source freshness now also check overlapping 90×60 regions
at source resolution. A region with grayscale mean absolute difference above
10 invalidates the cached result. The 10-level limit reuses the existing
per-region threshold used by screen similarity. The rest of lifecycle OCR and
action selection is unchanged.

## Validation

- Regression test creates a localized lifecycle text change that leaves the
  whole-screen score at 1.0, then verifies Start_Restart schedules fresh OCR
  and selects the restart key.
- Replayed retained Blarglike frames 412 and 416 through the asynchronous
  Start_Restart controller. Fresh OCR classified frame 416 as `restart` and
  selected `R` after the OCR worker completed.
- Focused lifecycle and version tests: 70 passed.
- No gameplay benchmark was run; score impact is unvalidated.
