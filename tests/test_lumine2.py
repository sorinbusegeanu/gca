from __future__ import annotations

import io
from types import SimpleNamespace

import pytest
import requests
from PIL import Image

from agents.lumine2 import (
    Lumine2Client,
    _KEYS,
    build_lumine_prompt,
    parse_lumine_output,
    translate_lumine_actions,
)
from agents.gga_adapter import canonical_actions_to_gga
from agents.gga_adapter import GGAAgentAdapter
from gca.benchmark import parser as benchmark_parser
from gca.gga_benchmark import _resolve_version_execution_profile, _version_execution_profile
from tools.gga_runtime import discover_official_gga_runtime


ROOT = __import__("pathlib").Path(__file__).resolve().parents[1]

_PROMPT_GAME_INFO = {
    "asteroid_capitalist": {
        "title": "Asteroid Capitalist", "genre": "Action",
        "description": "Destroy rival ships and maximize dollars earned from kills.",
        "controls": "Move with WASD or arrows; aim with the mouse; hold LB to fire.",
    },
    "blarglike": {
        "title": "Blarglike: Ascend. Detonate. Bloom.", "genre": "Adventure",
        "description": "Gather nutrients and batteries, descend before battery runs out.",
        "controls": "Move one grid step with the arrow keys.",
    },
    "cavebots": {
        "title": "Cavebots", "genre": "Strategy",
        "description": "Dig out from the Core and defend it from mutant attacks.",
        "controls": "Click to dig; right-click to move the Core; press Q, W, E, or R to build.",
    },
    "off_line": {
        "title": "Off Line", "genre": "Racing",
        "description": "Stay on the green line, collect blue healing squares, and avoid orange squares.",
        "controls": "Press Space to start; steer with the arrow keys.",
    },
}


def _jpeg(color: str = "black", size: tuple[int, int] = (320, 200)) -> bytes:
    buffer = io.BytesIO()
    Image.new("RGB", size, color).save(buffer, format="JPEG")
    return buffer.getvalue()


def test_lumine_parser_preserves_six_slices_and_canonical_keys():
    raw = (
        "<|action_start|>6 -3 0<|action_sep|>W Shift"
        "<|action_sep|>W Shift<|action_sep|>W"
        "<|action_sep|><|action_sep|><|action_sep|>Right<|action_end|>"
    )

    thought, actions = parse_lumine_output(raw)

    assert thought == ""
    assert len(actions) == 6
    assert actions[0][1] == ["w", "shift"]
    assert actions[1][1] == ["w", "shift"]
    assert actions[5][1] == ["right"]
    assert sum(item[0][0] for item in actions) == 6
    assert sum(item[0][1] for item in actions) == -3


def test_lumine_parser_keeps_thought_separate():
    thought, actions = parse_lumine_output(
        "<|thought_start|>replan<|thought_end|>"
        "<|action_start|>0 0 0<|action_sep|>A<|action_end|>"
    )

    assert thought == "replan"
    assert len(actions) == 6
    assert actions[0][1] == ["a"]


def test_lumine_parser_matches_official_client_reference():
    import importlib.util
    import os

    reference_path = __import__("pathlib").Path(os.environ.get(
        "LUMINE2_CLIENT_ROOT", "/home/zodrak/Lumine2/client"
    )) / "lumine2_client/model/action_protocol.py"
    if not reference_path.is_file():
        pytest.skip("Set LUMINE2_CLIENT_ROOT to the official Lumine 2 client checkout")
    spec = importlib.util.spec_from_file_location("lumine2_reference_action_protocol", reference_path)
    reference = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reference)

    accepted = [
        "<|action_start|>6 -3 0<|action_sep|>W Shift<|action_sep|>W Shift"
        "<|action_sep|>W<|action_sep|><|action_sep|><|action_sep|>Right<|action_end|>",
        "<think>discard this</think><|im_start|><|thought_start|>replan<|thought_end|>"
        "<|action_start|>0 0 0<|action_sep|>RCtrl Left<|action_end|>",
        "<|action_start|>0 0 0<|action_sep|><|action_end|>",
    ]
    rejected = [
        "<|action_start|>0 0 0<|action_sep|>W<|action_sep|>A<|action_end|>tail",
        "<|action_start|>10001 0 0<|action_sep|>W<|action_end|>",
        "<|action_start|>0 0 121<|action_sep|>W<|action_end|>",
        "<|action_start|>0 0 0<|action_sep|>notakey<|action_end|>",
        "<|action_start|>0 0 0<|action_sep|>W<|action_sep|>A<|action_sep|>D"
        "<|action_sep|>S<|action_sep|>Q<|action_sep|>E<|action_sep|>X<|action_end|>",
    ]
    for raw in accepted:
        expected_thought, expected_actions = reference.parse_output(raw)
        thought, actions = parse_lumine_output(raw)
        normalized = [(mouse, [_canonical_reference_key(key) for key in keys])
                      for mouse, keys in expected_actions]
        assert (thought, actions) == (expected_thought, normalized)
    for raw in rejected:
        with pytest.raises(ValueError):
            reference.parse_output(raw)
        with pytest.raises(ValueError):
            parse_lumine_output(raw)


def _canonical_reference_key(name):
    from agents.lumine2 import _canonical_key
    return _canonical_key(name)


@pytest.mark.parametrize("game_id", [
    "asteroid_capitalist", "blarglike", "cavebots", "off_line",
])
@pytest.mark.parametrize("reasoning", [False, True])
def test_lumine_game_prompt_uses_public_metadata_and_official_mode(game_id, reasoning):
    prompt = build_lumine_prompt(game_id=game_id, reasoning=reasoning,
        public_info=_PROMPT_GAME_INFO[game_id], history_rounds=5)

    assert f"**Current game**\n{_PROMPT_GAME_INFO[game_id]['title']}" in prompt
    assert "<instruction>" not in prompt
    assert "<history_rounds>" not in prompt
    assert "6 time slices spaced 33 ms apart" in prompt
    if reasoning:
        assert "**Operating mode**\nAdaptive Thinking" in prompt
        assert "Up to 5 previous reasoning rounds" in prompt
    else:
        assert "**Operating mode**\nInstant" in prompt
        assert "Up to " not in prompt


