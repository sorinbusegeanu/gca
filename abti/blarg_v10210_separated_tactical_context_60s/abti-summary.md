# ABTI Summary

- **Run:** `V10.2.10` / `blarg_v10210_separated_tactical_context_60s`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 33 / 51 registered checks supported by evidence
- **Checklist results:** 27 pass, 5 warning, 1 fail, 13 insufficient evidence, 5 not applicable
- **Model calls:** 4

## Warnings, failures and evidence gaps

- **INSUFFICIENT_EVIDENCE R-13:** Action persistence and cancellation — No terminal action execution evidence was available.
- **FAIL T-04:** Tactical recommendation age and processing stages — Capture-to-arbitration p95 is 1.106256518047303 s; successful requests 148/160; stage samples 613.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure or response parsing failure occurred during gameplay.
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

1. Address **R-06** (WARNING): Inference failure or response parsing failure occurred during gameplay.
2. Address **T-04** (FAIL): Capture-to-arbitration p95 is 1.106256518047303 s; successful requests 148/160; stage samples 613.
3. Address **T-05** (WARNING): Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
4. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
5. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.
6. Address **V82-01** (WARNING): Valid objective-linked indicator discoveries: 0/0.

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

- **G1 — Objective understanding (observed):** objective=validated Explore the turn-based dungeon, collect nutrients and batteries, then reach the stairs down before b; initialization=29.32928045699373s; refinements=1 Priority: blarglike:late_objective_initialization (high_potential; observed_weakness).
- **G2 — Game-state understanding (observed):** lifecycle={'title': 6, 'uncertain': 68, 'active': 4, 'success': 24}; player=unidentified; spatial updates=297 at mean 0.2s Priority: blarglike:lifecycle_uncertainty (high_potential; observed_weakness), blarglike:player_identity_unresolved (high_potential; evidence_backed_capability_gap).
- **G3 — Behaviour selection (observed):** behaviour transitions=120; visual appropriateness={'unclear': 117, 'appropriate': 3} Priority: no priority finding.
- **G4 — Action execution (observed):** physical actions=270; failures=0; largest inter-dispatch gap=1.2s Priority: no priority finding.
- **G5 — Objective progress (observed):** valid measurements=0/0; attributed rewards=0 Priority: blarglike:no_valid_objective_measurements (medium_potential; observed_evidence_gap).
- **G6 — Learning and adaptation (observed):** learning updates=3; learned mechanics=0; adaptation records=60 Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: b0dbb1cadc1043f3a7e8702f113b1b82, 29f4cf8a9b044d068e3f543abbf17f06, c4d954332c2b4dc088d96b99ab1c4639, 0baef502b4ae40f4a3b3693e6c4db973.
- **blarglike:lifecycle_uncertainty [G2; high_potential]:** Use the recorded freshness/confirmation gate timeline to identify which source-valid post-input evidence is missing; correct the rejecting gate and replay the retained transition frames. Do not bypass lifecycle confirmation. Evidence: 8cc27fed39ee4f3c8ed0310b452cba34, ca6ae8fb45bf49509517703f147fb672, 8aded19671cb4746a08c77530f6c7ea1, 05414141efd04df4bbab9a22786c6c49, 66cb86f2afd74f6c9000acbfff73e742.
- **blarglike:late_objective_initialization [G1; high_potential]:** Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency. Evidence: 7c0db314a36048b98f8266d5d3ed4a62.
- **blarglike:no_valid_objective_measurements [G5; medium_potential]:** After objective validation, schedule indicator discovery against visible UI anchors and record measurement skips with source observation and required anchors; measure the end-to-end path to attributable reward. Evidence: 38a70586692b4ad78f7f84d1fd77a08a, fade4011b5e24a80b8e1a7440d9e51d5, fd0f83a6a6b1401f877de0ceab28ea36, 99fddd63948349a8a5a56c357a4a037f.

Investigation statuses: {"complete": 0, "deferred": 2, "failed": 0, "incomplete": 0, "timed_out": 2, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 2}

Classification freshness: `current`; classification duration: `79.395s`; investigation duration this resume: `20.378s`; cumulative investigation duration: `20.378s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `29.955s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V887-01 | timed_out | timed_out | 10.189 | 1 | TimeoutError: investigation exceeded 10.1s wall-clock budget |
| V887-03 | timed_out | timed_out | 10.189 | 1 | TimeoutError: investigation exceeded 10.1s wall-clock budget |
| V887-04 | deferred | None | N/A | 0 |  |
| V10-T04 | deferred | None | N/A | 0 |  |

Codex reported 4 distinct issues and 0 actionable improvements.
