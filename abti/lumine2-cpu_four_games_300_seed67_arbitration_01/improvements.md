# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (3)

**Counts by severity**

high (2), medium (2)

**Counts by target version**

Unresolved (4)

## Current-version corrections

### V10.2.75-R09 — Long gaps between physical dispatches leave gameplay action starvation unexplained

**Consolidated issue IDs**

V10.2.75-R09

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

R-09 reports ten prolonged gaps, including a 215.8s Blarglike gap from observation gga-1:blarglike:1680 to gga-1:blarglike:5996 and multiple Cavebots gaps. It cites event 0bef43fef0dd44c9a9854d9ca5cb5278 for an Asteroid Capitalist starvation finding and several gap event IDs for each game's G4 findings. G4 reports 40, 12, 29 and 40 gaps over one second, respectively. The supplied summary does not show whether a held action spanned each gap or which decision path suppressed dispatch.

**Source functions**

agents/lumine2_cpu.py:217–225, 261–291; harnesses/hybrid.py:5269–5283, 5417–5424. Trace: Blarglike event 33f2cfce86ad4d349c68acf9ce603e82; execution feedback d8c515ff89db404e993c819d06d7f76e; wait decision 29104ef49c2c4846b65fd014cc52c544; skip decision 15bbf8bb200c4bbdb394682e5751b2da; endpoint skip decision e676678c279a49a39b92931c039e7871. Observation IDs: gga-1:blarglike:1672, :1676, :1680, and :5996.

**Root cause**

The evidence points to lifecycle ownership suppressing the normal action path after the lifecycle manager reports success: the CPU monitor labels the owner cpu-lifecycle at observation 1676 and later observations, while the decision is skip and no physical dispatch follows. In agents/lumine2_cpu.py, the non-active lifecycle/control-required branch creates a proposal from lifecycle.action, which may be empty (lines 217–225). In harnesses/hybrid.py, lifecycle control replaces the selected plan with an empty plan when there is no lifecycle action (lines 5269–5283), leaving no dispatchable action. The initial release_inputs=true wait indicates a release was requested, but the trace contains no physical release confirmation; whether the key remained held throughout is unresolved.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The trace and source support a controller dispatch defect in the current CPU-assisted arbitration scope: successful lifecycle ownership can replace the selected action plan with an empty plan, producing repeated skips. The absent physical keyup leaves the held-input duration uncertain. V10 is the authoritative roadmap milestone for the current harness work; this investigation proposes a classification only and does not update the register.", "roadmap_milestone": "V10", "severity": "high", "target_version": "V10.2.75-lumine2-cpu-arbitration"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

When lifecycle recognition reaches a terminal/success state, release any held input with a confirmed physical keyup, then relinquish lifecycle control so normal gameplay arbitration can resume. Only retain exclusive lifecycle ownership when a lifecycle action is actually required; do not translate a successful, actionless lifecycle assessment into repeated skip decisions.

**Regression test**

Add a deterministic controller regression fixture with an active ArrowUp input followed by lifecycle success with no lifecycle action. Assert that the trace contains a physical keyup/release, lifecycle ownership ends, and the next eligible decision can select and dispatch an available gameplay action. Also test that genuine lifecycle actions retain exclusive priority.

**Measurable acceptance criteria**

In the deterministic fixture, every release request for a held key yields a recorded physical keyup before the controller resumes; an actionless success state yields no repeated skip decisions while an executable gameplay action is available. For a future benchmark, report longest inter-dispatch gap and count of >1s gaps per episode; verify no repeated empty lifecycle-owned skips after success. Gameplay score impact remains unvalidated until benchmarked.

**Remaining uncertainties**

The trace confirms the key was reported held immediately after the ArrowUp execution and records no later physical dispatch in the gap, but does not establish that the key remained held throughout: a release was requested by the subsequent wait, with no physical keyup confirmation in the inspected events. The evidence also does not establish which executable gameplay candidate was available during the repeated skips. No exact pre/post screenshot pair supports a semantic decision assessment.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-05 — Lifecycle state remains uncertain without gate diagnostics

**Consolidated issue IDs**

V81-05

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

Functional diagnostics report uncertain lifecycle time in Asteroid Capitalist (37.8s), Blarglike (0.8s) and Cavebots (2.6s); Off Line alternates title and active. All four report missing runtime gate diagnostics. Trace event 778fa60fa8264090aa0e14bcffad4d6f is cited for the Asteroid Capitalist uncertainty finding. The evidence does not identify which lifecycle gate rejected or lacked valid evidence.

**Source functions**

`harnesses/lifecycle.py`: `VisualLifecycleManager.observe` (current OCR freshness/order and visual-match validation, around lines 1410–1615), `_consume_ocr` (asynchronous OCR result handling), and `_confirm_pending_dispatch` (post-dispatch confirmation). The trace transition producer is not identified by the supplied references; the emitted payload itself lacks gate-level reasons.

**Root cause**

The supplied trace does not identify a specific rejected gate: the transition event records only state and observation ID, and the listed trace payload contains no gate diagnostics. At the initial transition, there is no post-input evidence to reject because no input had yet been dispatched. The screenshot is fresh visually but its capture timestamp is marked uncertain. The most supported explanation is that the lifecycle manager lacked recognized, validated current-frame evidence at that decision and remained uncertain; whether OCR had not completed or visual evidence failed another validation condition cannot be resolved from the cited evidence.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The cited Asteroid Capitalist event rules out rejection of fresh post-input evidence for this transition because no prior input is present. It does not expose which current-evidence validation condition left the lifecycle state uncertain, nor does it resolve the other games. A defect classification and roadmap milestone are unsupported without gate diagnostics.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Emit a bounded lifecycle-gate diagnostic alongside each transition. Include the observation ID and per-evidence outcome/reason for OCR availability, source-frame identity, timestamp/order validity, freshness, scene/episode match, visual-match eligibility, and whether a prior physical input exists for any post-input gate. This would distinguish absent evidence from rejected evidence without changing lifecycle policy.