def test_lumine_prompt_is_composed_from_public_metadata_for_unseen_games():
    prompt = build_lumine_prompt(
        game_id="new-game-17", reasoning=False,
        public_info={
            "title": "New Public Game", "genre": "Puzzle",
            "description": "Match symbols and reach the exit.",
            "controls": "Use A and D to move; press Space to interact.",
        },
    )

    assert "**Current game**\nNew Public Game" in prompt
    assert "**Genre**\nPuzzle" in prompt
    assert "Use A and D to move; press Space to interact." in prompt
    assert "Match symbols and reach the exit." in prompt
    assert "**Current objective**\nMatch symbols and reach the exit." in prompt
    assert "<instruction>" not in prompt


def test_lumine_dynamic_prompt_maps_public_click_controls_to_action_slices():
    info = {
        "title": "Asteroid Capitalist",
        "description": "Destroy rivals and maximize dollars earned from kills.",
        "controls": "Click Play to start. Move the mouse to aim and hold the left mouse button to fire.",
    }
    prompt = build_lumine_prompt(game_id="asteroid_capitalist", reasoning=True,
        public_info=info, history_rounds=5)

    assert "left mouse button maps to LB" in prompt
    assert "move the pointer toward the visible target using relative dx/dy" in prompt
    assert "include LB in the action slice that performs the click" in prompt
    assert "include LB in each consecutive slice where it must stay held" in prompt
    assert "center of that button's visible rectangle" in prompt
    assert "Check the next image to confirm the screen changed" in prompt
    assert "track each relative dx/dy movement from that position" in prompt
    assert "do not repeat clicks at the same position" in prompt
    assert "Measure dx/dy in pixels of the image you see" in prompt
    assert "Do not calculate movement in native viewport pixels" in prompt
    assert prompt.count(info["description"]) == 1
    assert "Click Play to start." in prompt


def test_lumine_prompt_falls_back_to_visual_inference_with_partial_metadata():
    prompt = build_lumine_prompt(
        game_id="unknown-game", reasoning=True, history_rounds=5,
        public_info={"controls": "Press Enter to begin."},
    )

    assert "**Current game**\nunknown-game" in prompt
    assert "Press Enter to begin." in prompt
    assert "Infer the game's objective from the visible screen" in prompt
    assert "<history_rounds>" not in prompt


def test_lumine_prompt_uses_shared_base_and_official_modes_without_game_files():
    from agents.lumine2_prompt import build_lumine_prompt

    prompt = build_lumine_prompt(
        game_id="new-game", reasoning=False,
        public_info={"title": "A game", "description": "Reach the goal."},
    )

    assert "**Current game**\nA game" in prompt
    assert "**Operating mode**\nInstant" in prompt
    assert "6 time slices spaced 33 ms apart" in prompt


def test_lumine_game_prompts_copy_the_official_cyberpunk_shared_body():
    import hashlib
    from agents.lumine2_prompt import BASE_PROMPT_PATH

    body = BASE_PROMPT_PATH.read_text(encoding="utf-8").rstrip()
    assert hashlib.sha256(body.encode()).hexdigest() == (
        "d3075f020e000590510229155b9238fb4ac541046450e0322e24c9cbcb3052e1"
    )


def test_lumine_game_prompts_cover_public_controls_and_game_mechanics():
    prompts = {
        game_id: build_lumine_prompt(game_id=game_id, reasoning=False,
                                      public_info=info)
        for game_id, info in _PROMPT_GAME_INFO.items()
    }
    assert "Move with WASD or arrows" in prompts["asteroid_capitalist"]
    assert "hold LB to fire" in prompts["asteroid_capitalist"]
    assert "Move one grid step with the arrow keys" in prompts["blarglike"]
    assert "battery runs out" in prompts["blarglike"]
    assert "Click to dig" in prompts["cavebots"]
    assert "press Q, W, E, or R to build" in prompts["cavebots"]
    assert "steer with the arrow keys" in prompts["off_line"]
    assert "avoid orange squares" in prompts["off_line"]


def test_lumine_game_prompt_uses_concrete_game_objective_and_placeholder_values():
    prompt = build_lumine_prompt(
        game_id="blarglike", reasoning=True, history_rounds=15,
        public_info=_PROMPT_GAME_INFO["blarglike"],
    )
    assert "Blarglike: Ascend. Detonate. Bloom." in prompt
    assert "before battery runs out" in prompt
    assert "Up to 15 previous reasoning rounds" in prompt


def test_lumine_prompt_allows_explicit_objective_override():
    prompt = build_lumine_prompt(
        game_id="off_line", instruction="Follow the green line.", reasoning=False,
        public_info=_PROMPT_GAME_INFO["off_line"],
    )
    assert "**Current objective**\nFollow the green line." in prompt


@pytest.mark.parametrize(("game_id", "objective_start"), [
    ("asteroid_capitalist", "Click Play to start or restart"),
    ("off_line", "Press Space to start or restart"),
])
def test_lumine_game_objective_names_its_start_control(game_id, objective_start):
    prompt = build_lumine_prompt(game_id=game_id, reasoning=False,
        public_info={"title": game_id.replace("_", " "), "description": objective_start,
                     "controls": objective_start})
    assert objective_start in prompt


def test_lumine_prompt_accepts_unknown_game_id_without_game_prompt_file():
    prompt = build_lumine_prompt(
        game_id="not-a-practice-game", reasoning=False,
        public_info={"title": "Unseen Game", "description": "Find the exit."},
    )
    assert "**Current game**\nUnseen Game" in prompt
    assert "Find the exit." in prompt


