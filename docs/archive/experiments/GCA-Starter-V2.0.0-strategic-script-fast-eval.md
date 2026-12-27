# GCA Starter V2.0.0 strategic script fast evaluation

**Run:** `gcastarter-20261219_165808`  
**Date:** 2026-12-19  
**Profile:** GCA Starter V2.0.0, GPT-6-Luna medium through Codex app-server  
**Protocol:** `--fasteval`, two games, 100 seconds per game, debug enabled

## Hypothesis and implementation

Periodic strategic analysis can steer the existing CPU explorer without pausing
its gameplay. CPU exploration runs during the initial 30 seconds. Every 30 seconds,
the strategic worker receives the preceding gameplay window and returns references
to existing scripts plus independently validated new scripts. A response replaces
the pending FIFO queue. CPU finishes its active script before taking queued scripts;
after the queue drains, the existing adaptive selector resumes. Each completed
script contributes to the existing CPU arm effectiveness statistics.

The executable JSON Schema is shared by script storage, the structured model
response, validation and execution. The runtime rejects unsupported game controls
and script steps combining scrolling with held inputs because the native GGA
interface cannot execute those inputs together. The implementation and queue
contract are in `agents/_gcastarter/strategic_scripts.py` and
`agents/gcastarter.py`.

## Results

| Game | Duration | Raw score | Normalized score | Model calls | Successful response latency (s) | Completed actions | Errors / decision timeouts |
|---|---:|---:|---:|---:|---|---:|---:|
| Asteroid Capitalist | 100 s | 550 | 0.095486 | 3 | 13.357734, 7.805194, 8.254463 | 239 | 0 / 0 |
| Off Line | 100 s | 36 | 0.046095 | 3 | 11.280101, 5.311456, 4.106782 | 210 | 0 / 0 |
| **Aggregate** | **200 s** | — | **0.070790** | **6** | **P95 13.357734** | **449** | **0 / 0** |

The P95 is nearest-rank over six successful structured model responses. Token usage
was unavailable from the Codex app-server response. The initial runner summary
printed P95 as N/A because the official-runtime latency extractor did not accept
the `strategic_scripts` request type; V2.0.1 corrects the extractor. The preserved
V2.0.0 result artifact contains the original trace and per-request latency samples.

Both games completed all three scheduled strategic request cycles. The debug
responses contain grounded gameplay or lifecycle recommendations; all returned
new scripts were either registered or explicitly validated, with no invalid new
scripts in this run. CPU execution continued during inference. The run produced no
execution errors or decision deadline timeouts.

## Interpretation and limits

This run demonstrates the end-to-end timing, asynchronous request, strict response
validation, queue replacement and CPU execution integration. It does not establish
that strategic recommendations improve score: there was no matched control run,
the two games are a subset of the official set, and each lasted 100 seconds. Do not
compare this aggregate to the standard four-game benchmark table. The standard
four-game, 300-second seed-67 benchmark has not validated V2 gameplay performance.

## Artifacts and tests

- Gameplay and raw trace: `data/experiments/GCA-Starter/V2.0.0/gcastarter-20261219_165808/`
- Debug request/response evidence: `.../gcastarter_debug/`
- Targeted V2 and adapter tests at implementation: 159 passed; focused V2 Starter
  tests: 56 passed.
- V2.0.1 follow-up regression covers strategic response latency inclusion and
  excludes failed/timeout responses from successful-response latency samples.
