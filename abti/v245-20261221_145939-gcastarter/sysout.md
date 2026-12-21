version=V2.4.5
15:59:41 starting Off Line
# Start_Restart evaluation

Duration limit: 60s per game; opportunity target: 5.

| Game | Evaluated | Success rate | Mean duration | P95 duration | False activations |
|---|---:|---:|---:|---:|---:|
| Off Line | 2 | 50.0% | 26.10s | 51.20s | 0 |

## Off Line evidence

- start-restart-01: success, 1.00s; reason: active transition after confirmed input; screenshots: /home/zodrak/gca/data/experiments/v245-20261221_145939-gcastarter/start_restart_eval/v245-20261221_145939-gcastarter_r01_01_off_line_game_episode/gga-1_off_line_8.png -> /home/zodrak/gca/data/experiments/v245-20261221_145939-gcastarter/start_restart_eval/v245-20261221_145939-gcastarter_r01_01_off_line_game_episode/gga-1_off_line_28.png; recognition: 'OFF LINE press space to start score: 0 Highscore: 0 Move around with Arrow Keys Your score is the amount of time you spend on the line Stay on the green line or else your health will drain Pick up the blue squares to increase your health Avoid the orange squares or else your health will drain very quickly' -> ''; attempts: [{"observation_id":"gga-1:off_line:8","screenshot_path":"/home/zodrak/gca/data/experiments/v245-20261221_145939-gcastarter/start_restart_eval/v245-20261221_145939-gcastarter_r01_01_off_line_game_episode/gga-1_off_line_8.png","elapsed_s":0.4,"action":{"keys":["Space"],"buttons":[],"wheel":0,"duration_ms":100},"attempt_id":"bcec75dcd90b4c8b8241f651657dd1d5","physical_execution_status":"completed","execution_record":{"script_id":"start-space","script_execution_id":"fbf1c790b97c43a2bdc22539f38efff5","step_index":0,"native_execution_ids":["0cceda707f804c5a8763d1a2e2528a39"],"requested_inputs":{"keys":["Space"],"mouse_buttons":[],"mouse_coordinate_space":"normalized","wheel":0},"confirmed_physical_inputs":{"keys":["Space"],"mouse_buttons":[],"mouse_coordinate_space":"pixels","wheel":0},"requested_duration_ms":100.0,"actual_duration_ms":100.0,"actual_hold_duration_ms":100.0,"requested_duration_frames":2,"actual_duration_frames":2,"actual_hold_duration_frames":2,"status":"completed","native_execution_pending":false,"confirmed":true}}]
- start-restart-02: failure, 51.20s; reason: episode ended before recovery was verified; screenshots: /home/zodrak/gca/data/experiments/v245-20261221_145939-gcastarter/start_restart_eval/v245-20261221_145939-gcastarter_r01_01_off_line_game_episode/gga-1_off_line_176.png -> not observed; recognition: 'OFF LINE press space to start Score: 46 Highscore: 46 Move around with Arrow Keys Your score is the amount of time you spend on the line Stay on the green line or else your health will drain Pick up the blue squares to ingrgfye,your health Avoid the orange squares 01 co “ ir health will drain very quickly' -> ''; attempts: []