def test_lumine_prompt_rejects_missing_shared_base(tmp_path, monkeypatch):
    import agents.lumine2_prompt as prompt_module

    monkeypatch.setattr(prompt_module, "BASE_PROMPT_PATH", tmp_path / "missing.txt")
    with pytest.raises(ValueError, match="Missing shared Lumine prompt body"):
        prompt_module.build_lumine_prompt(game_id="blarglike", reasoning=False)


def test_lumine_bundled_mode_templates_match_official_client_files():
    from agents.lumine2_prompt import LUMINE_PROMPT_ROOT
    import hashlib
    import os

    official_hashes = {
        "instant": "07f82b43ddcee1191ceeffa57825aa9ce2fe9a84911591fe5d0318d765fda514",
        "reasoning": "6cea7dc957df731d9543216bec4520491ee32df6795680e4f3112def9cf87fe8",
    }
    client_prompts = __import__("pathlib").Path(os.environ.get(
        "LUMINE2_CLIENT_ROOT", "/home/zodrak/Lumine2/client"
    )) / "prompts"
    for mode in ("instant", "reasoning"):
        bundled = (LUMINE_PROMPT_ROOT / "modes" / f"{mode}.en.txt").read_bytes()
        assert hashlib.sha256(bundled).hexdigest() == official_hashes[mode]
        official_path = client_prompts / "modes" / f"{mode}.en.txt"
        if official_path.is_file():
            assert bundled == official_path.read_bytes()


def test_lumine_chunk_becomes_six_timed_gga_steps_without_forced_release():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    action = translate_lumine_actions(
        [((0, 0, 0), ["w"])] * 6,
        pointer=(100, 80),
        width=320,
        height=200,
    )

    gga_action = canonical_actions_to_gga(
        [action], runtime=runtime, width=320, height=200
    )

    assert gga_action.tool == "sequence"
    assert len(gga_action.params["steps"]) == 6
    assert [step["duration_ms"] for step in gga_action.params["steps"]] == [33] * 6
    assert all(step["keys"] == ["w"] for step in gga_action.params["steps"])
    assert gga_action.params["steps"][-1]["x"] == 100
    runtime.protocol.validate(gga_action.tool, gga_action.params, 320, 200)


def test_arrow_control_games_preserve_official_lumine_wasd_keys():
    action = translate_lumine_actions(
        [((0, 0, 0), ["d"])] * 6,
        pointer=(100, 80), width=320, height=200,
        controls="use the arrow keys for one grid step per press",
    )

    assert all(step["keys"] == ["d"] for step in action["steps"])


def test_lumine_mouse_delta_scales_from_screenshot_to_viewport():
    action = translate_lumine_actions(
        [((10, -10, 0), [])] * 6, pointer=(50, 40), width=320, height=200,
        screenshot_size=(640, 400))
    assert action["steps"][0]["x"] == 55
    assert action["steps"][0]["y"] == 35


def test_lumine_wheel_uses_gga_scroll_tool_with_official_sign():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    action = translate_lumine_actions(
        [((0, 0, 2), [])] + [((0, 0, 0), [])] * 5,
        pointer=(80, 60), width=320, height=200)
    gga_action = canonical_actions_to_gga([action], runtime=runtime, width=320, height=200)
    assert gga_action.tool == "scroll"
    assert gga_action.params["x"] == 80 and gga_action.params["y"] == 60
    assert gga_action.params["dy"] == -2


def test_lumine_wheel_dispatch_is_recorded_as_physical_gga_input():
    from agents.gga_adapter import _physical_input_events
    action = translate_lumine_actions(
        [((0, 0, -3), [])] + [((0, 0, 0), [])] * 5,
        pointer=(80, 60), width=320, height=200)
    events = _physical_input_events((action,), {
        "tool": "scroll", "execution_id": "lumine-wheel-1",
        "submitted_at_monotonic_s": 10.0, "viewport_width": 320,
        "viewport_height": 200,
    }, {"ok": True, "frame": 20}, 11.0, fps=20, frame=20,
        program=())
    wheel = [event for event in events if event.get("event") == "wheel"]
    assert len(wheel) == 1
    assert wheel[0]["delta_y"] == 3


def test_all_lumine_keyboard_mappings_are_accepted_by_gga_protocol():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    invalid = [
        (native, gga) for native, gga in _KEYS.items()
        if native not in {"LB", "RB", "MB"} and not runtime.protocol.valid_key(gga)
    ]

    assert invalid == []


def test_lumine_client_uses_reset_health_and_official_request_fields(monkeypatch):
    calls = []

    class Response:
        content = b'{"choices":[{"message":{"content":"reply"}}]}'
        headers = {}

        def raise_for_status(self):
            return None

        def __init__(self, health):
            self.health = health

        def json(self):
            if self.health:
                return {"reasoning": True, "force_thinking_steps": 0,
                        "action_window_frames": 6, "max_len": 128,
                        "reasoning_history_rounds": 2}
            return {"choices": [{"message": {"content": "reply"}}],
                    "reasoning_context": {"history": []}}

    class Session:
        def get(self, url, **kwargs):
            calls.append(("GET", url, kwargs))
            return Response(True)

        def post(self, url, **kwargs):
            calls.append(("POST", url, kwargs))
            return Response(url.endswith("/health"))

        def close(self):
            pass

    monkeypatch.setattr("agents.lumine2.requests.Session", Session)
    client = Lumine2Client("http://localhost:8000/v1/chat/completions", "Lumine2")
    client.check_server_config()
    client.reset()
    client.complete([{"role": "system", "content": "prompt"}], observation_index=4)

    assert [item[:2] for item in calls] == [
        ("GET", "http://localhost:8000/health"),
        ("POST", "http://localhost:8000/reset"),
        ("POST", "http://localhost:8000/v1/chat/completions"),
    ]
    payload = __import__("json").loads(calls[-1][2]["data"])
    assert payload["include_reasoning_context"] is True
    assert payload["messages"][-1]["observation_index"] == 4
    client.server_reasoning = False
    client.complete([{"role": "system", "content": "prompt"}])
    instant_payload = __import__("json").loads(calls[-1][2]["data"])
    assert instant_payload["action_only"] is True
    assert "include_reasoning_context" not in instant_payload
    client.close()


