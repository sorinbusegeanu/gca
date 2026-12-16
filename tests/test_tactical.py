import asyncio
import base64
import sys
from io import BytesIO
from pathlib import Path
from types import SimpleNamespace

import pytest
from PIL import Image

from catalog.models import load_model
from gca.gga_benchmark import latest_registered_version, _version_execution_profile
from harnesses.cpu.frames import CapturedFrame, preprocess_frame
from harnesses.cpu.adaptive_explorer import AdaptiveExplorer
from harnesses.tactical import (
    TACTICAL_SYSTEM_PROMPT, TacticalConfig, TacticalHTTPClient, TacticalServerManager, TacticalWorker,
    TacticalResponseTruncatedError,
    build_tactical_context, build_tactical_views, encode_tactical_image,
    split_public_instructions,
    parse_tactical_alias, parse_tactical_response, TacticalRecommendation,
)


def test_tactical_context_builder_accepts_compact_spatial_estimates():
    context = build_tactical_context(objective="reach target", spatial_context=(
        '{"camera_displacement":[4,0],"player_track_id":"entity-1"}'), candidates=())
    assert "camera_displacement" in context
    assert "player_track_id" in context


def test_tactical_context_preserves_complete_gameplay_and_scoring_instructions():
    instructions = (
        "Traverse a turn-based dungeon, gathering nutrients from flowers and batteries "
        "for power, and take the stairs down before the battery runs out. "
        "Score is the current floor number times the nutrients gathered.")
    context = build_tactical_context(objective=instructions, candidates=())
    assert context.startswith(f"Goal: {instructions}\n")
    assert "before the battery runs out" in context
    assert "floor number times the nutrients gathered" in context


def test_tactical_context_separates_complete_controls_from_the_goal():
    description = (
        "Traverse a turn-based dungeon, gathering nutrients from flowers and batteries "
        "for power, and take the stairs down before the battery runs out. "
        "Score is the current floor number times the nutrients gathered.")
    controls = (
        "Press any key to begin; use the arrow keys for one grid step per press "
        "(presses made while a step is still animating are ignored). Every move, "
        "including bumping a wall, costs battery. When the battery reaches 0 the run ends.")

    context = build_tactical_context(objective=description, controls=controls,
        candidates=())

    assert context.startswith(f"Goal: {description}\n")
    assert f"Controls: {controls}" in context
    assert "still animating are ignored" in context
    assert "bumping a wall, costs battery" in context
    assert "Traverse a turn-based dungeon" not in context.removeprefix(
        f"Goal: {description}\n")


def test_public_instruction_split_avoids_duplicated_brief_and_preserves_control_notes():
    description = "Traverse the level and collect resources."
    controls = "Press a key to start; use arrows. Every move costs energy."
    task_prompt = f"{description}\nControls: {controls}"
    duplicated_brief = f"{description} {task_prompt} {controls}"

    goal, control_notes = split_public_instructions(description, controls,
        task_prompt, duplicated_brief)

    assert goal == description
    assert control_notes == controls


def test_tactical_worker_submit_records_separated_full_controls(tmp_path):
    from harnesses.base import HarnessObservation

    image = BytesIO()
    Image.new("RGB", (64, 64), "black").save(image, format="PNG")
    visual = preprocess_frame(CapturedFrame(frame_id=4, episode_id="ep",
        captured_at_monotonic_s=10.0, received_at_monotonic_s=10.01,
        compressed_rgb=image.getvalue(), source_format="png"))
    observation = HarnessObservation(step_index=4, t=.8,
        episode_id="ep", observation_id="ep:4", visual_frame=visual)
    controls = "Use arrows one grid step per press; steps animate and every move costs battery."
    worker = TacticalWorker(TacticalConfig(enabled=True))
    captured = {}
    worker.client.request = lambda **kwargs: (captured.update(kwargs) or "0", {})
    worker.event_sink = lambda kind, record: captured.update(record) if kind == "tactical.request" else None

    async def submit_and_wait():
        worker.submit(observation, objective="Reach the exit.", controls=controls,
            candidates=(("down", {"action": "press_key", "key": "ArrowDown"}),))
        await worker._task
        await worker.close()

    asyncio.run(submit_and_wait())

    assert "Goal: Reach the exit." in captured["user_prompt"]
    assert f"Controls: {controls}" in captured["user_prompt"]
    assert captured["text"].splitlines()[0] == "Goal: Reach the exit."


def test_tactical_profile_is_sglang_bf16_and_registry_has_hybrid_default():
    profile = load_model("qwen3.5-0.8b-tactical")
    assert profile.backend == "http_chat"
    assert profile.serve.engine == "sglang"
    assert "bfloat16" in profile.serve.args
    assert profile.model == "Qwen/Qwen3.5-0.8B"
    assert _version_execution_profile(latest_registered_version("hybrid"))["agent"] == "hybrid"
    profile_config = _version_execution_profile("V8.8.4")
    assert profile_config["artifact_profile"] == "lean"
    assert profile_config["capabilities"]["tactical_vlm"] is True
    assert _version_execution_profile("V8.7")["capabilities"]["tactical_vlm"] is True


def test_v1024_uses_bounded_candidate_alias_tactical_contract():
    profile = _version_execution_profile("V10.2.24")
    assert profile["tactical_response_mode"] == "numeric"
    assert profile["tactical_max_output_tokens"] == 16
    assert profile["capabilities"] == _version_execution_profile("V10.2.23")["capabilities"]


def test_v102_structured_tactical_response_budget_covers_findings_schema():
    profile = _version_execution_profile("V10.2")
    assert profile["tactical_max_output_tokens"] == 256
    assert TacticalConfig(enabled=True, response_mode="structured",
        max_output_tokens=256).max_output_tokens == 256
    with pytest.raises(ValueError, match="output and candidate limits"):
        TacticalConfig(enabled=True, response_mode="structured", max_output_tokens=257)


def test_v888_matched_profiles_keep_only_tactical_variant_different():
    a = _version_execution_profile("V8.8.8-A")
    b = _version_execution_profile("V8.8.8-B")
    c = _version_execution_profile("V8.8.8-C")
    assert a["capabilities"]["tactical_vlm"] is False and a["tactical_vlm"] is False
    assert b["capabilities"]["tactical_vlm"] is True and b["tactical_response_mode"] == "numeric"
    assert b["tactical_max_image"] == 384 and not b["tactical_adaptive_visual_input"]
    assert c["tactical_response_mode"] == "structured" and c["tactical_adaptive_visual_input"]
    assert c["tactical_max_image"] == 768 and c["tactical_max_output_tokens"] == 128
    for field in ("games", "runs", "duration_s_per_game", "model", "reasoning_effort", "seed"):
        assert a.get(field) == b.get(field) == c.get(field)


def test_tactical_server_interpreter_prefers_explicit_then_isolated_environment(tmp_path, monkeypatch):
    from gca.gga_benchmark import _tactical_server_interpreter
    isolated = tmp_path / ".venv-sglang" / "bin" / "python"
    isolated.parent.mkdir(parents=True)
    target = tmp_path / "system" / "python3"
    target.parent.mkdir()
    target.touch()
    target.chmod(0o755)
    isolated.symlink_to(target)
    monkeypatch.delenv("GCA_TACTICAL_SERVER_PYTHON", raising=False)
    assert _tactical_server_interpreter(SimpleNamespace(tactical_server_interpreter=None),
        project_root=tmp_path) == str(isolated)
    assert Path(_tactical_server_interpreter(SimpleNamespace(tactical_server_interpreter=None),
        project_root=tmp_path)).is_symlink()
    external = tmp_path / "cuda-python"
    external.touch()
    assert _tactical_server_interpreter(SimpleNamespace(
        tactical_server_interpreter=str(external)), project_root=tmp_path) == str(external)


def test_current_profile_uses_v883_all_four_games_300s_seed67_and_lean():
    profile = _version_execution_profile("V8.8.4")
    assert profile["duration_s_per_game"] == 300 and profile["runs"] == 1
    assert profile["repeat_same_seed"] is True
    assert profile["artifact_profile"] == "lean" and profile["tactical_vlm"] is True
    assert all(profile["capabilities"].values())


@pytest.mark.parametrize(("version", "mode", "enabled", "adaptive", "size"), [
    ("V8.8.8-A", "numeric", False, False, 384),
    ("V8.8.8-B", "numeric", True, False, 384),
    ("V8.8.8-C", "structured", True, True, 768),
])
def test_abti_accepts_matched_tactical_profiles(version, mode, enabled, adaptive, size):
    from tools.abti.checks import _profile_mismatches
    profile = _version_execution_profile(version)
    config = {
        "benchmark_version": version,
        "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"],
        "runs": 1, "seed": 67, "headless": True, "model": "gpt-6-luna",
        "agent": "hybrid", "hybrid_config": "V8.1",
        "hybrid_response_mode": "v8.1b-coaching",
        "response_contract_version": "gca-v8.1b-minimal-v1",
        "objective_reward_mode": "coach", "backend": "codex_cli",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "repeat_seed_policy": "same base seed for every repetition", "artifact_profile": "lean",
        "capabilities": profile["capabilities"],
        "tactical_vlm": {"enabled": enabled, "model": "Qwen/Qwen3.5-0.8B",
            "precision": "bfloat16", "thinking": "off", "response_mode": mode,
            "adaptive_visual_input": adaptive, "max_image_size": [size, size],
            **({"max_output_tokens": 128} if adaptive else {})},
        "duration_s_per_game": 300,
    }
    assert _profile_mismatches(config) == []


def test_abti_accepts_recorded_v87_dual_model_configuration():
    from tools.abti.checks import _profile_mismatches
    config = {
        "benchmark_version": "V8.7", "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"],
        "runs": 1, "seed": 67, "headless": True, "model": "gpt-6-luna",
        "agent": "hybrid", "hybrid_config": "V8.1",
        "hybrid_response_mode": "v8.1b-coaching",
        "response_contract_version": "gca-v8.1b-minimal-v1",
        "objective_reward_mode": "coach", "backend": "codex_cli",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "repeat_seed_policy": "same base seed for every repetition",
        "capabilities": {name: True for name in (
            "entity_discovery", "entity_tracking", "dynamic_cpu_candidates",
            "semantic_learning", "reusable_behaviors", "productive_persistence",
            "mechanics_experiments", "continuous_capture", "tactical_vlm")},
        "tactical_vlm": {"enabled": True, "model": "Qwen/Qwen3.5-0.8B",
            "precision": "bfloat16", "thinking": "off"},
        "duration_s_per_game": 300,
    }
    assert _profile_mismatches(config) == []


def test_abti_accepts_v881_lean_configuration():
    from tools.abti.checks import _profile_mismatches
    config = {
        "benchmark_version": "V8.8.2", "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"],
        "runs": 1, "seed": 67, "headless": True, "model": "gpt-6-luna",
        "agent": "hybrid", "hybrid_config": "V8.1", "hybrid_response_mode": "v8.1b-coaching",
        "response_contract_version": "gca-v8.1b-minimal-v1", "objective_reward_mode": "coach",
        "backend": "codex_cli", "reasoning_effort": "medium", "model_thinking": "medium",
        "repeat_seed_policy": "same base seed for every repetition", "artifact_profile": "lean",
        "capabilities": {name: True for name in (
            "entity_discovery", "entity_tracking", "dynamic_cpu_candidates", "semantic_learning",
            "reusable_behaviors", "productive_persistence", "mechanics_experiments",
            "continuous_capture", "tactical_vlm")},
        "tactical_vlm": {"enabled": True, "model": "Qwen/Qwen3.5-0.8B",
            "precision": "bfloat16", "thinking": "off"},
        "duration_s_per_game": 300,
    }
    assert _profile_mismatches(config) == []


def test_compact_prompt_and_multimodal_http_payload_are_bounded():
    assert len(TACTICAL_SYSTEM_PROMPT.split()) < 100
    candidates = ((1, {"action": "press_key", "key": "ArrowLeft"}),
                  (2, {"action": "click", "x": .5, "y": .5}))
    context = build_tactical_context(objective="collect crystals", guidance="avoid enemy",
        mechanics=("arrows move",), recent=("left=blocked",), candidates=candidates)
    assert len(context.split()) < 250
    described = build_tactical_context(objective="reach exit", candidates=((1,
        {"action": "press_key", "key": "ArrowRight"}, {"behavior": "navigate to stairs",
            "target_id": "stairs-2", "expected_effect": "reach lower floor"}),))
    assert "intent=navigate to stairs" in described
    assert "target=stairs-2" in described
    assert "effect=reach lower floor" in described
    image_data, size = encode_tactical_image(Image.new("RGB", (1000, 500), "red"))
    assert size == (384, 192)
    raw = base64.b64decode(image_data.split(",", 1)[1])
    with Image.open(BytesIO(raw)) as image:
        assert image.format == "JPEG" and image.size == size

    captured = {}

    class Response:
        def raise_for_status(self):
            pass

        def json(self):
            return {"choices": [{"message": {"content": "2"}}],
                    "usage": {"prompt_tokens": 100, "completion_tokens": 1}}

    def post(url, *, json, timeout):
        captured.update(url=url, payload=json, timeout=timeout)
        return Response()

    client = TacticalHTTPClient(TacticalConfig(enabled=True), post=post)
    text, usage = client.request(text=context, image_data_url=image_data, candidate_count=2)
    assert text == "2" and usage["completion_tokens"] == 1
    assert captured["url"].endswith("/v1/chat/completions")
    payload = captured["payload"]
    assert payload["temperature"] == 0 and payload["max_tokens"] == 16
    assert payload["top_p"] == 1.0 and payload["top_k"] == 1
    assert payload["chat_template_kwargs"] == {"enable_thinking": False}
    assert payload["regex"] == "^(?:0|1|2)$"
    assert sum(part["type"] == "image_url" for part in payload["messages"][1]["content"]) == 1
    assert payload["messages"][0]["content"] == TACTICAL_SYSTEM_PROMPT


def test_structured_tactical_payload_uses_json_schema_and_multiple_visual_views():
    captured = {}
    class Response:
        def raise_for_status(self): pass
        def json(self):
            return {"choices": [{"message": {"content": '{"kind":"candidate","id":"1"}'}}],
                    "usage": {}}
    def post(url, *, json, timeout):
        captured["payload"] = json
        return Response()
    config = TacticalConfig(enabled=True, response_mode="structured", max_image_size=(768, 768),
                            adaptive_visual_input=True, max_output_tokens=64)
    client = TacticalHTTPClient(config, post=post)
    images = (("overview", "data:image/jpeg;base64,AA=="),
              ("player entity p1 region .2,.2,.3,.3", "data:image/jpeg;base64,AA=="))
    text, _ = client.request(text="Goal: move. Actions: 1 right", image_views=images,
        candidate_count=1, candidate_ids=("1",), response_mode="structured")
    assert text == '{"kind":"candidate","id":"1"}'
    payload = captured["payload"]
    assert payload["response_format"]["type"] == "json_schema"
    schema = payload["response_format"]["json_schema"]["schema"]
    candidate_branch = next(item for item in schema["oneOf"]
                            if item["properties"]["kind"]["const"] == "candidate")
    assert candidate_branch["properties"]["id"]["enum"] == ["1"]
    assert payload["response_format"]["json_schema"]["strict"] is True
    content = payload["messages"][1]["content"]
    assert sum(item["type"] == "image_url" for item in content) == 2
    assert any("player entity" in item.get("text", "") for item in content)


