# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

CAPABILITY_GAP (1), DEFECT (1), INVESTIGATION (1)

**Counts by severity**

high (2), medium (1)

**Counts by target version**

Unresolved (3)

## Current-version corrections

### V887-01 — Objective indicator measurement and reward learning remain inactive

**Consolidated issue IDs**

V887-01

**Related findings / functional areas / groups**

blarglike:no_valid_objective_measurements

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Functional groups**

G1, G2, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The objective pipeline registered five indicator definitions but recorded zero measurements, objective rewards, attributed rewards, or learning updates. Ten measurement skips were attributed to lifecycle state; 96 additional skips reported a missing alternative visual anchor. The run’s score was 1 (normalized 0.0), but this single episode does not establish that measurement failure caused the score. Trace evidence includes the objective-pipeline events listed under functional diagnostic G5 and event IDs 222e3ecbd375463ab3a69157ac8fc7e8, b54b688d18f445389e9644dffd331284, 91098c6267bf4877b59c2221826275f8, and dc90cfda067447e88551376a8bcccd96.

**Source functions**

`harnesses/rewards.py::ObjectiveRewardEngine._applicability_reason` (alternative-anchor gate) and `ObjectiveRewardEngine._anchor_matches`; `harnesses/hybrid.py` objective observation path that builds `anchors` from fresh OCR text and visual matches before calling `observe`. Trace event IDs: `222e3ecbd375463ab3a69157ac8fc7e8` (initial eligibility), `b54b688d18f445389e9644dffd331284` (empty discovery at observation 8), `91098c6267bf4877b59c2221826275f8` (eligibility at observation 164), and `dc90cfda067447e88551376a8bcccd96` (four rejected proposals at observation 164). Skip records are trace lines 5266–5270 and 5296–5300. Available screenshots: `episodes/20261209_0622_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg` and `episodes/20261209_0622_r01_01_blarglike_blarglike/screenshots/frame-000000164.jpg`.

**Root cause**

The active-state anchor gate is inconsistent with the measurement contract: `_applicability_reason` documents that confirmed active state is sufficient and required anchors do not gate active measurements, but it still rejects every state when `any_anchors` are absent. The four numeric HUD indicators had `required_anchors: []`, region-based `numeric_ocr` extraction, and `any_anchors` set to their HUD labels. At observation 1108, the hybrid caller supplied no visible anchors, so extraction was blocked before it could inspect the defined regions. The five skips at observation 1100 have a separate lifecycle cause: state was uncertain, so active-only indicators were rejected. The terminal indicator was correctly rejected at observation 1108 because its applicability is termination-only.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F2", "F8", "F9"], "justification": "A confirmed inconsistency in the objective measurement applicability gate blocks extraction of supported active indicators. V8.2 is the authoritative objective-aligned reward milestone; V10.2.42 is the current patch target for a corrective defect. This is a proposed classification only and does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V10.2.42"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

For confirmed active lifecycle state, allow a supported indicator with a screenshot and applicable objective/scene to proceed to its configured region extractor without requiring `any_anchors`. Keep anchor evidence as a gate when lifecycle is uncertain and preserve lifecycle-state restrictions, including terminal-only indicators. This addresses the confirmed extraction block; it does not establish why no OCR or visual-match anchors were supplied at observation 1108.

**Regression test**

Add a focused regression for an active `numeric_ocr` indicator with a configured region, `any_anchors` set, and empty `visible_anchors`: applicability should pass and extraction should be scheduled. Retain tests that uncertain active-only state requires qualifying anchors and that terminal-only indicators are rejected during active play. Use a deterministic screenshot fixture or replay input; no live gameplay is needed.

**Measurable acceptance criteria**

In a deterministic replay using the registered Blarglike HUD indicators, all four active numeric indicators reach extraction when their screenshot and region are available, even if anchor detection returns empty; no active numeric indicator is skipped with `alternative_visual_anchor_missing` solely because its anchor string is absent. Uncertain-state indicators remain gated, and the terminal indicator remains inapplicable during active play. Record valid measurement count and skip reasons; do not claim score improvement without a benchmark.