def test_lumine_reset_retries_when_server_inference_slot_is_busy(monkeypatch):
    import requests

    statuses = iter((409, 200))
    calls = []

    class Response:
        def __init__(self, status_code):
            self.status_code = status_code

        def raise_for_status(self):
            if self.status_code >= 400:
                raise requests.HTTPError(response=self)

    class Session:
        def post(self, url, **kwargs):
            calls.append(url)
            return Response(next(statuses))

        def close(self):
            pass

    monkeypatch.setattr("agents.lumine2.requests.Session", Session)
    monkeypatch.setattr("agents.lumine2.time.sleep", lambda _seconds: None)
    client = Lumine2Client("http://localhost:8000", "Lumine2")

    client.reset()

    assert calls == ["http://localhost:8000/reset"] * 2


def test_lumine_reset_fails_actionably_when_server_stays_busy(monkeypatch):
    import requests

    calls = []

    class Response:
        status_code = 409

        @staticmethod
        def json():
            return {"detail": "Model inference slot is busy"}

    class Session:
        def post(self, url, **kwargs):
            calls.append(url)
            return Response()

        def close(self):
            pass

    monkeypatch.setattr("agents.lumine2.requests.Session", Session)
    client = Lumine2Client("http://localhost:8000", "Lumine2", reset_wait_timeout=0)

    with pytest.raises(RuntimeError, match="/reset remained busy.*Model inference slot is busy"):
        client.reset()

    assert calls == ["http://localhost:8000/reset"]


def test_lumine_inference_sends_current_screenshot_as_data_url(tmp_path):
    image = tmp_path / "frame.jpg"
    Image.new("RGB", (32, 24), "black").save(image)
    captured = {}

    class Client:
        mode = "instant"
        server_reasoning = False

        def complete(self, messages, **kwargs):
            captured["messages"] = messages
            captured.setdefault("observation_indices", []).append(kwargs.get("observation_index"))
            return "<|action_start|>0 0 0<|action_sep|>W<|action_end|>"

    from agents.lumine2 import Lumine2Policy

    policy = Lumine2Policy(client=Client())
    class TraceWriter:
        def __init__(self): self.events = []
        def emit(self, kind, payload, **kwargs):
            self.events.append((kind, dict(payload), kwargs))
    trace_writer = TraceWriter()
    policy.trace_writer = trace_writer
    observation = SimpleNamespace(
        screenshot_path=image,
        public_info={"game_id": "asteroid_capitalist", "title": "Test", "description": "Move.", "controls": "W.",
                     "width": 32, "height": 24},
        observation_id="ep:0",
        frame_number=0,
        held_state={},
    )
    proposal = __import__("asyncio").run(policy.decide(observation))

    content = captured["messages"][-1]["content"]
    assert content[0]["type"] == "image_url"
    assert isinstance(content[0]["image_url"], str)
    assert content[0]["image_url"].startswith("data:image/jpeg;base64,")
    assert proposal.decision.plan.actions[0]["action"] == "lumine_chunk"
    assert policy.metrics["inference_events"][0]["state"] == "completed"
    assert captured["observation_indices"] == [0]
    assert policy.metrics["inference_events"][0]["observation_index"] == 0
    terminal = [event for event in trace_writer.events
        if event[0] == "lumine.inference_attempt" and event[1].get("state") == "completed"]
    assert len(terminal) == 1


def test_lumine_client_includes_native_execution_history_payload(monkeypatch):
    calls = []

    class Response:
        status_code = 200
        def raise_for_status(self):
            pass
        def json(self):
            return {"choices": [{"message": {"content": "reply"}}]}

    class Session:
        def get(self, *args, **kwargs):
            return Response()
        def post(self, url, **kwargs):
            calls.append(__import__("json").loads(kwargs["data"]))
            return Response()
        def close(self):
            pass

    monkeypatch.setattr("agents.lumine2.requests.Session", Session)
    client = Lumine2Client("http://localhost:8000", "Lumine2")
    client.server_reasoning = False
    history = [{"observation_index": 3,
        "executed_action": "<|action_start|>0 0 0<|action_sep|> W<|action_sep|> W<|action_sep|> W<|action_sep|> W<|action_sep|> W<|action_sep|> W<|action_end|>",
        "image": "data:image/jpeg;base64,AA=="}]

    client.complete([{"role": "user", "content": []}], observation_index=4,
                    execution_history=history)

    assert calls[0]["execution_history"] == history
    assert calls[0]["messages"][-1]["observation_index"] == 4
    assert client.last_request_metrics["server_confirmed_observation_indices"] == [3, 4]
    assert client.last_request_metrics["server_confirmed_execution_indices"] == [3]


def test_lumine_client_applies_effective_request_timeout_and_trace_id(monkeypatch):
    posts=[]
    class Response:
        status_code=200
        def raise_for_status(self): pass
        def json(self): return {"choices":[{"message":{"content":"reply"}}]}
    class Session:
        def get(self,*_args,**_kwargs): return Response()
        def post(self,url,**kwargs):
            posts.append((url,kwargs))
            return Response()
        def close(self): pass
    monkeypatch.setattr("agents.lumine2.requests.Session",Session)
    client=Lumine2Client("http://localhost:8000","Lumine2",timeout=60)
    client.server_reasoning=False
    client.complete([{"role":"user","content":[]}],timeout_s=.25,
        request_id="lumine-attempt-1")
    assert posts[0][1]["timeout"] == .25
    assert posts[0][1]["headers"]["X-Evaluation-Request-Id"] == "lumine-attempt-1"


