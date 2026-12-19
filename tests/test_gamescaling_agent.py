from __future__ import annotations

from types import SimpleNamespace


def test_gamescaling_six_slice_action_maps_to_gca_native_inputs():
    from agents._gamescaling.action import parse_action
    from agents.gamescaling import gamescaling_action_to_gca

    parsed = parse_action(
        "<think></think><|action_start|>120 -60 0 ; W ; W LB ; ; Shift W ; ; one<|action_end|>")
    observation = SimpleNamespace(public_info={"width":320, "height":200},
        held_state={"pointer":[100, 80]})

    candidate = gamescaling_action_to_gca(parsed, observation)

    assert candidate["action"] == "gamescaling_chunk"
    assert len(candidate["steps"]) == 6
    assert candidate["steps"][0]["keys"] == ["w"]
    assert candidate["steps"][1]["buttons"] == ["left"]
    assert candidate["steps"][2]["x"] == 119
    assert candidate["steps"][5]["keys"] == ["1"]
    assert candidate["mouse_endpoint"] == (138, 68)


def test_gcastarter_experiment_d_prompt_uses_validated_six_step_json_action():
    import asyncio
    from agents.gamescaling import GameScalingProposalClient

    context = SimpleNamespace(game=SimpleNamespace(
        game_id="off_line", game_name="Off Line", description="Stay on the line.",
        player=SimpleNamespace(context=SimpleNamespace(control_notes="Use Arrow keys."),
            controls=SimpleNamespace(allowed_keys={"ArrowUp", "ArrowLeft", "ArrowRight"},
                lifecycle_keys={"Space"}, allow_clicks=False))))
    client = GameScalingProposalClient(model="Qwen/Qwen3.5-0.8B", json_action_prompt_variant="D")
    asyncio.run(client.activate(context))

    assert client.system_prompt == __import__("json").loads(
        __import__("pathlib").Path("tools/_gcastarter_eval/configs/D.json").read_text()
    )["prompt_template"].replace("{game_name}", "Off Line").replace(
        "{game_rules}", "Stay on the line.").replace("{controls}", "Use Arrow keys.")
    assert client.json_action_schema["properties"]["steps"]["items"]["properties"]["keys"]["items"]["enum"] == [
        "ArrowLeft", "ArrowRight", "ArrowUp", "Space"]
    assert client.json_action_schema["properties"]["mouse_dx"] == {"const": 0}
    assert client.json_action_schema["properties"]["scroll"] == {"const": 0}


def test_gcastarter_experiment_d_json_response_converts_to_native_six_slice_action():
    from agents._gcastarter.json_prompt_adapter import parse_json_action

    action = parse_json_action({
        "steps": [
            {"keys": ["ArrowRight"], "mouse_buttons": []},
            {"keys": ["ArrowRight"], "mouse_buttons": []},
            {"keys": [], "mouse_buttons": []},
            {"keys": [], "mouse_buttons": []},
            {"keys": [], "mouse_buttons": []},
            {"keys": [], "mouse_buttons": []},
        ], "mouse_dx": 64, "mouse_dy": -32, "scroll": 1,
    }, allowed_keys={"ArrowRight"}, allow_mouse=True, viewport=(320, 200))

    assert action.parsed and action.steps == [["Right"], ["Right"], [], [], [], []]
    assert action.mouse == (200.0, -160.0, 1.0)


def test_qwen_experiment_d_request_uses_structured_json_and_native_execution(monkeypatch):
    import asyncio
    import io
    import json
    from PIL import Image
    from agents.gamescaling import GameScalingProposalClient

    context = SimpleNamespace(game=SimpleNamespace(
        game_id="off_line", game_name="Off Line", description="Stay on the line.",
        player=SimpleNamespace(context=SimpleNamespace(control_notes="Arrow keys."),
            controls=SimpleNamespace(allowed_keys={"ArrowRight"}, allow_clicks=False))))
    client = GameScalingProposalClient(model="Qwen/Qwen3.5-0.8B", json_action_prompt_variant="D")
    asyncio.run(client.activate(context))
    request = {}
    class Response:
        def raise_for_status(self): pass
        def json(self):
            return {"choices": [{"finish_reason": "stop", "message": {"content": json.dumps({
                "steps": [{"keys": ["ArrowRight"], "mouse_buttons": []}] +
                         [{"keys": [], "mouse_buttons": []} for _ in range(5)],
                "mouse_dx": 0, "mouse_dy": 0, "scroll": 0,
            })}}], "usage": {"total_tokens": 20}}
    class Session:
        def post(self, _url, *, json, **_kwargs):
            request.update(json)
            return Response()
    client.session = Session()
    image = io.BytesIO()
    Image.new("RGB", (320, 200), "white").save(image, format="JPEG")
    observation = SimpleNamespace(image_bytes=image.getvalue(), execution_history=[],
        public_info={"width": 320, "height": 200}, held_state={}, t=1.0,
        observation_id="obs-1", observation_index=1, episode_id="ep-1")

    proposal = client._infer(observation)

    assert request["temperature"] == 0
    assert request["max_tokens"] == 256
    assert request["chat_template_kwargs"] == {"enable_thinking": False}
    assert request["response_format"]["json_schema"]["schema"] == client.json_action_schema
    assert proposal.decision.plan.actions[0]["steps"][0]["keys"] == ["ArrowRight"]


def test_gamescaling_wheel_with_held_keys_is_ineligible_for_gga_dispatch():
    from agents._gamescaling.action import parse_action
    from agents.gamescaling import gamescaling_action_to_gca

    parsed = parse_action("<|action_start|>0 0 1 ; W ; ; ; ; ; <|action_end|>")
    observation = SimpleNamespace(public_info={"width":320,"height":200}, held_state={})

    assert gamescaling_action_to_gca(parsed, observation) is None


def test_gamescaling_execution_history_encodes_confirmed_native_action():
    from agents.gamescaling import encode_gamescaling_execution_action

    action = encode_gamescaling_execution_action([
        {"action":"press_key", "key":"ArrowRight", "duration_ms":99},
        {"action":"click", "x":150,"y":90,"button":"left","duration_ms":99},
    ], held_state={"pointer":[100,90]}, accepted=True, continued=False,
        viewport=(320,200))

    assert action == (
        "<|action_start|>156 0 0 ; Right ; Right ; Right ; LB ; LB ; LB<|action_end|>")


def test_gamescaling_feeds_confirmed_spatial_state_to_shared_explorer():
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter

    class Explorer:
        def update_visual_candidates(self, entities, **kwargs):
            self.entities, self.spatial_kwargs = entities, kwargs
    class Tracker:
        def update(self, *_args, **_kwargs):
            return [SimpleNamespace(track_id="p", centroid=(40.0, 50.0),
                velocity=(4.0, 0.0), confidence=.9, bbox=(35, 45, 45, 55),
                last_observation_id="o1", last_timestamp_s=9.9,
                missed_observations=2)]
    player = SimpleNamespace(track_id="p", viewport_position=(40.0, 50.0),
        velocity=(4.0, 0.0), confidence=.9, source_observation_id="o1",
        source_timestamp_s=10.0, freshness_s=.1)
    objective = SimpleNamespace(track_id="goal", semantic_role="objective",
        viewport_position=(60.0, 50.0), velocity=(0.0, 0.0), confidence=.91,
        source_observation_id="o1", source_timestamp_s=9.9, freshness_s=.1)
    resource = SimpleNamespace(track_id="resource", semantic_role="resource",
        viewport_position=(62.0, 50.0), velocity=(0.0, 0.0), confidence=.86,
        source_observation_id="o1", source_timestamp_s=9.9, freshness_s=.1)
    threat = SimpleNamespace(track_id="threat", semantic_role="threat",
        viewport_position=(64.0, 50.0), velocity=(0.0, 0.0), confidence=.82,
        source_observation_id="o1", source_timestamp_s=9.9, freshness_s=.1)
    obstacle = SimpleNamespace(track_id="obstacle", semantic_role="obstacle",
        viewport_position=(66.0, 50.0), velocity=(0.0, 0.0), confidence=.8,
        source_observation_id="o1", source_timestamp_s=9.9, freshness_s=.1)
    snapshot = SimpleNamespace(episode_id="ep", scene_id="scene", timestamp_s=10.0,
        observation_id="o1", entities={"p":player, "goal":objective, "resource":resource,
            "threat":threat, "obstacle":obstacle}, player_track_id="p",
        player_identity_confidence=.9, player_identity_provenance="confirmed_input_motion_correlation",
        camera_motion=(0.0, 0.0), camera_confidence=.5, camera_following=False)
    result = SimpleNamespace(snapshot=snapshot, navigation={"direction":"right",
        "target_role":"frontier", "path":[(1, 1), (2, 1)]},
        movement_cost_samples={"right":2}, grid={"width":4,"height":4,
            "cell_size_px":20,"geometry_confidence":.8})
    class Worker:
        def submit(self, *_args, **_kwargs): return result, 1
    class Frame:
        def rgb_image(self):
            from PIL import Image
            return Image.new("RGB", (80, 80))
    explorer = Explorer()
    policy = GameScalingCPUAdapter(client=SimpleNamespace(metrics={}, last_trace={}),
        explorer=explorer, lifecycle=SimpleNamespace(), spatial_worker=Worker(),
        visual_tracker=Tracker())
    policy._spatial_generation = 0
    observation = SimpleNamespace(visual_frame=Frame(), episode_id="ep", scene_id="scene",
        observation_id="o1", captured_at_monotonic_s=10.0, t=1.0, action_outcome=None,
        held_state={}, public_info={})

    policy._update_shared_spatial_state(observation)

    assert explorer.spatial_kwargs["spatial_control"] is True
    assert explorer.spatial_kwargs["player_position"] == (40.0, 50.0)
    assert explorer.spatial_kwargs["navigation_direction"] == "right"
    roles = {row["track_id"]: row["semantic_role"] for row in explorer.entities}
    assert roles == {"p":"player", "goal":"objective", "resource":"resource",
        "threat":"threat", "obstacle":"obstacle"}
    player_row = next(row for row in explorer.entities if row["track_id"] == "p")
    assert player_row["confidence"] == .9
    assert player_row["tracking_confidence"] == .9
    assert abs(player_row["freshness_s"] - .1) < 1e-9
    assert abs(player_row["tracking_freshness_s"] - .1) < 1e-9
    assert player_row["missed_observations"] == 2


