from __future__ import annotations

from types import SimpleNamespace

import pytest


class _WordTokenizer:
    """Small deterministic tokenizer double with encode/decode behavior."""

    def encode(self, text, add_special_tokens=False):
        return SimpleNamespace(ids=text.split())

    def decode(self, token_ids, skip_special_tokens=True):
        return " ".join(token_ids)


def _reasoning_memory():
    from agents.gcastarter import StarterReasoningMemory
    return StarterReasoningMemory(tokenizer=_WordTokenizer())

def test_notebook_explorer_returns_only_generic_cpu_actions():
    from agents.gcastarter import NotebookExplorer

    explorer = NotebookExplorer(seed=67)
    info = {"width": 320, "height": 200, "controls": "Use WASD and click to play.",
            "description": "Move through the game."}
    image = _jpeg()
    first = explorer.step(SimpleNamespace(image=image, elapsed_s=0.0, info=info,
                                          last_action={}))

    assert first["action"] == "click"
    assert 0 <= first["x"] < 320
    assert 0 <= first["y"] < 200
    assert explorer.brief["keys"]


def test_notebook_arm_set_includes_space_combinations_and_aim_fire_arms():
    from agents.gcastarter import NotebookExplorer

    explorer = NotebookExplorer(seed=7)
    explorer.reset_game({"controls": "Use WASD and Space. Hold the left mouse button to fire."})

    assert ("keys", ("a", "Space")) in explorer.arms
    assert ("fire", (0.2, 0.25)) in explorer.arms
    assert ("firekey", (0.2, 0.25, "a")) in explorer.arms
    assert explorer.arms[0] == ("idle",)


def test_notebook_control_discovery_and_button_blob_detection():
    import numpy as np
    from agents.gcastarter import _parse_brief, blobs

    controls = _parse_brief("Use arrows, Space, 1-3, and hold the left mouse button to fire.")
    assert controls["keys"] == ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown",
                                 "Space", "1", "3", "2"]
    assert controls["mouse"] and controls["fire"]
    gray = np.full((60, 96), 20, dtype=np.float32)
    gray[25:34, 35:61] = 220
    points = blobs(gray)
    assert points
    assert points[0] == (48 / 96, 29.5 / 60)


def test_notebook_freeze_opener_sequence_matches_original():
    from agents.gcastarter import NotebookExplorer

    explorer = NotebookExplorer(seed=7)
    info = {"width": 320, "height": 200, "controls": "Use WASD.",
            "description": "Play."}
    image = _jpeg()
    actions = [explorer.step(SimpleNamespace(image=image, elapsed_s=index * .2,
        info=info, last_action={"dropped": []})) for index in range(1, 13)]

    assert [action.get("key") for action in actions if action.get("action") == "press_key"] == [
        "Space", "Enter"]
    assert sum(action.get("action") == "click" for action in actions) == 2
    assert actions[11]["action"] == "gamescaling_chunk"  # Space+click opener


def test_notebook_freeze_credits_penalty_once_and_forgets_frozen_arm():
    from agents.gcastarter import NotebookExplorer

    explorer = NotebookExplorer(seed=7)
    info = {"width": 320, "height": 200, "controls": "Use arrows."}
    image = _jpeg()
    obs = lambda t: SimpleNamespace(image=image, elapsed_s=t, info=info,
                                    last_action={"dropped": []})
    explorer.step(obs(0))
    explorer.step(obs(.2))
    explorer.arm = ("keys", ("ArrowRight",))
    explorer.stats[explorer.arm] = [0.0, 0.0]
    explorer.static_run = 2

    explorer.step(obs(.4))

    assert explorer.arm is None
    assert explorer.stats[("keys", ("ArrowRight",))] == [-.3, 1.0]