def test_execution_history_action_uses_six_confirmed_native_slices():
    from agents.lumine2 import encode_lumine_execution_action, parse_lumine_output

    action = encode_lumine_execution_action(
        [{"action": "press_key", "key": "ArrowRight", "duration": .2}],
        held_state={"keys": ["ArrowRight"], "buttons": []}, accepted=True,
        viewport=(320, 200), screenshot_size=(320, 200))
    _, slices = parse_lumine_output(action)

    assert len(slices) == 6
    assert all(keys == ["right"] for _, keys in slices)

    continued = encode_lumine_execution_action([], held_state={
        "keys": ["Space"], "buttons": ["left"]}, continued=True)
    _, continued_slices = parse_lumine_output(continued)
    assert all(keys == ["space", "LMB"] for _, keys in continued_slices)

    idle = encode_lumine_execution_action([], held_state={}, accepted=True)
    _, idle_slices = parse_lumine_output(idle)
    assert all(not keys and mouse == (0, 0, 0) for mouse, keys in idle_slices)

    pointer_action = encode_lumine_execution_action(
        [{"action": "mouse_move", "x": 100, "y": 50},
         {"action": "scroll", "dy": -3}],
        held_state={"pointer": (50, 25)}, viewport=(320, 200),
        screenshot_size=(320, 200))
    _, pointer_slices = parse_lumine_output(pointer_action)
    assert sum(mouse[0] for mouse, _ in pointer_slices) == 50
    assert sum(mouse[1] for mouse, _ in pointer_slices) == 25
    assert sum(mouse[2] for mouse, _ in pointer_slices) == 3


def test_lumine_policy_retains_history_until_successful_request(tmp_path):
    image = tmp_path / "frame.jpg"
    Image.new("RGB", (32, 24), "black").save(image)

    class Client:
        mode = "instant"
        server_reasoning = False
        def __init__(self):
            self.calls = []
            self.fail = True
        def complete(self, messages, **kwargs):
            self.calls.append(kwargs)
            if self.fail:
                self.fail = False
                raise RuntimeError("temporary failure")
            return "<|action_start|>0 0 0<|action_sep|><|action_end|>"

    from agents.lumine2 import Lumine2Policy
    client = Client()
    policy = Lumine2Policy(client=client)
    history = [{"observation_index": 0,
        "executed_action": "<|action_start|>0 0 0<|action_sep|><|action_end|>",
        "image": "data:image/jpeg;base64,AA=="}]
    def observation(index):
        return SimpleNamespace(screenshot_path=image, public_info={
            "game_id": "blarglike", "width": 32, "height": 24},
            observation_id=f"ep:{index}", frame_number=index, held_state={},
            observation_index=index, execution_history=history)

    import asyncio
    with pytest.raises(RuntimeError, match="temporary failure"):
        asyncio.run(policy.decide(observation(1)))
    asyncio.run(policy.decide(observation(2)))

    assert client.calls[0]["execution_history"] == history
    assert client.calls[1]["execution_history"] == history
    asyncio.run(policy.decide(observation(3)))
    assert client.calls[2]["execution_history"] == []


def test_lumine_policy_sends_action_correction_without_redundant_image_and_missing_frames_with_images(tmp_path):
    image = tmp_path / "frame.jpg"
    Image.new("RGB", (32, 24), "black").save(image)
    class Client:
        mode = "instant"
        server_reasoning = False
        last_request_metrics = {}
        def __init__(self): self.calls=[]
        def complete(self, _messages, **kwargs):
            self.calls.append(kwargs)
            self.last_request_metrics = {
                "server_confirmed_observation_indices": [2],
                "server_confirmed_execution_indices": [0, 1],
            }
            return "<|action_start|>0 0 0<|action_sep|><|action_end|>"
    from agents.lumine2 import Lumine2Policy
    client=Client(); policy=Lumine2Policy(client=client)
    policy._server_seen_observation_indices={0}
    history=[
        {"observation_index":0,"executed_action":"correction","image_bytes":b"seen"},
        {"observation_index":1,"executed_action":"intermediate","image_bytes":_jpeg()},
    ]
    observation=SimpleNamespace(screenshot_path=image,public_info={
        "game_id":"blarglike","width":32,"height":24},observation_id="ep:2",
        observation_index=2,execution_history=history,held_state={})

    __import__("asyncio").run(policy.decide(observation))

    sent=client.calls[0]["execution_history"]
    assert sent[0] == {"observation_index":0,"executed_action":"correction"}
    assert sent[1]["observation_index"] == 1
    assert sent[1]["image"].startswith("data:image/jpeg;base64,")
    assert policy.last_trace["lumine_server_confirmed_execution_indices"] == [0,1]
    assert policy.last_trace["lumine_server_acknowledged_execution_indices"] == [0,1]


def test_lumine_delays_latest_action_feedback_until_server_advances(tmp_path):
    import asyncio
    image = tmp_path / "frame.jpg"
    Image.new("RGB", (32, 24), "black").save(image)
    action = "<|action_start|>0 0 0<|action_sep|><|action_end|>"

    class Client:
        mode = "instant"
        server_reasoning = False
        def __init__(self): self.calls=[]; self.last_request_metrics={}; self.calls_seen=0
        def complete(self, _messages, **kwargs):
            self.calls.append(kwargs)
            self.calls_seen += 1
            self.last_request_metrics = {
                "server_confirmed_observation_indices": [kwargs["observation_index"]],
                "server_confirmed_execution_indices": [i["observation_index"]
                    for i in kwargs["execution_history"]],
            }
            return action

    client = Client()
    policy = __import__("agents.lumine2", fromlist=["Lumine2Policy"]).Lumine2Policy(client=client)
    history = [{"observation_index": 4, "executed_action": action}]
    def obs(index, execution_history=()):
        return SimpleNamespace(screenshot_path=image, public_info={"game_id":"blarglike",
            "width":32,"height":24}, observation_id=f"ep:{index}", observation_index=index,
            execution_history=execution_history, held_state={}, episode_id="episode")

    asyncio.run(policy.decide(obs(4)))
    asyncio.run(policy.decide(obs(5, history)))
    assert client.calls[1]["execution_history"] == []
    asyncio.run(policy.decide(obs(6, history)))
    assert client.calls[2]["execution_history"] == [{
        "observation_index": 4, "executed_action": action}]