**Remaining uncertainties**

Previously established: The retained screenshots do not include observations 1100 or 1108, so their exact visual contents cannot be confirmed. The trace establishes empty anchor input at 1108, but does not distinguish whether OCR text was absent, stale, or rejected, or whether visual matching returned no match. No exact pre/post action screenshot pair supports a semantic decision assessment, so none is made. The single episode does not establish that measurement failure caused the score.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

### V10-PLAYER-IDENTITY — Player identity and position grounding remain inconsistent

**Consolidated issue IDs**

V10-PLAYER-IDENTITY

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F3, F6

**Functional groups**

G2, G3

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The spatial diagnostic reports no player position, no relative resource coordinates, and 295 spatial snapshots; its player identity status is unresolved. The separate S-02 check reports 24 motion-confirmed identity observations and 24 confirmed identity observations, but says accuracy requires annotated fixtures. No candidate behavior was generated in 296 CPU decisions. These records conflict on whether identity is grounded well enough for downstream use. The run scored normalized 0.0, which alone does not establish causality.

**Source functions**

Trace: `episodes/20261209_0622_r01_01_blarglike_blarglike/trace.jsonl`, events and observations listed above. Available screenshot references: `episodes/20261209_0622_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg`, `frame-000000012.jpg`, `frame-000000032.jpg`, and `frame-000000040.jpg`; inspected frame 40, which shows small sprites against a mostly black scene and cannot establish player identity. No exact pre/post screenshot pair was supplied for observations 336, 340, 580 or 584. Relevant source functions: `SpatialWorldModel.update_frame` and `capability_evidence` in `harnesses/cpu/spatial.py`; `_merge_confirmed_spatial_player` and `_update_visual_entity_candidates` in `harnesses/hybrid.py`; S-02 counting logic in `tools/abti/checks.py`.

**Root cause**

Motion identity confirmation does not ensure a usable fresh position on every snapshot: only 4 of 24 qualifying observations had one. Identity is attached to provisional CPU tracks and position availability is separately gated on a matching entity with confidence at least 0.6 and freshness at most 0.6 seconds. Even when the candidate path consumed a position, all entities lacked an actionable semantic role, so it emitted no candidates. The 24-observation S-02 count establishes identity confidence/provenance, not consistent position grounding or successful candidate generation.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F3", "F6"], "justification": "The investigation resolves the evidence discrepancy: identity confidence is intermittent as usable position, and position-bearing observations still yield no candidates because actionable roles are absent. Evidence supports a V10 spatial grounding and downstream-use capability gap, but does not isolate a single defective implementation or validate visual identity accuracy.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Keep identity confidence and usable-position evidence distinct. Make the S-02 result explicitly report confirmed identity events, fresh-position events, and position-bearing events consumed by candidate generation, joined by observation ID. Preserve the existing confidence/freshness gates. To improve the capability gap, investigate reusable ways to retain or reacquire player identity and position across provisional-track changes, and improve general semantic-role grounding so actionable entities can be identified; do not admit stale or low-confidence positions.

**Regression test**

Regression test proposal: extend `tests/test_spatial_world_model.py` and `tests/test_hybrid.py` with trace-backed cases for a confidence-confirmed identity whose track has no fresh entity, a fresh confirmed position consumed by `_update_visual_entity_candidates`, and a position-bearing observation with no actionable semantic roles. Assert that S-02 does not imply position availability, that position consumption is correlated to the same observation and reports source/freshness, and that zero candidates are attributed to the missing actionable roles. Existing related tests include `test_confirmed_spatial_player_identity_reaches_semantic_candidate_generation` and `test_player_identity_health_requires_fresh_usable_position_for_any_validated_basis`.

**Measurable acceptance criteria**

On a retained artifact and synthetic fixtures, the assessment must separately count identity-confirmed, position-available, and candidate-consumed observations; every position-available record must have a finite 2D position, confidence at least 0.6, freshness at most 0.6 seconds, and an explicit source observation. Candidate telemetry must agree with the same-observation position evidence, and zero-candidate cases must expose their actionable-role reason. Visual accuracy remains unvalidated until independently annotated screenshots are assessed.

