# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (2), INVESTIGATION (2)

**Counts by severity**

high (1), low (1), medium (2)

**Counts by target version**

Unresolved (4)

## Current-version corrections

### V10.2-R12 — Action accounting exceeds selected-decision counts

**Consolidated issue IDs**

V10.2-R12

**Related findings / functional areas / groups**

asteroid_capitalist:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

ABTI R-12 reports effective-action totals greater than selected non-skip decisions in all four games, and completed action feedback greater than selected decisions in blarglike. Supplied counts: asteroid_capitalist 2916 vs 1463; blarglike 2870 vs 1427; cavebots 771 vs 757; off_line 2997 vs 1499. The report provides no event IDs for these accounting faults.

**Source functions**

`gca/gga_official_benchmark.py`, function `_read_official_run`, around line 778: `effective_actions = completed_programs + accepted_atomic_actions`. Related metric contract: AGENTS.md §9 defines effective actions/second as successfully completed high-level action commands divided by episode duration. R-12 comparison is implemented in `tools/abti/checks.py` around lines 1346–1370; trace evidence extraction and selected non-skip decision counting are in `tools/abti/runtime_evidence.py` around lines 34–48 and 209–242.

**Root cause**

Confirmed metric aggregation defect: `_read_official_run` adds completed program execution IDs to accepted atomic action steps. These counts are not mutually exclusive, so a command represented in both sources is counted twice. The check’s comparison against selected action decisions is consequently meaningful for this metric, whose documented definition counts successfully completed high-level action commands per episode duration. The supplied evidence does not establish the precise overlap for every individual command, but the arithmetic matches the reported excess in all four games.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The aggregation code and documented metric definition confirm an accounting defect in runtime reporting. The supplied evidence does not support assigning this correction to a specific authoritative roadmap milestone, so that field remains Unresolved. This is an investigation proposal only and does not change the persistent register.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V10.2.85-lumine2-cpu-async-execution"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Change `_read_official_run` to count each successfully completed high-level command once, using stable execution/step identity and deduplicating records that represent the same command. Keep physical input events, selected decisions, and program/sequence completion counts as separate diagnostics; do not add them together as effective actions.

**Regression test**

Add a focused `_read_official_run` regression fixture where one accepted atomic step and one completed program/execution refer to the same command: effective_actions must be 1. Also cover a completed command represented in only one source, a failed or skipped action, and distinct completed commands; assert the result equals the number of unique successfully completed high-level commands. No tests were run, per the read-only request.

**Measurable acceptance criteria**

For fixtures with overlapping step and execution records, effective_actions equals the unique successfully completed high-level command count, with no duplicate contribution. In a future benchmark, R-12 must show no effective-action total above selected non-skip decisions unless trace-linked evidence demonstrates multiple distinct high-level commands selected per decision and the metric contract is explicitly reconciled. Preserve event identities in the accounting output so any discrepancy is auditable.

**Remaining uncertainties**

The compact evidence does not include official runner step records or exact step-to-execution links for all four games, so individual duplicate pairs cannot be identified and the blarglike completed-feedback excess of 18 over selected decisions is not independently resolved here. The defect in the aggregate formula is nevertheless directly confirmed. Screenshot paths were supplied, but exact pre/post visual evidence was not established; no semantic action appropriateness or gameplay causality is assessed.

### V10.2-R09 — Action starvation and prolonged inter-dispatch gaps

**Consolidated issue IDs**

V10.2-R09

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

asteroid_capitalist, off_line, blarglike

**Trace evidence**

ABTI R-09 reports 32 starvation intervals, including 226.2 seconds in asteroid_capitalist (observations gga-1:asteroid_capitalist:1388–5908) and repeated 8.8-second intervals in off_line. R-10 reports lifecycle ownership during off_line gaps. Supplied event references include 91d64d5e8ae24c48a147b30c7ca4e620, 81d1f9f3841d4b2ab1c36d9b7acf9313, and b5a79c41f4474a7a800eb010a3f9a668. Evidence does not reconcile each interval with confirmed held input or a wait/suppression decision.

**Source functions**

