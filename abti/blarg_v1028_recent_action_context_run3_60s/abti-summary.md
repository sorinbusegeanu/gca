# ABTI Summary

- **Run:** `V10.2.8` / `blarg_v1028_recent_action_context_run3_60s`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 32 / 51 registered checks supported by evidence
- **Checklist results:** 26 pass, 6 warning, 0 fail, 14 insufficient evidence, 5 not applicable
- **Model calls:** 5

## Warnings, failures and evidence gaps

- **INSUFFICIENT_EVIDENCE R-13:** Action persistence and cancellation — No terminal action execution evidence was available.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure or response parsing failure occurred during gameplay.
- **WARNING T-04:** Tactical recommendation age and processing stages — Capture-to-arbitration p95 is 0.8705900340573862 s; successful requests 173/179; stage samples 701.
- **WARNING T-05:** Tactical decision influence and outcome evidence — Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **WARNING V82-01:** Indicator discovery and objective association — Valid objective-linked indicator discoveries: 0/0.
- **INSUFFICIENT_EVIDENCE B-04:** Reference benchmark compatibility — No historical reference was selected.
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
2. Address **T-04** (WARNING): Capture-to-arbitration p95 is 0.8705900340573862 s; successful requests 173/179; stage samples 701.
3. Address **T-05** (WARNING): Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
4. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
5. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.
6. Address **V82-01** (WARNING): Valid objective-linked indicator discoveries: 0/0.

## Evidence gaps for future validation

- **B-04:** No historical reference was selected.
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

- **G1 — Objective understanding (observed):** objective=validated Gather nutrients and descend the dungeon stairs before battery power runs out; score is floor multip; initialization=38.929030791972764s; refinements=1 Priority: blarglike:late_objective_initialization (high_potential; observed_weakness).
- **G2 — Game-state understanding (observed):** lifecycle={'title': 6, 'uncertain': 74, 'active': 4, 'success': 24}; player=entity:e762b28d2e:pink_bat:2; uncertain time=0.2492; spatial updates=296 at mean 0.2007s Priority: no priority finding.
- **G3 — Behaviour selection (observed):** behaviour transitions=120; visual appropriateness={'unclear': 120} Priority: blarglike:visual_quality_not_assessed (unknown; insufficient_evidence).
- **G4 — Action execution (observed):** physical actions=271; failures=0; largest inter-dispatch gap=1.2s Priority: no priority finding.
- **G5 — Objective progress (observed):** valid measurements=0/0; attributed rewards=0 Priority: blarglike:no_valid_objective_measurements (medium_potential; observed_evidence_gap).
- **G6 — Learning and adaptation (observed):** learning updates=3; learned mechanics=0; resulting decision changes=0 Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:late_objective_initialization [G1; high_potential]:** Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency. Evidence: 7641afa7cbd64929b6d03a22b05035e5.
- **blarglike:no_valid_objective_measurements [G5; medium_potential]:** After objective validation, schedule indicator discovery against visible UI anchors and record measurement skips with source observation and required anchors; measure the end-to-end path to attributable reward. Evidence: 24edfbdc0167453293f6fefadf1d51f5, 8c4037b1634545578de88d6d8ecc29b2, 2b1bf779aed944d3930552da24b6ea7e, cd3e975109af465b8d10a083def6a83d, acad7b4917d547cea039fd9b311372a5.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 491cab5b0192471b9d2e348ec86aac1e, fde9c2a39c514549a34130d2cb7d21c6, 7e2037201f3444a0ad61d8b7d6c519da, 1f7dc05412a34846bdd004cf8ae9e2a9.

Investigation statuses: {"complete": 0, "deferred": 2, "failed": 0, "incomplete": 0, "timed_out": 2, "unnecessary": 1}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 2}

Classification freshness: `unknown`; classification duration: `N/As`; investigation duration this resume: `N/As`; cumulative investigation duration: `41.382s`; new calls: `N/A`; recorded calls: `2`; reused results: `N/A`; remaining budget: `N/As`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V887-01 | timed_out | timed_out | 20.698 | 1 | TimeoutError: investigation exceeded 20.6s wall-clock budget |
| V887-03 | timed_out | timed_out | 20.684 | 1 | TimeoutError: investigation exceeded 20.6s wall-clock budget |
| V887-04 | deferred | None | N/A | 0 |  |
| V889-02 | deferred | None | N/A | 0 |  |

Codex reported 5 distinct issues and 0 actionable improvements.
