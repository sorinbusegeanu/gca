# GCA Starter V2.0.17 — Strategic request frequency

## Change

- First strategic request at 10 seconds, then every 10 seconds.
- Sample screenshots once per second.
- Each request includes the latest 10 screenshots in chronological order and
  execution history from the preceding 10 seconds.
- Scheduled requests remain skipped while another request is pending.
- Both V2 strategic prompt variants describe the updated evidence windows.

## Validation

- Focused GCA Starter strategic scheduling and context-window regressions pass.
- Gameplay benchmark: not run. Score impact is unvalidated.
