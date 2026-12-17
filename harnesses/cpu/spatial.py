"""Episode-local spatial estimation built only from public visual evidence.

The module intentionally accepts screenshots, tracked visual detections, and
confirmed physical input events. Evaluator scores and hidden game state are not
part of its API.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from concurrent.futures import Future, ThreadPoolExecutor
import copy
import heapq
import itertools
import logging
import math
import threading
from collections import deque
from typing import Any, Iterable, Mapping

from PIL import Image, ImageChops, ImageStat

LOGGER = logging.getLogger(__name__)

try:  # Optional acceleration; the PIL path keeps the core portable.
    import cv2  # type: ignore
    import numpy as np  # type: ignore
except ImportError:  # pragma: no cover - exercised in minimal installs
    cv2 = np = None
    LOGGER.warning("OpenCV/NumPy spatial fast path unavailable; using the PIL fallback",
                   exc_info=True)


@dataclass(frozen=True, slots=True)
class CameraEstimate:
    displacement: tuple[float, float] = (0.0, 0.0)
    confidence: float = 0.0
    method: str = "unavailable"


@dataclass(frozen=True, slots=True)
class SpatialRelation:
    """Source-grounded pairwise geometry for two current visual tracks."""
    source_track_id: str | None
    target_track_id: str | None
    delta: tuple[float, float]
    distance_px: float
    direction: str
    relative_velocity: tuple[float, float]
    horizontal_aligned: bool
    vertical_aligned: bool
    confidence: float
    source_observation_id: str | None


@dataclass(frozen=True, slots=True)
class ResourceObservation:
    """One current screenshot-grounded resource reading; missing values stay unknown."""
    resource_id: str
    value: float
    capacity: float | None
    confidence: float
    observation_id: str
    captured_at_monotonic_s: float
    visual_provenance: str
    visible: bool = True
    replenishment_visible: bool = False


class ResourceLedger:
    """Bounded, evidence-gated inventory and action-cost estimates for route planning."""

    def __init__(self, *, max_age_s: float = 1.0, reserve_fraction: float = .1,
                 minimum_confidence: float = .6, max_resources: int = 32):
        if (not math.isfinite(max_age_s) or max_age_s <= 0 or
                not math.isfinite(reserve_fraction) or not 0 <= reserve_fraction < 1 or
                not math.isfinite(minimum_confidence) or not 0 <= minimum_confidence <= 1 or
                max_resources < 1):
            raise ValueError("resource ledger limits are invalid")
        self.max_age_s = float(max_age_s)
        self.reserve_fraction = float(reserve_fraction)
        self.minimum_confidence = float(minimum_confidence)
        self.max_resources = int(max_resources)
        self._current: dict[str, dict[str, Any]] = {}
        self._action_costs: dict[tuple[str, str], list[float]] = {}
        self._directional_costs: dict[tuple[str, str], list[float]] = {}

    def reset(self) -> None:
        self._current.clear()
        self._action_costs.clear()
        self._directional_costs.clear()

    def observe_visual_results(self, visual_results: Any, *, observation_id: str,
                               timestamp_s: float,
                               confirmed_action_id: str | None = None,
                               confirmed_action_time_s: float | None = None,
                               confirmed_action: Mapping[str, Any] | None = None) -> dict[str, Any]:
        if not isinstance(visual_results, Mapping):
            return self.observe((), observation_id=observation_id,
                timestamp_s=timestamp_s, confirmed_action_id=confirmed_action_id,
                confirmed_action_time_s=confirmed_action_time_s,
                confirmed_action=confirmed_action)
        rows = visual_results.get("resource_indicators", visual_results.get("resources", ()))
        if not isinstance(rows, (list, tuple)):
            rows = ()
        return self.observe(rows, observation_id=observation_id,
            timestamp_s=timestamp_s, confirmed_action_id=confirmed_action_id,
            confirmed_action_time_s=confirmed_action_time_s,
            confirmed_action=confirmed_action)

    def observe(self, rows: Iterable[Mapping[str, Any] | ResourceObservation], *, observation_id: str,
                timestamp_s: float, confirmed_action_id: str | None = None,
                confirmed_action_time_s: float | None = None,
                confirmed_action: Mapping[str, Any] | None = None
                ) -> dict[str, Any]:
        if not observation_id or not math.isfinite(float(timestamp_s)):
            return {"accepted": 0, "rejected": 0, "changes": []}
        accepted = rejected = 0
        changes = []
        for row in rows:
            if isinstance(row, ResourceObservation):
                row = {"resource_id":row.resource_id, "value":row.value,
                    "capacity":row.capacity, "confidence":row.confidence,
                    "observation_id":row.observation_id,
                    "captured_at_monotonic_s":row.captured_at_monotonic_s,
                    "visual_provenance":row.visual_provenance,
                    "visible":row.visible,
                    "replenishment_visible":row.replenishment_visible}
            if not isinstance(row, Mapping):
                rejected += 1
                continue
            try:
                name = str(row.get("resource_id") or row.get("name") or "").strip()[:64]
                value = float(row["value"])
                capacity = (None if row.get("capacity") is None else float(row["capacity"]))
                confidence = float(row.get("confidence", 0.0))
                captured = float(row.get("captured_at_monotonic_s", timestamp_s))
                source = str(row.get("observation_id") or "")
                provenance = str(row.get("visual_provenance") or "")
            except (KeyError, TypeError, ValueError, OverflowError):
                rejected += 1
                continue
            age = float(timestamp_s) - captured
            if (not name or not all(math.isfinite(value_) for value_ in
                    (value, confidence, captured, age)) or
                    capacity is not None and (not math.isfinite(capacity) or capacity <= 0) or
                    value < 0 or capacity is not None and value > capacity or
                    confidence < self.minimum_confidence or confidence > 1 or
                    not source or source != observation_id and row.get("async_visual_semantic") is not True or
                    not provenance or not bool(row.get("visible", False)) or
                    age < -.01 or age > self.max_age_s):
                rejected += 1
                continue
            previous = self._current.get(name)
            if previous and previous.get("observation_id") != source:
                delta = value - float(previous["value"])
                action_time_valid = False
                if confirmed_action_time_s is not None:
                    try:
                        action_time = float(confirmed_action_time_s)
                        action_time_valid = (math.isfinite(action_time) and
                            float(previous["captured_at_monotonic_s"]) <= action_time <= captured)
                    except (TypeError, ValueError, OverflowError):
                        action_time_valid = False
                attributed = bool(confirmed_action_id and previous.get("observation_id") and
                    action_time_valid)
                replenished = delta > 0 and bool(row.get("replenishment_visible", False))
                consumed = delta < 0 and attributed
                if replenished or consumed:
                    direction = (self._cardinal_action_direction(confirmed_action)
                        if consumed else None)
                    changes.append({"resource_id":name, "delta":delta,
                        "action_id":confirmed_action_id if consumed else None,
                        "direction":direction,
                        "replenished":replenished, "observation_id":source})
                    if consumed:
                        key = (str(confirmed_action_id), name)
                        values = self._action_costs.setdefault(key, [])
                        values.append(-delta)
                        del values[:-32]
                        if direction is not None:
                            directional = self._directional_costs.setdefault(
                                (direction, name), [])
                            directional.append(-delta)
                            del directional[:-32]
            self._current[name] = {"value":value, "capacity":capacity,
                "confidence":confidence, "observation_id":source,
                "captured_at_monotonic_s":captured,
                "visual_provenance":provenance}
            accepted += 1
        for name in list(self._current):
            state = self._current[name]
            if float(timestamp_s) - state["captured_at_monotonic_s"] > self.max_age_s:
                self._current.pop(name, None)
        while len(self._current) > self.max_resources:
            oldest = min(self._current, key=lambda key:
                self._current[key]["captured_at_monotonic_s"])
            self._current.pop(oldest, None)
        return {"accepted":accepted, "rejected":rejected, "changes":changes}

    def available_budgets(self, timestamp_s: float) -> dict[str, float]:
        budgets = {}
        for name, row in self._current.items():
            age = float(timestamp_s) - float(row["captured_at_monotonic_s"])
            if (not math.isfinite(age) or age < -.01 or age > self.max_age_s or
                    float(row["confidence"]) < self.minimum_confidence):
                continue
            reserve = (float(row["capacity"]) * self.reserve_fraction
                if row["capacity"] is not None else 0.0)
            budgets[name] = max(0.0, float(row["value"]) - reserve)
        return budgets

    def action_cost(self, action_id: str, resource_id: str) -> dict[str, float] | None:
        values = self._action_costs.get((str(action_id), str(resource_id)), ())
        if not values:
            return None
        return {"mean":sum(values) / len(values), "samples":float(len(values))}

    def directional_costs(self) -> dict[str, dict[str, float]]:
        """Return bounded observed resource cost per unambiguous cardinal input."""
        result: dict[str, dict[str, float]] = {}
        for (direction, resource), values in self._directional_costs.items():
            if values:
                result.setdefault(direction, {})[resource] = sum(values) / len(values)
        return result

    def source_observation_ids(self) -> dict[str, str]:
        """Return provenance for each currently budgeted visual resource."""
        return {name:str(row.get("observation_id")) for name, row in self._current.items()
            if row.get("observation_id")}

    def restore_directional_cost(self, direction: str, resource_id: str, *,
                                 mean: float, samples: int = 1) -> bool:
        """Load a cost prior only after its caller has revalidated the memory."""
        try:
            mean, samples = float(mean), int(samples)
        except (TypeError, ValueError, OverflowError):
            return False
        if (direction not in {"left", "right", "up", "down"} or
                not resource_id or not math.isfinite(mean) or mean < 0 or samples < 1):
            return False
        self._directional_costs[(direction, str(resource_id))] = [mean] * min(32, samples)
        return True

    @staticmethod
    def _cardinal_action_direction(action: Mapping[str, Any] | None) -> str | None:
        if not isinstance(action, Mapping):
            return None
        kind = str(action.get("action") or "").casefold()
        if kind and kind not in {"press_key", "press_keys", "set_keys", "key_down",
                "move", "mouse_move", "drag", "lumine_chunk", "gamescaling_chunk"}:
            return None
        aliases = {"arrowleft":"left", "left":"left", "a":"left",
            "arrowright":"right", "right":"right", "d":"right",
            "arrowup":"up", "up":"up", "w":"up",
            "arrowdown":"down", "down":"down", "s":"down"}
        action_rows = (action.get("steps") if action.get("action") in
            {"lumine_chunk", "gamescaling_chunk"} else None)
        sources = action_rows if isinstance(action_rows, list) else [action]
        directions = set()
        for source in sources:
            if not isinstance(source, Mapping):
                continue
            keys = source.get("keys", ())
            if isinstance(source.get("key"), str):
                keys = [*keys, source["key"]] if isinstance(keys, (list, tuple)) else [source["key"]]
            if isinstance(keys, str):
                keys = [keys]
            if not isinstance(keys, (list, tuple)):
                continue
            directions.update(aliases[str(key).casefold()] for key in keys
                if str(key).casefold() in aliases)
            vector_action = str(source.get("action") or kind).casefold()
            if (vector_action in {"move", "mouse_move", "drag"} or
                    kind in {"lumine_chunk", "gamescaling_chunk"} and
                    any(name in source for name in ("dx", "dy"))):
                try:
                    dx, dy = float(source.get("dx", 0) or 0), float(source.get("dy", 0) or 0)
                except (TypeError, ValueError, OverflowError):
                    dx = dy = 0.0
                if math.isfinite(dx) and math.isfinite(dy) and (dx or dy):
                    if dx and dy:
                        return None
                    directions.add("right" if dx > 0 else "left" if dx < 0 else
                        "down" if dy > 0 else "up")
        return next(iter(directions)) if len(directions) == 1 else None


def merge_current_semantic_entities(provisional: Iterable[Mapping[str, Any]],
                                    visual_results: Any, *, observation_id: str,
                                    episode_id: str, scene_id: str | None,
                                    timestamp_s: float) -> list[dict[str, Any]]:
    """Merge current observation grounded semantic labels onto provisional tracks."""
    rows = [dict(row) for row in provisional if isinstance(row, Mapping)]
    if not isinstance(visual_results, Mapping):
        return rows
    semantic_rows = visual_results.get("semantic_entities",
        visual_results.get("recognized_entities", ()))
    if not isinstance(semantic_rows, (list, tuple)):
        return rows
    by_id = {str(row.get("track_id")): row for row in rows if row.get("track_id") is not None}
    resource_readings = []
    allowed_roles = {"player", "target", "resource", "objective", "interactable",
        "threat", "enemy", "hazard", "environment", "obstacle"}
    for semantic in semantic_rows:
        if not isinstance(semantic, Mapping):
            continue
        try:
            role = str(semantic.get("semantic_role") or "").casefold()
            confidence = float(semantic.get("confidence", 0.0))
            captured = float(semantic.get("captured_at_monotonic_s", timestamp_s))
            center = semantic.get("centroid", semantic.get("position"))
            x, y = float(center[0]), float(center[1])
        except (TypeError, ValueError, IndexError, KeyError, OverflowError):
            continue
        source_id = str(semantic.get("source_observation_id") or
                        semantic.get("observation_id") or "")
        semantic_episode = semantic.get("episode_id")
        semantic_scene = semantic.get("scene_id")
        track_id = str(semantic.get("track_id") or "")
        if (not track_id or role not in allowed_roles or confidence < .6 or confidence > 1 or
                not math.isfinite(captured) or not math.isfinite(x) or not math.isfinite(y) or
                not observation_id or source_id != observation_id or
                timestamp_s < captured - .001 or timestamp_s - captured > .6 or
                semantic_episode is not None and str(semantic_episode) != episode_id or
                semantic_scene is not None and str(semantic_scene) != str(scene_id)):
            continue
        target = by_id.get(track_id)
        if target is None:
            target = {"track_id":track_id, "centroid":(x, y), "velocity":(0.0, 0.0),
                "confidence":confidence, "missed_observations":0}
            rows.append(target)
            by_id[track_id] = target
        target.update({"semantic_role":role,
            "entity_type":str(semantic.get("entity_type") or role)[:96],
            "centroid":(x, y), "confidence":confidence,
            "source_observation_id":source_id,
            "captured_at_monotonic_s":captured,
            "timestamp_s":captured, "episode_id":episode_id,
            "scene_id":scene_id,
            "semantic_source_observation_id":str(semantic.get(
                "semantic_source_observation_id") or source_id),
            "semantic_provenance":str(semantic.get("semantic_provenance") or
                semantic.get("source") or "current_visual_semantic_observation")})
        if role == "resource" and isinstance(visual_results, dict):
            raw_value = semantic.get("resource_value", semantic.get("value"))
            try:
                value = float(raw_value)
                capacity = (None if semantic.get("capacity") is None
                    else float(semantic["capacity"]))
            except (TypeError, ValueError, OverflowError):
                value, capacity = math.nan, None
            if math.isfinite(value) and value >= 0 and (capacity is None or
                    math.isfinite(capacity) and capacity > 0 and value <= capacity):
                resource_readings.append({"resource_id":str(semantic.get("resource_id") or
                        semantic.get("entity_type") or track_id)[:64],
                    "value":value, "capacity":capacity, "confidence":confidence,
                    "observation_id":observation_id,
                    "captured_at_monotonic_s":captured,
                    "visual_provenance":str(semantic.get("semantic_provenance") or
                        semantic.get("source") or "current_visual_semantic_observation"),
                    "visible":True,
                    "replenishment_visible":semantic.get("replenishment_visible") is True})
        velocity = semantic.get("velocity")
        if isinstance(velocity, (list, tuple)) and len(velocity) == 2:
            try:
                values = tuple(float(value) for value in velocity)
                if all(math.isfinite(value) for value in values):
                    target["velocity"] = values
            except (TypeError, ValueError, OverflowError):
                pass
    if resource_readings:
        existing = visual_results.get("resource_indicators", ())
        existing = list(existing) if isinstance(existing, (list, tuple)) else []
        seen = {str(row.get("resource_id")) for row in existing if isinstance(row, Mapping)}
        visual_results["resource_indicators"] = [*existing,
            *(row for row in resource_readings if row["resource_id"] not in seen)]
    return rows


class RouteProgressTracker:
    """Correlate one selected route step with its confirmed physical result."""

    def __init__(self, *, minimum_response_s: float = .12, dispatch_timeout_s: float = 1.0):
        if (not math.isfinite(minimum_response_s) or minimum_response_s < 0 or
                not math.isfinite(dispatch_timeout_s) or dispatch_timeout_s <= 0):
            raise ValueError("route progress timing must be finite and nonnegative")
        self.minimum_response_s = float(minimum_response_s)
        self.dispatch_timeout_s = float(dispatch_timeout_s)
        self.pending: dict[str, Any] | None = None
        self.outcomes = {"reached": 0, "blocked": 0, "deviated": 0, "unconfirmed": 0}

    def reset(self) -> None:
        self.pending = None
        self.outcomes = {"reached": 0, "blocked": 0, "deviated": 0, "unconfirmed": 0}

    def start(self, suggestion: Mapping[str, Any], action: Mapping[str, Any], *,
              observation_id: str, episode_id: str, scene_id: str | None,
              player_position: tuple[float, float], timestamp_s: float,
              cell_size_px: float, candidate_id: str | None = None,
              require_execution_correlation: bool = False) -> bool:
        path = suggestion.get("path")
        direction = suggestion.get("direction")
        if (not isinstance(path, (list, tuple)) or len(path) < 2 or
                suggestion.get("source_observation_id") != observation_id or
                direction not in {"left", "right", "up", "down"} or
                ResourceLedger._cardinal_action_direction(action) != direction or
                not math.isfinite(timestamp_s) or not math.isfinite(cell_size_px) or
                cell_size_px <= 0 or len(player_position) != 2 or
                not all(math.isfinite(float(value)) for value in player_position)):
            return False
        if self.pending is not None:
            return False
        try:
            cells = tuple((int(cell[0]), int(cell[1])) for cell in path[:32])
        except (TypeError, ValueError, IndexError):
            return False
        if not cells or cells[0] != (int(player_position[0] // cell_size_px),
                                     int(player_position[1] // cell_size_px)):
            return False
        self.pending = {"observation_id":observation_id, "episode_id":episode_id,
            "scene_id":scene_id, "source_timestamp_s":float(timestamp_s),
            "start_cell":cells[0], "expected_cell":cells[1], "path":cells,
            "direction":direction, "cell_size_px":float(cell_size_px),
            "target_track_id":suggestion.get("target_track_id"),
            "target_role":suggestion.get("target_role"), "action":dict(action),
            "action_signature":self._action_signature(action),
            "candidate_id":str(candidate_id) if candidate_id is not None else None,
            "require_execution_correlation":bool(require_execution_correlation),
            "execution_id":None}
        return True

    def observe(self, snapshot: Any, *, timestamp_s: float,
                input_events: Iterable[Mapping[str, Any]]) -> dict[str, Any] | None:
        pending = self.pending
        if pending is None:
            return None
        input_events = tuple(input_events)
        if (getattr(snapshot, "episode_id", None) != pending["episode_id"] or
                getattr(snapshot, "scene_id", None) != pending["scene_id"]):
            self.pending = None
            return {"state":"invalidated", "reason":"episode_or_scene_changed",
                "source_observation_id":pending["observation_id"]}
        elapsed = float(timestamp_s) - pending["source_timestamp_s"]
        if not math.isfinite(elapsed) or elapsed < 0:
            self.pending = None
            return {"state":"invalidated", "reason":"out_of_order_observation",
                "source_observation_id":pending["observation_id"]}
        matching_dispatches = [event for event in input_events if isinstance(event, Mapping) and
            self._event_matches_route(event, pending) and self._event_time(event) is not None and
            pending["source_timestamp_s"] - .05 <= self._event_time(event) <= timestamp_s]
        dispatched = bool(matching_dispatches)
        if not dispatched:
            if elapsed <= self.dispatch_timeout_s:
                return None
            self.pending = None
            self.outcomes["unconfirmed"] += 1
            return {"state":"unconfirmed", "reason":"no_matching_confirmed_dispatch",
                "source_observation_id":pending["observation_id"]}
        if pending["execution_id"] is None:
            pending["execution_id"] = str(matching_dispatches[0].get("execution_id"))
        player_id = getattr(snapshot, "player_track_id", None)
        player = getattr(snapshot, "entities", {}).get(player_id) if player_id else None
        if (player is None or getattr(snapshot, "player_identity_confidence", 0.0) < .6 or
                getattr(player, "source_observation_id", None) != getattr(snapshot, "observation_id", None) or
                float(timestamp_s) - float(getattr(player, "source_timestamp_s", -math.inf)) > .6):
            return None
        event_time = max((self._event_time(event) for event in input_events
            if isinstance(event, Mapping) and self._event_matches_route(event, pending) and
            self._event_time(event) is not None), default=timestamp_s)
        if float(timestamp_s) - event_time < self.minimum_response_s:
            return None
        current_cell = (int(player.viewport_position[0] // pending["cell_size_px"]),
                        int(player.viewport_position[1] // pending["cell_size_px"]))
        if current_cell == pending["expected_cell"]:
            state = "reached"
        elif current_cell == pending["start_cell"]:
            state = "blocked"
        else:
            state = "deviated"
        self.pending = None
        self.outcomes[state] += 1
        return {"state":state, "source_observation_id":pending["observation_id"],
            "result_observation_id":getattr(snapshot, "observation_id", None),
            "direction":pending["direction"], "expected_cell":pending["expected_cell"],
            "observed_cell":current_cell, "target_track_id":pending["target_track_id"],
            "target_role":pending["target_role"], "elapsed_s":round(elapsed, 4),
            "action":pending["action"], "execution_id":pending["execution_id"],
            "candidate_id":pending["candidate_id"],
            "verified":True,
            "evaluator_data_used":False}

    @classmethod
    def _event_direction(cls, event: Mapping[str, Any]) -> str | None:
        action = event.get("action") if isinstance(event.get("action"), Mapping) else event
        return ResourceLedger._cardinal_action_direction(action)

    @staticmethod
    def _action_signature(action: Mapping[str, Any]) -> tuple[Any, ...]:
        kind = str(action.get("action") or "").casefold()
        key = str(action.get("key") or "").casefold()
        keys = tuple(sorted(str(value).casefold() for value in action.get("keys", ()) or ()))
        duration = action.get("duration_ms")
        if not isinstance(duration, (int, float)):
            try:
                duration = float(action.get("duration", 0) or 0) * 1000
            except (TypeError, ValueError, OverflowError):
                duration = None
        return (kind, key, keys, RouteProgressTracker._event_direction({"action":action}),
            round(float(duration), 2) if isinstance(duration, (int, float)) and math.isfinite(float(duration)) else None)

    @classmethod
    def _event_matches_route(cls, event: Mapping[str, Any], pending: Mapping[str, Any]) -> bool:
        if not pending.get("require_execution_correlation"):
            return cls._event_direction(event) == pending.get("direction")
        source = event.get("source_observation_id") or event.get("pre_action_observation_id")
        execution_id = event.get("execution_id")
        if (str(source or "") != str(pending.get("observation_id") or "") or
                not isinstance(execution_id, str) or not execution_id or
                cls._event_direction(event) != pending.get("direction")):
            return False
        expected_candidate = pending.get("candidate_id")
        if expected_candidate is not None and str(event.get("candidate_id") or "") != expected_candidate:
            return False
        if pending.get("execution_id") is not None and execution_id != pending.get("execution_id"):
            return False
        action = event.get("action") if isinstance(event.get("action"), Mapping) else event
        return cls._action_signature(action) == pending.get("action_signature")

    @staticmethod
    def _event_time(event: Mapping[str, Any]) -> float | None:
        try:
            value = float(event.get("input_dispatch_monotonic_s"))
        except (TypeError, ValueError, OverflowError):
            return None
        return value if math.isfinite(value) else None


def spatial_relation(source: Mapping[str, Any], target: Mapping[str, Any], *,
                     horizontal_tolerance_px: float = 8.0,
                     vertical_tolerance_px: float = 8.0) -> SpatialRelation:
    """Compare tracked entities without relying on game-specific coordinates."""
    source_position = source.get("position", source.get("viewport_position", source.get("centroid")))
    target_position = target.get("position", target.get("viewport_position", target.get("centroid")))
    if (not isinstance(source_position, (list, tuple)) or len(source_position) != 2 or
            not isinstance(target_position, (list, tuple)) or len(target_position) != 2):
        raise ValueError("spatial relation requires two finite 2D positions")
    sx, sy = map(float, source_position)
    tx, ty = map(float, target_position)
    if not all(math.isfinite(value) for value in (sx, sy, tx, ty,
            horizontal_tolerance_px, vertical_tolerance_px)):
        raise ValueError("spatial relation coordinates and tolerances must be finite")
    dx, dy = tx - sx, ty - sy
    horizontal = "left" if dx < -horizontal_tolerance_px else "right" if dx > horizontal_tolerance_px else "aligned-x"
    vertical = "up" if dy < -vertical_tolerance_px else "down" if dy > vertical_tolerance_px else "aligned-y"
    direction = vertical if horizontal == "aligned-x" else horizontal if vertical == "aligned-y" else f"{vertical}-{horizontal}"
    sv = source.get("velocity", (0.0, 0.0))
    tv = target.get("velocity", (0.0, 0.0))
    if not isinstance(sv, (list, tuple)) or len(sv) != 2 or not isinstance(tv, (list, tuple)) or len(tv) != 2:
        raise ValueError("spatial relation velocities must be 2D vectors")
    relative_velocity = (float(tv[0]) - float(sv[0]), float(tv[1]) - float(sv[1]))
    if not all(math.isfinite(value) for value in relative_velocity):
        raise ValueError("spatial relation velocities must be finite")
    confidence = min(float(source.get("confidence", 1.0)), float(target.get("confidence", 1.0)))
    if not math.isfinite(confidence):
        raise ValueError("spatial relation confidence must be finite")
    return SpatialRelation(source.get("track_id"), target.get("track_id"),
        (dx, dy), math.hypot(dx, dy), direction, relative_velocity,
        abs(dx) <= horizontal_tolerance_px, abs(dy) <= vertical_tolerance_px,
        max(0.0, min(1.0, confidence)),
        str(source.get("source_observation_id") or target.get("source_observation_id") or "") or None)


@dataclass(frozen=True, slots=True)
class MotionParameters:
    """Bounded, observation-derived motion parameters for short simulations."""
    max_speed_px_s: float = 160.0
    acceleration_px_s2: float = 500.0
    inertia_s: float = .25
    response_delay_s: float = 0.0

    def __post_init__(self):
        if (not all(math.isfinite(float(value)) for value in (
                self.max_speed_px_s, self.acceleration_px_s2,
                self.inertia_s, self.response_delay_s)) or
                self.max_speed_px_s <= 0 or self.acceleration_px_s2 <= 0 or
                self.inertia_s < 0 or self.response_delay_s < 0):
            raise ValueError("motion parameters must be finite and nonnegative, with positive speed and acceleration")


def simulate_motion_sequence(position: tuple[float, float],
                             velocity: tuple[float, float],
                             sequence: Iterable[tuple[float, float]], *,
                             model: MotionParameters, step_s: float = .2,
                             bounds: tuple[float, float, float, float] | None = None
                             ) -> tuple[tuple[float, float], ...]:
    """Simulate a short sequence with delay, acceleration and inertial response."""
    if not math.isfinite(step_s) or step_s <= 0:
        raise ValueError("step_s must be finite and positive")
    x, y = map(float, position)
    vx, vy = map(float, velocity)
    trajectory = []
    elapsed = 0.0
    for command in sequence:
        cx, cy = map(float, command)
        magnitude = math.hypot(cx, cy)
        if magnitude > 1.0:
            cx, cy = cx / magnitude, cy / magnitude
        if elapsed + step_s <= model.response_delay_s:
            desired_x, desired_y = vx, vy
        else:
            desired_x, desired_y = cx * model.max_speed_px_s, cy * model.max_speed_px_s
        blend = (1.0 if model.inertia_s <= 0 else
                 1.0 - math.exp(-step_s / model.inertia_s))
        dvx, dvy = (desired_x - vx) * blend, (desired_y - vy) * blend
        delta_speed = math.hypot(dvx, dvy)
        max_delta = model.acceleration_px_s2 * step_s
        if delta_speed > max_delta:
            dvx, dvy = dvx * max_delta / delta_speed, dvy * max_delta / delta_speed
        vx, vy = vx + dvx, vy + dvy
        x, y = x + vx * step_s, y + vy * step_s
        if bounds is not None:
            left, top, right, bottom = bounds
            clipped_x, clipped_y = min(right, max(left, x)), min(bottom, max(top, y))
            if clipped_x != x:
                vx = 0.0
            if clipped_y != y:
                vy = 0.0
            x, y = clipped_x, clipped_y
        trajectory.append((x, y))
        elapsed += step_s
    return tuple(trajectory)


def plan_short_horizon(position: tuple[float, float], velocity: tuple[float, float],
                       target: tuple[float, float] | None,
                       threats: Iterable[tuple[tuple[float, float], tuple[float, float]]], *,
                       controls: Mapping[str, str], model: MotionParameters,
                       horizon_s: float = .6, step_s: float = .2,
                       collision_radius_px: float = 24.0,
                       bounds: tuple[float, float, float, float] | None = None,
                       max_sequences: int = 256) -> dict[str, Any] | None:
    """Rank bounded alternative movement sequences by progress and predicted risk."""
    if not math.isfinite(horizon_s) or horizon_s <= 0 or not math.isfinite(step_s) or step_s <= 0:
        return None
    steps = max(1, min(4, int(math.ceil(horizon_s / step_s))))
    vectors = (("", (0.0, 0.0)), ("left", (-1.0, 0.0)),
               ("right", (1.0, 0.0)), ("up", (0.0, -1.0)),
               ("down", (0.0, 1.0)))
    choices = [(name, vector) for name, vector in vectors
               if not name or name in controls]
    threat_rows = [(tuple(map(float, pos)), tuple(map(float, vel)))
                   for pos, vel in threats]
    best = None
    evaluated = 0
    evaluated_first_actions: list[str] = []
    evaluation_limit = max(1, int(max_sequences))
    # Allocate the search budget evenly across first actions. A plain prefix of
    # itertools.product is biased toward the first lexical direction and can
    # omit right/down alternatives entirely at the default budget.
    per_first_action = max(1, math.ceil(evaluation_limit / len(choices)))
    for first_choice in choices:
        suffixes = itertools.product(choices, repeat=steps - 1)
        first_action_evaluated = 0
        for suffix in suffixes:
            if evaluated >= evaluation_limit or first_action_evaluated >= per_first_action:
                break
            sequence = (first_choice, *suffix)
            evaluated += 1
            first_action_evaluated += 1
            if first_action_evaluated == 1:
                evaluated_first_actions.append(first_choice[0] or "wait")
            trajectory = simulate_motion_sequence(position, velocity,
                (row[1] for row in sequence), model=model, step_s=step_s, bounds=bounds)
            final = trajectory[-1]
            progress = math.dist(position, target) - math.dist(final, target) if target else 0.0
            risk = 0.0
            minimum_distance = math.inf
            for index, point in enumerate(trajectory, start=1):
                future_s = index * step_s
                for threat_pos, threat_vel in threat_rows:
                    future_threat = (threat_pos[0] + threat_vel[0] * future_s,
                                     threat_pos[1] + threat_vel[1] * future_s)
                    distance = math.dist(point, future_threat)
                    minimum_distance = min(minimum_distance, distance)
                    if distance < collision_radius_px:
                        risk += (collision_radius_px - distance) ** 2
                    risk += collision_radius_px / max(collision_radius_px, distance)
            movement = sum(math.dist(a, b) for a, b in zip((position, *trajectory[:-1]), trajectory))
            score = (math.dist(final, target) if target else 0.0) + risk * 4.0 + movement * .015
            signature = tuple(row[0] for row in sequence)
            # When simulations otherwise tie, prefer acting toward the target
            # now over a sequence that begins with a no-op.
            candidate = (score, int(not signature[0]), signature, trajectory,
                         progress, minimum_distance)
            if best is None or candidate[:3] < best[:3]:
                best = candidate
    if best is None:
        return None
    _, _, signature, trajectory, progress, min_distance = best
    first = signature[0]
    keys = [controls[first]] if first else []
    action = ({"action": "press_key", "key": keys[0], "duration": min(.2, step_s)}
              if len(keys) == 1 else {"action": "wait", "duration": min(.2, step_s)})
    return {"action": action, "direction": first or "wait",
            "trajectory": trajectory, "predicted_progress_px": progress,
            "minimum_threat_distance_px": min_distance,
            "evaluated_sequences": evaluated,
            "first_action_options": evaluated_first_actions}


@dataclass(frozen=True, slots=True)
class SpatialEntity:
    track_id: str
    semantic_role: str
    viewport_position: tuple[float, float]
    world_position: tuple[float, float]
    velocity: tuple[float, float]
    acceleration: tuple[float, float]
    direction: tuple[float, float]
    predicted_positions: tuple[tuple[float, float], ...]
    confidence: float
    freshness_s: float
    source_observation_id: str
    source_timestamp_s: float
    provenance: str = "visual_tracker+phase_compensation"
    input_response_delay_s: float | None = None
    input_response_consistency: float = 0.0
    previous_position: tuple[float, float] | None = None
    estimated_speed_px_s: float = 0.0
    estimated_acceleration_px_s2: float = 0.0
    estimated_inertia_s: float | None = None
    tracking_uncertainty_px: float = 0.0

    def predicted_position(self, horizon_s: float) -> tuple[float, float]:
        horizon = max(0.0, float(horizon_s))
        return (self.world_position[0] + self.velocity[0] * horizon +
                .5 * self.acceleration[0] * horizon * horizon,
                self.world_position[1] + self.velocity[1] * horizon +
                .5 * self.acceleration[1] * horizon * horizon)


@dataclass(frozen=True, slots=True)
class SpatialSnapshot:
    episode_id: str
    scene_id: str | None
    observation_id: str
    timestamp_s: float
    camera_motion: tuple[float, float]
    camera_confidence: float
    entities: Mapping[str, SpatialEntity]
    player_track_id: str | None
    player_identity_confidence: float
    player_identity_provenance: str
    scene_changed: bool
    processing_ms: float
    camera_following: bool = False
    camera_follow_confidence: float = 0.0
    identity_diagnostics: Mapping[str, Any] = field(default_factory=dict)

    def player_claim_valid(self, track_id: str, *, minimum_confidence: float = .6) -> bool:
        current = self.entities.get(track_id)
        return (current is not None and current.freshness_s <= .6 and
                self.player_track_id == track_id and
                self.player_identity_confidence >= minimum_confidence)


def capability_evidence(snapshot: SpatialSnapshot, *,
                        navigation_suggestion: Mapping[str, Any] | None = None,
                        movement_cost_samples: Mapping[str, int] | None = None) -> dict[str, Any]:
    """Return compact, trace-safe evidence that spatial outputs were produced."""
    entities = tuple(snapshot.entities.values())
    player = snapshot.entities.get(snapshot.player_track_id) if snapshot.player_track_id else None
    player_position_available = bool(
        player is not None and snapshot.player_identity_confidence >= .6 and
        player.freshness_s <= .6 and
        all(math.isfinite(float(value)) for value in player.viewport_position))
    moving = tuple(entity for entity in entities
                   if entity.previous_position is not None and
                   math.hypot(*entity.velocity) > 1e-6 and entity.predicted_positions)
    return {
        "kinematic_entity_count": sum(entity.previous_position is not None for entity in entities),
        "predicted_entity_count": len(moving),
        "prediction_action_count": 0,
        "camera_estimate_available": snapshot.camera_confidence >= .15,
        "camera_following": snapshot.camera_following,
        "camera_follow_confidence": snapshot.camera_follow_confidence,
        "motion_profile_count": sum(entity.estimated_speed_px_s > 0 or
            entity.estimated_inertia_s is not None for entity in entities),
        "navigation_suggestion_available": bool(navigation_suggestion),
        "navigation_target_track_id": (navigation_suggestion or {}).get("target_track_id"),
        "navigation_target_role": (navigation_suggestion or {}).get("target_role"),
        "navigation_exploration_step": bool((navigation_suggestion or {}).get("exploration_step")),
        "navigation_direction": (navigation_suggestion or {}).get("direction"),
        "navigation_path": [list(cell) for cell in
            (navigation_suggestion or {}).get("path", ())[:32]],
        "navigation_semantic_target_count": sum(entity.semantic_role in
            {"objective", "resource", "target"} for entity in entities),
        "navigation_path_cells": len((navigation_suggestion or {}).get("path", ())),
        "movement_cost_sample_count": sum(max(0, int(count))
                                           for count in (movement_cost_samples or {}).values()),
        "player_position_available": player_position_available,
        "player_position": player.viewport_position if player_position_available else None,
        "player_position_freshness_s": player.freshness_s if player_position_available else None,
        "player_position_source_observation_id": (
            player.source_observation_id if player_position_available else None),
        "player_identity_provenance": snapshot.player_identity_provenance,
    }


def _gray_array(image: Any) -> Any:
    if hasattr(image, "rgb_image"):
        image = image.rgb_image()
    elif hasattr(image, "grayscale_image"):
        image = image.grayscale_image()
    if not isinstance(image, Image.Image):
        raise TypeError("spatial frame must be a PIL image or VisualFrame")
    gray = image.convert("L")
    if np is not None:
        array = np.asarray(gray, dtype=np.float32)
        if cv2 is not None:
            scale = min(1.0, 320.0 / gray.width, 240.0 / gray.height)
            size = (max(1, round(gray.width * scale)), max(1, round(gray.height * scale)))
            return cv2.resize(array, size, interpolation=cv2.INTER_AREA)
        if max(gray.size) > 320:
            gray.thumbnail((320, 240), Image.Resampling.BILINEAR)
            array = np.asarray(gray, dtype=np.float32)
        return array
    return gray


def estimate_camera_motion(previous: Any, current: Any, *,
                           static_mask: Any | None = None) -> CameraEstimate:
    """Estimate apparent scene displacement, masking static screen overlays.

    The phase-correlation peak is accepted only when it also improves direct
    image alignment, avoiding false camera estimates from a few moving sprites.
    """
    try:
        first, second = _gray_array(previous), _gray_array(current)
        if isinstance(first, Image.Image):
            if first.size != second.size:
                second = second.resize(first.size, Image.Resampling.BILINEAR)
            diff = ImageChops.difference(first, second)
            change = sum(ImageStat.Stat(diff).mean) / 255.0
            if change < .002:
                return CameraEstimate((0.0, 0.0), 1.0, "identical_frames")
            # Without FFT support, a conservative exhaustive translation search.
            best = (0.0, 0.0, -1.0)
            for dy in range(-12, 13):
                for dx in range(-12, 13):
                    shifted = ImageChops.offset(second, -dx, -dy)
                    score = ImageStat.Stat(ImageChops.difference(first, shifted)).rms[0]
                    if score < best[2] or best[2] < 0:
                        best = (float(dx), float(dy), float(score))
            confidence = max(0.0, min(1.0, 1.0 - best[2] / 96.0))
            return CameraEstimate((best[0], best[1]), confidence, "bounded_pixel_search")
        if first.shape != second.shape:
            return CameraEstimate()
        height, width = first.shape[:2]
        window = cv2.createHanningWindow((width, height), cv2.CV_32F) if cv2 is not None else None
        if cv2 is not None:
            valid = np.ones((height, width), dtype=bool)
            if static_mask is not None:
                if isinstance(static_mask, Image.Image):
                    raw_mask = static_mask
                else:
                    raw_values = np.asarray(static_mask)
                    if raw_values.dtype == np.bool_ or (raw_values.size and raw_values.max() <= 1):
                        raw_values = raw_values.astype(np.uint8) * 255
                    raw_mask = Image.fromarray(raw_values.astype(np.uint8))
                mask = np.asarray(raw_mask.convert("L").resize((width, height),
                    Image.Resampling.NEAREST)) >= 128
                if mask.shape == valid.shape and .05 <= float(mask.mean()) <= 1.0:
                    valid = mask
            if valid.mean() < .05:
                return CameraEstimate()
            first = first.copy(); second = second.copy()
            fill = float(np.mean(first[valid]))
            first[~valid] = fill; second[~valid] = fill
            (dx, dy), response = cv2.phaseCorrelate(first, second, window)
            transform = np.array([[1.0, 0.0, -float(dx)],
                                  [0.0, 1.0, -float(dy)]], dtype=np.float32)
            aligned = cv2.warpAffine(second, transform, (width, height),
                flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=fill)
            aligned_valid = cv2.warpAffine(valid.astype(np.uint8), transform,
                (width, height), flags=cv2.INTER_NEAREST,
                borderMode=cv2.BORDER_CONSTANT, borderValue=0).astype(bool)
            compare = valid & aligned_valid
            if int(compare.sum()) < max(16, int(.05 * valid.size)):
                return CameraEstimate()
            baseline_error = float(np.mean(np.abs(first[compare] - second[compare])))
            aligned_error = float(np.mean(np.abs(first[compare] - aligned[compare])))
            improvement = ((baseline_error - aligned_error) / baseline_error
                           if baseline_error > 1e-6 else 0.0)
            zero_shift = math.hypot(float(dx), float(dy)) <= .5
            changed_fraction = float(np.mean(
                np.abs(first[compare] - second[compare]) > 12.0))
            if (zero_shift and float(response) >= .15 and
                    float(np.std(first[valid])) >= 4.0 and changed_fraction <= .10):
                # A well-localized phase peak at the origin is positive evidence
                # for a stationary camera even when moving sprites prevent the
                # aligned image from improving over the zero-shift baseline.
                return CameraEstimate((0.0, 0.0),
                    max(.15, min(1.0, float(response))),
                    "opencv_phase_correlation+stationary_alignment")
            if improvement < .05:
                return CameraEstimate((0.0, 0.0), 0.0, "alignment_not_confirmed")
            original_size = (getattr(previous, "original_size", None) or
                             (previous.size if isinstance(previous, Image.Image) else (width, height)))
            scale_x = original_size[0] / width
            scale_y = original_size[1] / height
            return CameraEstimate((float(dx * scale_x), float(dy * scale_y)),
                                  max(0.0, min(1.0, float(response) * min(1.0, improvement * 2))),
                                  "opencv_phase_correlation+alignment")
        # FFT phase correlation fallback.
        f1, f2 = np.fft.fft2(first), np.fft.fft2(second)
        cross = f1 * np.conj(f2)
        cross /= np.maximum(np.abs(cross), 1e-9)
        corr = np.abs(np.fft.ifft2(cross))
        peak_y, peak_x = np.unravel_index(np.argmax(corr), corr.shape)
        dx = float(peak_x if peak_x <= width // 2 else peak_x - width)
        dy = float(peak_y if peak_y <= height // 2 else peak_y - height)
        confidence = float(corr[peak_y, peak_x] / max(float(corr.mean()), 1e-9))
        return CameraEstimate((dx, dy), max(0.0, min(1.0, confidence / 10.0)), "numpy_phase_correlation")
    except (AttributeError, TypeError, ValueError, OSError):
        return CameraEstimate()


def _key_vector(action: Mapping[str, Any]) -> tuple[float, float] | None:
    keys: list[str] = []
    for value in (action.get("keys"), action.get("key"), action.get("key_name")):
        if isinstance(value, str):
            keys.append(value.casefold())
        elif isinstance(value, (tuple, list)):
            keys.extend(str(item).casefold() for item in value)
    if not keys:
        return None
    normalized = {key.rsplit(".", 1)[-1].replace("arrow", "") for key in keys}
    x = float(bool(normalized & {"right", "d"})) - float(bool(normalized & {"left", "a"}))
    y = float(bool(normalized & {"down", "s"})) - float(bool(normalized & {"up", "w"}))
    norm = math.hypot(x, y)
    return (x / norm, y / norm) if norm else None


def _event_action(event: Mapping[str, Any]) -> Mapping[str, Any]:
    action = event.get("action")
    if isinstance(action, Mapping):
        return action
    return event


def infer_visual_grid_cell_size(image: Any, *, minimum_px: int = 8,
                                maximum_px: int = 96) -> tuple[int | None, float]:
    """Infer repeated tile spacing from two-axis image-edge periodicity."""
    if np is None:
        return None, 0.0
    try:
        gray = _gray_array(image)
        if not isinstance(gray, np.ndarray) or min(gray.shape[:2]) < minimum_px * 3:
            return None, 0.0
        edge_x = np.mean(np.abs(np.diff(gray, axis=1)), axis=0)
        edge_y = np.mean(np.abs(np.diff(gray, axis=0)), axis=1)

        def period(signal):
            signal = signal.astype(np.float64)
            signal -= signal.mean()
            norm = float(np.dot(signal, signal))
            if norm <= 1e-6:
                return None, 0.0
            scores = {}
            for lag in range(minimum_px, min(maximum_px, len(signal) // 3) + 1):
                left, right = signal[:-lag], signal[lag:]
                denom = math.sqrt(float(np.dot(left, left) * np.dot(right, right)))
                scores[lag] = float(np.dot(left, right) / denom) if denom > 1e-9 else 0.0
            if not scores:
                return None, 0.0
            peak = max(scores.values())
            if peak < .35:
                return None, max(0.0, peak)
            # Choose the shortest strong period instead of a multiple of the
            # actual tile width, which also tends to score well.
            chosen = min(lag for lag, score in scores.items() if score >= peak * .88)
            return chosen, peak

        px, cx = period(edge_x); py, cy = period(edge_y)
        if px is None or py is None or abs(px-py) > max(2, .18 * max(px, py)):
            return None, min(cx, cy)
        source_size = (getattr(image, "original_size", None) or
            (image.size if isinstance(image, Image.Image) else (gray.shape[1], gray.shape[0])))
        scale = math.sqrt((source_size[0] / gray.shape[1]) *
                          (source_size[1] / gray.shape[0]))
        return round((px + py) * .5 * scale), min(cx, cy)
    except (AttributeError, TypeError, ValueError):
        return None, 0.0


class SpatialWorldModel:
    """Bounded spatial tracks and input-grounded player identity for one episode."""

    def __init__(self, *, prediction_horizons_s: Iterable[float] = (.2, .5, 1.0),
                 max_identity_gap_s: float = 3.0,
                 minimum_identity_observations: int = 2,
                 camera_static_masking: bool = False,
                 reconstruct_visual_grid: bool = False,
                 smooth_motion: bool = False,
                 max_input_response_delay_s: float = .8):
        self.prediction_horizons_s = tuple(max(0.0, float(x)) for x in prediction_horizons_s)
        self.max_identity_gap_s = max_identity_gap_s
        self.minimum_identity_observations = max(1, int(minimum_identity_observations))
        self.camera_static_masking = bool(camera_static_masking)
        self.reconstruct_visual_grid = bool(reconstruct_visual_grid)
        self.smooth_motion = bool(smooth_motion)
        self.max_input_response_delay_s = max(.1, float(max_input_response_delay_s))
        self.episode_id: str | None = None
        self.scene_id: str | None = None
        self._previous_image: Any | None = None
        self._camera_previous_gray: Any | None = None
        self._camera_static_since: Any | None = None
        self._previous_timestamp: float | None = None
        self._previous_positions: dict[str, tuple[tuple[float, float], tuple[float, float], float]] = {}
        self._camera_offset = (0.0, 0.0)
        self._identity_scores: dict[str, float] = {}
        self._identity_observations: dict[str, int] = {}
        self._identity_delays: dict[str, list[float]] = {}
        self._semantic_identity_confidence: dict[str, float] = {}
        self._track_appearances: dict[str, Any] = {}
        self._track_semantics: dict[str, str] = {}
        self._pending_semantic_player_claims: list[dict[str, Any]] = []
        self._input_history: list[dict[str, Any]] = []
        self._player_track_id: str | None = None
        self._player_last_seen_s: float | None = None
        self._latest_snapshot: SpatialSnapshot | None = None
        self.last_grid: dict[str, Any] = {"width": 0, "height": 0, "occupancy": {}, "resource_costs": {}}
        self.movement_costs: dict[str, float] = {}
        self.movement_cost_samples: dict[str, int] = {}
        self._visited_cells: set[tuple[int, int]] = set()
        # Retain visited cell extents as world-space rectangles. Reprojecting
        # rectangles supports both camera motion and changed grid cell sizes.
        self._visited_world_regions: list[tuple[float, float, float, float]] = []
        self.frontier_outcomes: dict[tuple[int, int], dict[str, int]] = {}
        self._last_frontier_world_target: tuple[float, float] | None = None
        self._held_input_vector: tuple[float, float] = (0.0, 0.0)
        self._motion_profiles: dict[str, dict[str, Any]] = {}
        self._camera_follow_history: deque[float] = deque(maxlen=16)
        self.camera_follow_confidence = 0.0
        self.camera_following = False

    def reset(self, *, episode_id: str | None = None) -> None:
        self.__init__(prediction_horizons_s=self.prediction_horizons_s,
                      max_identity_gap_s=self.max_identity_gap_s,
                      minimum_identity_observations=self.minimum_identity_observations,
                      camera_static_masking=self.camera_static_masking,
                      reconstruct_visual_grid=self.reconstruct_visual_grid,
                      smooth_motion=self.smooth_motion,
                      max_input_response_delay_s=self.max_input_response_delay_s)
        self.episode_id = episode_id

    def observe_semantic_player(self, track_id: str, confidence: float,
                                timestamp_s: float, *, episode_id: str,
                                scene_id: str | None,
                                observation_id: str,
                                provenance: str = "validated_visual_semantics") -> None:
        """Queue a source-grounded player claim for a fresh matching track.

        The claim is not applied until ``update_frame`` sees the same track in
        the same episode and scene, with the source observation and timestamp
        still applicable. This lets semantic evidence bootstrap motion identity
        without allowing delayed model responses to label a changed scene.
        """
        score = float(confidence)
        captured = float(timestamp_s)
        if (not track_id or not episode_id or not observation_id or
                not math.isfinite(score) or not 0 <= score <= 1 or
                not math.isfinite(captured)):
            raise ValueError("semantic player claim requires valid identity, confidence and provenance")
        self._pending_semantic_player_claims.append({
            "track_id": str(track_id), "confidence": score,
            "timestamp_s": captured, "episode_id": str(episode_id),
            "scene_id": scene_id, "observation_id": str(observation_id),
            "provenance": str(provenance)[:120],
        })
        del self._pending_semantic_player_claims[:-32]

    @staticmethod
    def _appearance_compatible(first: Any, second: Any) -> bool:
        if first is None or second is None:
            return False
        if isinstance(first, str) or isinstance(second, str):
            return str(first).strip().casefold() == str(second).strip().casefold()
        try:
            a, b = tuple(float(value) for value in first), tuple(float(value) for value in second)
        except (TypeError, ValueError):
            return False
        return (len(a) == len(b) and bool(a) and
                all(math.isfinite(value) for value in (*a, *b)) and
                sum(abs(left - right) for left, right in zip(a, b)) / len(a) <= 28.0)

    def _reassociate_tracks(self, rows: list[Mapping[str, Any]], timestamp: float) -> list[dict[str, str]]:
        """Transfer history only for one-to-one, appearance-supported ID changes."""
        accepted: list[dict[str, str]] = []
        present = {str(row.get("track_id")) for row in rows if row.get("track_id") is not None}
        old_ids = [track_id for track_id, prior in self._previous_positions.items()
                   if track_id not in present and 0 < timestamp - prior[2] <= self.max_identity_gap_s]
        new_rows = [row for row in rows if row.get("track_id") is not None and
                    str(row["track_id"]) not in self._previous_positions]
        candidates: list[tuple[float, str, str]] = []
        for row in new_rows:
            new_id = str(row["track_id"])
            try:
                x, y = map(float, row.get("centroid", row.get("position")))
            except (TypeError, ValueError):
                continue
            new_role = str(row.get("semantic_role", "unknown")).casefold()
            new_appearance = row.get("appearance_signature", row.get("appearance", row.get("mean_rgb")))
            for old_id in old_ids:
                prior = self._previous_positions[old_id]
                dt = timestamp - prior[2]
                old_role = self._track_semantics.get(old_id, "unknown")
                roles_match = (old_role == new_role or old_role in {"unknown", "player", "avatar"}
                    and new_role in {"unknown", "player", "avatar"})
                if not roles_match or not self._appearance_compatible(
                        self._track_appearances.get(old_id), new_appearance):
                    continue
                speed = math.hypot(*prior[1])
                predicted = (prior[0][0] + prior[1][0] * dt,
                             prior[0][1] + prior[1][1] * dt)
                distance = math.dist(predicted, (x - self._camera_offset[0], y - self._camera_offset[1]))
                if distance <= min(80.0, max(12.0, speed * dt + 16.0)):
                    candidates.append((distance, old_id, new_id))
        # Similar-looking objects can make appearance-and-distance matching
        # ambiguous. When the prior player identity is already confirmed,
        # use a fresh directional input response to disambiguate its one-to-many
        # reassociation without relaxing the appearance or motion gates.
        player_id = self._player_track_id
        if player_id in old_ids:
            semantic_confidence = self._semantic_identity_confidence.get(player_id, 0.0)
            score = self._identity_scores.get(player_id, 0.0)
            other_score = max((value for track_id, value in self._identity_scores.items()
                               if track_id != player_id), default=0.0)
            motion_confidence = (max(0.0, min(1.0,
                (.5 + .5 * (score - other_score) / max(abs(score), 1.0)) *
                min(1.0, self._identity_observations.get(player_id, 0) /
                    float(self.minimum_identity_observations)))) if score > 0 else 0.0)
            identity_confidence = semantic_confidence + (1.0 - semantic_confidence) * motion_confidence
            player_edges = [edge for edge in candidates if edge[1] == player_id]
            if identity_confidence >= .6 and len(player_edges) > 1:
                prior = self._previous_positions[player_id]
                directional = []
                for distance, old_id, new_id in player_edges:
                    row = next(item for item in new_rows if str(item.get("track_id")) == new_id)
                    try:
                        x, y = map(float, row.get("centroid", row.get("position")))
                    except (TypeError, ValueError):
                        continue
                    displacement = (x - self._camera_offset[0] - prior[0][0],
                                    y - self._camera_offset[1] - prior[0][1])
                    magnitude = math.hypot(*displacement)
                    if magnitude < 1.0:
                        continue
                    alignments = []
                    for event in self._input_history:
                        dispatched = event.get("input_dispatch_monotonic_s")
                        if dispatched is None or not timestamp - self.max_input_response_delay_s <= float(dispatched) <= timestamp:
                            continue
                        command = _key_vector(_event_action(event))
                        if command is None:
                            continue
                        alignment = (displacement[0] * command[0] +
                                     displacement[1] * command[1]) / magnitude
                        delay = max(0.0, timestamp - float(dispatched))
                        weight = math.exp(-delay / max(.05,
                            self.max_input_response_delay_s * .35))
                        alignments.append((alignment, weight))
                    if alignments:
                        support = sum(value * weight for value, weight in alignments) / max(
                            sum(weight for _, weight in alignments), 1e-9)
                        directional.append((support, distance, old_id, new_id))
                directional.sort(key=lambda row: (-row[0], row[1], row[3]))
                if (len(directional) > 1 and directional[0][0] >= .75 and
                        directional[0][0] - directional[1][0] >= .2):
                    selected_id = directional[0][3]
                    candidates = [edge for edge in candidates
                        if edge[1] != player_id or edge[2] == selected_id]
        old_degree: dict[str, int] = {}
        new_degree: dict[str, int] = {}
        for _, old_id, new_id in candidates:
            old_degree[old_id] = old_degree.get(old_id, 0) + 1
            new_degree[new_id] = new_degree.get(new_id, 0) + 1
        for _, old_id, new_id in sorted(candidates):
            if old_degree[old_id] != 1 or new_degree[new_id] != 1:
                continue
            self._previous_positions[new_id] = self._previous_positions.pop(old_id)
            for mapping in (self._motion_profiles, self._identity_scores,
                            self._identity_observations, self._identity_delays,
                            self._semantic_identity_confidence, self._track_appearances,
                            self._track_semantics):
                if old_id in mapping:
                    mapping[new_id] = mapping.pop(old_id)
            if self._player_track_id == old_id:
                self._player_track_id = new_id
            accepted.append({"from_track_id": old_id, "to_track_id": new_id})
        return accepted

    def update_frame(self, image: Any, *, observation_id: str, episode_id: str,
                     scene_id: str | None, timestamp_s: float,
                     entities: Iterable[Mapping[str, Any]] = (),
                     input_events: Iterable[Mapping[str, Any]] = (),
                     held_state: Mapping[str, Any] | None = None) -> SpatialSnapshot:
        from time import perf_counter
        started = perf_counter()
        timestamp = float(timestamp_s)
        if (self._latest_snapshot is not None and
                self._latest_snapshot.observation_id == observation_id and
                self._latest_snapshot.episode_id == episode_id):
            return self._latest_snapshot
        new_episode = self.episode_id not in (None, episode_id)
        changed = new_episode or (
            self.scene_id is not None and scene_id is not None and self.scene_id != scene_id)
        if changed:
            self._previous_image = None
            self._camera_previous_gray = None
            self._camera_static_since = None
            self._previous_timestamp = None
            self._previous_positions.clear()
            self._camera_offset = (0.0, 0.0)
            self._identity_scores.clear()
            self._identity_observations.clear()
            self._identity_delays.clear()
            self._semantic_identity_confidence.clear()
            self._track_appearances.clear()
            self._track_semantics.clear()
            self._pending_semantic_player_claims = [claim for claim in
                self._pending_semantic_player_claims
                if claim.get("episode_id") == episode_id and claim.get("scene_id") == scene_id]
            self._motion_profiles.clear()
            self._camera_follow_history.clear()
            self.camera_follow_confidence = 0.0
            self.camera_following = False
            self._input_history.clear()
            self._player_track_id = None
            self._player_last_seen_s = None
            self._visited_cells.clear()
            self._visited_world_regions.clear()
            self.frontier_outcomes.clear()
            self._last_frontier_world_target = None
            self._held_input_vector = (0.0, 0.0)
            self.last_grid = {"width": 0, "height": 0, "occupancy": {}, "resource_costs": {}}
        if new_episode:
            self.movement_costs.clear()
            self.movement_cost_samples.clear()
        self.episode_id, self.scene_id = episode_id, scene_id
        camera_mask = None
        current_gray = _gray_array(image) if self.camera_static_masking else None
        if self.camera_static_masking and np is not None and isinstance(current_gray, np.ndarray):
            if (self._camera_previous_gray is None or
                    self._camera_previous_gray.shape != current_gray.shape):
                self._camera_static_since = np.full(current_gray.shape, timestamp, dtype=np.float32)
            else:
                stable = np.abs(current_gray - self._camera_previous_gray) <= 12.0
                self._camera_static_since[~stable] = timestamp
                camera_mask = (timestamp - self._camera_static_since) >= .5
            self._camera_previous_gray = current_gray.copy()
        camera = (estimate_camera_motion(self._previous_image, image, static_mask=camera_mask)
                  if self._previous_image is not None else CameraEstimate())
        if camera.confidence >= .15:
            self._camera_offset = (self._camera_offset[0] + camera.displacement[0],
                                   self._camera_offset[1] + camera.displacement[1])
        dt = (timestamp - self._previous_timestamp
              if self._previous_timestamp is not None else 0.0)
        entity_rows: dict[str, SpatialEntity] = {}
        current_positions: dict[str, tuple[tuple[float, float], tuple[float, float]]] = {}
        dispatch_rows = [event for event in input_events
            if isinstance(event, Mapping) and event.get("input_dispatch_monotonic_s") is not None and
            _key_vector(_event_action(event)) is not None]
        for event in dispatch_rows:
            event_key = (event.get("event_id"), event.get("execution_id"),
                         event.get("action_index"), event.get("input_dispatch_monotonic_s"))
            if not any((item.get("event_id"), item.get("execution_id"), item.get("action_index"),
                        item.get("input_dispatch_monotonic_s")) == event_key for item in self._input_history):
                self._input_history.append(dict(event))
        del self._input_history[:-64]
        held_keys = (held_state or {}).get("keys", ()) if isinstance(held_state, Mapping) else ()
        current_held_vector = _key_vector({"keys": held_keys}) or (0.0, 0.0)
        held_transition = current_held_vector != self._held_input_vector
        current_input_vector = (_key_vector(_event_action(dispatch_rows[-1]))
                                if dispatch_rows else current_held_vector)
        if (camera.confidence >= .15 and math.hypot(*camera.displacement) >= 1.0 and
                current_input_vector is not None):
            camera_norm = math.hypot(*camera.displacement)
            alignment = -(camera.displacement[0] * current_input_vector[0] +
                          camera.displacement[1] * current_input_vector[1]) / camera_norm
            self._camera_follow_history.append(max(-1.0, min(1.0, alignment)))
        self.camera_follow_confidence = (max(0.0, sum(self._camera_follow_history) /
            len(self._camera_follow_history)) if len(self._camera_follow_history) >= 3 else 0.0)
        self.camera_following = (len(self._camera_follow_history) >= 3 and
                                 self.camera_follow_confidence >= .65)
        identity_correlations: dict[str, list[float]] = {}
        identity_delays: dict[str, list[float]] = {}
        candidate_samples: list[dict[str, Any]] = []
        raw_entities = [row for row in entities if isinstance(row, Mapping)]
        reassociations = self._reassociate_tracks(raw_entities, timestamp)
        entities_by_id = {str(row.get("track_id")): row for row in raw_entities
                          if row.get("track_id") is not None}
        validated_claim_ids: set[str] = set()
        semantic_claim_diagnostics: dict[str, Any] = {
            "accepted_count": 0, "rejected_count": 0, "rejected_reasons": {},
            "accepted_track_ids": [], "rejected_samples": []}
        for claim in self._pending_semantic_player_claims:
            track_id = str(claim["track_id"])
            row = entities_by_id.get(track_id)
            age = timestamp - float(claim["timestamp_s"])
            row_source = (row.get("source_observation_id") or row.get("observation_id")
                          if row is not None else None)
            reject_reason = None
            if claim["episode_id"] != episode_id:
                reject_reason = "episode_mismatch"
            elif claim.get("scene_id") != scene_id:
                reject_reason = "scene_mismatch"
            elif not 0 <= age <= .6:
                reject_reason = "stale_or_future_claim"
            elif row is None:
                reject_reason = "track_not_present"
            elif not (claim["observation_id"] == observation_id or
                      claim["observation_id"] == row_source):
                reject_reason = "source_observation_mismatch"
            if reject_reason is None:
                self._semantic_identity_confidence[track_id] = max(
                    self._semantic_identity_confidence.get(track_id, 0.0),
                    float(claim["confidence"]))
                validated_claim_ids.add(track_id)
                if track_id not in semantic_claim_diagnostics["accepted_track_ids"]:
                    semantic_claim_diagnostics["accepted_count"] += 1
                    semantic_claim_diagnostics["accepted_track_ids"].append(track_id)
            else:
                semantic_claim_diagnostics["rejected_count"] += 1
                reasons = semantic_claim_diagnostics["rejected_reasons"]
                reasons[reject_reason] = reasons.get(reject_reason, 0) + 1
                if len(semantic_claim_diagnostics["rejected_samples"]) < 4:
                    semantic_claim_diagnostics["rejected_samples"].append({
                        "track_id": track_id, "reason": reject_reason,
                        "source_observation_id": claim.get("observation_id"),
                        "age_s": round(age, 3)})
        self._pending_semantic_player_claims = [claim for claim in
            self._pending_semantic_player_claims
            if 0 <= timestamp - float(claim["timestamp_s"]) <= .6 and
            claim["episode_id"] == episode_id and claim.get("scene_id") == scene_id and
            str(claim["track_id"]) not in validated_claim_ids]
        for raw in raw_entities:
            if not isinstance(raw, Mapping) or raw.get("track_id") is None:
                continue
            try:
                track_id = str(raw["track_id"])
                x, y = map(float, raw.get("centroid", raw.get("position")))
                confidence = float(raw.get("confidence", .5))
                captured_at = float(raw.get("captured_at_monotonic_s", timestamp))
                tracking_uncertainty = float(raw.get("tracking_uncertainty_px",
                    (1.0 - max(0.0, min(1.0, confidence))) * 16.0))
            except (TypeError, ValueError):
                continue
            if not all(math.isfinite(value) for value in
                    (x, y, confidence, captured_at, tracking_uncertainty)):
                continue
            semantic_role = str(raw.get("semantic_role", "unknown")).casefold()
            appearance = raw.get("appearance_signature", raw.get("appearance", raw.get("mean_rgb")))
            if (semantic_role in {"player", "avatar"} and confidence >= .7 and
                    0 <= timestamp - captured_at <= .6):
                if track_id not in semantic_claim_diagnostics["accepted_track_ids"]:
                    semantic_claim_diagnostics["accepted_count"] += 1
                    semantic_claim_diagnostics["accepted_track_ids"].append(track_id)
            self._track_semantics[track_id] = semantic_role
            if appearance is not None:
                self._track_appearances[track_id] = appearance
            if (semantic_role in {"player", "avatar"} and confidence >= .7 and
                    0 <= timestamp - captured_at <= .6):
                self._semantic_identity_confidence[track_id] = max(
                    self._semantic_identity_confidence.get(track_id, 0.0), confidence)
            world = (x - self._camera_offset[0], y - self._camera_offset[1])
            prior = self._previous_positions.get(track_id)
            track_dt = timestamp - prior[2] if prior else 0.0
            if prior and track_dt > 0 and not changed:
                previous_world, previous_velocity, _ = prior
                measured_velocity = ((world[0] - previous_world[0]) / track_dt,
                                     (world[1] - previous_world[1]) / track_dt)
                velocity = (tuple(.6 * old + .4 * new for old, new in
                            zip(previous_velocity, measured_velocity)) if self.smooth_motion
                            else measured_velocity)
                measured_acceleration = ((velocity[0] - previous_velocity[0]) / track_dt,
                                         (velocity[1] - previous_velocity[1]) / track_dt)
                previous_profile = self._motion_profiles.get(track_id, {})
                previous_acceleration = previous_profile.get("acceleration", measured_acceleration)
                acceleration = (tuple(.6 * old + .4 * new for old, new in
                               zip(previous_acceleration, measured_acceleration))
                               if self.smooth_motion else measured_acceleration)
            else:
                velocity = acceleration = (0.0, 0.0)
            speed = math.hypot(*velocity)
            profile = self._motion_profiles.setdefault(track_id, {
                "speed_samples": [], "acceleration": (0.0, 0.0),
                "speed_px_s": 0.0, "inertia_s": None, "sample_count": 0})
            if prior and track_dt > 0:
                speed_samples = profile["speed_samples"]
                speed_samples.append(math.hypot(*measured_velocity))
                del speed_samples[:-32]
                recent_speeds = speed_samples[-8:]
                profile["speed_px_s"] = sum(recent_speeds) / len(recent_speeds)
                profile["acceleration"] = acceleration
                profile["sample_count"] += 1
                if (held_transition and self._held_input_vector != (0.0, 0.0) and
                        current_held_vector == (0.0, 0.0) and math.hypot(*prior[1]) > speed > 0):
                    ratio = min(.999, max(.01, speed / math.hypot(*prior[1])))
                    inertia = min(2.0, max(.02, -track_dt / math.log(ratio)))
                    old_inertia = profile.get("inertia_s")
                    profile["inertia_s"] = inertia if old_inertia is None else .7 * old_inertia + .3 * inertia
            profile["speed_px_s"] = max(float(profile.get("speed_px_s", 0.0)), speed)
            direction = (velocity[0] / speed, velocity[1] / speed) if speed > 1e-6 else (0.0, 0.0)
            delays = self._identity_delays.get(track_id, ())
            delay = sum(delays[-4:]) / len(delays[-4:]) if delays else None
            delay_consistency = (1.0 / (1.0 + max(delays[-4:]) - min(delays[-4:]))
                                 if len(delays) >= 2 else (0.5 if delays else 0.0))
            entity_rows[track_id] = SpatialEntity(track_id, str(raw.get("semantic_role", "unknown")),
                (x, y), world, velocity, acceleration, direction,
                tuple((world[0] + velocity[0] * horizon,
                       world[1] + velocity[1] * horizon) for horizon in self.prediction_horizons_s),
                max(0.0, min(1.0, confidence)), max(0.0, timestamp - captured_at),
                str(raw.get("source_observation_id") or raw.get("observation_id") or observation_id),
                captured_at,
                str(raw.get("spatial_provenance") or raw.get("detector_revision") or
                    "visual_tracker+phase_compensation"),
                input_response_delay_s=delay, input_response_consistency=delay_consistency,
                previous_position=prior[0] if prior else None,
                estimated_speed_px_s=float(profile.get("speed_px_s", speed)),
                estimated_acceleration_px_s2=math.hypot(*acceleration),
                estimated_inertia_s=profile.get("inertia_s"),
                tracking_uncertainty_px=max(0.0, tracking_uncertainty))
            current_positions[track_id] = (world, velocity, timestamp)
            causal_dispatches = ([event for event in self._input_history
                if prior and timestamp - self.max_input_response_delay_s <=
                    float(event.get("input_dispatch_monotonic_s", -math.inf)) <= timestamp]
                if prior else [])
            if (semantic_role not in {"unknown", "player", "avatar"}):
                # Input-motion coincidence can identify a moving collectible or
                # autonomous threat as the controlled entity. Keep their motion
                # tracks, but never let known non-player semantics participate
                # in player identity scoring.
                self._identity_scores.pop(track_id, None)
                self._identity_observations.pop(track_id, None)
                self._identity_delays.pop(track_id, None)
                self._semantic_identity_confidence.pop(track_id, None)
            if (semantic_role in {"unknown", "player", "avatar"} and prior and
                    track_dt > 0 and (causal_dispatches or held_transition)):
                observed = (world[0] - prior[0][0], world[1] - prior[0][1])
                observed_norm = math.hypot(*observed)
                commands = [(_key_vector(_event_action(event)), event)
                            for event in causal_dispatches]
                commands = [(command, event) for command, event in commands if command is not None]
                if (held_transition and current_held_vector != (0.0, 0.0) and
                        not any(command == current_held_vector for command, _ in commands)):
                    commands.append((current_held_vector, {}))
                if observed_norm >= 1.0:
                    weighted_correlations: list[tuple[float, float]] = []
                    for command, event in commands:
                        alignment = (observed[0] * command[0] + observed[1] * command[1]) / observed_norm
                        if event.get("input_dispatch_timestamp_uncertain"):
                            alignment *= .8
                        event_time = float(event.get("input_dispatch_monotonic_s", prior[2]))
                        delay = max(0.0, timestamp - event_time)
                        identity_delays.setdefault(track_id, []).append(delay)
                        # Later directional changes are stronger evidence, but
                        # older dispatches in the configured response window
                        # remain plausible. A decaying weight avoids both the
                        # former 30ms cliff and an unweighted average that can
                        # cancel the action most likely to have caused motion.
                        weight = math.exp(-delay / max(.05,
                            self.max_input_response_delay_s * .35))
                        weighted_correlations.append((alignment, weight))
                        raw_alignment = alignment
                        if raw_alignment >= .5:
                            direction = {(1.0, 0.0): "right", (-1.0, 0.0): "left",
                                         (0.0, -1.0): "up", (0.0, 1.0): "down"}.get(command)
                            if direction:
                                self.record_movement_cost(direction,
                                    elapsed_s=max(.05, timestamp - event_time),
                                    distance_px=observed_norm)
                    if weighted_correlations:
                        total_weight = sum(weight for _, weight in weighted_correlations)
                        correlation = (sum(value * weight for value, weight in weighted_correlations) /
                                       max(total_weight, 1e-9))
                        identity_correlations.setdefault(track_id, []).append(correlation)
                        candidate_samples.append({
                            "track_id": track_id, "semantic_role": semantic_role,
                            "source_observation_id": (raw.get("source_observation_id") or
                                raw.get("observation_id") or observation_id),
                            "prior_position_available": True,
                            "displacement_px": round(observed_norm, 3),
                            "input_dispatch_ids": [event.get("event_id") or
                                event.get("execution_id") for _, event in commands
                                if event.get("event_id") or event.get("execution_id")][:4],
                            "input_motion_correlation": round(correlation, 4),
                            "identity_observations": self._identity_observations.get(track_id, 0) + 1,
                            "semantic_confidence": round(self._semantic_identity_confidence.get(
                                track_id, 0.0), 4)})
                elif held_transition and current_held_vector == (0.0, 0.0):
                    prior_speed = math.hypot(*prior[1])
                    if prior_speed >= 4.0 and observed_norm / max(track_dt, 1e-3) <= prior_speed * .45:
                        identity_correlations.setdefault(track_id, []).append(.7)
                        identity_delays.setdefault(track_id, []).append(track_dt)
                        candidate_samples.append({
                            "track_id": track_id, "semantic_role": semantic_role,
                            "source_observation_id": (raw.get("source_observation_id") or
                                raw.get("observation_id") or observation_id),
                            "prior_position_available": True,
                            "displacement_px": round(observed_norm, 3),
                            "input_dispatch_ids": [], "input_motion_correlation": .7,
                            "identity_observations": self._identity_observations.get(track_id, 0) + 1,
                            "semantic_confidence": round(self._semantic_identity_confidence.get(
                                track_id, 0.0), 4),
                            "evidence": "held_input_release_deceleration"})
            if (semantic_role in {"unknown", "player", "avatar"} and
                    not any(item.get("track_id") == track_id for item in candidate_samples)):
                candidate_samples.append({
                    "track_id": track_id, "semantic_role": semantic_role,
                    "source_observation_id": (raw.get("source_observation_id") or
                        raw.get("observation_id") or observation_id),
                    "prior_position_available": bool(prior),
                    "displacement_px": (round(math.dist((x, y), prior[0]), 3) if prior else None),
                    "input_dispatch_ids": [], "input_motion_correlation": None,
                    "identity_observations": self._identity_observations.get(track_id, 0),
                    "semantic_confidence": round(self._semantic_identity_confidence.get(
                        track_id, 0.0), 4),
                    "evidence": "stationary_or_no_causal_dispatch"})
        for track_id, correlations in identity_correlations.items():
            score = sum(correlations) / len(correlations)
            self._identity_scores[track_id] = self._identity_scores.get(track_id, 0.0) + score
            self._identity_observations[track_id] = self._identity_observations.get(track_id, 0) + 1
            delays = self._identity_delays.setdefault(track_id, [])
            delays.extend(identity_delays.get(track_id, ()))
            del delays[:-16]
            # Keep the current immutable entity record aligned with the evidence
            # accumulated on this observation rather than exposing the prior row.
            latest_delays = delays[-4:]
            entity = entity_rows.get(track_id)
            if entity is not None:
                entity_rows[track_id] = SpatialEntity(
                    entity.track_id, entity.semantic_role, entity.viewport_position,
                    entity.world_position, entity.velocity, entity.acceleration,
                    entity.direction, entity.predicted_positions, entity.confidence,
                    entity.freshness_s, entity.source_observation_id,
                    entity.source_timestamp_s, entity.provenance,
                    sum(latest_delays) / len(latest_delays) if latest_delays else None,
                    1.0 / (1.0 + max(latest_delays) - min(latest_delays))
                        if len(latest_delays) >= 2 else .5, entity.previous_position,
                    entity.estimated_speed_px_s, entity.estimated_acceleration_px_s2,
                    entity.estimated_inertia_s)
        # A semantic enrichment may change a previously unknown track into a
        # known resource, threat or other non-player. Clear that stale claim
        # immediately so navigation cannot continue from the wrong entity.
        if (self._player_track_id in entity_rows and
                entity_rows[self._player_track_id].semantic_role.casefold() not in
                {"unknown", "player", "avatar"}):
            self._player_track_id = None
            self._player_last_seen_s = None
        previous_snapshot = self._latest_snapshot
        identity_confidences: dict[str, float] = {}
        identity_ids = set(self._identity_scores) | set(self._semantic_identity_confidence)
        for track_id in identity_ids:
            score = self._identity_scores.get(track_id, 0.0)
            other_score = max((value for other_id, value in self._identity_scores.items()
                               if other_id != track_id), default=0.0)
            motion_confidence = (max(0.0, min(1.0,
                (.5 + .5 * (score - other_score) / max(abs(score), 1.0)) *
                min(1.0, self._identity_observations.get(track_id, 0) /
                    float(self.minimum_identity_observations)))) if score > 0 else 0.0)
            semantic_confidence = self._semantic_identity_confidence.get(track_id, 0.0)
            identity_confidences[track_id] = min(1.0,
                semantic_confidence + (1.0 - semantic_confidence) * motion_confidence)
        # Historical identity scores are useful for reassociation, but they do
        # not prove that a track still has a current position. Only consider
        # tracks present in this frame, plus the already identified player's
        # explicitly bounded occlusion prediction, when publishing a current
        # identity. This keeps the longer identity-retention window from
        # masquerading as fresh localization evidence.
        eligible_identity_ids = {
            track_id for track_id in identity_confidences
            if track_id in entity_rows and
            entity_rows[track_id].freshness_s <= .6 and
            entity_rows[track_id].semantic_role.casefold() in {"unknown", "player", "avatar"}
        }
        if (self._player_track_id and self._player_track_id not in entity_rows and
                not changed and previous_snapshot is not None and
                previous_snapshot.episode_id == episode_id and
                previous_snapshot.scene_id == scene_id and
                previous_snapshot.player_track_id == self._player_track_id):
            previous_player = previous_snapshot.entities.get(self._player_track_id)
            age = (timestamp - previous_player.source_timestamp_s
                   if previous_player is not None else float("inf"))
            if (previous_player is not None and age <= .6 and age >= 0 and
                    previous_player.semantic_role.casefold() in {"unknown", "player", "avatar"}):
                eligible_identity_ids.add(self._player_track_id)
        winner = max(eligible_identity_ids,
            key=identity_confidences.__getitem__, default=None)
        identity_confidence = identity_confidences.get(winner, 0.0) if winner else 0.0
        identity_retention = None
        prior_player_id = self._player_track_id
        prior_player_age = (timestamp - self._player_last_seen_s
            if self._player_last_seen_s is not None else float("inf"))
        prior_player_confidence = identity_confidences.get(prior_player_id, 0.0)
        if (previous_snapshot is not None and not changed and
                previous_snapshot.episode_id == episode_id and
                previous_snapshot.scene_id == scene_id and
                previous_snapshot.player_track_id == prior_player_id):
            prior_player_confidence = max(prior_player_confidence,
                previous_snapshot.player_identity_confidence)
        prior_identity_is_recent = bool(
            prior_player_id and prior_player_confidence >= .6 and
            0 <= prior_player_age <= self.max_identity_gap_s)
        winner_semantic_confidence = self._semantic_identity_confidence.get(winner, 0.0)
        winner_has_valid_semantic = bool(
            winner in entity_rows and winner_semantic_confidence >= .7 and
            entity_rows[winner].semantic_role.casefold() in {"player", "avatar"} and
            entity_rows[winner].freshness_s <= .6)
        if (winner and prior_identity_is_recent and winner != prior_player_id and
                not winner_has_valid_semantic and
                identity_confidence <= prior_player_confidence):
            identity_retention = {
                "retained_track_id": prior_player_id,
                "challenger_track_id": winner,
                "retained_confidence": round(prior_player_confidence, 4),
                "challenger_confidence": round(identity_confidence, 4),
                "reason": "weaker_candidate_than_recent_confirmed_identity",
            }
            winner = prior_player_id
            identity_confidence = prior_player_confidence
        if identity_confidences:
            best_confidence = max((identity_confidences[track_id]
                for track_id in eligible_identity_ids), default=0.0)
            tied = {track_id for track_id in eligible_identity_ids
                    if best_confidence - identity_confidences[track_id] <= .05}
            if len(tied) > 1:
                if self._player_track_id in tied:
                    winner = self._player_track_id
                    identity_confidence = identity_confidences[winner]
                else:
                    winner = None
                    identity_confidence = 0.0
        if winner and (winner in entity_rows or self._player_last_seen_s is None or
                       timestamp - self._player_last_seen_s <= self.max_identity_gap_s):
            self._player_track_id = winner
        if self._player_track_id in entity_rows:
            self._player_last_seen_s = timestamp
        elif self._player_last_seen_s is not None and timestamp - self._player_last_seen_s > self.max_identity_gap_s:
            self._player_track_id = None
        for sample in candidate_samples:
            track_id = str(sample["track_id"])
            sample["identity_observations"] = self._identity_observations.get(track_id, 0)
            sample["motion_identity_score"] = round(self._identity_scores.get(track_id, 0.0), 4)
            sample["identity_confidence"] = round(identity_confidences.get(track_id, 0.0), 4)
            sample["confirmed"] = bool(
                self._player_track_id == track_id and
                identity_confidences.get(track_id, 0.0) >= .6)
            sample["decision_reason"] = (
                "confirmed_semantic_or_motion_evidence" if sample["confirmed"] else
                "insufficient_repeated_motion_responses" if
                    self._identity_observations.get(track_id, 0) < self.minimum_identity_observations and
                    self._semantic_identity_confidence.get(track_id, 0.0) < .6 else
                "semantic_or_motion_evidence_below_threshold")
        if winner and identity_confidences.get(winner, 0.0) >= .6:
            confirmation_reason = (
                "validated_semantic_evidence" if
                self._semantic_identity_confidence.get(winner, 0.0) >= .6 else
                "confirmed_input_motion_correlation")
        elif len({key for key in eligible_identity_ids
                  if identity_confidences.get(key, 0.0) >= .6}) > 1:
            confirmation_reason = "conflicting_identity_candidates"
        elif any(sample.get("input_motion_correlation") is not None
                 for sample in candidate_samples):
            confirmation_reason = "insufficient_repeated_motion_responses"
        elif semantic_claim_diagnostics["rejected_count"]:
            confirmation_reason = "semantic_claim_rejected_or_stale"
        else:
            confirmation_reason = "no_validated_semantic_or_motion_evidence"
        identity_diagnostics = {
            "confirmed_track_id": (winner if winner and
                identity_confidences.get(winner, 0.0) >= .6 else None),
            "confirmation_reason": confirmation_reason,
            "identity_retention": identity_retention,
            "semantic_claims": semantic_claim_diagnostics,
            "reassociation": {"accepted": reassociations},
            "candidate_samples": sorted(candidate_samples, key=lambda sample: (
                sample.get("track_id") != self._player_track_id,
                -float(sample.get("semantic_confidence") or 0.0),
                -int(sample.get("identity_observations") or 0),
                -abs(float(sample.get("input_motion_correlation") or 0.0)),
                str(sample.get("track_id"))))[:6],
            "entity_role_counts": {
                role: sum(entity.semantic_role == role for entity in entity_rows.values())
                for role in sorted({entity.semantic_role for entity in entity_rows.values()})},
        }
        # Keep a confirmed player's last grounded position usable through a
        # short visual miss. The position remains tied to its original frame,
        # is explicitly marked as a bounded prediction, and expires before it
        # can become stale navigation evidence.
        player_id = self._player_track_id
        if (player_id and player_id not in entity_rows and not changed and
                previous_snapshot is not None and
                previous_snapshot.episode_id == episode_id and
                previous_snapshot.scene_id == scene_id and
                previous_snapshot.player_track_id == player_id):
            previous_player = previous_snapshot.entities.get(player_id)
            age = (timestamp - previous_player.source_timestamp_s
                   if previous_player is not None else float("inf"))
            if (previous_player is not None and
                    previous_player.semantic_role.casefold() in {"unknown", "player", "avatar"} and
                    0 <= age <= .6 and previous_player.freshness_s <= .6):
                world = previous_player.predicted_position(age)
                viewport = (world[0] + self._camera_offset[0],
                    world[1] + self._camera_offset[1])
                speed = math.hypot(*previous_player.velocity)
                entity_rows[player_id] = SpatialEntity(
                    previous_player.track_id, previous_player.semantic_role,
                    viewport, world, previous_player.velocity,
                    previous_player.acceleration, previous_player.direction,
                    tuple(previous_player.predicted_position(age + horizon)
                        for horizon in self.prediction_horizons_s),
                    previous_player.confidence, age,
                    previous_player.source_observation_id,
                    previous_player.source_timestamp_s,
                    previous_player.provenance + "+bounded_occlusion_prediction",
                    previous_player.input_response_delay_s,
                    previous_player.input_response_consistency,
                    previous_player.viewport_position,
                    speed, previous_player.estimated_acceleration_px_s2,
                    previous_player.estimated_inertia_s)
        reported_player_id = (self._player_track_id
            if self._player_track_id in entity_rows else None)
        reported_identity_confidence = (identity_confidence if reported_player_id else 0.0)
        player_provenance = (
            "semantic_visual+confirmed_input_motion_correlation"
            if reported_player_id and
                self._identity_scores.get(reported_player_id, 0.0) > 0 and
                self._semantic_identity_confidence.get(reported_player_id, 0.0) > 0 else
            "validated_semantic_player_identification"
            if reported_player_id and
                self._semantic_identity_confidence.get(reported_player_id, 0.0) > 0 else
            "confirmed_input_motion_correlation" if reported_player_id else
            "insufficient_input_motion_evidence")
        snapshot = SpatialSnapshot(episode_id, scene_id, observation_id, timestamp,
            camera.displacement, camera.confidence, entity_rows, reported_player_id,
            reported_identity_confidence, player_provenance,
            changed, (perf_counter() - started) * 1000.0,
            self.camera_following, self.camera_follow_confidence,
            identity_diagnostics)
        retained_positions = {key: value for key, value in self._previous_positions.items()
            if timestamp - value[2] <= self.max_identity_gap_s}
        retained_positions.update(current_positions)
        self._previous_positions = retained_positions
        self._previous_timestamp = timestamp
        self._previous_image = image
        self._held_input_vector = current_held_vector
        self._latest_snapshot = snapshot
        self._update_grid(entities, image)
        return snapshot

    def _update_grid(self, entities: Iterable[Mapping[str, Any]], image: Any,
                     *, cell_px: int = 32) -> None:
        if hasattr(image, "original_size"):
            width, height = image.original_size
        elif isinstance(image, Image.Image):
            width, height = image.size
        else:
            return
        inferred_cell, geometry_confidence = (infer_visual_grid_cell_size(image)
            if self.reconstruct_visual_grid else (None, 0.0))
        if inferred_cell is not None:
            cell_px = inferred_cell
        cols, rows = max(1, math.ceil(width / cell_px)), max(1, math.ceil(height / cell_px))
        occupancy: dict[tuple[int, int], str] = {}
        costs: dict[tuple[int, int], float] = {}
        resource_use: dict[tuple[int, int], dict[str, float]] = {}
        for entity in entities:
            try:
                role = str(entity.get("semantic_role", ""))
                x, y = map(float, entity.get("centroid", ()))
                if role in {"obstacle", "environment"}:
                    box = entity.get("bbox", entity.get("bounds"))
                    if isinstance(box, (tuple, list)) and len(box) == 4:
                        left, top, right, bottom = map(float, box)
                    else:
                        radius = max(0.0, float(entity.get("radius", 0.0) or 0.0))
                        left, top, right, bottom = x-radius, y-radius, x+radius, y+radius
                    x0, x1 = sorted((left, right)); y0, y1 = sorted((top, bottom))
                    for gx in range(max(0, int(x0 // cell_px)), min(cols - 1, int(x1 // cell_px)) + 1):
                        for gy in range(max(0, int(y0 // cell_px)), min(rows - 1, int(y1 // cell_px)) + 1):
                            occupancy[(gx, gy)] = "obstacle"
                    continue
                cell = (min(cols - 1, max(0, int(x // cell_px))),
                        min(rows - 1, max(0, int(y // cell_px))))
                if role in {"target", "threat", "player"}:
                    if occupancy.get(cell) != "obstacle":
                        occupancy[cell] = role
                elif role == "resource":
                    if occupancy.get(cell) != "obstacle":
                        occupancy[cell] = "resource"
                    costs[cell] = float(entity.get("movement_cost", 0.0))
                raw_use = entity.get("resource_use")
                if isinstance(raw_use, Mapping):
                    parsed = {str(name): float(amount) for name, amount in raw_use.items()
                              if isinstance(amount, (int, float)) and
                              not isinstance(amount, bool) and math.isfinite(float(amount)) and amount >= 0}
                    if parsed:
                        resource_use[cell] = parsed
            except (TypeError, ValueError):
                continue
        snapshot = self._latest_snapshot
        player = snapshot.entities.get(snapshot.player_track_id) if snapshot and snapshot.player_track_id else None
        if player is not None:
            px, py = player.viewport_position
            cell_x, cell_y = int(px // cell_px), int(py // cell_px)
            offset_x, offset_y = self._camera_offset
            region = (cell_x * cell_px - offset_x, cell_y * cell_px - offset_y,
                      (cell_x + 1) * cell_px - offset_x,
                      (cell_y + 1) * cell_px - offset_y)
            if not self._visited_world_regions or region != self._visited_world_regions[-1]:
                self._visited_world_regions.append(region)
                del self._visited_world_regions[:-8192]
        camera_offset = self._camera_offset
        if self._last_frontier_world_target is not None:
            target_cell = (int((self._last_frontier_world_target[0] + camera_offset[0]) // cell_px),
                           int((self._last_frontier_world_target[1] + camera_offset[1]) // cell_px))
            if occupancy.get(target_cell) == "obstacle":
                self.record_frontier_outcome(target_cell, success=False)
                self._last_frontier_world_target = None
        traversable: set[tuple[int, int]] = set()
        for left, top, right, bottom in self._visited_world_regions:
            x0 = int((left + camera_offset[0]) // cell_px)
            x1 = int((right + camera_offset[0] - 1e-6) // cell_px)
            y0 = int((top + camera_offset[1]) // cell_px)
            y1 = int((bottom + camera_offset[1] - 1e-6) // cell_px)
            traversable.update((x, y) for x in range(max(0, x0), min(cols - 1, x1) + 1)
                               for y in range(max(0, y0), min(rows - 1, y1) + 1))
        self._visited_cells = set(traversable)
        cell_status = {}
        for x in range(cols):
            for y in range(rows):
                cell = (x, y)
                cell_status[cell] = ("occupied" if occupancy.get(cell) == "obstacle" else
                    "traversable" if cell in traversable else "unknown")
        self.last_grid = {"width": cols, "height": rows, "cell_size_px": cell_px,
                          "occupancy": occupancy, "resource_costs": costs,
                          "resource_use": resource_use,
                          "traversable_cells": sorted(traversable), "cell_status": cell_status,
                          "unknown_cell_count": sum(status == "unknown" for status in cell_status.values()),
                          "geometry_confidence": geometry_confidence,
                          "geometry_provenance": ("visual_periodicity" if inferred_cell else
                              "default_unknown_grid"),
                          "source_observation_id": (self._latest_snapshot.observation_id
                              if self._latest_snapshot else None),
                          "confidence": .5 if occupancy else .0}

    def record_movement_cost(self, action_key: str, *, elapsed_s: float,
                             resource_delta: float | None = None,
                             distance_px: float = 0.0) -> None:
        """Learn relative movement cost only from observed execution outcomes."""
        if not action_key or elapsed_s <= 0 or not math.isfinite(elapsed_s):
            return
        tile_count = max(.25, max(0.0, float(distance_px)) / 32.0)
        cost = float(elapsed_s) / tile_count + max(0.0, -float(resource_delta or 0.0))
        prior = self.movement_costs.get(action_key)
        count = self.movement_cost_samples.get(action_key, 0)
        self.movement_costs[action_key] = cost if prior is None else (
            prior + (cost - prior) / min(8, count + 1))
        self.movement_cost_samples[action_key] = count + 1

    def record_frontier_outcome(self, cell: tuple[int, int], *, success: bool) -> None:
        """Record an observed frontier arrival or confirmed failed exploration."""
        key = tuple(map(int, cell))
        outcome = self.frontier_outcomes.setdefault(key, {"successes": 0, "failures": 0})
        outcome["successes" if success else "failures"] += 1

    def strategic_context(self, *, max_entities: int = 12) -> dict[str, Any]:
        snapshot = self._latest_snapshot
        if snapshot is None:
            return {"status": "unavailable"}
        entities = sorted(snapshot.entities.values(), key=lambda row: row.confidence, reverse=True)[:max_entities]
        return {"observation_id": snapshot.observation_id, "scene_id": snapshot.scene_id,
            "timestamp_s": snapshot.timestamp_s, "player_track_id": snapshot.player_track_id,
            "player_identity_confidence": snapshot.player_identity_confidence,
            "camera_following": snapshot.camera_following,
            "camera_follow_confidence": snapshot.camera_follow_confidence,
            "camera_displacement": snapshot.camera_motion,
            "camera_confidence": snapshot.camera_confidence,
            "entities": [{"track_id": row.track_id, "role": row.semantic_role,
                "viewport_position": row.viewport_position, "world_position": row.world_position,
                "velocity": row.velocity, "acceleration": row.acceleration,
                "predicted_positions": row.predicted_positions, "confidence": row.confidence,
                "input_response_delay_s": row.input_response_delay_s,
                "input_response_consistency": row.input_response_consistency,
                "estimated_speed_px_s": row.estimated_speed_px_s,
                "estimated_acceleration_px_s2": row.estimated_acceleration_px_s2,
                "estimated_inertia_s": row.estimated_inertia_s,
                "tracking_uncertainty_px": row.tracking_uncertainty_px,
                "source_observation_id": row.source_observation_id} for row in entities],
            "navigation_grid": self.last_grid, "movement_costs": dict(self.movement_costs),
            "movement_cost_samples": dict(self.movement_cost_samples),
            "frontier_outcomes": {str(key): dict(value)
                for key, value in self.frontier_outcomes.items()},
            "provenance": "agent_visible_screenshot_and_confirmed_inputs"}

    def navigation_suggestion(self, *, target_roles: tuple[str, ...] = ("objective", "resource", "target"),
                              cell_size_px: int | None = None,
                              resource_budgets: Mapping[str, float] | None = None,
                              directional_resource_use: Mapping[str, Mapping[str, float]] | None = None
                              ) -> dict[str, Any] | None:
        """Return the first grid direction toward the nearest visible useful target."""
        snapshot = self._latest_snapshot
        player_id = snapshot.player_track_id if snapshot else None
        player = snapshot.entities.get(player_id) if snapshot and player_id else None
        grid = self.last_grid
        if (player is None or snapshot.player_identity_confidence < .6 or
                not grid.get("width") or not target_roles):
            return None
        targets = [row for row in snapshot.entities.values()
                   if row.semantic_role in target_roles and row.track_id != player.track_id and
                   row.freshness_s <= .6 and row.confidence >= .5 and
                   row.source_timestamp_s <= snapshot.timestamp_s and
                   row.source_observation_id == snapshot.observation_id]
        if targets:
            self._last_frontier_world_target = None
        role_priority = {role: index for index, role in enumerate(target_roles)}
        cell_size = int(cell_size_px or grid.get("cell_size_px", 32))
        start = (int(player.viewport_position[0] // cell_size), int(player.viewport_position[1] // cell_size))
        reachable = []
        for target in targets:
            goal = (int(target.viewport_position[0] // cell_size),
                    int(target.viewport_position[1] // cell_size))
            path = find_grid_path(start, goal, width=int(grid["width"]), height=int(grid["height"]),
                occupancy=grid.get("occupancy"), resource_costs=grid.get("resource_costs"),
                direction_costs=self.movement_costs, resource_budgets=resource_budgets,
                directional_resource_use=directional_resource_use,
                resource_use=grid.get("resource_use"), cell_size_px=cell_size,
                allowed_cells=grid.get("traversable_cells"))
            if len(path) < 2:
                continue
            cost = self._route_cost(path, grid, self.movement_costs,
                directional_resource_use=directional_resource_use)
            role_penalty = role_priority.get(target.semantic_role, len(role_priority)) * cell_size
            rank = cost + role_penalty + (1.0 - target.confidence) * cell_size
            reachable.append((rank, target, path, cost))
        if not reachable:
            return self._frontier_navigation_suggestion(snapshot, player, grid,
                resource_budgets=resource_budgets,
                directional_resource_use=directional_resource_use)
        _, target, path, route_cost = min(reachable, key=lambda row: row[0])
        dx, dy = path[1][0] - path[0][0], path[1][1] - path[0][1]
        direction = {(1, 0): "right", (-1, 0): "left", (0, 1): "down", (0, -1): "up"}.get((dx, dy))
        return {"direction": direction, "path": path, "target_track_id": target.track_id,
                "target_role": target.semantic_role, "source_observation_id": snapshot.observation_id,
                "route_cost": route_cost,
                "directional_resource_use": dict(directional_resource_use or {}),
                "confidence": min(player.confidence, target.confidence,
                    max(0.0, min(1.0, snapshot.camera_confidence)))}

    @staticmethod
    def _route_cost(path: list[tuple[int, int]], grid: Mapping[str, Any],
                    direction_costs: Mapping[str, float], *,
                    directional_resource_use: Mapping[str, Mapping[str, float]] | None = None) -> float:
        cell_scale = max(1.0, float(grid.get("cell_size_px", 32))) / 32.0
        resource_costs = grid.get("resource_costs", {}) or {}
        directions = {(1, 0): "right", (-1, 0): "left",
                      (0, 1): "down", (0, -1): "up"}
        total = 0.0
        for first, second in zip(path, path[1:]):
            delta = (second[0] - first[0], second[1] - first[1])
            direction = directions.get(delta, "")
            total += float(direction_costs.get(direction, 1.0)) * cell_scale
            total += float(resource_costs.get(second, 0.0))
            total += sum(float(amount) for amount in
                (directional_resource_use or {}).get(direction, {}).values())
        return total

    def _frontier_navigation_suggestion(self, snapshot: SpatialSnapshot,
                                        player: SpatialEntity,
                                        grid: Mapping[str, Any], *,
                                        resource_budgets: Mapping[str, float] | None = None,
                                        directional_resource_use: Mapping[str, Mapping[str, float]] | None = None
                                        ) -> dict[str, Any] | None:
        """Suggest one unknown step after a route through confirmed traversable cells."""
        try:
            width, height = int(grid.get("width", 0)), int(grid.get("height", 0))
            cell_size = int(grid.get("cell_size_px", 0))
            geometry_confidence = float(grid.get("geometry_confidence", 0.0))
            traversable = {tuple(map(int, cell)) for cell in grid.get("traversable_cells", ())}
            blocked = {tuple(map(int, cell)) for cell, role in
                       (grid.get("occupancy", {}) or {}).items() if role == "obstacle"}
        except (TypeError, ValueError):
            return None
        if (width <= 0 or height <= 0 or cell_size <= 0 or
                geometry_confidence < .35 or not traversable):
            return None
        if self._last_frontier_world_target is not None:
            if math.dist(player.world_position, self._last_frontier_world_target) <= cell_size * .5:
                reached = (int((self._last_frontier_world_target[0] + self._camera_offset[0]) // cell_size),
                           int((self._last_frontier_world_target[1] + self._camera_offset[1]) // cell_size))
                self.record_frontier_outcome(reached, success=True)
                self._last_frontier_world_target = None
        start = (int(player.viewport_position[0] // cell_size),
                 int(player.viewport_position[1] // cell_size))
        if start not in traversable:
            return None
        start_path = {start: [start]}
        queue = deque([start])
        frontiers: list[tuple[float, tuple[int, int], list[tuple[int, int]]]] = []
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        while queue:
            current = queue.popleft()
            path = start_path[current]
            x, y = current
            for dx, dy in directions:
                neighbor = (x + dx, y + dy)
                if not (0 <= neighbor[0] < width and 0 <= neighbor[1] < height):
                    continue
                if neighbor in blocked:
                    continue
                if neighbor in traversable:
                    if neighbor not in start_path:
                        start_path[neighbor] = [*path, neighbor]
                        queue.append(neighbor)
                    continue
                candidate_path = [*path, neighbor]
                path_resource_use: dict[str, float] = {}
                directions_by_delta = {(1, 0): "right", (-1, 0): "left",
                    (0, 1): "down", (0, -1): "up"}
                feasible = True
                for first, second in zip(candidate_path, candidate_path[1:]):
                    direction = directions_by_delta[(second[0] - first[0], second[1] - first[1])]
                    for name, amount in (directional_resource_use or {}).get(direction, {}).items():
                        path_resource_use[name] = path_resource_use.get(name, 0.0) + float(amount)
                    for name, amount in (grid.get("resource_use", {}) or {}).get(second, {}).items():
                        path_resource_use[name] = path_resource_use.get(name, 0.0) + float(amount)
                if any(amount > float((resource_budgets or {}).get(name, math.inf))
                       for name, amount in path_resource_use.items()):
                    feasible = False
                if not feasible:
                    continue
                route_cost = self._route_cost(candidate_path, grid, self.movement_costs,
                    directional_resource_use=directional_resource_use)
                outcome = self.frontier_outcomes.get(neighbor, {})
                # Confirmed prior successes are useful exploration signals;
                # confirmed failures increase the route's cost for reconsideration.
                route_cost += max(0, int(outcome.get("failures", 0))) * cell_size
                route_cost -= min(3, max(0, int(outcome.get("successes", 0)))) * cell_size * .1
                frontiers.append((route_cost, neighbor, candidate_path))
        if not frontiers:
            return None
        _, target_cell, path = min(frontiers, key=lambda item: (item[0], item[1][1], item[1][0]))
        if len(path) < 2:
            return None
        dx, dy = path[1][0] - path[0][0], path[1][1] - path[0][1]
        direction = {(1, 0): "right", (-1, 0): "left",
                     (0, 1): "down", (0, -1): "up"}.get((dx, dy))
        if direction is None:
            return None
        if self._last_frontier_world_target is None:
            self._last_frontier_world_target = (target_cell[0] * cell_size + cell_size * .5 - self._camera_offset[0],
                target_cell[1] * cell_size + cell_size * .5 - self._camera_offset[1])
        return {"direction": direction, "path": path, "target_track_id": None,
                "target_role": "frontier", "exploration_step": True,
                "route_cost": self._route_cost(path, grid, self.movement_costs,
                    directional_resource_use=directional_resource_use),
                "directional_resource_use": dict(directional_resource_use or {}),
                "source_observation_id": snapshot.observation_id,
                "confidence": min(player.confidence, snapshot.player_identity_confidence,
                    geometry_confidence)}

    @staticmethod
    def select_temporal_context(frames: Iterable[Any], *, current_observation_id: str,
                                max_history: int = 2, include_difference: bool = True,
                                purpose: str = "strategic") -> tuple[dict[str, Any], ...]:
        """Select recent distinct frames and a bounded difference image descriptor."""
        rows = [frame for frame in frames if getattr(frame, "observation_id", None) != current_observation_id]
        rows = sorted(rows, key=lambda frame: float(getattr(frame, "captured_at_monotonic_s", 0.0)))[-max(0, max_history):]
        selected = []
        for frame in rows:
            selected.append({"observation_id": getattr(frame, "observation_id", None),
                "captured_at_monotonic_s": getattr(frame, "captured_at_monotonic_s", None),
                "screenshot_path": getattr(frame, "screenshot_path", None),
                "input_events": tuple(getattr(frame, "input_events", ()) or ()),
                "purpose": purpose, "provenance": "agent_observation"})
        if include_difference and len(rows) >= 1:
            selected[-1]["difference_from_current"] = True
        return tuple(selected)


@dataclass(frozen=True, slots=True)
class SpatialUpdateResult:
    """Immutable, source-grounded output of one background spatial update."""
    snapshot: SpatialSnapshot
    navigation: Mapping[str, Any] | None
    context: Mapping[str, Any]
    grid: Mapping[str, Any]
    movement_cost_samples: Mapping[str, int]
    elapsed_gameplay_s: float | None = None


class SpatialUpdateWorker:
    """Serialize expensive visual world-model updates away from agent.step().

    The worker retains at most one in-flight update and one replaceable latest
    frame. If it falls behind, it processes the newest image with the complete
    bounded dispatch history instead of building an unbounded frame queue.
    """

    def __init__(self, model: SpatialWorldModel):
        self.model = model
        self._executor = ThreadPoolExecutor(max_workers=1, thread_name_prefix="gca-spatial")
        self._future: Future[SpatialUpdateResult | None] | None = None
        self._pending: dict[str, Any] | None = None
        self._latest: SpatialUpdateResult | None = None
        self._generation = 0
        self._lock = threading.RLock()
        self._closed = False
        self.errors = 0
        self.last_error: str | None = None

    def reset(self, *, episode_id: str | None = None) -> None:
        # Episode activation is outside the 200 ms gameplay path. Drain the
        # prior episode before resetting the stateful model to prevent races.
        with self._lock:
            future = self._future
            self._pending = None
        if future is not None:
            try:
                future.result()
            except Exception:
                with self._lock:
                    self._harvest_locked()
        with self._lock:
            self._future = None
            self._latest = None
            self.model.reset(episode_id=episode_id)
            self._generation += 1

    def submit(self, image: Any, *, observation_id: str, episode_id: str,
               scene_id: str | None, timestamp_s: float,
               entities: Iterable[Mapping[str, Any]] = (),
               input_events: Iterable[Mapping[str, Any]] = (),
               semantic_player_claims: Iterable[Mapping[str, Any]] = (),
               held_state: Mapping[str, Any] | None = None,
               elapsed_gameplay_s: float | None = None,
               target_roles: tuple[str, ...] = ("objective", "resource", "target"),
               resource_budgets: Mapping[str, float] | None = None,
               directional_resource_use: Mapping[str, Mapping[str, float]] | None = None
               ) -> tuple[SpatialUpdateResult | None, int]:
        frame = image.copy() if isinstance(image, Image.Image) else image
        job = {"image": frame, "observation_id": observation_id,
            "episode_id": episode_id, "scene_id": scene_id,
            "timestamp_s": float(timestamp_s), "entities": tuple(dict(row) for row in entities),
            "input_events": tuple(dict(row) for row in input_events),
            "semantic_player_claims": tuple(dict(row) for row in semantic_player_claims),
            "held_state": dict(held_state or {}), "target_roles": tuple(target_roles),
            "resource_budgets": dict(resource_budgets or {}),
            "directional_resource_use": {str(direction):dict(costs)
                for direction, costs in (directional_resource_use or {}).items()},
            "elapsed_gameplay_s": elapsed_gameplay_s}
        with self._lock:
            if self._closed:
                return self._latest, self._generation
            self._harvest_locked()
            self._pending = job
            if self._future is None:
                self._launch_locked()
            return self._latest, self._generation

    def poll(self) -> tuple[SpatialUpdateResult | None, int]:
        with self._lock:
            self._harvest_locked()
            return self._latest, self._generation

    def _harvest_locked(self) -> None:
        future = self._future
        if future is None or not future.done():
            return
        try:
            result = future.result()
        except Exception as exc:
            self.errors += 1
            self.last_error = f"{type(exc).__name__}: {exc}"
            LOGGER.error("Background spatial update failed: %s", self.last_error, exc_info=True)
            result = None
        self._future = None
        if result is not None:
            self._latest = result
            self._generation += 1
        if self._pending is not None:
            self._launch_locked()

    def _launch_locked(self) -> None:
        job = self._pending
        if job is None or self._closed:
            return
        self._pending = None
        self._future = self._executor.submit(self._update, job)

    def _update(self, job: Mapping[str, Any]) -> SpatialUpdateResult:
        for claim in job.get("semantic_player_claims", ()):
            self.model.observe_semantic_player(**claim)
        snapshot = self.model.update_frame(job["image"],
            observation_id=job["observation_id"], episode_id=job["episode_id"],
            scene_id=job["scene_id"], timestamp_s=job["timestamp_s"],
            entities=job["entities"], input_events=job["input_events"],
            held_state=job["held_state"])
        navigation = self.model.navigation_suggestion(
            target_roles=job["target_roles"], resource_budgets=job["resource_budgets"],
            directional_resource_use=job["directional_resource_use"])
        return SpatialUpdateResult(snapshot=snapshot, navigation=navigation,
            context=self.model.strategic_context(), grid=copy.deepcopy(self.model.last_grid),
            movement_cost_samples=dict(self.model.movement_cost_samples),
            elapsed_gameplay_s=job.get("elapsed_gameplay_s"))

    def flush(self) -> SpatialUpdateResult | None:
        """Wait for bounded outstanding work at an episode boundary."""
        while True:
            with self._lock:
                future = self._future
                pending = self._pending is not None
            if future is None and not pending:
                return self.poll()[0]
            if future is not None:
                try:
                    future.result()
                except Exception:
                    with self._lock:
                        self._harvest_locked()
            self.poll()

    def close(self) -> None:
        with self._lock:
            self._closed = True
            self._pending = None
            future = self._future
        if future is not None:
            try:
                future.result()
            except Exception:
                with self._lock:
                    self._harvest_locked()
        self._executor.shutdown(wait=True, cancel_futures=True)


def estimate_interception(shooter: tuple[float, float], target: tuple[float, float],
                          target_velocity: tuple[float, float], speed: float) -> tuple[float, float] | None:
    """Return constant-velocity interception point, or None if unreachable."""
    if speed <= 0 or not all(math.isfinite(value) for value in (*shooter, *target, *target_velocity, speed)):
        return None
    rx, ry = target[0] - shooter[0], target[1] - shooter[1]
    vx, vy = target_velocity
    a = vx * vx + vy * vy - speed * speed
    b = 2.0 * (rx * vx + ry * vy)
    c = rx * rx + ry * ry
    if abs(a) < 1e-9:
        t = -c / b if abs(b) > 1e-9 else None
    else:
        disc = b * b - 4 * a * c
        if disc < 0:
            return None
        roots = [value for value in ((-b - math.sqrt(disc)) / (2 * a),
                                     (-b + math.sqrt(disc)) / (2 * a)) if value > 0]
        t = min(roots, default=None)
    return (target[0] + vx * t, target[1] + vy * t) if t is not None and t >= 0 else None


def estimate_time_to_collision(first: tuple[float, float], first_velocity: tuple[float, float],
                               second: tuple[float, float], second_velocity: tuple[float, float],
                               *, radius: float) -> float | None:
    """Solve closest approach for two constant-velocity circular agents."""
    px, py = second[0] - first[0], second[1] - first[1]
    vx, vy = second_velocity[0] - first_velocity[0], second_velocity[1] - first_velocity[1]
    vv = vx * vx + vy * vy
    c = px * px + py * py - radius * radius
    if c <= 0:
        return 0.0
    if vv <= 1e-12:
        return 0.0 if px * px + py * py <= radius * radius else None
    b = 2.0 * (px * vx + py * vy)
    discriminant = b * b - 4.0 * vv * c
    if discriminant < 0:
        return None
    first_contact = (-b - math.sqrt(discriminant)) / (2.0 * vv)
    return first_contact if first_contact >= 0 else None


def choose_evasion_direction(position: tuple[float, float], threat: tuple[float, float]) -> tuple[float, float]:
    dx, dy = position[0] - threat[0], position[1] - threat[1]
    length = math.hypot(dx, dy)
    return (dx / length, dy / length) if length else (1.0, 0.0)


def find_grid_path(start: tuple[int, int], goal: tuple[int, int], *, width: int, height: int,
                   occupancy: Mapping[tuple[int, int], str] | None = None,
                   resource_costs: Mapping[tuple[int, int], float] | None = None,
                   movement_cost: float = 1.0,
                   direction_costs: Mapping[str, float] | None = None,
                   directional_resource_use: Mapping[str, Mapping[str, float]] | None = None,
                   resource_budgets: Mapping[str, float] | None = None,
                   resource_use: Mapping[tuple[int, int], Mapping[str, float]] | None = None,
                   allowed_cells: Iterable[tuple[int, int]] | None = None,
                   cell_size_px: float = 32.0
                   ) -> list[tuple[int, int]]:
    """Four-neighbor A* over observed free cells with nonnegative terrain costs."""
    blocked = {cell for cell, kind in (occupancy or {}).items() if kind == "obstacle"}
    allowed = set(allowed_cells) if allowed_cells is not None else None
    costs = resource_costs or {}
    directional = direction_costs or {}
    if not math.isfinite(float(cell_size_px)) or cell_size_px <= 0:
        raise ValueError("cell_size_px must be finite and positive")
    cell_scale = float(cell_size_px) / 32.0
    minimum_step = min([movement_cost, *(float(value) for value in directional.values())]) * cell_scale
    minimum_step = max(0.0, minimum_step)
    if (width <= 0 or height <= 0 or start in blocked or goal in blocked or
            allowed is not None and (start not in allowed or goal not in allowed)):
        return []
    budgets = {str(key): float(value) for key, value in (resource_budgets or {}).items()}
    use_by_cell = resource_use or {}
    use_by_direction = directional_resource_use or {}
    if any(not math.isfinite(value) or value < 0 for value in budgets.values()):
        raise ValueError("resource budgets must be finite and nonnegative")
    if any(not math.isfinite(float(amount)) or float(amount) < 0
           for costs_at_cell in use_by_cell.values() for amount in costs_at_cell.values()):
        raise ValueError("resource use must be finite and nonnegative")
    if any(not math.isfinite(float(amount)) or float(amount) < 0
           for costs_at_direction in use_by_direction.values()
           for amount in costs_at_direction.values()):
        raise ValueError("directional resource use must be finite and nonnegative")
    initial_resources = tuple(budgets.get(key, math.inf) for key in sorted(budgets))
    start_state = (start, initial_resources)
    queue: list[tuple[float, float, tuple[int, int], tuple[float, ...]]] = [
        (0.0, 0.0, start, initial_resources)]
    came_from: dict[tuple[tuple[int, int], tuple[float, ...]],
                    tuple[tuple[int, int], tuple[float, ...]] | None] = {start_state: None}
    cost_to: dict[tuple[tuple[int, int], tuple[float, ...]], float] = {start_state: 0.0}
    resource_names = tuple(sorted(budgets))
    while queue:
        _, current_cost, current, remaining = heapq.heappop(queue)
        current_state = (current, remaining)
        if current == goal:
            path = []
            while current_state is not None:
                path.append(current_state[0])
                current_state = came_from[current_state]  # type: ignore[assignment]
            return list(reversed(path))
        if current_cost > cost_to.get((current, remaining), math.inf):
            continue
        x, y = current
        for nxt in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if not (0 <= nxt[0] < width and 0 <= nxt[1] < height) or nxt in blocked:
                continue
            if allowed is not None and nxt not in allowed:
                continue
            dx, dy = nxt[0] - x, nxt[1] - y
            direction = {(1, 0): "right", (-1, 0): "left",
                         (0, 1): "down", (0, -1): "up"}[(dx, dy)]
            spent = use_by_cell.get(nxt, {})
            delta = use_by_direction.get(direction, {})
            next_remaining = tuple(value - float(spent.get(name, 0.0)) -
                                   float(delta.get(name, 0.0))
                                   for name, value in zip(resource_names, remaining))
            if any(value < -1e-9 for value in next_remaining):
                continue
            next_remaining = tuple(max(0.0, value) for value in next_remaining)
            next_state = (nxt, next_remaining)
            step_cost = max(0.0, float(directional.get(direction, movement_cost)) * cell_scale +
                            float(costs.get(nxt, 0.0)) +
                            sum(float(amount) for name, amount in delta.items()
                                if name in budgets))
            candidate = current_cost + step_cost
            if candidate >= cost_to.get(next_state, math.inf):
                continue
            cost_to[next_state] = candidate
            came_from[next_state] = (current, remaining)
            heuristic = (abs(goal[0] - nxt[0]) + abs(goal[1] - nxt[1])) * minimum_step
            heapq.heappush(queue, (candidate + heuristic, candidate, nxt, next_remaining))
    return []


__all__ = ["CameraEstimate", "ResourceObservation", "ResourceLedger", "RouteProgressTracker",
    "merge_current_semantic_entities",
    "SpatialEntity", "SpatialSnapshot", "SpatialWorldModel",
    "MotionParameters", "simulate_motion_sequence", "plan_short_horizon",
    "estimate_camera_motion", "estimate_interception", "estimate_time_to_collision",
    "choose_evasion_direction", "find_grid_path"]
