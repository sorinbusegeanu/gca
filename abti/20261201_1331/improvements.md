# Improvements

## IMP-20B0425AF8 — Inspect gca/gga_benchmark.py and implement a focused correction for F7-02; add a regression test that reproduces the evidence.

Priority: medium · Confidence: 0.5 · Effort: medium

Problem: Missed decision boundaries and scheduling gaps

Root cause hypothesis: Validate during implementation; deterministic evidence alone does not establish root cause.

Implementation: Inspect gca/gga_benchmark.py and implement a focused correction for F7-02; add a regression test that reproduces the evidence.

Files: gca/gga_benchmark.py

Tests: ["Add a synthetic trace regression test for F7-02.", "Run the focused benchmark and trace test suites."]

Experiment: Reanalyse the affected historical episode, then compare a controlled four-game run.

Acceptance: ["The reproduced F7-02 finding is resolved or accurately classified as insufficient evidence.", "No trace drops or benchmark scoring regressions."]

Codex instruction: Inspect gca/gga_benchmark.py; reproduce the cited behavior, implement only the proposed correction, add the required regression tests, and report the measured acceptance criteria.

Evidence: [{"check_id": "F7-02", "functional_category": "F7", "status": "WARNING", "severity": "medium", "affected_games": ["cavebots"], "affected_episodes": ["20261201_1331_r01_cavebots"], "occurrence_count": 10, "observed_value": "missed decision boundaries=5; missed decision boundaries=1", "expected_behaviour": "Missed decision boundaries and scheduling gaps is supported by trace evidence.", "timestamps": [1.4004427999989275, 20.000394890999814, 38.60071104999952, 62.600606680000055, 65.60114658999919, 80.60062305700012, 87.81896777699876, 95.20056357700014, 109.60299256500002, 276.80044391999945], "event_ids": ["3defabd1357d4bbdb0da9fe73d8c5fc5", "f95ed1c5b7454fea920e55a554f7663e", "94a50063b3aa4e3aadc523858fbdd3f2", "cda8d26d0a804669896094d90687bab9", "c30dd9f1d9534b63b51b26aa5d8d604f", "8d9d539737eb421e8ebd8d57359a7d68", "1d7799607dc9415fb14442baca98f4bf", "3da4c00311a749cc9cbc15fecb6ebeed", "d9185a9dd79b41b4acfec84d965bbdfc", "ea62012966cd4815ac771883a16231dd"], "artifact_references": ["episodes/20261201_1331_r01_cavebots/trace.jsonl"], "explanation": "missed decision boundaries=5; missed decision boundaries=1", "source_location": null, "finding_class": "statistical_anomaly"}]

## IMP-196ADAB04C — Inspect gca/gga_benchmark.py and implement a focused correction for F7-03; add a regression test that reproduces the evidence.

Priority: medium · Confidence: 0.5 · Effort: medium

Problem: Screenshot capture latency

Root cause hypothesis: Validate during implementation; deterministic evidence alone does not establish root cause.

Implementation: Inspect gca/gga_benchmark.py and implement a focused correction for F7-03; add a regression test that reproduces the evidence.

Files: gca/gga_benchmark.py

Tests: ["Add a synthetic trace regression test for F7-03.", "Run the focused benchmark and trace test suites."]

Experiment: Reanalyse the affected historical episode, then compare a controlled four-game run.

Acceptance: ["The reproduced F7-03 finding is resolved or accurately classified as insufficient evidence.", "No trace drops or benchmark scoring regressions."]

Codex instruction: Inspect gca/gga_benchmark.py; reproduce the cited behavior, implement only the proposed correction, add the required regression tests, and report the measured acceptance criteria.

