# ABTI Summary

- **Run:** `V10.2.11` / `blarg_v10211_initial_indicators_spatial_identity_60s`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 36 / 51 registered checks supported by evidence
- **Checklist results:** 31 pass, 5 warning, 0 fail, 10 insufficient evidence, 5 not applicable
- **Model calls:** 3

## Warnings, failures and evidence gaps

- **INSUFFICIENT_EVIDENCE R-13:** Action persistence and cancellation — No terminal action execution evidence was available.
- **WARNING E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure or response parsing failure occurred during gameplay.
- **WARNING T-04:** Tactical recommendation age and processing stages — Capture-to-arbitration p95 is 0.8650262540904805 s; successful requests 175/184; stage samples 682.
- **WARNING T-05:** Tactical decision influence and outcome evidence — Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **INSUFFICIENT_EVIDENCE F2-01:** Screenshot availability and integrity — Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE V82-05:** Reward attribution — Attributed reward events reference a physical-dispatch trace record.
- **INSUFFICIENT_EVIDENCE V82-06:** Objective reward learning influence — CPU updates require attributed execution, candidate identity and applied learning evidence.
- **INSUFFICIENT_EVIDENCE V82-07:** Objective reward duplicate prevention — Each reward event is applied no more than once.
- **INSUFFICIENT_EVIDENCE V82-09:** Objective extraction runtime budget — Asynchronous processing latency p95 compared with 0.020s.
- **INSUFFICIENT_EVIDENCE V82-10:** Offline reward/progress alignment — Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Prioritized next activities

1. Address **R-06** (WARNING): Inference failure or response parsing failure occurred during gameplay.
2. Address **T-04** (WARNING): Capture-to-arbitration p95 is 0.8650262540904805 s; successful requests 175/184; stage samples 682.
3. Address **T-05** (WARNING): Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
4. Address **E-04** (WARNING): First committed objective per episode, threshold 60.0 seconds.
5. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.

## Evidence gaps for future validation

- **R-13:** No terminal action execution evidence was available.
- **F6-04:** Checked rejection and expiry records for specific reasons.
- **F2-01:** Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **E-03:** Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **E-06:** Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **V82-05:** Attributed reward events reference a physical-dispatch trace record.
- **V82-06:** CPU updates require attributed execution, candidate identity and applied learning evidence.
- **V82-07:** Each reward event is applied no more than once.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Functional diagnostics (G1-G6)

Compact trace-backed view. `Observed` is not a causal score claim; expected impact tiers are qualitative and require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike

- **G1 — Objective understanding (observed):** objective=validated Gather nutrients from flowers and reach the stairs to descend before the battery runs out; score is ; initialization=61.479066291009076s; refinements=1 Priority: blarglike:late_objective_initialization (high_potential; observed_weakness).
- **G2 — Game-state understanding (observed):** lifecycle={'title': 6, 'uncertain': 72, 'active': 4, 'success': 24}; player=unidentified; uncertain time=0.2391; spatial updates=297 at mean 0.2s Priority: blarglike:player_identity_unresolved (high_potential; evidence_backed_capability_gap).
- **G3 — Behaviour selection (observed):** behaviour transitions=120; visual appropriateness={'unclear': 118, 'appropriate': 2} Priority: no priority finding.
- **G4 — Action execution (observed):** physical actions=272; failures=0; largest inter-dispatch gap=1.2s Priority: no priority finding.
- **G5 — Objective progress (observed):** valid measurements=0/135; attributed rewards=0 Priority: blarglike:no_valid_objective_measurements (medium_potential; observed_evidence_gap).
- **G6 — Learning and adaptation (observed):** learning updates=5; learned mechanics=0; resulting decision changes=0 Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: 9c59c634e5ff43eeb029d974405d7062, 0f47847ef2b34df28adeb206941ea3cf, 1fa8cd0d2c1e4ec3aa5fd8915835a0aa, 6587cca5a037426a94a16c3e4f85c35e.
- **blarglike:late_objective_initialization [G1; high_potential]:** Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency. Evidence: a57c2cf1360e4f7196ce2c36b5e8e8d8.
- **blarglike:no_valid_objective_measurements [G5; medium_potential]:** After objective validation, schedule indicator discovery against visible UI anchors and record measurement skips with source observation and required anchors; measure the end-to-end path to attributable reward. Evidence: fae1fcf10996419d93ab9cbd5f195af6, df16e78ca4374e34bb6f0b2f5021e79b, 36d7bd1115ef4e87b3c349dcb122492d, 71fd3f75e23a48cc846f5e8ab6157996, 811bf16e25a84f1bacf5a80b4e775f58.

Investigation statuses: {"complete": 0, "deferred": 5, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `98.258s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `21.737s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V886-03 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V889-05 | deferred | None | N/A | 0 |  |
| V889-04 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |

Codex reported 5 distinct issues and 0 actionable improvements.
