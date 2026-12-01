# Improvements

## Actionable improvements

### IMP-ABTI-B01-V71-CONFIG — The run is labelled V7.1 but its saved configuration used no V7.1 hybrid profile and the strategic response contract.

Priority: **critical**; expected benefit: Version labels describe the actual agent, response contract and protocol; invalid historical scores cannot be presented as controlled V7.1 results.

Related findings: B-01

Root-cause assessment: Confirmed from config.json and trace evidence: run_gga_benchmark accepted the V7.1 label without deriving the V7.1 hybrid profile; the execution profile was therefore recorded as hybrid_config=null and response_mode=strategic.

Evidence: ["data/experiments/V7.1/20261201_1331/config.json: hybrid_config=null, hybrid_response_mode=strategic, response_contract_version absent", "data/experiments/V7.1/20261201_1331/results.json: original per-game scores and aggregate retained", "The benchmark configuration is explicitly invalid: hybrid_config=null, hybrid_response_mode=strategic, and response_contract_version=null; V7.1 expected hybrid_config=V7.1, v7.1-coaching, and gca-v7.1-coaching-v1.", "The mismatch appears in all four episodes and in the resolved inference configuration. The comparison with V7-300s is marked incompatible, so its score delta is not a valid version comparison.", "ABTI source excerpt: tools/abti/cli.py:113 forwards hybrid_config and response_mode only when supplied; the supplied benchmark config shows neither required V7.1 value took effect."]

Files/functions: gca/gga_benchmark.py, tools/abti/cli.py, tools/abti/checks.py — _resolve_version_execution_profile, run_gga_benchmark, _benchmark_config_mismatches

Proposed code change: Resolve V7.1 to hybrid_config=V7.1 and response_mode=v7.1-coaching before profile/model creation; validate model, contract version, enabled V7.1 capabilities, four-game 300-second protocol, seed 67, one run and headless execution before creating the output directory.

Regression tests: ["tests/test_gga.py::test_version_profile_resolves_v71_and_rejects_inconsistent_protocol", "tests/test_abti.py::test_v71_configuration_profile_detects_recorded_strategic_run"]

Acceptance criteria: ["Resolved V7.1 configuration matches the declared execution profile before gameplay starts.", "B-01 is FAIL for 20261201_1331 without changing its saved scores.", "B-01 is PASS for a fully matching V7.1 configuration."]

Complete Codex instruction:

In gca/gga_benchmark.py::_resolve_version_execution_profile and tools/abti/cli.py::main, derive the V7.1 execution profile from --benchmark-version before gameplay. Reject explicit conflicts with a field-specific SystemExit. Record response_contract_version and validate the same profile in tools/abti/checks.py::_benchmark_config_mismatches. Add tests for automatic resolution, each rejected mismatch, and B-01 detection of the historical null/strategic configuration. Do not edit the historical results.json or scores. Acceptance: a dry-run V7.1 config records V7.1, v7.1-coaching, gca-v7.1-coaching-v1, gpt-6-luna/medium and all protocol values; B-01 fails on the preserved 20261201_1331 run and passes for the resolved profile.

### IMP-63CCD24E01 — Two model requests failed response parsing near episode boundaries

Priority: **medium**; expected benefit: Classify whether the empty output is caused by deadline/episode cancellation, CLI failure, or parser assumptions before changing retry behavior; preserve the raw response and error context in diagnostics.

Related findings: M-04

Root-cause assessment: Parsing failures are confirmed; their cause and any gameplay impact are unresolved. Both occurred at approximately episode expiry, so they do not explain the earlier score plateaus.

Evidence: ["M-04 records parsing_failed with “Expecting value: line 1 column 1 (char 0)” for Blarglike request 5225d910ae8443c5b0514de1ffa40d12 at 300.441 s and Cavebots request 313e0984dda24e89b5d338b6cb7d8584 at 300.316 s.", "The supplied trace excerpt at gca/gga_benchmark.py:1457–end-of-episode shows finish_episode followed by inference lifecycle emission, but does not establish why the Codex CLI output was empty or unparsable."]

Files/functions: data/experiments/V7.1/20261201_1331/episodes/20261201_1331_r01_blarglike/model_requests.jsonl, data/experiments/V7.1/20261201_1331/episodes/20261201_1331_r01_blarglike/model_responses.jsonl, data/experiments/V7.1/20261201_1331/episodes/20261201_1331_r01_cavebots/model_requests.jsonl, data/experiments/V7.1/20261201_1331/episodes/20261201_1331_r01_cavebots/model_responses.jsonl, gca/gga_benchmark.py — finish_episode

