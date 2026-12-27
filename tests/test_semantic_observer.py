import asyncio
import json
import time

from harnesses.cpu.semantic_observer import AsyncVisualSemanticObserver


def test_async_semantic_labels_follow_current_track_but_resource_values_expire():
    observer = AsyncVisualSemanticObserver(interval_s=1.0, max_label_age_s=4.0)
    captured = time.monotonic()
    source = [{"track_id":"track-1", "centroid":(50, 50), "confidence":.9}]
    response = json.dumps({"entities":[{"bbox":[.4,.4,.6,.6],
        "role":"objective", "name":"visible goal", "confidence":.95,
        "visual_attributes":{"colour":"blue","shape":"round","appearance":"glowing"}}],
        "resources":[{"name":"energy", "value":5, "capacity":10,
            "confidence":.95}]})

    async def run():
        assert observer.submit(lambda *_args: response, image_bytes=b"frame",
            instructions="Reach the goal", observation_id="obs-1", episode_id="ep-1",
            scene_id="scene-1", timestamp_s=captured, game_time_s=0,
            entities=source, width=100, height=100)
        await asyncio.sleep(.01)
        current = [{"track_id":"track-1", "centroid":(55, 52), "confidence":.9}]
        return observer.poll(observation_id="obs-2", episode_id="ep-1",
            scene_id="scene-1", timestamp_s=captured+1.0,
            entities=current, width=100, height=100)

    result = asyncio.run(run())
    assert result["state"] == "completed"
    assert result["matched_track_count"] == 1
    assert result["semantic_entities"][0]["semantic_role"] == "objective"
    assert result["semantic_entities"][0]["centroid"] == (55.0, 52.0)
    assert result["semantic_entities"][0]["source_observation_id"] == "obs-2"
    assert result["semantic_entities"][0]["semantic_source_observation_id"] == "obs-1"
    assert result["semantic_entities"][0]["visual_attributes"] == {
        "colour": "blue", "shape": "round", "appearance": "glowing"}
    assert result["resource_indicators"] == []


def test_current_async_resource_reading_retains_original_frame_identity():
    observer = AsyncVisualSemanticObserver(interval_s=1.0)
    captured = time.monotonic()
    response = json.dumps({"resources":[{"name":"fuel", "value":3,
        "capacity":5, "confidence":.9}]})

    async def run():
        observer.submit(lambda *_args: response, image_bytes=b"frame", instructions="",
            observation_id="obs-current", episode_id="ep", scene_id="s",
            timestamp_s=captured, game_time_s=0, entities=[], width=20, height=20)
        await asyncio.sleep(.01)
        return observer.poll(observation_id="obs-current", episode_id="ep", scene_id="s",
            timestamp_s=captured+.1, entities=[], width=20, height=20)

    result = asyncio.run(run())
    row = result["resource_indicators"][0]
    assert result["resource_reading_count"] == 1
    assert row["observation_id"] == "obs-current"
    assert row["captured_at_monotonic_s"] == captured
    assert row["async_visual_semantic"] is True


def test_async_semantics_reject_stale_scene_or_unmatched_tracks():
    observer = AsyncVisualSemanticObserver(interval_s=1.0, max_label_age_s=.5)
    captured = time.monotonic()
    response = json.dumps({"entities":[{"bbox":[.4,.4,.6,.6],
        "role":"threat", "confidence":.99}]})

    async def run():
        observer.submit(lambda *_args: response, image_bytes=b"frame", instructions="",
            observation_id="obs-1", episode_id="ep-1", scene_id="scene-1",
            timestamp_s=captured, game_time_s=0,
            entities=[{"track_id":"source-track", "centroid":(50,50), "confidence":.9}],
            width=100, height=100)
        await asyncio.sleep(.01)
        return observer.poll(observation_id="obs-2", episode_id="ep-1",
            scene_id="scene-2", timestamp_s=captured+.1,
            entities=[{"track_id":"source-track", "centroid":(50,50), "confidence":.9}],
            width=100, height=100)

    result = asyncio.run(run())
    assert result["state"] == "stale"
    assert not result["semantic_entities"]


def test_async_semantic_observer_bounds_request_rate_and_resets_episode_work():
    observer = AsyncVisualSemanticObserver(interval_s=8.0)
    kwargs = {"image_bytes":b"frame", "instructions":"", "observation_id":"o1",
        "episode_id":"ep", "scene_id":"s", "timestamp_s":time.monotonic(),
        "game_time_s":0, "entities":[], "width":10, "height":10}
    async def run():
        assert observer.submit(lambda *_args: "{}", **kwargs)
        assert not observer.submit(lambda *_args: "{}", **{**kwargs,
            "observation_id":"o2", "game_time_s":7.9})
        observer.reset()
        assert observer._task is None
    asyncio.run(run())
