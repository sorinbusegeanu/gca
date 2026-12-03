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
        mask = (color_mask(image, description.color_ranges, color_space=description.color_space)
                if description.color_ranges else None)
        if mask is None:
            return list(self.tracks.values())
        components = connected_components(mask, min_area=description.min_area)
        remaining = set(self.tracks)
        updated: dict[str, VisualTrack] = {}
        for component in components:
            cx, cy = component.centroid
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
                description.semantic_role, component.bbox, component.centroid,
                velocity, confidence, observation_id, timestamp_s)
        for track_id in remaining:
            prior = self.tracks[track_id]
            prior.missed_observations += 1
            prior.confidence *= .7
            if prior.missed_observations <= self.max_missed:
                updated[track_id] = prior
        self.tracks = updated
        return list(updated.values())
