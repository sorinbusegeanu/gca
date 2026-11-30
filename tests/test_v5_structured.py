from dataclasses import replace
import asyncio
import json
import time
from pathlib import Path
from types import SimpleNamespace

import pytest

from agents.codecs import canonical_tool, structured_response_arguments
from harnesses.actions import ActionContract
from harnesses.hybrid import V5_RESPONSE_SCHEMA, validate_v5_response
from harnesses.base import Decision, HarnessContext, HarnessObservation
from harnesses.hybrid import HybridHarness
from harnesses.runtime import StrategicRequest


def _response(**updates):
    value = {
        "action": "wait", "mode": "macro", "scene_interpretation": "corridor",
        "objective": "reach exit", "sub_objective": "move right",
        "progress_evidence": "exit visible", "mechanics": ["jump"],
        "landmarks": ["door on right"], "action_assessment": "right worked",
        "confidence": 0.8, "provenance": "current and prior screenshots",
                "program": {"source": "tap Space; tap R", "scene_dependent": True,
                    "applicability": "corridor remains visible", "max_age_s": 5},
        "reason": "advance toward exit",
    }
    value.update(updates)
    return value


def test_v5_structured_response_schema_uses_dedicated_tool_not_note():
    contract = ActionContract(structured_schema=V5_RESPONSE_SCHEMA,
                              structured_name="gameplay_response")
    tool = canonical_tool(chat_format=True, width=800, height=600, contract=contract)
    assert tool["function"]["name"] == "gameplay_response"
    assert "note" not in tool["function"]["parameters"]["properties"]
    assert tool["function"]["parameters"] == V5_RESPONSE_SCHEMA


def test_v5_structured_response_decodes_codex_and_qwen_wire_shapes():
    expected = _response()
    openai_shape = {"choices": [{"message": {"tool_calls": [{"function": {
        "name": "gameplay_response", "arguments": json.dumps(expected)}}]}}]}
    qwen_shape = {"choices": [{"message": {"content": "<tool_call>" + json.dumps({
        "name": "gameplay_response", "arguments": expected}) + "</tool_call>"}}]}
    assert structured_response_arguments(openai_shape, "gameplay_response") == expected
    assert structured_response_arguments(qwen_shape, "gameplay_response") == expected


def test_structured_response_decodes_sglang_qwen_parameter_array():
    expected = _response()
    content = json.dumps([{
        "name": "gameplay_response", "parameters": expected,
    }])
    response = {"choices": [{"message": {"content": content}}]}
    assert structured_response_arguments(response, "gameplay_response") == expected


def test_v5_structured_response_validates_action_program_and_context():
    assert validate_v5_response(_response())["mode"] == "macro"
    cpu = _response(mode="cpu", program={"source": "", "scene_dependent": False,
                                          "applicability": "no safe input", "max_age_s": 0})
    assert validate_v5_response(cpu)["mode"] == "cpu"


@pytest.mark.parametrize("bad", [
    _response(mode="cpu"),
    _response(confidence=1.1),
    _response(program={"source": "", "scene_dependent": True,
                       "applicability": "", "max_age_s": 5}),
    {**_response(), "extra": True},
])
def test_v5_structured_response_rejects_invalid_or_ambiguous_values(bad):
    with pytest.raises(ValueError):
        validate_v5_response(bad)


def test_v5_structured_proposal_compiles_program_and_persists_strategy(tmp_path):
    class LiveShapeBackend:
        async def reset(self, _context):
            return None

        async def step(self, _observation):
            return Decision(structured_response=_response(), usage={"completion_tokens": 42})

        async def close(self):
            return None

    async def run():
        game = SimpleNamespace(
            game_rules="Press a to move.", width=320, height=240,
            player=SimpleNamespace(controls=SimpleNamespace(allowed_keys={"a"}, lifecycle_keys={"R"}, allow_clicks=False),
                                   context=SimpleNamespace(control_notes="Press a. Press any key to start.")),
        )
        harness = HybridHarness(model_id="catalog/models/codex-player.yaml",
                                response_mode="v5-structured")
        harness.vlm = LiveShapeBackend()
        await harness.activate(HarnessContext("g", game, None, ActionContract(), seed=67))
        screenshot = tmp_path / "current.png"
        from PIL import Image
        Image.new("RGB", (32, 32), "black").save(screenshot)
        now = time.monotonic()
        observation = HarnessObservation(0, 0, screenshot_path=screenshot, episode_id="ep",
            observation_id="ep:0", captured_at_monotonic_s=now, remaining_s=20)
        request = StrategicRequest("request", "ep", "ep:0", now, now + 90, "advance")
        proposal = await harness.propose(request, observation)
        assert proposal.action_program is not None
        assert proposal.action_program.actions
        assert [action["key"] for action in proposal.action_program.actions] == ["Space", "r"]
        assert harness.strategic_state["objective"] == "reach exit"
        assert harness.metrics["structured_response_valid"] == 1
        assert harness.metrics["tokens"]["completion_tokens"] == 42
        await harness.close()

    asyncio.run(run())
