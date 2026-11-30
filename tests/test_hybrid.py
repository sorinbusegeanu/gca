from __future__ import annotations

import asyncio
import json
import time
from pathlib import Path
from types import SimpleNamespace
from tempfile import TemporaryDirectory

from PIL import Image

from catalog.models import load_model
from agents.codecs import chat_tool_arguments, parse_qwen_action
from agents.backends import HttpChatBackend
from agents.types import ContextEntry, Observation
from harnesses.actions import ActionContract, ActionPlan
from harnesses.base import Decision, HarnessContext, HarnessObservation
from harnesses.cpu import AdaptiveExplorer
from harnesses.hybrid import (HybridHarness, parse_guidance,
                              parse_macro_first_response, parse_strategic_response)
from harnesses.macros import compile_action_program
from harnesses.runtime import StrategicGuidance, StrategicProposal, StrategicRequest
from gca.gga import load_practice_games
from gca.gga_benchmark import _game_context


def test_guidance_parser_normalizes_model_output_and_rejects_bad_fields() -> None:
    guidance = parse_guidance("GUIDANCE_JSON:" + json.dumps({
        "scene_interpretation": "player near exit",
        "immediate_objective": "reach the exit",
        "discovered_mechanics": ["jump"],
        "preferred_actions": ["3:ArrowRight:set_keys"],
        "ineffective_actions": [],
        "recommended_trial_duration_s": 0.4,
        "rationale": "right moves toward the visible exit",
    }))
    assert guidance.immediate_objective == "reach the exit"
    assert guidance.preferred_actions == ("3:ArrowRight:set_keys",)
    assert guidance.recommended_trial_duration_s == 0.4

    try:
        parse_guidance('{"preferred_actions":"not-a-list"}')
    except ValueError as exc:
        assert "list of strings" in str(exc)
    else:
        raise AssertionError("malformed guidance was accepted")


def test_model_independent_response_parses_optional_macro_program() -> None:
    guidance, source, dependent = parse_strategic_response(json.dumps({
        "guidance": {"scene_interpretation": "menu", "immediate_objective": "start"},
        "action_program": {"source": "click 50 80", "scene_dependent": True},
    }))
    compiled = compile_action_program(source or "", width=100, height=100,
                                      scene_dependent=dependent)
    assert guidance.immediate_objective == "start"
    assert compiled.actions[0]["action"] == "click"
    assert compiled.scene_dependent


def test_macro_first_contract_requires_explicit_macro_or_cpu_mode() -> None:
    guidance = {"scene_interpretation": "menu", "immediate_objective": "start"}
    mode, parsed, source, dependent, reason = parse_macro_first_response(json.dumps({
        "mode": "macro", "action_program": {"source": "tap Space", "scene_dependent": True},
        "reason": "start the game", "guidance": guidance,
    }))
    assert (mode, source, dependent, reason) == ("macro", "tap Space", True, "start the game")
    assert parsed.immediate_objective == "start"
    mode, _, source, _, reason = parse_macro_first_response(json.dumps({
        "mode": "cpu", "action_program": None, "reason": "screen is ambiguous",
        "guidance": guidance,
    }))
    assert mode == "cpu" and source is None and reason == "screen is ambiguous"
    for invalid in (
        {"mode": "macro", "action_program": None, "reason": "x", "guidance": guidance},
        {"mode": "cpu", "action_program": {"source": "tap Space"}, "reason": "x", "guidance": guidance},
    ):
        try:
            parse_macro_first_response(json.dumps(invalid))
        except ValueError:
            pass
        else:
            raise AssertionError("incomplete macro-first response was accepted")


def test_qwen_tool_call_decodes_shared_guidance_note() -> None:
    note = json.dumps({"scene_interpretation": "arena", "immediate_objective": "survive"})
    content = "<tool_call>" + json.dumps({
        "name": "computer_use", "arguments": {"action": "wait", "note": note},
    }) + "</tool_call>"
    actions, _ = parse_qwen_action(content, 320, 240)
    arguments = chat_tool_arguments({"choices": [{"message": {"content": content}}]})
    assert actions == [{"action": "wait"}]
    assert arguments is not None
    assert parse_guidance(arguments["note"]).immediate_objective == "survive"


