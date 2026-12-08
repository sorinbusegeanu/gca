from __future__ import annotations

from pathlib import Path
from dataclasses import replace
from types import SimpleNamespace

import pytest
from PIL import Image
from catalog.models import load_model

from agents.client import CUAClient
from agents.context_management import (ContextManager, ContextOverflowError,
                                       validate_structured_value)
from agents.types import (ContextEntry, CUAClientConfig, ModelRateLimitError,
                          ModelRequestError, ModelTurn)
from harnesses.actions import ActionContract


def test_structured_validator_supports_json_schema_union_types():
    schema = {"type": ["object", "null"], "properties": {
        "controller": {"type": ["object", "null"]}},
        "required": ["controller"]}

    assert validate_structured_value({"controller": None}, schema) is None
    assert validate_structured_value(None, {"type": ["object", "null"]}) is None
    error = validate_structured_value([], schema)
    assert error and "expected one of" in error


def test_estimator_counts_text_schema_images_and_completion_reserve():
    manager = ContextManager(model="vision-test", context_capacity=4096)
    payload = {
        "messages": [{"role": "system", "content": "system rules"},
                     {"role": "user", "content": [
                         {"type": "text", "text": "play"},
                         {"type": "image_url", "image_url": {"url": "data:image/png;base64,AA", "detail": "high"}},
                     ]}],
        "response_format": {"type": "json_schema", "json_schema": {"schema": {"type": "object"}}},
        "max_tokens": 128,
    }
    estimate = manager.estimate(payload)
    assert estimate.message_count == 2
    assert estimate.text_input_tokens > 0
    assert estimate.image_input_tokens >= 1024
    assert estimate.schema_tool_tokens > 0
    assert estimate.completion_tokens == 128
    assert estimate.total_tokens == (estimate.text_input_tokens + estimate.image_input_tokens
                                     + estimate.schema_tool_tokens + 128)
    assert estimate.context_capacity == 4096


def test_configured_tokenizer_and_multimodal_processor_are_used_when_available():
    from base64 import b64encode
    from io import BytesIO
    image_buffer = BytesIO()
    Image.new("RGB", (4, 4), "black").save(image_buffer, format="PNG")
    image_url = "data:image/png;base64," + b64encode(image_buffer.getvalue()).decode()

    class Processor:
        image_processor = SimpleNamespace(merge_size=2)
        def __call__(self, *, images, return_tensors):
            assert return_tensors == "pt"
            return {"image_grid_thw": SimpleNamespace(tolist=lambda: [[1, 8, 8]])}

    manager = ContextManager(model="processor-model", context_capacity=2048,
        tokenizer=lambda text: 7, image_processor=Processor())
    estimate = manager.estimate({"messages": [{"role": "user", "content": [
        {"type": "text", "text": "anything"},
        {"type": "image_url", "image_url": {"url": image_url}}]}], "max_tokens": 16})
    assert estimate.image_input_tokens == 16
    assert estimate.text_input_tokens >= 7


def test_capacity_uses_smallest_configured_limit_and_fallback_is_explicit():
    assert ContextManager(model="m", context_capacity=8192,
                          backend_capacity=4096, provider_capacity=6144).capacity == 4096
    fallback = ContextManager(model="m")
    assert fallback.capacity == 8192
    assert fallback.capacity_source == "fallback"


def test_provider_validation_status_is_not_misclassified_as_context_overflow():
    from agents.context_management import normalize_provider_overflow
    assert not normalize_provider_overflow("response schema is invalid", status_code=422)
    assert normalize_provider_overflow("prompt exceeds context length", status_code=422)


def test_compaction_is_deterministic_and_preserves_current_objective_guidance_and_mechanics():
    entries = [
        ContextEntry("text", "user", text="old observation", field="step"),
        ContextEntry("image", "user", image_path="old.png", field="screen"),
        ContextEntry("text", "user", text="same fact", field="recent_execution_effect"),
        ContextEntry("text", "user", text="same fact", field="recent_execution_effect"),
        ContextEntry("text", "user", text="Collect keys", field="current_objective"),
        ContextEntry("text", "assistant", text="Move to the open door", field="actionable_guidance"),
        ContextEntry("text", "assistant", text="Blue doors need a key", field="learned_mechanics"),
        ContextEntry("text", "user", text="Player is left of the exit", field="visual_entity_context"),
        ContextEntry("image", "user", image_path="current.png", field="current_screenshot"),
        ContextEntry("text", "user", text="Learned fact: doors need keys", field="game_knowledge"),
        ContextEntry("text", "user", text="Use the arrow keys", field="public_game_instructions"),
        ContextEntry("text", "user", text="ArrowRight moved toward the exit", field="recent_actions"),
    ]
    manager = ContextManager(model="m", context_capacity=1024)
    first = manager.compact_context_entries(entries, stage=1)
    assert first == manager.compact_context_entries(entries, stage=1)
    assert sum(e.field == "recent_execution_effect" for e in first) == 1
    compacted = manager.compact_context_entries(first, stage=4)
    fields = {e.field for e in compacted}
    assert {"current_objective", "actionable_guidance", "learned_mechanics",
            "visual_entity_context", "current_screenshot", "game_knowledge",
            "public_game_instructions", "recent_actions"} <= fields
    assert all(e.field != "screen" for e in compacted)


