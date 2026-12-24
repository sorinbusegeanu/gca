---
name: gca-harness-code-review
description: Review and correct GCA harness architecture across instructions and memory, tools, execution environment, control flow, checks and enforcement. Use when explicitly asked to run a structured harness review.
---

# GCA Harness Code Review

Review the GCA harness against [Section 2 of the architecture document](../../../docs/gca-architecture.md#2-agent-harness). Treat that section as authoritative. Inspect the current implementation and tests; use retained traces or screenshots when they can confirm runtime behaviour. Separate confirmed defects from risks, hypotheses and missing evidence.

The workflow is three complete review-and-fix loops. Do not stop after the first loop:

1. Instructions and memory
2. Tools
3. Execution environment
4. Control flow
5. Checks
6. Enforcement

Within each loop, complete the components in this order. For each component, define its expected responsibility from the architecture, assess actual code and test behaviour, investigate suspected defects with evidence, and specify a concrete correction only for confirmed defects. Add findings to the cumulative fix log before changing code.

## Cumulative fix log

Maintain `docs/harness_review_fix_log.md` across all three loops. Create it if absent; if it already exists, preserve prior entries and continue its numbering.

For each distinct fix, record:

- Unique ID (for example, `HCR-001`), loop and component.
- Priority.
- Defect description.
- Supporting source, test or execution evidence.
- Required correction.
- Implementation status and verification result.

Use statuses that distinguish confirmed, implemented and verified fixes from unresolved findings. Do not create duplicate fix IDs when later loops revisit an unresolved issue. Add a new entry when a later loop finds a distinct defect or regression.

## Loop procedure

For each of loops 1, 2 and 3:

1. Inspect the current codebase, starting from the six components in the required order.
2. Complete the component findings in the fix log. Cite file paths and relevant symbols or line numbers; include trace or screenshot references when available.
3. Implement every confirmed, in-scope correction identified in that loop. Keep each change focused and preserve unrelated working-tree edits.
4. Add or update regression tests for the corrected behaviour. Run the affected tests and any broader regression suite needed to establish that the change did not break adjacent harness behaviour.
5. Update each affected fix-log entry with implementation and test status. Record unresolved items, their blocker or missing evidence, and the next concrete step.

At the start of loops 2 and 3, inspect the updated implementation rather than relying on earlier conclusions. Reassess all six components, verify whether unresolved fixes remain valid, and check for regressions introduced by the preceding loop. Carry forward valid IDs and evidence; close an issue only when its correction is verified.

## Review boundaries

- Use the architecture document as the contract, while checking whether later documented decisions refine a responsibility.
- A code smell or theoretical risk is not a confirmed defect. State what evidence would be needed to confirm it.
- Prefer current source and reproducible tests over stale reports. Treat missing or contradictory runtime evidence explicitly.
- Keep corrections within the six harness components and their direct dependencies. Do not add new architecture or expand the review into gameplay optimization.
- Preserve existing user changes. Do not commit, push, upload, or run a new gameplay benchmark as part of this workflow. If a confirmed runtime issue cannot be validated from retained evidence and tests, record it as unresolved and explain the limitation.
- Increment the active GCA Starter version and update the roadmap and experiment record for production-code corrections, following the repository instructions. Skill-only and fix-log-only edits do not require a gameplay version increment.
- Keep the cumulative log current after each loop; do not defer status updates until the end.

## Final report

After all three loops, report only fixes whose implementation and regression verification completed. Provide the requested table:

| Component | Loop 1 | Loop 2 | Loop 3 | Total |
|---|---:|---:|---:|---:|
| Instructions and memory | | | | |
| Tools | | | | |
| Execution environment | | | | |
| Control flow | | | | |
| Checks | | | | |
| Enforcement | | | | |
| **Total** | | | | |

Also summarize unresolved confirmed defects, any limits in available execution evidence, and the final regression-test commands and results. Do not imply that a review finding was fixed unless its correction and validation are recorded in the fix log.

