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
        "lifecycle_recommendations": {"start": ["generated-start"], "restart": []},
        "new_scripts": [
            {"script_id": "generated-start", "steps": [{
                "keys": ["w"], "mouse_buttons": [], "mouse_position": None,
                "wheel": 0, "duration_ms": 100,
            }]},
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
    assert result.lifecycle_recommendations == {"start": ["generated-start"], "restart": []}
    assert [script["script_id"] for script in result.registered_scripts] == ["generated-start", "try_w"]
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
        "recommended_script_ids", "lifecycle_recommendations", "new_scripts", "findings"}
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
        "lifecycle_recommendations": {"start": ["generated-start"], "restart": []},
        "new_scripts": [{"script_id": "generated", "steps": [{
            "keys": ["w"], "mouse_buttons": [], "mouse_position": None,
            "wheel": 0, "duration_ms": 250,
        }]}, {"script_id": "generated-start", "steps": [{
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
    assert policy._lifecycle_recommendations["start"] == ["generated-start"]
    assert "generated-start" not in list(policy._script_queue)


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
    policy._title_reference = None
    import numpy as np
    from agents.gcastarter import VisualTitleMatcher
    policy._title_matcher = VisualTitleMatcher(np.zeros((60, 96), dtype=np.float32))
    policy._lifecycle_scripts = {"start": [], "restart": []}
    policy._lifecycle_script_ids = set()
    policy._lifecycle_recovery = None
    policy._gameplay_confirmed = True
    policy._lifecycle_last_gray = None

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


def _lifecycle_policy(title_image, play_image):
    import tempfile
    from agents._gcastarter.strategic_scripts import ScriptLibrary, ScriptPriorityQueue
    from agents.gcastarter import GcaStarterPolicy, NotebookExplorer

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.script_v2 = True
    policy.debug_dump_writer = None
    policy._trace_writer = None
    policy.explorer = NotebookExplorer(seed=7)
    policy.explorer.reset_game({"controls":
        "Press Space to start and again after dying; use arrow keys to move."})
    policy.explorer.arms = [("script", "cpu-move")]
    policy.explorer.last_elapsed = -1.0
    policy.explorer.last_elapsed = -1.0
    policy._script_library = ScriptLibrary(
        allowed_keys={"Space", "Enter", "ArrowDown"}, allow_mouse=False)
    for script_id, key in (("cpu-move", "ArrowDown"),
                           ("strategic-move", "ArrowDown"),
                           ("start-space", "Space"),
                           ("restart-space", "Space"),
                           ("restart-enter", "Enter")):
        policy._script_library.register_cpu_script({"script_id": script_id, "steps": [{
            "keys": [key], "mouse_buttons": [], "mouse_position": None,
            "wheel": 0, "duration_ms": 100,
        }]})
    policy._lifecycle_scripts = {"start": ["start-space"],
                                 "restart": ["restart-space", "restart-enter"]}
    policy._lifecycle_script_ids = {"start-space", "restart-space", "restart-enter"}
    from agents.gcastarter import VisualTitleMatcher
    from agents.gcastarter import _gray
    policy._title_matcher = VisualTitleMatcher(_gray(title_image))
    policy._gameplay_confirmed = False
    policy._lifecycle_recovery = None
    policy._lifecycle_recovery_timeout_s = 10.0
    policy._lifecycle_blocked_until_non_title = False
    policy._lifecycle_recommendations = {"start": [], "restart": []}
    policy._active_script = policy._script_library.scripts["cpu-move"]
    policy._active_script_step = 0
    policy._active_step_remaining_ms = 100
    policy._active_script_source = "gcastarter_cpu_script"
    policy._active_script_request_id = None
    policy._script_queue = ScriptPriorityQueue()
    policy._script_queue.replace(["strategic-move"])
    policy._strategic_screenshots = deque()
    policy._strategic_history = deque()
    policy._strategic_temp = tempfile.TemporaryDirectory()
    policy._strategic_completed = None
    policy._strategic_submission = None
    policy._next_strategic_at = 1000.0
    policy._previous_script = None
    policy._queued_batch_request_id = "request-1"
    policy._last_action_source = None
    policy._metrics = {}
    policy._viewport = (96, 60)
    policy._context = None
    policy._last_trace = {}
    policy._allowed_keys = {"Space", "ArrowDown"}
    policy._allow_mouse = False
    policy._title_reference = title_image
    policy._episode_has_seen_gameplay = False
    policy._lifecycle_wait_since = None
    policy._lifecycle_candidate_index = 0
    policy._lifecycle_last_attempt_at = None
    policy._lifecycle_away_observations = 0
    policy._lifecycle_activity_observations = 0
    policy._play_image = play_image
    return policy


def test_animated_title_match_ignores_localized_visual_changes():
    import numpy as np
    from agents.gcastarter import VisualTitleMatcher

    title = np.full((60, 96), 80, dtype=np.float32)
    title[10:25, 15:78] = 180
    animated = title.copy()
    animated[5:13, 40:55] = 230
    play = np.full((60, 96), 80, dtype=np.float32)
    play[30:48, 20:42] = 230

    matcher = VisualTitleMatcher(title)

    assert matcher.matches(animated)
    assert not matcher.matches(play)


def test_restart_screen_preempts_active_and_strategic_scripts_until_recovery():
    import asyncio
    import io
    from PIL import Image, ImageDraw
    from agents.gcastarter import GcaStarterPolicy

    def jpeg(play_offset=None):
        image = Image.new("RGB", (96, 60), "#505050" if play_offset is None else "#a0a0a0")
        draw = ImageDraw.Draw(image)
        if play_offset is None:
            draw.rectangle((15, 10, 78, 24), fill="#b4b4b4")
        if play_offset is not None:
            draw.rectangle((play_offset, 32, play_offset + 22, 50), fill="#e0e0e0")
        stream = io.BytesIO()
        image.save(stream, format="JPEG", quality=100)
        return stream.getvalue()

    title, play1, play2 = jpeg(), jpeg(20), jpeg(30)
    policy = _lifecycle_policy(title, play1)

    def obs(t, image, previous_result=None):
        return type("Observation", (), {"t": t, "observation_id": f"obs-{t}",
            "episode_id": "episode", "image_bytes": image, "screenshot_path": None,
            "public_info": {"width": 96, "height": 60,
                "controls": "Press Space to start and again after dying; use arrow keys."},
            "previous_result": previous_result})()

    startup = asyncio.run(policy.decide(obs(0.0, title)))
    assert startup.decision.plan.actions[0]["steps"][0]["keys"] == []
    assert startup.decision.plan.actions[0]["steps"][1]["keys"] == ["Space"]
    asyncio.run(policy.decide(obs(0.2, title, {"ok": True, "tool": "sequence"})))
    asyncio.run(policy.decide(obs(0.4, play1, {"ok": True, "tool": "sequence"})))
    asyncio.run(policy.decide(obs(0.6, play2, {"ok": True, "tool": "sequence"})))
    assert policy._gameplay_confirmed

    policy._active_script = policy._script_library.scripts["cpu-move"]
    policy._active_step_remaining_ms = 100
    policy._script_queue.replace(["strategic-move"])
    restart = asyncio.run(policy.decide(obs(2.0, title,
        {"actions": [{"action": "sequence"}], "errors": []})))

    assert restart.decision.plan.actions[0]["steps"][0]["keys"] == []  # release first
    assert restart.decision.plan.actions[0]["steps"][1]["keys"] == ["Space"]
    assert policy._active_script["script_id"] == "restart-space"
    assert list(policy._script_queue) == ["strategic-move"]

    still_restart = asyncio.run(policy.decide(obs(2.2, title,
        {"actions": [{"action": "sequence"}], "errors": []})))
    assert all(step.get("keys") != ["ArrowDown"]
               for step in still_restart.decision.plan.actions[0]["steps"])
    asyncio.run(policy.decide(obs(2.4, play1,
        {"actions": [{"action": "sequence"}], "errors": []})))
    recovered = asyncio.run(policy.decide(obs(2.6, play2,
        {"actions": [{"action": "sequence"}], "errors": []})))
    assert recovered.decision.plan.actions[0]["steps"][0]["keys"] == ["ArrowDown"]
    assert policy._active_script["script_id"] == "strategic-move"


def test_lifecycle_scripts_are_not_exploration_arms():
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy._lifecycle_script_ids = {"start-space", "restart-r"}
    policy._script_library = type("Library", (), {"scripts": {
        "cpu-forward": {}, "start-space": {}, "restart-r": {}}})()

    arms = policy._v2_exploration_arms([("script", "cpu-forward"),
        ("script", "start-space"), ("script", "restart-r")])

    assert arms == [("script", "cpu-forward")]


def test_any_key_start_adds_supported_gameplay_key_fallbacks():
    from agents._gcastarter.strategic_scripts import ScriptLibrary
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy._script_library = ScriptLibrary(allowed_keys={"w", "ArrowLeft"}, allow_mouse=False)
    policy._allow_mouse = False

    policy._register_v2_lifecycle_scripts({"w", "ArrowLeft"}, ["w"], [], any_key_starts=True)

    assert policy._lifecycle_scripts["start"] == ["start-w", "start-arrowleft"]
    assert all(script_id in policy._script_library.scripts
               for script_id in policy._lifecycle_scripts["start"])


def _jpeg_image(gray):
    import io
    import numpy as np
    from PIL import Image

    stream = io.BytesIO()
    Image.fromarray(np.asarray(gray, dtype=np.uint8)).save(stream, format="JPEG", quality=100)
    return stream.getvalue()


def test_llm_recommended_generated_restart_is_used_after_cpu_candidates_fail():
    import numpy as np
    from agents.gcastarter import VisualTitleMatcher

    title = np.zeros((60, 96), dtype=np.float32)
    policy = _lifecycle_policy(_jpeg_image(title), _jpeg_image(title))
    policy._title_matcher = VisualTitleMatcher(title)
    policy._gameplay_confirmed = True
    policy._lifecycle_recovery = {"kind": "restart",
        "attempted": ["restart-space", "restart-enter"], "candidate": None,
        "cycle_started_at": 2.0, "release_pending": False, "away_observations": 0,
        "action_correlated_change": False, "suspended_script": None}
    policy._lifecycle_recommendations = {"start": [], "restart": ["llm-restart"]}
    policy._script_library.register_cpu_script({"script_id": "llm-restart", "steps": [{
        "keys": ["ArrowDown"], "mouse_buttons": [], "mouse_position": None,
        "wheel": 0, "duration_ms": 100}]})

    handled, action = policy._lifecycle_decision(
        type("Observation", (), {"t": 2.1})(), title, None, True)

    assert handled
    assert action["steps"][0]["keys"] == ["ArrowDown"]
    assert policy._previous_script["script_id"] == "llm-restart"


def test_llm_generated_start_script_is_executable_during_start_recovery():
    import numpy as np
    from agents.gcastarter import VisualTitleMatcher

    title = np.zeros((60, 96), dtype=np.float32)
    policy = _lifecycle_policy(_jpeg_image(title), _jpeg_image(title))
    policy._title_matcher = VisualTitleMatcher(title)
    policy._lifecycle_recommendations = {"start": ["llm-start"], "restart": []}
    policy._script_library.register_cpu_script({"script_id": "llm-start", "steps": [{
        "keys": ["ArrowDown"], "mouse_buttons": [], "mouse_position": None,
        "wheel": 0, "duration_ms": 100}]})
    policy._lifecycle_recovery = {"kind": "start", "attempted": ["start-space"],
        "candidate": None, "cycle_started_at": 0.0, "release_pending": False,
        "away_observations": 0, "action_correlated_change": False,
        "suspended_script": None}

    handled, action = policy._lifecycle_decision(
        type("Observation", (), {"t": 0.2})(), title, None, True)

    assert handled and action["steps"][0]["keys"] == ["ArrowDown"]
    assert policy._previous_script["script_id"] == "llm-start"


def test_title_reappearance_resets_recovery_transition_evidence():
    import numpy as np

    title = np.zeros((60, 96), dtype=np.float32)
    policy = _lifecycle_policy(_jpeg_image(title), _jpeg_image(title))
    policy._lifecycle_recovery = {"kind": "start", "attempted": [], "candidate": None,
        "cycle_started_at": 0.0, "release_pending": False, "away_observations": 1,
        "action_correlated_change": True, "suspended_script": None}

    handled, _ = policy._lifecycle_decision(
        type("Observation", (), {"t": 0.2})(), title, None, True)

    assert handled
    assert policy._lifecycle_recovery["away_observations"] == 0
    assert policy._lifecycle_recovery["action_correlated_change"] is False


def test_failed_lifecycle_recovery_times_out_and_releases_queue():
    import numpy as np

    title = np.zeros((60, 96), dtype=np.float32)
    policy = _lifecycle_policy(_jpeg_image(title), _jpeg_image(title))
    policy._lifecycle_recovery_timeout_s = 10.0
    policy._script_queue.replace(["strategic-move"])
    handled, _ = policy._lifecycle_decision(
        type("Observation", (), {"t": 0.0})(), title, None, False)
    assert handled
    assert list(policy._script_queue) == ["strategic-move"]
    policy._lifecycle_recovery["cycle_started_at"] = 8.0

    handled, action = policy._lifecycle_decision(
        type("Observation", (), {"t": 10.1})(), title, None, False)

    assert not handled and action is None
    assert policy._lifecycle_recovery is None
    assert policy._lifecycle_blocked_until_non_title
    assert list(policy._script_queue) == ["strategic-move"]


def test_explorer_opener_does_not_press_lifecycle_keys_during_gameplay():
    import asyncio
    import io
    from PIL import Image, ImageDraw
    from agents._gcastarter.strategic_scripts import ScriptPriorityQueue
    from agents.gcastarter import GcaStarterPolicy

    title = Image.new("RGB", (96, 60), "#505050")
    ImageDraw.Draw(title).rectangle((15, 10, 78, 24), fill="#b4b4b4")
    active = Image.new("RGB", (96, 60), "#a0a0a0")
    stream = io.BytesIO()
    title.save(stream, format="JPEG", quality=100)
    title_bytes = stream.getvalue()
    stream = io.BytesIO()
    active.save(stream, format="JPEG", quality=100)
    policy = _lifecycle_policy(title_bytes, stream.getvalue())
    policy._gameplay_confirmed = True
    policy._active_script = None
    policy._script_queue = ScriptPriorityQueue()

    observation = type("Observation", (), {"t": 0.0, "observation_id": "active-0",
        "episode_id": "episode", "image_bytes": stream.getvalue(),
        "screenshot_path": None, "public_info": {"width": 96, "height": 60,
            "controls": "Press Space to start and again after dying; use arrow keys."},
        "previous_result": None})()

    result = asyncio.run(policy.decide(observation))

    assert result.decision.plan.actions == []


def test_restart_tries_alternate_candidate_then_waits_before_retrying_cycle():
    import asyncio
    import io
    from PIL import Image, ImageDraw

    image = Image.new("RGB", (96, 60), "#505050")
    ImageDraw.Draw(image).rectangle((15, 10, 78, 24), fill="#b4b4b4")
    stream = io.BytesIO()
    image.save(stream, format="JPEG", quality=100)
    policy = _lifecycle_policy(stream.getvalue(), stream.getvalue())
    policy._gameplay_confirmed = True
    policy._active_script = None

    def obs(t, previous_result=None):
        return type("Observation", (), {"t": t, "observation_id": f"obs-{t}",
            "episode_id": "episode", "image_bytes": stream.getvalue(),
            "screenshot_path": None, "public_info": {"width": 96, "height": 60,
                "controls": "Press Space to restart."},
            "previous_result": previous_result})()

    first = asyncio.run(policy.decide(obs(2.0)))
    assert first.decision.plan.actions[0]["steps"][1]["keys"] == ["Space"]

    second = asyncio.run(policy.decide(obs(2.2, {"errors": [{"reason": "input_failed"}]})))
    assert second.decision.plan.actions[0]["steps"][1]["keys"] == ["Enter"]

    waiting = asyncio.run(policy.decide(obs(2.4, {"errors": [{"reason": "input_failed"}]})))
    assert all(not step["keys"] for step in waiting.decision.plan.actions[0]["steps"])

    retry = asyncio.run(policy.decide(obs(4.1,
        {"actions": [{"action": "sequence"}], "errors": []})))
    assert retry.decision.plan.actions[0]["steps"][1]["keys"] == ["Space"]


def test_official_gga_success_result_confirms_lifecycle_action_execution():
    from agents.gcastarter import GcaStarterPolicy

    def observation(result):
        return type("Observation", (), {"previous_result": result})()

    assert GcaStarterPolicy._action_succeeded(observation({"ok": True, "tool": "sequence"}))
    assert not GcaStarterPolicy._action_succeeded(observation({"ok": False, "tool": "sequence"}))
    assert not GcaStarterPolicy._action_succeeded(observation({"ok": True, "tool": "skip"}))


def test_lifecycle_transition_confirms_after_official_skip_continuation():
    """Official GGA emits skip while a previously dispatched sequence runs."""
    import asyncio
    import io
    from PIL import Image, ImageDraw

    title = Image.new("RGB", (96, 60), "#505050")
    ImageDraw.Draw(title).rectangle((15, 10, 78, 24), fill="#b4b4b4")
    playing1 = Image.new("RGB", (96, 60), "#a0a0a0")
    ImageDraw.Draw(playing1).ellipse((10, 15, 30, 35), fill="#ffffff")
    playing2 = Image.new("RGB", (96, 60), "#909090")
    ImageDraw.Draw(playing2).ellipse((18, 15, 38, 35), fill="#ffff00")

    def encoded(image):
        stream = io.BytesIO()
        image.save(stream, format="JPEG", quality=100)
        return stream.getvalue()

    policy = _lifecycle_policy(encoded(title), encoded(playing1))
    policy._active_script = None

    def obs(t, image, previous_result=None):
        return type("Observation", (), {"t": t, "observation_id": f"obs-{t}",
            "episode_id": "episode", "image_bytes": image, "screenshot_path": None,
            "public_info": {"width": 96, "height": 60,
                "controls": "Press Space to start; arrows move."},
            "previous_result": previous_result})()

    asyncio.run(policy.decide(obs(0.0, encoded(title))))
    first = asyncio.run(policy.decide(obs(0.2, encoded(playing1),
        {"ok": True, "tool": "skip"})))
    # The game screen is stable across observations after the initial transition.
    second = asyncio.run(policy.decide(obs(0.4, encoded(playing1),
        {"ok": True, "tool": "skip"})))

    assert first.decision.plan.actions
    assert second.decision.note == "gcastarter_strategic_script"
    assert policy._previous_script["script_id"] == "strategic-move"
    assert policy._gameplay_confirmed is True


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
    policy.strategic_prompt_variant = "v1"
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
        "recommended_script_ids", "lifecycle_recommendations", "new_scripts", "findings"]
    assert policy._metrics["gcastarter_strategic_requests"] == 1