def test_notebook_reward_combines_visual_responsiveness_novelty_and_discounting():
    import io
    from PIL import Image
    from agents.gcastarter import NotebookExplorer, _gray

    explorer = NotebookExplorer(seed=7)
    info = {"width": 320, "height": 200, "controls": "Use arrows."}
    previous, current = _jpeg(), io.BytesIO()
    Image.new("RGB", (320, 200), "white").save(current, format="JPEG")
    previous_gray = _gray(previous)
    explorer.t = 3
    explorer.last_elapsed = .4
    explorer.previous = previous_gray
    explorer.seen.add((previous_gray[::10, ::10] // 32).astype("uint8").tobytes())
    explorer.arm = ("keys", ("ArrowRight",))
    explorer.stats[explorer.arm] = [2.0, 3.0]

    explorer.step(SimpleNamespace(image=current.getvalue(), elapsed_s=.6, info=info,
                                  last_action={"dropped": []}))

    assert explorer.diff >= 6.0
    assert explorer.stats[explorer.arm] == [pytest.approx(3.19), pytest.approx(3.76)]


def test_restart_input_restarts_notebook_openers_without_resetting_episode():
    from agents.gcastarter import NotebookExplorer

    explorer = NotebookExplorer(seed=7)
    info = {"width": 320, "height": 200, "controls": "Use arrows."}
    image = _jpeg()
    explorer.step(SimpleNamespace(image=image, elapsed_s=0, info=info, last_action={}))
    explorer.opener_index = 5

    action = explorer.step(SimpleNamespace(image=image, elapsed_s=.2, info=info,
        last_action={"dropped": [{"code": "reload"}]}))

    assert explorer.opener_index == 0
    assert explorer.restarts == 1
    assert action["action"] in {"skip", "gamescaling_chunk"}


def test_proposal_freshness_uses_notebook_four_game_second_age_and_episode():
    from agents.gcastarter import GcaStarterPolicy

    observation = SimpleNamespace(t=14.0, episode_id="ep1")
    proposal = (object(), 10.0, "ep1")

    assert GcaStarterPolicy._proposal_fresh(proposal, observation)
    assert not GcaStarterPolicy._proposal_fresh((object(), 9.9, "ep1"), observation)
    assert not GcaStarterPolicy._proposal_fresh((object(), 10.0, "ep2"), observation)


def test_cpu_skip_is_an_empty_plan_and_keeps_inputs_held():
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.explorer = SimpleNamespace(step=lambda _obs: {"action": "skip"})
    policy._submit = lambda _obs: None
    policy._proposal = None
    policy._last_trace = {}
    policy._trace_writer = None
    policy._mute_until = -1.0
    policy._request_generation = 0

    import asyncio
    result = asyncio.run(policy.decide(SimpleNamespace(image_bytes=_jpeg(), t=0,
        public_info={}, previous_result={}, screenshot_path=None,
        observation_id="o1", episode_id="ep1", scene_id=None)))

    assert result.decision.plan.actions == []


def test_accepted_model_action_mutes_cpu_but_never_suppresses_an_opener():
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy._allowed_keys = {"ArrowLeft"}
    policy._allow_mouse = True
    policy._proposal = (SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(
        actions=[{"action": "gamescaling_chunk", "steps":[
            {"keys":["ArrowLeft"], "buttons":[], "wheel":0, "x":20, "y":20,
             "duration_ms":33} for _ in range(6)]}]))), 10.0, "ep1")
    policy._proposal_fresh = lambda _meta, _obs: True
    policy._submit = lambda _obs: None
    policy.explorer = SimpleNamespace(step=lambda _obs: {"action":"skip", "kind":"opener"},
                                      last_kind="opener")
    policy._last_trace = {}
    policy._trace_writer = None
    import asyncio
    obs = SimpleNamespace(image_bytes=_jpeg(), t=10.0, public_info={}, previous_result={},
        screenshot_path=None, observation_id="o1", episode_id="ep1", scene_id=None)
    accepted = asyncio.run(policy.decide(obs))

    assert accepted.decision.plan.actions[0]["action"] == "gamescaling_chunk"
    assert policy._mute_until == 11.2

    policy._proposal = None
    opener = {"action":"press_key", "key":"Space", "duration":.12}
    policy.explorer = SimpleNamespace(step=lambda _obs: opener, last_kind="opener")
    continued = asyncio.run(policy.decide(obs))
    assert continued.decision.plan.actions == [opener]

    policy.explorer = SimpleNamespace(step=lambda _obs: {
        "action": "gamescaling_chunk", "steps": [{"keys": ["ArrowLeft"]}] * 6},
        last_kind="arm")
    obs.t = 10.4
    suppressed = asyncio.run(policy.decide(obs))
    assert suppressed.decision.plan.actions == []


def test_late_request_from_previous_episode_cannot_publish_a_proposal():
    from agents.gcastarter import GcaStarterPolicy
    from agents.gcastarter import StarterReasoningMemory

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    task = SimpleNamespace(result=lambda: "old result")
    policy._task = task
    policy._request_generation = 2
    policy._proposal = None
    policy.reasoning_memory = _reasoning_memory()

    policy._request_finished(task, SimpleNamespace(t=20.0, episode_id="new-episode"), 1)

    assert policy._task is task
    assert policy._proposal is None
    assert policy.reasoning_memory.entries == []


def test_notebook_held_chunk_preserves_six_slices_and_stationary_keyboard_input():
    from agents.gcastarter import NotebookExplorer

    action = NotebookExplorer._held_chunk(["ArrowRight"])

    assert len(action["steps"]) == 6
    assert all(step["keys"] == ["ArrowRight"] and step["duration_ms"] == 33
               for step in action["steps"])
    assert all("x" not in step and "y" not in step for step in action["steps"])
    assert action["release_at_end"] is False


