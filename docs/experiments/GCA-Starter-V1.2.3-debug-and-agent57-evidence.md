# GCA Starter V1.2.3 debug and Agent57 evidence

## Scope

Keep the restored V1.2.2 gameplay behavior and model selection while restoring
the later diagnostic features requested by the owner. The active Starter version
is V1.2.3 so historical V1.2.2 and V1.3/V1.4 benchmark identities remain intact.

## Restored diagnostics

- `--debug` asynchronously stores complete gameplay and score-reader prompts,
  raw responses, parse/validation outcomes, observation screenshots and
  correlation IDs in per-game `events.jsonl` timelines.
- The offline `python -m tools.gcastarter_analysis` analyzer summarizes score
  extraction quality, response validity/execution and score contribution.
- After gameplay, authoritative execution and evaluator events are imported into
  each timeline. The raw debug directory and `sysout.md` are copied to ABTI
  directly; no ZIP is created.
- Agent57 debug events expose action confirmation, score-delta attribution,
  recorded rewards, retained positive sequences, replay selection/fallback and
  UCB selection statistics.
- Response latency samples feed the existing final P99 summary. The official
  trace extractor retains GameScaling, Codex and historical Qwen event support.

Debug event collection and Agent57 trace details are optional and do not alter
the default CPU/model arbitration or Agent57 reward and selection calculations.
The UCB diagnostics are only assembled when `--debug` is enabled. Debug flush
completes at each episode boundary.

## Validation and performance status

Targeted writer, analyzer, publisher, Agent57 instrumentation, runner and
response-latency regressions pass. No gameplay benchmark was run, so V1.2.3
gameplay score is unvalidated. Historical result rows remain unchanged.
