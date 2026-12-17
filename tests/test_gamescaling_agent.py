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
    current = messages[-1]["content"][1]["image_url"]["url"]
    assert current.startswith("data:image/jpeg;base64,")
    decoded = base64.b64decode(current.split(",", 1)[1])
    assert Image.open(io.BytesIO(decoded)).getpixel((0, 0))[2] > 100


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
    monkeypatch.setattr("agents.gamescaling.encode_gamescaling_execution_action",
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


def test_gamescaling_version_is_default_for_its_agent_and_explicit_label_is_preserved():
    from gca.gga_benchmark import latest_registered_version, resolve_registered_version

    version = latest_registered_version("gamescaling")
    assert version == "V10.2.94-gamescaling-independent-cpu-adapter"
    assert resolve_registered_version("gamescaling", "V10.2.94-gamescaling-independent-cpu-adapter") == version


def test_abti_accepts_registered_gamescaling_runtime_configuration():
    from tools.abti.checks import _profile_mismatches
    from gca.gga import OFFICIAL_GAME_ORDER
    config = {"benchmark_version":"V10.2.94-gamescaling-independent-cpu-adapter",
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
        async def decide(self,_observation,**_kwargs): return SimpleNamespace()
        def select_from_assessment(self,_observation):
            return SimpleNamespace(candidate_id="cpu-action",decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[{"action":"press_key","key":"A"}])))
        def score_external_candidate(self,_candidate,_context):
            return {"candidate_id":"gs-action","final_score":1.0,
                "eligible":True,"rejection_penalty":0.0}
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
        await asyncio.sleep(0)
        current = SimpleNamespace(**{**vars(observation), "observation_id":"ep:2",
            "captured_at_monotonic_s":time.monotonic()})
        return first, await policy.decide(current)
    first, selected = asyncio.run(run())
    assert first.controller_id == "gamescaling-cpu-arbitration"
    assert selected.controller_id == "gamescaling"
    assert selected.decision.plan.actions[0]["action"] == "gamescaling_chunk"