def test_notebook_firekey_arm_translates_combined_keyboard_and_mouse_hold():
    from agents.gcastarter import NotebookExplorer

    explorer = NotebookExplorer(seed=7)
    action = explorer._action({"width": 320, "height": 200},
                              ("firekey", (0.5, 0.25, "a")))

    assert action["action"] == "gamescaling_chunk"
    assert all(step["keys"] == ["a"] and step["buttons"] == ["left"]
               for step in action["steps"])
    assert action["mouse_endpoint"] == (160, 50)


def test_gcastarter_model_reply_must_be_fresh_and_grounded():
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy._allowed_keys = {"ArrowLeft", "ArrowRight"}
    policy._allow_mouse = False
    action = {"action": "gamescaling_chunk", "steps": [
        {"keys": ["ArrowLeft"], "buttons": [], "wheel": 0,
         "duration_ms": 33} for _ in range(6)], "release_at_end": False}

    assert policy._ground_model_action(action)
    action["steps"][0]["keys"] = ["Space"]
    assert not policy._ground_model_action(action)


def test_gcastarter_rejects_a_completed_reply_from_an_old_screenshot():
    from agents.gcastarter import GcaStarterPolicy

    observation = SimpleNamespace(t=12.01, episode_id="ep1")
    proposal = (object(), 8.0, "ep1")

    assert not GcaStarterPolicy._proposal_fresh(proposal, observation)


def test_reasoning_memory_uses_actual_tokenizer_budget_and_keeps_five_entries():
    memory = _reasoning_memory()
    for index in range(1, 7):
        memory.add(float(index), f"reasoning {index}")
    memory.add(7.0, "reasoning 6")

    rendered = memory.render()
    assert len(memory.entries) == 5
    assert "[1.00s]" not in rendered
    assert "[2.00s] reasoning 2" in rendered
    assert "[6.00s] reasoning 6" in rendered
    assert rendered.count("reasoning 6") == 1
    memory.clear()
    memory.add(8.0, " ".join(f"token{index}" for index in range(600)))
    assert len(_WordTokenizer().encode(memory.render()).ids) == 512


def test_reasoning_memory_only_captures_valid_current_generation_responses():
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.backend = "qwen"
    policy._allowed_keys = {"ArrowLeft"}
    policy._allow_mouse = False
    policy._viewport = (320, 200)
    policy.reasoning_memory = _reasoning_memory()
    action = {"action": "gamescaling_chunk", "steps": [
        {"keys": ["ArrowLeft"], "buttons": [], "wheel": 0,
         "duration_ms": 33} for _ in range(6)]}
    result = SimpleNamespace(decision=SimpleNamespace(
        thinking="move left", plan=SimpleNamespace(actions=[action]),
        provider_metadata={"qwen_parsed": True, "qwen_valid": True}))
    task = SimpleNamespace(result=lambda: result)
    policy._task = task
    policy._request_generation = 3

    policy._request_finished(task, SimpleNamespace(t=12.5, episode_id="ep1"), 3)

    assert policy.reasoning_memory.entries == [(12.5, "move left")]
    invalid_task = SimpleNamespace(result=lambda: SimpleNamespace(decision=SimpleNamespace(
        thinking="not grounded", plan=SimpleNamespace(actions=[{
            "action": "gamescaling_chunk", "steps": [{"keys": ["Space"]}] * 6}]))))
    policy._task = invalid_task
    policy._request_finished(invalid_task, SimpleNamespace(t=12.7, episode_id="ep1"), 3)
    assert policy.reasoning_memory.entries == [(12.5, "move left")]


def test_reasoning_memory_captures_parsed_response_without_executable_action():
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.backend = "gamescaling"
    policy.reasoning_memory = _reasoning_memory()
    result = SimpleNamespace(decision=SimpleNamespace(
        thinking="The screen is a title page; wait for the game to start.",
        plan=SimpleNamespace(actions=[]),
        provider_metadata={"qwen_parsed": True, "qwen_valid": True}))
    task = SimpleNamespace(result=lambda: result)
    policy._task = task
    policy._request_generation = 4

    policy._request_finished(task, SimpleNamespace(t=14.25, episode_id="ep1"), 4)

    assert policy.reasoning_memory.entries == [
        (14.25, "The screen is a title page; wait for the game to start.")]

def test_reasoning_memory_clears_on_episode_activation():
    import asyncio
    from agents.gcastarter import GcaStarterPolicy

    class Client:

        def invalidate_pending(self):
            pass

        async def activate(self, _context):
            pass

    memory = _reasoning_memory()
    memory.add(9.0, "old episode thought")
    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.client = Client()
    policy.reasoning_memory = memory
    policy._request_generation = 0
    policy._task = None
    policy._proposal = None
    policy._mute_until = 27.0
    policy.explorer = SimpleNamespace(reset_game=lambda _info: None)
    context = SimpleNamespace(game=SimpleNamespace(
        player=SimpleNamespace(controls=SimpleNamespace(allowed_keys=["ArrowLeft"],
            allow_clicks=False))))

    asyncio.run(policy.activate(context))

    assert memory.entries == []
    assert policy._mute_until == -1.0


