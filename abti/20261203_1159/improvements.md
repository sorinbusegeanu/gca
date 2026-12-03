# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (1), INVESTIGATION (4)

**Counts by severity**

high (3), medium (3)

**Counts by target version**

Unresolved (1), V8.1 (4), V8.2 (1)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation and exhausted recovery

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games, especially Off Line

**Evidence**

The register records this issue as investigating and blocking progression, with latest prior observation 20261203_0704. The current run has no lifecycle samples because all episodes errored at 0.0 seconds; it neither confirms nor resolves the issue.

**Source**

Read-only inspection of `data/experiments/V8.2/20261203_1159/results.json`, episode traces and trace reports; the Off Line screenshot and trace in `data/experiments/V8.1d-run2/20261203_0818`; `harnesses/base.py`, `gca/gga_benchmark.py`, `harnesses/lifecycle.py`; and the V8.1 acceptance gate in `docs/roadmap.md`. No files were changed, tests were not run, and gameplay was not run.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

No. The V8.2 run has no lifecycle decisions: all four episodes failed before gameplay with `TypeError: HarnessObservation.__init__() got an unexpected keyword argument 'capture_timestamp_uncertain'`. Its traces contain only startup, scheduling, cleanup, and episode end. A prior valid run (V8.1d-run2) provides partial evidence: active gameplay was recognized in Asteroid Capitalist; under uncertainty, CPU decisions continued; recovery attempts were bounded. But Off Line’s saved observation 21 visibly shows gameplay while lifecycle recovery remained exhausted, so positive active evidence was not reliably confirmed. The run therefore does not demonstrate all three behaviors together across the relevant cases.

**Cause assessment**

The valid-run evidence points to a lifecycle confirmation gap: the Off Line gameplay frame did not produce an accepted active state, even after the start action. It does not establish why that evidence was missed. The current run’s separate pre-gameplay failure is recorded as a rejected constructor keyword, but the inspected `HarnessObservation` class currently defines that field. The dirty source tree and lack of a captured runtime traceback prevent reconciling that mismatch from saved evidence.

**Confidence**

High that the current run cannot answer the lifecycle question, and that Off Line active confirmation failed in the saved valid run. Medium on the lifecycle mechanism; low on the exact runtime cause of the constructor error.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "V8.1 explicitly requires lifecycle distinction from evidence, bounded recovery, and CPU play under uncertainty. Saved valid-run evidence confirms partial fallback and recovery bounds but shows Off Line gameplay remaining unconfirmed; the current run supplies no lifecycle evidence. The V8.1 gate remains unmet. This is a proposal only; the persistent register is unchanged.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The question’s premise is unmet: the current run never reached gameplay. The available valid run partially demonstrates the requested behaviors but does not confirm reliable active-state handling, especially in Off Line. The exact cause of the current constructor error cannot be isolated from the saved artifacts and inspected source.

**Proposed change**

First resolve the runtime/source mismatch so the benchmark reaches its first decision, capturing the loaded `HarnessObservation` signature and full exception context. Then ensure a fresh post-dispatch screenshot with positive active evidence is evaluated before startup recovery continues; transition to `active` and clear recovery ownership when confirmed. Preserve CPU decisions under uncertainty and enforce the existing recovery-attempt and ownership bounds.

**Regression test**

Not run. Use saved-frame replay or deterministic fixtures for active and uncertain cases, then a valid gameplay run to verify trace transitions, recovery attempts, ownership duration, and CPU selections. No new gameplay was initiated during this investigation.

**Acceptance criteria**

On a valid run, positive active evidence must produce `active` on the next lifecycle evaluation; uncertainty must permit ordinary CPU decisions without lifecycle suppression; and recovery must remain bounded (no more than three attempts per unchanged evidence key, with ownership released within five seconds). Confirm all three in trace evidence, including Off Line, Cavebots, and Blarglike, before closing the blocker.

### V81-06 — Recognized rejection cues do not yield penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

The register records this issue as investigating and blocking progression, with latest prior observation 20261203_0704. The current run has no rejection or dispatch evidence, so it provides no fresh confirmation or resolution.

**Source**

Current-run issue evidence supplied in the request; prior investigation at `data/experiments/V8.1b/20261203_0704/abti/staged-investigation/issues/V81-06.json`; implementation in `harnesses/hybrid.py` rejection attribution/penalty emission and `harnesses/cpu/adaptive_explorer.py` penalty selection; V8.1 acceptance in `docs/roadmap.md`.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The current V8.2 run has zero Cavebots decisions and zero rejection cues, so it contains no fresh onset sequence. The prior V8.1b run at 20261203_0704 also recorded no eligible rejection onset. Earlier offline replay evidence, retained in that run’s V81-06 investigation, reports an onset between observations 1035 and 1036, unique attribution to a left-click dispatch, a 0.8 penalty on the matching candidate, no penalty on unrelated candidates, and no duplicate attribution while the cue persisted. That replay does not establish the normal runtime chain through the next CPU selection.