Indexed trace rows in data/experiments/V10.2.85-lumine2-cpu-async-execution/20261216_1619/episodes/20261216_1619_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl and episodes/20261216_1619_r01_04_off_line_off_line/trace.jsonl. Key trace IDs: 91d64d5e8ae24c48a147b30c7ca4e620, 81d1f9f3841d4b2ab1c36d9b7acf9313, b5a79c41f4474a7a800eb010a3f9a668, 9064095f1fd44fb288acf1cf740206fc, 69e56108519f43b9bde5420101f0e489. Relevant observation IDs and screenshot paths are listed in confirmed_evidence. No source-file references were supplied in the compact index, so source functions cannot be named from the permitted evidence.

**Root cause**

For the evidenced asteroid_capitalist interval and sampled off_line intervals, lifecycle handling classified the screen as title and chose wait, suppressing further executable dispatch while no input was confirmed held. In asteroid_capitalist the screenshot shows an earnings/completion screen, consistent with a lifecycle state mismatch or stalled transition check. In off_line the unchanged screenshots and repeated title ownership indicate the transition check did not advance. The specific source function and whether this mechanism accounts for all 32 reported intervals remain unconfirmed.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The cited samples establish that lifecycle-owned waits suppressed dispatch with an empty confirmed held state, including a long interval on a completion screen. This supports a current corrective patch proposal for F7. The specific source function and full issue scope remain unverified; this proposal does not update the persistent register.", "roadmap_milestone": "V10", "severity": "high", "target_version": "V10.2.85-lumine2-cpu-async-execution"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Review the lifecycle transition decision and ownership handoff so a completion/earnings screen or unchanged title screen cannot retain exclusive lifecycle ownership indefinitely. Bound repeated transition verification and hand control back to normal decision-making when the transition does not occur; preserve an explicit no-input state when wait is selected. Identify and verify the exact function before implementation.

**Regression test**

Add a regression test using recorded or synthetic observations for (1) an earnings/completion screen misread as title and (2) an unchanged title screen with confirmed empty held state. Assert that lifecycle ownership and wait do not suppress executable decisions beyond the configured transition-verification bound, and that dispatch resumes or the episode is explicitly marked terminal. Include a trace assertion that held-state evidence is distinguished from wait(release_inputs=false).

**Measurable acceptance criteria**

In deterministic lifecycle tests, an unchanged or terminal screen must not produce an unbounded lifecycle-owned wait sequence: ownership is resolved or yielded within the configured verification bound, with zero unaccounted intervals above that bound. On a read-only trace audit of the affected games, every reported long gap must be attributable to either confirmed held input, explicit terminal state, or a traced ownership/dispatch reason; unexplained gaps must be zero. No score-improvement claim without a corresponding benchmark.

**Remaining uncertainties**

Previously established: The compact index does not provide source file/function references, complete trace boundaries for each gap, or adequate blarglike samples. It also does not prove that the lifecycle condition alone explains the full 226.2-second asteroid_capitalist interval or all 32 starvation intervals. No changes or gameplay runs were made.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10.2-R05 — Decision timeouts during gameplay

**Consolidated issue IDs**

V10.2-R05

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

blarglike, asteroid_capitalist

**Trace evidence**

ABTI R-05 reports 20 action errors/timeouts: 19 in blarglike and one in asteroid_capitalist. Supplied event examples include e250f6419066432a9f52b94e951217a8, b985812820bc4457acc47a648a51b6e9, and db88d844ff3e470b94da2b1fc5a9d897. R-06 reports no failed inference requests or parse failures, so the cause of the decision timeouts is not established by the supplied evidence.

**Source functions**

Supplied ABTI R-05/R-06 event references; repository function or line reference not supplied.

**Root cause**

Unresolved timeout stage and decision-path cause; inference transport and parsing failures were not observed.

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

### V10.2-B01 — Benchmark model differs from the declared reference profile

**Consolidated issue IDs**

V10.2-B01

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

low

**Functional areas**



**Functional groups**



**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

ABTI B-01 failed because the observed model is Lumine2-EN while the check expected gpt-6-luna. The run configuration explicitly identifies Lumine2-EN and the official Lumine 2 HTTP API; comparisons against V10.2.76 and V10.2 are marked invalid_current_configuration.

**Source functions**

Supplied ABTI B-01 and benchmark configuration; repository function or line reference not supplied.

**Root cause**

The run uses a different model than the check's reference expectation, making the listed reference comparisons invalid for attributing score changes.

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

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 327 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 120 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 1484 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 77 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=327.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=120.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1484.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=77.