def test_codex_app_server_keeps_one_process_and_returns_structured_action(tmp_path, monkeypatch):
    import json
    import sys
    from agents import codex_app_server
    from agents.types import Observation
    from harnesses.actions import ActionContract

    command = tmp_path / "fake_codex.py"
    command.write_text("#!" + sys.executable + "\n" + '''
import json, sys
thread_id = "episode-1"
for line in sys.stdin:
    request = json.loads(line)
    method, request_id = request.get("method"), request.get("id")
    if method == "initialize":
        result = {}
    elif method == "thread/start":
        result = {"thread": {"id": thread_id}}
    elif method == "turn/start":
        result = {"turn": {"id": "turn-1"}}
    else:
        continue
    if request_id is not None:
        print(json.dumps({"jsonrpc":"2.0", "id":request_id, "result":result}), flush=True)
    if method == "turn/start":
        action = {"action":"press_key", "key":"ArrowLeft"}
        print(json.dumps({"jsonrpc":"2.0", "method":"item/completed", "params":{
            "threadId":thread_id, "turnId":"turn-1", "item":{"type":"agentMessage",
            "text":json.dumps(action)}}}), flush=True)
        print(json.dumps({"jsonrpc":"2.0", "method":"turn/completed", "params":{
            "threadId":thread_id, "turn":{"id":"turn-1", "status":"completed"}}}), flush=True)
''', encoding="utf-8")
    command.chmod(0o755)
    monkeypatch.setattr(codex_app_server, "_codex", lambda: str(command))
    image_path = tmp_path / "screen.png"
    image_path.write_bytes(_jpeg())
    from PIL import Image
    with Image.open(image_path) as image:
        width, height = image.size
    backend = codex_app_server.CodexAppServerBackend()
    captured = []
    backend.debug_writer = SimpleNamespace(submit=lambda prompt, answer, **kwargs:
        captured.append((prompt, answer)))
    try:
        backend.start_episode(system_prompt="game instructions")
        turn = backend.run(Observation(image_path, width, height, "", ""),
            prompt="choose", contract=ActionContract(max_actions=1, duration_policy="optional"))
        assert turn.actions == [{"action": "press_key", "key": "ArrowLeft"}]
        assert backend.metrics["codex_app_server_calls"] == 1
        assert captured[0][0]["baseInstructions"] == "game instructions"
        assert captured[0][0]["turn/start"]["input"][0] == {"type": "text", "text": "choose"}
        assert len(captured[0][1]["events"]) == 2
        assert captured[0][1]["events"][-1]["method"] == "turn/completed"
    finally:
        backend.close()


def test_codex_app_server_request_includes_reasoning_memory_before_current_screen(tmp_path):
    import asyncio
    from agents.codex_app_server import CodexAppServerClient
    from agents.types import ModelTurn

    image_path = tmp_path / "current.jpg"
    image_path.write_bytes(_jpeg())
    prompts = []

    class Backend:
        model = "gpt-6-luna"
        effort = "medium"

        def run(self, _observation, *, prompt, contract):
            prompts.append(prompt)
            return ModelTurn(actions=[{"action": "wait"}])

    client = CodexAppServerClient.__new__(CodexAppServerClient)
    client.backend = Backend()
    client.metrics = {"model_response_latency_s": []}
    client.reasoning_memory = "Previous reasoning:\n[3.00s] continue toward the exit"
    client.trace_writer = None
    observation = SimpleNamespace(screenshot_path=image_path, public_info={"width": 320,
        "height": 200}, t=4.0, remaining_s=10.0, last_action={}, previous_result={},
        observation_id="ep1:4")

    asyncio.run(client.decide(observation))

    assert prompts[0].startswith(client.reasoning_memory + "\n\ncurrent game screen\n")
    assert len(client.metrics["model_response_latency_s"]) == 1
    assert client.metrics["model_response_latency_s"][0] >= 0


def test_codex_app_server_client_records_failed_model_call_latency(tmp_path):
    import asyncio
    import pytest
    from agents.codex_app_server import CodexAppServerClient

    image_path = tmp_path / "current.jpg"
    image_path.write_bytes(_jpeg())

    class Backend:
        model = "gpt-6-luna"
        effort = "medium"

        def run(self, *_args, **_kwargs):
            raise TimeoutError("model request timed out")

    client = CodexAppServerClient.__new__(CodexAppServerClient)
    client.backend = Backend()
    client.metrics = {"model_response_latency_s": []}
    client.reasoning_memory = ""
    client.trace_writer = None
    observation = SimpleNamespace(screenshot_path=image_path, public_info={"width": 320,
        "height": 200}, t=4.0, remaining_s=10.0, last_action={}, previous_result={},
        observation_id="ep1:4")

    with pytest.raises(TimeoutError):
        asyncio.run(client.decide(observation))

    assert len(client.metrics["model_response_latency_s"]) == 1
    assert client.metrics["model_response_latency_s"][0] >= 0