def test_gamescaling_invalidates_spatial_results_when_stale_or_context_changes():
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    policy = GameScalingCPUAdapter(client=SimpleNamespace(metrics={}, last_trace={}),
        explorer=SimpleNamespace(), lifecycle=SimpleNamespace())
    stale = SimpleNamespace(snapshot=SimpleNamespace(observation_id="old",
        episode_id="ep", scene_id="scene", timestamp_s=1.0), navigation={"direction":"right"})
    policy._spatial_result = stale
    policy._spatial_context_key = ("ep", "scene")
    policy._update_shared_spatial_state(SimpleNamespace(episode_id="ep", scene_id="scene",
        observation_id="o2", captured_at_monotonic_s=2.0, visual_frame=None))
    assert policy._spatial_result is None

    policy._spatial_result = SimpleNamespace(snapshot=SimpleNamespace(observation_id="old",
        episode_id="ep", scene_id="scene", timestamp_s=2.0), navigation={"direction":"right"})
    policy._spatial_context_key = ("ep", "scene")
    policy._update_shared_spatial_state(SimpleNamespace(episode_id="ep", scene_id="new-scene",
        observation_id="o3", captured_at_monotonic_s=2.1, visual_frame=None))
    assert policy._spatial_result is None


def test_gamescaling_spatial_update_without_explorer_updater_keeps_navigation_initialized():
    from PIL import Image
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    player = SimpleNamespace(track_id="p", semantic_role="player",
        viewport_position=(20.0, 20.0), velocity=(0.0, 0.0), confidence=.9,
        source_observation_id="o1", source_timestamp_s=5.0, freshness_s=0.0)
    result = SimpleNamespace(snapshot=SimpleNamespace(observation_id="o1", episode_id="ep",
        scene_id="scene", timestamp_s=5.0, entities={"p":player}, player_track_id="p",
        player_identity_confidence=.9, player_identity_provenance="confirmed"),
        navigation={"direction":"right", "target_role":"objective", "path":[(0, 0),(1, 0)]},
        grid={}, movement_cost_samples={})
    class Worker:
        def submit(self, *_args, **_kwargs): return result, 1
    class Tracker:
        def update(self, *_args, **_kwargs): return []
    policy = GameScalingCPUAdapter(client=SimpleNamespace(metrics={}, last_trace={}),
        explorer=SimpleNamespace(), lifecycle=SimpleNamespace(), spatial_worker=Worker(),
        visual_tracker=Tracker())
    policy._update_shared_spatial_state(SimpleNamespace(
        visual_frame=SimpleNamespace(rgb_image=lambda:Image.new("RGB", (40, 40))),
        episode_id="ep", scene_id="scene", observation_id="o1",
        captured_at_monotonic_s=5.0, t=1.0, action_outcome=None,
        held_state={}, public_info={}, visual_results={}))
    assert policy._spatial_result is result
    assert policy.spatial_controller.last_snapshot is result.snapshot


def test_gamescaling_starts_route_feedback_only_for_matching_selected_step():
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    class Explorer:
        def score_external_candidate(self, *_args): return {}
    class Trace:
        def __init__(self): self.rows = []
        def emit(self, kind, payload, **_kwargs): self.rows.append((kind, payload))
    player = SimpleNamespace(viewport_position=(10.0, 10.0), source_observation_id="o1")
    snapshot = SimpleNamespace(player_track_id="p", entities={"p":player},
        episode_id="ep", scene_id="scene", observation_id="o1", timestamp_s=10.0)
    result = SimpleNamespace(snapshot=snapshot, grid={"cell_size_px":32},
        navigation={"direction":"right", "path":[(0, 0), (1, 0)],
            "source_observation_id":"o1", "target_role":"frontier"})
    policy = GameScalingCPUAdapter(client=SimpleNamespace(metrics={}, last_trace={}),
        explorer=Explorer(), lifecycle=SimpleNamespace())
    policy._spatial_result = result
    trace = Trace()
    policy.trace_writer = trace
    observation = SimpleNamespace(observation_id="o1", episode_id="ep", scene_id="scene",
        captured_at_monotonic_s=10.0, t=1.0)

    policy._emit_navigation_arbitration(observation,
        {"action":"press_key", "key":"ArrowRight"}, candidate_id="route-candidate")
    assert policy.route_progress.pending["expected_cell"] == (1, 0)
    event = next(payload for kind, payload in trace.rows
        if kind == "gamescaling.navigation_arbitration")
    assert event["route_action_selected"] is True
    assert event["route_step_tracking_started"] is True

    policy.route_progress.reset()
    policy._emit_navigation_arbitration(observation,
        {"action":"mouse_move", "dx": 20, "dy": 0}, candidate_id="mouse-route")
    assert policy.route_progress.pending["candidate_id"] == "mouse-route"
    policy.route_progress.reset()
    policy._emit_navigation_arbitration(observation,
        {"action":"press_key", "key":"ArrowUp"})
    assert policy.route_progress.pending is None


def test_gamescaling_history_right_click_and_partial_unknown_input():
    from agents.gamescaling import encode_gamescaling_execution_action
    right = encode_gamescaling_execution_action([{"action":"right_click", "duration_ms":66}],
        held_state={}, accepted=True, continued=False, viewport=(320, 200))
    mixed = encode_gamescaling_execution_action([{"action":"press_keys",
        "keys":["ArrowLeft", "UnmappedKey"], "duration_ms":66}], held_state={},
        accepted=True, continued=False, viewport=(320, 200))
    assert "RB" in right and "LB" not in right
    assert "Left" in mixed


def test_gamescaling_history_splits_long_execution_into_ordered_windows():
    from agents._gamescaling.action import parse_action
    from agents.gamescaling import encode_gamescaling_execution_windows
    windows = encode_gamescaling_execution_windows([
        {"action":"press_key", "key":"ArrowRight", "duration_ms":450}],
        held_state={}, accepted=True, continued=False, viewport=(320, 200))
    assert len(windows) == 3
    assert all("Right" in window and window.count(";") == 6 for window in windows)
    ordered = encode_gamescaling_execution_windows([
        {"action":"press_key", "key":"ArrowRight", "duration_ms":100},
        {"action":"click", "button":"left", "duration_ms":100}],
        held_state={}, accepted=True, continued=False, viewport=(320, 200))
    assert len(ordered) == 2
    assert parse_action(ordered[0]).steps == [
        ["Right"], ["Right"], ["Right"], ["Right"], ["LB"], ["LB"]]
    assert parse_action(ordered[1]).steps == [["LB"], ["LB"], [], [], [], []]
    scrolled = encode_gamescaling_execution_windows([
        {"action":"scroll", "dy":2, "duration_ms":450}], held_state={}, accepted=True,
        continued=False, viewport=(320, 200))
    assert [parse_action(item).mouse[2] for item in scrolled] == [-2, 0, 0]


def test_gamescaling_unsupported_only_input_is_not_fabricated_as_neutral():
    import pytest
    from agents.gamescaling import encode_gamescaling_execution_action
    with pytest.raises(ValueError, match="no controls representable"):
        encode_gamescaling_execution_action([{"action":"press_key", "key":"UnmappedKey",
            "duration_ms":99}], held_state={"keys":["UnmappedKey"]}, accepted=True,
            continued=False, viewport=(320, 200))


def test_gamescaling_unsupported_window_does_not_discard_later_representable_history():
    from agents.gamescaling import encode_gamescaling_execution_windows
    windows = encode_gamescaling_execution_windows([
        {"action":"press_key", "key":"UnmappedKey", "duration_ms":198},
        {"action":"press_key", "key":"ArrowRight", "duration_ms":198}],
        held_state={}, accepted=True, continued=False, viewport=(320, 200))
    assert windows[0] is None
    assert windows[1] is not None and "Right" in windows[1]