**Cause assessment**

The prior identity mismatch between recorded `click` hints and runtime `click_hold` dispatches is addressed by canonical action identity. The implementation attributes a cue only when the union of eligible preceding physical dispatches is unique, applies penalties by scene/action/target, and exposes whether penalties changed selection. However, no fresh runtime evidence confirms the full cue-to-penalty-to-next-selection behavior, and possible causes beyond the identity mismatch remain unconfirmed.

**Confidence**

High that no fresh confirmation is available and that the offline replay supports target-specific suppression; low that runtime effectiveness is established.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F4", "F8", "F9"], "justification": "The authoritative roadmap names V8.1 rejection effectiveness as a progression blocker. Offline replay supports the correction but does not meet runtime acceptance; the current run has no eligible onset. No supported roadmap association authorizes reassignment.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

No fresh rejection onset or next-selection effect was observed, so the runtime chain and the remaining possible causes of historical misses cannot be confirmed. Classification is an investigation proposal and does not change the persistent issue register.

**Proposed change**

Retain canonical `click`/`click_hold` identity by scene, button and target region; preserve unique-dispatch attribution and avoid penalties for ambiguous cues. In a fresh runtime onset, correlate the cue observation, physical dispatch, applied penalty and next eligible CPU selection in trace records.

**Regression test**

No tests or gameplay were run. The investigation was read-only. The current run and prior 20261203_0704 run lack qualifying onset evidence; existing offline replay is partial evidence only.

**Acceptance criteria**

On a fresh Cavebots cue onset, trace exactly one onset and one uniquely supported preceding physical dispatch; verify one initial 0.8 penalty for the matching same-scene, same-button, same-target candidate, with zero rejection penalty on unrelated target/button/keyboard candidates. Verify a persistent cue produces no second attribution and that the penalized candidate loses the next eligible CPU selection under the same candidate state with rejection feedback disabled as the counterfactual. Correlate these events in runtime trace and ABTI evidence.

## Optimization opportunities

No issues recorded.

## Required investigations

### B-02 — Benchmark did not complete: all four episodes errored before gameplay

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

Run 20261203_1159 scored 0/4; each episode lasted 0.0 seconds, recorded one execution error, zero actions and zero model calls. ABTI check B-02 failed. No trace or error details identify the cause.

**Source**

`data/experiments/V8.2/20261203_1159/results.json`; all four episode `trace.jsonl` files and trace reports; Cavebots `observations/observation_000000.png`; `gca/gga_benchmark.py` observation construction; `harnesses/base.py` dataclass; recorded source revision inspected with `git show`.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

`results.json` records the same error for all four games: `TypeError: HarnessObservation.__init__() got an unexpected keyword argument 'capture_timestamp_uncertain'`. Each episode trace shows startup, evaluator sampling, one scheduled decision, cleanup, then episode end; no action or model request follows. The first Cavebots screenshot shows a loaded game at its menu, so the failure occurred after launch and screenshot capture. The artifact’s recorded source revision `c92c8da` has neither the new constructor field nor the new call argument; the current dirty source has both. The exact runtime import state is not recorded.

**Cause assessment**

A runtime source mismatch: the benchmark caller supplied `capture_timestamp_uncertain`, but the `HarnessObservation` class actually loaded by the process did not accept it. This shared constructor incompatibility caused all four episodes to fail at their first observation, before gameplay. Evidence confirms the mismatch at runtime; whether it came from stale imports or another source/version mismatch cannot be determined from the artifacts.

**Confidence**

High that the same constructor mismatch caused all four failures; medium on the precise reason the running process loaded the incompatible class.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F8"], "justification": "A shared runtime interface defect prevents the benchmark from reaching gameplay and blocks progression. The authoritative roadmap assigns no specific milestone to this startup defect, so the association remains Unresolved; V8.2 is the current-version correction target.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The result artifact proves the runtime constructor rejected the keyword, while current dirty source contains that keyword in both caller and dataclass. The recorded revision predates both changes, but artifacts do not capture the exact imported module path or process state, so the specific source-loading mechanism remains unconfirmed. No persistent register or source files were changed.

**Proposed change**

Ensure the benchmark caller and the `HarnessObservation` definition come from the same runtime source version. Add the field to the actual loaded dataclass, or stop passing it if that metadata is not supported; restart the benchmark process after aligning the sources. Record the loaded module path/version in benchmark diagnostics to make future source mismatches identifiable.

**Regression test**

