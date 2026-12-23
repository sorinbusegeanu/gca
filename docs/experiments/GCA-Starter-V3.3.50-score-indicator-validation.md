# GCA Starter V3.3.50 — score-indicator validation

The V3.3.47 Cavebots FastEval3 run `v3347-20261223_145440-gcastarter` completed at normalized mean 0.250000 (raw 129, 197 and 124). Its initial automatic postmortem failed. Regeneration with the current deterministic postmortem code exposed and fixed its undefined recommendation-freshness constant; the report now reads the configured interval from the benchmark config.

Trace review confirmed that a strategic response registered `Core HP` as a score indicator. At observation `gga-1:cavebots:1172`, PP-OCR reported source text `oe k 1` at confidence 0.303 from the Core HP region, while `GetScore` converted it to `Score: 1`. This misclassified health region could enter score reward state. V3.3.50 reclassifies clearly health-like labels (`HP`, health, lives, energy, mana, shield, armor, ammo and fuel) as resources before storing indicators. Other score labels remain unchanged.

Regression tests cover the Core HP misclassification and preserve ordinary Score/resource registration. Additional postmortem tests cover the default freshness threshold and configured strategic interval. Focused tests pass. Gameplay impact is not yet validated; the supplied benchmark command is the matched evaluation for this version.

The V3.3.47 baseline has three valid repetitions. A prior single V3.3.47 run reached 0.498333 normalized, but that single result is not treated as a stable mean. Compare V3.3.50 against the three-repetition baseline using the deterministic postmortem score comparison before retention.