def test_lumine_failed_request_does_not_advance_server_confirmed_indices(monkeypatch):
    calls=[]
    class Response:
        status_code=503
        text="temporarily unavailable"
        def raise_for_status(self):
            import requests
            raise requests.HTTPError("503 unavailable", response=self)
    class Session:
        def post(self,*args,**kwargs): calls.append(kwargs); return Response()
        def close(self): pass
    monkeypatch.setattr("agents.lumine2.requests.Session",Session)
    client=Lumine2Client("http://localhost:8000","Lumine2")
    client.server_reasoning=False
    with pytest.raises(Exception):
        client.complete([{"role":"user","content":[]}],observation_index=9,
            execution_history=[{"observation_index":8,"executed_action":"act"}])
    assert client.last_request_metrics.get("server_confirmed_execution_indices",[]) == []
    assert client.last_request_metrics.get("server_confirmed_observation_indices",[]) == []


def test_lumine_transport_timeout_does_not_reuse_previous_receipt(monkeypatch):
    client = Lumine2Client("http://localhost:8000", "Lumine2")
    client.last_request_metrics = {"server_confirmed_execution_indices": [0],
        "server_confirmed_observation_indices": [0, 1]}
    class Session:
        def post(self, *_args, **_kwargs):
            raise requests.Timeout("uncertain delivery")
    client.session = Session()
    with pytest.raises(requests.Timeout):
        client.complete([{"role": "user", "content": "x"}], observation_index=2,
            execution_history=[{"observation_index": 1, "executed_action": "act"}])
    assert "server_confirmed_execution_indices" not in client.last_request_metrics


def test_lumine_policy_records_http_latency_separately(tmp_path):
    image = tmp_path / "frame.jpg"
    Image.new("RGB", (32, 24), "black").save(image)

    class Client:
        mode = "instant"
        server_reasoning = False
        last_request_metrics = {"http_request_latency_s": 0.321}

        def complete(self, messages, **kwargs):
            return "<|action_start|>0 0 0<|action_sep|>W<|action_end|>"

    from agents.lumine2 import Lumine2Policy
    policy = Lumine2Policy(client=Client())
    observation = SimpleNamespace(
        screenshot_path=image,
        public_info={"game_id": "asteroid_capitalist", "title": "Test", "description": "Move.", "controls": "W.",
                     "width": 32, "height": 24},
        observation_id="ep:0", frame_number=0, held_state={},
    )

    proposal = __import__("asyncio").run(policy.decide(observation))

    assert proposal.decision.provider_metadata["lumine_http_latency_s"] == 0.321
    assert policy.last_trace["lumine_http_latency_s"] == 0.321


def test_lumine_empty_action_does_not_retry_or_change_system_prompt(tmp_path):
    image = tmp_path / "frame.jpg"
    Image.new("RGB", (32, 24), "black").save(image)

    class Client:
        mode = "instant"
        server_reasoning = False

        def __init__(self):
            self.calls = []

        def complete(self, messages, **kwargs):
            self.calls.append(messages)
            return "<|action_start|>0 0 0<|action_sep|><|action_end|>"

    client = Client()
    from agents.lumine2 import Lumine2Policy
    policy = Lumine2Policy(client=client)
    observation = SimpleNamespace(
        screenshot_path=image,
        public_info={"game_id": "blarglike", "title": "Test", "description": "Move.", "controls": "Right.",
                     "width": 32, "height": 24},
        observation_id="ep:0", frame_number=0, held_state={},
    )

    proposal = __import__("asyncio").run(policy.decide(observation))

    assert len(client.calls) == 1
    assert proposal.decision.plan.actions[0]["steps"][0]["keys"] == []
    assert policy.metrics["inference_events"][0]["state"] == "completed_empty"
    assert policy.metrics["inference_events"][0]["valid_empty_action"] is True


def test_lumine_failure_attempt_is_recorded_and_http_is_offloaded(tmp_path):
    import asyncio
    import time
    image = tmp_path / "frame.jpg"
    Image.new("RGB", (32, 24), "black").save(image)

    class Client:
        mode = "instant"
        server_reasoning = False
        def complete(self, messages, **kwargs):
            time.sleep(.03)
            raise __import__("requests").ConnectionError("offline")

    from agents.lumine2 import Lumine2Policy
    policy = Lumine2Policy(client=Client())
    obs = SimpleNamespace(screenshot_path=image, public_info={"game_id": "asteroid_capitalist", "width": 32, "height": 24},
        observation_id="offline:0", frame_number=0, held_state={}, t=0.0)
    async def run():
        ticked = False
        async def tick():
            nonlocal ticked
            await asyncio.sleep(.005)
            ticked = True
        task = asyncio.create_task(tick())
        with pytest.raises(__import__("requests").ConnectionError):
            await policy.decide(obs)
        await task
        assert ticked
    asyncio.run(run())
    attempt = policy.metrics["inference_events"][0]
    assert attempt["state"] == "connection_failed"
    assert attempt["elapsed_gameplay_s"] == 0.0
    assert attempt["latency_s"] >= .025
    assert policy.metrics["model_calls"] == 1


