# ABTI Summary

- **Run:** `V10.2.10` / `blarg_v10210_separated_tactical_context_run2_60s`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 33 / 51 registered checks supported by evidence
- **Checklist results:** 26 pass, 7 warning, 0 fail, 13 insufficient evidence, 5 not applicable
- **Model calls:** 4

## Warnings, failures and evidence gaps

- **INSUFFICIENT_EVIDENCE R-13:** Action persistence and cancellation — No terminal action execution evidence was available.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure or response parsing failure occurred during gameplay.
- **WARNING S-02:** Input-grounded player identity evidence — No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
- **WARNING T-04:** Tactical recommendation age and processing stages — Capture-to-arbitration p95 is 0.8681847660336643 s; successful requests 185/189; stage samples 747.
- **WARNING T-05:** Tactical decision influence and outcome evidence — Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **WARNING V82-01:** Indicator discovery and objective association — Valid objective-linked indicator discoveries: 0/0.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE F2-01:** Screenshot availability and integrity — Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE V82-02:** Indicator measurement integrity — Measurement records include confidence, original observation and source region.
- **INSUFFICIENT_EVIDENCE V82-03:** Indicator temporal consistency — Reward change IDs and source observation order are consistent.
- **INSUFFICIENT_EVIDENCE V82-04:** Objective reward semantics — Reward labels are recognized and components remain normalized to [-1, 1].
- **INSUFFICIENT_EVIDENCE V82-05:** Reward attribution — Attributed reward events reference a physical-dispatch trace record.
- **INSUFFICIENT_EVIDENCE V82-06:** Objective reward learning influence — CPU updates require attributed execution, candidate identity and applied learning evidence.
- **INSUFFICIENT_EVIDENCE V82-07:** Objective reward duplicate prevention — Each reward event is applied no more than once.
- **INSUFFICIENT_EVIDENCE V82-08:** Evaluator isolation — Reward pipeline payloads are checked for evaluator-only fields.
- **INSUFFICIENT_EVIDENCE V82-09:** Objective extraction runtime budget — Asynchronous processing latency p95 compared with 0.020s.
- **INSUFFICIENT_EVIDENCE V82-10:** Offline reward/progress alignment — Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Prioritized next activities

1. Address **S-02** (WARNING): No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
2. Address **R-06** (WARNING): Inference failure or response parsing failure occurred during gameplay.
3. Address **T-04** (WARNING): Capture-to-arbitration p95 is 0.8681847660336643 s; successful requests 185/189; stage samples 747.
4. Address **T-05** (WARNING): Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
5. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
6. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.
7. Address **V82-01** (WARNING): Valid objective-linked indicator discoveries: 0/0.

## Evidence gaps for future validation

- **R-13:** No terminal action execution evidence was available.
- **F6-04:** Checked rejection and expiry records for specific reasons.
- **F2-01:** Decoded screenshot references still retained at episode completion; explicit evictions are expected.
- **E-03:** Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **V82-02:** Measurement records include confidence, original observation and source region.
- **V82-03:** Reward change IDs and source observation order are consistent.
- **V82-04:** Reward labels are recognized and components remain normalized to [-1, 1].
- **V82-05:** Attributed reward events reference a physical-dispatch trace record.
- **V82-06:** CPU updates require attributed execution, candidate identity and applied learning evidence.
- **V82-07:** Each reward event is applied no more than once.
- **V82-08:** Reward pipeline payloads are checked for evaluator-only fields.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Functional diagnostics (G1-G6)

Compact trace-backed view. `Observed` is not a causal score claim; expected impact tiers are qualitative and require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike

- **G1 — Objective understanding (observed):** objective=validated Traverse the turn-based dungeon, collect nutrients and batteries, and reach the stairs down before b; initialization=29.19876022497192s; refinements=1 Priority: blarglike:late_objective_initialization (high_potential; observed_weakness).
- **G2 — Game-state understanding (observed):** lifecycle={'title': 6, 'uncertain': 85, 'active': 4, 'success': 24}; player=unidentified; spatial updates=297 at mean 0.2s Priority: blarglike:player_identity_unresolved (high_potential; evidence_backed_capability_gap).
- **G3 — Behaviour selection (observed):** behaviour transitions=120; visual appropriateness={'unclear': 119, 'appropriate': 1} Priority: no priority finding.
- **G4 — Action execution (observed):** physical actions=272; failures=0; largest inter-dispatch gap=1.2s Priority: no priority finding.
- **G5 — Objective progress (observed):** valid measurements=0/0; attributed rewards=0 Priority: blarglike:no_valid_objective_measurements (medium_potential; observed_evidence_gap).
- **G6 — Learning and adaptation (observed):** learning updates=3; learned mechanics=0; adaptation records=60 Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: fd864ce899834aae921beecd901f958f, 39783bd734504d7aa210f12e8ab0e9ea, 844dba1746774afaa589187d51170cf7, 2ef1109c4deb4f579cd5b1e2d737a4d1.
- **blarglike:late_objective_initialization [G1; high_potential]:** Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency. Evidence: 15c23f49e2754d93896b05a657d0768c.
- **blarglike:no_valid_objective_measurements [G5; medium_potential]:** After objective validation, schedule indicator discovery against visible UI anchors and record measurement skips with source observation and required anchors; measure the end-to-end path to attributable reward. Evidence: 79b1cc63190a4d239188203d04495975, 1600566ada5946c0a6444350649245e4, e42f12793a2a473b90c0d3273c169a01, ff618c7b73ea430cab5ae9490b4720e3.

Investigation statuses: {"complete": 0, "deferred": 5, "failed": 0, "incomplete": 0, "timed_out": 2, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 2}

Classification freshness: `current`; classification duration: `71.004s`; investigation duration this resume: `37.207s`; cumulative investigation duration: `37.207s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `29.951s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V889-02 | timed_out | timed_out | 18.604 | 1 | TimeoutError: investigation exceeded 18.6s wall-clock budget |
| V889-03 | timed_out | timed_out | 18.603 | 1 | TimeoutError: investigation exceeded 18.6s wall-clock budget |
| V887-03 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V889-05 | deferred | None | N/A | 0 |  |
| V889-01 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |

Codex reported 7 distinct issues and 0 actionable improvements.