def test_gamescaling_client_uses_actual_history_and_current_screenshot(monkeypatch):
    import base64
    import io
    from PIL import Image
    from types import SimpleNamespace

    from agents.gamescaling import GameScalingProposalClient

    buffer = io.BytesIO()
    Image.new("RGB", (8, 8), "red").save(buffer, format="JPEG")
    old_image = buffer.getvalue()
    buffer = io.BytesIO()
    Image.new("RGB", (8, 8), "blue").save(buffer, format="JPEG")
    current_image = buffer.getvalue()
    client = GameScalingProposalClient(history_len=1)
    client.system_prompt = "official gamescaling prompt"
    observation = SimpleNamespace(image_bytes=current_image, execution_history=(
        {"observation_index": 2, "image_bytes": old_image,
         "executed_action": "ACTUAL INPUT"},
        {"observation_index": 3, "image_bytes": current_image,
         "executed_action": "SECOND ACTUAL INPUT"},
        {"observation_index": 4, "image_bytes": old_image,
         "executed_action": "UNCONFIRMED INPUT", "confirmed": False},
    ))
    messages = client._request_messages(observation)
    assert messages[0] == {"role": "system", "content": client.system_prompt}
    assert len(messages) == 4
    assert messages[2] == {"role": "assistant", "content": "SECOND ACTUAL INPUT"}


def test_gamescaling_reasoning_memory_precedes_current_game_screen():
    import base64
    import io
    from PIL import Image
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingProposalClient

    image = io.BytesIO()
    Image.new("RGB", (8, 8), "green").save(image, format="JPEG")
    client = GameScalingProposalClient()
    client.system_prompt = "keep the original system prompt"
    memory = "Previous reasoning:\n[1.25s] move toward the visible objective"
    messages = client._request_messages(SimpleNamespace(image_bytes=image.getvalue(),
        execution_history=()), reasoning_memory=memory)

    current_text = messages[-1]["content"][0]["text"]
    assert current_text == memory + "\n\ncurrent game screen"
    assert messages[0] == {"role": "system", "content": client.system_prompt}
    current = messages[-1]["content"][1]["image_url"]["url"]
    assert current.startswith("data:image/jpeg;base64,")
    decoded = base64.b64decode(current.split(",", 1)[1])
    assert Image.open(io.BytesIO(decoded)).getpixel((0, 0))[1] > 100


def test_gamescaling_client_sends_vllm_contract_and_translates_reply():
    import asyncio
    import io
    from PIL import Image
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingProposalClient

    buffer = io.BytesIO()
    Image.new("RGB", (320, 200), "black").save(buffer, format="JPEG")
    class Response:
        def raise_for_status(self): pass
        def json(self):
            return {"choices":[{"message":{"content":
                "<think></think><|action_start|>0 0 0 ; A ; ; ; ; ;<|action_end>"},
                "finish_reason":"stop"}],"usage":{"completion_tokens":12}}
    class Session:
        def post(self, url, *, json, timeout, headers):
            self.call = (url, json, timeout, headers)
            return Response()
        def close(self): pass
    client = GameScalingProposalClient(base_url="http://vllm.local/v1",
        model="served-checkpoint", max_tokens=64)
    client.session = Session()
    class Trace:
        def __init__(self): self.events = []
        def emit(self, kind, payload, **kwargs):
            self.events.append((kind, payload, kwargs))
    trace = Trace()
    client.trace_writer = trace
    captured = []
    client.debug_writer = SimpleNamespace(submit=lambda prompt, answer, **kwargs:
        captured.append((prompt, answer)))
    client.system_prompt = "native GameScaling prompt"
    observation = SimpleNamespace(image_bytes=buffer.getvalue(), public_info={
        "width":320,"height":200}, held_state={}, observation_id="ep:1", t=1.0)
    proposal = asyncio.run(client.decide(observation))

    url, body, timeout, headers = client.session.call
    assert url == "http://vllm.local/v1/chat/completions"
    assert body["model"] == "served-checkpoint"
    assert body["max_tokens"] == 64
    assert body["skip_special_tokens"] is False
    assert body["continue_final_message"] is True
    assert timeout == client.timeout_s
    assert proposal.controller_id == "gamescaling"
    assert proposal.decision.plan.actions[0]["steps"][0]["keys"] == ["a"]
    assert client.last_trace["gamescaling_inference_state"] == "completed"
    assert client.metrics["http_requests"] == 1
    assert client.metrics["model_calls"] == 1
    request = next(row for row in trace.events if row[0] == "model.request.created")
    response = next(row for row in trace.events if row[0] == "model.response")
    assert request[1]["request_id"] == response[1]["request_id"] == proposal.request_id
    assert request[1]["observation_id"] == response[1]["observation_id"] == "ep:1"
    assert response[1]["request_type"] == "gamescaling"
    assert response[1]["state"] == "completed"
    assert response[1]["model_response_received"] is True
    assert response[1]["response_latency_s"] == response[1]["latency_s"]
    assert response[1]["request_elapsed_s"] >= response[1]["response_latency_s"]
    assert response[1]["usage"] == {"completion_tokens": 12}
    assert response[1]["latency_s"] >= 0
    assert captured == [(body, Response().json())]
    assert len(client.metrics["model_response_latency_s"]) == 1
    assert client.metrics["model_response_latency_s"][0] >= 0


def test_gamescaling_http_request_failure_still_counts_the_actual_post():
    import io
    import pytest
    from PIL import Image
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingProposalClient
    buffer = io.BytesIO()
    Image.new("RGB", (8, 8), "black").save(buffer, format="JPEG")
    class Session:
        exc = TimeoutError
        def post(self, *_args, **_kwargs):
            raise self.exc("request failed")
    client = GameScalingProposalClient()
    class Trace:
        def __init__(self): self.events = []
        def emit(self, kind, payload, **kwargs): self.events.append((kind, payload, kwargs))
    trace = Trace()
    client.trace_writer = trace
    client.session = Session()
    with pytest.raises(TimeoutError):
        client._infer(SimpleNamespace(image_bytes=buffer.getvalue(),
            execution_history=(), observation_id="timeout", t=1))
    assert client.metrics["http_requests"] == 1
    assert client.metrics["model_calls"] == 1
    assert client.metrics["inference_failures"] == 1
    request = next(row for row in trace.events if row[0] == "model.request.created")
    response = next(row for row in trace.events if row[0] == "model.response")
    assert request[1]["request_id"] == response[1]["request_id"]
    assert response[1]["state"] == "timeout"
    client.session.exc = RuntimeError
    with pytest.raises(RuntimeError):
        client._infer(SimpleNamespace(image_bytes=buffer.getvalue(),
            execution_history=(), observation_id="failed", t=2), request_id="request-failed")
    failed_response = [row[1] for row in trace.events if row[0] == "model.response"][-1]
    assert failed_response["request_id"] == "request-failed"
    assert failed_response["state"] == "failed"
    assert client.metrics["model_calls"] == 2
    assert client.metrics["model_response_latency_s"] == []
    assert failed_response["model_response_received"] is False


def test_gamescaling_model_latency_stops_at_http_response_before_action_parsing():
    import io
    import pytest
    from PIL import Image
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingProposalClient

    buffer = io.BytesIO()
    Image.new("RGB", (8, 8), "black").save(buffer, format="JPEG")

    class Response:
        status_code = 200
        def raise_for_status(self): pass
        def json(self): raise ValueError("bad response JSON")

    class Session:
        def post(self, *_args, **_kwargs): return Response()

    client = GameScalingProposalClient()
    client.session = Session()
    with pytest.raises(ValueError, match="bad response JSON"):
        client._infer(SimpleNamespace(image_bytes=buffer.getvalue(),
            execution_history=(), observation_id="parse-error", t=1))

    assert len(client.metrics["model_response_latency_s"]) == 1
    assert client.metrics["model_response_latency_s"][0] >= 0


def test_gamescaling_empty_response_is_accounted_as_http_success_without_proposal():
    import asyncio, io
    from PIL import Image
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingProposalClient
    buffer = io.BytesIO()
    Image.new("RGB", (8, 8), "black").save(buffer, format="JPEG")
    class Response:
        def raise_for_status(self): pass
        def json(self): return {"choices": [{"message": {"content": "no action"}}],
                               "usage": {"prompt_tokens": 7, "completion_tokens": 3}}
    class Session:
        def post(self, *_args, **_kwargs): return Response()
    class Trace:
        def __init__(self): self.events = []
        def emit(self, kind, payload, **kwargs): self.events.append((kind, payload, kwargs))
    client = GameScalingProposalClient()
    trace = Trace()
    client.session, client.trace_writer = Session(), trace
    proposal = asyncio.run(client.decide(SimpleNamespace(image_bytes=buffer.getvalue(),
        execution_history=(), observation_id="empty", t=1)))
    response = next(row[1] for row in trace.events if row[0] == "model.response")
    assert proposal.decision.plan.actions == []
    assert response["state"] == "completed_empty"
    assert response["usage"] == {"prompt_tokens": 7, "completion_tokens": 3,
                                  "total_tokens": 10}
    assert client.metrics["model_calls"] == 1