Proposed code change: Add an explicit lifecycle/deadline guard and retain raw CLI output/exit status so episode-boundary cancellation is distinguishable from malformed model output.

Regression tests: ["Offline tests cover empty stdout, nonzero CLI exit, valid response, and episode-expiry cancellation as separate lifecycle outcomes."]

Acceptance criteria: ["Each parse failure is assigned a supported cause and linked request/response IDs.", "Retry or cancellation behavior is documented and does not misclassify episode expiry."]

Complete Codex instruction:

Classify whether the empty output is caused by deadline/episode cancellation, CLI failure, or parser assumptions before changing retry behavior; preserve the raw response and error context in diagnostics. Files: data/experiments/V7.1/20261201_1331/episodes/20261201_1331_r01_blarglike/model_requests.jsonl, data/experiments/V7.1/20261201_1331/episodes/20261201_1331_r01_blarglike/model_responses.jsonl, data/experiments/V7.1/20261201_1331/episodes/20261201_1331_r01_cavebots/model_requests.jsonl, data/experiments/V7.1/20261201_1331/episodes/20261201_1331_r01_cavebots/model_responses.jsonl, gca/gga_benchmark.py. Functions: finish_episode. Regression tests: Offline tests cover empty stdout, nonzero CLI exit, valid response, and episode-expiry cancellation as separate lifecycle outcomes.. Acceptance: Each parse failure is assigned a supported cause and linked request/response IDs.; Retry or cancellation behavior is documented and does not misclassify episode expiry.


## Findings requiring further investigation

### F7-02 — The required evidence was present and within the configured deterministic threshold.; missed decision boundaries=5; missed decision boundaries=1
### M-04 — The required evidence was present and within the configured deterministic threshold.; request 5225d910ae8443c5b0514de1ffa40d12 inference state=parsing_failed; reason=Expecting value: line 1 column 1 (char 0); request 313e0984dda24e89b5d338b6cb7d8584 inference state=parsing_failed; reason=Expecting value: line 1 column 1 (char 0)
### Blarglike scored zero after the opening action sequence failed to make progress — Blarglike scored zero after the opening action sequence failed to make progress
### Off Line remained at zero despite repeated movement inputs — Off Line remained at zero despite repeated movement inputs
### Cavebots made sustained progress, then began a second battle with a lower current score — Cavebots made sustained progress, then began a second battle with a lower current score
### Asteroid Capitalist reached its best score early but repeatedly returned to zero current score — Asteroid Capitalist reached its best score early but repeatedly returned to zero current score
### Historical source attribution is limited by the unarchived dirty diff — Historical source attribution is limited by the unarchived dirty diff
### zero-score:blarglike — blarglike completed with normalized score 0.0.
### zero-score:off_line — off_line completed with normalized score 0.0.

Classification: `further_investigation`; priority: `medium`.
Evidence: [{"check_id": "F7-02", "functional_category": "F7", "status": "WARNING", "severity": "medium", "affected_games": ["cavebots"], "affected_episodes": ["20261201_1331_r01_cavebots"], "occurrence_count": 14, "observed_value": "missed decision boundaries=5; missed decision boundaries=1", "expected_behaviour": "Missed decision boundaries and scheduling gaps is supported by trace evidence.", "timestamps": [1.4004427999989275, 20.000394890999814, 38.60071104999952, 62.600606680000055, 65.60114658999919, 80.60062305700012, 87.81896777699876, 95.20056357700014, 109.60299256500002, 276.80044391999945], "event_ids": ["3defabd1357d4bbdb0da9fe73d8c5fc5", "f95ed1c5b7454fea920e55a554f7663e", "94a50063b3aa4e3aadc523858fbdd3f2", "cda8d26d0a804669896094d90687bab9", "c30dd9f1d9534b63b51b26aa5d8d604f", "8d9d539737eb421e8ebd8d57359a7d68", "1d7799607dc9415fb14442baca98f4bf", "3da4c00311a749cc9cbc15fecb6ebeed", "d9185a9dd79b41b4acfec84d965bbdfc", "ea62012966cd4815ac771883a16231dd"], "artifact_references": ["episodes/20261201_1331_r01_cavebots/trace.jsonl"], "explanation": "missed decision boundaries=5; missed decision boundaries=1", "source_location": null, "finding_class": "statistical_anomaly"}]

Investigation steps:

- Inspect the cited trace interval and adjacent lifecycle events.
- Follow observation, request, proposal, input and execution correlation IDs.
- Inspect the source excerpt for the recorded revision and identify any unarchived dirty-tree uncertainty.
- Classify the outcome as a confirmed defect, performance anomaly, gameplay weakness or missing telemetry before proposing code changes.


Classification: `further_investigation`; priority: `medium`.
Evidence: [{"check_id": "M-04", "functional_category": "Model integration", "status": "WARNING", "severity": "medium", "affected_games": ["blarglike"], "affected_episodes": ["20261201_1331_r01_blarglike"], "occurrence_count": 1, "observed_value": "request 5225d910ae8443c5b0514de1ffa40d12 inference state=parsing_failed; reason=Expecting value: line 1 column 1 (char 0)", "expected_behaviour": "Inference failures, retries and cancellations is supported by trace evidence.", "timestamps": [300.4408333089996], "event_ids": ["cb36cfa963a14306a45ac8189d153a10"], "artifact_references": ["episodes/20261201_1331_r01_blarglike/trace.jsonl"], "explanation": "request 5225d910ae8443c5b0514de1ffa40d12 inference state=parsing_failed; reason=Expecting value: line 1 column 1 (char 0)", "source_location": null, "finding_class": "correctness_violation"}, {"check_id": "M-04", "functional_category": "Model integration", "status": "WARNING", "severity": "medium", "affected_games": ["cavebots"], "affected_episodes": ["20261201_1331_r01_cavebots"], "occurrence_count": 1, "observed_value": "request 313e0984dda24e89b5d338b6cb7d8584 inference state=parsing_failed; reason=Expecting value: line 1 column 1 (char 0)", "expected_behaviour": "Inference failures, retries and cancellations is supported by trace evidence.", "timestamps": [300.3163573719994], "event_ids": ["f8fb050aab034669ac1ea28bd4770e49"], "artifact_references": ["episodes/20261201_1331_r01_cavebots/trace.jsonl"], "explanation": "request 313e0984dda24e89b5d338b6cb7d8584 inference state=parsing_failed; reason=Expecting value: line 1 column 1 (char 0)", "source_location": null, "finding_class": "correctness_violation"}]

Investigation steps:

- Inspect the cited trace interval and adjacent lifecycle events.
- Follow observation, request, proposal, input and execution correlation IDs.
- Inspect the source excerpt for the recorded revision and identify any unarchived dirty-tree uncertainty.
- Classify the outcome as a confirmed defect, performance anomaly, gameplay weakness or missing telemetry before proposing code changes.


Classification: `further_investigation`; priority: `high`.
Evidence: ["Evaluator-only score samples show score 1 by 43.513 s and score 1 at every later sample through 299.358 s; these values were not gameplay-agent observations.", "The supplied opening trace window links observation 0 to candidate action:0d44223ff9a2d01f and ArrowDown; that action is assessed stagnant. The next observation uses ArrowUp and is assessed changed. This does not establish why score remained at 1.", "The opened observation_001108.png shows a mission-success screen, while the cited model request near 231.864 s references observation 001108 and includes a prompt fragment with duration 0.0. Without the response, proposal and execution records, it is unclear whether the agent was stuck on a terminal screen, restarted, or acted on stale observations.", "M-04 reports request 5225d910ae8443c5b0514de1ffa40d12 parsing_failed at 300.441 s, after the final score sample."]

Investigation steps:

- Retrieve blarglike decisions.jsonl, inputs.jsonl, states.jsonl, model_requests.jsonl, model_responses.jsonl, macros.jsonl, and trace.jsonl around 20–45 s, 218–245 s, and 299–300.5 s.
- Correlate request 5225d910ae8443c5b0514de1ffa40d12 and observation 20261201_1331_r01_blarglike:1158 through its response, proposal, decision, input/execution, and lifecycle events; inspect screenshots 001108 and adjacent observations.


Classification: `further_investigation`; priority: `high`.
Evidence: ["Evaluator-only samples show score 0 from 0.002 s through 299.740 s; they are not agent-visible.", "The initial screenshot explicitly says “press space to start,” says score is time spent on the line, and explains arrow-key movement plus green-line, blue-square, and orange-square effects.", "The supplied opening inputs use set_keys with ArrowRight+ArrowUp, then combinations including opposing ArrowDown+ArrowUp. Their nearby effects are assessed stagnant. This suggests the agent may not have started the game or may be issuing contradictory controls, but the bounded evidence does not link the full-game state or score transitions to those actions.", "The trace summary says 29 model calls and 1,227 effective actions, with no execution errors; activity alone does not show that gameplay started or that controls were effective."]