def test_qwen_backend_prompt_includes_current_hybrid_context(monkeypatch) -> None:
    profile = load_model("game2player-4b")
    from dataclasses import replace
    profile = replace(profile, base_url="http://127.0.0.1:30000/v1")
    note = json.dumps({"scene_interpretation": "arena", "immediate_objective": "survive"})
    response_text = "<tool_call>" + json.dumps({
        "name": "computer_use", "arguments": {"action": "wait", "note": note},
    }) + "</tool_call>"
    sent = {}

    def fake_post(_url, payload, **_kwargs):
        sent.update(payload)
        return {"choices": [{"message": {"content": response_text}}]}

    import agents.backends as backend_module
    monkeypatch.setattr(backend_module, "_post_json", fake_post)
    turn = HttpChatBackend().run(
        profile,
        Observation(Path("unused.png"), 320, 240, "data:image/png;base64,AA==", "AA=="),
        "hybrid instructions",
        [
            ContextEntry("text", "user", text='{"cpu_action_candidates":["2:ArrowRight:set_keys"]}', field="game_knowledge"),
            ContextEntry("text", "user", text="Game time remaining: 20 seconds.", field="timing"),
        ],
        ActionContract(),
    )
    user_content = sent["messages"][-1]["content"]
    assert any("cpu_action_candidates" in part.get("text", "") for part in user_content)
    assert any("Game time remaining" in part.get("text", "") for part in user_content)
    assert turn.actions == [{"action": "wait"}]


def test_qwen_backend_sends_sglang_json_schema_mode_for_structured_responses(monkeypatch) -> None:
    from dataclasses import replace
    from agents.codecs import structured_response_arguments

    profile = load_model("game2player-4b")
    profile = replace(profile, base_url="http://127.0.0.1:30000/v1")
    expected = {"objective": "move", "controller": {"source": "class Controller: ..."}}
    content = json.dumps(expected)
    sent = {}
    def fake_post(_url, payload, **_kwargs):
        sent.update(payload)
        return {"choices": [{"message": {"content": content}}]}

    import agents.backends as backend_module
    monkeypatch.setattr(backend_module, "_post_json", fake_post)
    contract = ActionContract(
        structured_schema={"type": "object", "properties": {
            "objective": {"type": "string"}, "controller": {"type": "object"}},
            "required": ["objective", "controller"]},
        structured_name="gameplay_response")
    turn = HttpChatBackend().run(
        profile,
        Observation(Path("unused.png"), 320, 240, "data:image/png;base64,AA==", "AA=="),
        "structured prompt", [], contract)
    assert sent["response_format"]["type"] == "json_schema"
    assert sent["response_format"]["json_schema"]["name"] == "gameplay_response"
    assert sent["response_format"]["json_schema"]["schema"] == contract.structured_schema
    assert "tools" not in sent
    assert turn.actions == []
    assert structured_response_arguments(turn.response, "gameplay_response") == expected


def test_game2player_profiles_are_configured_for_sglang() -> None:
    for model_id in ("game2player-4b", "game2player-9b"):
        profile = load_model(model_id)
        assert profile.backend == "http_chat"
        assert profile.codec == "qwen"
        assert profile.serve is not None
        assert profile.serve.engine == "sglang"


def test_official_games_receive_documented_input_semantics_and_lifecycle_keys() -> None:
    games = load_practice_games()
    blarg = _game_context(games["blarglike"], 67, ActionContract())
    blarg_controls = blarg.game.player.controls
    assert all(blarg_controls.input_semantics[key] == "discrete" for key in
               ("ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"))
    assert blarg_controls.lifecycle_keys == {"r"}
    assert not blarg_controls.allow_clicks
    offline = _game_context(games["off_line"], 67, ActionContract()).game.player.controls
    assert offline.lifecycle_keys == {"Space"}
    cavebots = _game_context(games["cavebots"], 67, ActionContract()).game.player.controls
    assert cavebots.input_semantics["ArrowLeft"] == "continuous"
    assert cavebots.input_semantics["q"] == "discrete"
    assert cavebots.allow_clicks


def test_strategic_guidance_has_longer_age_than_immediate_actions() -> None:
    request = StrategicRequest("r", "ep", "ep:0", 10.0, 100.0, "survive")
    guidance = StrategicGuidance("arena", "survive")
    proposal = StrategicProposal(
        request, ActionPlan.empty(),
        created_at_monotonic_s=11.0, guidance=guidance, guidance_max_age_s=30.0,
        max_observation_age_s=1.0,
    )
    observation = HarnessObservation(
        1, 2.0, episode_id="ep", captured_at_monotonic_s=20.0,
    )
    assert proposal.is_guidance_valid_for(observation, 20.0)
    assert not proposal.is_valid_for(observation, 20.0)
    other = HarnessObservation(1, 2.0, episode_id="other", captured_at_monotonic_s=20.0)
    assert not proposal.is_guidance_valid_for(other, 20.0)


