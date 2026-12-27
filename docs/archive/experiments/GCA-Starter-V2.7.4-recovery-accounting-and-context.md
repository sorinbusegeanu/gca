# GCA Starter V2.7.4 — Recovery accounting and context integrity

## Changes

- Start_Restart emits `recovery_started` only after it returns input ownership. Each owned recovery gets a unique `recovery_id`; success and unconfirmed events carry that ID.
- The postmortem pairs lifecycle outcomes by recovery ID, ignores non-owning starts and duplicate events, and collapses repeated pre-ID markers into one unresolved legacy opportunity.
- A newly owned lifecycle transition invalidates queued gameplay recommendations even when the runtime scene ID is unchanged. The existing findings expiry retains durable knowledge while removing stale position-specific knowledge.
- Lifecycle script IDs include a digest of the selected inputs, including mouse coordinates and duration. A prior registration can no longer substitute its old script contents for the current Start_Restart action. Gameplay registration semantics are unchanged.

## V2.6.0 trace investigation

Evidence was read from `data/experiments/v260-20261221_164512-gcastarter/episodes/` and its mirrored ABTI report. No gameplay was run for this change.

### B04 — Blarglike input blockage

The trace contains 1,437 `skip` decisions and only eight input dispatches in total, including the initial title-screen inputs and the `r` start press at 1.8s. Start_Restart confirmed active gameplay at about 4.2s. From 5.2s through 398.9s, screenshots remain on the same Floor 1 state with score 0, and there is no later physical input.

The V2.6.0 source path is `NotebookExplorer.select_action()` followed by V2's CPU action registration/dispatch path. The explorer's non-reselection branch returned `{"action":"skip"}` rather than the current arm's action; V2 therefore had nothing to register or dispatch. The independent `r` input proves startup succeeded, so this was not continued lifecycle ownership. V2.7.3 removed the skip result, returns the selected arm action on continuation, and stopped resetting arm age during dispatch. The relevant behavior is covered by the current CPU and V2 tests. This defect is fixed in source; the trace itself remains evidence of the prior version only.

### B05 — Asteroid Capitalist recovery count and outcomes

The old trace has 730 `recovery_started` events, 1,432 `recovery_wait` events, two `recovery_action_selected` events, two physical Play-button `mousedown` dispatches, and no `recovery_succeeded` event. Both selected clicks target `(820, 616)` and have corresponding physical dispatch evidence. Thus 730 was not 730 failed actions: the old agent emitted starts before checking ownership, repeatedly logging recovery screens while the tool had no actionable candidate. The evidence supports two dispatched click attempts in one apparent lifecycle episode; neither has a recorded recognized active transition.

V2.7.4 places start emission after the ownership check and uses one ID per owned transition. The current postmortem pairs outcomes to that ID, so the old repeated markers yield one unconfirmed legacy opportunity rather than 730. Genuine failure of the two clicks to produce recognized gameplay remains in the old run; this correction fixes accounting, not recognition or recovery effectiveness.

### B06 — Long script duration

The trace contains native chunks around 200ms and the canonical scripts include 1,500–2,000ms steps. In Off Line, examples such as `slow-patrol` show four approximately 198ms submitted slices per 800ms step (16 runtime frames at 20 FPS); `patrol-slow-1000` shows five slices per 1,000ms step (20 frames). Other long steps end with fewer chunks, including some interrupted/replaced script invocations. The old trace lacks a shared per-step verification terminal record, so it cannot establish why each short invocation stopped; runtime acceptance of each chunk is not proof the full canonical step completed.

The V2.6.0 feedback path fell back from zero verified input-hold duration to elapsed execution duration for held steps, then could clear the active script when its remaining-frame counter reached zero. V2.7.3 now measures held-step progress only from verified physical hold frames and uses elapsed duration only for idle or non-holding actions. The current verifier keeps non-final native chunks pending until the canonical quantized duration is reached. Focused chunking and progress tests pass. The fix addresses the identified premature-progress path; no new end-to-end run was performed, so completion behavior on gameplay remains unvalidated.

### B07 — Strategic script validation failures

The postmortem's 53 failures comprise repeated duplicate-ID rejections plus one invalid response. The persisted response events show that every per-script rejection is either `script_id already exists` or, once, `duplicate script_id in response`; in Blarglike there are 19 distinct existing-ID collisions plus one invalid response at 253.6s: `new_scripts item 2 may contain at most 4 steps`. The accepted schema limit was four steps. There are no logged unsupported-key, control-parsing, registration-execution or dispatch failures among the rejected scripts.

The duplicate names came from model-generated `new_scripts` reusing IDs already in the persistent library. `register_strategic_scripts()` correctly rejects those IDs rather than overwriting executable library entries. The one overlong script is a model schema violation. These are model-output quality issues under the current validator contract, not a demonstrated parser or executor defect. No corrective change was made for B07.

### B08 — Strategic memory and invalidation

Request events correlate each response to the source observation and the ten chronological screenshot IDs. For example, Blarglike's 10.0s request cites observation `gga-1:blarglike:200` and samples `:4` through `:184`. However, this run has debug disabled and request events omit the rendered prompt, previous findings and submitted execution history. It is therefore not possible to verify exactly which memory text the model received or whether every repeated recommendation was present in its prompt.

The postmortem does document repeated and sometimes stale findings, such as Blarglike repeating a movement plan despite no corresponding executed strategic scripts and Off Line retaining earlier mechanic claims across changing runs. Those outputs establish model repetition, but not cross-run memory leakage. V2.6.0 invoked invalidation on runtime scene changes; a lifecycle transition inside the same scene did not necessarily change that ID. V2.7.4 now invokes the existing invalidator on each newly acquired recovery transition. The queue and position-specific recommendations are invalidated, while durable findings pass through `expire_position_specific_findings`; episode initialization still clears findings. This closes the identified lifecycle invalidation gap. Whether the model will reason better from the retained durable memory is a model-quality question, not established by these traces.

## Validation

- Focused regression suite: 204 passed (`test_gcastarter_v2_scripts.py`, `test_gcastarter_start_restart.py`, `test_gcastarter_debug.py`, `test_version_registry.py`, `test_capability_health.py`).
- `git diff --check`: passed.
- No gameplay evaluation or benchmark was run. Score impact is unvalidated.
