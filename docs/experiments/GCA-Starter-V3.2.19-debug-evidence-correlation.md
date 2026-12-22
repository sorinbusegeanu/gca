# GCA Starter V3.2.19 — Debug evidence correlation

## Change

Implemented R03–R07 as shadow-only diagnostics:

- F04.3 indicator changes now include a conservative `passive`, `action-associated` or `uncertain` attribution. A03 receives the distinction, including passive changes that overlap no execution.
- A05.1 emits source-grounded current-state snapshots with lifecycle, cumulative score, health/resource indicators, latest execution and recognized gameplay failure assessments. Each value retains its observation ID and timestamp; the current-state context and failure cache reset when lifecycle scoring context changes.
- Strategic requests and executions retain source observation IDs/timestamps and screenshot IDs. Spatial recommendations are logged as applicable to the source frame, stale after the existing 10-second context window, or uncertain when applicability cannot be established.
- A03 outcomes and R02 failure messages identify repeated ineffective executions by script, target coordinates and exact message.
- Strategic execution history and A03 assessments preserve request, script, execution and observation IDs. Exact references are validated; directly reviewed evidence, inferred outcome, unreviewed evidence, invalid references and ambiguous references are recorded separately.

These changes do not alter script recommendations, action selection, rewards or recovery decisions.

## Validation

Focused gameplay-script, postmortem, capability-health and version tests pass (210 passed). No gameplay benchmark was run; score impact is unvalidated.
