"""Asynchronous screenshot semantics with track-identity and freshness gates."""
from __future__ import annotations

import asyncio
import json
import math
from typing import Any, Callable, Mapping


class AsyncVisualSemanticObserver:
    """Run a bounded semantic request off-loop and attach labels to stable tracks.

    The provider only returns screenshot-grounded boxes and optional visible
    resource values. Labels can follow a stable tracker ID within one episode
    and scene; numeric HUD readings are accepted only for their source frame.
    """

    _ROLES = {"player", "target", "resource", "objective", "interactable",
        "threat", "enemy", "hazard", "environment", "obstacle", "wall"}

    def __init__(self, *, interval_s: float = 8.0, max_label_age_s: float = 4.0,
                 minimum_confidence: float = .7):
        if (not math.isfinite(interval_s) or interval_s <= 0 or
                not math.isfinite(max_label_age_s) or max_label_age_s <= 0 or
                not math.isfinite(minimum_confidence) or not 0 < minimum_confidence <= 1):
            raise ValueError("semantic observer bounds must be positive and finite")
        self.interval_s = float(interval_s)
        self.max_label_age_s = float(max_label_age_s)
        self.minimum_confidence = float(minimum_confidence)
        self._task: asyncio.Task | None = None
        self._meta: dict[str, Any] | None = None
        self._last_submit_game_s = -math.inf
        self._generation = 0

    def reset(self) -> None:
        self._generation += 1
        if self._task is not None and not self._task.done():
            self._task.cancel()
        self._task = None
        self._meta = None
        self._last_submit_game_s = -math.inf

    def submit(self, infer: Callable[..., Any], *, image_bytes: bytes,
               instructions: str, observation_id: str, episode_id: str,
               scene_id: str | None, timestamp_s: float, game_time_s: float,
               entities: list[Mapping[str, Any]], width: int, height: int) -> bool:
        if (self._task is not None or game_time_s - self._last_submit_game_s < self.interval_s or
                not image_bytes or not observation_id or not episode_id or
                width <= 0 or height <= 0 or not math.isfinite(timestamp_s)):
            return False
        source_tracks = []
        for row in entities:
            if not isinstance(row, Mapping) or not row.get("track_id"):
                continue
            try:
                x, y = map(float, row.get("centroid", ()))
                confidence = float(row.get("confidence", 0.0))
            except (TypeError, ValueError):
                continue
            if (math.isfinite(x) and math.isfinite(y) and math.isfinite(confidence) and
                    confidence >= .4 and 0 <= x < width and 0 <= y < height):
                source_tracks.append({"track_id":str(row["track_id"]), "x":x, "y":y})
        generation = self._generation
        self._last_submit_game_s = float(game_time_s)
        self._meta = {"observation_id":str(observation_id), "episode_id":str(episode_id),
            "scene_id":str(scene_id) if scene_id is not None else None,
            "timestamp_s":float(timestamp_s), "tracks":source_tracks,
            "width":int(width), "height":int(height), "generation":generation}
        self._task = asyncio.create_task(asyncio.to_thread(infer, bytes(image_bytes),
            str(instructions or ""), str(observation_id)))
        return True

    def poll(self, *, observation_id: str, episode_id: str, scene_id: str | None,
             timestamp_s: float, entities: list[Mapping[str, Any]],
             width: int, height: int) -> dict[str, Any]:
        task, meta = self._task, self._meta
        if task is None or not task.done() or meta is None:
            return {"semantic_entities":[], "resource_indicators":[], "state":"pending"}
        self._task = None
        self._meta = None
        if task.cancelled():
            return {"semantic_entities":[], "resource_indicators":[], "state":"cancelled"}
        try:
            raw = task.result()
            if isinstance(raw, str):
                candidate = raw.strip()
                if candidate.startswith("```"):
                    candidate = candidate.strip("`")
                    if candidate.casefold().startswith("json"):
                        candidate = candidate[4:].lstrip()
                if not candidate.startswith("{"):
                    start, end = candidate.find("{"), candidate.rfind("}")
                    candidate = candidate[start:end + 1] if start >= 0 and end > start else candidate
                payload = json.loads(candidate)
            else:
                payload = raw
        except Exception:
            return {"semantic_entities":[], "resource_indicators":[], "state":"invalid_response"}
        age = float(timestamp_s) - float(meta["timestamp_s"])
        current_scene = str(scene_id) if scene_id is not None else None
        if (meta["generation"] != self._generation or meta["episode_id"] != str(episode_id) or
                meta["scene_id"] != current_scene or age < -.001 or age > self.max_label_age_s):
            return {"semantic_entities":[], "resource_indicators":[], "state":"stale"}
        if not isinstance(payload, Mapping):
            return {"semantic_entities":[], "resource_indicators":[], "state":"invalid_response"}
        current_by_id = {str(row.get("track_id")):row for row in entities
            if isinstance(row, Mapping) and row.get("track_id") is not None}
        used: set[str] = set()
        labels = []
        raw_entities = payload.get("entities", ())
        if isinstance(raw_entities, list):
            for item in raw_entities[:32]:
                if not isinstance(item, Mapping):
                    continue
                role = str(item.get("role", item.get("semantic_role", ""))).casefold()
                try:
                    confidence = float(item.get("confidence", 0.0))
                    box = tuple(float(value) for value in item.get("bbox", ()))
                except (TypeError, ValueError):
                    continue
                if (role not in self._ROLES or len(box) != 4 or
                        not all(math.isfinite(value) for value in box) or
                        not 0 <= box[0] < box[2] <= 1 or not 0 <= box[1] < box[3] <= 1 or
                        not math.isfinite(confidence) or confidence < self.minimum_confidence):
                    continue
                cx = (box[0] + box[2]) * .5 * meta["width"]
                cy = (box[1] + box[3]) * .5 * meta["height"]
                match = min(meta["tracks"], key=lambda row: math.hypot(row["x"] - cx,
                    row["y"] - cy), default=None)
                if match is None or match["track_id"] in used or math.hypot(
                        match["x"] - cx, match["y"] - cy) > max(meta["width"], meta["height"])*.08:
                    continue
                current = current_by_id.get(match["track_id"])
                if current is None:
                    continue
                current_center = current.get("centroid")
                try:
                    x, y = map(float, current_center)
                except (TypeError, ValueError):
                    continue
                used.add(match["track_id"])
                attributes = item.get("visual_attributes", {})
                if not isinstance(attributes, Mapping):
                    attributes = {}
                attributes = {key: str(attributes[key]).strip()[:160]
                    for key in ("colour", "shape", "appearance")
                    if isinstance(attributes.get(key), str) and attributes[key].strip()}
                labels.append({"track_id":match["track_id"], "semantic_role":role,
                    "entity_type":str(item.get("name") or role)[:96],
                    "visual_attributes":attributes,
                    "centroid":(x, y), "confidence":confidence,
                    "captured_at_monotonic_s":float(timestamp_s),
                    "source_observation_id":str(observation_id),
                    "semantic_source_observation_id":meta["observation_id"],
                    "episode_id":str(episode_id), "scene_id":current_scene,
                    "semantic_provenance":"async_vllm_visual_track_match"})
        resource_readings = []
        # Resource numbers change independently of object identity, so an older
        # asynchronous frame is never presented to the ledger as a current value.
        if age <= .6:
            raw_resources = payload.get("resources", ())
            if isinstance(raw_resources, list):
                for item in raw_resources[:16]:
                    if not isinstance(item, Mapping):
                        continue
                    try:
                        value = float(item["value"])
                        confidence = float(item.get("confidence", 0.0))
                        capacity = None if item.get("capacity") is None else float(item["capacity"])
                    except (KeyError, TypeError, ValueError):
                        continue
                    if (math.isfinite(value) and value >= 0 and
                            math.isfinite(confidence) and confidence >= self.minimum_confidence and
                            (capacity is None or math.isfinite(capacity) and capacity > 0 and value <= capacity)):
                        resource_readings.append({"resource_id":str(item.get("name") or "resource")[:64],
                            "value":value, "capacity":capacity, "confidence":confidence,
                            "observation_id":meta["observation_id"],
                            "captured_at_monotonic_s":float(meta["timestamp_s"]),
                            "visual_provenance":"async_vllm_current_screenshot",
                            "async_visual_semantic":True,
                            "visible":True,
                            "replenishment_visible":item.get("replenishment_visible") is True})
        return {"semantic_entities":labels, "resource_indicators":resource_readings,
            "state":"completed", "source_observation_id":meta["observation_id"],
            "matched_track_count":len(labels), "resource_reading_count":len(resource_readings)}


__all__ = ["AsyncVisualSemanticObserver"]
