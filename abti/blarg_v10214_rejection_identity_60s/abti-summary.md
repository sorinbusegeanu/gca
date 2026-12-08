# ABTI Summary

- **Run:** `V10.2.14` / `blarg_v10214_rejection_identity_60s`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 38 / 51 registered checks supported by evidence
- **Checklist results:** 31 pass, 7 warning, 0 fail, 8 insufficient evidence, 5 not applicable
- **Model calls:** 5

## Warnings, failures and evidence gaps

- **INSUFFICIENT_EVIDENCE R-13:** Action persistence and cancellation — No terminal action execution evidence was available.
- **WARNING E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure or response parsing failure occurred during gameplay.
- **WARNING S-02:** Input-grounded player identity evidence — No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
- **WARNING T-04:** Tactical recommendation age and processing stages — Capture-to-arbitration p95 is 0.8795700590126216 s; successful requests 180/182; stage samples 710.
- **WARNING T-05:** Tactical decision influence and outcome evidence — Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **INSUFFICIENT_EVIDENCE F2-01:** Screenshot availability and integrity — Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE V82-05:** Reward attribution — Attributed reward events reference a physical-dispatch trace record.
- **INSUFFICIENT_EVIDENCE V82-06:** Objective reward learning influence — CPU updates require attributed execution, candidate identity and applied learning evidence.
- **INSUFFICIENT_EVIDENCE V82-07:** Objective reward duplicate prevention — Each reward event is applied no more than once.
- **INSUFFICIENT_EVIDENCE V82-09:** Objective extraction runtime budget — Asynchronous processing latency p95 compared with 0.020s.
- **INSUFFICIENT_EVIDENCE V82-10:** Offline reward/progress alignment — Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Prioritized next activities

1. Address **S-02** (WARNING): No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
2. Address **R-06** (WARNING): Inference failure or response parsing failure occurred during gameplay.
3. Address **T-04** (WARNING): Capture-to-arbitration p95 is 0.8795700590126216 s; successful requests 180/182; stage samples 710.
4. Address **T-05** (WARNING): Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
5. Address **E-03** (WARNING): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
6. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
7. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

## Evidence gaps for future validation

- **R-13:** No terminal action execution evidence was available.
- **F6-04:** Checked rejection and expiry records for specific reasons.
- **F2-01:** Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **V82-05:** Attributed reward events reference a physical-dispatch trace record.
- **V82-06:** CPU updates require attributed execution, candidate identity and applied learning evidence.
- **V82-07:** Each reward event is applied no more than once.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Functional diagnostics (G1-G6)

Compact trace-backed view. `Observed` is not a causal score claim; expected impact tiers are qualitative and require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — blarg_v10214_rejection_identity_60s_r01_01_blarglike_blarglike

- **G1 — Objective understanding (observed):** understood validated objective Gather nutrients and descend the dungeon stairs before battery reaches zero. in 35.3s; refined to {'success_conditions': [{'text': 'Reach the stairs and descend be because Initial state: prioritize battery-aware explo Priority: blarglike:late_objective_initialization (high_potential; observed_weakness).
- **G2 — Game-state understanding (observed):** player cpu-provisional:gga-1:blarglike:12785; tracked resource, threat; 185 meaningful state changes; lifecycle uncertain 21%; weakness: player identity was tracked without a usable position Priority: no priority finding.
- **G3 — Behaviour selection (observed):** selected produce the documented effect of ArrowDown because recorded score terms: exploration_bonus=0.4, strategic_preference; visual assessment unclear; 120 behaviour transitions Priority: blarglike:visual_quality_not_assessed (unknown; insufficient_evidence).
- **G4 — Action execution (observed):** possible interruption 1.2s (held-input state must be checked); 271 confirmed inputs Priority: no priority finding.
- **G5 — Objective progress (observed):** no behaviour-linked progress observed; 0 valid of 329 indicator measurements Priority: no priority finding.
- **G6 — Learning and adaptation (observed):** no acquired mechanic or resulting behaviour adaptation recorded Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:late_objective_initialization [G1; high_potential]:** Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency. Evidence: 8b28f234408d41e98d25ba672ddf2ab3.
- **blarglike:no_valid_objective_measurements [G5; medium_potential]:** After objective validation, schedule indicator discovery against visible UI anchors and record measurement skips with source observation and required anchors; measure the end-to-end path to attributable reward. Evidence: 7cc81641b0f6449e95e62665181b1bf6, 05df9bbd1c484536a9d99974e616aa22, 64f217d6e8174d1f936bb50e166f7ddd, 11a3534be441407ba702fe6ac8bb6928, b3e61caea2f04318b9ef64e7b787c9c3.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 3c5c0de044c846e489165a0e7f51b7f8, 67e1a3cbf6cd43a79a90b32435c88777, 80b6a8281dee470aaec0d6c980403ec8, d5b617591fbd4eeaacdbeb8365a958f5.

Investigation statuses: {"complete": 0, "deferred": 5, "failed": 0, "incomplete": 0, "timed_out": 2, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 2}

Classification freshness: `current`; classification duration: `86.281s`; investigation duration this resume: `6.461s`; cumulative investigation duration: `6.461s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `29.965s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V10-01 | timed_out | timed_out | 3.231 | 1 | TimeoutError: investigation exceeded 3.2s wall-clock budget |
| V887-01 | timed_out | timed_out | 3.23 | 1 | TimeoutError: investigation exceeded 3.2s wall-clock budget |
| V889-05 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V889-02 | deferred | None | N/A | 0 |  |
| V10-02 | deferred | None | N/A | 0 |  |
| V10-03 | deferred | None | N/A | 0 |  |

Codex reported 7 distinct issues and 0 actionable improvements.
