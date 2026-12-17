from types import SimpleNamespace

from harnesses.cpu.spatial_controller import SpatialController
from harnesses.cpu.spatial import SpatialEntity, SpatialSnapshot


class Explorer:
    def __init__(self):
        self.candidates = [{"action": "press_key", "key": "ArrowRight", "duration_ms": 400}]
        self.preferences = None
        self.routes = []

    def _action_id(self, index, _candidate):
        return f"candidate-{index}"

    def set_effect_preferences(self, preferences):
        self.preferences = preferences

    def record_verified_route_progress(self, outcome, observation):
        self.routes.append((outcome, observation))


class RouteProgress:
    def __init__(self):
        self.started = []

    def observe(self, snapshot, *, timestamp_s, input_events):
        if getattr(snapshot, "observation_id", None) == "route-result":
            return {"state": "reached", "verified": True,
                "source_observation_id": "route-start",
                "result_observation_id": "route-result"}
        return None

    def start(self, navigation, action, **kwargs):
        self.started.append((navigation, action, kwargs))
        return True


def snapshot(observation_id, timestamp, x):
    entity = SpatialEntity(track_id="player", semantic_role="player",
        viewport_position=(x, 100), world_position=(x, 100), velocity=(0, 0),
        acceleration=(0, 0), direction=(0, 0), predicted_positions=(),
        confidence=.95, freshness_s=0, source_observation_id=observation_id,
        source_timestamp_s=timestamp, estimated_speed_px_s=40)
    return SpatialSnapshot(episode_id="episode", scene_id="scene",
        observation_id=observation_id, timestamp_s=timestamp,
        camera_motion=(0, 0), camera_confidence=.9, entities={"player": entity},
        player_track_id="player", player_identity_confidence=.9,
        player_identity_provenance="input_motion", scene_changed=False,
        processing_ms=1)


def test_shared_controller_learns_confirmed_movement_once():
    explorer, routes = Explorer(), RouteProgress()
    controller = SpatialController(explorer, routes)
    controller.input_history.append({"event_id": "dispatch-1",
        "input_dispatch_monotonic_s": 10.1, "input_completed_monotonic_s": 10.5,
        "action": {"action": "press_key", "key": "ArrowRight", "duration_ms": 400}})
    controller.learn_movement(snapshot("obs-1", 10.0, 100))

    result = controller.learn_movement(snapshot("obs-2", 11.0, 140))

    assert result["outcome"] == "displacement_confirmed"
    assert result["direction"] == "right"
    assert explorer.preferences["candidate-0"] > 0
    assert controller.learn_movement(snapshot("obs-2", 11.0, 140)) is None


def test_shared_controller_rejects_route_action_that_disagrees_with_route():
    explorer, routes = Explorer(), RouteProgress()
    controller = SpatialController(explorer, routes)
    state = snapshot("obs-1", 10.0, 100)
    observation = SimpleNamespace(observation_id="obs-1",
        captured_at_monotonic_s=10.0)

    started = controller.start_route_action({"direction": "left"}, state,
        observation, {"action": "press_key", "key": "ArrowRight"}, "candidate")

    assert started is False
    assert routes.started == []


def test_shared_controller_verifies_only_selected_route_direction():
    explorer, routes = Explorer(), RouteProgress()
    controller = SpatialController(explorer, routes)
    state = snapshot("obs-1", 10.0, 100)
    observation = SimpleNamespace(observation_id="obs-1",
        captured_at_monotonic_s=10.0)

    started = controller.start_route_action({"direction": "right"}, state,
        observation, {"action": "press_key", "key": "ArrowRight"}, "winner")

    assert started is True
    assert routes.started[0][2]["candidate_id"] == "winner"
    assert routes.started[0][2]["require_execution_correlation"] is True


def test_shared_controller_attributes_route_outcome_once_to_observation():
    explorer, routes = Explorer(), RouteProgress()
    controller = SpatialController(explorer, routes)
    observed = snapshot("route-result", 11.0, 140)
    observation = SimpleNamespace(observation_id="route-result")

    outcome, _effect = controller.observe(observed, timestamp_s=11.0,
        input_events=(), observation=observation)
    controller.observe(observed, timestamp_s=11.0, input_events=(),
        observation=observation)

    assert outcome["verified"] is True
    assert explorer.routes == [(outcome, observation)]


def test_shared_controller_reset_clears_episode_local_learning_and_inputs():
    explorer, routes = Explorer(), RouteProgress()
    controller = SpatialController(explorer, routes)
    controller.input_history.append({"event_id": "old-episode"})
    controller.direction_effects["right"] = .12
    controller.consumed_measurements.add("old-dispatch")
    controller.last_snapshot = snapshot("old", 10.0, 10)

    controller.reset()

    assert controller.input_history == []
    assert controller.direction_effects == {}
    assert controller.consumed_measurements == set()
    assert controller.last_snapshot is None


def test_shared_controller_understands_both_model_action_windows():
    six_slice = {"action": "gamescaling_chunk", "steps": [
        {"keys": ["ArrowRight"], "duration_ms": 33} for _ in range(6)]}
    lumine_window = {"action": "lumine_chunk", "steps": [
        {"keys": ["ArrowLeft"], "duration_ms": 50} for _ in range(6)]}

    assert SpatialController.direction(six_slice) == (1, 0)
    assert SpatialController.duration_ms(six_slice) == 200
    assert SpatialController.direction(lumine_window) == (-1, 0)
    assert SpatialController.duration_ms(lumine_window) == 300


def test_shared_controller_does_not_interpret_arbitrary_step_lists_as_inputs():
    action = {"action": "unsupported_macro", "steps": [
        {"keys": ["ArrowRight"], "duration_ms": 500}]}

    assert SpatialController.direction(action) is None
    assert SpatialController.duration_ms(action) is None


def test_shared_controller_does_not_learn_player_movement_from_scroll():
    assert SpatialController.direction({"action": "scroll", "dx": 0, "dy": 1,
        "duration_ms": 300}) is None


def test_route_tracker_accepts_grounded_relative_pointer_movement():
    from harnesses.cpu.spatial import RouteProgressTracker
    controller = SpatialController(Explorer(), RouteProgressTracker())
    state = snapshot("obs-1", 10.0, 10)
    observation = SimpleNamespace(observation_id="obs-1",
        captured_at_monotonic_s=10.0)
    navigation = {"direction": "right", "path": [(1, 10), (2, 10)],
        "source_observation_id": "obs-1"}

    started = controller.start_route_action(navigation, state, observation,
        {"action": "mouse_move", "dx": 20, "dy": 0}, "mouse-route",
        cell_size_px=10)

    assert started is True
    assert controller.route_progress.pending["direction"] == "right"