def test_gamescaling_invalidated_inflight_response_keeps_terminal_accounting():
    import io
    from PIL import Image
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingProposalClient
    buffer = io.BytesIO()
    Image.new("RGB", (8, 8), "black").save(buffer, format="JPEG")
    class Response:
        def raise_for_status(self): pass
        def json(self): return {"choices": [{"message": {"content": "no action"}}]}
    class Session:
        def __init__(self, client): self.client = client
        def post(self, *_args, **_kwargs):
            self.client.invalidate_pending()
            return Response()
    class Trace:
        def __init__(self): self.events = []
        def emit(self, kind, payload, **kwargs): self.events.append((kind, payload, kwargs))
    client = GameScalingProposalClient()
    trace = Trace()
    client.trace_writer, client.session = trace, Session(client)
    client._infer(SimpleNamespace(image_bytes=buffer.getvalue(), execution_history=(),
        observation_id="invalidated", t=1), request_id="request-invalidated")
    response = next(row[1] for row in trace.events if row[0] == "model.response")
    assert response["request_id"] == "request-invalidated"
    assert response["state"] == "completed_empty"
    assert response["proposal_disposition"] == "invalidated"
    assert client.metrics["model_calls"] == 1


def test_gamescaling_agent_factory_uses_cpu_proposal_policy():
    from agents.gga_adapter import _default_harness_factory

    policy = _default_harness_factory({"agent_kind": "gamescaling"})
    try:
        assert policy.controller_id == "gamescaling"
        assert policy.client.controller_id == "gamescaling"
        assert policy.__class__.__name__ == "GameScalingCPUAdapter"
        assert "Lumine2CPUPolicy" not in {base.__name__ for base in type(policy).__mro__}
    finally:
        import asyncio
        asyncio.run(policy.close())


def test_gamescaling_history_pairs_screenshot_with_confirmed_physical_action():
    import io
    from PIL import Image
    from types import SimpleNamespace

    from agents.gga_adapter import GGAAgentAdapter
    from tools.gga_runtime import discover_official_gga_runtime

    buffer = io.BytesIO()
    Image.new("RGB", (320, 200), "green").save(buffer, format="JPEG")
    screenshot = buffer.getvalue()
    adapter = GGAAgentAdapter(runtime=discover_official_gga_runtime().activate(),
        harness=SimpleNamespace(controller_id="gamescaling", metrics={}))
    adapter._gamescaling_history_frame = {"observation_index": 4,
        "image_bytes": screenshot}
    adapter._finalize_gamescaling_history(SimpleNamespace(
        last_action={"ok": True}, held={"keys": ["ArrowRight"], "buttons": [],
            "pointer": [40, 60]}, info={"width": 320, "height": 200}), {
                "canonical_actions": [{"action": "press_key", "key": "ArrowRight",
                    "duration_ms": 200}], "mode": "cpu"})
    entry = adapter._gamescaling_execution_history[0]
    assert entry["observation_index"] == 4
    assert entry["image_bytes"] == screenshot
    assert entry["confirmed"] is True
    assert "Right" in entry["executed_action"]
    adapter.close()


def test_gamescaling_history_retains_physical_facts_when_encoding_fails(monkeypatch):
    import io
    from PIL import Image
    from types import SimpleNamespace
    from agents.gga_adapter import GGAAgentAdapter
    from tools.gga_runtime import discover_official_gga_runtime

    buffer = io.BytesIO()
    Image.new("RGB", (320, 200), "green").save(buffer, format="JPEG")
    screenshot = buffer.getvalue()
    adapter = GGAAgentAdapter(runtime=discover_official_gga_runtime().activate(),
        harness=SimpleNamespace(controller_id="gamescaling", metrics={}))
    adapter._gamescaling_history_frame = {"observation_index": 6, "image_bytes": screenshot}
    monkeypatch.setattr("agents.gamescaling.encode_gamescaling_execution_windows",
        lambda *args, **kwargs: (_ for _ in ()).throw(ValueError("unsupported actual key")))
    actions = [{"action":"press_key", "key":"UnmappedKey", "duration_ms":100}]
    adapter._finalize_gamescaling_history(SimpleNamespace(last_action={"ok":True},
        held={"keys":["UnmappedKey"],"buttons":[],"pointer":[10,20]},
        info={"width":320,"height":200}), {"canonical_actions":actions})
    entry = adapter._gamescaling_execution_history[0]
    assert entry["image_bytes"] == screenshot
    assert entry["confirmed"] is True
    assert entry["executed_action"] is None
    assert entry["confirmed_execution"]["actions"] == actions
    assert entry["encoding_error"]["type"] == "ValueError"
    adapter.close()


def test_gamescaling_gga_history_expands_long_actions_into_screenshot_paired_windows():
    import io
    from PIL import Image
    from types import SimpleNamespace
    from agents.gga_adapter import GGAAgentAdapter
    from tools.gga_runtime import discover_official_gga_runtime
    buffer = io.BytesIO()
    Image.new("RGB", (320, 200), "green").save(buffer, format="JPEG")
    adapter = GGAAgentAdapter(runtime=discover_official_gga_runtime().activate(),
        harness=SimpleNamespace(controller_id="gamescaling", metrics={}))
    adapter._gamescaling_history_frame = {"observation_index":12,
        "image_bytes":buffer.getvalue()}
    adapter._finalize_gamescaling_history(SimpleNamespace(last_action={"ok":True},
        held={"keys":[],"buttons":[],"pointer":[10,20]},
        info={"width":320,"height":200}), {"canonical_actions":[
            {"action":"press_key", "key":"ArrowRight", "duration_ms":450}]})
    entries = adapter._gamescaling_execution_history
    assert len(entries) == 3
    assert [entry["observation_index"] for entry in entries] == [12,12,12]
    assert all(entry["image_bytes"] == buffer.getvalue() and "Right" in entry["executed_action"]
        for entry in entries)
    adapter.close()


def test_gamescaling_version_is_default_for_its_agent_and_explicit_label_is_preserved():
    from gca.gga_benchmark import latest_registered_version, resolve_registered_version

    version = latest_registered_version("gamescaling")
    assert version == "V10.2.119-gamescaling-shared-spatial-controller"
    assert resolve_registered_version("gamescaling", None) == version
    assert resolve_registered_version("gamescaling",
        "V10.2.110-gamescaling-inference-accounting") == \
        "V10.2.110-gamescaling-inference-accounting"
    assert resolve_registered_version("gamescaling",
        "V10.2.113-closed-loop-feedback") == "V10.2.113-closed-loop-feedback"
    assert resolve_registered_version("gamescaling",
        "V10.2.107-gamescaling-continuous-inference") == \
        "V10.2.107-gamescaling-continuous-inference"
    assert resolve_registered_version("gamescaling", "V10.2.94-gamescaling-independent-cpu-adapter") == \
        "V10.2.94-gamescaling-independent-cpu-adapter"


def test_gamescaling_visual_semantic_request_uses_current_multimodal_image_and_counts_calls():
    from agents.gamescaling import GameScalingProposalClient
    from PIL import Image
    import io

    client = GameScalingProposalClient(base_url="http://vllm.local/v1", model="vision-model")
    image = Image.new("RGB", (40, 30), "white")
    encoded = io.BytesIO()
    image.save(encoded, format="PNG")
    request = {}
    class Response:
        def raise_for_status(self): pass
        def json(self):
            return {"choices":[{"message":{"content":
                '{"entities":[],"resources":[]}'} }],
                "usage":{"prompt_tokens":11,"completion_tokens":3,"total_tokens":14}}
    class Session:
        def post(self, url, **kwargs):
            request.update({"url":url, **kwargs})
            return Response()
    client._semantic_session = Session()
    events = []
    client.trace_writer = type("Writer", (), {"emit":lambda self, kind, payload, **kwargs:
        events.append((kind, payload))})()
    raw = client.analyze_visual_scene(encoded.getvalue(), "move with arrow keys")
    assert '"entities"' in raw
    assert request["url"].endswith("/v1/chat/completions")
    message = request["json"]["messages"][-1]
    assert any(part["type"] == "image_url" for part in message["content"])
    assert "move with arrow keys" in message["content"][0]["text"]
    assert client.metrics["semantic_http_requests"] == 1
    assert client.metrics["semantic_total_tokens"] == 14
    assert [kind for kind, _ in events] == ["model.request.created", "model.response"]
    assert events[-1][1]["request_type"] == "visual_semantic_observation"


