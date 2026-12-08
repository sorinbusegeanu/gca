# Improvements

**Counts by category**

INVESTIGATION (2), OPTIMIZATION (1)

**Counts by severity**

high (2), medium (1)

**Counts by target version**

Unresolved (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

### V887-04 — Strategic objective and guidance initialization is too slow

**Consolidated issue IDs**

V887-04

**Related functional findings**

blarglike:late_objective_initialization, blarglike:visual_quality_not_assessed

**Category**

OPTIMIZATION

**Severity**

medium

**Functional areas**

F1, F5

**Functional groups**

G1, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike

**Evidence**

Objective request was scheduled promptly, but validated objective initialization took 18.0859 s and actionable guidance took 18.0875 s, exceeding the reported 15 s objective target. Inference took 17.9586 s. This supports an initialization-latency opportunity, but does not establish scheduler starvation or a code defect. Evidence: event f64e8795e66346bd806c1a1cedcdeb71; first observation gga-1:blarglike:8.

**Source**

Trace: `data/experiments/V10.2.19/20261208_1209/episodes/20261208_1209_r01_01_blarglike_blarglike/trace.jsonl` events `4f2cb5f9c9034e4cabafea817757783e`, `1260ce956c9a452f9c3c83f4af064070`, and `f64e8795e66346bd806c1a1cedcdeb71`; V10.2.18 comparison trace: `data/experiments/V10.2.18/20261208_1202/episodes/20261208_1202_r01_01_blarglike_blarglike/trace.jsonl` events `13b63ed581b04ffd9c6c6908152f7beb`, `d60034ad4bdb43ada725218c55a63e26`, and `55a44a21ff0d43789940de3cce64cc0d`. Timing instrumentation and commit accounting are in `harnesses/hybrid.py` lines 9582–9618; objective validation timing is at lines 11261–11269. Relevant roadmap label: V8.8.7, Strategic objective initialization, fair scheduling and guidance management.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

The objective request was routed promptly for observation `gga-1:blarglike:8`: event `4f2cb5f9c9034e4cabafea817757783e` at 0.4 s shows 0.00149 s eligible wait and 0.00027 s preparation. The matching response event `1260ce956c9a452f9c3c83f4af064070` records 17.958646 s inference; validation took 0.000583 s and commit 0.112976 s. Initialization event `f64e8795e66346bd806c1a1cedcdeb71` occurred at 18.3629 s. In V10.2.18’s Blarglike trace, the corresponding request’s inference was 18.53389 s and initialization occurred at 18.8390 s. Thus the measured delay is predominantly inference, not scheduling, validation, or commit.

**Cause assessment**

Strategic inference latency is the supported proximate cause of the late objective and guidance. The trace does not identify a code defect or establish that a faster or differently scheduled request improves score. The V10.2.18 comparison also shows similarly long inference, but without verified matched model/configuration and a controlled score comparison it cannot establish a treatment effect.

**Confidence**

High that inference dominated this initialization delay; low that changing inference speed or scheduling would improve score, because no intervention or causal score evidence was inspected.

**Updated classification proposal**

{"blocks_progression": false, "category": "OPTIMIZATION", "functions": ["F1", "F5"], "justification": "Evidence supports an initialization-latency opportunity under the authoritative V8.8.7 milestone. It does not demonstrate a code defect, roadmap blocker, or score effect; a controlled intervention is still needed.", "roadmap_milestone": "V8.8.7", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The inspected comparison does not establish identical model/configuration, and there is no controlled faster-or-rescheduled request run with score evidence. No component decision assessments are included because the supplied windows concern tactical decisions rather than this strategic initialization question; their screenshots were not inspected.

**Proposed change**

Treat this as an optimization opportunity, not a demonstrated defect. A concrete follow-up is a controlled comparison of the current strategic request path against a faster inference configuration or a scheduling variant, preserving the same game, seed, budget, and agent setup. Record request scheduling, inference, validation, commit, guidance latency, and normalized score separately; do not assume scheduling changes help when this trace attributes nearly all delay to inference.

**Regression test**

Read-only inspection only; no gameplay was run. Acceptance for a future controlled evaluation: validated objective initialization within 15 s and actionable guidance within 20 s of the first informative observation, with stage timings showing where latency changed. Compare normalized Blarglike score across matched runs; score improvement or non-regression is not confirmed by the inspected traces.

**Acceptance criteria**

Investigation partially resolves the question: stage timings isolate inference as the dominant delay and rule out material scheduler, validation, or commit delay in this episode. Whether reducing or rescheduling inference improves score remains unconfirmed, so the investigation is incomplete.

## Required investigations

### V10-IDENTITY-01 — Player identity remains unresolved despite spatial updates

**Consolidated issue IDs**

V10-IDENTITY-01

**Related functional findings**

blarglike:player_identity_unresolved, blarglike:visual_quality_not_assessed

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F3, F4

**Functional groups**

G2, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike

**Evidence**

Functional diagnostics report no player track, position, or identity confidence across 297 spatial updates and flag identity as unresolved. However, S-02 reports 12 confirmed identity observations. This conflicts with the unresolved diagnostic and prevents assigning the cause to failed perception, evidence retention, or downstream spatial-candidate use. References include S-02 events 207dd29ce7384b9880b4e2f3536471cb and a6e4155f5fee4c8f891678dc7081ee97; G2 also cites 31c5fa7b3fa646e88b9be85332e1e0b0, 034e7eeba6bd43adaf3d025cd52031dd, 89d7248809fc4f67b122c2865cf42358, and bd382ad572b44ecf96d4b809955d8fb3.

**Source**

Read-only inspection of data/experiments/V10.2.19/20261208_1209/episodes/20261208_1209_r01_01_blarglike_blarglike/trace.jsonl, including events 207dd29ce7384b9880b4e2f3536471cb, a6e4155f5fee4c8f891678dc7081ee97, 30ace75e394e4d2f894c47ea1c240f1e, 88741aec34c74488b2176f2ff4d77be7, and 44e84a80dc254e079820f27747a4c966; implementation inspection of harnesses/hybrid.py and harnesses/cpu/spatial.py; and S-02 logic in tools/abti/checks.py. No screenshots were needed to answer the identity trace-boundary question.

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V10

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In V10.2.19, the 12 consecutive spatial.world_state events from observation gga-1:blarglike:600 through :644 (30.0–32.2s) carry player track cpu-provisional:gga-1:blarglike:7927 at confidence 0.706 initially and 0.623 thereafter. At observation :604, cpu.dynamic_candidate_evaluation event 88741aec34c74488b2176f2ff4d77be7 reports player_position_available=true and entity_roles=[player, unknown]. At :608, evaluation 44e84a80dc254e079820f27747a4c966 reports player_position_available=false and entity_roles=[unknown], although spatial.world_state event 30ace75e394e4d2f894c47ea1c240f1e still reports the same track at confidence 0.623. The late cited spatial events at observations :1180, :1184, :1188, and :1192 report no player track and zero identity confidence. Thus the short confirmed identity is real and reaches a fresh CPU position once, but is not consistently retained in downstream candidate input; the later no-track records are a separate later loss of identity confidence.

**Cause assessment**

The apparent contradiction comes from comparing different trace windows: S-02 counts threshold-qualified identity observations, while the late G2 records show identity absent later. The downstream evidence identifies an additional handoff/refresh defect: the spatial identity remains stable across the 12 observations, but CPU candidate input loses the player role and position after observation :604. The evidence localizes the loss to spatial-to-CPU candidate input assembly or identity-to-entity matching, but does not identify the exact internal statement responsible.

**Confidence**

High that the 12 spatial observations contain a retained track and that downstream candidate input drops it after :604; medium on the precise internal handoff mechanism.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F3", "F4"], "justification": "Trace evidence confirms spatial identity and shows a downstream CPU candidate-input drop while spatial identity remains above threshold. This is a supported V10 world-model-to-decision handoff defect; the precise internal matching site still needs confirmation during corrective implementation.", "roadmap_milestone": "V10", "severity": "high", "target_version": "V10.2.19"}

**Remaining uncertainties**

Previously established: The spatial trace event does not serialize player coordinates directly; fresh position availability is evidenced by the CPU candidate evaluation at observation :604. The exact internal handoff failure is narrowed to candidate-input assembly or identity matching, not pinpointed to a specific line. Supplied component decision windows concern tactical actions rather than this identity handoff, so no decision assessments are included.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

**Proposed change**

Preserve and join the spatial player track and its fresh viewport position into every eligible CPU candidate evaluation while the spatial snapshot identifies that track with confidence at or above 0.6. Emit trace evidence for the matched track ID, position source observation, and reason when the join fails. Keep episode-level identity summaries distinct from later per-observation identity loss.

**Regression test**

Add a synthetic trace/fixture test with the observed sequence: 12 spatial updates carrying one stable player track at confidence >=0.6, followed by CPU candidate evaluations. Verify each eligible evaluation receives the matching player role and fresh position, and that a later below-threshold or absent spatial identity is reported separately. Also verify the aggregate S-02 confirmed count and late G2 state can coexist without being presented as contradictory. No tests were run during this read-only investigation.

**Acceptance criteria**

For a retained fixture matching the 12-observation window, all 12 qualifying spatial records retain the same player track, and each CPU candidate evaluation sourced from those fresh snapshots reports player_position_available=true with the same track ID and source observation. Any missed join must produce an explicit trace reason. Later identity loss must not erase or misstate the earlier confirmed count.

### V887-03 — Uncertain lifecycle state blocks objective measurement and learning

**Consolidated issue IDs**

V887-03

**Related functional findings**

blarglike:late_objective_initialization, blarglike:player_identity_unresolved, blarglike:visual_quality_not_assessed, blarglike:no_valid_objective_measurements, blarglike:objective_learning_not_adapting

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F2, F5, F7, F8, F9

**Functional groups**

G1, G2, G3, G4, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike

**Evidence**

Four measurement attempts produced zero valid measurements; all 12 measurement stops were recorded as lifecycle_state_not_applicable:uncertain. No objective rewards or learning updates followed. The run also spent 36.7% of lifecycle time uncertain, while functional diagnostics report 44.44% active and 16.84% success. This establishes a blocked measurement path but not whether lifecycle classification is wrong or the measurement gate correctly follows its contract. Finding references include 87c071d8009542d6858d68efb902b579, d446d400def34510b1410d84c8f26845, 95ca581994754ddd8def9ad7d78d3765, 21d5828bff264f2584f98108ea97a759, a13a166f5d754788be2623226785b9d3, 9ef7fcd1f1b64771a0cd1d821ec00666, 5918ae2f2b1e47c1b44077fa041b6c1c, and 72d5605e7ab84c4b9a91a63e7e02ff49.; Across 45 applicable guidance events, zero were followed by attributed objective progress within the 20 s horizon. The analysis explicitly describes temporal association only and records no causal claim. The run scored 0 normalized, but one episode and no attributed objective measurements do not show that guidance was followed or that its recommendations were ineffective. Evidence includes guidance events 8b6a956f71a840c9969032683ce00c55 and 6282271093ce446b9d428d304753dc36; objective-progress association count is zero.

**Source**

Read-only inspection of the V10.2.19 episode trace, the retained observation 1192 screenshot, `harnesses/lifecycle.py` lifecycle confirmation gates, `harnesses/rewards.py` applicability logic (including `_applicability_reason`, lines 1378–1413), and `docs/roadmap.md` milestone V8.8.9. The reward engine allows uncertain-state extraction only with matching indicator-specific anchors; the indicator definitions shown in the trace are active-only and have no uncertain-state anchors.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.2, V8.8.9

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In run `data/experiments/V10.2.19/20261208_1209`, the cited eligibility events show indicator discovery was initially deferred because the objective model was unavailable or another strategic request was selected (event IDs `87c071d8009542d6858d68efb902b579`, `95ca581994754ddd8def9ad7d78d3765`, `21d5828bff264f2584f98108ea97a759`). Discovery became eligible at observation `gga-1:blarglike:712` (event `a13a166f5d754788be2623226785b9d3`); four indicators were registered from that observation (event `9ef7fcd1f1b64771a0cd1d821ec00666`). At observation `gga-1:blarglike:1192`, the four skips `72d5605e7ab84c4b9a91a63e7e02ff49`, `6e3ceafea5824ce9aaf44a00d103aa21`, `db01a1b68a4e45e786ca8830bf5b5e02`, and `f4abb3649424471ea9238ef3b7f3d33d` record lifecycle `uncertain`, `visible_anchors: []`, and `lifecycle_state_not_applicable:uncertain`; pipeline event `8aab5b17f0de47999b7d36409efd54e7` records zero measurements. The paired retained image `episodes/20261208_1209_r01_01_blarglike_blarglike/screenshots/frame-000001192.jpg` visibly shows the Battery, Nutrients, Floor, and Score HUD labels and “MISSION SUCCESS.” The lifecycle event `d94bb3fe6da74c23858d2226af6af6d3cb` for that observation reports uncertain: capture timestamp uncertain, feature invalid, no confirmed post-dispatch input interval, and no current OCR evidence. Earlier lifecycle events alternate between active/success and uncertain; for example, `a0e63439791f4b4c9eba32ffe349230c` records success at observation `gga-1:blarglike:832`, while `44cbd717635e468693a771b0d97e2dfb` returns to uncertain at `gga-1:blarglike:844`.

**Cause assessment**

Extraction was blocked by the lifecycle/applicability gate. For the cited final skips, the lifecycle classifier lacked current, trustworthy evidence and left the state uncertain; the measurement engine then rejected active-only indicators because the runtime supplied no visible anchors. The screenshot confirms a terminal success overlay with HUD labels, so the uncertain classification does not match the visible terminal state. The active-only measurement contract itself is appropriate on a success screen; these indicators should not be extracted there. The evidence does not establish that valid objective measurements were missed during an active interval after discovery.

**Confidence**

Medium-high for the immediate gate and terminal-state mismatch; medium for the full-run cause of zero measurements because no post-registration active-state measurement attempt is shown in the cited trace excerpt.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The retained image visibly identifies a terminal success state while lifecycle evidence for the same observation remains uncertain and omits current OCR/anchors. This is a supported lifecycle-evidence defect under V8.8.9. The active-only measurement contract correctly prevents extraction from a terminal screen; the available evidence does not prove missed extraction during active gameplay or score impact.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "V10.2.19"}

**Remaining uncertainties**

Previously established: The trace confirms the final measurement gate and shows discovery was deferred before registration. It does not establish whether any eligible active observation after registration reached extraction, so attributing all zero measurements or absent learning to lifecycle misclassification would exceed the evidence. No supplied component decision window is needed to resolve this issue; decision_assessments is empty.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

**Proposed change**

For current official frames, improve lifecycle evidence handling so explicit terminal text or a validated terminal visual signature is recognized from the current observation even when its wall-clock capture timestamp is uncertain, while retaining episode/frame ordering checks. Preserve active-only indicator applicability: do not extract or learn from the success overlay. Emit the recognized terminal state and source observation, and keep anchor availability explicit in measurement skip records. Do not relax the uncertain-state gate to infer active gameplay from HUD labels alone.

**Regression test**

Read-only inspection only. No files were modified, tests were run, or gameplay was launched.

**Acceptance criteria**

On retained or synthetic evidence for observation `gga-1:blarglike:1192`, a current-frame `MISSION SUCCESS` signal must classify lifecycle as success (or a documented terminal overlay state), and all active-only indicators must remain inapplicable with no reward or learning update. For a nonterminal active frame with current indicator anchors, emit a valid measurement with its source observation and region. Report both outcomes separately; do not use evaluator score deltas as proof of causal reward attribution.