def test_cpu_explorer_selection_responds_to_guidance() -> None:
    explorer = AdaptiveExplorer()
    explorer.candidates = [
        {"action": "set_keys", "keys": ["a"]},
        {"action": "set_keys", "keys": ["d"]},
    ]
    for index, candidate in enumerate(explorer.candidates):
        action_id = explorer._action_id(index, candidate)
        explorer.stats[("ctx", action_id)] = [0.0, 1.0]
    recommended = explorer._action_id(1, explorer.candidates[1])
    explorer.set_guidance(StrategicGuidance("screen", "move right", preferred_actions=(recommended,)))
    chosen, rationale = explorer._select("ctx", force_explore=False)
    assert chosen == 1
    assert "VLM-preferred" in rationale


class _WaitingVLM:
    def __init__(self):
        self.gate = asyncio.Event()

    async def reset(self, _context):
        return None

    async def step(self, _observation):
        await self.gate.wait()

    async def close(self):
        self.gate.set()


class _GuidingVLM:
    async def reset(self, _context):
        return None

    async def step(self, observation):
        facts = observation.game_knowledge.facts
        candidates = next(json.loads(item.value) for item in facts if item.key == "cpu_action_candidates")
        return Decision(
            plan=ActionPlan([{"action": "wait"}]),
            note=json.dumps({
                "scene_interpretation": "play screen",
                "immediate_objective": "keep moving",
                "preferred_actions": [candidates[-1]["id"]],
                "ineffective_actions": [],
                "recommended_trial_duration_s": 0.4,
                "rationale": "try the last available candidate",
            }),
        )

    async def close(self):
        return None


class _MacroVLM:
    def __init__(self, source: str = "tap Space 2", scene_dependent: bool = False):
        self.source = source
        self.scene_dependent = scene_dependent

    async def reset(self, _context):
        return None

    async def step(self, _observation):
        return Decision(
            plan=ActionPlan([{"action": "wait"}]),
            note=json.dumps({
                "guidance": {"scene_interpretation": "active game",
                             "immediate_objective": "move forward"},
                "action_program": {"source": self.source,
                                   "scene_dependent": self.scene_dependent},
            }),
        )

    async def close(self):
        return None


def test_cpu_decision_does_not_wait_for_background_inference() -> None:
    async def run() -> None:
        game = SimpleNamespace(
            game_rules="Survive and press Space to fire.", width=320, height=240,
            player=SimpleNamespace(
                controls=SimpleNamespace(allowed_keys={"Space"}, allow_clicks=False),
                context=SimpleNamespace(control_notes="Press Space to fire."),
            ),
        )
        controller = HybridHarness(model_id=str(Path("catalog/models/codex-player.yaml")))
        waiting = _WaitingVLM()
        controller.vlm = waiting
        context = HarnessContext("game", game, None, ActionContract(), seed=67)
        await controller.activate(context)
        with TemporaryDirectory() as temporary:
            frame = Path(temporary) / "frame.png"
            Image.new("RGB", (64, 64), "black").save(frame)
            observation = HarnessObservation(
                0, 0.0, screenshot_path=frame, remaining_s=100.0,
                episode_id="episode", observation_id="episode:0",
                captured_at_monotonic_s=time.monotonic(),
            )
            started = time.monotonic()
            proposal = await controller.decide(observation)
            elapsed = time.monotonic() - started
            assert elapsed < 0.5
            assert proposal.decision.plan.actions
            assert controller._task is not None and not controller._task.done()
            await controller.close()

    asyncio.run(run())