**Remaining uncertainties**

The provided exact screenshots do not correspond to the position-bearing observations, and the ABTI evidence has no annotated fixtures. The trace cannot establish whether the briefly identified provisional track is visually the player, why semantic roles remain unknown, or whether changing this capability would improve gameplay score. The normalized score is not treated as causal evidence.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10-VISUAL-ASSESSMENT — Sampled behavior windows lack returned visual judgments

**Consolidated issue IDs**

V10-VISUAL-ASSESSMENT

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F3, F6, F8

**Functional groups**

G2, G3, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The run sampled 13 behavior windows, all with pre-action and post-action screenshots, but returned zero visual judgments. Across 296 CPU decisions, dynamic candidate evaluation consistently reported zero candidates; reusable-behavior candidate observations and CPU-selected behavior observations were also zero. This evidence does not establish a reusable behavior rejected at arbitration or an implemented behavior that failed execution.

**Source functions**

Artifact source references are empty, so no source function or line can be confirmed. Relevant trace: `episodes/20261209_0622_r01_01_blarglike_blarglike/trace.jsonl`, lines 4965–4969 (events `f80e6bbf1af04f41906adb134c77dc2c`, `8b6cddfb8cda484fb2d062ff96c093e1`, `ff86086493a247428c6e1264207986e4`, `096e7811504a40b4a8fcc93a17e5fc9a`). Screenshots inspected: `episodes/20261209_0622_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg`, `frame-000000012.jpg`, and `frame-000000032.jpg`. No source functions are attributable from this artifact index.

**Root cause**

Unresolved. The evidence establishes that paired screenshot references existed for sampled windows but visual judgments were not returned. It does not establish whether an assessor was never invoked, its results were dropped, or the analysis output omitted them. Candidate availability is a separate limitation: the cited dynamic evaluation found no actionable semantic roles, so that window cannot demonstrate selection, arbitration, dispatch, or progress.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F2", "F3", "F6", "F8"], "justification": "The artifact demonstrates missing visual judgments but does not identify the responsible source function or distinguish assessor non-invocation from result loss or omission. Candidate absence is separately evidenced for the cited window. Keep this as an investigation proposal; it does not update the persistent register.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Instrument the sampled-window assessment path so each window records whether a valid pre/post pair was available, whether assessment was invoked, and either a returned judgment with its observation IDs or an explicit unavailable/error reason. Emit bounded trace events for candidate generation, CPU selection, arbitration, dispatch, and post-action observation, each linked by candidate ID and execution ID. Keep candidate absence distinct from assessor absence; do not infer success or failure from score or from temporal proximity alone.

**Regression test**

Add a deterministic replay test with (1) a paired window and a candidate that is selected, arbitrated, dispatched, and followed by an observable state change; (2) a paired window with no candidates; and (3) a missing or invalid screenshot pair. Assert that only the first produces a visual judgment, that all three report the correct assessment and candidate-stage status, and that candidate/execution/observation IDs link each stage without conflating decision quality and causal outcome.

**Measurable acceptance criteria**

On a retained replay containing 13 eligible paired windows, return exactly 13 judgments or explicit per-window assessment failure reasons, with zero silent omissions. For every window, expose candidate availability, CPU selection, arbitration result, dispatch status, and paired post-action observation as trace-linked fields; test all three fixture paths above with no mismatched or fabricated IDs. This is a proposed criterion, not a result validated in this investigation.

**Remaining uncertainties**

The 13 sampled windows are summarized in the supplied evidence, but the artifact provides no assessor source references and the supplied screenshots are not exact pre/post pairs for the sampled observation 1040. No semantic decision assessment is warranted from the available visual evidence. Whether assessment was skipped, failed, or omitted downstream remains unknown.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 34 | 13 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=12; assessment_returned_unclear=1; not_sampled_within_assessment_budget=21.
