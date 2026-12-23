# GCA Starter V3.3.32 — Strategic action consistency

## Evidence and hypothesis

In the V3.3.31 300-second Cavebots run, request
`514107b564d04c07af034a72653a2efa` included the controls, recent `can't dig here`
feedback, and an execution history. The model's findings proposed right-clicking
to move the Core, but the response generated three left-click dig scripts at
nearby coordinates. The scripts were accepted and entered arbitration. The trace
therefore confirms that the generated actions did not implement the strategy the
model described.

Hypothesis: explicitly requiring consistency between the prose strategy and
encoded input semantics, and discouraging coordinate-only variations of failed
controls without fresh target evidence, will reduce this failure pattern across
games.

## Change

The V3 strategic system prompt now requires generated script controls and action
semantics to match the described action. It tells the model not to create
near-coordinate variants using the same failed control unless a fresh screenshot
shows a new reachable target; when evidence cannot ground another script, it may
return none. Existing schema, action selection, CPU learning, lifecycle control,
and inference settings are unchanged.

## Validation

- Focused prompt and version registry tests: 2 passed.
- Baseline command: `.venv/bin/python tools/gcastarter.py --strategic-prompt v3 --qwen4 --reasoning off --max-scripts 10 --max-words 100 --llm-freq 10 --sample-freq 1 --duration 300 --debug --game cavebots`
- V3.3.31 baseline: raw 191; normalized 0.31833333333333336.
- V3.3.32 matched run: pending.

## Version

- GCA Starter version: `V3.3.32`
- Benchmark profile label: `V3.3.32-GCA-Starter`

## First matched run

V3.3.32 completed the supplied 300-second Cavebots command at raw 296 and
normalized 0.49333333333333335, versus the V3.3.31 single-game baseline raw 191
and normalized 0.31833333333333336 (+105 raw, +0.175 normalized). The run's
response 6 included both right-click movement scripts and left-click digging
scripts in line with its stated actions. Other responses continued to emit
left-click coordinate variants, so the prompt change did not eliminate the
behavior. Treat this result as promising, not established. A second matched
confirmation is pending.

## Confirmation run

A second exact run scored raw 179 / normalized 0.29833333333333334, below the
V3.3.31 baseline (191 / 0.31833333333333336). Its postmortem records repeated
digging despite `can't dig here` / `Unreachable block`, and the raw responses
still include many nearby left-click variants. Some responses encode right-click
movement consistently with their findings, but the behavior is not consistent.
Across two V3.3.32 runs, mean normalized score is 0.39583333333333335; one result
is above and one below the single baseline. Score improvement is not established.
A further identical run is in progress for a more useful estimate of variance.

## Three-run assessment

The third exact run scored raw 194 / normalized 0.3233333333333333. Across the
three V3.3.32 runs, mean raw is 223 and mean normalized is 0.3711111111111111,
compared with the one-run V3.3.31 baseline of raw 191 / 0.31833333333333336.
The mean is higher by 32 raw points / 0.0527778 normalized, but one baseline
sample and substantial within-version spread prevent a confident causal claim.
A V3.3.29 full-suite Cavebots result was 222 / 0.37, which is effectively the
same as this mean but is not a matched control. The change is retained
provisionally because it corrects a directly observed mismatch and has the
highest current three-run mean; score improvement remains unconfirmed. Recent
postmortems still show repetitive digs and no verified economy/defense loop.

## Iteration decision and remaining issue

The focused GCA Starter/version test run passed (106 tests). V3.3.32 remains
provisionally retained: its three-run mean exceeds the V3.3.31 single-run
baseline, but the spread (296, 179, 194) is large and does not establish causal
score improvement. Postmortems still show batches of similar interaction probes
and no verified economy/defense progress. This is the next optimization target.

## Final V3.3.32 sample summary

The third matched run scored raw 194 / normalized 0.3233333333333333. Three-run
mean was raw 223 / normalized 0.3711111111111111. Response review showed some
action-consistent movement/build controls but also continued repeated dig
variants. V3.3.32 is retained as the starting point for V3.3.33; this is not a
claim that its score gain is established.