def test_tactical_provider_overflow_compacts_views_and_records_context_evidence():
    captured = []
    class Response:
        def __init__(self, *, status=200, content="1", body=""):
            self.status_code = status
            self.ok = 200 <= status < 300
            self.text = body
            self.content = content
        def raise_for_status(self):
            if not self.ok:
                raise RuntimeError(f"HTTP {self.status_code}")
        def json(self):
            return {"choices": [{"finish_reason": "stop",
                "message": {"content": self.content}}], "usage": {"prompt_tokens": 25}}

    def post(_url, *, json, timeout):
        captured.append(json)
        if len(captured) == 1:
            return Response(status=413, body="maximum context length exceeded")
        return Response()

    client = TacticalHTTPClient(TacticalConfig(enabled=True, context_capacity=2048), post=post)
    images = (("overview", "data:image/jpeg;base64,AA=="),
              ("target crop", "data:image/jpeg;base64,AA=="),
              ("previous frame for motion comparison", "data:image/jpeg;base64,AA=="))
    content, usage = client.request(text="Goal: collect keys. Recent: moved left.",
        image_views=images, candidate_count=1)
    assert content == "1"
    assert len(captured) == 2
    assert [part["image_url"]["url"] for part in captured[1]["messages"][1]["content"]
            if part["type"] == "image_url"] == ["data:image/jpeg;base64,AA=="]
    assert usage["_gca_context"]["recovery_used"] is True
    assert usage["_gca_context"]["compactions"]


def test_tactical_truncation_retry_records_each_bounded_attempt():
    class Response:
        status_code = 200
        ok = True

        def __init__(self, finish_reason, content, completion_tokens):
            self.finish_reason = finish_reason
            self.content = content
            self.completion_tokens = completion_tokens

        def json(self):
            return {"choices": [{"finish_reason": self.finish_reason,
                "message": {"content": self.content}}],
                "usage": {"prompt_tokens": 80, "completion_tokens": self.completion_tokens}}

    calls = []
    replies = [Response("length", '{"partial":', 16), Response("stop", "1", 1)]

    def post(_url, *, json, timeout):
        calls.append(json)
        return replies.pop(0)

    client = TacticalHTTPClient(TacticalConfig(enabled=True, response_mode="numeric",
        max_output_tokens=16), post=post)
    content, usage = client.request(text="Goal: choose useful action.", candidate_count=1)

    attempts = usage["_gca_context"]["inference_attempts"]
    assert content == "1"
    assert [row["finish_reason"] for row in attempts] == ["length", "stop"]
    assert [row["max_tokens"] for row in attempts] == [call["max_tokens"] for call in calls]
    assert attempts[0]["completion_tokens"] == 16
    assert attempts[1]["completion_tokens"] == 1
    assert attempts[1]["max_tokens"] > attempts[0]["max_tokens"]


def test_repeated_tactical_truncation_raises_with_bounded_attempt_diagnostics():
    class Response:
        status_code = 200
        ok = True

        def json(self):
            return {"choices": [{"finish_reason": "length",
                "message": {"content": "partial response"}}], "usage": {"completion_tokens": 16}}

    calls = []
    client = TacticalHTTPClient(TacticalConfig(enabled=True, response_mode="numeric",
        max_output_tokens=16), post=lambda _url, *, json, timeout: calls.append(json) or Response())

    with pytest.raises(RuntimeError, match="remained truncated after compact recovery") as raised:
        client.request(text="Goal: choose useful action.", candidate_count=1)

    attempts = raised.value.attempts
    assert len(attempts) == len(calls) == 2
    assert [row["finish_reason"] for row in attempts] == ["length", "length"]
    assert all(row["max_tokens"] == call["max_tokens"] for row, call in zip(attempts, calls))
    assert all(row["response_excerpt"] == "partial response" for row in attempts)


@pytest.mark.parametrize("response", [
    'Here is the decision: {"kind":"candidate","id":"1","behavior":"move toward goal",'
        '"expected_effect":"player gets closer to goal"}',
    '```json\n{"kind":"candidate","id":"1","behavior":"move toward goal",'
        '"expected_effect":"player gets closer to goal"}\n```',
])
def test_structured_tactical_parser_recovers_json_object_from_model_wrappers(response):
    parsed = parse_tactical_response(response, {"1"}, mode="structured")
    assert parsed["kind"] == "candidate"
    assert parsed["id"] == "1"


def test_structured_parser_does_not_promote_nested_object_from_truncated_response():
    truncated = ('{"kind":"action","action":{"action":"click","x":0.5,"y":0.5},'
                 '"findings":[{"entity_id":"target","bbox":[0.1,0.2,0.3')
    with pytest.raises(ValueError, match="valid JSON object"):
        parse_tactical_response(truncated, {"1"}, mode="structured")


def test_invalid_optional_tactical_finding_does_not_discard_valid_action():
    parsed = parse_tactical_response(
        '{"kind":"candidate","id":"1","behavior":"approach target",'
        '"expected_effect":"player approaches target","findings":[{"semantic_role":"target",'
        '"bbox":[0.8,0.8,0.2,0.9],"confidence":0.9}]}',
        {"1"}, mode="structured")
    assert parsed["kind"] == "candidate"
    assert parsed["id"] == "1"
    assert parsed["findings"] == []


def test_tactical_sampling_parameters_are_configurable_independently():
    captured = {}

    class Response:
        def raise_for_status(self):
            pass

        def json(self):
            return {"choices": [{"message": {"content": "1"}}]}

    def post(url, *, json, timeout):
        captured.update(json)
        return Response()

    client = TacticalHTTPClient(TacticalConfig(temperature=0.3, top_p=0.9, top_k=7), post=post)
    client.request(text="choose", candidate_count=1)
    assert (captured["temperature"], captured["top_p"], captured["top_k"]) == (0.3, 0.9, 7)


@pytest.mark.parametrize("response, expected", [
    ('{"kind":"candidate","id":"2","behavior":"approach target",'
     '"expected_effect":"player moves closer"}', "candidate"),
    ('{"kind":"action","action":{"action":"press_key","key":"ArrowRight"},'
     '"behavior":"move right","expected_effect":"player advances"}', "action"),
    ('{"kind":"entity","entity_id":"target-1","mode":"avoid",'
     '"behavior":"evade threat","expected_effect":"distance from threat increases"}', "entity"),
    ('{"kind":"target","x":0.75,"y":0.25,"mode":"interact",'
     '"behavior":"interact with target","expected_effect":"target interaction occurs"}', "target"),
    ('{"kind":"move","direction":"left","behavior":"evade threat",'
     '"expected_effect":"distance from threat increases"}', "move"),
    ('{"kind":"abstain","reason":"insufficient_visual_evidence"}', "abstain"),
])
def test_structured_response_contract_accepts_safe_decision_kinds(response, expected):
    parsed = parse_tactical_response(response, {"1", "2"}, mode="structured")
    assert parsed["kind"] == expected


def test_structured_tactical_recommendation_carries_behavior_target_and_expected_effect():
    from harnesses.tactical import TACTICAL_STRUCTURED_SYSTEM_PROMPT, _structured_decoding_schema

    response = '{"kind":"candidate","id":"1","behavior":"approach the exit",' \
        '"target_id":"exit-2","expected_effect":"player moves closer to the exit"}'
    parsed = parse_tactical_response(response, {"1"}, mode="structured")
    assert parsed["behavior"] == "approach the exit"
    assert parsed["target_id"] == "exit-2"
    assert parsed["expected_effect"] == "player moves closer to the exit"

    branch = next(item for item in _structured_decoding_schema(("1",))["oneOf"]
                  if item["properties"]["kind"].get("const") == "candidate")
    assert {"behavior", "expected_effect", "target_id"} <= set(branch["properties"])
    assert {"behavior", "expected_effect"} <= set(branch["required"])
    assert "most useful immediate behaviour" in TACTICAL_STRUCTURED_SYSTEM_PROMPT
    assert "expected visible effect" in TACTICAL_STRUCTURED_SYSTEM_PROMPT


def test_structured_tactical_behavior_fields_are_bounded_and_validated():
    with pytest.raises(ValueError, match="behavior"):
        parse_tactical_response('{"kind":"candidate","id":"1",'
            '"expected_effect":"moves closer"}', {"1"}, mode="structured")
    with pytest.raises(ValueError, match="target_id"):
        parse_tactical_response('{"kind":"candidate","id":"1",'
            '"behavior":"approach","target_id":4,"expected_effect":"moves closer"}',
            {"1"}, mode="structured")


def test_structured_action_response_infers_behavior_from_action_when_omitted():
    parsed = parse_tactical_response(
        '{"kind":"action","action":{"action":"wait"},'
        '"expected_effect":"player remains stationary"}',
        set(), mode="structured")

    assert parsed["behavior"] == "wait"
    assert parsed["expected_effect"] == "player remains stationary"


@pytest.mark.parametrize("response", [
    '{"kind":"candidate","id":"9","behavior":"approach","expected_effect":"moves"}',
    '{"kind":"move","direction":"teleport","behavior":"approach","expected_effect":"moves"}',
    '{"kind":"target","x":1.1,"y":0.5,"behavior":"interact","expected_effect":"interaction"}',
    '{"kind":"abstain","reason":"guess"}',
    '{"kind":"action","action":{"action":"report_broken"}}',
])
def test_structured_response_contract_rejects_invalid_candidates_and_coordinates(response):
    with pytest.raises(ValueError):
        parse_tactical_response(response, {"1", "2"}, mode="structured")


def test_mouse_disabled_tactical_schema_only_offers_keyboard_or_candidate_actions():
    from harnesses.tactical import _structured_decoding_schema

    schema = _structured_decoding_schema(("1",), allow_mouse=False)
    branches = schema["oneOf"]
    action = next(branch for branch in branches
                  if branch["properties"]["kind"].get("const") == "action")
    entity = next(branch for branch in branches
                  if branch["properties"]["kind"].get("const") == "entity")
    target = next(branch for branch in branches
                  if branch["properties"]["kind"].get("const") == "target")

    action_types = {variant["properties"]["action"]["const"]
                    for variant in action["properties"]["action"]["oneOf"]}
    assert action_types == {"press_key", "press_keys"}
    assert entity["properties"]["mode"]["enum"] == ["approach", "avoid"]
    assert target["properties"]["mode"]["enum"] == ["approach", "avoid"]
    assert "mode" in target["required"]


def test_http_client_applies_game_mouse_capability_to_structured_schema():
    captured = {}

    class Response:
        def raise_for_status(self):
            pass

        def json(self):
            return {"choices": [{"message": {"content": '{"kind":"abstain",'
                '"reason":"no_useful_intervention"}'}}]}

    def post(_url, *, json, timeout):
        captured.update(json)
        return Response()

    client = TacticalHTTPClient(TacticalConfig(response_mode="structured"), post=post)
    client.request(text="choose", candidate_count=1, candidate_ids=("1",),
                   response_mode="structured", allow_mouse=False)
    schema = captured["response_format"]["json_schema"]["schema"]
    action = next(branch for branch in schema["oneOf"]
                  if branch["properties"]["kind"].get("const") == "action")
    assert len(action["properties"]["action"]["oneOf"]) == 2
    assert "Mouse input is unavailable" in captured["messages"][0]["content"]


@pytest.mark.parametrize("response", [
    '{"kind":"action","action":{"action":"mouse_move","x":0.5,"y":0.5},'
        '"behavior":"interact","expected_effect":"pointer moves"}',
    '{"kind":"entity","entity_id":"target-1","mode":"interact",'
        '"behavior":"interact","expected_effect":"target reacts"}',
    '{"kind":"target","x":0.5,"y":0.5,"mode":"interact",'
        '"behavior":"interact","expected_effect":"target reacts"}',
])
def test_tactical_parser_rejects_mouse_proposals_when_game_disallows_mouse(response):
    with pytest.raises(ValueError, match="mouse interactions are not available"):
        parse_tactical_response(response, {"1"}, mode="structured", allow_mouse=False)


def test_mouse_disabled_target_without_mode_defaults_to_keyboard_approach():
    parsed = parse_tactical_response(
        '{"kind":"target","x":0.4,"y":0.6,"behavior":"approach target",'
        '"expected_effect":"player reaches target"}', {"1"},
        mode="structured", allow_mouse=False)
    assert parsed["mode"] == "approach"


def test_tactical_overview_and_crops_keep_full_viewport_coordinates_and_scale_details():
    image = Image.new("RGB", (1280, 720), "black")
    views = build_tactical_views(image, max_size=(768, 768), entities=(
        {"track_id": "player-1", "semantic_role": "player", "bbox": (630, 350, 650, 370), "confidence": .95},
        {"track_id": "enemy-1", "semantic_role": "threat", "bbox": (800, 300, 820, 320), "confidence": .9},
    ), ui_regions=((.75, .0, .2, .1, "health"),), max_crops=3)
    assert len(views) == 4
    assert views[0][0] == "overview"
    overview = Image.open(BytesIO(base64.b64decode(views[0][1].split(",", 1)[1])))
    player = Image.open(BytesIO(base64.b64decode(views[1][1].split(",", 1)[1])))
    assert overview.size == (384, 216)
    assert max(player.size) == 768
    assert "full-frame region" in views[1][0]


def test_tactical_health_check_requires_the_configured_served_model(caplog):
    class Response:
        status_code = 200
        def __init__(self, model_id, context_length=None):
            self.model_id = model_id
            self.context_length = context_length
        def json(self): return {"data": [{"id": self.model_id,
            **({"context_length": self.context_length} if self.context_length else {})}]}

    client = TacticalHTTPClient(TacticalConfig(enabled=True, model="Qwen/Qwen3.5-0.8B"))
    client._session.get = lambda *args, **kwargs: Response("other/model")
    assert not client.health_check()
    assert "expected model" in client.last_health_error
    client._session.get = lambda *args, **kwargs: Response("Qwen/Qwen3.5-0.8B", 6144)
    assert client.health_check()
    assert client.provider_context_capacity == 6144
    assert client.last_health_error is None
    client._session.get = lambda *args, **kwargs: (_ for _ in ()).throw(ConnectionError("offline endpoint"))
    assert not client.health_check()
    assert "offline endpoint" in client.last_health_error
    assert "Tactical endpoint health check failed" in caplog.text
    client.close()


def test_tactical_event_sink_failure_is_counted_and_logged(caplog):
    worker = TacticalWorker(TacticalConfig(enabled=True))
    worker.event_sink = lambda *_args: (_ for _ in ()).throw(RuntimeError("trace sink failed"))
    worker._emit_event("tactical.request", {"request_id": "r1"})
    assert worker.metrics["event_sink_errors"] == 1
    assert worker.metrics["last_event_sink_error"] == "RuntimeError: trace sink failed"
    assert "Tactical event sink failed" in caplog.text
    asyncio.run(worker.close())


@pytest.mark.parametrize("text, count, expected", [
    ("0", 4, 0), ("4", 4, 4),
])
def test_numeric_response_validation(text, count, expected):
    assert parse_tactical_alias(text, count) == expected


@pytest.mark.parametrize("force_explore", [False, True])
def test_tactical_candidate_flows_through_existing_cpu_selector(force_explore):
    explorer = AdaptiveExplorer()
    explorer.candidates = [
        {"_candidate_key": "move:left", "action": "press_key", "key": "ArrowLeft"},
        {"_candidate_key": "move:right", "action": "press_key", "key": "ArrowRight"},
    ]
    candidate_id = explorer.action_candidates()[1]["id"]
    explorer.set_tactical_recommendation(candidate_id)
    index, rationale = explorer._select("scene|goal", force_explore=force_explore)
    assert index == 1
    assert "tactical" in rationale.casefold()


@pytest.mark.parametrize("text", ["1 or 2", "1.0", "-1", "5", "", "<|action|>1"])
def test_invalid_or_unavailable_action_alias_is_rejected(text):
    with pytest.raises(ValueError):
        parse_tactical_alias(text, 4)


def _observation(episode="episode-a", frame_id=4, capture_s=10.0):
    import io
    image = Image.new("RGB", (640, 360), "green")
    data = io.BytesIO()
    image.save(data, format="JPEG")
    frame = preprocess_frame(CapturedFrame(frame_id, episode, capture_s, capture_s,
        data.getvalue()))
    return SimpleNamespace(episode_id=episode, observation_id=f"obs-{frame_id}",
                           visual_frame=frame)


class _FakeClient:
    def __init__(self, response="2", fail=False):
        self.response = response
        self.fail = fail
        self.calls = []

    def request(self, **kwargs):
        self.calls.append(kwargs)
        if self.fail:
            raise TimeoutError("mock timeout")
        return self.response, {"prompt_tokens": 44, "completion_tokens": 1,
                               "prompt_tokens_details": {"image_tokens": 30}}

    def health_check(self, timeout_s=1.0):
        return not self.fail

    def close(self):
        pass


def test_structured_warmup_accepts_valid_discarded_proposal_without_executing_it():
    async def scenario():
        client = _FakeClient(response='{"kind":"move","direction":"right",'
            '"behavior":"move toward goal","expected_effect":"player advances"}')
        worker = TacticalWorker(TacticalConfig(enabled=True, response_mode="structured"), client)
        result = await worker.warmup()
        assert result["response_kind"] == "move"
        assert len(client.calls) == 1
        assert client.calls[0]["candidate_count"] == 0
        assert worker.recommendation is None
        assert worker.available
        await worker.close()
    asyncio.run(scenario())


def test_worker_recommendation_is_fresh_contextual_and_consumed_once():
    async def scenario():
        client = _FakeClient()
        profile = _version_execution_profile("V10.2.24")
        worker = TacticalWorker(TacticalConfig(enabled=True,
            response_mode=profile["tactical_response_mode"],
            max_output_tokens=profile["tactical_max_output_tokens"]), client)
        observation = _observation()
        candidates = (("left", {"action": "press_key", "key": "ArrowLeft"},
                       {"behavior": "move away from hazard", "target_id": "hazard-1",
                        "expected_effect": "increase separation"}),
                      ("right", {"action": "press_key", "key": "ArrowRight"},
                       {"behavior": "navigate to stairs", "target_id": "stairs-2",
                        "expected_effect": "reach lower floor"}))
        worker.submit(observation, objective="collect", objective_id="goal-1",
            scene_id="scene-1", candidates=candidates, allow_mouse=False)
        await worker._task
        assert len(client.calls) == 1
        assert client.calls[0]["allow_mouse"] is False
        assert "intent=navigate to stairs" in client.calls[0]["text"]
        assert "target=stairs-2" in client.calls[0]["text"]
        assert "effect=reach lower floor" in client.calls[0]["text"]
        assert worker.metrics["image_tokens"] == 30
        current = ({"id": "left", "action": candidates[0][1]},
                   {"id": "right", "action": candidates[1][1]})
        rec = worker.take_valid(observation, scene_id="scene-1", objective="goal-1",
                                current_candidates=current, now_s=11.0)
        assert rec is not None and rec.candidate_id == "right"
        assert rec.selected_alias == 2
        assert rec.action["key"] == "ArrowRight"
        with pytest.raises(TypeError):
            rec.action["key"] = "ArrowLeft"
        assert worker.take_valid(observation, scene_id="scene-1", objective="goal-1",
                                 current_candidates=current, now_s=11.0) is None
        await worker.close()
    asyncio.run(scenario())


def test_worker_trace_reports_adaptive_view_usage_for_capability_health():
    async def scenario():
        worker = TacticalWorker(TacticalConfig(enabled=True, adaptive_visual_input=True,
            max_image_size=(768, 768)), _FakeClient())
        events = []
        worker.event_sink = lambda kind, payload: events.append((kind, payload))
        worker.submit(_observation(), objective="reach the target", candidates=(),
            entities=({"track_id": "target-1", "semantic_role": "target",
                       "confidence": .9, "bbox": [200, 100, 240, 140]},))
        await worker._task
        request = next(payload for kind, payload in events if kind == "tactical.request")
        assert request["adaptive_visual_input"] is True
        assert request["visual_view_count"] == 2
        assert request["crop_count"] == 1
        assert request["visual_view_labels"][0] == "overview"
        await worker.close()
    asyncio.run(scenario())


def test_structured_worker_resolves_candidate_alias_and_preserves_proposal_and_abstention_reason():
    async def scenario():
        client = _FakeClient(response='{"kind":"candidate","id":"2",'
            '"behavior":"approach target","target_id":"exit-2",'
            '"expected_effect":"player moves closer"}')
        worker = TacticalWorker(TacticalConfig(enabled=True, response_mode="structured",
            max_output_tokens=64), client)
        observation = _observation()
        candidates = (("left", {"action": "press_key", "key": "ArrowLeft"}),
                      ("right", {"action": "press_key", "key": "ArrowRight"}))
        worker.submit(observation, objective="collect", candidates=candidates)
        await worker._task
        rec = worker.take_valid(observation, scene_id="", objective="collect",
            current_candidates=({"id":"left","action":candidates[0][1]},
                                {"id":"right","action":candidates[1][1]}), now_s=11)
        assert rec is not None and rec.candidate_id == "right" and rec.selected_alias == 2
        assert rec.behavior == "approach target" and rec.target_id == "exit-2"
        assert rec.expected_effect == "player moves closer"
        await worker.close()

        abstain = _FakeClient(response='{"kind":"abstain","reason":"no_suitable_action"}')
        worker = TacticalWorker(TacticalConfig(enabled=True, response_mode="structured",
            max_output_tokens=64), abstain)
        worker.submit(observation, objective="collect", candidates=())
        await worker._task
        rec = worker.take_valid(observation, scene_id="", objective="collect",
            current_candidates=(), now_s=11)
        assert rec is not None and rec.kind == "abstain"
        assert rec.abstention_reason == "no_suitable_action"
        await worker.close()
    asyncio.run(scenario())


