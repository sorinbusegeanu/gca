# GCA harness review fix log

Review contract: `docs/gca-architecture.md`, Section 2. Three complete review loops are required. Findings are logged before implementation and use stable IDs. No gameplay benchmark is part of this review.

## Loop 1 — initial implementation review

### Instructions and memory
- Reviewed strategic prompt assembly, bounded cross-game memory loading/consolidation, episode-memory operations, and script-library seeding against Section 2.1. No confirmed defect found in inspected code or existing prompt/memory regressions.

### Tools
- **HCR-001 — confirmed, high priority.** `agents/_gcastarter/observation_tools.py::GetTextRegions` assumed `request.capabilities["GetTextRegions"]` was a mapping. A direct reproduction with `None` raised `AttributeError`; malformed region collections or entries could also raise or lose valid region evidence. The independent adversarial review found both failure paths. Correction: validate the capability mapping and region entries, return typed uncertainty, preserve source evidence, and retain valid region mappings. Status: implemented and verified in V3.3.106; regression coverage is in `tests/test_gcastarter_tools.py`.

### Execution environment
- Reviewed the official engine adapter, runtime config, persistent OCR worker boundary, and CPU/strategic separation against Section 2.3. No confirmed defect found in inspected code/tests; no live benchmark was run by design.

### Control flow
- Reviewed lifecycle-first observation handling, asynchronous strategic scheduling, request/context correlation, response harvest and native action dispatch against Section 2.4. No confirmed defect found in inspected code/tests.

### Checks
- Reviewed structured response/schema validation, script/control validation, native execution feedback and lifecycle transition verification against Section 2.5. No confirmed defect found in inspected code/tests.

### Enforcement
- Reviewed engine-control filtering, lifecycle input ownership, request generation invalidation, bounded prompt/memory windows and script execution limits against Section 2.6. No confirmed defect found in inspected code/tests.

## Loop 2 — reassessment

Re-read all six components against the architecture after the HCR-001 change. Instructions and memory still enforce bounded context and complete lesson retention; tools now cover missing and malformed OCR results, with valid text regions retained; the official runtime/worker boundary remains asynchronous; lifecycle-first control flow and context-correlated strategic processing remain intact; script/response/execution checks remain connected; engine controls, ownership, generations and bounded limits remain enforced. No new defect or regression found. The full targeted harness set passed, including script, lifecycle, prompt/episode-memory, OCR/tool, execution-verification and version-profile tests (575 passed).

## Loop 3 — reassessment

Re-read all six components and the final implementation independently of Loop 2 notes. HCR-001 remains valid and its correction is present. Confirmed typed uncertainty for a non-mapping OCR capability, uncertainty on malformed region entries, preservation of valid regions and source observation identity. The V3.3.106 CLI and benchmark profile are registered consistently. No additional defect or regression found in the reviewed code and tests. The same targeted harness regression set passed (575 passed). No live gameplay trace was generated because this review prohibits a new benchmark; runtime effects outside the exercised unit/integration tests remain unobserved.

## Review totals

| Component | Loop 1 | Loop 2 | Loop 3 | Total |
|---|---:|---:|---:|---:|
| Instructions and memory | 0 | 0 | 0 | 0 |
| Tools | 1 | 0 | 0 | 1 |
| Execution environment | 0 | 0 | 0 | 0 |
| Control flow | 0 | 0 | 0 | 0 |
| Checks | 0 | 0 | 0 | 0 |
| Enforcement | 0 | 0 | 0 | 0 |
| **Total** | **1** | **0** | **0** | **1** |

## V3.4.3 correction review — Loop 1 findings

The owner supplied 14 confirmed defect IDs. Findings below retain those IDs in the description and continue the cumulative HCR numbering.