Evidence: [{"check_id": "F7-03", "functional_category": "F7", "status": "WARNING", "severity": "medium", "affected_games": ["cavebots"], "affected_episodes": ["20261201_1331_r01_cavebots"], "occurrence_count": 2, "observed_value": "F7-03 latency 1.109s exceeds 0.500s", "expected_behaviour": "Screenshot capture latency is supported by trace evidence.", "timestamps": [1.31, 1.31], "event_ids": ["f41324d270c54efeb42e690494c60a41", "402eb658b54e4eb2aa0c85c71552b4bb"], "artifact_references": ["episodes/20261201_1331_r01_cavebots/trace.jsonl"], "explanation": "F7-03 latency 1.109s exceeds 0.500s", "source_location": null, "finding_class": "statistical_anomaly"}]

## IMP-8DD5AF6BF2 — Inspect catalog/models/ and harnesses/vlm/ and implement a focused correction for M-04; add a regression test that reproduces the evidence.

Priority: medium · Confidence: 0.5 · Effort: medium

Problem: Inference failures, retries and cancellations

Root cause hypothesis: Validate during implementation; deterministic evidence alone does not establish root cause.

Implementation: Inspect catalog/models/ and harnesses/vlm/ and implement a focused correction for M-04; add a regression test that reproduces the evidence.

Files: catalog/models/ and harnesses/vlm/

Tests: ["Add a synthetic trace regression test for M-04.", "Run the focused benchmark and trace test suites."]

Experiment: Reanalyse the affected historical episode, then compare a controlled four-game run.

Acceptance: ["The reproduced M-04 finding is resolved or accurately classified as insufficient evidence.", "No trace drops or benchmark scoring regressions."]

Codex instruction: Inspect catalog/models/ and harnesses/vlm/; reproduce the cited behavior, implement only the proposed correction, add the required regression tests, and report the measured acceptance criteria.

Evidence: [{"check_id": "M-04", "functional_category": "Model integration", "status": "WARNING", "severity": "medium", "affected_games": ["asteroid_capitalist"], "affected_episodes": ["20261201_1331_r01_asteroid_capitalist"], "occurrence_count": 2, "observed_value": "model inference lifecycle state=cancelled", "expected_behaviour": "Inference failures, retries and cancellations is supported by trace evidence.", "timestamps": [283.0835873819997, 300.5492648629988], "event_ids": ["265fbe7f8d364fd980a26568b5afb176", "6998fa9b70634157903eb44d05474701"], "artifact_references": ["episodes/20261201_1331_r01_asteroid_capitalist/trace.jsonl"], "explanation": "model inference lifecycle state=cancelled", "source_location": null, "finding_class": "correctness_violation"}, {"check_id": "M-04", "functional_category": "Model integration", "status": "WARNING", "severity": "medium", "affected_games": ["blarglike"], "affected_episodes": ["20261201_1331_r01_blarglike"], "occurrence_count": 2, "observed_value": "model inference lifecycle state=cancelled", "expected_behaviour": "Inference failures, retries and cancellations is supported by trace evidence.", "timestamps": [290.6832509390006, 300.440946181001], "event_ids": ["0522e1286e0b4a2eb7b2aafd8ff651c2", "d6fa53d0f16e4115925ca83778d88e6b"], "artifact_references": ["episodes/20261201_1331_r01_blarglike/trace.jsonl"], "explanation": "model inference lifecycle state=cancelled", "source_location": null, "finding_class": "correctness_violation"}, {"check_id": "M-04", "functional_category": "Model integration", "status": "WARNING", "severity": "medium", "affected_games": ["cavebots"], "affected_episodes": ["20261201_1331_r01_cavebots"], "occurrence_count": 2, "observed_value": "model inference lifecycle state=cancelled", "expected_behaviour": "Inference failures, retries and cancellations is supported by trace evidence.", "timestamps": [293.5377084869997, 300.31665301700014], "event_ids": ["299550e419b54edeb27bf4c6f9bd0b9d", "a0878c34ccf94b0e99928939926281f0"], "artifact_references": ["episodes/20261201_1331_r01_cavebots/trace.jsonl"], "explanation": "model inference lifecycle state=cancelled", "source_location": null, "finding_class": "correctness_violation"}, {"check_id": "M-04", "functional_category": "Model integration", "status": "WARNING", "severity": "medium", "affected_games": ["off_line"], "affected_episodes": ["20261201_1331_r01_off_line"], "occurrence_count": 2, "observed_value": "model inference lifecycle state=cancelled", "expected_behaviour": "Inference failures, retries and cancellations is supported by trace evidence.", "timestamps": [298.6374576070011, 300.3328178009997], "event_ids": ["1b865695704246cf9c73c94f62c23864", "dfb4c4cecf4d49aab6724cb0ca3565bc"], "artifact_references": ["episodes/20261201_1331_r01_off_line/trace.jsonl"], "explanation": "model inference lifecycle state=cancelled", "source_location": null, "finding_class": "correctness_violation"}]

