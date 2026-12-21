# GCA Starter V2.4.5 — Restart dispatch and execution correlation

## Findings in V2.4.4

The 300-second trace `v244-20261221_123252-gcastarter` showed one missed later recovery in each game. The two failures did not share the same immediate blocker.

- **Asteroid Capitalist:** the Start_Restart tool identified the return screen, but the independent evaluation monitor ran a second synchronous Tesseract assessment inside the timed policy callback. OCR exceeded the 150 ms GGA decision budget (the retained Asteroid image took about 0.77 seconds in the evaluator path). The runtime marked the decision late; no recovery input was physically dispatched.
- **Off Line:** the initial Space action had native dispatch and completion evidence. On the observation where the action completed, Start_Restart's OCR assessment was still pending and the function returned before retaining the matching attempt ID. The runtime then cleared the completed action. Subsequent calls had no ID for the controller's pending attempt and returned `execution evidence belongs to another recovery action`; the evaluator recognized the title screen, but the controller never selected another action. The 60-second V2.4.5 diagnostic trace recorded that reason for 293 consecutive waits, with `native_execution_pending=false` after completion.

## Correction

The evaluation monitor now reuses the screenshot-only recognition already produced by the independent Start_Restart tool, while maintaining its own opportunity and execution state. This removes the duplicate blocking OCR call from the timed decision.

Start_Restart now retains terminal execution feedback when recognition is pending and applies it when OCR becomes available. It also keeps the original lifecycle-screen reference when the completion observation already provides the first active-screen confirmation. This prevents the expired runtime action ID from stranding recovery and allows the next fresh active observation to complete the transition.

No OCR recognition rules, thresholds, public controls or gameplay selection logic changed. Trace evidence was added for lifecycle wait reasons, native-pending state and attempt correlation.

## Validation

Focused command:

```bash
.venv/bin/pytest -q tests/test_gcastarter_eval_start_restart.py tests/test_gcastarter_start_restart.py tests/test_gcastarter_v2_scripts.py tests/test_version_registry.py
```

Result: **138 passed**. Regression tests cover a terminal action result arriving during pending asynchronous OCR and preservation of active-transition evidence.

## 300-second evaluation

The official runtime and `--eval-start-restart --debug --duration 300` were used, restricting the game list in-process to the two requested games:

```bash
.venv/bin/python -c 'import tools.gcastarter as g; g.OFFICIAL_GAME_ORDER = ("asteroid_capitalist", "off_line"); raise SystemExit(g.main(["--eval-start-restart", "--debug", "--duration", "300"]))'
```

Run: `data/experiments/v245-20261221_150422-gcastarter/`

| Game | Evaluated | Successful | Mean recovery time | P95 | False activations |
|---|---:|---:|---:|---:|---:|
| Asteroid Capitalist | 5 | 5/5 | 7.76s | 19.20s | 0 |
| Off Line | 5 | 5/5 | 1.00s | 1.00s | 0 |

In Asteroid Capitalist, the original missed restart screen was detected at 65.4 seconds, its click was physically verified, and active gameplay was confirmed at 66.8 seconds. In Off Line, the previously stuck return-to-title opportunity dispatched Space and was verified; subsequent start/restart opportunities also recovered successfully.

These results validate lifecycle recovery and dispatch for this run. They do not assess gameplay-score impact.
