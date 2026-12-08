from __future__ import annotations

from agents.context_management import ContextManager, ContextOverflowError
from agents.types import ContextEntry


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


def test_capacity_uses_smallest_configured_limit_and_fallback_is_explicit():
    assert ContextManager(model="m", context_capacity=8192,
                          backend_capacity=4096, provider_capacity=6144).capacity == 4096
    fallback = ContextManager(model="m")
    assert fallback.capacity == 8192
    assert fallback.capacity_source == "fallback"


def test_compaction_is_deterministic_and_preserves_current_objective_guidance_and_mechanics():
    entries = [
        ContextEntry("text", "user", text="old observation", field="step"),
        ContextEntry("image", "user", image_path="old.png", field="screen"),
        ContextEntry("text", "user", text="same fact", field="recent_execution_effect"),
        ContextEntry("text", "user", text="same fact", field="recent_execution_effect"),
        ContextEntry("text", "user", text="Collect keys", field="current_objective"),
        ContextEntry("text", "assistant", text="Move to the open door", field="actionable_guidance"),
        ContextEntry("text", "assistant", text="Blue doors need a key", field="learned_mechanics"),
    ]
    manager = ContextManager(model="m", context_capacity=1024)
    first = manager.compact_context_entries(entries, stage=1)
    assert first == manager.compact_context_entries(entries, stage=1)
    assert sum(e.field == "recent_execution_effect" for e in first) == 1
    compacted = manager.compact_context_entries(first, stage=4)
    fields = {e.field for e in compacted}
    assert {"current_objective", "actionable_guidance", "learned_mechanics"} <= fields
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