def test_score_line_has_only_game_and_scores():
    from tools.gcastarter import score_line

    assert score_line({"game_id": "blarglike", "raw_score": 12,
                       "normalized_score": 0.25}) == (
        "blarglike raw=12 normalized=0.250000")


def test_qwen_relative_mouse_adapter_applies_delta_once_and_moves_before_press():
    from agents._gcastarter.qwen_adapter import (ACTION_SCHEMA, action_to_gca,
        validate_qwen_action)

    action = {"keys": [], "mouse_dx": 12, "mouse_dy": -8,
              "mouse_buttons": [], "scroll": 0}
    assert validate_qwen_action(action, {"ArrowRight", "ArrowLeft"}, allow_mouse=True)
    assert not validate_qwen_action({**action, "keys": ["Space"]},
                                    {"ArrowRight", "ArrowLeft"}, allow_mouse=True)
    assert ACTION_SCHEMA["required"] == ["keys", "mouse_dx", "mouse_dy",
                                         "mouse_buttons", "scroll"]
    assert not validate_qwen_action({**action, "mouse_dx": 10001}, set(), allow_mouse=True)
    native = action_to_gca({**action, "mouse_buttons": ["left"]},
        {"width": 320, "height": 200}, pointer=(100, 100),
        allowed_keys={"ArrowRight"})
    assert native["action"] == "gamescaling_chunk"
    assert len(native["steps"]) == 7  # zero-time cursor positioning, then six action slices
    assert native["steps"][0] == {"keys": [], "buttons": [], "x": 112, "y": 92,
                                  "duration_ms": 0, "wheel": 0}
    assert len({repr(step) for step in native["steps"][1:]}) == 1
    assert all(step["duration_ms"] == 33 for step in native["steps"][1:])
    assert all(step["buttons"] == ["left"] for step in native["steps"][1:])
    assert native["mouse_endpoint"] == (112, 92)
    alias_action = action_to_gca({**action, "keys": ["Right"],
        "mouse_dx": 0, "mouse_dy": 0},
        {"width": 320, "height": 200}, pointer=None, allowed_keys=set())
    assert alias_action["steps"][0]["keys"] == ["ArrowRight"]
    preserve_cursor = action_to_gca({**action, "mouse_dx": 0, "mouse_dy": 0,
        "mouse_buttons": ["left"]}, {"width": 320, "height": 200},
        pointer=(91, 73), allowed_keys=set())
    assert all(step.get("x") == 91 and step.get("y") == 73
               for step in preserve_cursor["steps"])
    assert len(preserve_cursor["steps"]) == 6
    assert not validate_qwen_action({**action, "scroll": 1},
                                   {"ArrowRight"}, allow_mouse=True)


def test_qwen_keyboard_only_action_without_cursor_passes_grounding():
    from agents.gcastarter import GcaStarterPolicy
    from agents._gcastarter.qwen_adapter import action_to_gca

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy._allowed_keys = {"ArrowLeft", "ArrowRight"}
    policy._allow_mouse = False
    native = action_to_gca({"keys": ["ArrowLeft"], "mouse_dx": 0,
        "mouse_dy": 0, "mouse_buttons": [], "scroll": 0},
        {"width": 320, "height": 200}, pointer=None,
        allowed_keys=policy._allowed_keys, allow_mouse=False)

    assert native is not None
    assert all("x" not in step and "y" not in step for step in native["steps"])
    assert policy._ground_model_action(native)


def test_qwen_relative_mouse_action_remains_grounded_for_mouse_game():
    from agents.gcastarter import GcaStarterPolicy
    from agents._gcastarter.qwen_adapter import action_to_gca

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy._allowed_keys = {"ArrowLeft"}
    policy._allow_mouse = True
    native = action_to_gca({"keys": [], "mouse_dx": 50, "mouse_dy": -25,
        "mouse_buttons": ["left"], "scroll": 0},
        {"width": 320, "height": 200}, pointer=(120, 80),
        allowed_keys=policy._allowed_keys, allow_mouse=True)

    assert native["steps"][0]["duration_ms"] == 0
    assert native["steps"][0]["x"] == 170
    assert native["steps"][0]["y"] == 55
    assert policy._ground_model_action(native)


def test_qwen_keyboard_only_schema_forbids_mouse_actions():
    from agents._gcastarter.qwen_adapter import action_schema_for_controls

    schema = action_schema_for_controls({"ArrowLeft", "ArrowRight"}, allow_mouse=False)
    properties = schema["properties"]

    assert properties["mouse_dx"]["enum"] == [0]
    assert properties["mouse_dy"]["enum"] == [0]
    assert properties["mouse_buttons"]["maxItems"] == 0
    assert properties["scroll"]["enum"] == [0]
    from agents._gcastarter.qwen_adapter import validate_qwen_action
    assert not validate_qwen_action({"keys": [], "mouse_dx": 1, "mouse_dy": 0,
        "mouse_buttons": [], "scroll": 0}, {"ArrowLeft"}, allow_mouse=False)


