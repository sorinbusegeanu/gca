# Benchmark Report

```json
{
  "status": "complete",
  "aggregate_score": 0.118993,
  "scoring_coverage": null,
  "aggregate_metrics": {
    "scoring_coverage": {
      "scored": 4,
      "total": 4
    },
    "latency_s": {
      "screenshot_capture_latency_s": {
        "count": 5982,
        "mean": 0.075247,
        "p95": 0.126619
      },
      "decision_latency_s": {
        "count": 5982,
        "mean": 0.030758,
        "p95": 0.043452
      },
      "observation_to_action_latency_s": {
        "count": 3796,
        "mean": 0.20091,
        "p95": 0.204605
      },
      "action_dispatch_latency_s": {
        "count": 5226,
        "mean": 0.006101,
        "p95": 0.018864
      }
    },
    "effective_actions": 3796,
    "effective_actions_per_s": 3.163333,
    "model_calls": 98,
    "tokens": {
      "prompt_tokens": 6330417,
      "completion_tokens": 39851,
      "total_tokens": 6370268
    },
    "execution_errors": 0,
    "decision_timeouts": 0,
    "unscored_episodes": 0,
    "episodes": 4,
    "duration_s": 1200.0
  },
  "config": {
    "suite": "GGA public practice",
    "run_id": "20261201_1331",
    "games": [
      "asteroid_capitalist",
      "blarglike",
      "cavebots",
      "off_line"
    ],
    "duration_s_per_game": 300.0,
    "runs": 1,
    "seed": 67,
    "agent": "hybrid",
    "model": "gpt-6-luna",
    "backend": "codex_cli",
    "hybrid_config": null,
    "hybrid_response_mode": "strategic",
    "reasoning_effort": "medium",
    "model_thinking": "medium",
    "model_profile_path": "/home/zodrak/gca/.cache/model_profiles/gpt-6-luna-medium-hybrid.yaml",
    "model_endpoint": null,
    "benchmark_version": "V7.1",
    "source_revision": "ada35286e6e4e5ccd00baf7e05a1cce1486700ad",
    "enabled_capabilities": {
      "agent": "hybrid",
      "hybrid_config": null,
      "v51_features": {
        "temporal_memory": true,
        "strategic_context": true,
        "action_effect_adaptation": true,
        "strategic_guidance": true,
        "macro_execution": true
      },
      "controller_generation": false,
      "macro_execution": true,
      "strategic_response_mode": "strategic"
    },
    "headless": true
  },
  "games": {
    "asteroid_capitalist": {
      "game_id": "asteroid_capitalist",
      "status": "complete",
      "raw_score": 860.0,
      "normalized_score": 0.14930555555555555,
      "duration_s": 300.0,
      "seed": 2269923616,
      "model_calls": 24,
      "effective_actions": 606,
      "effective_actions_per_s": 2.02,
      "execution_errors": 0,
      "decision_timeouts": 0,
      "latency_s": {
        "observation_mean": 0.07739,
        "observation_p95": 0.096644,
        "inference_mean": 0.039906,
        "inference_p95": 0.0434,
        "decision_mean": 0.039906,
        "decision_p95": 0.0434,
        "observation_to_action_mean": 0.200491,
        "observation_to_action_p95": 0.213935,
        "action_mean": 0.00844,
        "action_p95": 0.021658,
        "strategic_inference_mean": 12.156892,
        "strategic_inference_p95": 16.121981
      },
      "hybrid": {
        "strategy_assessments": {},
        "inference_errors": []
      }
    },
    "blarglike": {
      "game_id": "blarglike",
      "status": "complete",
      "raw_score": 1.0,
      "normalized_score": 0.0,
      "duration_s": 300.0,
      "seed": 3331250778,
      "model_calls": 26,
      "effective_actions": 1498,
      "effective_actions_per_s": 4.993333,
      "execution_errors": 0,
      "decision_timeouts": 0,
      "latency_s": {
        "observation_mean": 0.071212,
        "observation_p95": 0.084138,
        "inference_mean": 0.033437,
        "inference_p95": 0.036203,
        "decision_mean": 0.033437,
        "decision_p95": 0.036203,
        "observation_to_action_mean": 0.200325,
        "observation_to_action_p95": 0.201369,
        "action_mean": 0.006983,
        "action_p95": 0.018406,
        "strategic_inference_mean": 11.487565,
        "strategic_inference_p95": 15.066458
      },
      "hybrid": {
        "strategy_assessments": {},
        "inference_errors": []
      }
    },
    "cavebots": {
      "game_id": "cavebots",
      "status": "complete",
      "raw_score": 196.0,
      "normalized_score": 0.32666666666666666,
      "duration_s": 300.0,
      "seed": 899627703,
      "model_calls": 19,
      "effective_actions": 465,
      "effective_actions_per_s": 1.55,
      "execution_errors": 0,
      "decision_timeouts": 0,
      "latency_s": {
        "observation_mean": 0.115884,
        "observation_p95": 0.137236,
        "inference_mean": 0.040576,
        "inference_p95": 0.045153,
        "decision_mean": 0.040576,
        "decision_p95": 0.045153,
        "observation_to_action_mean": 0.20496,
        "observation_to_action_p95": 0.217361,
        "action_mean": 0.00775,
        "action_p95": 0.01829,
        "strategic_inference_mean": 16.102863,
        "strategic_inference_p95": 26.693335
      },
      "hybrid": {
        "strategy_assessments": {},
        "inference_errors": []
      }
    },
    "off_line": {
      "game_id": "off_line",
      "status": "complete",
      "raw_score": 0.0,
      "normalized_score": 0.0,
      "duration_s": 300.0,
      "seed": 4017878977,
      "model_calls": 29,
      "effective_actions": 1227,
      "effective_actions_per_s": 4.09,
      "execution_errors": 0,
      "decision_timeouts": 0,
      "latency_s": {
        "observation_mean": 0.03688,
        "observation_p95": 0.043723,
        "inference_mean": 0.009206,
        "inference_p95": 0.010186,
        "decision_mean": 0.009206,
        "decision_p95": 0.010186,
        "observation_to_action_mean": 0.200297,
        "observation_to_action_p95": 0.201826,
        "action_mean": 0.000923,
        "action_p95": 0.001566,
        "strategic_inference_mean": 10.553697,
        "strategic_inference_p95": 14.122955
      },
      "hybrid": {
        "strategy_assessments": {},
        "inference_errors": []
      }
    }
  }
}
```