## IMP-0D5B0CB7F4 — Cavebots repeatedly samples visually ineffective actions before establishing gameplay

Priority: review · Confidence: 0.91 · Effort: medium

Problem: Cavebots repeatedly samples visually ineffective actions before establishing gameplay

Root cause hypothesis: Investigate from cited evidence.

Implementation: Use game instructions and visual affordances to prioritize likely start/attack controls, then treat repeated no-change feedback as evidence to abandon an action family. Preserve the later successful behavior for comparison.

Files: 

Tests: []

Experiment: Compare against the compatible previous benchmark.

Acceptance: []

Codex instruction: Inspect ; reproduce the cited behavior, implement only the proposed correction, add the required regression tests, and report the measured acceptance criteria.

Evidence: ["Episode 20261201_1331_r01_cavebots, controller hybrid-cpu-explorer-async-vlm-v3: at 1.31s, decision event 402eb658b54e4eb2aa0c85c71552b4bb selects mouse_move to (800,675); screenshot observation_000000.png is referenced by observation event f41324d270c54efeb42e690494c60a41. The assessment reports zero visual change.", "Adjacent decisions at 1.46s, 1.66s, 1.87s and 2.10s try ArrowDown+ArrowLeft, ArrowLeft+ArrowUp, r, and ArrowDown. The first four actions have stagnant effects in the bounded package; recovery_count rises to 3. The r press completes, but no visible change is recorded.", "The evaluator first reports an active battle score of 18 at 24.778s (event 32353bc1ca63452983a8c97a9e7bc4b8); later scores rise to 196 by 195.849s. This establishes eventual progress, but the early action sequence itself is not evidenced as useful.", "Cavebots normalized score is 0.3267, up 0.1100 from the duration-compatible 300-second V7.1 reference. That improvement coexists with the initial ineffective-action interval."]

## IMP-AAA4ED2768 — Cavebots score resets after a high-scoring battle, with only partial recovery

Priority: review · Confidence: 0.95 · Effort: medium

Problem: Cavebots score resets after a high-scoring battle, with only partial recovery

Root cause hypothesis: Investigate from cited evidence.

Implementation: Detect battle transitions and score resets explicitly, preserve the prior battle's successful policy, and evaluate whether the restart/recovery sequence is intentional and score maximizing.

Files: 

Tests: []

Experiment: Compare against the compatible previous benchmark.

Acceptance: []

Codex instruction: Inspect ; reproduce the cited behavior, implement only the proposed correction, add the required regression tests, and report the measured acceptance criteria.

Evidence: ["In the cavebots evaluator trace, battle 1 progresses from score 18 at 24.778s to 189 at 195.849s; best reaches 196. Event f26b95aee35d436c9645b2f447c6dc77 records the 189 reading.", "At 220.377s, evaluator event 3756f82cebd547cdbf8bde882f5c1f82 reports battle_id 2 and current score 11 while best remains 196. Scores later rise to 35 at 244.78s and 59 at 269.175s, with no further new best in the provided events.", "The episode ends at raw score 196 and normalized score 0.3267. The score reset and battle ID change are confirmed; whether the transition was a death, defeat, or deliberate restart is not established by these evaluator readings alone.", "After 276.6s, input event 6e7e8a0424894855a7146aa0b1be53df records a keyup for e, and action event bcd30c39130d4b5f894196b1cd1bcce2 records completion of press_key e. The bounded evidence does not establish that this action caused recovery."]