def test_qwen_scroll_is_applied_once_across_six_execution_steps():
    from agents.gcastarter import GcaStarterPolicy
    from agents._gcastarter.qwen_adapter import action_to_gca

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy._allowed_keys = {"ArrowLeft"}
    policy._allow_mouse = True
    native = action_to_gca({"keys": [], "mouse_dx": 0, "mouse_dy": 0,
        "mouse_buttons": [], "scroll": 120},
        {"width": 320, "height": 200}, pointer=None,
        allowed_keys=policy._allowed_keys, allow_mouse=True)

    assert [step["wheel"] for step in native["steps"]] == [120, 0, 0, 0, 0, 0]
    assert policy._ground_model_action(native)


def test_qwen_confirmed_history_action_uses_new_json_protocol():
    import json
    from agents._gcastarter.qwen_adapter import encode_confirmed_action

    action = {"action": "gamescaling_chunk", "qwen_action": {
        "keys": ["Right"], "mouse_dx": 21, "mouse_dy": -3,
        "mouse_buttons": ["left"], "scroll": 0}}
    encoded = encode_confirmed_action(action, {}, {"ArrowRight"}, True)
    assert json.loads(encoded) == action["qwen_action"]

    cpu_click = encode_confirmed_action({"action": "click", "x": 319, "y": 199,
        "button": "left"}, {}, set(), True, viewport=(320, 200))
    assert json.loads(cpu_click) == {"keys": [], "mouse_dx": 159, "mouse_dy": 99,
        "mouse_buttons": ["left"], "scroll": 0}


def test_qwen_request_keeps_only_five_confirmed_screenshot_action_pairs():
    import json
    from agents._gcastarter.qwen_adapter import QwenProposalClient

    client = QwenProposalClient()
    client.system_prompt = "starter prompt"
    history = [{"observation_index": i, "image_bytes": _jpeg(), "confirmed": True,
        "executed_action": json.dumps({"keys": ["Right" if i % 2 else "Left"],
            "mouse_dx": 0, "mouse_dy": 0, "mouse_buttons": [], "scroll": 0})}
        for i in range(7)]
    observation = SimpleNamespace(image_bytes=_jpeg(), screenshot_path=None,
        execution_history=history, t=1, episode_id="ep1")
    messages = client._request_messages(observation)
    assert messages[0] == {"role": "system", "content": "starter prompt"}
    assert len(messages) == 12  # system plus five user/assistant pairs and current user
    assert [json.loads(messages[index]["content"]) for index in range(2, 11, 2)] == [
        json.loads(row["executed_action"]) for row in history[-5:]]


def test_qwen_adapter_uses_requested_system_prompt_and_no_thinking(tmp_path):
    import asyncio
    import json
    from agents._gcastarter.qwen_adapter import QwenProposalClient
    from agents.types import Observation

    image_path = tmp_path / "screen.png"
    image_path.write_bytes(_jpeg())
    class Response:
        def raise_for_status(self): pass
        def json(self):
            return {"choices": [{"message": {"content": json.dumps({
                "keys": ["ArrowRight"], "mouse_dx": 0, "mouse_dy": 0,
                "mouse_buttons": [], "scroll": 0})}, "finish_reason": "stop"}]}
    client = QwenProposalClient(model="Qwen/Qwen3.5-0.8B")
    captured = {}
    client.session.post = lambda url, **kwargs: (captured.update(kwargs) or Response())
    context = SimpleNamespace(episode_id="ep1", game=SimpleNamespace(game_id="g1",
        game_name="Test Game", game_rules="Find the exit from game_rules.",
        description="Wrong description fallback.", player=SimpleNamespace(
            context=SimpleNamespace(control_notes="Use arrows."), controls=SimpleNamespace(
                allowed_keys=["ArrowRight"], allow_clicks=True))))
    asyncio.run(client.activate(context))
    observation = SimpleNamespace(image_bytes=_jpeg(), screenshot_path=None, t=0,
        public_info={"width": 320, "height": 200}, execution_history=(),
        observation_id="ep1:0", episode_id="ep1")
    result = client._infer(observation)
    body = captured["json"]
    assert body["messages"][0]["content"] == (
        "You are playing Test Game.\n\nObjective: maximize the game score.\n\n"
        "Game rules:\nFind the exit from game_rules.\n\nAvailable controls:\nUse arrows.\n\n"
        "Examine the current screenshot and previous actions.\n\n"
        "- Start or restart gameplay using the visible buttons or instructions when necessary.\n"
        "- Follow on-screen instructions and contextual hints.\n"
        "- Choose actions that advance the game objective.\n"
        "- Use visual feedback to determine whether previous actions succeeded.\n"
        "- Change direction or interaction when previous actions are ineffective.\n"
        "- Target visible objects and buttons using relative mouse movements.\n\n"
        'Return only JSON:\n{"keys": [], "mouse_dx": 0, "mouse_dy": 0, "mouse_buttons": [], "scroll": 0}\n\n'
        "Mouse movements are relative to the current cursor position. Positive mouse_dx moves right; "
        "negative moves left. Positive mouse_dy moves down; negative moves up. Zero preserves the "
        "current position. Move the cursor toward the intended target using the current screenshot "
        "and visual feedback from previous actions.\n\n"
        "The action will be executed for 200 milliseconds.")
    assert body["chat_template_kwargs"] == {"enable_thinking": False}
    assert body["response_format"]["type"] == "json_schema"
    assert result.decision.plan.actions[0]["action"] == "gamescaling_chunk"


