# GCA Starter V4.0.2: CLI defaults, output and V8 runtime corrections

## Scope

V4.0.2 makes the GGA practice suite and GCA Starter the default benchmark CLI selections. It also removes the repeated worker progress lines, completion detail, JSON stdout block, duplicate results table, aggregate groups and post-mortem line from the official runner's console output.

The console now shows a start line as each game begins, a score line for each completed game, the average normalized score across games, and the path to each portable HTML ZIP when debug capture is enabled. Debug runs create the per-game HTML ZIPs under the run output's `html/<game-id>/` directory.

V4.0.2 also fixes four V4 runtime defects:

- **B13, V8 response application:** after the complete V8 response validates, supported control bindings are installed in the CPU explorer; the accepted response installs behavioural guidance and `strategic_findings`, retains or updates the gameplay plan, merges objective indicators, and applies score/resource/failure measurements.
- **B14, screenshot limit:** episode activation constructs `Strategy` with the configured `gcav4_max_images`, so `--llm-img N` bounds the screenshots attached to a strategic request to N.
- **B15, execution synchronization:** unavailable/running feedback remains pending until completion, failure or the existing action deadline; the CPU waits while pending and resumes after a terminal result or timeout.
- **B16, stale strategic context:** entering start/restart recovery increments the score-context generation, clears score and measurement baselines and pending movement, and makes responses submitted in an older generation ineligible for application.

## V8 response application contract

The V8 response is one complete JSON object. The runtime validates its schema, word limits, control support, player localization and objective indicators before changing policy state. A valid response replaces current CPU control knowledge and behavioural guidance/findings. A blank gameplay plan retains the existing plan; objective indicators merge with known indicators. Score, indicator values and failures update the measurement state and can credit only confirmed actions within the response's source interval. Duplicate or prior-generation responses are rejected before these updates.

## Acceptance tests

- **B13:** apply a validated response through `Strategy.harvest`; assert a new supported CPU binding, guidance, strategic findings, plan, merged objective indicators and score measurements are all committed.
- **B14:** activate a policy configured with `gcav4_max_images=2`; collect more frames and assert the submitted request contains at most two screenshot paths.
- **B15:** verify unavailable feedback remains pending before deadline, `decide()` emits no action while pending, and it resumes after completion, failure or deadline expiry.
- **B16:** begin lifecycle recovery with a completed old-generation response; assert generation increments, score/measurement baselines and pending movement reset, and the old response does not update guidance or measurements.

## Validation

`tests/test_gcav4.py`: 32 passed. `tests/test_gcav4.py tests/test_version_registry.py`: 44 passed. The combined `tests/test_gcav4.py tests/test_gga.py tests/test_version_registry.py` run had 108 passed and five failures in unrelated GGA tests: those tests expect the previous hybrid default or do not pass `--agent hybrid` for hybrid-only historical versions, while the requested CLI default is now GCA Starter. No failures remained in the V4 or version-registry tests. No gameplay benchmark was run.

## Performance status

Gameplay performance is unvalidated. These changes fix runtime contracts; no gameplay benchmark was run to measure score impact.
