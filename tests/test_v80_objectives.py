from __future__ import annotations

import asyncio
import copy
import time
from pathlib import Path

import pytest
from PIL import Image

from harnesses.actions import ActionContract
from harnesses.base import Decision, HarnessObservation
from harnesses.hybrid import HybridHarness, V80_RESPONSE_SCHEMA_VERSION, structured_response_schema
from harnesses.objectives import merge_objectives, validate_objective_model
from harnesses.runtime import StrategicProposal, StrategicRequest
from tests.test_v7_strategy import _response
from tests.test_generated_controller import _context


def test_v80_profile_resolves_and_rejects_mismatched_model():
    from gca.benchmark import parser
    from gca.gga import OFFICIAL_GAME_ORDER
    from gca.gga_benchmark import _resolve_version_execution_profile
    args = parser().parse_args(["--suite", "gga-practice", "--agent", "hybrid",
        "--benchmark-version", "V8.0", "--model", "gpt-6-luna", "--reasoning-effort", "medium"])
    assert _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
        duration_s=300, run_count=1, base_seed=67) == "V8.0"
    assert args.hybrid_response_mode == "v8.0-coaching"
    args.model = "game2player-4b"
    with pytest.raises(SystemExit, match="model=gpt-6-luna"):
        _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
            duration_s=300, run_count=1, base_seed=67)


def claim(text="reach exit", source="documented", evidence="public rules", confidence=0.8):
    return {"text": text, "source": source, "evidence": evidence, "confidence": confidence}


def model():
    return {"primary": claim(), "success_conditions": [claim("exit reached")],
        "failure_conditions": [], "resources": [], "constraints": [],
        "progress_indicators": [claim("exit visible", "visual", "screenshot")], "unknowns": [],
        "intermediate": [{"id": "move", "priority": 2, "claim": claim("move right")},
                         {"id": "start", "priority": 1, "claim": claim("begin play")}],
        "current_id": "move", "refinement_reason": "initial instructions"}


def test_objective_validation_priorities_and_schema():
    result = validate_objective_model(model())
    assert [x["id"] for x in result["intermediate"]] == ["start", "move"]
    schema = structured_response_schema(V80_RESPONSE_SCHEMA_VERSION, {"right"})
    assert "objective_model" in schema["required"]
    assert schema["properties"]["macro"]["items"]["anyOf"]
    for mutate in (lambda x: x.update(current_id="missing"),
                   lambda x: x["primary"].update(confidence=True),
                   lambda x: x["primary"].update(evidence=""),
                   lambda x: x["intermediate"].append(copy.deepcopy(x["intermediate"][0]))):
        bad = model(); mutate(bad)
        with pytest.raises(ValueError): validate_objective_model(bad)
    empty = model(); empty["primary"] = claim("", "hypothesis", "", 0.0)
    empty["current_id"] = ""; empty["intermediate"] = []
    assert not validate_objective_model(empty)["primary"]["text"]


def test_primary_persistence_and_evidence_based_refinement():
    old = validate_objective_model(model())
    new = model(); new["primary"] = claim("survive", "visual", "visible goal", .9)
    new["refinement_reason"] = ""
    assert merge_objectives(old, new)["primary"] == old["primary"]
    new["refinement_reason"] = "objective shown on screen"
    assert merge_objectives(old, new)["primary"]["text"] == "survive"


def test_objective_proposal_commit_and_episode_isolation(tmp_path: Path):
    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.0-coaching")
        harness._episode_id = "ep"
        ids = ("right", "jump", "idle")
        response = _response(macro=[], objective_model=model(), addressed_objective_id="move")
        class Backend:
            action_contract = harness.vlm.action_contract
            _client = None
            async def step(self, observation): return Decision(structured_response=response)
            async def close(self): pass
        harness.vlm = Backend()
        path = tmp_path / "shot.png"; Image.new("RGB", (48, 32)).save(path)
        now = time.monotonic()
        obs = HarnessObservation(0, 0, screenshot_path=path, episode_id="ep", observation_id="ep:0",
            captured_at_monotonic_s=now, remaining_s=20, public_info={"width": 48, "height": 32},
            policy_state={"trusted_score": 999})
        req = StrategicRequest("r", "ep", "ep:0", now, now + 90, "objective", candidate_ids=ids)
        proposal = await harness.propose(req, obs)
        assert proposal.guidance.immediate_objective == "move right"
        assert harness.strategic_state == {}
        harness._commit_strategic_update(proposal)
        assert harness.strategic_state["objective_model"]["current_id"] == "move"
        assert harness.strategic_state["scene_state"]["addressed_objective_id"] == "move"
        assert "trusted_score" not in str(harness.strategic_state)
        invalid = StrategicProposal(StrategicRequest("r2", "other", "other:0", now, now + 90, "x"),
            ActionContract().normalize([]), now, staged_strategic_update={"objective_model": model()})
        harness._commit_strategic_update(invalid)
        assert harness.metrics["strategic_updates_rejected"] == 1
        await harness.close()
    asyncio.run(run())


def test_objectives_survive_scene_state_reset_and_reset_on_new_game():
    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.0-coaching")
        class Backend:
            async def reset(self, context): pass
            async def close(self): pass
        harness.vlm = Backend()
        context = _context()
        await harness.activate(context)
        harness._episode_id = "episode-1"
        now = time.monotonic()
        req = StrategicRequest("r", "episode-1", "episode-1:0", now, now + 30, "goal")
        update = {"objective_model": model(), "scene_state": {"objective": "move right"}}
        harness._commit_strategic_update(StrategicProposal(req, ActionContract().normalize([]), now,
            proposal_id="p", staged_strategic_update=update))
        harness.strategic_state["scene_state"] = {}
        assert harness.strategic_state["objective_model"]["primary"]["text"] == "reach exit"
        await harness.activate(context)
        assert harness.strategic_state == {}
        await harness.close()
    asyncio.run(run())