def test_gcastarter_accepts_lifecycle_keys_in_schema_validation_grounding_and_execution():
    import asyncio
    from agents.gcastarter import GcaStarterPolicy
    from agents._gcastarter.qwen_adapter import (QwenProposalClient,
        action_schema_for_controls, action_to_gca, validate_qwen_action)
    from agents.gga_adapter import canonical_actions_to_gga
    from tools.gga_runtime import discover_official_gga_runtime

    client = QwenProposalClient()
    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.client = client
    policy.adaptive_strategy = None
    policy.reasoning_memory = SimpleNamespace(clear=lambda: None)
    policy.explorer = SimpleNamespace(reset_game=lambda _info: None)
    policy._request_generation = 0
    policy._task = None
    policy._proposal = None
    for game_id, game_name, controls_text, lifecycle_key, model_key, execution_key in (
            ("blarglike", "Blarglike", "Press R to restart.", "r", "R", "r"),
            ("off_line", "Off Line", "Press Space to start, and again after dying.",
             "Space", "Space", "Space")):
        context = SimpleNamespace(episode_id=f"ep-{game_id}", game=SimpleNamespace(
            game_id=game_id, game_name=game_name, game_rules=f"{game_id} rules",
            player=SimpleNamespace(context=SimpleNamespace(control_notes=controls_text),
                controls=SimpleNamespace(allowed_keys={"ArrowLeft", "ArrowRight"},
                    lifecycle_keys={lifecycle_key}, allow_clicks=False))))

        asyncio.run(policy.activate(context))

        assert f"Game rules:\n{game_id} rules" in client.system_prompt
        assert policy._allowed_keys == {"ArrowLeft", "ArrowRight", lifecycle_key}
        assert client.allowed_keys == policy._allowed_keys
        schema = action_schema_for_controls(policy._allowed_keys, allow_mouse=False)
        key_schema = schema["properties"]["keys"]["items"]
        assert execution_key in key_schema["enum"]
        if model_key == "R":
            assert "R" in key_schema["enum"]
        allowed = policy._allowed_keys
        action = {"keys": [model_key], "mouse_dx": 0, "mouse_dy": 0,
            "mouse_buttons": [], "scroll": 0}
        assert validate_qwen_action(action, allowed, allow_mouse=False)
        native = action_to_gca(action, {"width": 320, "height": 200}, pointer=None,
            allowed_keys=allowed, allow_mouse=False)
        policy._allowed_keys = allowed
        assert policy._ground_model_action(native)
        compiled = canonical_actions_to_gga([native],
            runtime=discover_official_gga_runtime().activate(), width=320, height=200)
        assert compiled.tool == "sequence"
        assert compiled.params["steps"][0]["keys"] == [execution_key]

    asyncio.run(client.close())


