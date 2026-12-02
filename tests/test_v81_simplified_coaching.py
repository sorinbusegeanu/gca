from __future__ import annotations

from types import SimpleNamespace

import pytest

from harnesses.hybrid import (
    HybridHarness,
    V81B_RESPONSE_SCHEMA_VERSION,
    V81C_RESPONSE_SCHEMA_VERSION,
    adapt_v81_minimal_response,
    structured_response_schema,
)
from harnesses.macros import MacroRuntimeConstraints
from tests.test_generated_controller import _context


def test_v81b_and_v81c_minimal_prompts_and_schemas_are_identical():
    b = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching")
    c = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching")
    assert b.vlm.config.system_prompt_override == c.vlm.config.system_prompt_override
    prompt = b.vlm.config.system_prompt_override
    assert "You are playing a game." in prompt
    assert "typed macro command" in prompt.lower()
    assert "Derive objective_model" not in prompt
    assert "visual_findings" not in prompt
    assert "strategy_reflection" not in prompt
    assert b.vlm.config.prompt_suffix == c.vlm.config.prompt_suffix == ""
    b_schema = structured_response_schema(V81B_RESPONSE_SCHEMA_VERSION, {"move"})
    c_schema = structured_response_schema(V81B_RESPONSE_SCHEMA_VERSION, {"move"})
    assert b_schema == c_schema
    assert b_schema["required"] == [
        "situation", "goal", "preferred_actions", "ineffective_actions", "macro"]


def test_minimal_context_contains_only_allowed_gameplay_categories(tmp_path):
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching")
    context = _context()
    harness._game = context.game
    harness.explorer.public_brief = "Move to the exit. Controls: arrows."
    current = tmp_path / "current.png"
    current.write_bytes(b"fixture")
    from harnesses.base import HarnessObservation
    observation = HarnessObservation(1, 0.2, screenshot_path=current,
        episode_id="episode", observation_id="obs:1")
    entries = harness._minimal_context(observation, "minimal_coaching",
        ({"id": "move", "action": {"action": "press_key", "key": "ArrowRight"}},))
    fields = [entry.field for entry in entries]
    assert "public_game_instructions" in fields
    assert "allowed_controls" in fields
    assert "recent_actions" in fields
    assert "cpu_candidates" in fields
    assert not {"timing", "runtime_constraints", "held_state", "persistent_strategic_state",
                "visual_knowledge", "strategy_reflection"} & set(fields)


def test_v81c_routes_requests_in_declared_priority_order():
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
                            lifecycle_enabled=True)
    harness.lifecycle_manager.state = "title"
    assert harness._select_v81c_request_type(None) == "lifecycle_recovery"
    harness.lifecycle_manager.state = "active"
    assert harness._select_v81c_request_type(None) == "objective_understanding"
    harness.strategic_state["objective_model"] = {"primary": {"text": "score"}}
    harness._strategy_last_outcome = "failed"
    harness._strategy_version = 1
    assert harness._select_v81c_request_type(None) == "strategy_reassessment"
    harness._strategy_last_outcome = "inconclusive"
    harness._v7_trigger_events = ({"kind": "action_loop"},)
    assert harness._select_v81c_request_type(None) == "mechanics_discovery"
    harness._v7_trigger_events = ()
    assert harness._select_v81c_request_type(None) == "minimal_coaching"


def test_v81c_schemas_are_request_specific_and_use_existing_contracts():
    constraints = MacroRuntimeConstraints(allowed_keys=frozenset({"ArrowRight"}))
    objective = structured_response_schema(V81C_RESPONSE_SCHEMA_VERSION + ":objective_understanding",
                                          set(), constraints)
    lifecycle = structured_response_schema(V81C_RESPONSE_SCHEMA_VERSION + ":lifecycle_recovery",
                                           set(), constraints)
    controller = structured_response_schema(V81C_RESPONSE_SCHEMA_VERSION + ":controller_development",
                                            set(), constraints)
    assert objective["required"] == ["objective_model"]
    assert lifecycle["required"] == ["state", "evidence", "visual_findings", "macro"]
    assert controller["properties"]["controller"] == structured_response_schema(
        "gca-v6", set(), constraints)["properties"]["controller"]
    assert lifecycle["properties"]["macro"]["items"]["anyOf"]


def test_minimal_response_candidate_deduplication_and_macro_translation():
    raw = {"situation": "The player is near the exit.", "goal": "Move into the exit.",
        "preferred_actions": ["right", "right"],
        "ineffective_actions": ["right", "jump"], "macro": []}
    normalized = adapt_v81_minimal_response(raw, "minimal_coaching", {"right", "jump"})
    assert normalized["execution_mode"] == "cpu"
    assert normalized["preferred_actions"] == ["right"]
    assert normalized["ineffective_actions"] == ["jump"]
    assert normalized["trial_duration_s"] is None
    with pytest.raises(ValueError, match="candidate IDs"):
        adapt_v81_minimal_response(raw | {"preferred_actions": ["missing"]},
                                   "minimal_coaching", {"right"})
    with pytest.raises(ValueError, match="25 words"):
        adapt_v81_minimal_response(raw | {"goal": "word " * 26},
                                   "minimal_coaching", {"right"})


def test_v81c_specialized_adapters_preserve_only_supplied_updates():
    lifecycle = adapt_v81_minimal_response({"state": "title", "evidence": "Start prompt visible",
        "visual_findings": [], "macro": []}, "lifecycle_recovery", set())
    assert lifecycle["execution_mode"] == "cpu"
    assert lifecycle["visual_findings"] == []
    reassessment = adapt_v81_minimal_response({"decision": "adjust", "goal": "Try jumping",
        "preferred_actions": ["jump"], "ineffective_actions": [], "macro": []},
        "strategy_reassessment", {"jump"})
    assert reassessment["decision"] == "adjust"
    assert reassessment["objective"] == "Try jumping"


def test_v81_profiles_resolve_to_shared_runtime_without_changing_v81():
    from gca.benchmark import parser
    from gca.gga import OFFICIAL_GAME_ORDER
    from gca.gga_benchmark import _resolve_version_execution_profile
    for version, response_mode in (("V8.1b", "v8.1b-coaching"),
                                   ("V8.1c", "v8.1c-coaching"),
                                   ("V8.1", "v8.1-coaching")):
        args = parser().parse_args(["--suite", "gga-practice", "--agent", "hybrid",
            "--benchmark-version", version, "--model", "gpt-6-luna", "--reasoning-effort", "medium"])
        assert _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
            duration_s=300, run_count=1, base_seed=67) == "V8.1"
        assert args.hybrid_response_mode == response_mode