Investigation steps:

- Retrieve off_line decisions.jsonl, inputs.jsonl, states.jsonl, model_requests.jsonl, model_responses.jsonl, macros.jsonl, and trace.jsonl for the first 30 s and representative later intervals.
- Follow each startup observation/request/response/proposal into dispatched key events and subsequent screenshots; check for Space and inspect whether the avatar reaches the green line.


Classification: `further_investigation`; priority: `medium`.
Evidence: ["Evaluator-only samples rise to 189 at 195.849 s; at 220.377 s the evaluator reports battle_id=2 and current score 11 while best remains 196. At 299.785 s current score is 90. These evaluator readings are not agent-visible.", "The bounded opening trace links observation 0 to a mouse_move at (800,675), assessed stagnant; observation 1 to ArrowDown+ArrowLeft, also assessed stagnant. Later supplied decision evidence includes ArrowLeft+ArrowRight, another contradictory pair, and a learned action-effect table with several low-effect candidates.", "F7-02 reports 14 missed decision boundaries, including a startup event missing five ticks and repeated one-tick gaps. The supplied trace excerpt attributes the count to capture scheduling in gca/gga_benchmark.py:926; measured jitter is small, so missed boundaries appear associated with capture/loop timing rather than excessive reported scheduling jitter.", "Request 313e0984dda24e89b5d338b6cb7d8584 was created at 39.933 s from observation 191, but its response/proposal/execution chain is not in the focused event window."]

Investigation steps:

- Retrieve cavebots trace.jsonl windows around 1.31–1.7 s, 19.7–20.1 s, 38.4–40.2 s, 195–221 s, and 276–300.4 s, plus matching screenshots and decision/input/request/response/proposal artifacts.
- Follow request 313e0984dda24e89b5d338b6cb7d8584 through completion/parsing, proposal lifecycle, decision use, input execution, and resulting observations.
- Correlate battle transition events around 195.849–220.377 s with nearby screenshots and actions; do not feed evaluator readings back into the agent-side causal explanation.


Classification: `further_investigation`; priority: `investigate`.
Evidence: ["Evaluator-only samples reach best 860 by 145.801 s; current score later reads zero at 170.147, 194.552, and 267.735 s, while later samples show nonzero current score. These readings are not agent-visible.", "The supplied opening effect record ties observation 0 to click_hold at (800,850), followed by observation 1 with ArrowRight and a stagnant visual assessment. The provided evidence does not include the intervening screenshots or later action/request chains around score transitions.", "There are 24 model calls and 606 effective actions with zero execution errors/timeouts. A final request is cancelled by episode lifecycle, which is consistent with episode shutdown and does not itself establish a gameplay defect."]

Investigation steps:

- Retrieve asteroid_capitalist states.jsonl, decisions.jsonl, inputs.jsonl, model_requests.jsonl, model_responses.jsonl, macros.jsonl, and screenshots around 42–50 s, 127–171 s, 213–220 s, and 256–270 s.
- Correlate observations, requests, responses, proposals, input executions, and lifecycle events around evaluator score samples; inspect screenshots before and after each apparent reset.


Classification: `further_investigation`; priority: `low`.
Evidence: ["The supplied source excerpts identify recorded revision ada35286e6e4e5ccd00baf7e05a1cce1486700ad but mark source_tree_dirty=true and historical_patch_available=false.", "The excerpt at gca/gga_benchmark.py:926 shows capture occurs before the next decision boundary and logs missed ticks; it supports the recorded code path, but cannot prove the dirty working-tree version matched the excerpt at run time."]

Investigation steps:

- Recover the exact run environment archive, dirty diff, or source snapshot if one exists; compare it with the recorded revision before assigning implementation-level causes.


Classification: `gameplay_weakness_requires_investigation`; priority: `high`.
Evidence: ["Evaluator-only benchmark result in 20261201_1331/results.json", "Trace and screenshot references under episodes/*blarglike*"]

Investigation steps:

- Inspect early, middle and final evaluator score samples.
- Compare successful and unsuccessful action intervals and screenshots.
- Check whether the game was started, controls were effective and score transitions were observed.


Classification: `gameplay_weakness_requires_investigation`; priority: `high`.
Evidence: ["Evaluator-only benchmark result in 20261201_1331/results.json", "Trace and screenshot references under episodes/*off_line*"]

Investigation steps:

- Inspect early, middle and final evaluator score samples.
- Compare successful and unsuccessful action intervals and screenshots.
- Check whether the game was started, controls were effective and score transitions were observed.