def test_gamescaling_async_visual_semantics_attach_to_current_spatial_track():
    import asyncio
    import io
    import json
    import time
    from PIL import Image
    from agents.gamescaling import GameScalingCPUAdapter, GameScalingProposalClient

    image = Image.new("RGB", (100, 100), "white")
    stream = io.BytesIO()
    image.save(stream, format="PNG")
    image_bytes = stream.getvalue()
    client = GameScalingProposalClient()
    client.analyze_visual_scene = lambda *_args: json.dumps({"entities":[{
        "bbox":[.4,.4,.6,.6], "role":"objective", "name":"goal", "confidence":.95}],
        "resources":[]})
    worker = type("Worker", (), {"submit":lambda self, _image, **kwargs:
        (setattr(self, "entities", kwargs["entities"]) or (None, 0))})()
    class Tracker:
        def update(self, _image, *, observation_id, **kwargs):
            return [SimpleNamespace(track_id="track-1", centroid=(50, 50),
                velocity=(0, 0), confidence=.9, bbox=(40,40,60,60),
                last_observation_id=observation_id, last_timestamp_s=kwargs["timestamp_s"])]
    policy = GameScalingCPUAdapter(client=client,
        explorer=SimpleNamespace(), lifecycle=SimpleNamespace(), spatial_worker=worker,
        visual_tracker=Tracker())

    async def run():
        first_time = time.monotonic()
        first = SimpleNamespace(visual_frame=SimpleNamespace(rgb_image=lambda:image),
            image_bytes=image_bytes, episode_id="ep", scene_id="scene", observation_id="o1",
            captured_at_monotonic_s=first_time, t=0.0, action_outcome=None,
            held_state={}, public_info={}, visual_results={})
        policy._update_shared_spatial_state(first)
        await asyncio.sleep(.02)
        second = SimpleNamespace(visual_frame=SimpleNamespace(rgb_image=lambda:image),
            image_bytes=image_bytes, episode_id="ep", scene_id="scene", observation_id="o2",
            captured_at_monotonic_s=first_time+.1, t=.1, action_outcome=None,
            held_state={}, public_info={}, visual_results={})
        policy._update_shared_spatial_state(second)
        return second

    second = asyncio.run(run())
    assert worker.entities[0]["semantic_role"] == "objective"
    assert worker.entities[0]["source_observation_id"] == "o2"
    assert worker.entities[0]["semantic_source_observation_id"] == "o1"
    assert second.visual_results["semantic_entities"][0]["track_id"] == "track-1"


def test_abti_accepts_registered_gamescaling_runtime_configuration():
    from tools.abti.checks import _profile_mismatches
    from gca.gga import OFFICIAL_GAME_ORDER
    config = {"benchmark_version":"V10.2.95-gamescaling-history-grounding-corrections",
        "benchmark_scope":"standard_four_game", "games":list(OFFICIAL_GAME_ORDER),
        "runs":1,"seed":67,"headless":True,"agent":"gamescaling",
        "backend":"OpenAI-compatible vLLM GameScaling API",
        "runtime":{"name":"official-kaggle-gga"},
        "duration_s_per_game":60.0,"model":"gamescaling",
        "gamescaling":{"model":"gamescaling"},"artifact_profile":"lean"}

    assert _profile_mismatches(config) == []


def test_gamescaling_mouse_only_proposal_is_grounded_to_supported_current_target():
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter, GameScalingProposalClient
    from harnesses.cpu import AdaptiveExplorer, ExplorerConfig
    from harnesses.lifecycle import VisualLifecycleManager

    policy = GameScalingCPUAdapter(client=GameScalingProposalClient(),
        explorer=AdaptiveExplorer(ExplorerConfig()),
        lifecycle=VisualLifecycleManager(enabled=True))
    policy._allow_mouse = True
    observation = SimpleNamespace(observation_id="ep:1", episode_id="ep",
        public_info={"controls":"Move the mouse to aim at visible targets",
            "width":320,"height":200}, held_state={"pointer":[20,50]},
        visual_results={"targets":[{"visible":True,"observation_id":"ep:1",
            "episode_id":"ep","x":40,"y":50,"radius":12}]})
    def proposal(x):
        steps = [{"keys":[],"buttons":[],"wheel":0,"x":x,"y":50} for _ in range(6)]
        return SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[{
            "action":"gamescaling_chunk","steps":steps}])))
    try:
        assert policy._gamescaling_proposal_grounded(proposal(40), observation)
        assert not policy._gamescaling_proposal_grounded(proposal(80), observation)
        observation.visual_results["targets"] = []
        assert not policy._gamescaling_proposal_grounded(proposal(40), observation)
    finally:
        import asyncio
        asyncio.run(policy.close())


def test_gamescaling_proposal_is_arbitrated_asynchronously_with_cpu_candidate():
    import asyncio
    import time
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter

    class Client:
        controller_id = "gamescaling"
        metrics = {}
        trace_writer = None
        last_trace = {"gamescaling_observation_id":"ep:1"}
        async def decide(self, _observation):
            return SimpleNamespace(controller_id="gamescaling", decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[{"action":"gamescaling_chunk","steps":[
                    {"keys":["A"],"buttons":[],"wheel":0,"x":160,"y":100}
                    for _ in range(6)]}])))
        async def activate(self, _context): pass
        async def finish_episode(self): pass
        async def close(self): pass
    class Explorer:
        controller_id="cpu-adaptive-explorer-v2"
        _last_signal=SimpleNamespace(new_evidence=True, stagnated=False)
        assessor=SimpleNamespace(last_features=None)
        last_selection_scores=[{"candidate_id":"cpu-action", "final_score":100.0,
            "eligible":True,"rejection_penalty":0.0}]
        async def decide(self,_observation,**_kwargs): return SimpleNamespace()
        def select_from_assessment(self,_observation):
            return SimpleNamespace(candidate_id="cpu-action",decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[{"action":"press_key","key":"A"}])))
        def score_external_candidate(self,_candidate,_context):
            return {"candidate_id":"gs-action","final_score":-100.0,
                "eligible":False,"rejection_penalty":1.0}
    class Lifecycle:
        def reset(self): pass
        def observe(self,*_args,**_kwargs):
            return SimpleNamespace(state="active",action=None,control_required=False,
                evidence=(),source_recognition=None,transition=None)

    policy = GameScalingCPUAdapter(client=Client(), explorer=Explorer(), lifecycle=Lifecycle())
    now = time.monotonic()
    observation = SimpleNamespace(observation_id="ep:1",episode_id="ep",scene_id="scene",
        t=1.0,captured_at_monotonic_s=now,
        public_info={"game_id":"demo","width":320,"height":200,"controls":"Press A to move"},
        visual_frame=object())
    async def run():
        first = await policy.decide(observation)
        for _ in range(20):
            if policy._cached_proposals:
                break
            await asyncio.sleep(0)
        current = SimpleNamespace(**{**vars(observation), "observation_id":"ep:2",
            "captured_at_monotonic_s":time.monotonic()})
        selected = await policy.decide(current)
        await policy.finish_episode()
        return first, selected
    first, selected = asyncio.run(run())
    assert first.controller_id == "gamescaling-cpu-arbitration"
    assert selected.controller_id == "gamescaling"
    assert selected.decision.plan.actions[0]["action"] == "gamescaling_chunk"


def test_gamescaling_selects_newest_hard_valid_screenshot_proposal():
    import asyncio
    import time
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter

    class Client:
        metrics = {}
        trace_writer = None
        last_trace = {}
        async def decide(self, _observation): return SimpleNamespace()
        async def activate(self, _context): pass
        async def finish_episode(self): pass
        async def close(self): pass

    class Explorer:
        _last_signal = SimpleNamespace(new_evidence=True, stagnated=False)
        assessor = SimpleNamespace(last_features=None)
        last_selection_scores = [{"candidate_id":"cpu", "final_score":100.0,
            "eligible":True, "rejection_penalty":0.0}]
        async def decide(self, _observation, **_kwargs): return SimpleNamespace()
        def select_from_assessment(self, _observation):
            return SimpleNamespace(candidate_id="cpu", decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[{"action":"press_key", "key":"A"}])))
        def score_external_candidate(self, _candidate, _context):
            raise RuntimeError("candidate evidence unavailable")

    class Lifecycle:
        def reset(self): pass
        def observe(self, *_args, **_kwargs):
            return SimpleNamespace(state="active", action=None, control_required=False,
                evidence=(), source_recognition=None, transition=None)

    policy = GameScalingCPUAdapter(client=Client(), explorer=Explorer(), lifecycle=Lifecycle())
    now = time.monotonic()
    observation = SimpleNamespace(observation_id="ep:current", episode_id="ep", scene_id="scene",
        t=1.0, captured_at_monotonic_s=now,
        public_info={"game_id":"demo", "width":320, "height":200,
            "controls":"Press A to move"}, visual_frame=object())
    def proposal(key):
        return SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[{
            "action":"gamescaling_chunk", "steps":[{"keys":[key], "buttons":[],
                "wheel":0, "x":160, "y":100} for _ in range(6)]}])))
    policy._cached_proposals = [
        (proposal("A"), {"proposal_id":"older", "request_id":"request-older", "capture_s":now-.2,
            "completed_s":now, "deadline_s":now+1, "generation":policy._request_generation,
            "episode_id":"ep", "scene_id":"scene", "source_context_key":policy._context_key()}),
        (proposal("B"), {"proposal_id":"newer", "request_id":"request-newer", "capture_s":now-.1,
            "completed_s":now, "deadline_s":now+1, "generation":policy._request_generation,
            "episode_id":"ep", "scene_id":"scene", "source_context_key":policy._context_key()}),
    ]
    policy._gamescaling_action_grounded = lambda *_args: True

    async def run():
        selected = await policy.decide(observation, submit_gamescaling=False)
        await policy.finish_episode()
        return selected
    selected = asyncio.run(run())

    assert selected.controller_id == "gamescaling"
    assert selected.decision.plan.actions[0]["steps"][0]["keys"] == ["B"]
    assert selected.request_id == "request-newer"
    assert selected.proposal_id == "newer"
    outcomes = policy.last_trace["gamescaling_arbitration_outcomes"]
    assert {row["proposal_id"]:row["reason"] for row in outcomes} == {
        "older":"superseded_by_newer_source_screenshot",
        "newer":"selected_direct_fresh_proposal"}
    assert {row["proposal_id"]: row["request_id"] for row in outcomes} == {
        "older": "request-older", "newer": "request-newer"}
    assert next(row for row in outcomes if row["proposal_id"] == "newer")["score_error"] == \
        "RuntimeError: candidate evidence unavailable"


