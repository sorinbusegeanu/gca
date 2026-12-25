# GCA Starter V3.3.110: Plan and action direction consistency

## Confirmed baseline deficiency

The V3.3.107 final completed response, sourced from observation `gga-1:blarglike:1016` at 50.8 seconds, states that the next route is down-right. In the same validated response it recommends existing script `move-down-then-left` and proposes `nav-down-left-300ms` (idle, then left). The plan and both executable choices conflict. This is confirmed in `data/experiments/v33107-20261224_202036-gcastarter/gcastarter_debug/` prompt/answer 8 and the corresponding validation event. The mismatch may be a model response defect; no CPU fault is inferred.

## Correction

V3.3.110's response validator extracts an explicit movement direction from the currently active numbered gameplay-plan step and compares it with the direction sequence in existing recommendations and proposed scripts. Conflicting scripts are removed before they are offered to CPU selection. Plans without an explicit direction and scripts without arrow-key movement keep existing behavior. WASD is not assumed to mean movement because games may assign those keys differently.

## Validation

- Regression: reproduce down-right plan versus down-left recommendation and idle-left proposal; verify both are filtered.
- Regression: verify aligned explicit directions and plans without explicit directions remain accepted.
- Regression: verify a later active plan step is compared and WASD action keys are not assumed to encode direction.
- Focused gameplay-script suite: passed (228); prompt and active-version tests passed; independent review found no remaining high-impact issue after arrow-only/active-step corrections.
- Exact supplied 60-second benchmark: raw 1 / normalized 0.0, tying V3.3.107.
- Live trace: answer 8 had an explicit down-left plan and one conflicting existing recommendation; validation rejected `cpu-keys-60ad2e8680f4` before CPU selection. Other recommendations remained.
- Deterministic comparison: inconclusive, one run per version; variance and p-value unavailable.
- Provisionally retained as current working because the confirmed conflict was exercised and filtered. No gameplay improvement is claimed; best-performing reference remains V3.3.107.

## Risks

The bounded parser recognizes explicit English movement phrases. It does not infer direction from coordinates, target names or implicit language; those scripts pass without direction filtering. Filtering can temporarily leave the CPU without a strategic recommendation when every returned movement script conflicts with the stated plan.