**Regression test**

Add a synthetic trace-backed regression for a title screenshot with uncertain capture timestamp and no prior dispatch: assert that the state remains uncertain and the diagnostic records no post-input evidence as available, rather than a post-input gate rejection. Add paired cases where fresh ordered post-input evidence is accepted and where stale, mismatched, or out-of-order evidence is rejected with the specific reason recorded. Assert each diagnostic is bounded and correlated to its observation ID.

**Measurable acceptance criteria**

For every lifecycle transition in the regression cases, emit exactly one diagnostic correlated to the same observation. The no-dispatch case must identify post-input evidence as absent; each invalid-evidence case must identify its failing condition; valid fresh post-input evidence must be accepted. For this benchmark issue, acceptance remains unverified until retained traces expose those gate outcomes for the cited games.

**Remaining uncertainties**

This conclusion is specific to the cited Asteroid Capitalist initial transition. The supplied evidence does not establish the lifecycle gate or evidence state for Blarglike, Cavebots, or Off Line. It also cannot distinguish delayed OCR from another eligibility failure at observation `gga-1:asteroid_capitalist:4`.

### V10.2.75-R05 — Decision timeouts occurred during all four episodes

**Consolidated issue IDs**

V10.2.75-R05

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

R-05 reports 232 decision timeouts and cites representative Asteroid Capitalist events 966add0dee9c453a84f3faf48a9b20a3 and bfad7ae1a58a475a910b42f66b8a82c7. Per-game timeout counts are 78, 19, 92 and 43. R-06 reports no inference request failures or parse failures, so the supplied evidence does not establish the timeout cause.

**Source functions**

Source function or line references were not supplied. Representative trace event IDs: 966add0dee9c453a84f3faf48a9b20a3, bfad7ae1a58a475a910b42f66b8a82c7.

**Root cause**

Unresolved: timeout attribution to decision scheduling, inference, or another stage is absent.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

failed

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

### V889-04 — Effective-action totals exceed selected action decisions

**Consolidated issue IDs**

V889-04

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike

**Trace evidence**

R-12 reports 1,157 effective actions versus 933 selected action decisions for Asteroid Capitalist, and 357 versus 265 for Blarglike. R-12 supplies no event IDs for these discrepancies. Across the run, 2,662 effective actions and 2,650 selected action decisions are reported, but the evidence does not establish whether these counts use compatible units or expose an accounting defect.

**Source functions**

`tools/abti/runtime_evidence.py:episode_runtime` counts `selected_action_decisions`; `gca/gga_official_benchmark.py:_read_official_run` computes `effective_actions` from completed execution IDs plus accepted atomic steps; `tools/abti/checks.py:run_checks` emits R-12 by comparing those values. Referenced Asteroid Capitalist trace records: `trace.jsonl` lines 307–309 and 438–440. Observation IDs: `gga-1:asteroid_capitalist:240`, `gga-1:asteroid_capitalist:352`. Referenced screenshot path: `episodes/lumine2-cpu_four_games_300_seed67_arbitration_01_r01_02_blarglike_blarglike/screenshots/frame-000000188.jpg` (not needed to assess this accounting issue).

**Root cause**

The R-12 comparison treats two non-equivalent counters as if they shared a unit. Effective actions can include separately counted accepted atomic steps and completed programs, while selected action decisions count non-skip decision records. The exact trace-level decomposition of the reported excesses (Asteroid Capitalist: 1,157 vs 933; Blarglike: 357 vs 265) is not established by the referenced records, so a separate accumulation defect cannot be ruled out.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7", "F8"], "justification": "The evidence confirms incompatible metric units and a likely false-positive comparison, but the specific trace records supplied do not decompose the two per-game totals sufficiently to exclude an additional accounting defect. A roadmap association and corrective patch classification are therefore unsupported.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Revise R-12 to compare counters only when their units are demonstrably aligned. Report selected decisions, completed programs, accepted atomic steps, and physical dispatches separately; remove the effective-actions-greater-than-selected-decisions condition unless a trace-backed mapping shows each effective unit must correspond one-to-one with a selected decision. For the two reported gaps, add a bounded per-game decomposition by execution ID and decision correlation before diagnosing any remaining mismatch.

**Regression test**

Add a regression fixture with one selected sequence decision, one completed execution ID, and multiple physical input dispatches. Assert one selected action decision, one completed program, multiple physical inputs, and no R-12 accounting fault. Add a second fixture with atomic accepted steps and verify those are reported separately from selected decisions. Not run; investigation was read-only.

**Measurable acceptance criteria**

On the regression fixtures, R-12 must not flag a unit mismatch, and the report must expose selected decisions, completed programs, accepted atomic steps, and physical inputs as separate counts. On a future read-only recomputation of this artifact, every effective-action unit contributing to 1,157 and 357 must be attributable to a completion or accepted atomic step; any unexplained remainder must be reported explicitly. No gameplay or benchmark rerun is part of this acceptance check.

**Remaining uncertainties**

The supplied trace references do not establish the full per-game counts of completed programs and accepted atomic steps, nor map all effective units back to selected decisions. Blarglike has no cited trace events for this discrepancy. No semantic action-quality or causal outcome assessment is supported by this accounting evidence.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 425 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 87 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 383 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 652 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=425.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=87.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=383.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=652.