def test_lumine_system_prompt_is_cached_for_episode_and_rebuilt_after_reset(tmp_path):
    image = tmp_path / "frame.jpg"
    Image.new("RGB", (32, 24), "black").save(image)

    class Client:
        mode = "instant"
        server_reasoning = False
        reasoning_history_rounds = None

        def __init__(self):
            self.calls = []
            self.resets = 0

        def reset(self):
            self.resets += 1

        def complete(self, messages, **kwargs):
            self.calls.append(messages)
            return "<|action_start|>0 0 0<|action_sep|>W<|action_end|>"

    client = Client()
    from agents.lumine2 import Lumine2Policy
    policy = Lumine2Policy(client=client)
    class TraceWriter:
        def __init__(self):
            self.events = []

        def emit(self, event_type, payload, **kwargs):
            self.events.append((event_type, payload, kwargs))

    trace_writer = TraceWriter()
    policy.trace_writer = trace_writer
    public = {"game_id": "blarglike", "title": "Test", "description": "Move.",
              "width": 32, "height": 24}

    async def decide(game_id):
        return await policy.decide(SimpleNamespace(
            screenshot_path=image,
            public_info={**public, "game_id": game_id,
                         "title": "Blarglike" if game_id == "blarglike" else "Off Line"},
            observation_id=f"ep:{len(client.calls)}", frame_number=len(client.calls), held_state={},
        ))

    import asyncio
    asyncio.run(decide("blarglike"))
    asyncio.run(decide("off_line"))
    first_prompt = client.calls[0][0]["content"]
    assert client.calls[1][0]["content"] == first_prompt

    asyncio.run(policy.finish_episode())
    asyncio.run(decide("off_line"))
    assert client.resets == 1
    assert client.calls[2][0]["content"] != first_prompt
    assert "Off Line" in client.calls[2][0]["content"]
    prompt_events = [event for event in trace_writer.events
                     if event[0] == "lumine.prompt_composition"]
    assert len(prompt_events) == 2
    assert all(event[1]["state"] == "completed" for event in prompt_events)
    assert prompt_events[0][1]["metadata_fields_present"] == ["title", "description"]
    assert prompt_events[1][1]["prompt_sha256"]


def test_lumine_image_uses_official_resolution_handling(tmp_path):
    import base64
    import cv2
    import numpy as np
    import os
    import sys
    from agents.lumine2 import encode_lumine_image
    from io import BytesIO

    image = Image.new("RGBA", (2560, 1440), (255, 0, 0, 17))
    source = BytesIO()
    image.save(source, format="PNG")
    source_bytes = source.getvalue()
    encoded = encode_lumine_image(source_bytes)
    decoded = cv2.imdecode(np.frombuffer(base64.b64decode(encoded), np.uint8), cv2.IMREAD_COLOR)
    assert decoded.shape == (720, 1280, 3)

    client_root = __import__("pathlib").Path(os.environ.get(
        "LUMINE2_CLIENT_ROOT", "/home/zodrak/Lumine2/client"
    ))
    inference_path = client_root / "lumine2_client/model/inference.py"
    if inference_path.is_file():
        sys.path.insert(0, str(client_root))
        try:
            from lumine2_client.model.inference import process_frame, set_target_frame_size
            source_frame = cv2.imdecode(np.frombuffer(source_bytes, np.uint8), cv2.IMREAD_UNCHANGED)
            set_target_frame_size("1280x720")
            assert encoded == process_frame(source_frame)
        finally:
            sys.path.remove(str(client_root))

    smaller = Image.new("RGB", (320, 200), "white")
    path = tmp_path / "small.jpg"
    smaller.save(path)
    encoded_small = encode_lumine_image(path.read_bytes())
    decoded_small = cv2.imdecode(np.frombuffer(base64.b64decode(encoded_small), np.uint8), cv2.IMREAD_COLOR)
    assert decoded_small.shape == (200, 320, 3)


def test_lumine2_is_an_opt_in_official_benchmark_agent():
    args = benchmark_parser().parse_args([
        "--suite", "gga-practice", "--agent", "lumine2", "--games", "blarglike",
        "--duration-s", "60",
    ])

    assert args.agent == "lumine2"
    assert args.runtime == "official"
    assert args.lumine2_model == "Lumine2"
    assert args.lumine2_instruction is None

    cpu_args = benchmark_parser().parse_args([
        "--suite", "gga-practice", "--agent", "lumine2-cpu", "--games", "blarglike",
        "--duration-s", "60",
    ])
    assert cpu_args.agent == "lumine2-cpu"
    from tools.abti.cli import _parser
    assert _parser().parse_args(["benchmark", "--agent", "lumine2-cpu"]).agent == "lumine2-cpu"


def test_abti_cli_preserves_game_specific_lumine_objectives_by_default():
    from tools.abti.cli import _parser

    args = _parser().parse_args(["benchmark", "--agent", "lumine2"])
    assert args.lumine2_instruction is None


def test_lumine2_protocol_correction_has_registered_isolated_profile():
    profile = _version_execution_profile("V10.2.64-lumine2")
    assert profile["agent"] == "lumine2"
    assert profile["duration_s_per_game"] == 60
    assert "ABTI evidence" in profile["profile_description"]
    assert profile["artifact_profile"] == "lean"
    assert not any(profile["capabilities"].values())
    args = SimpleNamespace(benchmark_version="V10.2.64-lumine2", agent="lumine2",
                           hybrid_config=None)
    assert _resolve_version_execution_profile(
        args, selected_ids=("blarglike",), duration_s=60, run_count=1, base_seed=67
    ) is None


def test_lumine_execution_history_profiles_cover_both_modes():
    standalone = _version_execution_profile("V10.2.77-lumine2-execution-history")
    cpu = _version_execution_profile("V10.2.77-lumine2-cpu-execution-history")
    assert standalone["agent"] == "lumine2"
    assert cpu["agent"] == "lumine2-cpu"
    assert "confirmed action feedback" in standalone["profile_description"]
    assert "controller handoffs" in cpu["profile_description"]
    synced = _version_execution_profile("V10.2.79-lumine2-history-sync")
    cpu_synced = _version_execution_profile("V10.2.79-lumine2-cpu-history-sync")
    assert synced["agent"] == "lumine2"
    assert cpu_synced["agent"] == "lumine2-cpu"
    assert "server-confirmed observation indices" in synced["profile_description"]
    recovery = _version_execution_profile("V10.2.80-lumine2-history-recovery")
    cpu_recovery = _version_execution_profile("V10.2.80-lumine2-cpu-history-recovery")
    assert recovery["agent"] == "lumine2"
    assert cpu_recovery["agent"] == "lumine2-cpu"
    assert "delays latest-action feedback" in recovery["profile_description"]


def test_lumine_game_prompt_refactor_has_registered_isolated_profile():
    profile = _version_execution_profile("V10.2.67-lumine2")
    assert profile["agent"] == "lumine2"
    assert profile["duration_s_per_game"] == 60
    assert "game-specific English prompts" in profile["profile_description"]
    assert profile["artifact_profile"] == "lean"
    assert not any(profile["capabilities"].values())


