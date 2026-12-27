---
name: gca-harness-code-review
description: Review and correct GCA harness architecture across instructions and memory, tools, execution environment, control flow, checks and enforcement. Use when explicitly asked to run a structured harness review.
---

# GCA Harness Code Review

Review the GCA harness against [Section 2 of the architecture document](../../../docs/gca-architecture.md#2-agent-harness). Treat that section as authoritative. Inspect the current implementation and tests; use retained traces or screenshots when they can confirm runtime behaviour. Separate confirmed defects from risks, hypotheses and missing evidence.

The workflow is one complete review-and-fix pass across these components, in order:

1. Instructions and memory
2. Tools
3. Execution environment
4. Control flow
5. Checks
6. Enforcement

For each component, define its expected responsibility from the architecture, assess actual code and test behaviour, investigate suspected defects with evidence, and specify a concrete correction only for confirmed defects. Record confirmed findings in the review output before changing code.

## Review procedure

1. Inspect the current codebase, starting from the six components in the required order. Reassess unresolved prior findings against current code and evidence.
2. Complete the component findings in the review output. Cite file paths and relevant symbols or line numbers; include trace or screenshot references when available.
3. Implement every confirmed, in-scope correction identified in this pass. Keep each change focused and preserve unrelated working-tree edits.
4. Add or update regression tests for the corrected behaviour. Run the affected tests and any broader regression suite needed to establish that the change did not break adjacent harness behaviour.
5. Report implementation and test status, unresolved items, their blocker or missing evidence, and the next concrete step.

## Review boundaries

- Use the architecture document as the contract, while checking whether later documented decisions refine a responsibility.
- A code smell or theoretical risk is not a confirmed defect. State what evidence would be needed to confirm it.
- Prefer current source and reproducible tests over stale reports. Treat missing or contradictory runtime evidence explicitly.
- Keep corrections within the six harness components and their direct dependencies. Do not add new architecture or expand the review into gameplay optimization.
- Preserve existing user changes. Do not commit, push, upload, or run a new gameplay benchmark as part of this workflow. If a confirmed runtime issue cannot be validated from retained evidence and tests, record it as unresolved and explain the limitation.
- Use Git history for implementation changes and ABTI reports for experimental evidence. Update architecture documentation when architecture changes; update the README when install, configuration or execution instructions change.

## Final report

After the pass, report only fixes whose implementation and regression verification completed. Provide the table:

| Component | Verified fixes |
|---|---:|
| Instructions and memory | |
| Tools | |
| Execution environment | |
| Control flow | |
| Checks | |
| Enforcement | |
| **Total** | |

Also summarize unresolved confirmed defects, any limits in available execution evidence, and the final regression-test commands and results. Do not imply that a review finding was fixed unless its correction and validation are supported by source and test evidence.