def test_gamescaling_yields_a_grounded_model_action_with_imminent_collision_risk():
    import asyncio
    import time
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter

    cpu_action = {"action":"press_key", "key":"ArrowLeft"}
    gs_action = {"action":"gamescaling_chunk", "steps":[
        {"keys":["ArrowRight"], "buttons":[], "wheel":0, "x":160, "y":100}
        for _ in range(6)]}
    class Client:
        metrics = {}; trace_writer = None; last_trace = {}
        async def decide(self, *_args, **_kwargs): return SimpleNamespace()
    class Explorer:
        controller_id = "cpu-adaptive-explorer-v2"
        assessor = SimpleNamespace(last_features=None)
        last_selection_scores = [{"candidate_id":"cpu", "final_score":1.0,
            "eligible":True, "rejection_penalty":0.0,
            "predicted_collision_penalty":0.0}]
        async def decide(self, *_args, **_kwargs): return SimpleNamespace()
        def select_from_assessment(self, _observation):
            return SimpleNamespace(candidate_id="cpu", decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[cpu_action])))
        def score_external_candidate(self, _action, _context):
            return {"candidate_id":"gamescaling", "final_score":100,
                "eligible":True, "predicted_collision_penalty":.6,
                "predicted_minimum_clearance_px":2.0}
    class Lifecycle:
        def observe(self, *_args, **_kwargs):
            return SimpleNamespace(state="active", action=None, evidence=(),
                transition=None, source_recognition=None)

    policy = GameScalingCPUAdapter(client=Client(), explorer=Explorer(),
        lifecycle=Lifecycle())
    policy._update_shared_spatial_state = lambda _obs: None
    async def no_submit(*_args, **_kwargs): pass
    policy._submit_if_due = no_submit
    policy._proposal_is_fresh = lambda *_args, **_kwargs: True
    policy._gamescaling_action_grounded = lambda *_args, **_kwargs: True
    policy._native_action_grounded = lambda *_args, **_kwargs: True
    policy._context_key = lambda: "context|active"
    now = time.monotonic()
    proposal = SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(
        actions=[gs_action])))
    policy._cached_proposals = [(proposal, {"proposal_id":"risky", "request_id":"r1",
        "capture_s":now, "completed_s":now, "episode_id":"ep", "scene_id":"scene"})]
    observation = SimpleNamespace(observation_id="o1", episode_id="ep", scene_id="scene",
        t=1, captured_at_monotonic_s=now, public_info={"controls":"Press arrows to move"})

    selected = asyncio.run(policy.decide(observation))
    assert selected.controller_id == "gamescaling-cpu-arbitration"
    assert selected.decision.plan.actions == [cpu_action]
    assert not policy._cached_proposals


def test_gamescaling_button_and_scroll_permissions_are_independent():
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    policy = GameScalingCPUAdapter(client=SimpleNamespace(metrics={}, last_trace={}, close=lambda:None),
        explorer=SimpleNamespace(), lifecycle=SimpleNamespace())
    policy._allow_mouse = True
    observation = SimpleNamespace(observation_id="o1", episode_id="e1",
        public_info={"controls":"click visible targets; scroll to zoom", "width":100,"height":100},
        held_state={"pointer":[50,50]}, visual_results={"targets":[{"visible":True,
            "observation_id":"o1","x":50,"y":50,"radius":8}]})
    def chunk(**step):
        return {"action":"gamescaling_chunk", "steps":[
            {"keys":[],"buttons":[],"wheel":0,"x":50,"y":50, **step} for _ in range(6)]}
    assert policy._gamescaling_action_grounded(chunk(buttons=["left"]), observation)
    assert not policy._gamescaling_action_grounded(chunk(buttons=["right"]), observation)
    assert policy._gamescaling_action_grounded(chunk(wheel=1), observation)
    observation.public_info["controls"] = "click visible targets"
    assert not policy._gamescaling_action_grounded(chunk(wheel=1), observation)


def test_gamescaling_cpu_mouse_move_scroll_drag_need_controls_and_current_target():
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    policy = GameScalingCPUAdapter(client=SimpleNamespace(metrics={}, last_trace={}, close=lambda:None),
        explorer=SimpleNamespace(), lifecycle=SimpleNamespace())
    policy._allow_mouse = True
    observation = SimpleNamespace(observation_id="o1", episode_id="e1",
        public_info={"controls":"move mouse to aim at target; scroll to zoom; drag objects",
            "width":100,"height":100}, held_state={"pointer":[20,20]},
        visual_results={"targets":[{"visible":True,"observation_id":"o1","x":40,"y":40,
            "radius":10}]})
    assert policy._native_action_grounded({"action":"mouse_move","x":40,"y":40}, observation)
    assert policy._native_action_grounded({"action":"scroll","dy":1,"x":40,"y":40}, observation)
    assert policy._native_action_grounded({"action":"drag","x1":20,"y1":20,
        "x2":40,"y2":40,"button":"left"}, observation)
    assert not policy._native_action_grounded({"action":"mouse_move","x":90,"y":90}, observation)


def test_gamescaling_finish_episode_cancels_pending_request_without_waiting():
    import asyncio
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    class Client:
        metrics={}; last_trace={}
        async def close(self): pass
    async def run():
        policy = GameScalingCPUAdapter(client=Client(), explorer=SimpleNamespace(),
            lifecycle=SimpleNamespace(reset=lambda:None))
        async def pending(_observation):
            await asyncio.Event().wait()
        policy.client.decide = pending
        policy._task = asyncio.create_task(policy.client.decide(None))
        await asyncio.wait_for(policy.finish_episode(), timeout=.05)
        assert policy._task is None and not policy._cached_proposals
    asyncio.run(run())


def test_gamescaling_metrics_mirror_client_inference_counters():
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    client = SimpleNamespace(metrics={"inference_calls":3,"inference_attempts":4,
        "inference_failures":1,"http_requests":4,"model_calls":4}, last_trace={})
    policy = GameScalingCPUAdapter(client=client, explorer=SimpleNamespace(), lifecycle=SimpleNamespace())
    policy._sync_client_metrics()
    assert policy.metrics["inference_calls"] == 3
    assert policy.metrics["gamescaling_inference_failures"] == 1
    assert policy.metrics["model_calls"] == 4


def test_gamescaling_request_trace_records_only_pairs_in_actual_request(monkeypatch):
    import io
    from PIL import Image
    from types import SimpleNamespace
    import agents.gamescaling as module
    from agents.gamescaling import GameScalingProposalClient
    buffer = io.BytesIO()
    Image.new("RGB", (8, 8), "black").save(buffer, format="JPEG")
    class Response:
        def raise_for_status(self): pass
        def json(self):
            return {"choices":[{"message":{"content":"<think></think>"},
                "finish_reason":"stop"}]}
    class Session:
        def post(self, *_args, **_kwargs): return Response()
    monkeypatch.setattr(module, "_image_url", lambda _image: "image-url")
    client = GameScalingProposalClient(history_len=1)
    client.session = Session()
    observation = SimpleNamespace(image_bytes=buffer.getvalue(), observation_id="o4", t=1,
        execution_history=({"observation_index":1,"image_bytes":buffer.getvalue(),
            "executed_action":"A"}, {"observation_index":2,"image_bytes":buffer.getvalue(),
            "executed_action":"B"}, {"observation_index":3,"image_bytes":buffer.getvalue(),
            "executed_action":"C","confirmed":False}))
    client._infer(observation)
    assert client.last_trace["gamescaling_history_observation_indices"] == [2]


def test_gamescaling_deadline_uses_remaining_episode_time():
    import asyncio
    import time
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    class Client:
        metrics={}; last_trace={}
        invalidated = False
        async def decide(self, _observation): await asyncio.Event().wait()
        def invalidate_pending(self): pass
    class Lifecycle:
        def reset(self): pass
    async def run():
        policy = GameScalingCPUAdapter(client=Client(), explorer=SimpleNamespace(), lifecycle=Lifecycle())
        now = time.monotonic()
        obs = SimpleNamespace(observation_id="o", episode_id="e", scene_id="s",
            captured_at_monotonic_s=now, public_info={"remaining_time_s":.2})
        await policy._submit_if_due(obs, now)
        assert policy._task_meta["deadline_s"] <= now + .21
        await policy.finish_episode()
    asyncio.run(run())


