"""Episode-local spatial estimation built only from public visual evidence.

The module intentionally accepts screenshots, tracked visual detections, and
confirmed physical input events. Evaluator scores and hidden game state are not
part of its API.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import heapq
import math
from typing import Any, Iterable, Mapping

from PIL import Image, ImageChops, ImageStat

try:  # Optional acceleration; the PIL path keeps the core portable.
    import cv2  # type: ignore
    import numpy as np  # type: ignore
except ImportError:  # pragma: no cover - exercised in minimal installs
    cv2 = np = None


@dataclass(frozen=True, slots=True)
class CameraEstimate:
    displacement: tuple[float, float] = (0.0, 0.0)
    confidence: float = 0.0
    method: str = "unavailable"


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
    moving = tuple(entity for entity in entities
                   if entity.previous_position is not None and
                   math.hypot(*entity.velocity) > 1e-6 and entity.predicted_positions)
    return {
        "kinematic_entity_count": sum(entity.previous_position is not None for entity in entities),
        "predicted_entity_count": len(moving),
        "prediction_action_count": 0,
        "camera_estimate_available": snapshot.camera_confidence >= .15,
        "navigation_suggestion_available": bool(navigation_suggestion),
        "navigation_target_track_id": (navigation_suggestion or {}).get("target_track_id"),
        "navigation_path_cells": len((navigation_suggestion or {}).get("path", ())),
        "movement_cost_sample_count": sum(max(0, int(count))
                                           for count in (movement_cost_samples or {}).values()),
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


def estimate_camera_motion(previous: Any, current: Any) -> CameraEstimate:
    """Estimate apparent global scene displacement in viewport pixels."""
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
            (dx, dy), response = cv2.phaseCorrelate(first, second, window)
            original_size = (getattr(previous, "original_size", None) or
                             (previous.size if isinstance(previous, Image.Image) else (width, height)))
            scale_x = original_size[0] / width
            scale_y = original_size[1] / height
            return CameraEstimate((float(dx * scale_x), float(dy * scale_y)),
                                  max(0.0, min(1.0, float(response))), "opencv_phase_correlation")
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


class SpatialWorldModel:
    """Bounded spatial tracks and input-grounded player identity for one episode."""

    def __init__(self, *, prediction_horizons_s: Iterable[float] = (.2, .5, 1.0),
                 max_identity_gap_s: float = 3.0):
        self.prediction_horizons_s = tuple(max(0.0, float(x)) for x in prediction_horizons_s)
        self.max_identity_gap_s = max_identity_gap_s
        self.episode_id: str | None = None
        self.scene_id: str | None = None
        self._previous_image: Any | None = None
        self._previous_timestamp: float | None = None
        self._previous_positions: dict[str, tuple[tuple[float, float], tuple[float, float], float]] = {}
        self._camera_offset = (0.0, 0.0)
        self._identity_scores: dict[str, float] = {}
        self._identity_observations: dict[str, int] = {}
        self._identity_delays: dict[str, list[float]] = {}
        self._input_history: list[dict[str, Any]] = []
        self._player_track_id: str | None = None
        self._player_last_seen_s: float | None = None
        self._latest_snapshot: SpatialSnapshot | None = None
        self.last_grid: dict[str, Any] = {"width": 0, "height": 0, "occupancy": {}, "resource_costs": {}}
        self.movement_costs: dict[str, float] = {}
        self.movement_cost_samples: dict[str, int] = {}
        self._visited_cells: set[tuple[int, int]] = set()

    def reset(self, *, episode_id: str | None = None) -> None:
        self.__init__(prediction_horizons_s=self.prediction_horizons_s,
                      max_identity_gap_s=self.max_identity_gap_s)
        self.episode_id = episode_id

    def update_frame(self, image: Any, *, observation_id: str, episode_id: str,
                     scene_id: str | None, timestamp_s: float,
                     entities: Iterable[Mapping[str, Any]] = (),
                     input_events: Iterable[Mapping[str, Any]] = ()) -> SpatialSnapshot:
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
            self._previous_timestamp = None
            self._previous_positions.clear()
            self._camera_offset = (0.0, 0.0)
            self._identity_scores.clear()
            self._identity_observations.clear()
            self._identity_delays.clear()
            self._input_history.clear()
            self._player_track_id = None
            self._player_last_seen_s = None
            self._visited_cells.clear()
            self.last_grid = {"width": 0, "height": 0, "occupancy": {}, "resource_costs": {}}
        if new_episode:
            self.movement_costs.clear()
            self.movement_cost_samples.clear()
        self.episode_id, self.scene_id = episode_id, scene_id
        camera = (estimate_camera_motion(self._previous_image, image)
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
        identity_correlations: dict[str, list[float]] = {}
        identity_delays: dict[str, list[float]] = {}
        for raw in entities:
            if not isinstance(raw, Mapping) or raw.get("track_id") is None:
                continue
            try:
                track_id = str(raw["track_id"])
                x, y = map(float, raw.get("centroid", raw.get("position")))
                confidence = float(raw.get("confidence", .5))
                captured_at = float(raw.get("captured_at_monotonic_s", timestamp))
            except (TypeError, ValueError):
                continue
            if not all(math.isfinite(value) for value in (x, y, confidence, captured_at)):
                continue
            world = (x - self._camera_offset[0], y - self._camera_offset[1])
            prior = self._previous_positions.get(track_id)
            track_dt = timestamp - prior[2] if prior else 0.0
            if prior and track_dt > 0 and not changed:
                previous_world, previous_velocity, _ = prior
                velocity = ((world[0] - previous_world[0]) / track_dt,
                            (world[1] - previous_world[1]) / track_dt)
                acceleration = ((velocity[0] - previous_velocity[0]) / track_dt,
                                (velocity[1] - previous_velocity[1]) / track_dt)
            else:
                velocity = acceleration = (0.0, 0.0)
            speed = math.hypot(*velocity)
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
                previous_position=prior[0] if prior else None)
            current_positions[track_id] = (world, velocity, timestamp)
            causal_dispatches = ([event for event in self._input_history
                if prior and prior[2] <= float(event.get("input_dispatch_monotonic_s", -math.inf)) <= timestamp]
                if prior else [])
            if prior and track_dt > 0 and causal_dispatches:
                observed = (world[0] - prior[0][0], world[1] - prior[0][1])
                observed_norm = math.hypot(*observed)
                if observed_norm >= 1.0:
                    for event in causal_dispatches:
                        event_time = float(event["input_dispatch_monotonic_s"])
                        command = _key_vector(_event_action(event))
                        if command:
                            alignment = (observed[0] * command[0] + observed[1] * command[1]) / observed_norm
                            raw_alignment = alignment
                            if event.get("input_dispatch_timestamp_uncertain"):
                                alignment *= .8
                            # Reward motion aligned with an actual dispatch, penalize contrary motion.
                            identity_correlations.setdefault(track_id, []).append(alignment)
                            identity_delays.setdefault(track_id, []).append(max(0.0, timestamp - event_time))
                            if raw_alignment >= .5:
                                direction = {(1.0, 0.0): "right", (-1.0, 0.0): "left",
                                             (0.0, -1.0): "up", (0.0, 1.0): "down"}.get(command)
                                if direction:
                                    self.record_movement_cost(direction,
                                        elapsed_s=max(.05, timestamp - event_time),
                                        distance_px=observed_norm)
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
                        if len(latest_delays) >= 2 else .5, entity.previous_position)
        winner = max(self._identity_scores, key=self._identity_scores.get, default=None)
        winner_score = self._identity_scores.get(winner, 0.0) if winner else 0.0
        other_score = max((score for key, score in self._identity_scores.items() if key != winner), default=0.0)
        identity_confidence = (max(0.0, min(1.0,
            (.5 + .5 * (winner_score - other_score) / max(abs(winner_score), 1.0)) *
            min(1.0, self._identity_observations.get(winner, 0) / 2.0)))
            if winner and winner_score > 0 else 0.0)
        if winner and (winner in entity_rows or self._player_last_seen_s is None or
                       timestamp - self._player_last_seen_s <= self.max_identity_gap_s):
            self._player_track_id = winner
        if self._player_track_id in entity_rows:
            self._player_last_seen_s = timestamp
        elif self._player_last_seen_s is not None and timestamp - self._player_last_seen_s > self.max_identity_gap_s:
            self._player_track_id = None
        snapshot = SpatialSnapshot(episode_id, scene_id, observation_id, timestamp,
            camera.displacement, camera.confidence, entity_rows, self._player_track_id,
            identity_confidence if self._player_track_id else 0.0,
            "confirmed_input_motion_correlation" if self._player_track_id else "insufficient_input_motion_evidence",
            changed, (perf_counter() - started) * 1000.0)
        retained_positions = {key: value for key, value in self._previous_positions.items()
            if timestamp - value[2] <= self.max_identity_gap_s}
        retained_positions.update(current_positions)
        self._previous_positions = retained_positions
        self._previous_timestamp = timestamp
        self._previous_image = image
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
        cols, rows = max(1, math.ceil(width / cell_px)), max(1, math.ceil(height / cell_px))
        occupancy: dict[tuple[int, int], str] = {}
        costs: dict[tuple[int, int], float] = {}
        for entity in entities:
            try:
                role = str(entity.get("semantic_role", ""))
                x, y = map(float, entity.get("centroid", ()))
                cell = (min(cols - 1, max(0, int(x // cell_px))),
                        min(rows - 1, max(0, int(y // cell_px))))
                if role in {"obstacle", "environment"}:
                    occupancy[cell] = "obstacle"
                elif role in {"target", "threat", "player"}:
                    occupancy[cell] = role
                elif role == "resource":
                    occupancy[cell] = "resource"
                    costs[cell] = float(entity.get("movement_cost", 0.0))
            except (TypeError, ValueError):
                continue
        snapshot = self._latest_snapshot
        player = snapshot.entities.get(snapshot.player_track_id) if snapshot and snapshot.player_track_id else None
        if player is not None:
            self._visited_cells.add((int(player.viewport_position[0] // cell_px),
                                     int(player.viewport_position[1] // cell_px)))
        self.last_grid = {"width": cols, "height": rows, "cell_size_px": cell_px,
                          "occupancy": occupancy, "resource_costs": costs,
                          "traversable_cells": sorted(self._visited_cells),
                          "unknown_cell_count": max(0, cols * rows - len(occupancy) - len(self._visited_cells)),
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

    def strategic_context(self, *, max_entities: int = 12) -> dict[str, Any]:
        snapshot = self._latest_snapshot
        if snapshot is None:
            return {"status": "unavailable"}
        entities = sorted(snapshot.entities.values(), key=lambda row: row.confidence, reverse=True)[:max_entities]
        return {"observation_id": snapshot.observation_id, "scene_id": snapshot.scene_id,
            "timestamp_s": snapshot.timestamp_s, "player_track_id": snapshot.player_track_id,
            "player_identity_confidence": snapshot.player_identity_confidence,
            "camera_displacement": snapshot.camera_motion,
            "camera_confidence": snapshot.camera_confidence,
            "entities": [{"track_id": row.track_id, "role": row.semantic_role,
                "viewport_position": row.viewport_position, "world_position": row.world_position,
                "velocity": row.velocity, "acceleration": row.acceleration,
                "predicted_positions": row.predicted_positions, "confidence": row.confidence,
                "input_response_delay_s": row.input_response_delay_s,
                "input_response_consistency": row.input_response_consistency,
                "source_observation_id": row.source_observation_id} for row in entities],
            "navigation_grid": self.last_grid, "movement_costs": dict(self.movement_costs),
            "movement_cost_samples": dict(self.movement_cost_samples),
            "provenance": "agent_visible_screenshot_and_confirmed_inputs"}

    def navigation_suggestion(self, *, target_roles: tuple[str, ...] = ("objective", "resource", "target"),
                              cell_size_px: int | None = None) -> dict[str, Any] | None:
        """Return the first grid direction toward the nearest visible useful target."""
        snapshot = self._latest_snapshot
        player_id = snapshot.player_track_id if snapshot else None
        player = snapshot.entities.get(player_id) if snapshot and player_id else None
        grid = self.last_grid
        if (player is None or snapshot.player_identity_confidence < .6 or
                not grid.get("width") or not target_roles):
            return None
        targets = [row for row in snapshot.entities.values()
                   if row.semantic_role in target_roles and row.track_id != player.track_id]
        if not targets:
            return None
        role_priority = {role: index for index, role in enumerate(target_roles)}
        target = min(targets, key=lambda row: (role_priority.get(row.semantic_role, len(role_priority)),
            math.dist(player.viewport_position, row.viewport_position)))
        cell_size = int(cell_size_px or grid.get("cell_size_px", 32))
        start = (int(player.viewport_position[0] // cell_size), int(player.viewport_position[1] // cell_size))
        goal = (int(target.viewport_position[0] // cell_size), int(target.viewport_position[1] // cell_size))
        path = find_grid_path(start, goal, width=int(grid["width"]), height=int(grid["height"]),
            occupancy=grid.get("occupancy"), resource_costs=grid.get("resource_costs"),
            direction_costs=self.movement_costs)
        if len(path) < 2:
            return None
        dx, dy = path[1][0] - path[0][0], path[1][1] - path[0][1]
        direction = {(1, 0): "right", (-1, 0): "left", (0, 1): "down", (0, -1): "up"}.get((dx, dy))
        return {"direction": direction, "path": path, "target_track_id": target.track_id,
                "target_role": target.semantic_role, "source_observation_id": snapshot.observation_id,
                "confidence": min(player.confidence, target.confidence,
                    snapshot.camera_confidence or 1.0)}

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
                   direction_costs: Mapping[str, float] | None = None) -> list[tuple[int, int]]:
    """Four-neighbor A* over observed free cells with nonnegative terrain costs."""
    blocked = {cell for cell, kind in (occupancy or {}).items() if kind == "obstacle"}
    costs = resource_costs or {}
    directional = direction_costs or {}
    minimum_step = min([movement_cost, *(float(value) for value in directional.values())])
    minimum_step = max(0.0, minimum_step)
    if width <= 0 or height <= 0 or start in blocked or goal in blocked:
        return []
    queue: list[tuple[float, float, tuple[int, int]]] = [(0.0, 0.0, start)]
    came_from: dict[tuple[int, int], tuple[int, int] | None] = {start: None}
    cost_to: dict[tuple[int, int], float] = {start: 0.0}
    while queue:
        _, current_cost, current = heapq.heappop(queue)
        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = came_from[current]  # type: ignore[assignment]
            return list(reversed(path))
        if current_cost > cost_to.get(current, math.inf):
            continue
        x, y = current
        for nxt in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if not (0 <= nxt[0] < width and 0 <= nxt[1] < height) or nxt in blocked:
                continue
            dx, dy = nxt[0] - x, nxt[1] - y
            direction = {(1, 0): "right", (-1, 0): "left",
                         (0, 1): "down", (0, -1): "up"}[(dx, dy)]
            step_cost = max(0.0, float(directional.get(direction, movement_cost)) +
                            float(costs.get(nxt, 0.0)))
            candidate = current_cost + step_cost
            if candidate >= cost_to.get(nxt, math.inf):
                continue
            cost_to[nxt] = candidate
            came_from[nxt] = current
            heuristic = (abs(goal[0] - nxt[0]) + abs(goal[1] - nxt[1])) * minimum_step
            heapq.heappush(queue, (candidate + heuristic, candidate, nxt))
    return []


__all__ = ["CameraEstimate", "SpatialEntity", "SpatialSnapshot", "SpatialWorldModel",
    "estimate_camera_motion", "estimate_interception", "estimate_time_to_collision",
    "choose_evasion_direction", "find_grid_path"]
