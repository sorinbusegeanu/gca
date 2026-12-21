# Start_Restart evaluation

Duration limit: 300s per game; opportunity target: 5.

| Game | Evaluated | Success rate | Mean duration | P95 duration | False activations |
|---|---:|---:|---:|---:|---:|
| Asteroid Capitalist | 0 | N/A | N/A | N/A | 0 |
| Blarglike: Ascend. Detonate. Bloom. | 0 | N/A | N/A | N/A | 0 |
| Cavebots | 1 | 0.0% | 3.40s | 3.40s | 0 |
| Off Line | 0 | N/A | N/A | N/A | 0 |

## Cavebots evidence

- start-restart-01: failure, 3.40s; reason: active transition without confirmed recovery input; screenshots: /home/zodrak/gca/data/experiments/v241-20261221_104252-gcastarter/start_restart_eval/v241-20261221_104252-gcastarter_r01_03_cavebots_game_episode/gga-1_cavebots_268.png -> /home/zodrak/gca/data/experiments/v241-20261221_104252-gcastarter/start_restart_eval/v241-20261221_104252-gcastarter_r01_03_cavebots_game_episode/gga-1_cavebots_336.png; recognition: 'Welcome to CaveBots! am *¥ Hover over things to get contextual hints. ad \\ Sf RO Bees Cie a. 4” ™ = Energy: a | (+1.0) Iron: 4) Stone: 4)' -> 'Welcome to CaveBots! = * Hover aver things to get contextual hints. Status: dig complete at ne AS trol bot [HP: 108%) oe Keeps your base safe Energy: 19 (+1.@) Iron: G Stone: 1'; attempts: []