def test_gamescaling_request_times_out_at_proposal_deadline_and_resubmits_latest():
    import asyncio
    import time
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    class Client:
        timeout_s = 10.0
        metrics = {}
        last_trace = {}
        trace_writer = None
        def __init__(self): self.calls = []
        async def decide_with_deadline(self, observation, *, timeout_s, request_id):
            self.calls.append((observation.observation_id, timeout_s, request_id))
            await asyncio.Event().wait()
    async def run():
        client = Client()
        policy = GameScalingCPUAdapter(client=client, explorer=SimpleNamespace(),
            lifecycle=SimpleNamespace())
        policy._last_lifecycle_state = "active"
        policy._inference_enabled = True
        now = time.monotonic()
        first = SimpleNamespace(observation_id="o1", episode_id="ep", scene_id="scene",
            captured_at_monotonic_s=now, public_info={"remaining_time_s":.06})
        latest = SimpleNamespace(observation_id="o2", episode_id="ep", scene_id="scene",
            captured_at_monotonic_s=now+.01, public_info={"remaining_time_s":.5})
        policy._latest_observation = first
        await policy._submit_if_due(first, now)
        for _ in range(20):
            if client.calls:
                break
            await asyncio.sleep(0)
        assert client.calls[0][1] <= .061
        policy._latest_observation = latest
        for _ in range(200):
            if len(client.calls) >= 2:
                break
            await asyncio.sleep(.005)
        assert [call[0] for call in client.calls[:2]] == ["o1", "o2"]
        assert policy.metrics["gamescaling_deadline_timeouts"] == 1
        policy._invalidate_proposals()
        await asyncio.sleep(0)
    asyncio.run(run())


def test_gamescaling_skips_requests_after_observation_or_episode_deadline():
    import asyncio
    import time
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    class Client:
        metrics = {}; last_trace = {}; timeout_s = 1.0
        async def decide(self, _observation): raise AssertionError("expired request submitted")
    policy = GameScalingCPUAdapter(client=Client(), explorer=SimpleNamespace(),
        lifecycle=SimpleNamespace())
    now = time.monotonic()
    stale = SimpleNamespace(observation_id="old", episode_id="ep", scene_id="s",
        captured_at_monotonic_s=now-2.0, public_info={})
    asyncio.run(policy._submit_if_due(stale, now))
    assert policy._task is None
    assert policy._last_submitted_observation_id is None
    expired_episode = SimpleNamespace(observation_id="ended", episode_id="ep", scene_id="s",
        captured_at_monotonic_s=now, public_info={"remaining_time_s":0})
    asyncio.run(policy._submit_if_due(expired_episode, now))
    assert policy._task is None


def test_gamescaling_completion_time_and_context_gate_proposal_cache():
    import asyncio
    import time
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    class Explorer:
        def _context_key(self, _features): return "current-context"
        assessor = SimpleNamespace(last_features=None)
    class Client:
        metrics = {}; last_trace = {}; trace_writer = None
    class Trace:
        def __init__(self): self.events = []
        def emit(self, kind, payload, **_kwargs): self.events.append((kind, payload))
    async def run():
        client, explorer = Client(), Explorer()
        policy = GameScalingCPUAdapter(client=client, explorer=explorer,
            lifecycle=SimpleNamespace())
        trace = Trace()
        policy.trace_writer = trace
        policy._last_lifecycle_state = "active"
        policy._inference_enabled = False
        now = time.monotonic()
        observation = SimpleNamespace(observation_id="current", episode_id="ep", scene_id="s",
            captured_at_monotonic_s=now, public_info={})
        policy._latest_observation = observation
        proposal = SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[
            {"action":"press_key", "key":"A"}])))
        task = asyncio.get_running_loop().create_future()
        task.set_result(proposal)
        policy._task = task
        meta = {"observation_id":"source", "request_id":"late-request",
            "capture_s":now-.01, "deadline_s":now-.001, "generation":policy._request_generation,
            "proposal_generation":policy._proposal_generation, "episode_id":"ep", "scene_id":"s",
            "source_context_key":"current-context"}
        policy._task_meta = dict(meta)
        policy._inference_request_completed(task)
        assert not policy._cached_proposals
        outcome = next(payload for kind, payload in trace.events if kind == "gamescaling.arbitration")
        assert outcome["request_id"] == "late-request"
        assert outcome["reason"] == "expired_or_context_changed"
        # Fresh time alone cannot rescue a response whose originating context changed.
        explorer._context_key = lambda _features: "different-context"
        policy._task = asyncio.get_running_loop().create_future()
        task2 = policy._task
        task2.set_result(proposal)
        policy._task_meta = {**meta, "request_id":"context-request",
            "capture_s":now, "deadline_s":time.monotonic()+1,
            "source_context_key":"old-context"}
        policy._inference_request_completed(task2)
        assert not policy._cached_proposals
        assert any(payload.get("request_id") == "context-request"
            for kind, payload in trace.events if kind == "gamescaling.arbitration")
    asyncio.run(run())


def test_gamescaling_cache_capacity_eviction_emits_request_and_proposal_ids():
    import asyncio
    import time
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    class Client:
        metrics = {}; last_trace = {}; trace_writer = None
    class Trace:
        def __init__(self): self.events = []
        def emit(self, kind, payload, **_kwargs): self.events.append((kind, payload))
    async def run():
        policy = GameScalingCPUAdapter(client=Client(), explorer=SimpleNamespace(),
            lifecycle=SimpleNamespace())
        trace = Trace()
        policy.trace_writer = trace
        policy._last_lifecycle_state = "active"
        policy._inference_enabled = False
        capture = time.monotonic()
        policy._latest_observation = SimpleNamespace(observation_id="current", episode_id="ep",
            scene_id="s", captured_at_monotonic_s=capture, public_info={})
        for index in range(9):
            proposal = SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[
                {"action":"press_key", "key":"A"}])))
            task = asyncio.get_running_loop().create_future()
            task.set_result(proposal)
            policy._task = task
            policy._task_meta = {"observation_id":f"o{index}", "request_id":f"r{index}",
                "capture_s":capture, "deadline_s":capture+2, "generation":policy._request_generation,
                "proposal_generation":policy._proposal_generation, "episode_id":"ep", "scene_id":"s",
                "source_context_key":policy._context_key()}
            policy._inference_request_completed(task)
        assert len(policy._cached_proposals) == 8
        evicted = next(payload for kind, payload in trace.events
            if kind == "gamescaling.arbitration" and
            payload.get("reason") == "proposal_cache_capacity_eviction")
        assert evicted["request_id"] == "r0"
        assert evicted["proposal_id"]
        assert evicted["selected"] is False
    asyncio.run(run())


def test_gamescaling_proposal_freshness_checks_capture_deadline_episode_scene_and_context():
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    class Explorer:
        context = "state-a"
        def _context_key(self, _features): return self.context
    explorer = Explorer()
    policy = GameScalingCPUAdapter(client=SimpleNamespace(metrics={}, last_trace={}),
        explorer=explorer, lifecycle=SimpleNamespace())
    policy._request_generation = 3
    observation = SimpleNamespace(captured_at_monotonic_s=10.5, episode_id="e",
        scene_id="s", public_info={})
    meta = {"capture_s":10.0,"deadline_s":11.0,"generation":3,"episode_id":"e",
        "scene_id":"s","source_context_key":"state-a"}
    assert policy._proposal_is_fresh(meta, observation, now_monotonic_s=10.6)
    assert not policy._proposal_is_fresh(meta, observation, now_monotonic_s=11.1)
    explorer.context = "state-b"
    assert not policy._proposal_is_fresh(meta, observation, now_monotonic_s=10.6)
    assert policy._contexts_compatible(
        "ctx|objective=collect|lifecycle=active|target=left|movement=up",
        "ctx|objective=collect|lifecycle=active|target=right|movement=down")
    assert not policy._contexts_compatible(
        "ctx|objective=collect|lifecycle=active|target=left",
        "ctx|objective=escape|lifecycle=active|target=left")


def test_gamescaling_cpu_and_model_candidates_require_the_same_explicit_finite_eligibility():
    from agents.gamescaling import GameScalingCPUAdapter
    eligible = {"eligible":True,"final_score":.25}
    assert GameScalingCPUAdapter._candidate_is_eligible(eligible)
    assert not GameScalingCPUAdapter._candidate_is_eligible({"final_score":.25})
    assert not GameScalingCPUAdapter._candidate_is_eligible({"eligible":1,"final_score":.25})
    assert not GameScalingCPUAdapter._candidate_is_eligible({"eligible":True,"final_score":float("nan")})