def test_structured_parse_failures_retain_bounded_provider_response_for_diagnosis():
    async def scenario():
        raw = '{"decision":"press","key":"ArrowRight"}'
        worker = TacticalWorker(TacticalConfig(enabled=True, response_mode="structured"),
            _FakeClient(response=raw))
        events = []
        worker.event_sink = lambda kind, payload: events.append((kind, payload))
        worker.submit(_observation(), objective="move", candidates=())
        await worker._task
        failure = next(payload for kind, payload in events
            if kind == "tactical.response" and payload.get("state") == "failed")
        assert failure["raw_response"] == raw
        assert worker.metrics["errors"] == 1
        await worker.close()
    asyncio.run(scenario())


def test_worker_failure_event_preserves_tactical_attempt_diagnostics():
    async def scenario():
        attempts = [
            {"attempt": 1, "max_tokens": 16, "finish_reason": "length", "completion_tokens": 16},
            {"attempt": 2, "max_tokens": 144, "finish_reason": "length", "completion_tokens": 144},
        ]

        class TruncatedClient:
            def request(self, **_kwargs):
                raise TacticalResponseTruncatedError(attempts)

            def close(self):
                return None

        worker = TacticalWorker(TacticalConfig(enabled=True), TruncatedClient())
        events = []
        worker.event_sink = lambda kind, payload: events.append((kind, payload))
        worker.submit(_observation(), objective="choose", candidates=())
        await worker._task
        failure = next(payload for kind, payload in events
            if kind == "tactical.response" and payload.get("state") == "failed")
        assert failure["inference_attempts"] == attempts
        assert worker.metrics["errors"] == 1
        await worker.close()
    asyncio.run(scenario())


def test_hybrid_validates_and_registers_safe_action_proposals_and_maps_target_coordinates():
    from harnesses.hybrid import HybridHarness
    harness = object.__new__(HybridHarness)
    harness.explorer = AdaptiveExplorer()
    harness.explorer.viewport = (1000, 500)
    harness.explorer._allowed_keys = {"ArrowRight", "ArrowLeft"}
    harness.explorer._continuous_keys = set()
    harness.explorer._allow_mouse = True
    harness.explorer.candidates = [{"_candidate_key": "cpu:right", "action": "press_key",
        "key": "ArrowRight"}]
    harness._current_entity_evidence = lambda: []
    observation = SimpleNamespace(episode_id="episode-a")
    action_rec = SimpleNamespace(kind="action", candidate_id=None,
        proposal={"kind":"action", "action":{"action":"press_key", "key":"ArrowRight"}},
        entity_id=None)
    candidate_id, action, reason = harness._resolve_tactical_recommendation(action_rec,
        observation, "scene")
    assert reason is None and action["key"] == "ArrowRight"
    assert candidate_id in {item["id"] for item in harness.explorer.action_candidates()}
    target_rec = SimpleNamespace(kind="target", candidate_id=None,
        proposal={"kind":"target", "x":.75, "y":.25, "mode":"interact"}, entity_id=None)
    _candidate, target_action, reason = harness._resolve_tactical_recommendation(target_rec,
        observation, "scene")
    # Tactical candidate coordinates stay normalized until the explorer's
    # single executor-boundary conversion.
    assert reason is None and target_action["x"] == .75 and target_action["y"] == .25
    assert target_action["coordinate_space"] == "normalized"
    edge_rec = SimpleNamespace(kind="action", candidate_id=None,
        proposal={"kind":"action", "action":{"action":"click", "x":1.0, "y":1.0}},
        entity_id=None)
    _candidate, edge_action, reason = harness._resolve_tactical_recommendation(
        edge_rec, observation, "scene")
    assert edge_action is None and reason == "action_not_in_current_candidate_set"
    invalid_rec = SimpleNamespace(kind="action", candidate_id=None,
        proposal={"kind":"action", "action":{"action":"press_key", "key":"flying"}},
        entity_id=None)
    _candidate, _action, reason = harness._resolve_tactical_recommendation(invalid_rec,
        observation, "scene")
    assert reason and reason.startswith("action_validation_failed")
    harness.explorer._allow_mouse = False
    mouse_rec = SimpleNamespace(kind="action", candidate_id=None,
        proposal={"kind": "action", "action": {"action": "mouse_move", "x": .5, "y": .5}},
        entity_id=None)
    assert harness._resolve_tactical_recommendation(mouse_rec, observation, "scene")[2] == (
        "mouse_interaction_not_available")


def test_entity_proposal_requires_fresh_track_and_registers_context_bound_candidate():
    from harnesses.hybrid import HybridHarness
    harness = object.__new__(HybridHarness)
    harness.explorer = AdaptiveExplorer()
    harness.explorer.viewport = (100, 50)
    harness.explorer._allowed_keys = {"ArrowLeft"}
    harness.explorer._continuous_keys = set()
    harness.explorer._allow_mouse = True
    harness.explorer.candidates = []
    harness._current_entity_evidence = lambda: [{"track_id":"resource-1", "scene_id":"scene-a",
        "confidence":.9, "missed_observations":0, "centroid":(80, 25),
        "bbox":(75,20,85,30), "semantic_role":"resource"}]
    rec = SimpleNamespace(kind="entity", candidate_id=None, entity_id="resource-1",
        proposal={"kind":"entity", "entity_id":"resource-1", "mode":"interact"})
    candidate, action, reason = harness._resolve_tactical_recommendation(rec,
        SimpleNamespace(episode_id="e"), "scene-a")
    assert reason is None and action["action"] == "click"
    assert harness.explorer._tactical_candidates
    stale = SimpleNamespace(kind="entity", candidate_id=None, entity_id="missing",
        proposal={"kind":"entity", "entity_id":"missing", "mode":"interact"})
    assert harness._resolve_tactical_recommendation(stale, SimpleNamespace(episode_id="e"),
        "scene-a")[2] == "entity_missing_stale_or_inapplicable"


def test_tactical_authority_adapts_to_contextual_outcomes_and_can_interrupt():
    from harnesses.hybrid import HybridHarness
    harness = object.__new__(HybridHarness)
    harness.explorer = AdaptiveExplorer()
    harness._tactical_outcome_stats = {}
    rec = SimpleNamespace(objective_id="goal", scene_id="scene", source_capture_s=__import__("time").monotonic(), kind="candidate")
    assert harness._tactical_authority_for(rec, "move:right")[0] == "advisory"
    harness._tactical_outcome_stats["goal|scene|move:right"] = {"positive":4,"negative":0}
    assert harness._tactical_authority_for(rec, "move:right")[0] == "preferred"
    harness._tactical_outcome_stats["goal|scene|move:left"] = {"positive":0,"negative":4}
    assert harness._tactical_authority_for(rec, "move:left")[0] == "advisory"
    harness.explorer._active_trial_candidate_id = "move:left"
    harness.explorer.set_tactical_recommendation("move:right", weight=.5, authority="intervention")
    assert harness.explorer._trial_interruption_reason == "fresh_tactical_recommendation"


