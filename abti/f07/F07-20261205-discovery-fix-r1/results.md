# GGA Practice Benchmark Results

- Status: `complete`
- Agent: `hybrid`; hybrid model `gpt-6-luna` (medium)
- Duration per game: `120` seconds
- Runs / base seed: `1` / `67`
- Aggregate normalized score: `0.19666666666666666` (0–1)
- Scoring coverage: `1/1`
- Scores use the official reference normalization, with local evaluator readers.

- Latency mean/p95 (screenshot ms; decision s; observation-to-action s): `0.033163` / `0.069066`; `0.010007` / `0.019204`; `0.241189` / `0.287511`
- Effective actions/s: `1.583333`; execution errors / decision timeouts: `0` / `0`

- Hybrid proposals received / accepted / rejected: `10` / `5` / `1`
- CPU decisions influenced: `105`; background inference latency: `10.062137` mean / `24.192329` p95 seconds
- Missed decision boundaries: `0`; inference errors: `0`
- Immediate model overrides accepted / rejected: `0` / `0`
- Macros generated / accepted / completed / interrupted: 5 / 0 / 0 / 0 (horizon completions 0); macro control time: 0.0 s (0.0%)
- Macro duration mean/p95: None / None s; CPU fallback decisions/frequency: 591 / 98.7%
- Macro rejects / expirations / parse failures / execution failures: 5 / 0 / 0 / 0
- Structured responses valid/parsed: 10/10 (100.0%); requests started / completed / cancelled / timed out: 10 / 10 / 0 / 0; persistent objective continuations: 8/8
- Per-ID telemetry reconciled: `False`
- V5 images/request mean/p95 (including current): 1.0 / 1.0; selected context text chars mean/p95: 11097.1 / 14119.0; temporal image bytes mean/p95: None / None
- Repeated visually unchanged action effects: 0 of 421 action-effect samples; unchanged effects: 303
- Strategic events / trigger counts: `{"action_loop": 12, "lifecycle_intervention_required": 2, "periodic_review": 3, "scene_change": 1, "stagnation": 13}`; reflection events: `31`
- Event-to-request mean/p95: `None` / `None` s; event-to-intervention mean/p95: `11.152351` / `19.193137` s
- Strategy lifecycle events / assessments: `10` / `{"stagnant": 5}`; coaching-driven CPU selection or duration changes: `106`
- Context assembly mean/p95: `0.048817` / `0.094754` s; bounded text chars mean/p95: `None` / `None`
- Coaching response normalizations: `[]`
- V7.1 macro contract validation / compilation / acceptance / execution: 5/5 / 0/5 / 0/5 / 0/0; failure reasons `{}`
- Native model actions proposed / accepted / rejected: 0 / 0 / 0; observed thinking responses: 0; request options: `{}`; raw responses: `[]`

| Run | Game | Status | Raw score | Normalized | Calls | Screenshot ms mean/p95 | Decision s mean/p95 | O2A s mean/p95 | Actions/s | Score reader |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| F07-20261205-discovery-fix-r1_r01 | cavebots | complete | 118.0 | 0.19666666666666666 | 10 | 0.033163 / 0.069066 | 0.010007 / 0.019204 | 0.241189 / 0.287511 | 1.583333 | local Go/WASM evaluator: floor(creepBaseLevel / creepsEvolutionRate) |

## Real-time visual processing

| Run | Game | Capture FPS mean | Frame age mean (s) | Preprocess mean (s) | Max queue | Dropped frames |
|---|---|---:|---:|---:|---:|---:|
| F07-20261205-discovery-fix-r1_r01 | cavebots | 19.98011 | 0.032945 | 0.010233 | 1 | 0 |
- Artifact storage (lean): `19.406` MiB; categories `{"other": 584, "recording": 0, "run_metadata": 2093150, "screenshots": 8731772, "trace": 9522781}`; instrumentation enqueue `0.46361` ms/decision