| ID | Loop / component | Priority | Defect and evidence | Required correction | Status / verification |
|---|---|---:|---|---|---|
| HCR-002 | 1 / Instructions and memory (IM01) | P1 | Emergency compaction truncated serialized records and could omit plan or current objective context. | Keep complete records and core context inside the existing 3,000-token limit. | Implemented; prompt-budget suite passed |
| HCR-003 | 1 / Instructions and memory (IM02) | P1 | Scene invalidation left objective measurements, changes and gameplay plan active. | Clear short-term scene state while retaining transferable findings. | Implemented; gameplay regression suite passed |
| HCR-004 | 1 / Instructions and memory (IM03) | P1 | V6 findings consolidation did not consistently enforce configured word limits or protect against extra response fields. | Route findings through category consolidation, cap words, and whitelist V6 fields. | Implemented; V6 memory regression passed |
| HCR-005 | 1 / Tools (TL01) | P1 | Score deduplication did not use the final selection's semantic label priority. | Apply current-score, generic-score, unlabelled and confidence ranking consistently. | Implemented; OCR suite passed |
| HCR-006 | 1 / Tools (TL02) | P1 | Indicator validation failures could interfere with other response fields and accepted items lacked aggregate limit handling. | Validate each item independently, deduplicate and cap the catalogue while preserving existing valid entries. | Implemented; gameplay response suite passed |
| HCR-007 | 1 / Tools (TL03) | P1 | Delayed OCR was interpreted with current indicator definitions and baselines did not follow definition changes. | Carry submission-time definitions, discard obsolete results and invalidate only changed/removed baselines. | Implemented; focused indicator regression passed |
| HCR-008 | 1 / Execution environment (EE01) | P1 | Queue replacement silently discarded an OCR request without a terminal status. | Emit a terminal `discarded` event with source correlation. | Implemented; OCR service regression passed |
| HCR-009 | 1 / Control flow (CF01) | P1 | New scripts were checked against live rather than same-response staged spatial memory. | Evaluate with staged findings, scripts and source metadata, then commit the validated response as one transaction. | Implemented; same-response spatial regression passed |
| HCR-010 | 1 / Control flow (CF02) | P1 | Pending recommendation retention treated plan wording and progress as objective changes. | Preserve applicable unevaluated recommendations when the objective remains stable. | Implemented; pending recommendation regression passed |
| HCR-011 | 1 / Control flow (CF03) | P1 | Context reset cleared pending responses without releasing the response-processing wait. | Set the processing event and wake the scheduler on reset. | Implemented; scheduler regression suite passed |
| HCR-012 | 1 / Control flow (CF04) | P1 | Recovery scheduling did not consistently defer to StartRestart's ordinary attempts and assistance eligibility. | Gate strategic recovery through `needs_strategic_assistance`. | Implemented; lifecycle regression suite passed |
| HCR-013 | 1 / Checks (CH01) | P1 | Arbitration records conflated selected, dispatched and physically completed actions, including empty records. | Count valid execution IDs and physical outcomes separately; retain CPU, strategic and recommendation-influence provenance. | Implemented; postmortem regression passed |
| HCR-014 | 1 / Enforcement (EN01) | P1 | CPU mouse exploration registrations were gated as if all clicks depended on recognized targets. | Keep generic click, fire and combined mouse/keyboard exploration eligible; require target evidence only for recognized targets. | Implemented; CPU and spatial gameplay suites passed |
| HCR-015 | 1 / Enforcement (EN02) | P1 | Persistent spatial applicability was not tied to each action's matching target evidence. | Validate every target-dependent coordinate against current evidence and expire it when that evidence is invalid. | Implemented; persistent spatial applicability regression passed |

## Loop 2 — reassessment

Re-inspected all six harness components after the changes. The staged response state now supplies spatial memory to same-response applicability; scene invalidation clears objective baselines and queued readings; unchanged objective definitions retain their baselines while removed or changed definitions reject delayed results. The response-processing event is released on context reset, and independent cadence fields remain separate. Generic CPU mouse actions stay in the normal candidate pool, while target coordinates with conflicting explicit spatial evidence are rejected. The consolidated relevant regression run passed 717 tests, skipped 2 tests requiring unavailable local screenshots, and deselected 3 retained-artifact/GPU-selection cases. The GPU-selection case passed separately.

## Loop 3 — final reassessment

Re-read the final active implementation and tests across instructions/memory, tools, execution environment, control flow, checks and enforcement. Confirmed the 14 V3.4.3 corrections above remain present and no additional distinct confirmed defect was established. The same relevant regression set passed (717 passed, 2 skipped, 3 deselected); the separate GPU device-selection regression passed. No gameplay benchmark was run, so normalized score impact remains unvalidated. Three additional suspected issues remain unresolved because their identifiers and supporting evidence were not included in the request.

## V3.4.3 review totals

| Component | Loop 1 | Loop 2 | Loop 3 | Total |
|---|---:|---:|---:|---:|
| Instructions and memory | 3 | 0 | 0 | 3 |
| Tools | 3 | 0 | 0 | 3 |
| Execution environment | 1 | 0 | 0 | 1 |
| Control flow | 4 | 0 | 0 | 4 |
| Checks | 1 | 0 | 0 | 1 |
| Enforcement | 2 | 0 | 0 | 2 |
| **Total** | **14** | **0** | **0** | **14** |

## V3.4.4 correction review — Loop 1 findings

