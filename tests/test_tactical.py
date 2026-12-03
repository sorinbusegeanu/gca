import asyncio
import base64
from io import BytesIO
from types import SimpleNamespace

import pytest
from PIL import Image

from catalog.models import load_model
from gca.gga_benchmark import DEFAULT_CURRENT_VERSION, _version_execution_profile
from harnesses.cpu.frames import CapturedFrame, preprocess_frame
from harnesses.tactical import (
    TACTICAL_SYSTEM_PROMPT, TacticalConfig, TacticalHTTPClient, TacticalWorker,
    build_tactical_context, encode_tactical_image, parse_tactical_alias,
)


def test_tactical_profile_is_sglang_bf16_and_v87_is_canonical():
    profile = load_model("qwen3.5-0.8b-tactical")
    assert profile.backend == "http_chat"
    assert profile.serve.engine == "sglang"
    assert "bfloat16" in profile.serve.args
    assert profile.model == "Qwen/Qwen3.5-0.8B"
    assert DEFAULT_CURRENT_VERSION == "V8.7"
    assert _version_execution_profile("V8.7")["capabilities"]["tactical_vlm"] is True


def test_compact_prompt_and_multimodal_http_payload_are_bounded():
    assert len(TACTICAL_SYSTEM_PROMPT.split()) < 100
    candidates = ((1, {"action": "press_key", "key": "ArrowLeft"}),
                  (2, {"action": "click", "x": .5, "y": .5}))
    context = build_tactical_context(objective="collect crystals", guidance="avoid enemy",
        mechanics=("arrows move",), recent=("left=blocked",), candidates=candidates)
    assert len(context.split()) < 250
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
    assert payload["chat_template_kwargs"] == {"enable_thinking": False}
    assert payload["regex"] == "^(?:0|1|2)$"
    assert sum(part["type"] == "image_url" for part in payload["messages"][1]["content"]) == 1
    assert payload["messages"][0]["content"] == TACTICAL_SYSTEM_PROMPT


@pytest.mark.parametrize("text, count, expected", [
    ("0", 4, 0), ("4", 4, 4),
])
def test_numeric_response_validation(text, count, expected):
    assert parse_tactical_alias(text, count) == expected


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

    def close(self):
        pass


@pytest.mark.asyncio
async def test_worker_recommendation_is_fresh_contextual_and_consumed_once():
    client = _FakeClient()
    worker = TacticalWorker(TacticalConfig(enabled=True), client)
    observation = _observation()
    candidates = (("left", {"action": "press_key", "key": "ArrowLeft"}),
                  ("right", {"action": "press_key", "key": "ArrowRight"}))
    worker.submit(observation, objective="collect", objective_id="goal-1",
        scene_id="scene-1", candidates=candidates)
    await worker._task
    assert len(client.calls) == 1
    assert worker.metrics["image_tokens"] == 30
    current = ({"id": "left", "action": candidates[0][1]},
               {"id": "right", "action": candidates[1][1]})
    rec = worker.take_valid(observation, scene_id="scene-1", objective="goal-1",
                            current_candidates=current, now_s=11.0)
    assert rec is not None and rec.candidate_id == "right"
    assert rec.action["key"] == "ArrowRight"
    with pytest.raises(TypeError):
        rec.action["key"] = "ArrowLeft"
    assert worker.take_valid(observation, scene_id="scene-1", objective="goal-1",
                             current_candidates=current, now_s=11.0) is None
    await worker.close()


@pytest.mark.asyncio
async def test_worker_expires_stale_or_context_changed_recommendations():
    worker = TacticalWorker(TacticalConfig(enabled=True), _FakeClient())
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


@pytest.mark.asyncio
async def test_worker_failure_keeps_cpu_path_unblocked_and_episode_reset_isolated():
    worker = TacticalWorker(TacticalConfig(enabled=True), _FakeClient(fail=True))
    old = _observation("episode-old", 1)
    candidates = (("left", {"action": "press_key", "key": "ArrowLeft"}),)
    worker.submit(old, objective="survive", candidates=candidates)
    await worker._task
    assert worker.metrics["errors"] == 1
    assert worker.recommendation is None
    worker.reset_episode("episode-new")
    new = _observation("episode-new", 1, capture_s=20)
    worker.submit(new, objective="survive", candidates=candidates)
    await worker._task
    assert worker.recommendation.episode_id == "episode-new"
    await worker.close()
