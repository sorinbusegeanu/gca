"""Episode-local visual entity descriptions and lightweight CPU tracking."""
from __future__ import annotations

from dataclasses import dataclass, field
import math
from typing import Any

from PIL import Image

from .perception import color_mask, connected_components


@dataclass(frozen=True, slots=True)
class VisualEntityDescription:
    entity_type: str
    semantic_role: str
    color_ranges: tuple[dict[str, Any], ...] = ()
    color_space: str = "RGB"
    min_area: int = 4
    applicable_scenes: tuple[str, ...] = ()
    source_observation_id: str | None = None
    region: tuple[float, float, float, float] | None = None


@dataclass(slots=True)
class VisualTrack:
    track_id: str
    entity_type: str
    semantic_role: str
    bbox: tuple[int, int, int, int]
    centroid: tuple[float, float]
    velocity: tuple[float, float]
    confidence: float
    last_observation_id: str
    last_timestamp_s: float
    missed_observations: int = 0


class ObjectTracker:
    """Associate color components by nearest centroid, retaining brief occlusions."""
    def __init__(self, *, max_distance: float = 64.0, max_missed: int = 3):
        self.max_distance = max_distance
        self.max_missed = max_missed
        self.tracks: dict[str, VisualTrack] = {}
        self._next_id = 1

    def reset(self) -> None:
        self.tracks.clear()
        self._next_id = 1

    def update(self, image: Image.Image, description: VisualEntityDescription, *,
               observation_id: str, timestamp_s: float, scene_id: str | None = None
               ) -> list[VisualTrack]:
        if description.applicable_scenes and scene_id not in description.applicable_scenes:
            self.reset()
            return []
        offset_x = offset_y = 0
        if description.region is not None:
            rx, ry, rw, rh = description.region
            offset_x, offset_y = int(rx * image.width), int(ry * image.height)
            image = image.crop((offset_x, offset_y,
                int((rx + rw) * image.width), int((ry + rh) * image.height)))
        mask = (color_mask(image, description.color_ranges, color_space=description.color_space)
                if description.color_ranges else None)
        if mask is None:
            return list(self.tracks.values())
        components = connected_components(mask, min_area=description.min_area)
        remaining = set(self.tracks)
        updated: dict[str, VisualTrack] = {}
        for component in components:
            cx, cy = component.centroid[0] + offset_x, component.centroid[1] + offset_y
            bbox = (component.bbox[0] + offset_x, component.bbox[1] + offset_y,
                    component.bbox[2] + offset_x, component.bbox[3] + offset_y)
            candidates = [(math.dist((cx, cy), self.tracks[key].centroid), key)
                          for key in remaining]
            distance, track_id = min(candidates, default=(float("inf"), ""))
            prior = self.tracks.get(track_id) if distance <= self.max_distance else None
            if prior:
                dt = max(1e-3, timestamp_s - prior.last_timestamp_s)
                velocity = ((cx - prior.centroid[0]) / dt, (cy - prior.centroid[1]) / dt)
                confidence = max(.25, min(1.0, prior.confidence * .85 + .15 * (1 - distance / self.max_distance)))
                remaining.discard(track_id)
            else:
                track_id = f"entity:{self._next_id}"
                self._next_id += 1
                velocity, confidence = (0.0, 0.0), .5
            updated[track_id] = VisualTrack(track_id, description.entity_type,
                description.semantic_role, bbox, (cx, cy),
                velocity, confidence, observation_id, timestamp_s)
        for track_id in remaining:
            prior = self.tracks[track_id]
            prior.missed_observations += 1
            prior.confidence *= .7
            if prior.missed_observations <= self.max_missed:
                updated[track_id] = prior
        self.tracks = updated
        return list(updated.values())


@dataclass(frozen=True, slots=True)
class SurvivalSignal:
    health_delta: float | None
    health_loss: bool
    threat_distance: float | None
    threat_closing: bool
    death_or_restart: bool
    active_survival_s: float
    evidence: tuple[str, ...]


class SurvivalAssessor:
    """Episode-local survival evidence from public indicators and visual tracks."""
    def __init__(self):
        self.reset()

    def reset(self) -> None:
        self._episode_id: str | None = None
        self._previous_health: float | None = None
        self._previous_threat_distance: float | None = None
        self._active_since: float | None = None
        self._active_survival_s = 0.0

    def observe(self, *, episode_id: str, timestamp_s: float, lifecycle_state: str,
                health_value: float | None = None,
                player_position: tuple[float, float] | None = None,
                threats: list[VisualTrack] | None = None) -> SurvivalSignal:
        if episode_id != self._episode_id:
            self.reset()
            self._episode_id = episode_id
        evidence = []
        if lifecycle_state == "active":
            if self._active_since is None:
                self._active_since = timestamp_s
            self._active_survival_s = max(self._active_survival_s, timestamp_s - self._active_since)
        else:
            self._active_since = None
        health_delta = (health_value - self._previous_health
                        if health_value is not None and self._previous_health is not None else None)
        health_loss = health_delta is not None and health_delta < 0
        if health_delta is not None:
            evidence.append(f"health_delta={health_delta:.4f}")
        closest = None
        if player_position is not None and threats:
            eligible = [track for track in threats if track.confidence >= .25]
            closest = min((math.dist(player_position, track.centroid) for track in eligible),
                          default=None)
            if closest is not None:
                evidence.append(f"nearest_threat_distance={closest:.2f}px")
        closing = (closest is not None and self._previous_threat_distance is not None
                   and closest < self._previous_threat_distance)
        if closing:
            evidence.append("nearest threat is approaching")
        terminal = lifecycle_state in {"failure", "recovery", "recovery_exhausted"}
        if terminal:
            evidence.append(f"lifecycle={lifecycle_state}")
        if lifecycle_state in {"active", "failure", "success"}:
            self._previous_health = health_value if health_value is not None else self._previous_health
        self._previous_threat_distance = closest if closest is not None else self._previous_threat_distance
        return SurvivalSignal(health_delta, health_loss, closest, closing, terminal,
            self._active_survival_s, tuple(evidence))
