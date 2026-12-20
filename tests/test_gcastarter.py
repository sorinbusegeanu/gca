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
    assert ("click", (0.5, 0.625)) in explorer.arms
    assert explorer.arms[0] == ("idle",)


def test_notebook_retries_lower_center_start_target_despite_ambient_motion():
    import io
    from PIL import Image, ImageDraw
    from agents.gcastarter import NotebookExplorer

    def frame(offset):
        image = Image.new("RGB", (96, 60), "#101010")
        ImageDraw.Draw(image).rectangle((offset, 12, offset + 5, 23), fill="#e0e0e0")
        stream = io.BytesIO()
        image.save(stream, format="JPEG", quality=100)
        return stream.getvalue()

    explorer = NotebookExplorer(seed=7)
    info = {"width": 1600, "height": 1000, "controls": "Use WASD and mouse to play."}
    actions = [explorer.step(SimpleNamespace(image=frame(offset), elapsed_s=index * .2,
        info=info, last_action={"dropped": []}))
        for index, offset in enumerate((4, 8, 12), start=1)]

    assert explorer.static_run >= 3
    assert actions[-1]["action"] == "click"
    assert actions[-1]["x"] == 800
    assert actions[-1]["y"] == 625


def test_lifecycle_opener_prioritizes_publicly_declared_restart_key():
    import numpy as np
    from agents.gcastarter import NotebookExplorer

    explorer = NotebookExplorer(seed=7)
    explorer.reset_game({"controls":
        "Press Space to start, and again after dying; use the arrow keys to steer."})
    info = {"width": 320, "height": 200}

    action = explorer._opener(info, np.zeros((60, 96), dtype=np.float32))

    assert action == {"action": "press_key", "key": "Space", "duration": 0.12}
    assert explorer.brief["lifecycle_keys"] == ["Space"]


def test_notebook_control_discovery_and_button_blob_detection():
    import numpy as np
    from agents.gcastarter import _parse_brief, blobs

    controls = _parse_brief("Use arrows, Space, 1-3, and hold the left mouse button to fire.")
    assert controls["keys"] == ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown",
                                 "Space", "1", "3", "2"]
    assert controls["lifecycle_keys"] == []
    assert controls["mouse"] and controls["fire"]
    gray = np.full((60, 96), 20, dtype=np.float32)
    gray[25:34, 35:61] = 220
    points = blobs(gray)
    assert points
    assert points[0] == (48 / 96, 29.5 / 60)


def test_notebook_static_opener_sequence_includes_lower_center_probe():
    from agents.gcastarter import NotebookExplorer

    explorer = NotebookExplorer(seed=7)
    info = {"width": 320, "height": 200, "controls": "Use WASD.",
            "description": "Play."}
    image = _jpeg()
    actions = [explorer.step(SimpleNamespace(image=image, elapsed_s=index * .2,
        info=info, last_action={"dropped": []})) for index in range(1, 13)]

    assert [action.get("key") for action in actions if action.get("action") == "press_key"] == [
        "Space", "Enter"]
    assert sum(action.get("action") == "click" for action in actions) == 3
    assert actions[2] == {"action": "click", "x": 160, "y": 125, "button": "left"}
    assert actions[11]["action"] == "click"  # click-blobs opener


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