## IMP-14A00B30F7 — Benchmark aggregate improves against the compatible V7.1 run, driven by cavebots and asteroid_capitalist

Priority: review · Confidence: 0.99 · Effort: medium

Problem: Benchmark aggregate improves against the compatible V7.1 run, driven by cavebots and asteroid_capitalist

Root cause hypothesis: Investigate from cited evidence.

Implementation: Retain the Cavebots and Asteroid Capitalist changes as candidates for follow-up, then repeat the fixed benchmark to test whether the gains persist while addressing the zero-score games.

Files: 

Tests: []

Experiment: Compare against the compatible previous benchmark.

Acceptance: []

Codex instruction: Inspect ; reproduce the cited behavior, implement only the proposed correction, add the required regression tests, and report the measured acceptance criteria.

Evidence: ["Current aggregate score is 0.118993 versus 0.078750 for the duration-compatible V7.1 300-second reference, a reported gain of 0.040243.", "Asteroid Capitalist rises from normalized 0.09722 to 0.14931 (+0.05208); Cavebots rises from 0.21667 to 0.32667 (+0.11000).", "Blarglike falls from 0.00111 to 0, and off_line remains 0. The overall improvement therefore does not indicate gains across all games.", "The V3 comparison is marked duration-incompatible and has large per-game differences; it should not be treated as a controlled version comparison."]

## IMP-9F9892054D — Blarglike receives nearly five actions per second but scores zero

Priority: review · Confidence: 0.88 · Effort: medium

Problem: Blarglike receives nearly five actions per second but scores zero

Root cause hypothesis: Investigate from cited evidence.

Implementation: Review the game instructions and visual state transitions, then test a small set of distinct key/action hypotheses and stop repeating actions that produce no measurable progress.

Files: 

Tests: []

Experiment: Compare against the compatible previous benchmark.

Acceptance: []

Codex instruction: Inspect ; reproduce the cited behavior, implement only the proposed correction, add the required regression tests, and report the measured acceptance criteria.

Evidence: ["The current Blarglike episode has raw score 1 and normalized score 0, with 1,498 effective actions (4.993/s), all press_key, and mean action duration 0.05s.", "Compared with the compatible V7.1 reference, the tiny positive normalized score 0.00111 falls to zero despite essentially the same repeated press_key pattern. The separate V3 comparison is duration-incompatible.", "No per-action decisions, screenshots, score progression, or game-specific request/response evidence for Blarglike are present in the supplied focused packages; the cause of the score is therefore unconfirmed."]

## IMP-F8A75DBC56 — Off_line remains at zero despite a large increase in input activity

Priority: review · Confidence: 0.83 · Effort: medium

Problem: Off_line remains at zero despite a large increase in input activity

Root cause hypothesis: Investigate from cited evidence.

Implementation: Check whether the set_keys sequence changes game state and whether the evaluator captures the intended objective. Use observed board changes to select and retain actions that advance it.

Files: 

Tests: []

Experiment: Compare against the compatible previous benchmark.

Acceptance: []

Codex instruction: Inspect ; reproduce the cited behavior, implement only the proposed correction, add the required regression tests, and report the measured acceptance criteria.

Evidence: ["The current off_line episode scores 0 and issues 1,228 set_keys actions (4.09/s); the compatible V7.1 reference also scores 0 but records 1,227 actions.", "The duration-incompatible V3 comparison reports a positive reference score of 0.07426 and only 254 set_keys actions, so it is not direct evidence of a regression under matched conditions.", "The supplied evidence contains no off_line event-level screenshots, key values, decisions, or score progression, so the effective strategy and reason for the zero score cannot be determined."]

