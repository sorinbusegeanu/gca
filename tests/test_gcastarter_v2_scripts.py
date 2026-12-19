from __future__ import annotations

from collections import deque

import pytest


def test_v2_response_validates_and_registers_scripts_independently():
    from agents._gcastarter.strategic_scripts import ScriptLibrary, validate_response

    library = ScriptLibrary(allowed_keys={"w", "Space"}, allow_mouse=True)
    library.register({"script_id": "start", "steps": [{
        "keys": ["Space"], "mouse_buttons": [], "mouse_position": None,
        "wheel": 0, "duration_ms": 120,
    }]})
    response = {
        "recommended_script_ids": ["start"],
        "new_scripts": [
            {"script_id": "try_w", "steps": [{
                "keys": ["w"], "mouse_buttons": [], "mouse_position": None,
                "wheel": 0, "duration_ms": 250,
            }]},
            {"script_id": "bad", "steps": [{
                "keys": ["ArrowLeft"], "mouse_buttons": [], "mouse_position": None,
                "wheel": 0, "duration_ms": 250,
            }]},
        ],
        "findings": "Space begins the round; test forward movement.",
    }

    result = validate_response(response, library)

    assert result.recommended_script_ids == ["start"]
    assert [script["script_id"] for script in result.registered_scripts] == ["try_w"]
    assert result.rejected_scripts == {"bad": "unsupported key: ArrowLeft"}


def test_v2_script_conversion_preserves_inputs_and_converts_normalized_position():
    from agents._gcastarter.strategic_scripts import script_step_to_action

    action = script_step_to_action({
        "keys": ["w", "Space"], "mouse_buttons": ["left"],
        "mouse_position": [0.25, 0.75], "wheel": 0, "duration_ms": 450,
    }, viewport=(800, 400))

    assert action == {"action": "gamescaling_chunk", "steps": [{
        "keys": ["w", "Space"], "buttons": ["left"], "x": 200, "y": 300,
        "wheel": 0, "duration_ms": 450,
    }], "mouse_endpoint": (200, 300), "release_at_end": False,
        "gamescaling_native": True}


@pytest.mark.parametrize("patch", [
    {"duration_ms": 0},
    {"duration_ms": 10001},
    {"mouse_position": [1.1, 0.5]},
    {"wheel": 1, "keys": ["w"]},
])
def test_v2_script_rejects_unexecutable_steps(patch):
    from agents._gcastarter.strategic_scripts import ScriptLibrary

    step = {"keys": [], "mouse_buttons": [], "mouse_position": None,
            "wheel": 0, "duration_ms": 100}
    step.update(patch)
    with pytest.raises(ValueError):
        ScriptLibrary(allowed_keys={"w"}, allow_mouse=True).register({
            "script_id": "invalid", "steps": [step],
        })


def test_priority_queue_replaces_pending_items_without_touching_active_script():
    from agents._gcastarter.strategic_scripts import ScriptPriorityQueue

    queue = ScriptPriorityQueue()
    queue.replace(["old-1", "old-2"])
    active = queue.pop_next()
    queue.replace(["new-1", "new-2"])

    assert active == "old-1"
    assert list(queue) == ["new-1", "new-2"]


def test_v2_response_schema_is_strict_and_contains_script_contract():
    from agents._gcastarter.strategic_scripts import STRATEGIC_RESPONSE_SCHEMA

    assert STRATEGIC_RESPONSE_SCHEMA["additionalProperties"] is False
    assert set(STRATEGIC_RESPONSE_SCHEMA["required"]) == {
        "recommended_script_ids", "new_scripts", "findings"}
    step = STRATEGIC_RESPONSE_SCHEMA["properties"]["new_scripts"]["items"]["properties"][
        "steps"]["items"]
    assert step["required"] == [
        "keys", "mouse_buttons", "mouse_position", "wheel", "duration_ms"]


def test_strategic_response_replaces_pending_queue_and_adds_scripts_to_cpu_exploration():
    from agents._gcastarter.strategic_scripts import ScriptLibrary, ScriptPriorityQueue
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy._script_library = ScriptLibrary(allowed_keys={"w"}, allow_mouse=False)
    policy._script_library.register_cpu_script({"script_id": "existing", "steps": [{
        "keys": ["w"], "mouse_buttons": [], "mouse_position": None,
        "wheel": 0, "duration_ms": 100,
    }]})
    policy._script_queue = ScriptPriorityQueue()
    policy._script_queue.replace(["stale"])
    policy.explorer = type("Explorer", (), {"arms": []})()
    policy._trace_writer = None
    policy.debug_dump_writer = None
    policy._metrics = {}
    policy._strategic_completed = ("request-1", {"text": "{}", "parsed": {
        "recommended_script_ids": ["existing"],
        "new_scripts": [{"script_id": "generated", "steps": [{
            "keys": ["w"], "mouse_buttons": [], "mouse_position": None,
            "wheel": 0, "duration_ms": 250,
        }]}], "findings": "Try forward movement."}}, 0.4, None, 30.0, 30.4)
    policy._strategic_submission = {"source_observation_id": "obs-30"}
    policy._queued_batch_request_id = None
    observation = type("Observation", (), {"t": 30.0, "episode_id": "ep"})()

    policy._harvest_strategic_response(observation)

    assert list(policy._script_queue) == ["existing", "generated"]
    assert policy._script_library.scripts["generated"]["steps"][0]["duration_ms"] == 250
    assert ("script", "generated") in policy.explorer.arms
    assert policy._queued_batch_request_id == "request-1"


def test_v2_cpu_explorer_candidate_references_a_library_script():
    from agents.gcastarter import NotebookExplorer

    explorer = NotebookExplorer(seed=4)
    action = explorer._action({"width": 320, "height": 200},
                              ("script", "generated-forward"))

    assert action == {"action": "script_ref", "script_id": "generated-forward"}


def test_cpu_finishes_active_script_then_pops_next_priority_script():
    import asyncio
    import io
    import tempfile
    from PIL import Image
    from agents._gcastarter.strategic_scripts import ScriptLibrary, ScriptPriorityQueue
    from agents.gcastarter import GcaStarterPolicy, NotebookExplorer

    stream = io.BytesIO()
    Image.new("RGB", (320, 200), "#303030").save(stream, format="JPEG")
    screenshot = stream.getvalue()
    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.script_v2 = True
    policy.debug_dump_writer = None
    policy._trace_writer = None
    policy._script_library = ScriptLibrary(allowed_keys={"w", "Space"}, allow_mouse=False)
    for script_id, key in (("first", "w"), ("second", "Space")):
        policy._script_library.register_cpu_script({"script_id": script_id, "steps": [{
            "keys": [key], "mouse_buttons": [], "mouse_position": None,
            "wheel": 0, "duration_ms": 100,
        }]})
    policy._script_queue = ScriptPriorityQueue()
    policy._script_queue.replace(["first", "second"])
    policy.explorer = NotebookExplorer(seed=7)
    policy.explorer.reset_game({"controls": "Use W and Space."})
    policy.explorer.arms = [("script", "first"), ("script", "second")]
    policy.explorer.last_elapsed = -1
    policy._strategic_screenshots = deque()
    policy._strategic_history = deque()
    policy._strategic_temp = tempfile.TemporaryDirectory()
    policy._strategic_completed = None
    policy._strategic_submission = None
    policy._next_strategic_at = 1000
    policy._script_queue = policy._script_queue
    policy._previous_script = None
    policy._active_script = None
    policy._active_script_step = 0
    policy._active_step_remaining_ms = 0
    policy._active_script_source = "gcastarter_cpu_script"
    policy._active_script_request_id = None
    policy._queued_batch_request_id = "request-1"
    policy._last_action_source = None
    policy._metrics = {}
    policy._viewport = (320, 200)
    policy._context = None
    policy._last_trace = {}

    def obs(t, previous_result=None):
        return type("Observation", (), {"t": t, "observation_id": f"obs-{t}",
            "episode_id": "episode", "image_bytes": screenshot, "screenshot_path": None,
            "public_info": {"width": 320, "height": 200, "controls": "Use W and Space."},
            "previous_result": previous_result})()

    first = asyncio.run(policy.decide(obs(0.0)))
    assert first.decision.plan.actions[0]["steps"][0]["keys"] == ["w"]
    assert policy._active_script["script_id"] == "first"

    second = asyncio.run(policy.decide(obs(0.2, {"actions": [{"action": "sequence"}]})))
    assert second.decision.plan.actions[0]["steps"][0]["keys"] == ["Space"]
    assert policy._active_script["script_id"] == "second"
    assert policy._strategic_history[0]["confirmed"] is True


def test_strategic_call_uses_structured_schema_and_samples_screenshots():
    import asyncio
    from agents._gcastarter.strategic_scripts import ScriptLibrary
    from agents.gcastarter import GcaStarterPolicy

    class Client:
        def __init__(self):
            self.call = None

        async def run_structured(self, **kwargs):
            self.call = kwargs
            return {"text": "{}", "parsed": {}}, 0.25

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.client = Client()
    policy._script_library = ScriptLibrary(allowed_keys={"w"}, allow_mouse=False)
    policy._script_library.register_cpu_script({"script_id": "cpu-forward", "steps": [{
        "keys": ["w"], "mouse_buttons": [], "mouse_position": None,
        "wheel": 0, "duration_ms": 100,
    }]})
    policy._script_queue = __import__("agents._gcastarter.strategic_scripts",
        fromlist=["ScriptPriorityQueue"]).ScriptPriorityQueue()
    policy._strategic_screenshots = deque()
    policy._strategic_history = deque()
    policy._strategic_temp = __import__("tempfile").TemporaryDirectory()
    policy._context = type("Context", (), {"game": type("Game", (), {
        "game_id": "example", "game_rules": "Reach the exit.", "description": "",
        "player": type("Player", (), {"controls": type("Controls", (), {
            "allowed_keys": ["w"], "allow_clicks": False, "lifecycle_keys": []})(),
            "context": type("PlayerContext", (), {"control_notes": "W moves forward"})()})()
    })()})()
    policy._strategic_task = None
    policy._strategic_completed = None
    policy._trace_writer = None
    policy._metrics = {}
    policy._strategic_request_id = None
    policy._strategic_submission = None
    policy._strategic_request_started_at = None
    policy.debug_dump_writer = None
    policy.explorer = type("Explorer", (), {"arms": []})()
    image = __import__("pathlib").Path(policy._strategic_temp.name) / "frame.jpg"
    image.write_bytes(b"image")
    policy._strategic_screenshots.append((0.0, "obs-0", image))
    observation = type("Observation", (), {"t": 30.0, "observation_id": "obs-30",
        "episode_id": "ep"})()

    async def submit_and_drain():
        policy._submit_strategic_request(observation)
        await asyncio.sleep(0)

    asyncio.run(submit_and_drain())

    assert policy.client.call["image_paths"] == [image]
    assert policy.client.call["schema"]["required"] == [
        "recommended_script_ids", "new_scripts", "findings"]
    assert policy._metrics["gcastarter_strategic_requests"] == 1
