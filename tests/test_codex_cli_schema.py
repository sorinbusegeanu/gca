from __future__ import annotations

from agents.codex_cli import strict_schema
from harnesses.macros import MacroRuntimeConstraints, macro_command_schema


def test_codex_schema_omits_unique_items_recursively() -> None:
    macro_schema = macro_command_schema(MacroRuntimeConstraints(
        allowed_keys=frozenset({"Space", "ArrowRight"})))
    assert any("uniqueItems" in branch["properties"].get("keys", {})
               for branch in macro_schema["anyOf"])

    codex_schema = strict_schema({
        "type": "object",
        "properties": {"macro": {"type": "array", "items": macro_schema}},
        "required": ["macro"],
    })

    def visit(value):
        if isinstance(value, dict):
            assert "uniqueItems" not in value
            for child in value.values():
                visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)

    visit(codex_schema)