Acceptance validation: run the standard four-game V8.2 benchmark and confirm all four episodes reach completion with evaluator scores, zero execution errors, and at least one successful high-level action per episode. Confirm the loaded `HarnessObservation` signature accepts every keyword passed at construction. No validation run was performed during this read-only investigation.

**Acceptance criteria**

All four episodes complete and receive evaluator scores; no constructor exception or execution error occurs; each episode records successful gameplay actions. The constructor signature and caller keyword set agree in the running process.

### V8.2-validation — Objective-aligned reward extraction lacks gameplay validation

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F1, F8, F9

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

The register says V8.2 reward extraction is implemented but has no gameplay benchmark or demonstrated score improvement. This run is labelled V8.2 but all episodes errored before gameplay; V82-02 through V82-10 lack evidence, and V82-01 reports 0/0 valid objective-linked indicator discoveries.

**Source**

Read-only inspection of `data/experiments/V8.2/20261203_1159/results.md`, `results.json`, `config.json`, episode traces/reports and ABTI check evidence; matched configuration records under `data/experiments/V8.1b/20261202_1214/`; `harnesses/rewards.py`; `docs/roadmap.md` V8.2 acceptance.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**



**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The run is not a completed V8.2 validation cohort. Its results report `partial`, 0/4 scored games, four execution errors, zero decisions and zero model calls. Each episode trace contains only start, evaluator sample, one scheduling event, input cleanup and end; none contains a reward or indicator event. ABTI V82-01 reports 0/0 discoveries and V82-02–V82-05 have no eligible evidence. Configuration records seed 67, four 300-second games, GPT-6-Luna medium and objective reward mode `coach`, but uses the V8.1 hybrid profile. The saved V8.1b reference matches the game set, duration, seed, model and coaching contract; it does not establish reward extraction performance. Roadmap V8.2 acceptance requires labelled extraction accuracy, valid dispatch attribution, measurable CPU-estimate influence without duplicate credit, and a matched repeated benchmark for any gameplay-improvement claim.

**Cause assessment**

Validation is unconfirmed because all episodes failed before gameplay decisions and reward extraction. The artifacts do not expose enough failure detail to determine why execution failed. The V8.2 label and enabled coaching mode do not demonstrate that reward extraction operated.

**Confidence**

High that this run provides no V8.2 gameplay or ABTI validation. Low on the underlying benchmark execution failure cause, which cannot be identified from the available traces.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The authoritative roadmap associates objective-aligned reward extraction and its acceptance directly with V8.2. This run contributes no gameplay validation because it terminated before decisions or reward evidence; the V8.2 gate remains unverified. This is a proposed classification only and does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "medium", "target_version": "V8.2"}

**Remaining uncertainties**

The specific cause of the four execution errors is unavailable in the inspected trace records. Consequently, whether a completed matched V8.2 cohort can pass the extraction and ABTI acceptance remains unanswered.

**Proposed change**

Resolve and document the benchmark execution failure, then run a completed V8.2 cohort with the V8.2 reward capabilities actually enabled, preserving the stated four-game, 300-second, seed-67 protocol. Correlate indicator discovery and measurements, temporal reward events, physical dispatch attribution, CPU estimate updates and ABTI V82-01–V82-10 evidence. Compare against the matched V8.1b reference; do not infer a score gain from extraction evidence alone.

**Regression test**

No gameplay, tests, or file modifications were performed. Existing artifacts were inspected read-only. The current run cannot answer whether a completed matched cohort validates extraction or ABTI checks.

**Acceptance criteria**

A completed four-game V8.2 cohort must have finite evaluator scores for all four episodes and eligible records for the ABTI reward checks. Labelled screenshot/action fixtures must report extraction precision, recall and calibration; scene resets and uncertainty must be handled; attributed reward events must reference observed physical dispatches; objective rewards must measurably affect applicable CPU estimates with zero duplicate credit; ABTI offline alignment must use evaluator values only after gameplay. Use matched repetitions against V8.1b to claim gameplay improvement, with the same games, duration, seed policy, model and scoring protocol.

### V81-02 — Decision boundary overruns (includes V81-04)

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots, Asteroid Capitalist

**Evidence**

The register records prior missed boundaries and unresolved attribution. Current run has no decision or latency samples, so it cannot update this finding.

**Source**

Issue register; current run latency metrics

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Attribution for previously skipped decision boundaries was unresolved in the register; this run supplies no timing evidence.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V81-03 — Score regressions

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Cavebots

**Evidence**

The register records prior score drops against V8.0-corrected and requires matched trace intervals to explain them. This run has no scores, so it cannot confirm, compare, or explain a regression.

**Source**

Issue register; current benchmark scores and coverage

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The prior behavioral cause was not established; current run provides no gameplay evidence to investigate it.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable
