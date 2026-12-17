from __future__ import annotations

from types import SimpleNamespace

def test_notebook_explorer_returns_only_generic_cpu_actions():
    from agents.gcastarter import NotebookExplorer

    explorer = NotebookExplorer(seed=67)
    info = {"width": 320, "height": 200, "controls": "Use WASD and click to play.",
            "description": "Move through the game."}
    image = _jpeg()
    first = explorer.step(SimpleNamespace(image=image, elapsed_s=0.0, info=info,
                                          last_action={}))

    assert first["action"] == "click"
    assert 0 <= first["x"] < 320
    assert 0 <= first["y"] < 200
    assert explorer.brief["keys"]


def test_gcastarter_model_reply_must_be_fresh_and_grounded():
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy._allowed_keys = {"ArrowLeft", "ArrowRight"}
    policy._allow_mouse = False
    action = {"action": "gamescaling_chunk", "steps": [
        {"keys": ["ArrowLeft"], "buttons": [], "wheel": 0, "x": 20, "y": 20,
         "duration_ms": 33} for _ in range(6)], "release_at_end": False}

    assert policy._ground_model_action(action)
    action["steps"][0]["keys"] = ["Space"]
    assert not policy._ground_model_action(action)


def test_gcastarter_rejects_a_completed_reply_from_an_old_screenshot():
    from agents.gcastarter import GcaStarterPolicy

    observation = SimpleNamespace(captured_at_monotonic_s=12.0,
                                  episode_id="ep1", scene_id="scene1")
    proposal = (object(), 11.9, 10.0, "ep1", "scene1")

    assert not GcaStarterPolicy._proposal_fresh(proposal, observation, now=12.0)


def test_score_line_has_only_game_and_scores():
    from tools.gcastarter import score_line

    assert score_line({"game_id": "blarglike", "raw_score": 12,
                       "normalized_score": 0.25}) == (
        "blarglike raw=12 normalized=0.250000")


def test_gcastarter_benchmark_profile_is_registered_for_this_agent():
    from gca.gga_benchmark import latest_registered_version
    from tools.gcastarter import VERSION

    assert latest_registered_version("gcastarter") == VERSION


def _jpeg() -> bytes:
    from PIL import Image
    import io

    stream = io.BytesIO()
    Image.new("RGB", (320, 200), "#234567").save(stream, format="JPEG")
    return stream.getvalue()