def test_lumine_dynamic_metadata_prompts_have_registered_patch_profile():
    profile = _version_execution_profile("V10.2.68-lumine2")
    assert profile["agent"] == "lumine2"
    assert profile["duration_s_per_game"] == 60
    assert "public metadata" in profile["profile_description"]
    assert profile["artifact_profile"] == "lean"
    assert not any(profile["capabilities"].values())


def test_lumine_dynamic_prompt_click_mapping_fix_has_registered_profile():
    profile = _version_execution_profile("V10.2.71-lumine2")
    assert profile["agent"] == "lumine2"
    assert profile["duration_s_per_game"] == 60
    assert "click controls" in profile["profile_description"]
    assert profile["artifact_profile"] == "lean"
    assert not any(profile["capabilities"].values())


def test_lumine_force15_matched_benchmark_profile_is_registered():
    profile = _version_execution_profile("V10.2.73-lumine2-force15")
    assert profile["agent"] == "lumine2"
    assert "15 forced thinking steps" in profile["profile_description"]


def test_lumine_cpu_assisted_profile_is_registered_and_isolated():
    profile = _version_execution_profile("V10.2.70-lumine2-cpu")
    assert profile["agent"] == "lumine2-cpu"
    assert profile["duration_s_per_game"] == 60
    assert "CPU" in profile["profile_description"]
    args = SimpleNamespace(benchmark_version="V10.2.70-lumine2-cpu",
                           agent="lumine2-cpu", hybrid_config=None)
    assert _resolve_version_execution_profile(args, selected_ids=("blarglike",),
        duration_s=60, run_count=1, base_seed=67) is None


def test_lumine_server_readiness_fails_with_actionable_pre_episode_error(monkeypatch):
    import agents.lumine2 as module
    from gca.gga_benchmark import _check_lumine_server_readiness
    class BrokenClient:
        def __init__(self, *args, **kwargs):
            self.closed = False
        def check_server_config(self):
            raise OSError("connection refused")
        def close(self):
            self.closed = True
    monkeypatch.setattr(module, "Lumine2Client", BrokenClient)
    with pytest.raises(SystemExit, match="failed before episode start.*connection refused"):
        _check_lumine_server_readiness(SimpleNamespace(lumine2_model="Lumine2-EN"))


def test_lumine_server_readiness_validates_session_reset(monkeypatch):
    import agents.lumine2 as module
    from gca.gga_benchmark import _check_lumine_server_readiness
    calls = []
    class ReadyClient:
        def __init__(self, *args, **kwargs): pass
        def check_server_config(self):
            calls.append("health")
            return {"reasoning": True}
        def reset(self):
            calls.append("reset")
        def close(self):
            calls.append("close")
    monkeypatch.setattr(module, "Lumine2Client", ReadyClient)
    assert _check_lumine_server_readiness(SimpleNamespace(lumine2_model="Lumine2-EN")) == {
        "reasoning": True}
    assert calls == ["health", "reset", "close"]


def test_new_lumine_response_replaces_the_previous_timed_program():
    adapter = GGAAgentAdapter.__new__(GGAAgentAdapter)
    adapter._active_program = {"owner": "lumine2"}

    assert adapter._should_continue_program(
        SimpleNamespace(controller_id="lumine2", decision=SimpleNamespace()), None
    ) is False


def test_lumine_proposal_is_tagged_as_the_sole_lumine_controller():
    adapter = GGAAgentAdapter.__new__(GGAAgentAdapter)
    proposal = SimpleNamespace(
        controller_id="lumine2",
        decision=SimpleNamespace(plan=SimpleNamespace(actions=[{"action": "lumine_chunk"}])),
    )

    actions, mode, macro = adapter._program_for(proposal, None)

    assert actions == [{"action": "lumine_chunk"}]
    assert mode == "lumine2"
    assert macro is None


def test_lumine_pending_fallback_repeats_last_validated_state_for_one_native_chunk():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter.__new__(GGAAgentAdapter)
    adapter.runtime = runtime
    adapter.episode_id = "gga-1:blarglike"
    adapter._last_lumine_action = {
        "action": "lumine_chunk",
        "steps": [
            {"keys": ["ArrowRight"], "buttons": [], "x": 10, "y": 20,
             "duration_ms": 33},
            {"keys": ["ArrowRight"], "buttons": ["left"], "x": 11, "y": 20,
             "duration_ms": 33},
        ],
        "release_at_end": False,
    }
    obs = runtime.protocol.Observation(
        image=_jpeg(), elapsed_s=0.2,
        info={"game_id": "blarglike", "width": 320, "height": 200}, frame=4)

    action = adapter._pending_lumine_fallback(obs, runtime.protocol.tools(320, 200))

    assert action.tool == "sequence"
    assert action.params["steps"] == [{
        "keys": ["ArrowRight"], "buttons": ["left"], "x": 11, "y": 20,
        "duration_ms": 200,
    }]


def test_lumine_late_result_is_accepted_only_within_two_native_chunks():
    assert GGAAgentAdapter._lumine_late_result_allowed(0.399)
    assert not GGAAgentAdapter._lumine_late_result_allowed(0.400)


def test_lumine_late_result_requires_unchanged_game_state():
    assert GGAAgentAdapter._lumine_late_state_unchanged(
        {"game_id": "blarglike", "scene_generation": 2},
        game_id="blarglike", scene_generation=2, last_action={"ok": True},
    )
    assert not GGAAgentAdapter._lumine_late_state_unchanged(
        {"game_id": "blarglike", "scene_generation": 2},
        game_id="blarglike", scene_generation=3, last_action={"ok": True},
    )
    assert not GGAAgentAdapter._lumine_late_state_unchanged(
        {"game_id": "blarglike", "scene_generation": 2},
        game_id="blarglike", scene_generation=2, last_action={"dropped": True},
    )

