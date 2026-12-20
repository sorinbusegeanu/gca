# Strategic Prompt and Response Analysis

Run: `v2026-20261220_075828-gcastarter`  
Model: `qwen4-35b-a3b-compact` through the local Strata OpenAI-compatible endpoint  
Prompt: V2  
Games: Asteroid Capitalist and Off Line, 100 seconds each

## Summary

The run made six strategic HTTP requests. Four returned valid structured responses
and two Asteroid Capitalist requests failed with HTTP 502. All four retained
responses parsed and validated; there were no rejected scripts.

| Measure | Asteroid Capitalist | Off Line | Total |
|---|---:|---:|---:|
| HTTP requests | 3 | 3 | 6 |
| Valid responses | 1 | 3 | 4 |
| HTTP 502 failures | 2 | 0 | 2 |
| Successful response latency mean | 27.514 s | 23.293 s | 24.348 s |
| Successful response P50 | 27.514 s | 23.905 s | 24.097 s |
| Successful response P95 / max | 27.514 s | 24.289 s | 27.514 s |
| Provider prompt tokens, successful calls | 18,034 | 25,095 | 43,129 |
| Provider completion tokens, successful calls | 4,068 | 11,074 | 15,142 |
| Visible response characters | 3,282 | 7,299 | 10,581 |
| Visible response tokens, `o200k_base` proxy | 893 | 1,720 | 2,613 |

Provider usage is retained per episode, not per response. The two failed requests
have no retained usage figures. `o200k_base` is not the Qwen tokenizer; its counts
are a consistent estimate for visible text only. Screenshot input tokens are
included in provider prompt usage but not in the text-only proxy counts.

## Individual requests

Prompt length includes the system and user text. Each request attached 10
chronologically ordered screenshots. The source observations were at approximately
10, 40 and 70 seconds. Response text token counts below use the same tokenizer
proxy described above.

| Game / request | Source observation | Prompt chars | Prompt text token proxy | Response | Response chars | Response token proxy | Latency |
|---|---:|---:|---:|---|---:|---:|---:|
| Asteroid / 1 | 10 s | 21,295 | 6,443 | HTTP 502 | — | — | not retained |
| Asteroid / 2 | 40 s | 21,412 | 6,630 | HTTP 502 | — | — | not retained |
| Asteroid / 3 | 70 s | 21,407 | 6,613 | valid JSON | 3,282 | 893 | 27.514 s |
| Off Line / 1 | 10 s | 11,206 | 3,010 | valid JSON | 2,314 | 550 | 23.905 s |
| Off Line / 2 | 40 s | 14,745 | 3,872 | valid JSON | 2,289 | 529 | 24.289 s |
| Off Line / 3 | 70 s | 14,915 | 3,858 | valid JSON | 2,696 | 641 | 21.686 s |

Prompt growth is visible in Off Line: the catalogue grows from 28 to 31 scripts
and recent execution history from 34 to 42 records. Asteroid prompts remain about
21.4k characters with 131 catalogue entries and 31–32 history records.

## Output cap and reasoning

The CLI sets `gamescaling_max_tokens = 4096` for endpoint-backed runs, and the
structured HTTP client sends that value as `max_tokens`. The successful Asteroid
response used 4,068 completion tokens, only 28 below that cap. Off Line used
11,074 completion tokens over three successful responses, an average of 3,691
per call. These figures are much larger than the visible structured JSON (about
529–893 tokens by the proxy tokenizer). The endpoint is therefore accounting for
substantial generated tokens that are absent from the returned `message.content`,
consistent with hidden model reasoning. The retained response JSON is complete and
valid, so this run does not show visible JSON truncation.

The GCA request does not set `reasoning_effort`, `enable_thinking`, or a reasoning
budget. The trace records `reasoning_effort: null`. `GameScalingProposalClient`
has a `reasoning` property, but `run_structured()` does not include it in the HTTP
body. The effective reasoning mode is consequently controlled by Strata/model
defaults, not by an explicit GCA setting. The run demonstrates high completion
usage, but retained per-request telemetry does not include `finish_reason` or
usage; it cannot establish whether each call ended because of `length`.

## Response quality

### Asteroid Capitalist

The one successful response identifies the score objective, player, enemy ships,
projectiles and asteroid hazards. It notices the score stopped increasing and
connects fixed aim points with missed enemies. It proposes three executable
fire/movement variations and ten existing recommendations. The JSON is valid and
all three scripts registered, but the post-mortem shows none of the new scripts
was selected during the remaining run. Thus the useful diagnosis had no measured
gameplay effect. The fixed normalized targets and attribution of score changes to
specific firing intervals remain hypotheses from sparse snapshots.

Two earlier requests failed with HTTP 502, reducing useful strategic coverage to
one response. These failures are separate from token truncation.

### Off Line

The first two responses correctly infer that horizontal/diagonal movement pushes
the player off the scoring line and recommend idle or vertical-only behavior. The
new 400 ms vertical scripts and 600 ms idle script are simple and executable. The
second response's estimate that a 600 ms idle banks roughly three times the score
of a 200 ms idle is a duration-based extrapolation, not a measured per-script
result.

The third response correctly observes a persistent start/restart screen and
proposes a clean Space press followed by a settle interval. Its lifecycle diagnosis
is grounded in the supplied window, but the new recovery script was not selected
in this run. Across the three responses, the model recommends increasingly long
lists of existing scripts and repeats similar reasoning. The final retained report
shows four new scripts registered; three gameplay scripts were selected four
times each, while `restart-space-settle` was selected zero times.

## Recommendations

1. **Control model-side thinking first.** Add an explicit Strata-supported
   reasoning/thinking setting and test a disabled or low-budget mode. The visible
   JSON is compact, while provider completion usage is near the 4,096-token cap.
2. **Then reduce the generation cap.** After controlling hidden reasoning, lower
   `max_tokens` to a bounded range such as 768–1,024 and validate that complete
   JSON still returns. Lowering the cap alone may cut off reasoning before the
   structured answer is emitted.
3. **Bound the response schema.** Limit the number of new scripts and recommended
   IDs, and cap `findings` length. The current schema permits an unbounded number
   of new scripts and up to 200 steps per script.
4. **Shorten the findings contract.** Ask for a few evidence bullets, unresolved
   problem, and script objective. Avoid repeating the entire catalogue rationale
   in prose when recommendations already name the scripts.
5. **Retain per-request telemetry.** Record prompt/completion tokens, provider
   `finish_reason`, response character count and latency in each response event
   and debug answer file. This will distinguish hidden reasoning from truncation
   on the next run.
6. **Reduce request latency and failures.** Investigate the two Qwen4 HTTP 502s.
   Calls take about 22–28 seconds, so scheduled 10-second requests are skipped
   while one is pending; use compact multimodal context after the output issue is
   addressed.
7. **Measure proposal impact.** Track whether recommended/new scripts execute and
   whether score changes follow them. In this run the three Asteroid proposals
   had no execution opportunity, so their value remains untested.

## Evidence

- Raw prompt/answer dumps: `gcastarter_debug/` in this run directory.
- Per-episode provider aggregates: `episodes/*/trace_metrics.json`.
- Request status and timing: `episodes/*/trace.jsonl` and debug `events.jsonl`.
- Gameplay outcomes and script selections: `postmortem/postmortem.md`.
