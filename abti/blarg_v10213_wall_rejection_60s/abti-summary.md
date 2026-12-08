# ABTI Summary

- **Run:** `V10.2.13` / `blarg_v10213_wall_rejection_60s`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 38 / 51 registered checks supported by evidence
- **Checklist results:** 31 pass, 7 warning, 0 fail, 8 insufficient evidence, 5 not applicable
- **Model calls:** 6

## Warnings, failures and evidence gaps

- **INSUFFICIENT_EVIDENCE R-13:** Action persistence and cancellation — No terminal action execution evidence was available.
- **WARNING E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure or response parsing failure occurred during gameplay.
- **WARNING S-02:** Input-grounded player identity evidence — No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
- **WARNING T-04:** Tactical recommendation age and processing stages — Capture-to-arbitration p95 is 0.8661026930203661 s; successful requests 177/182; stage samples 716.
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
3. Address **T-04** (WARNING): Capture-to-arbitration p95 is 0.8661026930203661 s; successful requests 177/182; stage samples 716.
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

### blarglike

- **G1 — Objective understanding (observed):** objective=validated Traverse the turn-based dungeon, gather nutrients and batteries, and reach the stairs before battery; initialization=38.691083054989576s; refinements=1 Priority: blarglike:late_objective_initialization (high_potential; observed_weakness).
- **G2 — Game-state understanding (observed):** lifecycle={'title': 6, 'uncertain': 95, 'active': 3, 'success': 53}; player=entity:846d669615:orange_player_token:1; uncertain time=0.3199; spatial updates=296 at mean 0.2007s Priority: no priority finding.
- **G3 — Behaviour selection (observed):** behaviour transitions=87; visual appropriateness={'unclear': 297} Priority: blarglike:visual_quality_not_assessed (unknown; insufficient_evidence).
- **G4 — Action execution (observed):** physical actions=268; failures=0; largest inter-dispatch gap=1.2s Priority: no priority finding.
- **G5 — Objective progress (observed):** valid measurements=0/153; attributed rewards=0 Priority: blarglike:no_valid_objective_measurements (medium_potential; observed_evidence_gap).
- **G6 — Learning and adaptation (observed):** learning updates=1; learned mechanics=0; resulting decision changes=0 Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:late_objective_initialization [G1; high_potential]:** Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency. Evidence: 14dd5c467b58469691106de8213c60f5.
- **blarglike:no_valid_objective_measurements [G5; medium_potential]:** After objective validation, schedule indicator discovery against visible UI anchors and record measurement skips with source observation and required anchors; measure the end-to-end path to attributable reward. Evidence: 6e1f23fe1bac4eaf9e375b357ca3ff2c, c60233dbd16d4e548dbdffa8d4429bcf, a63d88e1316e4c8f83b2ab43280a8f8d, 3caf063581e84886a774b94d3cfd4cf0, 627179759e894dffb82f041a32d9cfbe.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 7b3a2bdb14424f8aac2dea77d8f47d35, b7d342fff067467090c03b92bf6a518e, 3c928590090348019a887854c299c86b, af3887201f84492ea5a37fc4ac1fb989.

Investigation statuses: {"complete": 0, "deferred": 3, "failed": 0, "incomplete": 0, "timed_out": 2, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 2}

Classification freshness: `current`; classification duration: `58.698s`; investigation duration this resume: `61.756s`; cumulative investigation duration: `61.756s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `29.934s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V889-05 | timed_out | timed_out | 30.878 | 1 | TimeoutError: investigation exceeded 30.8s wall-clock budget |
| V886-03 | timed_out | timed_out | 30.878 | 1 | TimeoutError: investigation exceeded 30.8s wall-clock budget |
| V889-02 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V10.2.13-01 | deferred | None | N/A | 0 |  |

Codex reported 5 distinct issues and 0 actionable improvements.