## IMP-5F7D23AA0A — Strategic guidance and action-effect feedback do not demonstrably align with reward

Priority: review · Confidence: 0.94 · Effort: medium

Problem: Strategic guidance and action-effect feedback do not demonstrably align with reward

Root cause hypothesis: Investigate from cited evidence.

Implementation: Record accepted and rejected guidance with request/response and proposal correlations, the selected versus counterfactual action, subsequent visual/evaluator effects, and reward attribution. Keep score and reward definitions distinct.

Files: 

Tests: []

Experiment: Compare against the compatible previous benchmark.

Acceptance: []

Codex instruction: Inspect ; reproduce the cited behavior, implement only the proposed correction, add the required regression tests, and report the measured acceptance criteria.

Evidence: ["For all four current games, the summary reports zero reward samples and null reward mean; current strategy_events are empty.", "In the cavebots decisions included here, guidance_valid is false, guidance is null, guidance_influenced_cpu is false, and learned_penalty_effect.selection_changed is false. These events show no guidance influence in the inspected decisions.", "The run summary reports 98 model calls and 6,370,268 total tokens, while the hybrid configuration and strategy assessments are absent or empty. This does not prove guidance failed elsewhere, but the supplied telemetry cannot connect model advice, action effects, or reward to score changes."]

## IMP-85584AE70C — Score progression and strategy lifecycle coverage are incomplete in the benchmark summary

Priority: review · Confidence: 0.99 · Effort: medium

Problem: Score progression and strategy lifecycle coverage are incomplete in the benchmark summary

Root cause hypothesis: Investigate from cited evidence.

Implementation: Populate score progression from evaluator events and preserve correlation IDs through request, response, proposal, selection, input execution, state change and score updates. Report missing artifacts explicitly.

Files: 

Tests: []

Experiment: Compare against the compatible previous benchmark.

Acceptance: []

Codex instruction: Inspect ; reproduce the cited behavior, implement only the proposed correction, add the required regression tests, and report the measured acceptance criteria.

Evidence: ["The summary's score_progression arrays are empty for every game, although the cavebots focused package contains a sequence of evaluator scores and the asteroid focused package contains multiple score readings.", "Current strategy_events are empty for all games, and the available focused events provide no complete response text, screenshot sequence, or full lifecycle for proposals/macros/controllers.", "The evidence package supports a confirmed cavebots best score of 196 and an asteroid best score of 860, but does not supply enough event-level material to audit all score-stagnant intervals or repeated strategies in the other episodes."]

## IMP-B94D494FBA — Cavebots startup capture delay and scheduling gaps reduce early control opportunities

Priority: review · Confidence: 0.98 · Effort: medium

Problem: Cavebots startup capture delay and scheduling gaps reduce early control opportunities

Root cause hypothesis: Investigate from cited evidence.

Implementation: Investigate the first capture delay separately from steady-state capture and determine why boundaries are skipped. Preserve missed-boundary counts and capture timing in per-episode reports.

Files: 

Tests: []

Experiment: Compare against the compatible previous benchmark.

Acceptance: []

Codex instruction: Inspect ; reproduce the cited behavior, implement only the proposed correction, add the required regression tests, and report the measured acceptance criteria.

Evidence: ["At 1.31s in Cavebots, observation event f41324d270c54efeb42e690494c60a41 records screenshot_capture_latency_s of 1.109256s, above the supplied 0.500s warning threshold. The correlated decision event 402eb658b54e4eb2aa0c85c71552b4bb sees that observation and returns in 0.032078s.", "At 1.4004s, event 3defabd1357d4bbdb0da9fe73d8c5fc5 records five missed decision boundaries between ticks 1 and 7. The remaining supplied cavebots boundary events record further misses at 20.0004, 38.6007, 62.6006, 65.6011, 80.6006, 87.8190, 95.2006, 109.6030 and 276.8004s.", "Aggregate observation-to-action mean is 0.20091s (p95 0.20461s); the first screenshot capture is a clear outlier, while the provided benchmark summary reports zero execution errors and zero decision timeouts."]

