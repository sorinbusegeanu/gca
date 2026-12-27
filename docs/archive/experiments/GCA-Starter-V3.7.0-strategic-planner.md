# GCA Starter V3.7.0 — Strategic planner and autonomous CPU integration

## Scope

V3.7.0 inherits the V3.6.2 GCA Starter profile and adds selectable strategic
prompt V7. V7 returns a validated structured plan with objective, priority,
strategy, targets, preferred script capabilities and parameters, resource policy,
continuation and reassessment conditions, success criteria, and rationale.
Accepted plans are bound to an episode and source time. The existing staged
response path atomically replaces the plan alongside script recommendations,
measurements and episode findings. An invalid optional plan is recorded as a
rejected auxiliary field and leaves the active plan intact.

Preferred capabilities are a CPU selection preference. Newly registered V7
scripts are available but are not added as an initial execution opportunity
unless recommended or named by the plan. The CPU continues to use its current
script applicability and spatial freshness checks, UCB effectiveness estimates,
resource and score reward attribution, and adaptive exploration. Start_Restart
and the native executor retain lifecycle and action ownership.

## Validation

Focused tests cover V7 profile and CLI selection, plan validation and unknown
capability rejection, episode/source metadata, plan persistence and reset,
atomic replacement and invalid-plan preservation, CPU recommendation influence,
and continuing exploration. Existing Starter tests cover asynchronous CPU
operation, current applicability, execution verification and reward attribution.

The focused V7 plan tests pass (9 passed); prompt and active version registry
checks pass (11 passed). The complete suite ran with the CUDA Python interpreter
and finished with 2,628 passed, 14 skipped and 7 failed. The failures are
`test_v6_strategic_prompt_compacts_screenshots_and_drops_empty_or_repetitive_context`,
`test_v6_harvest_updates_episode_memory_from_findings`,
`test_fresh_recommendation_renews_existing_script_target_without_rewriting_origin`,
`test_lifecycle_context_invalidation_clears_short_term_evidence_only`,
`test_partial_start_click_does_not_end_recovery_opportunity`,
`test_runtime_yields_gameplay_after_completed_start_while_transition_is_assessed`,
and `test_official_runner_uses_its_bundled_playwright_and_browser_revision`.
These failures concern existing V6/lifecycle/runner paths; none is in the new V7
plan tests. The complete suite is not clean.

Gameplay score has not been benchmarked for V3.7.0 and remains unvalidated.