| ID | Loop / component | Priority | Defect and evidence | Required correction | Status / verification |
|---|---|---:|---|---|---|
| HCR-016 | 1 / Enforcement (EN04) | P1 | Persistent applicability could rely on stale response memory after commit or retain coordinates after the current spatial finding changed. | Use staged memory during response validation, current episode memory at runtime, and invalidate removed, changed or expired evidence. | Implemented; persistent target freshness regression passed |
| HCR-017 | 1 / Enforcement (EN05) | P1 | Applicability did not require every coordinate-bearing mouse action in a script to match its corresponding spatial evidence. | Enumerate all target-dependent steps and validate each; leave generic exploration independent. | Implemented; multi-target regression passed |
| HCR-018 | 1 / Enforcement (EN06) | P1 | Recommendation expiry could remove an underlying generic CPU exploration action, and source provenance did not distinguish creation from recommendation influence. | Track origin request separately and expire only stale recommendation provenance. | Implemented; CPU exploration and stale recommendation regressions passed |
| HCR-019 | 1 / Control flow (CF06) | P1 | Strategic recovery could be scheduled without StartRestart assistance eligibility or before recovery readiness. | Gate preparation and revalidate eligibility immediately before submission. | Implemented; recovery eligibility regression passed |
| HCR-020 | 1 / Control flow (CF07) | P1 | Plan progress or wording reformulation could supersede valid unevaluated recommendations. | Compare canonical objective identity and keep applicable recommendations until the objective changes or applicability expires. | Implemented; plan reformulation regression passed |
| HCR-021 | 1 / Control flow (CF08) | P1 | Preparation and submission duration shifted future strategic deadlines. | Advance from the intended cadence deadline and catch up after outstanding response processing. | Implemented; delayed preparation cadence regression passed |
| HCR-022 | 1 / Tools (TL04) | P1 | Delayed targeted score results lacked enough provenance to validate their region against current definitions. | Preserve recognition, regions, image size and submission-time definitions; reject stale targeted results and retain valid full-screen readings. | Implemented; targeted stale/full-screen fallback regression passed |
| HCR-023 | 1 / Tools (TL05) | P1 | Omitted, invalid and explicitly empty indicator fields were conflated; a bad replacement could disrupt unrelated response fields. | Validate and deduplicate individual indicators before applying the limit; preserve existing indicators on omission or invalid replacement, and allow validated empty arrays. | Implemented; V6 response regression passed |
| HCR-024 | 1 / Tools (TL06) | P1 | A synthetic score label could make a numeric-only targeted candidate appear explicitly labelled. | Preserve synthetic-label provenance and rank by recognition semantics before confidence. | Implemented; OCR ranking regression passed |
| HCR-025 | 1 / Instructions and memory (IM04) | P1 | Later and emergency compaction stages could drop the current score/resources or cut serialized records. | Prioritize current score, retain resources/findings/transferable knowledge, and remove complete records at every stage under the 3,000-token budget. | Implemented; complete-record budget regressions passed |
| HCR-026 | 1 / Instructions and memory (IM05) | P1 | Scene changes left queued gameplay text and failure feedback active, allowing delayed OCR to affect the new context. | Clear transient observations, feedback and processing state and reject old-generation OCR while preserving durable findings and scripts. | Implemented; scene invalidation regression passed |
| HCR-027 | 1 / Checks (CH02) | P1 | Debug-only or per-step evidence could not reliably distinguish invocation completion, partial execution, interruption and failure. | Emit essential execution evidence in all modes, aggregate required verified steps by invocation, and report completed contribution by script origin and recommendation influence. | Implemented; execution and postmortem regressions passed |
| HCR-028 | 1 / Checks (CH03) | P1 | Strategic request reporting omitted invalidated outcomes and did not reconcile submitted requests. | Reconcile each request to completed, failed, invalidated or pending and display invalidated counts. | Implemented; request reconciliation regression passed |

## Loop 2 — reassessment

Re-inspected all six harness components and cross-component boundaries. Confirmed recommendation-origin expiry does not discard generic CPU actions; staged spatial findings are used only within the response transaction and current memory governs later applicability; recovery eligibility is checked both before preparation and before submission; cadence remains deadline-anchored with one outstanding request; score readings retain enough source provenance to reject stale targeted crops while permitting independent full-screen evidence; indicator failures do not block unrelated response fields; all compaction paths preserve complete records; and physical execution records reconcile with strategic request outcomes. The affected suite passed 695 tests; 3 cases were deselected because two require unavailable retained screenshots and the GPU-selection test was run separately. The separate GPU-selection regression passed.

## Loop 3 — final reassessment

Reviewed the final diff and regression coverage against the requested 13 defects. No additional confirmed defect was established within scope. The 695-test affected suite and separate GPU-selection test passed; compilation and `git diff --check` passed. No gameplay benchmark was run, so score impact is unvalidated. The three suspected issues remain separate investigation items.

## V3.4.4 review totals

| Component | Loop 1 | Loop 2 | Loop 3 | Total |
|---|---:|---:|---:|---:|
| Instructions and memory | 2 | 0 | 0 | 2 |
| Tools | 3 | 0 | 0 | 3 |
| Execution environment | 0 | 0 | 0 | 0 |
| Control flow | 3 | 0 | 0 | 3 |
| Checks | 2 | 0 | 0 | 2 |
| Enforcement | 3 | 0 | 0 | 3 |
| **Total** | **13** | **0** | **0** | **13** |
