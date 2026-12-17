# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (2)

**Counts by severity**

high (1), medium (1)

**Counts by target version**

Unresolved (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### blarglike:long_inter_dispatch_gap — Long gaps between physical input dispatches

**Consolidated issue IDs**

blarglike:long_inter_dispatch_gap

**Related findings / functional areas / groups**

blarglike:long_inter_dispatch_gap

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike

**Trace evidence**

ABTI finding `blarglike:long_inter_dispatch_gap` reports four gaps and cites events `5cad3d14e0a243b4be962c63d870d15d`, `fde16fbfb63a4cd5b4ca702dc5978ad8`, `a0b692eb0ada44c4bfe86c7610d8eee4`, `9687783f270d40b39bf3dc052f75bf5d`, `48330e29c0b940459d57a1c952fb3214`, `a8a783cc7b6749169cfb12fc154ef860`, `557dda5f8d4e4576aa93c370e4f27384`, and `5ae8e2d933cd4cfaaebe92e7fdb8cfce`. The supplied diagnostics report a maximum inter-dispatch gap of 6.8 seconds and four decision timeouts (events `7697a30988ed4d569fa405a731298a4e`, `8a0161c4268542aa89585e665bd9f4fd`, `04ad836d0ae84d86ad693325ea71b3b1`, `0624bc85c1de477294ec7b782fbcca0b`). The evidence does not establish whether a held input spans the gaps or whether a decision path suppressed an executable action.

**Source functions**

`agents/lumine2_cpu.py:383-423` (wait handling and decision path); `agents/lumine2_cpu.py:549-606` (action handling and dispatch-related evidence).

**Root cause**

Unresolved: supplied evidence identifies the gaps and timeout events but does not include the correlated held-input state or decision-level cause for each gap.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

timed_out

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

### blarglike:visual_quality_not_assessed — Selected behavior visual outcomes not assessed

**Consolidated issue IDs**

blarglike:visual_quality_not_assessed

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F3, F4, F7

**Functional groups**

G2, G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Blarglike

**Trace evidence**

The ABTI finding reports 33 behavior transitions, but zero reusable-behavior candidates, CPU-selected behaviors, final-arbitrated behaviors, dispatched candidates, or progress/completion records. Its cited event IDs are `a5ccb2275690482cb62dca60e2d1f29f`, `1cbf59886ffc49f592dc3c905b328e65`, `752369bd385e40e099cb120f63d48a91`, and `e05c54a0c0f44956ba5f28de5e403550`. The supplied decision windows and attached visual evidence are empty; the diagnostics say the 33 transitions were not sampled. Behavior availability, selection, arbitration, dispatch and visual outcome therefore cannot be distinguished for those transitions.

**Source functions**

`agents/lumine2_cpu.py:606` (selected candidate provenance); `tools/abti/checks.py:1354-1357` (separate action accounting fields).

**Root cause**

Insufficient retained decision-window evidence to attribute the transitions to reusable behaviors or assess their outcomes.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

timed_out

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 33 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=33.
