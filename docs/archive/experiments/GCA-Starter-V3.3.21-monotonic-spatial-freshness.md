# GCA Starter V3.3.21 — Monotonic spatial freshness

## Root cause

In `v3320-20261223_034406-gcastarter`, Cavebots observation `gga-1:cavebots:348` was recorded at monotonic 735430.415 and `dig_right_3` began at monotonic 735438.956, an actual age of 8.54 seconds. The trace's `elapsed_gameplay_s` fields were 17.4 and 28.17, respectively, yielding 10.77 seconds. Recommendation freshness therefore mixed elapsed clocks with different origins. The runtime gate compared screenshot/game elapsed values, while physical action and postmortem events could use a different elapsed origin.

## Change

V3.3.21 retains a monotonic timestamp for each processed observation and uses it to expire spatial recommendations at the current decision boundary. When those monotonic timestamps are unavailable, the existing observation-time comparison remains the fallback. The postmortem now resolves source observation monotonic timestamps and uses monotonic source, response and native-start values as a complete chain; it uses elapsed gameplay timestamps only when a complete monotonic chain is unavailable.

## Validation

- Focused clock-domain regression tests: pass.
- Relevant gameplay and postmortem suites: 356 passed.
- Four-game 100-second run `v3321-20261223_040647-gcastarter` completed: aggregate normalized score 0.065102 (Asteroid Capitalist 0.034722; Blarglike 0; Cavebots 0.161667; Off Line 0.064020). V3.3.20 scored 0.063240, a +0.001862 difference from one run per version.
- Recomputed with monotonic source/response/execution timestamps, stale spatial counts were Asteroid 1 and Cavebots 3, compared with V3.3.20's 1 and 15. The prior V3.3.20 report's 22 Cavebots stale count was inflated by mixed elapsed-clock origins. Recommendation source-to-execution median was 9.55s in Cavebots and 9.33s in Asteroid; the V3.3.20 medians were 10.79s and 13.30s. This validates the measurement correction and supports improved freshness, while score impact remains unproven.
- The V3.3.21 postmortem completed as partial; gameplay and score traces were retained.