## IMP-B001D7EFCD — Cavebots action completion can extend past the nominal 0.2-second trial horizon

Priority: review · Confidence: 0.9 · Effort: medium

Problem: Cavebots action completion can extend past the nominal 0.2-second trial horizon

Root cause hypothesis: Investigate from cited evidence.

Implementation: Compare action completion time with observation cadence and determine whether in-flight actions delay or overlap subsequent decisions. Record completion-latency distributions by action type.

Files: 

Tests: []

Experiment: Compare against the compatible previous benchmark.

Acceptance: []

Codex instruction: Inspect ; reproduce the cited behavior, implement only the proposed correction, add the required regression tests, and report the measured acceptance criteria.

Evidence: ["At 38.4529–38.7583s, execution fd7e8ac6d185415281910863da04af71:b0bf5b8e completes a right-button click_hold at (800,450) in 0.2340s, exceeding the 0.2s trial horizon recorded in the decision payload.", "At 276.6016–276.9070s, execution 8d74decfc6a14a15a854d1b7d9fceb35:2fc01f93 completes press_key e in 0.1905s. These are examples, not proof that all actions are late.", "Aggregate action dispatch latency is low (mean 0.00610s, p95 0.01886s); the measured concern is action completion/trial duration, not dispatch overhead."]

## IMP-C768E7962A — End-of-episode inference cancellations are not enough to establish lost gameplay work

Priority: review · Confidence: 0.86 · Effort: medium

Problem: End-of-episode inference cancellations are not enough to establish lost gameplay work

Root cause hypothesis: Investigate from cited evidence.

Implementation: Log cancellation reason, request age, deadline remaining, response state and whether cancellation was episode cleanup or interrupted decision work.

Files: 

Tests: []

Experiment: Compare against the compatible previous benchmark.

Acceptance: []

Codex instruction: Inspect ; reproduce the cited behavior, implement only the proposed correction, add the required regression tests, and report the measured acceptance criteria.

Evidence: ["M-04 flags two cancellation events per game near the episode boundary: at 283.0836 and 300.5493s for Asteroid Capitalist; 290.6833 and 300.4409s for Blarglike; 293.5377 and 300.3167s for Cavebots; and 298.6375 and 300.3328s for off_line.", "Each game records one cancelled inference in its lifecycle totals. The supplied adjacent lifecycle evidence does not include request IDs, cancellation reasons, response artifacts, or whether a useful response was discarded.", "Cancellation near an episode deadline may be expected cleanup; classify as an observability concern rather than a confirmed correctness defect."]

## IMP-7243B00FDC — Current macro and generated-controller telemetry does not demonstrate a usable controller path

Priority: review · Confidence: 0.91 · Effort: medium

Problem: Current macro and generated-controller telemetry does not demonstrate a usable controller path

Root cause hypothesis: Investigate from cited evidence.

Implementation: Report macro generation, compilation, acceptance, start, completion and rejection reasons with IDs. Separate a controller capability being enabled from evidence that it actually ran.

Files: 

Tests: []

Experiment: Compare against the compatible previous benchmark.

Acceptance: []

Codex instruction: Inspect ; reproduce the cited behavior, implement only the proposed correction, add the required regression tests, and report the measured acceptance criteria.

Evidence: ["The benchmark configuration has macro_execution enabled but controller_generation false.", "For current episodes, lifecycle totals show no macro lifecycle events; the supplied cavebots decisions have action_program, proposal_id, macro_id and generated_controller_id all null, with macro_runtime inactive.", "The compatible V7.1 comparison records macro lifecycle activity for Blarglike (17 generated, 15 compilation failures, 2 compiled and accepted) and off_line (28 generated, all 28 compilation failures). The current run has fewer model calls and no reported macro attempts, but no matched event-level evidence establishes why or whether this was beneficial."]

