# GGA Practice Benchmark Results

- Status: `complete`
- Agent: `hybrid`; hybrid model `gpt-6-luna` (medium)
- Duration per game: `30` seconds
- Runs / base seed: `1` / `67`
- Aggregate normalized score: `0.05` (0–1)
- Scoring coverage: `1/1`
- Scores use the official reference normalization, with local evaluator readers.

- Latency mean/p95 (screenshot ms; decision s; observation-to-action s): `0.044413` / `0.065333`; `0.007852` / `0.012649`; `0.251444` / `0.27273`
- Effective actions/s: `1.4`; execution errors / decision timeouts: `0` / `0`

- Hybrid proposals received / accepted / rejected: `0` / `0` / `0`
- CPU decisions influenced: `0`; background inference latency: `None` mean / `None` p95 seconds
- Missed decision boundaries: `0`; inference errors: `0`
- Immediate model overrides accepted / rejected: `0` / `0`
- Macros generated / accepted / completed / interrupted: 0 / 0 / 0 / 0 (horizon completions 0); macro control time: 0.0 s (0.0%)
- Macro duration mean/p95: None / None s; CPU fallback decisions/frequency: 147 / 98.7%
- Macro rejects / expirations / parse failures / execution failures: 0 / 0 / 0 / 0
- Strategic events / trigger counts: `{"action_loop": 3, "lifecycle_intervention_required": 1, "stagnation": 3}`; reflection events: `7`
- Event-to-request mean/p95: `None` / `None` s; event-to-intervention mean/p95: `None` / `None` s
- Strategy lifecycle events / assessments: `0` / `{}`; coaching-driven CPU selection or duration changes: `0`
- Context assembly mean/p95: `None` / `None` s; bounded text chars mean/p95: `None` / `None`
- Coaching response normalizations: `[]`
- V7.1 macro contract validation / compilation / acceptance / execution: 0/0 / 0/0 / 0/0 / 0/0; failure reasons `{}`

| Run | Game | Status | Raw score | Normalized | Calls | Screenshot ms mean/p95 | Decision s mean/p95 | O2A s mean/p95 | Actions/s | Score reader |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| F03-20261205-continuous-capture-r2_r01 | cavebots | complete | 30.0 | 0.05 | 0 | 0.044413 / 0.065333 | 0.007852 / 0.012649 | 0.251444 / 0.27273 | 1.4 | local Go/WASM evaluator: floor(creepBaseLevel / creepsEvolutionRate) |

## Real-time visual processing

| Run | Game | Capture FPS mean | Frame age mean (s) | Preprocess mean (s) | Max queue | Dropped frames |
|---|---|---:|---:|---:|---:|---:|
| F03-20261205-continuous-capture-r2_r01 | cavebots | 19.892245 | 0.044356 | 0.010133 | 0 | 0 |
- Artifact storage (lean): `12.056` MiB; categories `{"other": 5560, "recording": 0, "run_metadata": 526581, "screenshots": 10203157, "trace": 1906307}`; instrumentation enqueue `0.326125` ms/decision

