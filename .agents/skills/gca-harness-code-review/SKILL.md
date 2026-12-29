---
name: gca-harness-code-review
description: Review and correct GCA harness architecture across instructions and memory, tools, execution environment, control flow, checks and enforcement. Orchestrate existing engineering skills during a structured harness review.
---

# GCA Harness Code Review

## Objective

Review the independent GCA V4 harness against the [current V4 architecture](../../../docs/gca_v4_architecture.md).

Treat its runtime component sections (2.1–2.6), strategic response contract, CPU perception and navigation, reward and feedback, design decisions, and package ownership as the authoritative architectural contract. Review findings against the current document and implementation together; do not substitute the historical `gca-architecture.md` document.

Act as the orchestrator of a complete review-and-fix pass. Delegate specialized investigation, validation and implementation work to the existing repository skills.

## Supporting skills

Read and apply each supporting skill when its responsibility is relevant.

| Skill | Responsibility | When to invoke |
|---|---|---|
| [code-review-and-quality](../code-review-and-quality/SKILL.md) | Implementation correctness, code quality and architectural consistency | During component inspection and after corrections |
| [debugging-and-error-recovery](../debugging-and-error-recovery/SKILL.md) | Root-cause investigation and reproducible defect diagnosis | When suspected defects or regressions are identified |
| [doubt-driven-development](../doubt-driven-development/SKILL.md) | Independent challenge of assumptions, findings and proposed corrections | For non-trivial findings and implementation decisions |
| [test-driven-development](../test-driven-development/SKILL.md) | Defect reproduction, regression tests and verified corrections | When implementing confirmed fixes |
| [performance-optimization](../performance-optimization/SKILL.md) | Profiling and correction of measured runtime performance defects | When performance problems are supported by evidence |

Apply supporting skills selectively. Read their instructions before using them.

The harness review owns the overall scope, component order, findings, correction decisions and consolidated results.

Supporting skills provide their specialized procedures within that scope.

## Review components

Execute one complete review-and-fix pass across the following components, in order:

1. Instructions and memory
2. Tools
3. Execution environment
4. Control flow
5. Checks
6. Enforcement

For each component:

1. Determine expected responsibilities from the matching component section in `docs/gca_v4_architecture.md` (Instructions and memory: 2.1; Tools: 2.2; Execution environment: 2.3; Control flow: 2.4; Checks: 2.5; Enforcement: 2.6). Use Sections 3–7 for cross-cutting contracts, design decisions and package ownership.
2. Inspect the current implementation and relevant tests.
3. Apply `code-review-and-quality` to identify correctness and architectural issues.
4. Apply `debugging-and-error-recovery` to investigate suspected defects using code, tests and available runtime evidence.
5. Apply `doubt-driven-development` when non-trivial findings or proposed corrections require independent verification.
6. Classify findings as confirmed defects, risks, hypotheses or missing evidence.
7. Record confirmed findings with source references before modifying code.
8. Apply `test-driven-development` to reproduce and correct confirmed, in-scope defects.
9. Apply `performance-optimization` when measured performance evidence establishes a relevant defect.
10. Review and verify the corrections before proceeding.

## Review procedure

### 1. Inspect

Read `AGENTS.md`, `docs/gca_v4_architecture.md`, current source code and relevant tests.

Reassess unresolved prior findings against the current implementation.

Use retained traces, screenshots and benchmark artifacts where they help establish actual runtime behavior.

### 2. Investigate

Use the supporting debugging and review skills to establish evidence for suspected defects.

Distinguish confirmed implementation defects from theoretical risks and unverified hypotheses.

For non-trivial findings, apply independent doubt-driven review before accepting the conclusion.

### 3. Correct

Implement every confirmed, in-scope correction identified during the review.

Use the test-driven development skill to establish the defective behavior, implement the focused correction and verify it.

Preserve unrelated working-tree changes.

### 4. Validate

Run the affected regression tests and any broader tests necessary to establish correctness across directly dependent components.

Apply code-review-and-quality to the completed corrections.

Evaluate performance using the performance-optimization skill when the review identified a measured performance defect.

### 5. Consolidate

Complete all six components and consolidate the verified corrections.

Separate completed fixes from unresolved defects, hypotheses and unavailable evidence.

## Review boundaries

- Maintain the six-component architecture as the review scope.
- Apply supporting skills only to work required by the assigned harness review.
- Use current source and reproducible evidence as the basis for defect confirmation.
- Keep corrections focused on confirmed defects and their direct dependencies.
- Preserve existing user changes.
- Do not commit, push or upload without explicit authorization.
- Do not run a new gameplay benchmark as part of this workflow.
- Use retained benchmark evidence and tests for verification.
- Keep gameplay score optimization under [gca-score-optimization](../gca-score-optimization/SKILL.md).
- Update architecture documentation only when architectural responsibilities or interfaces change.
- Update the README only when installation, configuration or execution instructions change.

## Final report

Report only fixes whose implementation and regression verification completed.

| Component | Verified fixes |
|---|---:|
| Instructions and memory | |
| Tools | |
| Execution environment | |
| Control flow | |
| Checks | |
| Enforcement | |
| **Total** | |

Also report:

- Unresolved confirmed defects and their blockers.
- Evidence limitations.
- Supporting skills applied.
- Regression-test commands and results.

Distinguish confirmed fixes from unverified findings and proposed corrections.
