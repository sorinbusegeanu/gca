# GCA Starter V2.4.0 — `--eval-start-restart`

## Scope

Adds a CPU-only lifecycle evaluation mode to the existing GCA Starter CLI. It
uses the existing official game selection and browser/runtime launcher, disables
strategic inference and skips the ordinary strategic post-mortem analysis.

## Evaluation protocol

Each game runs until five independently evaluated start/restart opportunities
have completed, or until the configured `--duration` expires. Start screens,
death/restart screens and successful-completion/restart screens use the same
opportunity and outcome scoring rules. A successful outcome requires a fresh
visual transition to active gameplay and confirmed physical execution evidence.
Opportunities still pending when duration expires are recorded as failures.

The independent monitor re-recognizes screenshots and does not use the
Start_Restart controller's lifecycle state or transition decision. It records
false recovery activations when the controller dispatches a recovery action
while the independent screenshot assessment says gameplay is active. Relevant
screenshots are copied in their original resolution to the run's
`start_restart_eval/` directory. Trace and Markdown evidence include OCR text,
source/result observation IDs, executed candidate actions, physical execution
status and failure reasons.

## Report

`start_restart_eval.md` reports per-game combined success rate, mean and nearest
rank P95 recovery duration, and false recovery activations. It also lists each
evaluated opportunity and evidence references. The evaluation mode does not
produce score optimization claims.

Invoke it with:

```bash
.venv/bin/python -m tools.gcastarter --eval-start-restart --debug --duration 300
```

The normal official practice game set is used. `--duration` can shorten or
extend the per-game time limit.

## Validation

Dedicated tests cover independent visual outcome assessment, physical-execution
confirmation, timeout failures, false activation counts, screenshot retention,
per-game report formatting, CLI CPU-only selection and configuration transfer
through the official runtime boundary. The affected regression command passed
**227 tests**. No live gameplay evaluation was run for this implementation;
runtime score and recovery effectiveness remain unvalidated.
