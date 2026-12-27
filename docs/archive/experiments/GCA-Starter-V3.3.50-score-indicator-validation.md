# GCA Starter V3.3.50 — score-indicator validation

The V3.3.47 Cavebots FastEval3 run `v3347-20261223_145440-gcastarter` completed at normalized mean 0.250000 (raw 129, 197 and 124). Its initial automatic postmortem failed. Regeneration with the current deterministic postmortem code exposed and fixed its undefined recommendation-freshness constant; the report now reads the configured interval from the benchmark config.

Trace review confirmed that a strategic response registered `Core HP` as a score indicator. At observation `gga-1:cavebots:1172`, PP-OCR reported source text `oe k 1` at confidence 0.303 from the Core HP region, while `GetScore` converted it to `Score: 1`. This misclassified health region could enter score reward state. V3.3.50 reclassifies clearly health-like labels (`HP`, health, lives, energy, mana, shield, armor, ammo and fuel) as resources before storing indicators. Other score labels remain unchanged.

Regression tests cover the Core HP misclassification and preserve ordinary Score/resource registration. Additional postmortem tests cover the default freshness threshold and configured strategic interval. The affected suites passed (202 tests).

The matched V3.3.50 FastEval3 completed all three 300-second repetitions: raw 150, 148 and 249; normalized mean 0.303889. The V3.3.47 baseline was raw 129, 197 and 124; normalized mean 0.250000. The candidate mean is higher by 0.053889, but the deterministic one-sided Welch comparison found no statistically significant deterioration (p=0.7614). This supports retaining V3.3.50 as the current working version; it does not establish a statistically significant score improvement. V3.3.47 remains the best-performing reference because superiority has not been established.

Artifacts: `data/experiments/v3350-20261223_152936-gcastarter/` and `abti/v3350-20261223_152936-gcastarter/`.

Postmortem review found a separate reporting defect: its benchmark raw score uses the last `current_score` field (141 in repetition 1) instead of the evaluator's `best` value (150), even though `results.md` and normalized score use the correct evaluator result. This does not affect the benchmark runner's scores or comparison above; deterministic postmortem raw-score reporting remains to be corrected.
