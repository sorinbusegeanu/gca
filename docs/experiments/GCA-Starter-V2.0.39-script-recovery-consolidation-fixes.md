# GCA Starter V2.0.39 — Recovery and script consolidation corrections

## Scope

Fixes five defects in lifecycle retries, FastEval5 debug isolation and generated-script consolidation. The V2 script architecture, prompts, inference configuration and gameplay selection strategy are unchanged.

## Changes

- Lifecycle retry state now clears after all recovery candidates are exhausted and after confirmed recovery. Attempts remain remembered when a recovery attempt times out or enters cooldown.
- FastEval5 debug trace import uses run and episode identity, preventing one repetition's trace events from being copied into another repetition's debug timeline.
- Consolidation identifies scripts by normalized ordered executable steps. Equivalent step sequences share evidence; different sequences remain distinct even when IDs collide.
- Consolidation verifies ordered execution of every step against confirmed physical feedback and reports complete, partial or failed execution. Only complete executions are eligible for retention.
- Generated scripts selected through strategic priority, CPU exploration or lifecycle recovery are included in consolidation evidence.
- Execution feedback now preserves normalized pointer and wheel state for verification of those script actions.

## Validation

Targeted lifecycle, debug, consolidation and execution-feedback regressions pass. The full suite reports 1,942 passed, 14 skipped and 4 failed. The failures are outside this change: one retained V10.2.109 trace is absent, a Windows dependency lock lacks the expected SciPy pin, and two legacy tests expect the removed Agent57 CLI option. No gameplay benchmark was run; score impact is unvalidated.