@pytest.mark.parametrize(("argv", "expected_duration"), [
    ([], 300.0),
    (["--duration", "12.5"], 12.5),
])
def test_runner_uses_qwen_default_without_changing_score_output(
        argv, expected_duration, monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner
    from gca.gga import OFFICIAL_GAME_ORDER

    observed = {}
    monkeypatch.setattr(runner, "ROOT", tmp_path)

    async def fake_benchmark(args):
        observed["model"] = args.gcastarter_model
        observed["benchmark_version"] = args.benchmark_version
        observed["duration_s"] = args.duration_s
        observed["output"] = Path(args.output)
        start_callback = args.gcastarter_game_started_callback
        output = Path(args.output)
        output.mkdir(parents=True, exist_ok=True)
        for game in OFFICIAL_GAME_ORDER:
            start_callback(game.replace("_", " ").title())
        (output / "results.json").write_text(json.dumps({"aggregate_score": 0.15,
            "runs": [{"games": [
            {"game_id": game, "raw_score": i, "normalized_score": i / 10,
             "status": "complete", "model_response_latency_s": [i + 1.0, i + 2.0]}
            for i, game in enumerate(OFFICIAL_GAME_ORDER)
        ]}]}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gga_benchmark", fake_benchmark)

    assert runner.main(argv) == 0
    assert observed["model"] == "Qwen/Qwen3.5-0.8B"
    assert observed["benchmark_version"] == runner.BENCHMARK_VERSION
    assert observed["output"].parts[-3:-1] == ("GCA-Starter", "V1.4.8")
    assert observed["duration_s"] == expected_duration
    output = capsys.readouterr()
    assert output.out.splitlines()[0] == "version=V1.4.8"
    assert output.out.splitlines()[-1] == "model_response_time_p99=5.000000s"
    assert output.out.splitlines()[-2] == "overall normalized score=0.150000"
    assert len(output.out.splitlines()) == 11
    from datetime import datetime
    start_lines = output.out.splitlines()[1:5]
    assert all(" starting " in line for line in start_lines)
    assert all(datetime.strptime(line.split(" starting ", 1)[0], "%H:%M:%S")
               for line in start_lines)
    assert [line.split(" starting ", 1)[1] for line in start_lines] == [
        game.replace("_", " ").title() for game in OFFICIAL_GAME_ORDER]
    assert output.out.splitlines()[1].endswith(" starting Asteroid Capitalist")
    assert output.out.splitlines()[5].startswith(f"{OFFICIAL_GAME_ORDER[0]} raw=")
    assert output.err == ""


def test_runner_reports_unavailable_model_response_p99_when_no_calls(monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner
    from gca.gga import OFFICIAL_GAME_ORDER

    monkeypatch.setattr(runner, "ROOT", tmp_path)

    async def fake_benchmark(args):
        output = Path(args.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"aggregate_score": 0.0,
            "runs": [{"games": [
            {"game_id": game, "raw_score": 0, "normalized_score": 0.0,
             "status": "complete", "model_response_latency_s": []}
            for game in OFFICIAL_GAME_ORDER
        ]}]}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gga_benchmark", fake_benchmark)
    assert runner.main([]) == 0
    output = capsys.readouterr()
    assert output.out.splitlines()[-1] == "model_response_time_p99=N/A"
    assert output.out.splitlines()[-2] == "overall normalized score=0.000000"


@pytest.mark.parametrize("duration", ["0", "-1", "nan", "inf", "not-a-number"])
def test_gcastarter_duration_rejects_non_positive_or_non_finite_values(duration):
    from tools.gcastarter import _argument_parser

    with pytest.raises(SystemExit):
        _argument_parser().parse_args(["--duration", duration])


def test_gcastarter_benchmark_profile_is_registered_for_this_agent():
    from gca.gga_benchmark import latest_registered_version
    from gca.gga_benchmark import _VERSION_EXECUTION_PROFILES
    from tools.gcastarter import BENCHMARK_VERSION, VERSION

    assert VERSION == "V1.4.8"
    assert BENCHMARK_VERSION == "V1.4.8-GCA-Starter"
    assert latest_registered_version("gcastarter") == BENCHMARK_VERSION
    assert _VERSION_EXECUTION_PROFILES["V1.0-GCA-Starter"]["starter_version"] == "V1.0"
    assert _VERSION_EXECUTION_PROFILES["V1.1-GCA-Starter"]["starter_version"] == "V1.1"
    assert _VERSION_EXECUTION_PROFILES["V1.1.1-GCA-Starter"]["starter_version"] == "V1.1.1"
    assert _VERSION_EXECUTION_PROFILES["V1.1.2-GCA-Starter"]["starter_version"] == "V1.1.2"
    assert _VERSION_EXECUTION_PROFILES["V1.1.3-GCA-Starter"]["starter_version"] == "V1.1.3"
    assert _VERSION_EXECUTION_PROFILES["V1.1.4-GCA-Starter"]["starter_version"] == "V1.1.4"
    assert _VERSION_EXECUTION_PROFILES["V1.1.5-GCA-Starter"]["starter_version"] == "V1.1.5"
    assert _VERSION_EXECUTION_PROFILES["V1.1.6-GCA-Starter"]["starter_version"] == "V1.1.6"
    assert _VERSION_EXECUTION_PROFILES["V1.2.0-GCA-Starter"]["starter_version"] == "V1.2.0"
    assert _VERSION_EXECUTION_PROFILES["V1.2.1-GCA-Starter"]["starter_version"] == "V1.2.1"
    assert _VERSION_EXECUTION_PROFILES["V1.2.2-GCA-Starter"]["starter_version"] == "V1.2.2"
    assert _VERSION_EXECUTION_PROFILES["V1.3.0-GCA-Starter"]["starter_version"] == "V1.3.0"
    assert _VERSION_EXECUTION_PROFILES[BENCHMARK_VERSION]["starter_version"] == "V1.4.8"
    assert "V1.4.8" in _VERSION_EXECUTION_PROFILES[BENCHMARK_VERSION]["profile_description"]


def _jpeg() -> bytes:
    from PIL import Image
    import io

    stream = io.BytesIO()
    Image.new("RGB", (320, 200), "#234567").save(stream, format="JPEG")
    return stream.getvalue()