def test_repeated_preferred_tactical_recommendation_interrupts_other_active_cpu_trial():
    import time

    explorer = AdaptiveExplorer()
    explorer.candidates = [
        {"_candidate_key": "move:left", "action": "press_key", "key": "ArrowLeft"},
        {"_candidate_key": "move:right", "action": "press_key", "key": "ArrowRight"},
    ]
    left_id, right_id = [row["id"] for row in explorer.action_candidates()]
    now = time.monotonic()
    # The same tactical candidate persisted from an earlier eligible observation.
    explorer.set_tactical_recommendation(right_id, weight=.28, authority="preferred")
    explorer._active_trial_candidate_id = left_id
    explorer._active_trial_action = 0
    explorer._active_trial_id = "cpu-trial-left"
    explorer._active_trial_context_key = "scene"
    explorer._active_trial_context_dimensions = {}
    explorer._active_trial_started_at_s = now - .1
    explorer._active_trial_execution_started_at_s = now - .1
    explorer._active_trial_window_started_at_s = now - .1
    explorer._active_trial_max_duration_s = 10.0
    explorer._active_trial_remaining = 3
    explorer._active_trial_last_rerank_at_s = now - .1
    explorer._last_selected_candidate_id = left_id
    explorer._last_selected_at_s = now - .1

    # A refreshed recommendation for the same tactical action must still be
    # compared with the active CPU trial, not with its previous recommendation.
    explorer.set_tactical_recommendation(right_id, weight=.28, authority="preferred")
    observation = SimpleNamespace(episode_id="episode", observation_id="obs",
        t=1.0, captured_at_monotonic_s=now, remaining_s=10.0, action_outcome=None)
    proposal = explorer._select_from_assessment(observation,
        SimpleNamespace(stagnated=False, visual_change=0.0), None, "scene", False,
        now, count_decision=False)

    assert proposal.candidate_id == right_id
    assert proposal.candidate_trial_id != "cpu-trial-left"
    assert "tactical recommendation" in proposal.decision.thinking


def test_unavailable_tactical_endpoint_has_terminal_request_record_without_static_prompt():
    async def scenario():
        client = _FakeClient()
        client.health_check = lambda timeout_s=1.0: False
        worker = TacticalWorker(TacticalConfig(enabled=True), client)
        events = []
        worker.event_sink = lambda kind, payload: events.append((kind, payload))
        worker.set_available(False, "startup failed")
        worker._health_check_after_s = 0
        observation = _observation()
        worker.submit(observation, objective="collect", candidates=(
            ("left", {"action": "press_key", "key": "ArrowLeft"}),))
        await worker._task
        skipped = next(payload for kind, payload in events if kind == "tactical.request.skipped")
        assert skipped["state"] == "skipped"
        assert not any(kind == "tactical.request" for kind, _ in events)
        assert "system_prompt" not in skipped
        assert client.calls == []
        await worker.close()
    asyncio.run(scenario())


def test_worker_expires_stale_or_context_changed_recommendations():
    async def scenario():
        worker = TacticalWorker(TacticalConfig(enabled=True), _FakeClient(response="1"))
        observation = _observation()
        candidates = (("left", {"action": "press_key", "key": "ArrowLeft"}),
                      ("right", {"action": "press_key", "key": "ArrowRight"}))
        worker.submit(observation, objective="collect", objective_id="goal-1",
            scene_id="scene-1", candidates=candidates)
        await worker._task
        current = tuple({"id": key, "action": value} for key, value in candidates)
        assert worker.take_valid(observation, scene_id="scene-2", objective="goal-1",
            current_candidates=current, now_s=11.0) is None
        worker.recommendation = None
        worker.submit(observation, objective="collect", objective_id="goal-1",
            scene_id="scene-1", candidates=candidates)
        await worker._task
        assert worker.take_valid(observation, scene_id="scene-1", objective="goal-1",
            current_candidates=current, now_s=13.0) is None
        assert worker.metrics["expired"] == 1
        await worker.close()
    asyncio.run(scenario())


def test_new_tactical_submission_does_not_erase_completed_unconsumed_recommendation():
    async def scenario():
        worker = TacticalWorker(TacticalConfig(enabled=True), _FakeClient(response="1"))
        observation = _observation()
        candidates = (("left", {"action": "press_key", "key": "ArrowLeft"}),)
        worker.submit(observation, objective="collect", objective_id="goal-1",
            scene_id="scene-1", candidates=candidates)
        await worker._task
        completed = worker.recommendation
        assert completed is not None

        # A recommendation can finish after the current decision's arbitration
        # point but before the next frame is submitted. Keep it for take_valid()
        # to accept or reject using its TTL and current context.
        worker.submit(_observation("episode-1", 2, capture_s=10.2),
            objective="collect", objective_id="goal-1", scene_id="scene-1",
            candidates=candidates)
        assert worker.recommendation is completed
        await worker.close()
    asyncio.run(scenario())


def test_worker_failure_keeps_cpu_path_unblocked_and_episode_reset_isolated():
    async def scenario():
        worker = TacticalWorker(TacticalConfig(enabled=True), _FakeClient(fail=True))
        old = _observation("episode-old", 1)
        candidates = (("left", {"action": "press_key", "key": "ArrowLeft"}),)
        worker.submit(old, objective="survive", candidates=candidates)
        await worker._task
        assert worker.metrics["errors"] == 1
        assert worker.recommendation is None
        worker.reset_episode("episode-new")
        worker.client.fail = False
        worker.client.response = "1"
        new = _observation("episode-new", 1, capture_s=20)
        await asyncio.sleep(.3)
        worker.submit(new, objective="survive", candidates=candidates)
        if worker._task and not worker._task.done():
            await worker._task
        await worker._task
        assert worker.recommendation.episode_id == "episode-new"
        assert worker.metrics["recoveries"] == 1
        assert worker.metrics["submitted"] == 1
        await worker.close()
    asyncio.run(scenario())


def test_malformed_tactical_response_is_validation_failure_not_endpoint_outage():
    async def scenario():
        worker = TacticalWorker(TacticalConfig(enabled=True), _FakeClient(response="not-an-action"))
        worker.submit(_observation(), objective="survive", candidates=(
            ("left", {"action": "press_key", "key": "ArrowLeft"}),))
        await worker._task
        assert worker.metrics["invalid"] == 1
        assert worker.metrics["errors"] == 1
        assert worker.available is True
        assert worker.recommendation is None
        await worker.close()
    asyncio.run(scenario())


def test_tactical_timeout_surfaces_late_http_failure(caplog):
    import logging
    import time

    class SlowFailClient(_FakeClient):
        def request(self, **_kwargs):
            time.sleep(0.3)
            raise RuntimeError("late tactical transport failure")

    async def scenario():
        client = SlowFailClient()
        client.health_check = lambda timeout_s=1.0: True
        worker = TacticalWorker(TacticalConfig(enabled=True, timeout_s=0.005), client)
        worker.submit(_observation(), objective="survive", candidates=(
            ("left", {"action": "press_key", "key": "ArrowLeft"}),))
        await worker._task
        assert worker.metrics["errors"] == 1
        await worker.close()

    with caplog.at_level(logging.ERROR, logger="harnesses.tactical"):
        asyncio.run(scenario())
    assert "failed while draining after timeout" in caplog.text
    assert "late tactical transport failure" in caplog.text


def test_tactical_disabled_worker_never_sends_requests():
    async def scenario():
        client = _FakeClient()
        worker = TacticalWorker(TacticalConfig(enabled=False), client)
        worker.submit(_observation(), objective="survive",
            candidates=(("left", {"action": "press_key", "key": "ArrowLeft"}),))
        await asyncio.sleep(0)
        assert not client.calls
        await worker.close()
    asyncio.run(scenario())


