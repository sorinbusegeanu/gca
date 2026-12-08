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


def test_noninteractive_player_codex_exec_disables_approval_prompts() -> None:
    from agents.codex_cli import PLAYER_CONTEXT_SETTINGS

    assert PLAYER_CONTEXT_SETTINGS["approval_policy"] == "never"


def test_codex_schema_omits_max_properties_recursively_but_keeps_runtime_limit():
    from agents.codex_cli import strict_schema
    from harnesses.cpu.behaviors import validate_reusable_behavior
    from harnesses.cpu.programs import validate_program_definition
    from harnesses.hybrid import V81B_RESPONSE_SCHEMA_VERSION, structured_response_schema

    schema = structured_response_schema(V81B_RESPONSE_SCHEMA_VERSION, {"move"})
    parameters_schema = schema["properties"]["reusable_behavior"]["properties"]["parameters"]
    assert parameters_schema["additionalProperties"] is False
    assert "duration_s" in parameters_schema["properties"]
    codex_schema = strict_schema(schema)

    def visit(value):
        if isinstance(value, dict):
            assert "maxProperties" not in value
            for child in value.values():
                visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)

    visit(codex_schema)
    behavior = {"behavior_type": "maintain_position", "objective": "hold position",
        "target_entity_type": None, "target_region": [0.2, 0.2, 0.2, 0.2], "controls": {},
        "parameters": {f"p{i}": i for i in range(9)},
        "completion_condition": {}, "failure_condition": {}}
    try:
        validate_reusable_behavior(behavior)
    except ValueError as exc:
        assert "bounded object" in str(exc)
    else:
        raise AssertionError("runtime must continue enforcing the eight-parameter limit")

    # Codex strict mode includes nullable placeholders for each optional field.
    strict_behavior = {"behavior_type": "maintain_position", "objective": "hold position",
        "target_entity_type": None, "target_region": [0.2, 0.2, 0.2, 0.2],
        "controls": {direction: None for direction in ("up", "down", "left", "right")},
        "parameters": {name: None for name in parameters_schema["properties"]},
        "completion_condition": {"kind": "lifecycle", "indicator_id": None,
            "operator": None, "value": None, "state": "active", "entity_type": None},
        "failure_condition": {"kind": None, "indicator_id": None, "operator": None,
            "value": None, "state": None, "entity_type": None}}
    validated = validate_reusable_behavior(strict_behavior)
    assert validated["controls"] == {}
    assert validated["parameters"] == {}
    assert validated["completion_condition"] == {"kind": "lifecycle", "state": "active"}

    strict_program = {"objective": "reach the exit", "expected_progress": [],
        "applicability": {"scene_ids": None, "lifecycle_states": ["active"],
            "entity_type": None, "objective_id": None},
        "completion_condition": {"kind": "lifecycle", "indicator_id": None,
            "operator": None, "value": None, "state": "success", "entity_type": None},
        "failure_condition": {"kind": None, "indicator_id": None,
            "operator": None, "value": None, "state": None, "entity_type": None}}
    normalized = validate_program_definition(strict_program)
    assert normalized["applicability"] == {"lifecycle_states": ["active"]}
    assert normalized["completion_condition"] == {"kind": "lifecycle", "state": "success"}
