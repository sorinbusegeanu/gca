# GCA Starter V1.2.2 — Configurable per-game duration

## Change

Added `--duration SECONDS` to `python -m tools.gcastarter`. It sets the real-time
budget separately for every game in the four-game run; it does not divide a total
run budget. The default remains 300 seconds per game. The CLI rejects non-positive,
non-finite and non-numeric values, and forwards the value through the benchmark's
existing `--duration-s` setting.

Example: `.venv/bin/python -m tools.gcastarter --duration 30` runs each of the four
games for 30 seconds (120 seconds of gameplay total, excluding setup and teardown).

## Validation

Targeted runner tests cover the 300-second default, a fractional override, argument
forwarding and invalid values. No gameplay benchmark was run, so score impact is
unvalidated.