def test_structured_guidance_is_applied_on_shared_cpu_path() -> None:
    async def run() -> None:
        game = SimpleNamespace(
            game_rules="Survive and press Space to fire.", width=320, height=240,
            player=SimpleNamespace(
                controls=SimpleNamespace(allowed_keys={"Space"}, allow_clicks=False),
                context=SimpleNamespace(control_notes="Press Space to fire."),
            ),
        )
        controller = HybridHarness(model_id=str(Path("catalog/models/codex-player.yaml")))
        controller.vlm = _GuidingVLM()
        await controller.activate(HarnessContext("game", game, None, ActionContract(), seed=5))
        with TemporaryDirectory() as temporary:
            frame = Path(temporary) / "frame.png"
            Image.new("RGB", (64, 64), "black").save(frame)
            first = HarnessObservation(0, 0.0, screenshot_path=frame, remaining_s=100,
                                      episode_id="ep", observation_id="ep:0",
                                      captured_at_monotonic_s=time.monotonic())
            await controller.decide(first)
            await asyncio.sleep(0)
            second = HarnessObservation(1, 0.2, screenshot_path=frame, remaining_s=99.8,
                                        episode_id="ep", observation_id="ep:1",
                                        captured_at_monotonic_s=time.monotonic())
            proposal = await controller.decide(second)
            assert controller.last_trace["guidance_valid"]
            assert "VLM-preferred" in (proposal.decision.thinking or "")
            assert controller.metrics["guidance_influence_proposals"] == 1
            assert controller.last_trace["selected_action"] == proposal.decision.plan.actions[0]
            await controller.close()

    asyncio.run(run())


def test_fresh_macro_proposal_appears_on_the_controller_contract() -> None:
    async def run() -> None:
        game = SimpleNamespace(
            game_rules="Use Space to jump.", width=320, height=240,
            player=SimpleNamespace(
                controls=SimpleNamespace(allowed_keys={"Space"}, allow_clicks=False),
                context=SimpleNamespace(control_notes="Press Space to jump."),
            ),
        )
        controller = HybridHarness(model_id=str(Path("catalog/models/codex-player.yaml")))
        controller.vlm = _MacroVLM()
        await controller.activate(HarnessContext("game", game, None, ActionContract(), seed=67))
        with TemporaryDirectory() as temporary:
            frame = Path(temporary) / "frame.png"
            Image.new("RGB", (64, 64), "black").save(frame)
            first = HarnessObservation(0, 0.0, screenshot_path=frame, remaining_s=100,
                                      episode_id="ep", observation_id="ep:0",
                                      captured_at_monotonic_s=time.monotonic())
            await controller.decide(first)
            assert controller._task is not None
            await controller._task
            second = HarnessObservation(1, 0.2, screenshot_path=frame, remaining_s=99.8,
                                        episode_id="ep", observation_id="ep:1",
                                        captured_at_monotonic_s=time.monotonic())
            proposal = await controller.decide(second)
            assert proposal.macro_proposal is not None
            assert proposal.macro_proposal.action_program is not None
            assert proposal.macro_proposal.action_program.source == "tap Space 2"
            assert proposal.macro_proposal.request.source_scene_id == controller.scene_id
            await controller.close()

    asyncio.run(run())


def test_scene_change_during_inference_rejects_coordinate_macro() -> None:
    async def run() -> None:
        game = SimpleNamespace(
            game_rules="Click the visible target.", width=320, height=240,
            player=SimpleNamespace(
                controls=SimpleNamespace(allowed_keys=set(), allow_clicks=True),
                context=SimpleNamespace(control_notes="Click target."),
            ),
        )
        controller = HybridHarness(model_id=str(Path("catalog/models/codex-player.yaml")))
        controller.vlm = _MacroVLM("click 50 50", True)
        await controller.activate(HarnessContext("game", game, None, ActionContract(), seed=67))
        with TemporaryDirectory() as temporary:
            dark = Path(temporary) / "dark.png"
            bright = Path(temporary) / "bright.png"
            Image.new("RGB", (64, 64), "black").save(dark)
            Image.new("RGB", (64, 64), "white").save(bright)
            first = HarnessObservation(0, 0.0, screenshot_path=dark, remaining_s=100,
                                      episode_id="ep", observation_id="ep:0",
                                      captured_at_monotonic_s=time.monotonic())
            await controller.decide(first)
            assert controller._task is not None
            await controller._task
            changed = HarnessObservation(1, 0.2, screenshot_path=bright, remaining_s=99.8,
                                         episode_id="ep", observation_id="ep:1",
                                         captured_at_monotonic_s=time.monotonic())
            proposal = await controller.decide(changed)
            assert controller.last_trace["scene_changed"]
            assert proposal.macro_proposal is None
            assert controller.metrics["proposal_scene_invalidations"] == 1
            assert controller.metrics["macro_scene_invalidations"] == 1
            await controller.close()

    asyncio.run(run())
