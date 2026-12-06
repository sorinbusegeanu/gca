import math

from harnesses.cpu.spatial import (
    MotionParameters,
    find_grid_path,
    plan_short_horizon,
)
from harnesses.cpu.behaviors import rotational_steering


def test_short_horizon_planner_avoids_two_predicted_threats():
    result = plan_short_horizon(
        (50.0, 50.0), (0.0, 0.0), (90.0, 50.0),
        [((70.0, 50.0), (-5.0, 0.0)), ((50.0, 72.0), (0.0, -3.0))],
        controls={"left": "a", "right": "d", "up": "w", "down": "s"},
        model=MotionParameters(max_speed_px_s=80, acceleration_px_s2=240,
                               inertia_s=.25), horizon_s=.6, step_s=.2,
        collision_radius_px=12,
    )
    assert result is not None
    assert result["action"].get("key") != "d"
    assert len(result["trajectory"]) >= 2
    assert result["minimum_threat_distance_px"] > 0
    assert {"wait", "left", "right", "up", "down"} <= set(result["first_action_options"])
    assert result["evaluated_sequences"] <= 256


def test_motion_simulation_respects_acceleration_and_inertia():
    model = MotionParameters(max_speed_px_s=100, acceleration_px_s2=100,
                             inertia_s=.5, response_delay_s=.1)
    result = plan_short_horizon((0, 0), (0, 0), (100, 0), [],
        controls={"right": "d", "left": "a"}, model=model,
        horizon_s=.4, step_s=.1)
    positions = result["trajectory"]
    deltas = [math.dist(a, b) for a, b in zip([(0, 0), *positions[:-1]], positions)]
    assert deltas[0] == 0  # measured response delay
    assert deltas[1] < deltas[2] <= deltas[3]


def test_rotational_steering_uses_observed_heading_and_reverse_control():
    assert rotational_steering((0, 0), (1, 0), (0, 20),
        accelerate="ArrowUp", reverse="ArrowDown", turn_left="ArrowLeft",
        turn_right="ArrowRight") == ["ArrowUp", "ArrowRight"]
    assert rotational_steering((0, 0), (1, 0), (-20, 0),
        accelerate="ArrowUp", reverse="ArrowDown", turn_left="ArrowLeft",
        turn_right="ArrowRight") == ["ArrowDown"]


def test_resource_limited_grid_path_respects_multiple_observed_budgets():
    path = find_grid_path((0, 1), (3, 1), width=4, height=3,
        occupancy={(1, 1): "obstacle"},
        resource_use={(0, 0): {"energy": 2}, (1, 0): {"energy": 2},
                      (2, 0): {"energy": 2}, (0, 2): {"ammo": 1}},
        resource_budgets={"energy": 3, "ammo": 1})
    assert path
    usage = {"energy": 0.0, "ammo": 0.0}
    for cell in path[1:]:
        for resource, amount in { (0, 0): {"energy": 2}, (1, 0): {"energy": 2},
            (2, 0): {"energy": 2}, (0, 2): {"ammo": 1}}.get(cell, {}).items():
            usage[resource] += amount
    assert usage["energy"] <= 3
    assert usage["ammo"] <= 1