def test_oversized_essential_entry_raises_dedicated_overflow():
    manager = ContextManager(model="m", context_capacity=32)
    payload = {"messages": [{"role": "system", "content": "x" * 1000}], "max_tokens": 16}
    try:
        manager.validate(payload)
    except ContextOverflowError as exc:
        assert exc.estimate.context_capacity == 32
        assert not exc.recoverable
    else:
        raise AssertionError("oversized essential request was accepted")


def _profile(max_tokens=16):
    return replace(load_model("qwen3.5-0.8b-tactical"), max_tokens=max_tokens)


def _client(tmp_path: Path, backend):
    image_path = tmp_path / "screen.png"
    Image.new("RGB", (8, 8), "black").save(image_path)
    return CUAClient(CUAClientConfig(profile=_profile(),
        action_contract=ActionContract(max_actions=1)), backend), image_path


def test_provider_overflow_compacts_and_retries_once_within_original_request(tmp_path):
    class Backend:
        def __init__(self):
            self.calls = []

        def run(self, profile, observation, prompt, entries, contract):
            self.calls.append((profile, list(entries)))
            if len(self.calls) == 1:
                estimate = ContextManager(model=profile.model, context_capacity=8192).estimate(
                    {"messages": [{"role": "user", "content": "too large"}], "max_tokens": 16})
                raise ContextOverflowError("provider prompt is too long", estimate,
                                           provider_reported=True)
            return ModelTurn(actions=[{"action": "wait"}],
                request={"_gca_context": {"context_capacity": 8192}},
                response={"choices": [{"message": {"content": "wait"}}]})

    backend = Backend()
    client, screen = _client(tmp_path, backend)
    entries = [ContextEntry("text", "user", text=f"old {i}", field="note")
               for i in range(6)] + [
        ContextEntry("text", "user", text="Reach exit", field="current_objective")]
    actions = client.get_actions(screen, entries)
    assert actions == [{"action": "wait"}]
    assert len(backend.calls) == 2
    assert len(backend.calls[1][1]) < len(entries)
    assert any(item.field == "current_objective" for item in backend.calls[1][1])
    assert client.pop_logged_interaction()["request_attempts"][0]["provider_reported"] is True


def test_persistent_provider_overflow_fails_after_one_recovery(tmp_path):
    class Backend:
        def __init__(self):
            self.calls = 0

        def run(self, profile, observation, prompt, entries, contract):
            self.calls += 1
            estimate = ContextManager(model=profile.model, context_capacity=8192).estimate(
                {"messages": [{"role": "user", "content": "x"}], "max_tokens": 16})
            raise ContextOverflowError("context window exceeded", estimate,
                                       provider_reported=True)

    backend = Backend()
    client, screen = _client(tmp_path, backend)
    with pytest.raises(ModelRequestError, match="context window exceeded"):
        client.get_actions(screen, [ContextEntry("text", "user", text="history", field="note")])
    assert backend.calls == 2


def test_truncated_response_retries_once_with_larger_completion_reservation(tmp_path):
    class Backend:
        def __init__(self):
            self.max_tokens = []

        def run(self, profile, observation, prompt, entries, contract):
            self.max_tokens.append(profile.max_tokens)
            if len(self.max_tokens) == 1:
                return ModelTurn(error="truncated", finish_reason="length",
                    request={"_gca_context": {"context_capacity": 8192}},
                    response={"choices": [{"finish_reason": "length", "message": {"content": "{"}}]})
            return ModelTurn(actions=[{"action": "wait"}],
                request={"_gca_context": {"context_capacity": 8192}},
                response={"choices": [{"message": {"content": "wait"}}]})

    backend = Backend()
    client, screen = _client(tmp_path, backend)
    assert client.get_actions(screen) == [{"action": "wait"}]
    assert backend.max_tokens[1] > backend.max_tokens[0]


def test_deadline_expiry_after_overflow_does_not_start_another_provider_call(tmp_path):
    import time

    class Backend:
        def __init__(self):
            self.calls = 0
        def run(self, profile, observation, prompt, entries, contract):
            self.calls += 1
            estimate = ContextManager(model=profile.model, context_capacity=8192).estimate(
                {"messages": [{"role": "user", "content": "x"}], "max_tokens": 16})
            time.sleep(.02)
            raise ContextOverflowError("context_length exceeded", estimate,
                                       provider_reported=True)

    backend = Backend()
    client, screen = _client(tmp_path, backend)
    with pytest.raises(TimeoutError):
        client.get_actions(screen, deadline_monotonic_s=time.monotonic() + .01)
    assert backend.calls == 1

