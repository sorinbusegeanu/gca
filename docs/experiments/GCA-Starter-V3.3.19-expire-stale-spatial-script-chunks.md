# GCA Starter V3.3.19 — Expire stale spatial script chunks

## Evidence and change

V3.3.18 used the configured 10-second interval to exclude stale spatial recommendations when selecting a new script, but postmortem freshness remained poor (Asteroid 3/4 stale spatial executions; Cavebots 16 stale; Blarglike source-to-execution median 31.1 s). A selected long spatial script can continue across later decision boundaries, so checking only before initial selection leaves the stale behavior active. V3.3.19 rechecks at every chunk boundary. When the preceding native chunk has terminated and the original source is older than one configured strategic interval, it drops the remaining spatial script and returns selection to the CPU explorer. It does not interrupt an executing native chunk or affect non-spatial scripts.

## Validation

- Focused CPU/gameplay/version regression tests: 266 passed.
- Run `v3319-20261223_032938-gcastarter` completed all four games at 100 seconds. Aggregate normalized score: 0.065038 (Asteroid Capitalist 0.081597; Blarglike 0; Cavebots 0.151667; Off Line 0.026889), versus V3.3.18's 0.078018.
- Postmortem still classified 7 Asteroid and 22 Cavebots spatial executions as stale. Source review found V3.3.19's runtime expiry predicate only considered mouse-position scripts, while the postmortem also classifies scripts from spatial findings as spatial. This mismatch is addressed in V3.3.20.