## Comparisons

```json
[
  {
    "reference": "/home/zodrak/gca/data/experiments/V7-300s/abti-300s",
    "compatible_duration": true,
    "aggregate_score": 0.07875,
    "aggregate_delta": 0.040243,
    "behaviour_by_game": {
      "cavebots": {
        "current": {
          "source_episode": "episodes/20261201_1331_r01_cavebots",
          "score_progression": [],
          "action_distribution": {
            "mouse_move": 125,
            "set_keys": 241,
            "press_key": 96,
            "click_hold": 716
          },
          "action_duration_mean_s": 0.18226600985221675,
          "dispatched_input_events": {
            "mouse_move": 125,
            "set_keys": 390,
            "keyup": 390,
            "press_key": 192,
            "click_hold": 2145
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 3242
          },
          "strategy_events": {},
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 19,
            "model.inference_lifecycle:submitted": 19,
            "model.inference_lifecycle:completed": 17,
            "model.inference_lifecycle:parsing_failed": 1,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        },
        "reference": {
          "source_episode": "episodes/abti-300s_r01_cavebots",
          "score_progression": [],
          "action_distribution": {
            "mouse_move": 238,
            "set_keys": 106,
            "press_key": 338,
            "click_hold": 633
          },
          "action_duration_mean_s": 0.1477857878475798,
          "dispatched_input_events": {
            "mouse_move": 238,
            "set_keys": 168,
            "keyup": 168,
            "press_key": 676,
            "click_hold": 1899
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 3149
          },
          "strategy_events": {
            "episode_start": 1,
            "stagnation": 32,
            "scene_change": 5,
            "active": 21,
            "action_loop": 27,
            "ineffective": 20,
            "periodic_review": 4,
            "superseded": 1
          },
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 25,
            "model.inference_lifecycle:submitted": 25,
            "model.inference_lifecycle:completed": 24,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        }
      },
      "asteroid_capitalist": {
        "current": {
          "source_episode": "episodes/20261201_1331_r01_asteroid_capitalist",
          "score_progression": [],
          "action_distribution": {
            "click_hold": 716,
            "set_keys": 119,
            "click": 305,
            "press_key": 113,
            "mouse_move": 69
          },
          "action_duration_mean_s": 0.1795536791314837,
          "dispatched_input_events": {
            "click_hold": 2145,
            "set_keys": 131,
            "keyup": 131,
            "click": 915,
            "press_key": 226,
            "mouse_move": 69
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 3617
          },
          "strategy_events": {},
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 24,
            "model.inference_lifecycle:submitted": 24,
            "model.inference_lifecycle:completed": 23,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        },
        "reference": {
          "source_episode": "episodes/abti-300s_r01_asteroid_capitalist",
          "score_progression": [],
          "action_distribution": {
            "click_hold": 482,
            "set_keys": 213,
            "click": 340,
            "press_key": 97,
            "mouse_move": 216
          },
          "action_duration_mean_s": 0.17487046632124353,
          "dispatched_input_events": {
            "click_hold": 1443,
            "set_keys": 297,
            "keyup": 297,
            "click": 1020,
            "press_key": 194,
            "mouse_move": 216
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 3467
          },
          "strategy_events": {
            "episode_start": 1,
            "scene_change": 1,
            "stagnation": 24,
            "action_loop": 27,
            "active": 24,
            "superseded": 2,
            "ineffective": 21,
            "periodic_review": 4
          },
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 26,
            "model.inference_lifecycle:submitted": 26,
            "model.inference_lifecycle:completed": 25,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        }
      },
      "blarglike": {
        "current": {
          "source_episode": "episodes/20261201_1331_r01_blarglike",
          "score_progression": [],
          "action_distribution": {
            "press_key": 1499
          },
          "action_duration_mean_s": 0.05,
          "dispatched_input_events": {
            "press_key": 2996
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 2996
          },
          "strategy_events": {},
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 26,
            "model.inference_lifecycle:submitted": 26,
            "model.inference_lifecycle:completed": 24,
            "model.inference_lifecycle:parsing_failed": 1,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        },
        "reference": {
          "source_episode": "episodes/abti-300s_r01_blarglike",
          "score_progression": [],
          "action_distribution": {
            "press_key": 1499
          },
          "action_duration_mean_s": 0.05,
          "dispatched_input_events": {
            "press_key": 2996
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 2996
          },
          "strategy_events": {
            "episode_start": 1,
            "action_loop": 30,
            "stagnation": 30,
            "active": 22,
            "ineffective": 22,
            "periodic_review": 4
          },
          "controller_macro_lifecycle": {
            "macro.lifecycle:started": 2,
            "macro.lifecycle:completed": 4,
            "model.inference_lifecycle:scheduled": 29,
            "model.inference_lifecycle:submitted": 29,
            "model.inference_lifecycle:completed": 22,
            "model.inference_lifecycle:parsing_failed": 6,
            "model.inference_lifecycle:cancelled": 1,
            "macro.lifecycle:generated": 17,
            "macro.lifecycle:compiled": 2,
            "macro.lifecycle:accepted": 2,
            "macro.lifecycle:compilation_failed": 15
          },
          "reward_samples": 0,
          "reward_mean": null
        }
      },
      "off_line": {
        "current": {
          "source_episode": "episodes/20261201_1331_r01_off_line",
          "score_progression": [],
          "action_distribution": {
            "set_keys": 1228
          },
          "action_duration_mean_s": null,
          "dispatched_input_events": {
            "set_keys": 1968,
            "keyup": 1968
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 3936
          },
          "strategy_events": {},
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 29,
            "model.inference_lifecycle:submitted": 29,
            "model.inference_lifecycle:completed": 28,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        },
        "reference": {
          "source_episode": "episodes/abti-300s_r01_off_line",
          "score_progression": [],
          "action_distribution": {
            "set_keys": 1227
          },
          "action_duration_mean_s": null,
          "dispatched_input_events": {
            "set_keys": 1968,
            "keyup": 1968
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 3936
          },
          "strategy_events": {
            "episode_start": 1,
            "stagnation": 30,
            "active": 29,
            "ineffective": 29,
            "action_loop": 13,
            "periodic_review": 4
          },
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 30,
            "model.inference_lifecycle:submitted": 30,
            "model.inference_lifecycle:completed": 29,
            "model.inference_lifecycle:cancelled": 1,
            "macro.lifecycle:generated": 28,
            "macro.lifecycle:compilation_failed": 28
          },
          "reward_samples": 0,
          "reward_mean": null
        }
      }
    },
    "games": {
      "asteroid_capitalist": {
        "current": 0.14930555555555555,
        "reference": 0.09722222222222222,
        "delta": 0.05208333333333333
      },
      "blarglike": {
        "current": 0.0,
        "reference": 0.0011098779134295228,
        "delta": -0.0011098779134295228
      },
      "cavebots": {
        "current": 0.32666666666666666,
        "reference": 0.21666666666666667,
        "delta": 0.10999999999999999
      },
      "off_line": {
        "current": 0.0,
        "reference": 0.0,
        "delta": 0.0
      }
    }
  },
  {
    "reference": "/home/zodrak/gca/data/experiments/V7/20261130T190425Z",
    "compatible_duration": false,
    "aggregate_score": 0.089392,
    "aggregate_delta": 0.029601000000000002,
    "behaviour_by_game": {
      "cavebots": {
        "current": {
          "source_episode": "episodes/20261201_1331_r01_cavebots",
          "score_progression": [],
          "action_distribution": {
            "mouse_move": 125,
            "set_keys": 241,
            "press_key": 96,
            "click_hold": 716
          },
          "action_duration_mean_s": 0.18226600985221675,
          "dispatched_input_events": {
            "mouse_move": 125,
            "set_keys": 390,
            "keyup": 390,
            "press_key": 192,
            "click_hold": 2145
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 3242
          },
          "strategy_events": {},
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 19,
            "model.inference_lifecycle:submitted": 19,
            "model.inference_lifecycle:completed": 17,
            "model.inference_lifecycle:parsing_failed": 1,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        },
        "reference": {
          "source_episode": "episodes/20261130T190425Z_r01_cavebots",
          "score_progression": [],
          "action_distribution": {
            "mouse_move": 322,
            "set_keys": 431,
            "press_key": 258,
            "click_hold": 1049
          },
          "action_duration_mean_s": 0.1703902065799541,
          "dispatched_input_events": {
            "mouse_move": 322,
            "set_keys": 668,
            "keyup": 668,
            "press_key": 516,
            "click_hold": 3144
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 5318
          },
          "strategy_events": {
            "episode_start": 1,
            "stagnation": 62,
            "active": 42,
            "ineffective": 42,
            "scene_change": 5,
            "action_loop": 51,
            "periodic_review": 9
          },
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 54,
            "model.inference_lifecycle:submitted": 54,
            "model.inference_lifecycle:completed": 45,
            "model.inference_lifecycle:parsing_failed": 8,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        }
      },
      "asteroid_capitalist": {
        "current": {
          "source_episode": "episodes/20261201_1331_r01_asteroid_capitalist",
          "score_progression": [],
          "action_distribution": {
            "click_hold": 716,
            "set_keys": 119,
            "click": 305,
            "press_key": 113,
            "mouse_move": 69
          },
          "action_duration_mean_s": 0.1795536791314837,
          "dispatched_input_events": {
            "click_hold": 2145,
            "set_keys": 131,
            "keyup": 131,
            "click": 915,
            "press_key": 226,
            "mouse_move": 69
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 3617
          },
          "strategy_events": {},
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 24,
            "model.inference_lifecycle:submitted": 24,
            "model.inference_lifecycle:completed": 23,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        },
        "reference": {
          "source_episode": "episodes/20261130T190425Z_r01_asteroid_capitalist",
          "score_progression": [],
          "action_distribution": {
            "click_hold": 421,
            "set_keys": 350,
            "click": 699,
            "press_key": 586,
            "mouse_move": 209
          },
          "action_duration_mean_s": 0.11271102284011916,
          "dispatched_input_events": {
            "click_hold": 1263,
            "set_keys": 391,
            "keyup": 391,
            "click": 2097,
            "press_key": 1170,
            "mouse_move": 209
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 5521
          },
          "strategy_events": {
            "episode_start": 1,
            "scene_change": 1,
            "stagnation": 47,
            "action_loop": 55,
            "active": 48,
            "superseded": 8,
            "ineffective": 39,
            "periodic_review": 9
          },
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 55,
            "model.inference_lifecycle:submitted": 55,
            "model.inference_lifecycle:parsing_failed": 6,
            "model.inference_lifecycle:completed": 48,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        }
      },
      "blarglike": {
        "current": {
          "source_episode": "episodes/20261201_1331_r01_blarglike",
          "score_progression": [],
          "action_distribution": {
            "press_key": 1499
          },
          "action_duration_mean_s": 0.05,
          "dispatched_input_events": {
            "press_key": 2996
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 2996
          },
          "strategy_events": {},
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 26,
            "model.inference_lifecycle:submitted": 26,
            "model.inference_lifecycle:completed": 24,
            "model.inference_lifecycle:parsing_failed": 1,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        },
        "reference": {
          "source_episode": "episodes/20261130T190425Z_r01_blarglike",
          "score_progression": [],
          "action_distribution": {
            "press_key": 2997
          },
          "action_duration_mean_s": 0.049999999999999996,
          "dispatched_input_events": {
            "press_key": 5992
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 5992
          },
          "strategy_events": {
            "episode_start": 1,
            "action_loop": 59,
            "stagnation": 59,
            "active": 47,
            "ineffective": 47,
            "periodic_review": 9
          },
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 54,
            "model.inference_lifecycle:submitted": 54,
            "model.inference_lifecycle:completed": 47,
            "model.inference_lifecycle:parsing_failed": 6,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        }
      },
      "off_line": {
        "current": {
          "source_episode": "episodes/20261201_1331_r01_off_line",
          "score_progression": [],
          "action_distribution": {
            "set_keys": 1228
          },
          "action_duration_mean_s": null,
          "dispatched_input_events": {
            "set_keys": 1968,
            "keyup": 1968
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 3936
          },
          "strategy_events": {},
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 29,
            "model.inference_lifecycle:submitted": 29,
            "model.inference_lifecycle:completed": 28,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        },
        "reference": {
          "source_episode": "episodes/20261130T190425Z_r01_off_line",
          "score_progression": [],
          "action_distribution": {
            "set_keys": 254
          },
          "action_duration_mean_s": null,
          "dispatched_input_events": {
            "set_keys": 405,
            "keyup": 405
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 810
          },
          "strategy_events": {
            "episode_start": 1,
            "stagnation": 60,
            "active": 55,
            "ineffective": 55,
            "action_loop": 56,
            "periodic_review": 9
          },
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 58,
            "model.inference_lifecycle:submitted": 58,
            "model.inference_lifecycle:completed": 55,
            "model.inference_lifecycle:parsing_failed": 3
          },
          "reward_samples": 0,
          "reward_mean": null
        }
      }
    },
    "games": {
      "asteroid_capitalist": {
        "current": 0.14930555555555555,
        "reference": 0.036458333333333336,
        "delta": 0.11284722222222221
      },
      "blarglike": {
        "current": 0.0,
        "reference": 0.0011098779134295228,
        "delta": -0.0011098779134295228
      },
      "cavebots": {
        "current": 0.32666666666666666,
        "reference": 0.32,
        "delta": 0.006666666666666654
      },
      "off_line": {
        "current": 0.0,
        "reference": 0.0,
        "delta": 0.0
      }
    }
  },
  {
    "reference": "/home/zodrak/gca/data/experiments/V3/v3-a-standard-20261129",
    "compatible_duration": false,
    "aggregate_score": 0.176639,
    "aggregate_delta": -0.05764599999999999,
    "behaviour_by_game": {
      "cavebots": {
        "current": {
          "source_episode": "episodes/20261201_1331_r01_cavebots",
          "score_progression": [],
          "action_distribution": {
            "mouse_move": 125,
            "set_keys": 241,
            "press_key": 96,
            "click_hold": 716
          },
          "action_duration_mean_s": 0.18226600985221675,
          "dispatched_input_events": {
            "mouse_move": 125,
            "set_keys": 390,
            "keyup": 390,
            "press_key": 192,
            "click_hold": 2145
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 3242
          },
          "strategy_events": {},
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 19,
            "model.inference_lifecycle:submitted": 19,
            "model.inference_lifecycle:completed": 17,
            "model.inference_lifecycle:parsing_failed": 1,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        },
        "reference": {
          "source_episode": "episodes/v3-a-standard-20261129_r01_cavebots",
          "score_progression": [],
          "action_distribution": {},
          "action_duration_mean_s": null,
          "dispatched_input_events": {},
          "execution_owners": {},
          "strategy_events": {},
          "controller_macro_lifecycle": {},
          "reward_samples": 0,
          "reward_mean": null
        }
      },
      "asteroid_capitalist": {
        "current": {
          "source_episode": "episodes/20261201_1331_r01_asteroid_capitalist",
          "score_progression": [],
          "action_distribution": {
            "click_hold": 716,
            "set_keys": 119,
            "click": 305,
            "press_key": 113,
            "mouse_move": 69
          },
          "action_duration_mean_s": 0.1795536791314837,
          "dispatched_input_events": {
            "click_hold": 2145,
            "set_keys": 131,
            "keyup": 131,
            "click": 915,
            "press_key": 226,
            "mouse_move": 69
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 3617
          },
          "strategy_events": {},
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 24,
            "model.inference_lifecycle:submitted": 24,
            "model.inference_lifecycle:completed": 23,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        },
        "reference": null
      },
      "blarglike": {
        "current": {
          "source_episode": "episodes/20261201_1331_r01_blarglike",
          "score_progression": [],
          "action_distribution": {
            "press_key": 1499
          },
          "action_duration_mean_s": 0.05,
          "dispatched_input_events": {
            "press_key": 2996
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 2996
          },
          "strategy_events": {},
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 26,
            "model.inference_lifecycle:submitted": 26,
            "model.inference_lifecycle:completed": 24,
            "model.inference_lifecycle:parsing_failed": 1,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        },
        "reference": {
          "source_episode": "episodes/v3-a-standard-20261129_r01_blarglike",
          "score_progression": [],
          "action_distribution": {},
          "action_duration_mean_s": null,
          "dispatched_input_events": {},
          "execution_owners": {},
          "strategy_events": {},
          "controller_macro_lifecycle": {},
          "reward_samples": 0,
          "reward_mean": null
        }
      },
      "line": {
        "current": null,
        "reference": {
          "source_episode": "episodes/v3-a-standard-20261129_r01_off_line",
          "score_progression": [],
          "action_distribution": {},
          "action_duration_mean_s": null,
          "dispatched_input_events": {},
          "execution_owners": {},
          "strategy_events": {},
          "controller_macro_lifecycle": {},
          "reward_samples": 0,
          "reward_mean": null
        }
      },
      "capitalist": {
        "current": null,
        "reference": {
          "source_episode": "episodes/v3-a-standard-20261129_r01_asteroid_capitalist",
          "score_progression": [],
          "action_distribution": {},
          "action_duration_mean_s": null,
          "dispatched_input_events": {},
          "execution_owners": {},
          "strategy_events": {},
          "controller_macro_lifecycle": {},
          "reward_samples": 0,
          "reward_mean": null
        }
      },
      "off_line": {
        "current": {
          "source_episode": "episodes/20261201_1331_r01_off_line",
          "score_progression": [],
          "action_distribution": {
            "set_keys": 1228
          },
          "action_duration_mean_s": null,
          "dispatched_input_events": {
            "set_keys": 1968,
            "keyup": 1968
          },
          "execution_owners": {
            "hybrid-cpu-explorer-async-vlm-v3": 3936
          },
          "strategy_events": {},
          "controller_macro_lifecycle": {
            "model.inference_lifecycle:scheduled": 29,
            "model.inference_lifecycle:submitted": 29,
            "model.inference_lifecycle:completed": 28,
            "model.inference_lifecycle:cancelled": 1
          },
          "reward_samples": 0,
          "reward_mean": null
        },
        "reference": null
      }
    },
    "games": {
      "asteroid_capitalist": {
        "current": 0.14930555555555555,
        "reference": 0.09895833333333333,
        "delta": 0.050347222222222224
      },
      "blarglike": {
        "current": 0.0,
        "reference": 0.0,
        "delta": 0.0
      },
      "cavebots": {
        "current": 0.32666666666666666,
        "reference": 0.5333333333333333,
        "delta": -0.20666666666666667
      },
      "off_line": {
        "current": 0.0,
        "reference": 0.07426376440460948,
        "delta": -0.07426376440460948
      }
    }
  }
]
```