def test_gamescaling_lifecycle_uncertainty_keeps_pending_request_and_continues_inference():
    import asyncio
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    class Client:
        metrics={}; last_trace={}
        invalidated = False
        async def decide(self, _observation): await asyncio.Event().wait()
        def invalidate_pending(self): self.invalidated = True
    class Explorer:
        assessor=SimpleNamespace(last_features=None)
        async def decide(self, *_args, **_kwargs): pass
    class Lifecycle:
        transition = None
        state = "unknown"
        def observe(self, *_args, **_kwargs):
            return SimpleNamespace(state=self.state, action={"action":"wait"}, evidence=(), transition=None)
        def reset(self): pass
    async def run():
        client = Client()
        policy = GameScalingCPUAdapter(client=client, explorer=Explorer(), lifecycle=Lifecycle())
        observation = SimpleNamespace(observation_id="o", episode_id="e", scene_id="s",
            public_info={}, t=1)
        result = await policy.decide(observation, submit_gamescaling=False)
        assert result.controller_id == "gamescaling-cpu-lifecycle"
        assert policy._task is not None and not client.invalidated
        assert policy._task_meta["observation_id"] == "o"
        assert policy.last_trace["execution_lifecycle_owner"] == "cpu-lifecycle"
        pending_task = policy._task
        policy.lifecycle.state = "menu"
        next_observation = SimpleNamespace(observation_id="o2", episode_id="e", scene_id="s",
            public_info={}, t=1.2)
        await policy.decide(next_observation, submit_gamescaling=False)
        assert policy._task is pending_task
        assert policy._task_meta["observation_id"] == "o"
        await policy.finish_episode()
    asyncio.run(run())


def test_gamescaling_retries_after_failed_and_empty_requests_with_latest_observation_history():
    import asyncio
    import time
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter

    class Client:
        metrics = {}
        last_trace = {}
        timeout_s = 3.0
        def __init__(self):
            self.observations = []
            self.releases = [asyncio.Event() for _ in range(4)]
        async def decide(self, observation):
            index = len(self.observations)
            self.observations.append(observation)
            await self.releases[index].wait()
            if index == 0:
                raise TimeoutError("first request timed out")
            return SimpleNamespace(decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[])))
    class Explorer:
        assessor = SimpleNamespace(last_features=None)
        async def decide(self, *_args, **_kwargs): pass
    class Lifecycle:
        def observe(self, *_args, **_kwargs):
            return SimpleNamespace(state="unknown", action={"action":"wait"},
                evidence=(), transition=None)
        def reset(self): pass

    async def run():
        client = Client()
        policy = GameScalingCPUAdapter(client=client, explorer=Explorer(), lifecycle=Lifecycle())
        policy._spatial_image = lambda _observation: None
        now = time.monotonic()
        first = SimpleNamespace(observation_id="o1", episode_id="e", scene_id="s",
            captured_at_monotonic_s=now, image_bytes=b"frame-1", execution_history=(),
            public_info={}, t=1)
        latest_history = ({"observation_index": 7, "image_bytes": b"history-7",
            "executed_action":"confirmed-action-7", "confirmed":True},)
        latest = SimpleNamespace(observation_id="o2", episode_id="e", scene_id="s",
            captured_at_monotonic_s=now+.2, image_bytes=b"frame-2",
            execution_history=latest_history, public_info={}, t=1.2)
        await policy.decide(first, submit_gamescaling=False)
        await asyncio.sleep(0)
        await policy.decide(latest, submit_gamescaling=False)
        client.releases[0].set()
        async def wait_for_count(count):
            for _ in range(100):
                if len(client.observations) >= count:
                    return
                await asyncio.sleep(0)
            raise AssertionError(f"expected {count} inference requests")
        await wait_for_count(2)
        assert [item.observation_id for item in client.observations[:2]] == ["o1", "o2"]
        assert client.observations[1].image_bytes == b"frame-2"
        assert client.observations[1].execution_history == latest_history
        assert policy._task_meta["observation_id"] == "o2"
        client.releases[1].set()
        await wait_for_count(3)
        assert client.observations[2].observation_id == "o2"
        assert client.observations[2].execution_history == latest_history
        await policy.finish_episode()
    asyncio.run(run())


def test_gamescaling_worker_response_after_invalidation_cannot_overwrite_new_episode_trace(monkeypatch):
    import io
    import threading
    from concurrent.futures import ThreadPoolExecutor
    from PIL import Image
    from types import SimpleNamespace
    import agents.gamescaling as module
    from agents.gamescaling import GameScalingProposalClient
    buffer = io.BytesIO()
    Image.new("RGB", (8, 8), "black").save(buffer, format="JPEG")
    started, release = threading.Event(), threading.Event()
    class Response:
        def raise_for_status(self): pass
        def json(self):
            return {"choices":[{"message":{"content":"<think></think>"},
                "finish_reason":"stop"}]}
    class Session:
        def post(self, *_args, **_kwargs):
            started.set()
            assert release.wait(2)
            return Response()
    monkeypatch.setattr(module, "_image_url", lambda _image: "image-url")
    client = GameScalingProposalClient()
    class Trace:
        def __init__(self): self.events = []
        def emit(self, kind, payload, **kwargs): self.events.append((kind, payload, kwargs))
    trace = Trace()
    client.trace_writer = trace
    client.session = Session()
    observation = SimpleNamespace(image_bytes=buffer.getvalue(), observation_id="old", t=1)
    with ThreadPoolExecutor(max_workers=1) as executor:
        result = executor.submit(client._infer, observation)
        assert started.wait(1)
        client.invalidate_pending()
        client.last_trace = {"gamescaling_observation_id":"new"}
        release.set()
        result.result(timeout=2)
    assert client.last_trace == {"gamescaling_observation_id":"new"}
    response = next(row[1] for row in trace.events if row[0] == "model.response")
    assert response["request_id"]
    assert response["proposal_disposition"] == "invalidated"


def test_gamescaling_uses_ranked_exploration_fallback_when_selected_candidate_empty():
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    action = {"action":"press_key", "key":"A"}
    class Explorer:
        candidates=[action]
        last_selection_scores=[{"candidate_id":"candidate-a","final_score":.7,
            "eligible":True,"rejection_penalty":0.0}]
        def _action_id(self, _index, _candidate): return "candidate-a"
        def select_from_assessment(self, _observation):
            return SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[])))
    policy = GameScalingCPUAdapter(client=SimpleNamespace(metrics={}, last_trace={}),
        explorer=Explorer(), lifecycle=SimpleNamespace())
    fallback = policy._exploration_fallback(SimpleNamespace(),
        SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[]))))
    assert fallback == [action]


def test_all_offline_gameplay_variants_are_available_in_the_runtime_adapter():
    from tools._gcastarter_eval.prompts import load_variant
    from agents._gcastarter.json_prompt_adapter import load_gameplay_profile

    for name in "ABCDEFG":
        runtime = load_gameplay_profile(name)
        configured = load_variant(name)
        assert runtime["prompt_template"] == configured["prompt_template"]
        assert runtime["reasoning"] == configured["reasoning"]
        assert runtime["temperature"] == configured["temperature"]
        assert runtime["max_tokens"] == configured["max_tokens"]


def test_variant_a_single_action_schema_converts_to_six_native_steps():
    from agents._gcastarter.json_prompt_adapter import parse_json_action, schema_for_controls

    schema = schema_for_controls("A", {"ArrowRight", "Space"}, allow_mouse=False)
    assert schema["properties"]["keys"]["items"]["enum"] == ["ArrowRight", "Space"]
    assert schema["properties"]["mouse_buttons"]["maxItems"] == 0
    action = parse_json_action({"keys": ["ArrowRight"], "mouse_dx": 0, "mouse_dy": 0,
        "mouse_buttons": [], "scroll": 0}, allowed_keys={"ArrowRight", "Space"},
        allow_mouse=False, viewport=(320, 200), schema=schema)
    assert action.steps == [["Right"]] * 6


def test_variant_c_enables_thinking_from_its_configured_profile():
    import asyncio
    import io
    import json
    from PIL import Image
    from agents.gamescaling import GameScalingProposalClient

    context = SimpleNamespace(game=SimpleNamespace(game_id="off_line", game_name="Off Line",
        description="Stay on the line.", player=SimpleNamespace(
            context=SimpleNamespace(control_notes="Arrow keys."), controls=SimpleNamespace(
                allowed_keys={"ArrowRight"}, lifecycle_keys=set(), allow_clicks=False))))
    client = GameScalingProposalClient(model="Qwen/Qwen3.5-0.8B",
                                      json_action_prompt_variant="C")
    asyncio.run(client.activate(context))
    body = {}

    class Response:
        def raise_for_status(self): pass
        def json(self):
            action = {"steps": [{"keys": [], "mouse_buttons": []} for _ in range(6)],
                "mouse_dx": 0, "mouse_dy": 0, "scroll": 0}
            return {"choices": [{"message": {"content": json.dumps(action)}}]}

    class Session:
        def post(self, _url, *, json, **_kwargs):
            body.update(json)
            return Response()

    client.session = Session()
    image = io.BytesIO()
    Image.new("RGB", (32, 32), "white").save(image, format="JPEG")
    client._infer(SimpleNamespace(image_bytes=image.getvalue(), execution_history=[],
        public_info={"width": 32, "height": 32}, held_state={}, t=1.0,
        observation_id="obs", observation_index=1, episode_id="ep"))
    assert body["chat_template_kwargs"] == {"enable_thinking": True}
    assert body["max_tokens"] == 512
