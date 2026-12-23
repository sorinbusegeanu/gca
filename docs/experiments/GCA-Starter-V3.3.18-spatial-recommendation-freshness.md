# GCA Starter V3.3.18 — Spatial recommendation freshness

## Evidence and change

The V3.3.17 postmortem reports stale spatial recommendations in all four games, including 12/16 correlated Asteroid executions and 52/54 Cavebots executions. Source review found that the CPU received all library arms and the current strategic queue without checking the recommendation's source timestamp. The recommendation freshness window already uses the configured strategic interval. V3.3.18 excludes a spatial script arm from new CPU selections when its source observation is older than that interval. It leaves non-spatial scripts, ordinary CPU arms and scripts already in progress alone. A later response can make the script eligible again by refreshing its origin timestamp.

## Validation

- CPU and gameplay regression suites: pending.
- Four-game 100-second gameplay run: pending.
- Previous corrected run: V3.3.17 `v3317-20261223_025923-gcastarter`, aggregate normalized score 0.080194.

## Validation result

The four-game run `v3318-20261223_031542-gcastarter` completed with aggregate normalized 0.078018: Asteroid 530 (0.092014), Blarglike 1 (0.000000), Cavebots 99 (0.165000), Off Line 43 (0.055058). It was below the corrected V3.3.17 run at 0.080194. Stale spatial measurements remained: Asteroid 3/4 correlated spatial executions, Cavebots 16 stale recommendations, and Blarglike source-to-execution median 31.1 s. Trace review showed selection-time expiry alone did not prevent long selected scripts from continuing past the freshness window. V3.3.18's selection-only correction did not establish score or freshness improvement.
