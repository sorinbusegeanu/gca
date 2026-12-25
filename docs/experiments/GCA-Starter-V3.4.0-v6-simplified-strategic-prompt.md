# GCA Starter V3.4.0 — V6 simplified strategic prompt

## Objective

Add the supplied V6 system and user prompts as a selectable strategic controller
profile while preserving V1–V5. V6 keeps score-focused strategy, gameplay
feedback, objective indicators, script generation and recommendations,
transferable knowledge, current gameplay plan and episode knowledge.

## Implementation

- Added `agents/_gcastarter/prompt_profiles/strategic_scripts_v2_v6.json` with the
  supplied V6 wording and prompt fields.
- Added `--strategic-prompt v6` and policy configuration support.
- Added a V6 response schema requiring exactly
  `recommended_script_ids`, `new_scripts`, `gameplay_plan`, `findings`, and
  `objective_indicators`. It disallows `memory_updates` and other extra fields,
  limits the plan to 50 words, and retains the configured `max_scripts`,
  `max_words`, and four-step script constraints.
- V6 findings flow through the existing findings-to-episode-memory migration.
  The prompt requires lines beginning `MECHANICS:`, `TECHNIQUES:`, `FAILURES:`
  or `SPATIAL:` so facts retain their category and existing budgets/expiration
  rules. Existing V5 structured memory updates and its plan-heading validation
  remain unchanged. V6 plans are checked for type and word/character limits
  without requiring V5's OBJECTIVE/PLAN/PROGRESS headings.
- Registered V3.4.0 as the active development benchmark profile. The default
  prompt remains V1; V6 is opt-in.

## Validation

Focused tests verify the prompt profile and live rendering, five-field schema,
extra-field rejection, 50-word plan limit, V6 CLI/policy selection and migration
of all four labeled findings categories into episode memory. The focused
four-module suite passed (274); the two category-specific tests also passed
after tightening the exact line-prefix instruction. `py_compile` passed.
Independent fresh-context review confirmed the four line prefixes match the
existing findings parser and found no remaining blocker.

The broader four-module regression command returned 391 passed and 1 failed.
The failure was `test_gcastarter_cpu_decisions_do_not_touch_strategic_pipeline`, whose
CPU-only activation tried to initialize PP-OCR and received CUDA out-of-memory
while a separate Blarglike process was already using the GPU. The V6-specific
tests passed in that run and again in the isolated targeted rerun. The
pre-existing workspace process is not part of the V6 prompt test and was left
untouched.

## Benchmark status

No V6 gameplay benchmark was run. The user had previously instructed not to run
the next benchmark in the paused V3.3.123→V3.3.124 score-optimization loop; this
prompt/profile task made no benchmark invocation. V6 gameplay effectiveness and
score effect remain unvalidated.
