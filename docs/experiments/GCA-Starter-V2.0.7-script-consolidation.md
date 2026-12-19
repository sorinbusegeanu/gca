# GCA Starter V2.0.7 script consolidation

**Date:** 2026-12-19  
**Change type:** Evaluation reporting  
**Gameplay benchmark:** Not run; score impact is unvalidated

## Changes

After the GPT-6-Luna medium visual post-mortem, the evaluation now runs an advisory
script-consolidation review through Codex app-server. It uses public rules and
controls, registered LLM-generated script definitions, confirmed execution
feedback, score samples, surrounding screenshots and the persistent starter
library. Only scripts with confirmed physical input (or a confirmed idle dispatch)
are eligible for recommendation. The model assesses observed outcome, gameplay
dependencies, transferability and equivalent library entries.

The report is saved as `postmortem/script_consolidation.md` and copied into the
debug-enabled ABTI mirror. Recommendations include complete canonical definitions;
the report does not update the library. `agents/_gcastarter/script_library.json`
contains the 129-entry union of the V2 CPU exploration seed arms and lifecycle
recovery scripts. The post-mortem report also summarizes generated scripts with
compact screenshot links and action signatures instead of raw trace-ID lists.

## Validation

- Focused script-consolidation, post-mortem and GCA Starter CLI tests pass.
- Mocked Codex responses verify post-mortem-before-consolidation ordering,
  confirmed-input gating, screenshot selection, schema validation, report rendering
  and ABTI publishing.
- No gameplay benchmark or live LLM evaluation was run. The V2.0.6 result remains
  historical and is not attributed to V2.0.7.