def test_episode_finish_records_queued_observation_as_skipped_before_trace_reset():
    async def scenario():
        worker = TacticalWorker(TacticalConfig(enabled=True), _FakeClient())
        events = []
        worker.event_sink = lambda kind, payload: events.append((kind, payload))
        worker._latest_pending = (0, "request-pending", "episode-old", "obs-old", 7,
            10.0, False, "scene", "goal", "text", (), _observation().visual_frame, None)
        await worker.finish_episode()
        assert events == [("tactical.request.skipped", {
            "request_id": "request-pending", "episode_id": "episode-old",
            "observation_id": "obs-old", "source_frame_id": 7,
            "source_capture_s": 10.0, "state": "skipped",
            "reason": "episode_finished_before_submission"})]
        assert worker.metrics["skipped"] == 1
        await worker.close()
    asyncio.run(scenario())


def test_tactical_latency_distribution_retains_complete_episode_samples():
    async def scenario():
        client = _FakeClient(response="1")
        worker = TacticalWorker(TacticalConfig(enabled=True), client)
        observation = _observation()
        for _ in range(70):
            worker.submit(observation, objective="goal", candidates=(
                ("left", {"action": "press_key", "key": "ArrowLeft"}),))
            await worker._task
        assert worker.metrics["submitted"] == 70
        assert len(worker.metrics["latency_s"]) == 70
        assert len(worker.metrics["events"]) == 64
        await worker.close()
    asyncio.run(scenario())


def test_server_manager_reuses_external_endpoint_without_claiming_ownership():
    async def scenario():
        calls = []
        manager = TacticalServerManager(profile_name="qwen3.5-0.8b-tactical",
            endpoint="http://127.0.0.1:30001/v1",
            probe=lambda _: {"data": [{"id": "Qwen/Qwen3.5-0.8B"}]},
            spawn=lambda *args, **kwargs: calls.append(args))
        assert await manager.ensure_ready() == "preexisting_endpoint"
        assert manager.process is None and calls == []
        await manager.close()
    asyncio.run(scenario())


def test_server_manager_starts_and_stops_owned_local_server(tmp_path):
    async def scenario():
        captured = {}
        probes = iter(({"data": [{"id": "wrong-model"}]},
                       {"data": [{"id": "Qwen/Qwen3.5-0.8B"}]}))

        class Process:
            returncode = None
            def __init__(self):
                self.terminated = False
            def terminate(self):
                self.terminated = True
                self.returncode = 0
            async def wait(self):
                return self.returncode

        process = Process()
        async def spawn(*args, **kwargs):
            captured.update(args=args, kwargs=kwargs)
            return process

        venv_bin = tmp_path / "isolated-venv" / "bin"
        venv_bin.mkdir(parents=True)
        interpreter_link = venv_bin / "python"
        interpreter_link.symlink_to(sys.executable)
        manager = TacticalServerManager(profile_name="qwen3.5-0.8b-tactical",
            endpoint="http://127.0.0.1:30001/v1", precision="bfloat16",
            startup_timeout_s=1, interpreter=str(interpreter_link),
            probe=lambda _: next(probes), spawn=spawn)
        assert await manager.ensure_ready() == "managed_local"
        assert "--model" in captured["args"]
        assert "qwen3.5-0.8b-tactical" in captured["args"]
        assert captured["args"][0] == str(interpreter_link)
        assert captured["args"][captured["args"].index("--port") + 1] == "30001"
        assert captured["kwargs"]["env"]["PATH"].startswith(f"{venv_bin}:")
        assert captured["kwargs"]["env"]["HF_HUB_OFFLINE"] == "1"
        assert captured["kwargs"]["env"]["TRANSFORMERS_OFFLINE"] == "1"
        assert captured["kwargs"]["env"]["HF_DATASETS_OFFLINE"] == "1"
        assert captured["kwargs"]["env"]["HF_HUB_DISABLE_TELEMETRY"] == "1"
        await manager.close()
        assert process.terminated
        assert manager.process is None
    asyncio.run(scenario())


def test_tactical_serve_model_forces_offline_hub_resolution(monkeypatch):
    from types import SimpleNamespace
    import tools.serve_model as serve_model

    captured = {}
    monkeypatch.setattr(serve_model, "load_model", lambda _: SimpleNamespace(
        model="Qwen/Qwen3.5-0.8B", serve=SimpleNamespace(engine="sglang",
            weights="Qwen/Qwen3.5-0.8B", args=["--dtype", "bfloat16"])))
    monkeypatch.setattr(serve_model.importlib.util, "find_spec", lambda _: object())
    monkeypatch.setattr(serve_model.shutil, "which", lambda _: "/isolated/bin/sglang")
    monkeypatch.setattr(serve_model.subprocess, "call", lambda command, env: captured.update(
        command=command, env=env) or 0)
    for name in ("HF_HUB_OFFLINE", "TRANSFORMERS_OFFLINE", "HF_DATASETS_OFFLINE",
                 "HF_HUB_DISABLE_TELEMETRY"):
        monkeypatch.delenv(name, raising=False)

    assert serve_model.main(["--model", "qwen3.5-0.8b-tactical"]) == 0
    assert captured["env"]["HF_HUB_OFFLINE"] == "1"
    assert captured["env"]["TRANSFORMERS_OFFLINE"] == "1"
    assert captured["env"]["HF_DATASETS_OFFLINE"] == "1"
    assert captured["env"]["HF_HUB_DISABLE_TELEMETRY"] == "1"


def test_compatible_http_inference_can_use_in_memory_screenshot_bytes():
    from agents.client import CUAClient
    image = Image.new("RGB", (7, 5), "purple")
    stream = BytesIO()
    image.save(stream, format="JPEG")
    observation = CUAClient._observation_bytes(Path("/tmp/nonexistent-capture.jpg"), stream.getvalue())
    assert observation.width == 7 and observation.height == 5
    assert observation.data_url.startswith("data:image/jpeg;base64,")


def test_vlm_history_trim_does_not_delete_capture_store_owned_images(tmp_path):
    from collections import deque
    from harnesses.vlm.harness import VLMConfig, VLMHarness
    image_path = tmp_path / "shared-frame.jpg"
    image_path.write_bytes(b"owned by frame store")
    harness = object.__new__(VLMHarness)
    harness.config = VLMConfig(history_steps=1, images_max=1)
    harness._screenshots = deque([image_path, tmp_path / "newer.jpg"])
    harness._trim_screenshots()
    assert image_path.exists()


def test_minimal_http_vlm_uses_ram_image_and_filters_missing_optional_history(tmp_path):
    from harnesses.base import HarnessObservation
    from harnesses.vlm.harness import VLMConfig, VLMHarness
    from agents.types import ContextEntry

    calls = []
    class Client:
        def get_actions(self, screenshot, context_entries, deadline, screenshot_bytes=None):
            calls.append((screenshot, tuple(context_entries), deadline, screenshot_bytes))
            return []
        def pop_logged_interaction(self):
            return {}

    frame_bytes = BytesIO()
    Image.new("RGB", (20, 12), "orange").save(frame_bytes, format="JPEG")
    captured = preprocess_frame(CapturedFrame(10, "episode", 1.0, 1.0, frame_bytes.getvalue()))
    absent = tmp_path / "evicted-history.jpg"
    harness = VLMHarness(model_id="codex-player", config=VLMConfig(minimal_context=True))
    harness.profile = SimpleNamespace(backend="http_chat")
    harness._client = Client()
    observation = HarnessObservation(0, .2, screenshot_path=tmp_path / "ram-only-current.jpg",
        episode_id="episode", observation_id="episode:0", visual_frame=captured,
        memory_context=(ContextEntry(type="image", role="user", image_path=absent),))
    import asyncio
    asyncio.run(harness.step(observation))
    assert calls[0][0] == observation.screenshot_path
    assert calls[0][3] == captured.compressed_rgb
    assert calls[0][1] == ()
