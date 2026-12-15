from __future__ import annotations

import io
from types import SimpleNamespace

import pytest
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
from tools.gga_runtime import discover_official_gga_runtime


ROOT = __import__("pathlib").Path(__file__).resolve().parents[1]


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
    assert actions[5][1] == ["ArrowRight"]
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


def test_lumine_prompt_contains_only_public_game_information():
    prompt = build_lumine_prompt(
        title="Blarglike",
        description="Ascend and collect nutrients.",
        controls="Press R to start; use the arrow keys to steer.",
        instruction="Play to maximize the score.",
        reasoning=True,
        history_rounds=15,
    )

    assert "**Current Game**\nBlarglike" in prompt
    assert "**Basic Controls for the Current Game**\nPress R to start" in prompt
    assert "**Overall objective**\nPlay to maximize the score." in prompt
    assert "<|action_start|>" in prompt
    assert "6 time steps spaced 33ms apart" in prompt
    assert "evaluator" not in prompt.lower()


def test_lumine_prompt_expands_ambiguous_arrow_and_start_controls():
    prompt = build_lumine_prompt(
        title="Blarglike", description="Desc",
        controls="Press any key to begin; use the arrow keys for one grid step per press.",
        instruction="Play to maximize the score.", reasoning=True, history_rounds=15,
    )

    assert "press Space" in prompt
    assert "Up, Down, Left, or Right" in prompt
    assert "W = Up, A = Left, S = Down, and D = Right" in prompt


def test_lumine_prompt_makes_startup_a_first_class_objective():
    prompt = build_lumine_prompt(
        title="Blarglike", description="Desc",
        controls="Press any key to begin; use the arrow keys.",
        instruction="Start the game immediately, then maximize progress and score.",
        reasoning=False,
    )

    assert "Start the game immediately" in prompt
    assert "press Space in the first key chunk" in prompt


def test_lumine_prompt_uses_official_mode_templates():
    instant = build_lumine_prompt(
        title="Blarglike", description="Desc", controls="Keys",
        instruction="Objective", reasoning=False,
    )
    reasoning = build_lumine_prompt(
        title="Blarglike", description="Desc", controls="Keys",
        instruction="Objective", reasoning=True, history_rounds=15,
    )

    assert "**Operating mode**\nInstant\n\n**Current objective**\nObjective" in instant
    assert "**Operating mode**\nAdaptive Thinking\n\n**Overall objective**\nObjective" in reasoning
    assert "Up to 15 previous reasoning rounds follow in chronological order" in reasoning
    assert "**Basic Controls for the Current Game**\nKeys" in instant
    assert "**Basic Controls for the Current Game**\nKeys" in reasoning
    assert "**Operating mode**\nAdaptive Thinking" not in instant
    assert "**Operating mode**\nInstant" not in reasoning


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


def test_arrow_control_games_translate_lumine_wasd_aliases_to_browser_arrows():
    action = translate_lumine_actions(
        [((0, 0, 0), ["d"])] * 6,
        pointer=(100, 80), width=320, height=200,
        controls="use the arrow keys for one grid step per press",
    )

    assert all(step["keys"] == ["ArrowRight"] for step in action["steps"])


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
            return {"choices": [{"message": {"content": "reply"}}]}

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


def test_lumine_inference_sends_current_screenshot_as_data_url(tmp_path):
    image = tmp_path / "frame.jpg"
    Image.new("RGB", (32, 24), "black").save(image)
    captured = {}

    class Client:
        mode = "instant"
        server_reasoning = False

        def complete(self, messages, **kwargs):
            captured["messages"] = messages
            return "<|action_start|>0 0 0<|action_sep|>W<|action_end|>"

    from agents.lumine2 import Lumine2Policy

    policy = Lumine2Policy(client=Client())
    observation = SimpleNamespace(
        screenshot_path=image,
        public_info={"title": "Test", "description": "Move.", "controls": "W.",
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
        public_info={"title": "Test", "description": "Move.", "controls": "W.",
                     "width": 32, "height": 24},
        observation_id="ep:0", frame_number=0, held_state={},
    )

    proposal = __import__("asyncio").run(policy.decide(observation))

    assert proposal.decision.provider_metadata["lumine_http_latency_s"] == 0.321
    assert policy.last_trace["lumine_http_latency_s"] == 0.321


def test_lumine_retries_one_empty_action_with_recovery_instruction(tmp_path):
    image = tmp_path / "frame.jpg"
    Image.new("RGB", (32, 24), "black").save(image)

    class Client:
        mode = "instant"
        server_reasoning = False

        def __init__(self):
            self.calls = []

        def complete(self, messages, **kwargs):
            self.calls.append(messages)
            if len(self.calls) == 1:
                return "<|action_start|>0 0 0<|action_sep|><|action_end|>"
            return "<|action_start|>0 0 0<|action_sep|>Right<|action_end|>"

    client = Client()
    from agents.lumine2 import Lumine2Policy
    policy = Lumine2Policy(client=client)
    observation = SimpleNamespace(
        screenshot_path=image,
        public_info={"title": "Test", "description": "Move.", "controls": "Right.",
                     "width": 32, "height": 24},
        observation_id="ep:0", frame_number=0, held_state={},
    )

    proposal = __import__("asyncio").run(policy.decide(observation))

    assert len(client.calls) == 2
    assert "previous action was empty" in client.calls[1][0]["content"]
    assert proposal.decision.plan.actions[0]["steps"][0]["keys"] == ["ArrowRight"]


def test_lumine2_is_an_opt_in_official_benchmark_agent():
    args = benchmark_parser().parse_args([
        "--suite", "gga-practice", "--agent", "lumine2", "--games", "blarglike",
        "--duration-s", "60",
    ])

    assert args.agent == "lumine2"
    assert args.runtime == "official"
    assert args.lumine2_model == "Lumine2"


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