def test_notebook_explorer_does_not_credit_visual_reward_during_llm_control():
    import io
    from PIL import Image
    from agents.gcastarter import NotebookExplorer, _gray

    explorer = NotebookExplorer(seed=7)
    info = {"width": 320, "height": 200, "controls": "Use arrows."}
    previous, current = _jpeg(), io.BytesIO()
    Image.new("RGB", (320, 200), "white").save(current, format="JPEG")
    previous_gray = _gray(previous)
    arm = ("keys", ("ArrowRight",))
    explorer.t = 3
    explorer.last_elapsed = .4
    explorer.previous = previous_gray
    explorer.seen.add((previous_gray[::10, ::10] // 32).astype("uint8").tobytes())
    explorer.arm = arm
    explorer.stats[arm] = [2.0, 3.0]

    explorer.step(SimpleNamespace(image=current.getvalue(), elapsed_s=.6, info=info,
        last_action={"actions": [{"action": "press_key", "key": "ArrowRight"}], "errors": []}),
        reward_eligible=False)

    assert explorer.diff >= 6.0
    assert explorer.stats[arm] == [2.0, 3.0]

    explorer.arm = arm
    explorer.static_run = 2
    explorer.step(SimpleNamespace(image=current.getvalue(), elapsed_s=.8, info=info,
        last_action={"actions": [{"action": "gamescaling_chunk"}], "errors": []}),
        reward_eligible=False)

    assert explorer.arm is None
    assert explorer.stats[arm] == [2.0, 3.0]


def test_starter_reward_eligibility_requires_confirmed_previous_cpu_action():
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    observation = SimpleNamespace(previous_result={
        "actions": [{"action": "press_key", "key": "ArrowRight"}], "errors": []})

    policy._last_action_source = "gamescaling"
    assert not policy._previous_cpu_action_confirmed(observation)

    policy._last_action_source = "gcastarter_cpu"
    policy._previous_script = {"script_id": "move", "script_execution_id": "inv",
        "step_index": 0, "dispatched_ms": 100, "step": {"keys": ["ArrowRight"],
        "mouse_buttons": [], "mouse_position": None, "wheel": 0}}
    assert not policy._previous_cpu_action_confirmed(observation)  # accepted is not physical proof

    observation.action_outcome = SimpleNamespace(input_events=[{
        "script_execution_id": "inv", "script_step_index": 0, "execution_id": "native",
        "input_dispatch_monotonic_s": 1.0,
        "event": "input_state", "physical_input_state": {"keys": ["ArrowRight"],
            "buttons": [], "wheel": 0}}], execution_events=[{
        "script_execution_id": "inv", "script_step_index": 0, "execution_id": "native",
        "state": "completed", "started_at_monotonic_s": 1.0,
        "terminated_at_monotonic_s": 1.1,
        "held_keys": [], "held_buttons": []}])
    assert policy._previous_cpu_action_confirmed(observation)
    observation.action_outcome.execution_events[0]["state"] = "failed"
    assert not policy._previous_cpu_action_confirmed(observation)


def test_starter_reward_eligibility_accepts_official_gga_success_feedback():
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy._last_action_source = "gcastarter_cpu_script"
    policy._previous_script = {"script_id": "move", "script_execution_id": "inv",
        "step_index": 0, "dispatched_ms": 100, "step": {"keys": ["w"],
        "mouse_buttons": [], "mouse_position": None, "wheel": 0}}
    observation = SimpleNamespace(previous_result={"ok": True, "tool": "sequence"},
        action_outcome=SimpleNamespace(input_events=[{
            "script_execution_id": "inv", "script_step_index": 0, "execution_id": "native",
            "input_dispatch_monotonic_s": 1.0,
            "event": "input_state", "physical_input_state": {"keys": ["w"],
                "buttons": [], "wheel": 0}}], execution_events=[{
            "script_execution_id": "inv", "script_step_index": 0, "execution_id": "native",
            "state": "completed", "started_at_monotonic_s": 1.0,
            "terminated_at_monotonic_s": 1.1,
            "held_keys": [], "held_buttons": []}]))
    assert policy._previous_cpu_action_confirmed(observation)

    observation.previous_result = {"ok": True, "tool": "skip"}
    assert policy._previous_cpu_action_confirmed(observation)  # physical completion remains authoritative
    observation.previous_result = {"ok": False, "tool": "sequence"}
    assert policy._previous_cpu_action_confirmed(observation)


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
    policy.explorer = SimpleNamespace(step=lambda _obs, **_kwargs: {"action": "skip"})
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
    policy.explorer = SimpleNamespace(step=lambda _obs, **_kwargs: {"action":"skip", "kind":"opener"},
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
    policy.explorer = SimpleNamespace(step=lambda _obs, **_kwargs: opener, last_kind="opener")
    continued = asyncio.run(policy.decide(obs))
    assert continued.decision.plan.actions == [opener]

    policy.explorer = SimpleNamespace(step=lambda _obs, **_kwargs: {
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
        {"keys": ["ArrowLeft"], "buttons": [], "wheel": 0, "x": 20, "y": 20,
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
    policy.backend = "gamescaling"
    policy._allowed_keys = {"ArrowLeft"}
    policy._allow_mouse = False
    policy._viewport = (320, 200)
    policy.reasoning_memory = _reasoning_memory()
    action = {"action": "gamescaling_chunk", "steps": [
        {"keys": ["ArrowLeft"], "buttons": [], "wheel": 0,
         "duration_ms": 33} for _ in range(6)]}
    result = SimpleNamespace(decision=SimpleNamespace(
        thinking="move left", plan=SimpleNamespace(actions=[action]),
        provider_metadata={"gamescaling_parsed": True}))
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
        provider_metadata={"gamescaling_parsed": True}))
    task = SimpleNamespace(result=lambda: result)
    policy._task = task
    policy._request_generation = 4

    policy._request_finished(task, SimpleNamespace(t=14.25, episode_id="ep1"), 4)

    assert policy.reasoning_memory.entries == [
        (14.25, "The screen is a title page; wait for the game to start.")]

    codex_policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    codex_policy.backend = "codex_app_server"
    codex_policy.reasoning_memory = _reasoning_memory()
    codex_result = SimpleNamespace(decision=SimpleNamespace(
        thinking="The screen is a title page; wait for the game to start.",
        plan=SimpleNamespace(actions=[])))
    codex_task = SimpleNamespace(result=lambda: codex_result)
    codex_policy._task = codex_task
    codex_policy._request_generation = 9
    codex_policy._request_finished(codex_task,
        SimpleNamespace(t=14.5, episode_id="ep2"), 9)
    assert codex_policy.reasoning_memory.entries == [
        (14.5, "The screen is a title page; wait for the game to start.")]


def test_reasoning_memory_clears_on_episode_activation():
    import asyncio
    from agents.gcastarter import GcaStarterPolicy

    class Client:
        reasoning_memory = "stale episode memory"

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
    assert policy.client.reasoning_memory == ""
    assert policy._mute_until == -1.0


def test_gcastarter_codex_actions_use_competition_grounding():
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.backend = "codex_app_server"
    policy._allowed_keys = {"ArrowLeft"}
    policy._allow_mouse = False
    policy._viewport = (320, 200)

    assert policy._ground_model_action({"action": "press_key", "key": "ArrowLeft"})
    assert not policy._ground_model_action({"action": "press_key", "key": "Space"})
    assert not policy._ground_model_action({"action": "click", "x": 5, "y": 5})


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


def test_codex_app_server_client_excludes_failed_model_call_from_response_latency(tmp_path):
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

    assert client.metrics["model_response_latency_s"] == []


def test_score_line_has_only_game_and_scores():
    from tools.gcastarter import score_line

    assert score_line({"game_id": "blarglike", "raw_score": 12,
                       "normalized_score": 0.25}) == (
        "blarglike raw=12 normalized=0.250000")


@pytest.mark.parametrize(("argv", "expected_model", "expected_duration"), [
    ([], "gpt-6-luna", 300.0),
    (["--model", "codex"], "gpt-6-luna", 300.0),
    (["--duration", "12.5"], "gpt-6-luna", 12.5),
])
def test_runner_model_option_selects_served_model_without_changing_score_output(
        argv, expected_model, expected_duration, monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner
    from gca.gga import OFFICIAL_GAME_ORDER

    observed = {}
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    monkeypatch.setattr(runner, "_preflight_model", lambda model: (True, None))

    async def fake_benchmark(args, *, game_started=None):
        observed["model"] = args.strategic_model.model_id
        observed["backend"] = args.strategic_model.backend
        observed["legacy_fields_absent"] = not hasattr(args, "gcastarter_json_action_prompt_variant")
        observed["benchmark_version"] = args.evaluation.benchmark_version
        observed["duration_s"] = args.evaluation.duration_s
        observed["output"] = Path(args.evaluation.output)
        start_callback = game_started
        output = Path(args.evaluation.output)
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

    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)

    assert runner.main(argv) == 0
    assert observed["model"] == expected_model
    assert observed["backend"] == "codex_app_server"
    assert observed["benchmark_version"] == runner.BENCHMARK_VERSION
    assert observed["output"].parts[-2] == "experiments"
    assert observed["output"].parts[-1].startswith("v214-")
    assert observed["legacy_fields_absent"] is True
    assert observed["duration_s"] == expected_duration
    output = capsys.readouterr()
    assert output.out.splitlines()[-1] == "model_response_time_p95=5.000000s"
    assert output.out.splitlines()[-2] == "model_response_time_p50=3.000000s"
    assert output.out.splitlines()[-3] == "overall normalized score=0.150000"
    assert len(output.out.splitlines()) == 12
    assert all("postmortem_analysis=" not in line and "script_consolidation=" not in line
               for line in output.out.splitlines())
    from datetime import datetime
    assert output.out.splitlines()[0] == "version=V2.1.4"
    start_lines = output.out.splitlines()[1:5]
    assert all(" starting " in line for line in start_lines)
    assert all(datetime.strptime(line.split(" starting ", 1)[0], "%H:%M:%S")
               for line in start_lines)
    assert [line.split(" starting ", 1)[1] for line in start_lines] == [
        game.replace("_", " ").title() for game in OFFICIAL_GAME_ORDER]
    assert output.out.splitlines()[1].endswith(" starting Asteroid Capitalist")
    assert output.out.splitlines()[5].startswith(f"{OFFICIAL_GAME_ORDER[0]} raw=")
    assert output.err == ""


def test_runner_reports_unavailable_model_response_p95_when_no_calls(monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner
    from gca.gga import OFFICIAL_GAME_ORDER

    monkeypatch.setattr(runner, "ROOT", tmp_path)
    monkeypatch.setattr(runner, "_preflight_model", lambda model: (True, None))

    async def fake_benchmark(args, *, game_started=None):
        output = Path(args.evaluation.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"aggregate_score": 0.0,
            "runs": [{"games": [
            {"game_id": game, "raw_score": 0, "normalized_score": 0.0,
             "status": "complete", "model_response_latency_s": []}
            for game in OFFICIAL_GAME_ORDER
        ]}]}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)
    assert runner.main([]) == 0
    output = capsys.readouterr()
    assert output.out.splitlines()[-1] == "model_response_time_p95=N/A"
    assert output.out.splitlines()[-2] == "model_response_time_p50=N/A"
    assert output.out.splitlines()[-3] == "overall normalized score=0.000000"
    assert all("postmortem_analysis=" not in line and "script_consolidation=" not in line
               for line in output.out.splitlines())


def test_response_time_p95_uses_nearest_rank_95th_sample():
    from tools.gcastarter import response_time_p95

    assert response_time_p95([float(value) for value in range(1, 101)]) == 95.0


def test_response_time_p50_reports_median_of_successful_samples():
    from tools.gcastarter import response_time_p50

    assert response_time_p50([4.0, 1.0, 3.0, 2.0]) == 2.5
    assert response_time_p50([]) is None


def test_model_preflight_checks_advertised_vllm_model(monkeypatch):
    import io
    import urllib.request
    import tools.gcastarter as runner

    class Response(io.BytesIO):
        def __enter__(self): return self
        def __exit__(self, *_args): self.close()

    monkeypatch.setenv("GAMESCALING_API_URL", "http://vllm.test/v1")
    monkeypatch.setattr(urllib.request, "urlopen", lambda request, timeout:
        Response(b'{"data":[{"id":"Qwen/Qwen3.5-0.8B"}]}'))

    assert runner._models_endpoint() == "http://vllm.test/v1/models"
    assert runner._preflight_model("Qwen/Qwen3.5-0.8B") == (True, None)
    ready, error = runner._preflight_model("gamescaling")
    assert ready is False
    assert "available: Qwen/Qwen3.5-0.8B" in error


def test_v2_runner_rejects_non_codex_models():
    import tools.gcastarter as runner

    with pytest.raises(SystemExit):
        runner._argument_parser().parse_args(["--model", "gamescaling"])


@pytest.mark.parametrize("duration", ["0", "-1", "nan", "inf", "not-a-number"])
def test_gcastarter_duration_rejects_non_positive_or_non_finite_values(duration):
    from tools.gcastarter import _argument_parser

    with pytest.raises(SystemExit):
        _argument_parser().parse_args(["--duration", duration])


def test_gcastarter_benchmark_profile_is_registered_for_this_agent():
    from gca.gga_benchmark import latest_registered_version
    from gca.gga_benchmark import _VERSION_EXECUTION_PROFILES
    from tools.gcastarter import BENCHMARK_VERSION, VERSION

    assert VERSION == "V2.1.4"
    assert BENCHMARK_VERSION == "V2.1.4-GCA-Starter"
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
    assert _VERSION_EXECUTION_PROFILES["V1.2.3-GCA-Starter"]["starter_version"] == "V1.2.3"
    assert _VERSION_EXECUTION_PROFILES["V1.2.4-GCA-Starter"]["starter_version"] == "V1.2.4"
    assert _VERSION_EXECUTION_PROFILES["V1.2.5-GCA-Starter"]["starter_version"] == "V1.2.5"
    assert _VERSION_EXECUTION_PROFILES["V1.2.6-GCA-Starter"]["starter_version"] == "V1.2.6"
    assert _VERSION_EXECUTION_PROFILES["V1.2.7-GCA-Starter"]["starter_version"] == "V1.2.7"
    assert _VERSION_EXECUTION_PROFILES["V1.2.9-GCA-Starter"]["starter_version"] == "V1.2.9"
    assert _VERSION_EXECUTION_PROFILES["V1.2.10-GCA-Starter"]["starter_version"] == "V1.2.10"
    assert _VERSION_EXECUTION_PROFILES["V1.2.12-GCA-Starter"]["starter_version"] == "V1.2.12"
    assert _VERSION_EXECUTION_PROFILES["V2.0.0-GCA-Starter"]["starter_version"] == "V2.0.0"
    assert _VERSION_EXECUTION_PROFILES["V2.0.1-GCA-Starter"]["starter_version"] == "V2.0.1"
    assert _VERSION_EXECUTION_PROFILES["V2.0.7-GCA-Starter"]["starter_version"] == "V2.0.7"
    assert _VERSION_EXECUTION_PROFILES["V2.0.8-GCA-Starter"]["starter_version"] == "V2.0.8"
    assert _VERSION_EXECUTION_PROFILES["V2.0.9-GCA-Starter"]["starter_version"] == "V2.0.9"
    assert _VERSION_EXECUTION_PROFILES["V2.0.14-GCA-Starter"]["starter_version"] == "V2.0.14"
    assert _VERSION_EXECUTION_PROFILES["V2.0.15-GCA-Starter"]["starter_version"] == "V2.0.15"
    assert _VERSION_EXECUTION_PROFILES["V2.0.16-GCA-Starter"]["starter_version"] == "V2.0.16"
    assert _VERSION_EXECUTION_PROFILES["V2.0.17-GCA-Starter"]["starter_version"] == "V2.0.17"
    assert _VERSION_EXECUTION_PROFILES["V2.0.18-GCA-Starter"]["starter_version"] == "V2.0.18"
    assert _VERSION_EXECUTION_PROFILES["V2.0.19-GCA-Starter"]["starter_version"] == "V2.0.19"
    assert _VERSION_EXECUTION_PROFILES["V2.0.20-GCA-Starter"]["starter_version"] == "V2.0.20"
    assert _VERSION_EXECUTION_PROFILES[BENCHMARK_VERSION]["starter_version"] == "V2.1.4"
    assert _VERSION_EXECUTION_PROFILES[BENCHMARK_VERSION]["starter_architecture"] == "script_v2"


def test_gcastarter_cpu_mode_passes_cpu_backend_without_model_preflight(
        monkeypatch, tmp_path):
    import json
    from pathlib import Path
    import tools.gcastarter as runner
    from gca.gga import OFFICIAL_GAME_ORDER

    monkeypatch.setattr(runner, "ROOT", tmp_path)
    monkeypatch.setattr(runner, "_preflight_model", lambda *_args: pytest.fail(
        "CPU mode must not contact a model endpoint"))
    observed = {}

    async def fake_benchmark(args, *, game_started=None):
        observed["backend"] = "cpu" if args.cpu_only else args.strategic_model.backend
        observed["model"] = "cpu-only" if args.cpu_only else args.strategic_model.model_id
        observed["cpu_only"] = args.cpu_only
        observed["strategic_model"] = args.strategic_model
        observed["strategic_prompt"] = args.strategic_prompt
        output = Path(args.evaluation.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"runs": [{"games": [
            {"game_id": game, "raw_score": 1, "normalized_score": 0.5,
             "status": "complete"} for game in args.evaluation.game_ids]}]}),
            encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)
    assert runner.main(["--cpu", "--qwen4", "--reasoning", "medium", "--fasteval"]) == 0
    assert observed == {"backend": "cpu", "model": "cpu-only", "cpu_only": True,
        "strategic_model": None, "strategic_prompt": None}


def test_gcastarter_cpu_policy_initializes_without_strategic_components():
    from agents._gcastarter.agent import GcaStarterV2Policy
    from agents.gga_adapter import _default_harness_factory

    policy = _default_harness_factory({"agent_kind": "gcastarter",
        "gcastarter_architecture": "script_v2", "gcastarter_cpu_only": True})
    assert isinstance(policy, GcaStarterV2Policy)
    assert policy.cpu_only is True
    assert policy.client is None
    assert not hasattr(policy, "reasoning_memory")
    assert policy.controller_id == "cpu"


def test_gcastarter_cpu_decisions_do_not_touch_strategic_pipeline(monkeypatch):
    import asyncio
    from types import SimpleNamespace
    from agents._gcastarter.agent import GcaStarterV2Policy

    policy = GcaStarterV2Policy({"gcastarter_cpu_only": True})
    game = SimpleNamespace(game_id="fixture", title="Fixture", game_rules="Press Space to start",
        width=32, height=24, player=SimpleNamespace(context=SimpleNamespace(
            control_notes="Space starts the game"), controls=SimpleNamespace(
            allowed_keys=("Space",), lifecycle_keys=("Space",), allow_clicks=False)))
    asyncio.run(policy.activate(SimpleNamespace(game=game, episode_id="cpu-episode")))

    def unexpected(*_args, **_kwargs):
        raise AssertionError("CPU-only mode entered strategic inference")

    monkeypatch.setattr(policy, "_record_strategic_screenshot", unexpected)
    monkeypatch.setattr(policy, "_harvest_strategic_response", unexpected)
    monkeypatch.setattr(policy, "_schedule_strategic_request", unexpected)
    observation = SimpleNamespace(image_bytes=_jpeg(), screenshot_path=None, t=.2,
        public_info={"width": 32, "height": 24}, previous_result=None,
        observation_id="cpu-episode:1", scene_id=None)
    decision = asyncio.run(policy.decide(observation))
    assert decision.controller_id.startswith("gcastarter_")
    assert policy.metrics["model_calls"] == 0


def test_v2_official_boundary_persists_only_v2_configuration(monkeypatch, tmp_path):
    import asyncio
    from agents._gcastarter.config import (DebugSettings, EvaluationSettings,
        GcaStarterV2Config, ScriptExecutionSettings, StrategicModelSettings,
        StrategicPromptSettings)
    import gca.gga_official_benchmark as official
    import gca.gga_official_benchmark as benchmark

    observed = {}

    def fake_official_runner(**kwargs):
        observed.update(kwargs)
        return 0

    monkeypatch.setattr(official, "run_official_gga_benchmark", fake_official_runner)
    config = GcaStarterV2Config(
        evaluation=EvaluationSettings(("asteroid_capitalist",), 12, 1, 67,
            "V2.1.4-GCA-Starter", "run-v2", tmp_path),
        strategic_model=StrategicModelSettings("gamescaling", "qwen4-35b-a3b-compact",
            "http://127.0.0.1:8080/v1", "off"),
        strategic_prompt=StrategicPromptSettings("v2", 10, 10, .6, 10, 50),
        script_execution=ScriptExecutionSettings(), debug=DebugSettings(True))

    assert asyncio.run(benchmark.run_gcastarter_v2_benchmark(config)) == 0
    persisted = observed["config"]
    agent = observed["agent_config"]
    assert set(persisted) == {"suite", "run_id", "benchmark_version", "games",
        "duration_s_per_game", "runs", "seed", "artifact_profile", "evaluation",
        "strategic_model", "strategic_prompt", "script_execution", "debug",
        "agent", "model", "reasoning_effort"}
    assert "agent57" not in repr(persisted).casefold()
    assert "tactical" not in repr(persisted).casefold()
    assert "agent57" not in repr(agent).casefold()
    assert "tactical" not in repr(agent).casefold()
    assert agent["gcastarter_architecture"] == "script_v2"
    assert agent["gcastarter_strategic_backend"] == "gamescaling"


@pytest.mark.parametrize(("backend", "model", "endpoint"), [
    ("gamescaling", "qwen3.8-27b-iq3-s", "http://127.0.0.1:30002/v1"),
    ("gamescaling", "qwen4-35b-a3b-compact", "http://127.0.0.1:8080/v1"),
])
def test_v2_policy_builds_each_openai_compatible_model_client(
        backend, model, endpoint):
    from agents._gcastarter.agent import GcaStarterV2Policy
    policy = GcaStarterV2Policy({"gcastarter_strategic_backend": backend,
        "gamescaling_model": model, "gamescaling_api_url": endpoint,
        "gamescaling_reasoning_effort": "off" if model.startswith("qwen4") else None})
    assert policy.client.model == model
    assert policy.client.url == endpoint + "/chat/completions"
    assert policy.client.reasoning_effort == ("off" if model.startswith("qwen4") else None)
    policy.client.session.close()
    policy.client._semantic_session.close()


def test_v2_policy_constructs_codex_app_server_backend():
    import asyncio
    from agents._gcastarter.agent import GcaStarterV2Policy
    policy = GcaStarterV2Policy({"gcastarter_strategic_backend": "codex_app_server",
        "gcastarter_codex_effort": "low"})
    assert policy.client.backend.model == "gpt-6-luna"
    assert policy.client.backend.effort == "low"
    asyncio.run(policy.close())


def test_v2_cli_help_contains_only_starter_options(capsys):
    import tools.gcastarter as runner

    with pytest.raises(SystemExit) as raised:
        runner.main(["--help"])
    assert raised.value.code == 0
    help_text = capsys.readouterr().out.casefold()
    assert "--cpu" in help_text and "--qwen4" in help_text and "--fasteval3" in help_text
    assert "agent57" not in help_text
    assert "tactical" not in help_text
    assert "hybrid" not in help_text
    assert "--agent" not in help_text


def test_gcastarter_v2_runner_selects_codex_app_server():
    from tools.gcastarter import _argument_parser

    args = _argument_parser().parse_args([])
    assert args.model == "codex"
    assert not args.qwen3_8
    assert args.strategic_prompt == "v1"


def test_gcastarter_accepts_second_strategic_prompt_variant():
    from tools.gcastarter import _argument_parser

    args = _argument_parser().parse_args(["--strategic-prompt", "v2"])
    assert args.strategic_prompt == "v2"


def test_gcastarter_llm_frequency_cli_defaults_to_ten_seconds_and_accepts_override():
    from tools.gcastarter import _argument_parser

    parser = _argument_parser()
    assert parser.parse_args([]).llm_freq == 10.0
    assert parser.parse_args(["--llm-freq", "3.5"]).llm_freq == 3.5
    with pytest.raises(SystemExit):
        parser.parse_args(["--llm-freq", "0"])


def test_gcastarter_initial_llm_wait_cli_defaults_to_ten_seconds_and_accepts_zero():
    from tools.gcastarter import _argument_parser

    parser = _argument_parser()
    assert parser.parse_args([]).wait_llm_call == 10.0
    assert parser.parse_args(["--wait-llm-call", "24.5"]).wait_llm_call == 24.5
    assert parser.parse_args(["--wait-llm-call", "0"]).wait_llm_call == 0.0
    with pytest.raises(SystemExit):
        parser.parse_args(["--wait-llm-call", "-1"])


def test_gcastarter_script_response_and_screenshot_cli_defaults_and_overrides():
    from tools.gcastarter import _argument_parser

    parser = _argument_parser()
    defaults = parser.parse_args([])
    assert defaults.max_scripts == 30
    assert defaults.max_words == 50
    assert defaults.sample_freq == 0.6
    configured = parser.parse_args([
        "--max-scripts", "12", "--max-words", "97", "--sample-freq", "0.4"])
    assert (configured.max_scripts, configured.max_words, configured.sample_freq) == (
        12, 97, 0.4)
    with pytest.raises(SystemExit):
        parser.parse_args(["--max-scripts", "-1"])
    with pytest.raises(SystemExit):
        parser.parse_args(["--max-words", "-1"])
    with pytest.raises(SystemExit):
        parser.parse_args(["--sample-freq", "0"])


def test_gcastarter_runner_passes_llm_frequency_to_runtime(
        monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner

    observed = {}
    monkeypatch.setattr(runner, "ROOT", tmp_path)

    async def fake_benchmark(args, *, game_started=None):
        observed.update(frequency=args.strategic_prompt.call_interval_s,
            initial_wait=args.strategic_prompt.initial_wait_s,
            max_scripts=args.strategic_prompt.max_scripts,
            max_words=args.strategic_prompt.max_words,
            sample_freq=args.strategic_prompt.screenshot_interval_s)
        output = Path(args.evaluation.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"aggregate_score": 0.5,
            "runs": [{"games": [{"game_id": game, "raw_score": 1,
                "normalized_score": 0.5, "status": "complete"}
                for game in args.evaluation.game_ids]}]}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)
    assert runner.main(["--llm-freq", "3.5", "--wait-llm-call", "24.5", "--max-scripts", "12",
        "--max-words", "97", "--sample-freq", "0.4", "--fasteval"]) == 0
    assert observed == {"frequency": 3.5, "initial_wait": 24.5,
        "max_scripts": 12, "max_words": 97,
        "sample_freq": 0.4}
    assert "version=V2.1.4" in capsys.readouterr().out


def test_strategic_prompt_v2_includes_gameplay_and_lifecycle_recommendations():
    import json
    from pathlib import Path
    from agents._gcastarter.strategic_scripts import STRATEGIC_RESPONSE_SCHEMA

    prompt_dir = Path("agents/_gcastarter/prompt_profiles")
    v1 = json.loads((prompt_dir / "strategic_scripts_v2_v1.json").read_text())
    v2 = json.loads((prompt_dir / "strategic_scripts_v2_v2.json").read_text())

    assert "controlled experiments" in v1["user_prompt"]
    full_prompt = v2["system_prompt"] + "\n" + v2["user_prompt"]
    for instruction in ("scoring objective", "controllable player", "threats",
            "concrete gameplay objective", "coordinated timed inputs", "observed game speed",
            "meaningful behavioural difference", "several seconds",
            "lifecycle_recommendations.start/restart", "preceding 10s",
            "sampled every {screenshot_frequency_s:g}s", "latest 10", "Call cadence: {llm_frequency_s:g}s",
            "Compatible script catalogue (max 30", "script_id and steps only",
            "strict V2 response schema", "populating recommended_script_ids",
            "CPU executes scripts to completion", "at most 5 existing gameplay scripts",
            "at most {max_scripts} new scripts", "at most 4 steps each",
            "at most 2 start and 2 restart scripts", "at most {max_words} words",
            "Zero new scripts is valid", "Response limits: recommended_script_ids <= 5"):
        assert instruction in full_prompt
    assert "Compatible script catalogue (max 30" in v1["user_prompt"]
    assert "controlled experiments" in v1["user_prompt"]
    assert "Response limits: recommended_script_ids <= 5" in v1["user_prompt"]
    for profile in (v1, v2):
        complete_prompt = profile["system_prompt"] + "\n" + profile["user_prompt"]
        assert "concise cumulative gameplay memory" in complete_prompt
        assert "OBSERVED: Useful behaviour and its directly observed outcome." in complete_prompt
        assert "Correct or remove contradicted observations." in complete_prompt
        assert "Treat pixel changes and action acceptance as insufficient evidence of success." in complete_prompt
        assert "within {max_words} words" in complete_prompt
        assert "State each new script's intended outcome by ID in findings" not in complete_prompt
        assert "Previous findings (max {max_words} words)" in profile["user_prompt"]
        assert "pixel_change is not score" in profile["user_prompt"]
        assert "complete cumulative memory" in profile["user_prompt"]
        assert "sampled every {screenshot_frequency_s:g}s" in profile["user_prompt"]
        assert "new_scripts <= {max_scripts}" in profile["user_prompt"]
        assert "findings <= {max_words} words" in profile["user_prompt"]
    assert STRATEGIC_RESPONSE_SCHEMA["required"] == [
        "recommended_script_ids", "lifecycle_recommendations", "new_scripts", "findings"]
    from agents.gcastarter import GcaStarterPolicy
    policy = object.__new__(GcaStarterPolicy)
    policy.strategic_prompt_variant = "v2"
    assert "scoring objective" in policy._strategic_system_prompt()
    policy.strategic_prompt_variant = "v1"
    assert "strategic gameplay analyst" in policy._strategic_system_prompt()


def test_gcastarter_qwen38_flag_selects_local_vllm_model():
    from tools.gcastarter import _argument_parser

    args = _argument_parser().parse_args(["--qwen3.8"])
    assert args.qwen3_8


def test_gcastarter_qwen38_runner_uses_configured_local_endpoint(
        monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner

    observed = {}
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    monkeypatch.setattr(runner, "_preflight_model", lambda model, endpoint=None:
        (observed.update(preflight=(model, endpoint)) or (True, None)))

    async def fake_benchmark(args, *, game_started=None):
        observed.update(model=args.strategic_model.model_id, backend=args.strategic_model.backend,
            endpoint=args.strategic_model.endpoint, version=args.evaluation.benchmark_version,
            strategic_prompt=args.strategic_prompt.variant,
            reasoning_effort=args.strategic_model.reasoning_effort)
        output = Path(args.evaluation.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"aggregate_score": 0.0,
            "runs": [{"games": [{"game_id": game, "raw_score": 0,
                "normalized_score": 0.0, "status": "complete"}
                for game in args.evaluation.game_ids]}]}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)

    assert runner.main(["--qwen3.8", "--fasteval", "--strategic-prompt", "v2"]) == 0
    expected_endpoint = "http://127.0.0.1:30002/v1"
    assert observed == {"preflight": ("qwen3.8-27b-iq3-s", expected_endpoint),
        "model": "qwen3.8-27b-iq3-s", "backend": "gamescaling",
        "endpoint": expected_endpoint, "version": runner.BENCHMARK_VERSION,
        "strategic_prompt": "v2", "reasoning_effort": None}
    assert "version=V2.1.4" in capsys.readouterr().out


def test_gcastarter_qwen4_flag_selects_strata_model_and_endpoint():
    from tools.gcastarter import _argument_parser

    args = _argument_parser().parse_args(["--qwen4"])
    assert args.qwen4 is True


def test_gcastarter_reasoning_cli_accepts_supported_effort_values():
    from tools.gcastarter import _argument_parser

    assert _argument_parser().parse_args(["--qwen4"]).reasoning is None
    assert _argument_parser().parse_args(["--qwen4", "--reasoning", "off"]).reasoning == "off"
    assert _argument_parser().parse_args(["--qwen4", "--reasoning", "high"]).reasoning == "high"
    with pytest.raises(SystemExit):
        _argument_parser().parse_args(["--qwen4", "--reasoning", "extreme"])


def test_gcastarter_qwen4_runner_uses_strata_endpoint(
        monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner

    observed = {}
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    monkeypatch.setattr(runner, "_preflight_model", lambda model, endpoint=None:
        (observed.update(preflight=(model, endpoint)) or (True, None)))

    async def fake_benchmark(args, *, game_started=None):
        observed.update(model=args.strategic_model.model_id, backend=args.strategic_model.backend,
            endpoint=args.strategic_model.endpoint, version=args.evaluation.benchmark_version,
            strategic_prompt=args.strategic_prompt.variant,
            reasoning_effort=args.strategic_model.reasoning_effort)
        output = Path(args.evaluation.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"aggregate_score": 0.0,
            "runs": [{"games": [{"game_id": game, "raw_score": 0,
                "normalized_score": 0.0, "status": "complete"}
                for game in args.evaluation.game_ids]}]}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)

    assert runner.main(["--qwen4", "--fasteval", "--strategic-prompt", "v2"]) == 0
    expected_endpoint = "http://127.0.0.1:8080/v1"
    assert observed == {"preflight": ("qwen4-35b-a3b-compact", expected_endpoint),
        "model": "qwen4-35b-a3b-compact", "backend": "gamescaling",
        "endpoint": expected_endpoint, "version": runner.BENCHMARK_VERSION,
        "strategic_prompt": "v2", "reasoning_effort": "low"}
    assert "version=V2.1.4" in capsys.readouterr().out


def test_gcastarter_reasoning_cli_overrides_qwen4_default(
        monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner

    observed = {}
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    monkeypatch.setattr(runner, "_preflight_model", lambda *_args: (True, None))

    async def fake_benchmark(args, *, game_started=None):
        observed["reasoning"] = args.strategic_model.reasoning_effort
        output = Path(args.evaluation.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"runs": [{"games": [
            {"game_id": game, "raw_score": 1, "normalized_score": 0.5,
             "status": "complete"} for game in args.evaluation.game_ids]}]}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)
    assert runner.main(["--qwen4", "--reasoning", "high", "--fasteval"]) == 0
    assert observed["reasoning"] == "high"
    assert "version=V2.1.4" in capsys.readouterr().out


def test_gcastarter_qwen4_reasoning_off_reaches_local_api_configuration(
        monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner

    observed = {}
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    monkeypatch.setattr(runner, "_preflight_model", lambda *_args: (True, None))

    async def fake_benchmark(args, *, game_started=None):
        observed["reasoning"] = args.strategic_model.reasoning_effort
        output = Path(args.evaluation.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"runs": [{"games": [
            {"game_id": game, "raw_score": 1, "normalized_score": 0.5,
             "status": "complete"} for game in args.evaluation.game_ids]}]}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)
    assert runner.main(["--qwen4", "--reasoning", "off", "--fasteval"]) == 0
    assert observed["reasoning"] == "off"
    assert "version=V2.1.4" in capsys.readouterr().out


def test_gcastarter_reasoning_off_requires_qwen4_backend(capsys):
    import tools.gcastarter as runner

    with pytest.raises(SystemExit) as raised:
        runner.main(["--reasoning", "off"])
    assert raised.value.code == 2
    assert "only supported with --qwen4" in capsys.readouterr().err


def test_gcastarter_reasoning_cli_overrides_codex_effort(
        monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner

    observed = {}
    monkeypatch.setattr(runner, "ROOT", tmp_path)

    async def fake_benchmark(args, *, game_started=None):
        observed["effort"] = args.strategic_model.reasoning_effort
        output = Path(args.evaluation.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"aggregate_score": 0.5,
            "runs": [{"games": [{"game_id": game, "raw_score": 1,
                "normalized_score": 0.5, "status": "complete"}
                for game in args.evaluation.game_ids]}]}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)
    assert runner.main(["--reasoning", "low", "--fasteval"]) == 0
    assert observed["effort"] == "low"
    assert "version=V2.1.4" in capsys.readouterr().out


def test_gamescaling_structured_request_sends_schema_and_screenshots(tmp_path):
    import asyncio
    import base64
    import io
    import json
    from PIL import Image
    from agents.gamescaling import GameScalingProposalClient

    image_path = tmp_path / "screen.png"
    Image.new("RGB", (8, 8), "#123456").save(image_path)
    schema = {"type": "object", "properties": {"findings": {"type": "string"}},
              "required": ["findings"], "additionalProperties": False}
    parsed = {"findings": "The player moved toward the objective."}
    captured = {}

    class Response:
        def raise_for_status(self):
            return None

        def json(self):
            return {"choices": [{"message": {"content": json.dumps(parsed)}}],
                    "usage": {"prompt_tokens": 12, "completion_tokens": 5,
                              "total_tokens": 17}}

    client = GameScalingProposalClient(base_url="http://127.0.0.1:30002/v1",
        model="qwen3.8-27b-iq3-s", max_tokens=4096, timeout_s=120)
    client.session.post = lambda url, **kwargs: (captured.update(url=url, body=kwargs["json"])
                                                  or Response())
    client.system_prompt = "Return a JSON script review."

    result, latency = asyncio.run(client.run_structured(prompt="Assess gameplay.",
        image_paths=[image_path], schema=schema))

    assert result["parsed"] == parsed
    assert latency >= 0
    assert client.metrics["model_calls"] == client.metrics["http_requests"] == 1
    assert client.metrics["total_tokens"] == 17
    assert captured["url"] == "http://127.0.0.1:30002/v1/chat/completions"
    body = captured["body"]
    assert body["model"] == "qwen3.8-27b-iq3-s"
    assert body["max_tokens"] == 4096
    assert "reasoning_effort" not in body
    assert body["response_format"]["json_schema"]["schema"] == schema
    assert body["messages"][0]["content"] == client.system_prompt
    image_url = body["messages"][1]["content"][1]["image_url"]["url"]
    assert image_url.startswith("data:image/jpeg;base64,")
    assert base64.b64decode(image_url.split(",", 1)[1])


def test_gamescaling_structured_request_sets_strata_reasoning_effort():
    import json
    from agents.gamescaling import GameScalingProposalClient

    captured = {}

    class Response:
        def raise_for_status(self):
            return None

        def json(self):
            return {"choices": [{"message": {"content": json.dumps({"findings": "ok"})}}]}

    client = GameScalingProposalClient(base_url="http://127.0.0.1:8080/v1",
        model="qwen4-35b-a3b-compact", reasoning_effort="low")
    client.system_prompt = ""
    client.session.post = lambda url, **kwargs: (captured.update(body=kwargs["json"])
                                                  or Response())

    client._run_structured("Return findings.", [], {"type": "object"})

    assert captured["body"]["reasoning_effort"] == "low"


def test_script_v2_accepts_gamescaling_client_for_qwen_strategic_inference():
    from agents._gcastarter.agent import GcaStarterV2Policy
    policy = GcaStarterV2Policy({
        "gcastarter_strategic_backend": "gamescaling", "gamescaling_model": "qwen3.8-27b-iq3-s",
        "gamescaling_api_url": "http://127.0.0.1:30002/v1"})
    try:
        assert policy.script_v2
        assert policy.backend == "gamescaling"
        assert policy.strategic_model_id == "qwen3.8-27b-iq3-s"
        assert policy.client.model == "qwen3.8-27b-iq3-s"
        assert policy.client.url == "http://127.0.0.1:30002/v1/chat/completions"
    finally:
        policy.client.session.close()
        policy.client._semantic_session.close()


def test_runtime_prompt_profiles_f_g_and_score_d_e_load_with_their_schemas():
    import json
    from pathlib import Path

    from agents._gcastarter.json_prompt_adapter import load_gameplay_profile
    from agents._gcastarter.adaptive_strategy import VisibleScoreReader

    for name in ("F", "G"):
        profile = load_gameplay_profile(name)
        assert profile["schema"]["properties"]["steps"]["minItems"] == 6
    for name in ("A", "D", "E"):
        reader = VisibleScoreReader(endpoint="http://localhost/v1", model="qwen", prompt_variant=name)
        assert reader.response_schema["properties"]["score"]["type"] == ["number", "null"]


def _jpeg() -> bytes:
    from PIL import Image
    import io

    stream = io.BytesIO()
    Image.new("RGB", (320, 200), "#234567").save(stream, format="JPEG")
    return stream.getvalue()


@pytest.mark.parametrize(("duration_args", "expected_duration"), [([], 100.0),
    (["--duration", "73"], 73.0)])
def test_gcastarter_fasteval_cli_selects_two_game_v2_profile(
        duration_args, expected_duration, monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner

    observed = {}
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    monkeypatch.setattr(runner, "_preflight_model", lambda _model: (True, None))

    async def fake_benchmark(args, *, game_started=None):
        observed.update({
            "games": ",".join(args.evaluation.game_ids),
            "duration_s": args.evaluation.duration_s,
            "seed": args.evaluation.seed,
            "runs": args.evaluation.repetitions,
            "debug": args.debug.enabled,
        })
        output = Path(args.evaluation.output)
        output.mkdir(parents=True, exist_ok=True)
        rows = [{"game_id": game, "raw_score": 1, "normalized_score": .5,
                 "status": "complete"} for game in args.evaluation.game_ids]
        (output / "results.json").write_text(json.dumps({"aggregate_score": .5,
            "runs": [{"games": rows}]}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)

    assert runner.main(["--fasteval", *duration_args, "--debug"]) == 0
    assert observed == {
        "games": "asteroid_capitalist,off_line", "duration_s": expected_duration, "seed": 67,
        "runs": 1, "debug": True,
    }
    output = capsys.readouterr()
    assert "asteroid_capitalist raw=1 normalized=0.500000" in output.out
    assert "off_line raw=1 normalized=0.500000" in output.out
    assert "blarglike raw=" not in output.out
    assert "cavebots raw=" not in output.out


def test_gcastarter_fasteval_absent_preserves_standard_profile(monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner
    from gca.gga import OFFICIAL_GAME_ORDER

    observed = {}
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    monkeypatch.setattr(runner, "_preflight_model", lambda _model: (True, None))

    async def fake_benchmark(args, *, game_started=None):
        observed.update({"games": ",".join(args.evaluation.game_ids),
            "duration_s": args.evaluation.duration_s})
        output = Path(args.evaluation.output)
        output.mkdir(parents=True, exist_ok=True)
        rows = [{"game_id": game, "raw_score": 1, "normalized_score": .5,
                 "status": "complete"} for game in OFFICIAL_GAME_ORDER]
        (output / "results.json").write_text(json.dumps({"aggregate_score": .5,
            "runs": [{"games": rows}]}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)

    assert runner.main([]) == 0
    assert observed == {"games": ",".join(OFFICIAL_GAME_ORDER), "duration_s": 300.0}
    capsys.readouterr()


def test_gcastarter_fasteval5_runs_five_times_and_reports_per_game_averages(
        monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner

    observed = {}
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    runs = []
    for index in range(5):
        runs.append({"games": [
            {"game_id": "asteroid_capitalist", "raw_score": index * 10,
             "normalized_score": (index + 1) / 10, "status": "complete"},
            {"game_id": "off_line", "raw_score": index * 20,
             "normalized_score": (index + 2) / 10, "status": "complete"},
        ]})

    async def fake_benchmark(args, *, game_started=None):
        observed.update(games=",".join(args.evaluation.game_ids),
            duration=args.evaluation.duration_s, runs=args.evaluation.repetitions,
            seed=args.evaluation.seed, fasteval=len(args.evaluation.game_ids) == 2)
        output = Path(args.evaluation.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"runs": runs,
            "aggregate_score": .35}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)

    assert runner.main(["--fasteval5"]) == 0

    assert observed == {"games": "asteroid_capitalist,off_line", "duration": 100.0,
        "runs": 5, "seed": 67, "fasteval": True}
    output = capsys.readouterr().out
    assert "asteroid_capitalist average raw=20.000000 normalized=0.300000 (5/5 runs)" in output
    assert "off_line average raw=40.000000 normalized=0.400000 (5/5 runs)" in output
    assert "average normalized score across games=0.350000" in output
    assert "model_response_time_p50=N/A" in output
    assert "model_response_time_p95=N/A" in output
    assert "raw=0 normalized=0.100000" not in output


def test_fasteval5_fails_when_any_game_has_fewer_than_five_successful_runs(
        monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner

    monkeypatch.setattr(runner, "ROOT", tmp_path)
    runs = [{"games": [
        {"game_id": "asteroid_capitalist", "raw_score": 1,
         "normalized_score": .5, "status": "complete"},
        {"game_id": "off_line", "raw_score": 2,
         "normalized_score": .4, "status": "complete"},
    ]} for _ in range(4)]
    runs.append({"games": [
        {"game_id": "asteroid_capitalist", "raw_score": 1,
         "normalized_score": .5, "status": "complete"},
        {"game_id": "off_line", "raw_score": None,
         "normalized_score": None, "status": "error", "error": "episode failed"},
    ]})

    async def fake_benchmark(args, *, game_started=None):
        Path(args.evaluation.output).mkdir(parents=True, exist_ok=True)
        Path(args.evaluation.output, "results.json").write_text(json.dumps({"runs": runs}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)
    assert runner.main(["--fasteval5"]) != 0
    output = capsys.readouterr()
    assert "off_line average raw=N/A normalized=N/A (4/5 runs)" in output.out
    assert "FastEval5 incomplete; averages suppressed" in output.out
    assert "only 4/5 successful repetitions" in output.err


def test_fasteval3_runs_three_times_and_reports_per_game_averages(
        monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner

    observed = {}
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    runs = [{"games": [
        {"game_id": "asteroid_capitalist", "raw_score": index * 10,
         "normalized_score": (index + 1) / 10, "status": "complete"},
        {"game_id": "off_line", "raw_score": index * 20,
         "normalized_score": (index + 2) / 10, "status": "complete"},
    ]} for index in range(3)]

    async def fake_benchmark(args, *, game_started=None):
        observed.update(runs=args.evaluation.repetitions, duration=args.evaluation.duration_s,
            games=",".join(args.evaluation.game_ids), fasteval=len(args.evaluation.game_ids) == 2)
        output = Path(args.evaluation.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"runs": runs}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)

    assert runner.main(["--fasteval3"]) == 0
    assert observed == {"runs": 3, "duration": 100.0,
        "games": "asteroid_capitalist,off_line", "fasteval": True}
    output = capsys.readouterr().out
    assert "asteroid_capitalist average raw=10.000000 normalized=0.200000 (3/3 runs)" in output
    assert "off_line average raw=20.000000 normalized=0.300000 (3/3 runs)" in output
    assert "average normalized score across games=0.250000" in output


def test_fasteval3_fails_when_repetition_is_missing(monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner

    monkeypatch.setattr(runner, "ROOT", tmp_path)
    runs = [{"games": [
        {"game_id": "asteroid_capitalist", "raw_score": 1,
         "normalized_score": .5, "status": "complete"},
        {"game_id": "off_line", "raw_score": 2,
         "normalized_score": .4, "status": "complete"},
    ]} for _ in range(2)]

    async def fake_benchmark(args, *, game_started=None):
        Path(args.evaluation.output).mkdir(parents=True, exist_ok=True)
        Path(args.evaluation.output, "results.json").write_text(json.dumps({"runs": runs}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)
    assert runner.main(["--fasteval3"]) != 0
    output = capsys.readouterr()
    assert "off_line average raw=N/A normalized=N/A (2/3 runs)" in output.out
    assert "FastEval3 incomplete; averages suppressed" in output.out
    assert "only 2/3 successful repetitions" in output.err


def test_fasteval_modes_are_mutually_exclusive():
    from tools.gcastarter import _argument_parser

    with pytest.raises(SystemExit):
        _argument_parser().parse_args(["--fasteval", "--fasteval5"])
    with pytest.raises(SystemExit):
        _argument_parser().parse_args(["--fasteval3", "--fasteval5"])


def test_v2_cli_excludes_tactical_and_agent57_prompt_overrides():
    from tools.gcastarter import _argument_parser
    from agents._gcastarter.adaptive_strategy import VisibleScoreReader

    with pytest.raises(SystemExit):
        _argument_parser().parse_args(["--use-agent57"])
    reader = VisibleScoreReader(endpoint="http://localhost/v1", model="qwen",
                                prompt_variant="A")
    assert reader.prompt_variant == "A"
    assert "Distinguish the score from health" in reader.prompt_config["system_prompt"]
    assert "Use the value paired with the score label" not in reader.prompt_config["system_prompt"]
