"""Episode-local visual entity descriptions and lightweight CPU tracking."""
from __future__ import annotations

from dataclasses import dataclass, field, replace
import math
import logging
import re
import time
import uuid
import hashlib
from typing import Any

from PIL import Image, ImageFilter

from .perception import VisualComponent, color_mask, connected_components, cv2, np

SEMANTIC_ROLES = frozenset({"player", "target", "resource", "threat", "interactable",
                            "objective", "obstacle", "environment"})
_TRACK_MATCH_COST_MARGIN = .12
logger = logging.getLogger(__name__)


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
    shape: str = "any"
    recognition_method: str = "color"
    max_area: int | None = None
    template_screenshot: str | None = None
    template_region: tuple[float, float, float, float] | None = None
    template_threshold: float = .82
    evidence: str = ""
    applicable_lifecycle_states: tuple[str, ...] = ()
    min_width: int = 1
    max_width: int | None = None
    min_height: int = 1
    max_height: int | None = None

    @classmethod
    def from_mapping(cls, raw: dict[str, Any], *, observation_id: str,
                     source_screenshot: str) -> "VisualEntityDescription":
        required = {"entity_type", "semantic_role", "source_observation_id",
                    "visual_evidence", "search_region", "recognition_method",
                    "min_area", "max_area", "applicability"}
        optional = {"color_ranges", "color_space", "shape", "template_region", "template_threshold",
                    "min_width", "max_width", "min_height", "max_height"}
        if not isinstance(raw, dict) or required - set(raw) or set(raw) - required - optional:
            raise ValueError("visual entity fields do not match the discovery contract")
        entity_type, role = raw["entity_type"], raw["semantic_role"]
        if not isinstance(entity_type, str) or not re.fullmatch(r"[a-z][a-z0-9_-]{0,39}", entity_type):
            raise ValueError("entity_type must be a stable lowercase identifier")
        if role not in SEMANTIC_ROLES:
            raise ValueError("semantic_role is unsupported")
        if raw["source_observation_id"] != observation_id:
            raise ValueError("entity evidence must cite the source observation")
        evidence = raw["visual_evidence"]
        if not isinstance(evidence, str) or not evidence.strip() or len(evidence) > 200:
            raise ValueError("visual_evidence must be a concise nonempty explanation")
        region = raw["search_region"]
        if (not isinstance(region, (list, tuple)) or len(region) != 4 or
                any(isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value)
                    for value in region)):
            raise ValueError("search_region must contain four finite normalized coordinates")
        x, y, width, height = map(float, region)
        if not (0 <= x < 1 and 0 <= y < 1 and width > 0 and height > 0 and x+width <= 1 and y+height <= 1):
            raise ValueError("search_region must be inside the normalized screenshot")
        method = raw["recognition_method"]
        if method not in {"color", "edges", "template"}:
            raise ValueError("recognition_method must be color, edges or template")
        min_area, max_area = raw["min_area"], raw["max_area"]
        if (isinstance(min_area, bool) or not isinstance(min_area, int) or min_area < 1 or
                isinstance(max_area, bool) or not isinstance(max_area, int) or max_area < min_area):
            raise ValueError("component area constraints are invalid")
        dimensions = {}
        for axis in ("width", "height"):
            minimum = raw.get(f"min_{axis}", 1)
            maximum = raw.get(f"max_{axis}")
            if (isinstance(minimum, bool) or not isinstance(minimum, int) or minimum < 1 or
                    (maximum is not None and (isinstance(maximum, bool) or
                     not isinstance(maximum, int) or maximum < minimum))):
                raise ValueError(f"component {axis} constraints are invalid")
            dimensions[f"min_{axis}"] = minimum
            dimensions[f"max_{axis}"] = maximum
        applicable = raw["applicability"]
        if not isinstance(applicable, dict) or set(applicable) - {"scene_ids", "lifecycle_states"}:
            raise ValueError("applicability may contain scene_ids and lifecycle_states")
        scenes, states = applicable.get("scene_ids", ()), applicable.get("lifecycle_states", ())
        if (not isinstance(scenes, (list, tuple)) or any(not isinstance(v, str) or not v for v in scenes) or
                not isinstance(states, (list, tuple)) or any(v not in {
                    "unknown", "uncertain", "title", "overlay", "loading", "active",
                    "failure", "success", "recovery", "recovery_exhausted"} for v in states)):
            raise ValueError("applicability scene_ids or lifecycle_states are invalid")
        color_space = raw.get("color_space", "RGB")
        if color_space not in {"RGB", "HSV"}:
            raise ValueError("color_space must be RGB or HSV")
        colors = tuple(raw.get("color_ranges", ()))
        if colors:
            color_mask(Image.new("RGB", (1, 1)), colors, color_space=color_space)
        if method == "color" and not colors:
            raise ValueError("color recognition requires color_ranges")
        shape = raw.get("shape", "any")
        if shape not in {"any", "square", "horizontal", "vertical", "roundish"}:
            raise ValueError("shape is unsupported")
        template_region = raw.get("template_region")
        if method == "template" and template_region is None:
            raise ValueError("template recognition requires template_region")
        if template_region is not None:
            if (not isinstance(template_region, (list, tuple)) or len(template_region) != 4 or
                    any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v)
                        for v in template_region)):
                raise ValueError("template_region must contain four normalized coordinates")
            tx, ty, tw, th = map(float, template_region)
            if not (0 <= tx < 1 and 0 <= ty < 1 and tw > 0 and th > 0 and tx+tw <= 1 and ty+th <= 1):
                raise ValueError("template_region must be inside the screenshot")
        threshold = raw.get("template_threshold", .82)
        if isinstance(threshold, bool) or not isinstance(threshold, (int, float)) or not .5 <= threshold <= 1:
            raise ValueError("template_threshold must be in [.5,1]")
        return cls(entity_type, role, colors, color_space, min_area,
            tuple(applicable.get("scene_ids", ())), observation_id, (x, y, width, height),
            shape, method, max_area, source_screenshot if template_region is not None else None,
            tuple(template_region) if template_region else None,
            float(threshold), evidence, tuple(states), dimensions["min_width"],
            dimensions["max_width"], dimensions["min_height"], dimensions["max_height"])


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
    last_frame_id: str | int | None = None


@dataclass(slots=True)
class ProvisionalObjectTrack:
    """Unlabelled CPU track; semantics can later be attached by strategic discovery."""
    track_id: str
    bbox: tuple[int, int, int, int]
    centroid: tuple[float, float]
    velocity: tuple[float, float]
    mean_rgb: tuple[float, float, float]
    area: int
    confidence: float
    last_observation_id: str
    last_timestamp_s: float
    missed_observations: int = 0
    static_fraction: float = 0.0
    is_static: bool = False
    association_ambiguous: bool = False
    semantic_role: str = "unknown"
    provisional: bool = True
    entity_type: str = "provisional_object"

    def enrich(self, *, entity_type: str, semantic_role: str) -> None:
        """Attach an accepted strategic label without replacing visual identity."""
        self.entity_type = str(entity_type)
        self.semantic_role = str(semantic_role)
        self.provisional = False


class AutonomousObjectTracker:
    """Discover and track coarse visual objects without model-provided labels.

    Frames are palette-quantized, large background colors are discarded, and
    connected components are associated by color, area and camera-adjusted
    position. Static-region age is retained as context, not used to erase
    stationary objects that may be useful landmarks.
    """

    def __init__(self, *, min_area: int = 8, max_area_fraction: float = .04,
                 max_objects: int = 64, max_missed: int = 4,
                 max_match_distance_px: float = 72.0, static_after_s: float = 5.0,
                 processing_size: tuple[int, int] = (320, 240)):
        self.min_area = max(1, int(min_area))
        self.max_area_fraction = min(.25, max(.001, float(max_area_fraction)))
        self.max_objects = max(1, int(max_objects))
        self.max_missed = max(0, int(max_missed))
        self.max_match_distance_px = max(1.0, float(max_match_distance_px))
        self.static_after_s = max(0.0, float(static_after_s))
        self.processing_size = processing_size
        self.episode_id: str | None = None
        self.scene_id: str | None = None
        self.tracks: dict[str, ProvisionalObjectTrack] = {}
        self._next_id = 1
        self._previous_rgb = None
        self._last_changed_at = None

    def reset(self, *, episode_id: str | None = None) -> None:
        self.episode_id, self.scene_id = episode_id, None
        self.tracks.clear()
        self._next_id = 1
        self._previous_rgb = self._last_changed_at = None

    @staticmethod
    def _appearance_distance(a: tuple[float, ...], b: tuple[float, ...]) -> float:
        return math.sqrt(sum((x-y) ** 2 for x, y in zip(a, b)) / 3.0)

    def _detections(self, image: Image.Image, timestamp_s: float):
        if np is None:
            return []
        width, height = self.processing_size
        scale = min(1.0, width / image.width, height / image.height)
        size = (max(1, round(image.width * scale)), max(1, round(image.height * scale)))
        rgb = np.asarray(image.convert("RGB").resize(size, Image.Resampling.BILINEAR), dtype=np.uint8)
        if self._previous_rgb is None or self._previous_rgb.shape != rgb.shape:
            last_changed = np.full(rgb.shape[:2], timestamp_s, dtype=np.float32)
        else:
            changed = np.max(np.abs(rgb.astype(np.int16) - self._previous_rgb.astype(np.int16)), axis=2) >= 24
            last_changed = self._last_changed_at.copy()
            last_changed[changed] = timestamp_s
        self._previous_rgb, self._last_changed_at = rgb, last_changed
        # Keep the detector bounded and inexpensive: five high bits per RGB
        # channel provide a stable 32K colour vocabulary without Pillow's
        # per-frame median-cut palette construction.
        quantized = rgb >> 3
        labels = ((quantized[..., 0].astype(np.uint16) << 10) |
                  (quantized[..., 1].astype(np.uint16) << 5) |
                  quantized[..., 2].astype(np.uint16))
        counts = np.bincount(labels.ravel(), minlength=1 << 15)
        background = int(np.argmax(counts))
        total = labels.size
        detections = []
        top = np.argpartition(counts, -min(32, len(counts)))[-min(32, len(counts)):]
        colors = [int(index) for index in sorted(top, key=lambda item: int(counts[item]), reverse=True)
                  if index != background and self.min_area <= counts[index] <= .2 * total][:24]
        for color in colors:
            mask = (labels == color).astype(np.uint8)
            if cv2 is not None:
                count, component_labels, stats, centroids = cv2.connectedComponentsWithStats(
                    mask, connectivity=8, ltype=cv2.CV_32S)
                eligible = []
                for index in range(1, count):
                    area = int(stats[index, cv2.CC_STAT_AREA])
                    if area < self.min_area or area > self.max_area_fraction * total:
                        continue
                    left = int(stats[index, cv2.CC_STAT_LEFT])
                    top = int(stats[index, cv2.CC_STAT_TOP])
                    right = left + int(stats[index, cv2.CC_STAT_WIDTH])
                    bottom = top + int(stats[index, cv2.CC_STAT_HEIGHT])
                    if max(right-left, bottom-top) > .45 * max(rgb.shape[:2]):
                        continue
                    eligible.append((area, index, (left, top, right, bottom),
                        (float(centroids[index, 0]), float(centroids[index, 1]))))
                # Sort/filter using the compact stats table before constructing
                # any full-frame component masks. This avoids a large temporary
                # boolean array for every tiny noise component.
                eligible.sort(reverse=True, key=lambda row: row[0])
                components = [(area, bbox, centroid, component_labels == index)
                              for area, index, bbox, centroid in eligible[:self.max_objects]]
            else:
                binary = Image.fromarray(mask * 255, mode="L")
                components = [(component.area, component.bbox, component.centroid,
                               None) for component in connected_components(
                                   binary, min_area=self.min_area, max_components=self.max_objects)]
            for area, bbox, centroid, region_mask in components:
                x0, y0, x1, y1 = bbox
                if area < self.min_area or area > self.max_area_fraction * total:
                    continue
                if max(x1-x0, y1-y0) > .45 * max(rgb.shape[:2]):
                    continue
                if region_mask is not None:
                    pixels = rgb[region_mask]
                    static_fraction = float(np.mean((timestamp_s - last_changed[region_mask]) >= self.static_after_s))
                else:
                    pixels = rgb[y0:y1, x0:x1].reshape(-1, 3)
                    static_fraction = 0.0
                mean_rgb = tuple(float(value) for value in pixels.mean(axis=0)) if len(pixels) else (0., 0., 0.)
                sx, sy = image.width / rgb.shape[1], image.height / rgb.shape[0]
                detections.append({"bbox": tuple(round(value * (sx if i % 2 == 0 else sy))
                                    for i, value in enumerate(bbox)),
                    "centroid": (centroid[0] * sx, centroid[1] * sy),
                    "area": int(area), "mean_rgb": mean_rgb,
                    "static_fraction": static_fraction,
                    "salience": .15 * math.sqrt(area)})
        # Palette-frequency proposals miss small sprites whose antialiased
        # pixels are split across many RGB bins. Add bounded HSV components
        # ranked by hue rarity, saturation, compactness and area. This uses
        # frame-relative evidence only: no game-specific colors or regions.
        if cv2 is not None and rgb.size:
            hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
            vivid = (hsv[..., 1] >= 40) & (hsv[..., 2] >= 100)
            if np.any(vivid):
                hue_bins = (hsv[..., 0][vivid].astype(np.int32) * 16 // 180).clip(0, 15)
                hue_counts = np.bincount(hue_bins, minlength=16)
                proposals = []
                for hue in range(16):
                    # Restrict each connected-component pass to one hue bin;
                    # otherwise a saturated background can connect the whole
                    # viewport and obscure a small foreground object.
                    hue_mask = vivid & ((hsv[..., 0].astype(np.int32) * 16 // 180).clip(0, 15) == hue)
                    count, component_labels, stats, centroids = cv2.connectedComponentsWithStats(
                        hue_mask.astype(np.uint8), connectivity=8, ltype=cv2.CV_32S)
                    rarity = 1.0 - float(hue_counts[hue]) / max(1, int(hue_counts.sum()))
                    for index in range(1, count):
                        area = int(stats[index, cv2.CC_STAT_AREA])
                        if area < self.min_area or area > self.max_area_fraction * total:
                            continue
                        left, top = int(stats[index, cv2.CC_STAT_LEFT]), int(stats[index, cv2.CC_STAT_TOP])
                        box_width, box_height = int(stats[index, cv2.CC_STAT_WIDTH]), int(stats[index, cv2.CC_STAT_HEIGHT])
                        if max(box_width, box_height) > .45 * max(rgb.shape[:2]):
                            continue
                        component = component_labels == index
                        saturation = float(hsv[..., 1][component].mean()) / 255.0
                        compactness = area / max(1, box_width * box_height)
                        salience = math.sqrt(area) * rarity * saturation * (.5 + .5 * compactness)
                        pixels = rgb[component]
                        bbox = (left, top, left + box_width, top + box_height)
                        proposals.append({"bbox": tuple(round(value * (sx if i % 2 == 0 else sy))
                                for i, value in enumerate(bbox)),
                            "centroid": (float(centroids[index, 0]) * sx, float(centroids[index, 1]) * sy),
                            "area": area, "mean_rgb": tuple(float(value) for value in pixels.mean(axis=0)),
                            "static_fraction": float(np.mean((timestamp_s - last_changed[component]) >= self.static_after_s)),
                            "salience": salience})
                proposals.sort(key=lambda item: item["salience"], reverse=True)
                for proposal in proposals[:self.max_objects * 2]:
                    duplicate = any(math.dist(proposal["centroid"], row["centroid"]) <
                        max(4.0, math.sqrt(min(proposal["area"], row["area"])) * .5)
                        for row in detections)
                    if not duplicate:
                        detections.append(proposal)
        detections.sort(key=lambda item: (item.get("salience", 0.0), item["area"]), reverse=True)
        return detections[:self.max_objects]

    def update(self, image: Image.Image, *, observation_id: str, episode_id: str,
               scene_id: str | None, timestamp_s: float,
               camera_displacement: tuple[float, float] = (0.0, 0.0),
               scene_changed: bool = False) -> list[ProvisionalObjectTrack]:
        if self.episode_id != episode_id or self.scene_id != scene_id or scene_changed:
            self.reset(episode_id=episode_id)
            self.scene_id = scene_id
        detections = self._detections(image, float(timestamp_s))
        candidates = []
        for track_id, track in self.tracks.items():
            dt = max(0.0, float(timestamp_s) - track.last_timestamp_s)
            predicted = (track.centroid[0] + track.velocity[0] * dt + camera_displacement[0],
                         track.centroid[1] + track.velocity[1] * dt + camera_displacement[1])
            for index, detection in enumerate(detections):
                distance = math.dist(predicted, detection["centroid"])
                appearance = self._appearance_distance(track.mean_rgb, detection["mean_rgb"])
                size_ratio = detection["area"] / max(1, track.area)
                if distance <= self.max_match_distance_px and .3 <= size_ratio <= 3.2 and appearance <= 100:
                    cost = distance / self.max_match_distance_px + appearance / 120 + abs(math.log(size_ratio)) * .25
                    candidates.append((cost, track_id, index))
        candidates.sort()
        track_options, detection_options = {}, {}
        for cost, track_id, index in candidates:
            track_options.setdefault(track_id, []).append((cost, index))
            detection_options.setdefault(index, []).append((cost, track_id))

        def is_clear_best(options, key, other):
            ranked = sorted(options.get(key, ()))
            return bool(ranked and ranked[0][1] == other and
                (len(ranked) == 1 or
                 ranked[1][0] - ranked[0][0] >= _TRACK_MATCH_COST_MARGIN))

        used_tracks, used_detections = set(), set()
        assignments = {}
        for cost, track_id, index in candidates:
            clear_track_match = is_clear_best(track_options, track_id, index)
            clear_detection_match = is_clear_best(detection_options, index, track_id)
            if (not clear_track_match or not clear_detection_match or
                    track_id in used_tracks or index in used_detections):
                continue
            assignments[index] = track_id
            used_tracks.add(track_id); used_detections.add(index)
        for track in self.tracks.values():
            if track.track_id not in used_tracks:
                track.missed_observations += 1
                track.confidence *= .75
                track.association_ambiguous = any(row[1] == track.track_id for row in candidates)
        sx, sy = image.width / min(image.width, self.processing_size[0]), image.height / min(image.height, self.processing_size[1])
        for index, detection in enumerate(detections):
            track_id = assignments.get(index)
            previous = self.tracks.get(track_id) if track_id else None
            if previous is None:
                track_id = f"cpu-provisional:{episode_id}:{self._next_id}"
                self._next_id += 1
                velocity = (0.0, 0.0)
                confidence = .35
            else:
                dt = max(1e-3, float(timestamp_s) - previous.last_timestamp_s)
                raw = ((detection["centroid"][0] - previous.centroid[0]) / dt,
                       (detection["centroid"][1] - previous.centroid[1]) / dt)
                velocity = (.55 * previous.velocity[0] + .45 * raw[0],
                            .55 * previous.velocity[1] + .45 * raw[1])
                confidence = min(.95, previous.confidence + .12)
            track = ProvisionalObjectTrack(track_id, detection["bbox"], detection["centroid"],
                velocity, detection["mean_rgb"], detection["area"], confidence,
                observation_id, float(timestamp_s), 0, detection["static_fraction"],
                detection["static_fraction"] >= .8, False)
            self.tracks[track_id] = track
        self.tracks = {key: value for key, value in self.tracks.items()
                       if value.missed_observations <= self.max_missed}
        return sorted(self.tracks.values(), key=lambda row: row.confidence, reverse=True)


class ObjectTracker:
    """Associate color components by nearest centroid, retaining brief occlusions."""
    def __init__(self, *, max_distance: float = 64.0, max_missed: int = 8):
        self.max_distance = max_distance
        self.max_missed = max_missed
        self.tracks: dict[str, VisualTrack] = {}
        self._next_id = 1
        self._id_namespace = uuid.uuid4().hex[:10]
        self._template_progress: dict[str, dict[str, Any]] = {}
        # A registered detector may outlive the bounded screenshot ring entry
        # from which its template was discovered. Keep a small immutable crop
        # cache for the lifetime of the detector rather than reopening that
        # evictable path for every frame.
        self._template_source_cache: dict[str, tuple[Image.Image, Image.Image, str, tuple[int, int]]] = {}
        self.last_search_diagnostics: dict[str, Any] = {}
        # Discovery search regions describe where an entity was initially
        # grounded. Once a template has been found, continue searching the
        # viewport so moving entities do not disappear outside that seed ROI.
        self._template_global_search: set[str] = set()
        self._template_roi_misses: dict[str, int] = {}
        self._template_local_misses: dict[str, int] = {}
        # A discovered ROI is a seed, not a permanent visibility boundary.
        # After two completed misses, component detectors search the full
        # frame so moving entities can be reacquired outside their seed area.
        self._component_global_search: set[str] = set()
        self._component_roi_misses: dict[str, int] = {}
        self._component_progress: dict[str, dict[str, Any]] = {}
        self._detector_signature: str | None = None
        self._track_scene_id: str | None = None
        self._track_geometry: tuple[Any, ...] | None = None
        self._has_track_context = False
        self.processing_stats = {"attempts": 0, "searches_started": 0,
            "resumed_slices": 0, "completed_searches": 0, "expired_searches": 0,
            "invalidated_searches": 0, "processing_seconds": 0.0,
            "last_processing_seconds": 0.0}
        self._refinement_pending_types: set[str] = set()

    def reset(self, *, clear_template_cache: bool = True) -> None:
        self.tracks.clear()
        self._next_id = 1
        self._id_namespace = uuid.uuid4().hex[:10]
        self.clear_pending()
        self._template_global_search.clear()
        self._template_roi_misses.clear()
        self._template_local_misses.clear()
        self._component_global_search.clear()
        self._component_roi_misses.clear()
        self._component_progress.clear()
        self._detector_signature = None
        self._track_scene_id = None
        self._track_geometry = None
        self._has_track_context = False
        self._refinement_pending_types.clear()
        if clear_template_cache:
            self._template_source_cache.clear()
        self.last_search_diagnostics = {}

    @property
    def has_pending_search(self) -> bool:
        return bool(self._template_progress or self._component_progress)

    def clear_pending(self) -> None:
        """Discard resumable detector work after invalidation or a processing error."""
        pending = len(self._template_progress) + len(self._component_progress)
        if pending:
            self.processing_stats["invalidated_searches"] += pending
        self._template_progress.clear()
        self._component_progress.clear()

    def invalidate_definition(self, *, preserve_tracks: bool) -> None:
        """Drop cached detector work while optionally retaining track identities."""
        self.clear_pending()
        self._template_global_search.clear()
        self._template_roi_misses.clear()
        self._template_local_misses.clear()
        self._component_global_search.clear()
        self._component_roi_misses.clear()
        self._detector_signature = None
        self._track_scene_id = None
        self._track_geometry = None
        self._has_track_context = False
        self._template_source_cache.clear()
        self.last_search_diagnostics = {}
        if preserve_tracks:
            self._refinement_pending_types.update(track.entity_type for track in self.tracks.values())
        else:
            self.tracks.clear()

    @staticmethod
    def _expand_region(region: tuple[float, float, float, float] | None,
                       factor: float) -> tuple[float, float, float, float] | None:
        """Expand a normalized search window around its center, clipped to frame."""
        if region is None or factor <= 1:
            return region
        x, y, width, height = region
        center_x, center_y = x + width / 2, y + height / 2
        width, height = min(1.0, width * factor), min(1.0, height * factor)
        return (min(max(0.0, center_x - width / 2), 1.0 - width),
                min(max(0.0, center_y - height / 2), 1.0 - height), width, height)

    def update(self, image: Image.Image, description: VisualEntityDescription, *,
               observation_id: str, timestamp_s: float, scene_id: str | None = None,
               deadline_s: float | None = None, frame_id: str | int | None = None
               ) -> list[VisualTrack]:
        started = time.perf_counter()
        had_pending = self.has_pending_search
        self.processing_stats["attempts"] += 1
        if had_pending:
            self.processing_stats["resumed_slices"] += 1
        self._last_update_search_started = False
        self._last_update_search_completed = False
        tracks = self._update_impl(image, description, observation_id=observation_id,
            timestamp_s=timestamp_s, scene_id=scene_id, deadline_s=deadline_s,
            frame_id=frame_id)
        if self._last_update_search_started:
            self.processing_stats["searches_started"] += 1
        if self._last_update_search_completed:
            self.processing_stats["completed_searches"] += 1
        if any(track.entity_type == description.entity_type and track.missed_observations == 0 and
               (frame_id is None or track.last_frame_id == frame_id) for track in tracks):
            self._refinement_pending_types.discard(description.entity_type)
        elapsed = max(0.0, time.perf_counter() - started)
        self.processing_stats["last_processing_seconds"] = elapsed
        self.processing_stats["processing_seconds"] += elapsed
        return [track for track in tracks if track.entity_type not in self._refinement_pending_types]

    def _update_impl(self, image: Image.Image, description: VisualEntityDescription, *,
               observation_id: str, timestamp_s: float, scene_id: str | None = None,
               deadline_s: float | None = None, frame_id: str | int | None = None
               ) -> list[VisualTrack]:
        if description.applicable_scenes and scene_id not in description.applicable_scenes:
            self.reset(clear_template_cache=False)
            return []
        definition_signature = repr((description.entity_type, description.semantic_role,
            description.color_ranges, description.color_space, description.min_area,
            description.max_area, description.region, description.shape,
            description.recognition_method, description.template_screenshot,
            description.template_region, description.template_threshold))
        geometry = (image.size, description.region)
        reset_required = bool(
            (self._detector_signature is not None and
             definition_signature != self._detector_signature) or
            (self._has_track_context and
             (scene_id != self._track_scene_id or geometry != self._track_geometry)))
        if reset_required:
            self.reset(clear_template_cache=False)
        # Assign the incoming context after reset: reset intentionally clears
        # all detector identity and resumable work from the previous context.
        self._detector_signature = definition_signature
        self._track_scene_id = scene_id
        self._track_geometry = geometry
        self._has_track_context = True
        detector_size = image.size
        if description.recognition_method in {"edges", "color"} and not (
                description.recognition_method == "color" and not description.color_ranges):
            component_description = description
            if description.entity_type in self._component_global_search:
                prior_rows = [track for track in self.tracks.values()
                              if track.entity_type == description.entity_type]
                if description.semantic_role == "player" and prior_rows:
                    prior = max(prior_rows, key=lambda track: track.confidence)
                    horizon = min(max(0.0, timestamp_s - prior.last_timestamp_s), 1.5)
                    dx = prior.velocity[0] * horizon
                    dy = prior.velocity[1] * horizon
                    displacement = math.hypot(dx, dy)
                    max_prediction = self.max_distance * .5
                    if displacement > max_prediction:
                        scale = max_prediction / displacement
                        dx, dy = dx * scale, dy * scale
                    predicted_x = prior.centroid[0] + dx
                    predicted_y = prior.centroid[1] + dy
                    radius = min(max(image.size) * .45,
                        self.max_distance * (1.5 + min(prior.missed_observations, 5) * .75))
                    left = max(0.0, predicted_x - radius) / image.width
                    top = max(0.0, predicted_y - radius) / image.height
                    right = min(float(image.width), predicted_x + radius) / image.width
                    bottom = min(float(image.height), predicted_y + radius) / image.height
                    component_description = replace(description,
                        region=(left, top, max(1.0 / image.width, right-left),
                                max(1.0 / image.height, bottom-top)))
                elif description.semantic_role != "player":
                    component_description = replace(description, region=None)
            if description.entity_type not in self._component_global_search:
                misses = self._component_roi_misses.get(description.entity_type, 0)
                if misses:
                    component_description = replace(component_description,
                        region=self._expand_region(component_description.region,
                                                   2 ** min(misses, 3)))
            result = self._update_components(image, component_description,
                observation_id=observation_id, timestamp_s=timestamp_s,
                scene_id=scene_id, deadline_s=deadline_s, frame_id=frame_id,
                definition_signature=definition_signature, geometry=geometry)
            # Only completed detection passes reach here with a fresh source
            # timestamp. Incomplete resumable work must not count as a miss.
            # _update_components removes its state on completion; if it
            # returned before completion, its per-detector state remains.
            pending = description.entity_type in self._component_progress
            if not pending:
                visible = any(track.entity_type == description.entity_type and
                              track.missed_observations == 0 for track in result)
                if visible:
                    self._component_global_search.add(description.entity_type)
                    self._component_roi_misses.pop(description.entity_type, None)
                elif description.entity_type not in self._component_global_search:
                    misses = self._component_roi_misses.get(description.entity_type, 0) + 1
                    self._component_roi_misses[description.entity_type] = misses
                    if misses >= 2:
                        self._component_global_search.add(description.entity_type)
            return result
        offset_x = offset_y = 0
        search_region = description.region
        local_track_search = False
        template_global_search = (description.recognition_method == "template" and
            (description.entity_type in self._template_global_search or
             (description.semantic_role == "player" and search_region is None)))
        if description.recognition_method == "template" and template_global_search:
            # Once a player template has been found, track it in a bounded
            # predicted neighborhood. Animated sprites vary more than terrain
            # and should use their declared threshold while a recent track
            # constrains the search. A lost/stale track still falls back to a
            # strict global reacquisition pass.
            prior_rows = [track for track in self.tracks.values()
                          if track.entity_type == description.entity_type]
            prior = max(prior_rows, key=lambda row: row.confidence, default=None)
            age = (timestamp_s - prior.last_timestamp_s) if prior is not None else float("inf")
            if (description.semantic_role == "player" and prior is not None and
                    0 <= age <= .6 and prior.missed_observations < 2 and
                    self._template_local_misses.get(description.entity_type, 0) < 2):
                prediction_horizon = min(age, .6)
                predicted_x = prior.centroid[0] + prior.velocity[0] * prediction_horizon
                predicted_y = prior.centroid[1] + prior.velocity[1] * prediction_horizon
                radius = min(max(image.size) * .45,
                    self.max_distance * (1.5 + min(prior.missed_observations, 2) * .75) *
                    (2 ** min(self._template_local_misses.get(description.entity_type, 0), 3)))
                left = max(0.0, predicted_x-radius) / image.width
                top = max(0.0, predicted_y-radius) / image.height
                right = min(float(image.width), predicted_x+radius) / image.width
                bottom = min(float(image.height), predicted_y+radius) / image.height
                search_region = (left, top, max(1/image.width, right-left),
                                 max(1/image.height, bottom-top))
                template_global_search = False
                local_track_search = True
            else:
                search_region = None
        elif description.recognition_method == "template":
            misses = self._template_roi_misses.get(description.entity_type, 0)
            if misses:
                search_region = self._expand_region(search_region, 2 ** min(misses, 3))
        original_size = image.size
        coordinate_scale = (1.0, 1.0)
        if (template_global_search and description.semantic_role == "player" and
                max(image.size) > 640):
            scale = 640.0 / max(image.size)
            resized_size = (max(8, round(image.width * scale)),
                            max(8, round(image.height * scale)))
            image = image.resize(resized_size, Image.Resampling.BILINEAR)
            coordinate_scale = (original_size[0] / resized_size[0],
                                original_size[1] / resized_size[1])
            detector_size = image.size
        if search_region is not None:
            rx, ry, rw, rh = search_region
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                return list(self.tracks.values())
            offset_x, offset_y = int(rx * image.width), int(ry * image.height)
            image = image.crop((offset_x, offset_y,
                int((rx + rw) * image.width), int((ry + rh) * image.height)))
        if description.recognition_method == "template":
            progress = self._template_progress.get(description.entity_type)
            # A resumable search is a transaction over one immutable frame. A
            # later call may resume it only while that source observation is
            # still recent; otherwise its partial scores are discarded.
            if progress is not None:
                source_age = timestamp_s - float(progress.get("source_timestamp_s", timestamp_s))
                if source_age < 0 or source_age > .6:
                    self.processing_stats["expired_searches"] += 1
                    self._template_progress.pop(description.entity_type, None)
                    progress = None
                elif (progress.get("source_scene_id") != scene_id or
                        progress.get("source_geometry") != geometry):
                    self._template_progress.pop(description.entity_type, None)
                    self.tracks.clear()
                    progress = None
            if progress is None:
                progress = {"source_image": image.copy(),
                    "source_observation_id": observation_id,
                    "source_timestamp_s": float(timestamp_s),
                    "source_scene_id": scene_id, "source_geometry": geometry,
                    "source_frame_id": frame_id,
                    # The ROI, coordinate origin, and search mode belong to
                    # this immutable source frame. A later observation may
                    # predict a different local window while this search is
                    # being resumed; mixing its offset with the saved pixels
                    # publishes a displaced detection.
                    "source_offset_x": offset_x,
                    "source_offset_y": offset_y,
                    "coordinate_scale": coordinate_scale,
                    "global_search": template_global_search,
                    "local_track_search": local_track_search}
                self._template_progress[description.entity_type] = progress
                self._last_update_search_started = True
            offset_x = int(progress.get("source_offset_x", offset_x))
            offset_y = int(progress.get("source_offset_y", offset_y))
            image = progress["source_image"]
            source_observation_id = str(progress["source_observation_id"])
            source_timestamp_s = float(progress["source_timestamp_s"])
            components = self._template_matches(image, description, offset_x, offset_y,
                deadline_s=deadline_s, progress=progress,
                source_processing_size=detector_size,
                template_source_cache=self._template_source_cache)
            if not progress.get("complete", False):
                return list(self.tracks.values())
            self._template_progress.pop(description.entity_type, None)
            if progress.get("invalid_reason"):
                self.last_search_diagnostics = dict(progress.get("diagnostics", {}),
                    outcome="invalid_template", reason=progress.get("invalid_reason"))
                self._last_update_search_completed = True
                self.tracks.clear()
                return []
            if timestamp_s - source_timestamp_s > .6:
                self.processing_stats["expired_searches"] += 1
                return list(self.tracks.values())
            if components:
                self._template_global_search.add(description.entity_type)
                self._template_roi_misses.pop(description.entity_type, None)
                self._template_local_misses.pop(description.entity_type, None)
            elif local_track_search:
                local_misses = self._template_local_misses.get(description.entity_type, 0) + 1
                self._template_local_misses[description.entity_type] = local_misses
                self.last_search_diagnostics["local_misses"] = local_misses
            elif description.entity_type not in self._template_global_search:
                # Discovery is asynchronous: by the time a definition is
                # committed, its grounded search window can already be stale.
                # After two complete misses, broaden the search so a moving
                # player or target can be reacquired without another VLM call.
                misses = self._template_roi_misses.get(description.entity_type, 0) + 1
                self._template_roi_misses[description.entity_type] = misses
                if misses >= 2:
                    self._template_global_search.add(description.entity_type)
            self._last_update_search_completed = True
            self.last_search_diagnostics = dict(progress.get("diagnostics", {}),
                outcome="detected" if components else "no_match")
            scale_x, scale_y = progress.get("coordinate_scale", (1.0, 1.0))
            if scale_x != 1.0 or scale_y != 1.0:
                components = [VisualComponent(
                    max(1, round(component.area * scale_x * scale_y)),
                    (round(component.bbox[0] * scale_x), round(component.bbox[1] * scale_y),
                     round(component.bbox[2] * scale_x), round(component.bbox[3] * scale_y)),
                    (component.centroid[0] * scale_x, component.centroid[1] * scale_y),
                    component.confidence,
                    (round(component.seed[0] * scale_x), round(component.seed[1] * scale_y)))
                    for component in components]
                self.last_search_diagnostics["processing_scale"] = [
                    round(1.0 / scale_x, 4), round(1.0 / scale_y, 4)]
            return self._associate(components, description, source_observation_id,
                source_timestamp_s, frame_id=progress.get("source_frame_id"))
        return list(self.tracks.values())

    def _update_components(self, source_image: Image.Image,
                           description: VisualEntityDescription, *,
                           observation_id: str, timestamp_s: float,
                           scene_id: str | None, deadline_s: float | None,
                           frame_id: str | int | None,
                           definition_signature: str,
                           geometry: tuple[Any, ...]) -> list[VisualTrack]:
        """Resume bounded color/edge preparation and component extraction."""
        progress = self._component_progress.get(description.entity_type)
        if progress is not None:
            source_age = timestamp_s - float(progress["source_timestamp_s"])
            if (source_age < 0 or source_age > .6 or
                    progress["source_scene_id"] != scene_id or
                    progress["source_geometry"] != geometry or
                    progress["detector_signature"] != definition_signature):
                if source_age < 0 or source_age > .6:
                    self.processing_stats["expired_searches"] += 1
                else:
                    self.processing_stats["invalidated_searches"] += 1
                self._component_progress.pop(description.entity_type, None)
                progress = None
        if progress is None:
            progress = {"phase": "source_frame", "source_image": source_image,
                "source_timestamp_s": float(timestamp_s),
                "source_observation_id": observation_id, "source_frame_id": frame_id,
                "source_scene_id": scene_id, "source_geometry": geometry,
                "detector_signature": definition_signature}
            self._component_progress[description.entity_type] = progress
            self._last_update_search_started = True
        expired = lambda: deadline_s is not None and time.perf_counter() >= deadline_s
        if expired():
            return list(self.tracks.values())
        if progress["phase"] == "source_frame":
            source = progress["source_image"]
            offset_x = offset_y = 0
            if description.region is not None:
                if expired():
                    return list(self.tracks.values())
                rx, ry, rw, rh = description.region
                offset_x, offset_y = int(rx * source.width), int(ry * source.height)
                prepared = source.crop((offset_x, offset_y,
                    int((rx + rw) * source.width), int((ry + rh) * source.height)))
            else:
                prepared = source
            progress.update({"prepared_image": prepared, "offset_x": offset_x,
                "offset_y": offset_y, "phase": "mask"})
        if expired():
            return list(self.tracks.values())
        if progress["phase"] == "mask":
            prepared = progress["prepared_image"]
            if description.recognition_method == "color":
                mask_state = progress.setdefault("color_mask_state", {})
                mask = color_mask(prepared, description.color_ranges,
                    color_space=description.color_space, deadline_s=deadline_s,
                    progress=mask_state, rows_per_slice=64 if cv2 is not None else 8)
                if not mask_state.get("complete", False):
                    return list(self.tracks.values())
            else:
                edge_state = progress.get("edge_state")
                if edge_state is None:
                    if expired():
                        return list(self.tracks.values())
                    edge_state = {"row": 0, "mask": Image.new("L", prepared.size, 0),
                        "complete": False}
                    progress["edge_state"] = edge_state
                height = prepared.height
                while int(edge_state["row"]) < height:
                    if expired():
                        return list(self.tracks.values())
                    y0 = int(edge_state["row"])
                    y1 = min(height, y0 + 16)
                    halo_top, halo_bottom = max(0, y0 - 1), min(height, y1 + 1)
                    band = prepared.crop((0, halo_top, prepared.width, halo_bottom))
                    edges = band.convert("L").filter(ImageFilter.FIND_EDGES)
                    threshold = edges.point([255 if value >= 32 else 0
                                             for value in range(256)])
                    if expired():
                        return list(self.tracks.values())
                    core = threshold.crop((0, y0 - halo_top, prepared.width, y1 - halo_top))
                    edge_state["mask"].paste(core, (0, y0))
                    edge_state["row"] = y1
                edge_state["complete"] = True
                mask = edge_state["mask"]
            progress["source_mask"] = mask
            progress["phase"] = "components"
            progress["component_state"] = {}
        if expired():
            return list(self.tracks.values())
        if progress["phase"] == "components":
            components = connected_components(progress["source_mask"],
                min_area=description.min_area, max_components=128,
                deadline_s=deadline_s, progress=progress["component_state"])
            if not progress["component_state"].get("complete", False):
                return list(self.tracks.values())
            progress["components"] = components
            progress["phase"] = "associate"
        if expired():
            return list(self.tracks.values())
        components = [component for component in progress["components"]
            if (description.max_area is None or component.area <= description.max_area)
            and description.min_width <= component.bbox[2] - component.bbox[0] <=
                (description.max_width if description.max_width is not None else math.inf)
            and description.min_height <= component.bbox[3] - component.bbox[1] <=
                (description.max_height if description.max_height is not None else math.inf)
            # Edge masks can connect sparse outlines across large parts of a
            # scene. Pixel count alone accepts these as small components even
            # though their boxes plainly exceed the discovered entity scale.
            and (description.max_area is None or
                 (component.bbox[2] - component.bbox[0]) *
                 (component.bbox[3] - component.bbox[1]) <= description.max_area * 4)
            and self._shape_matches(component, description.shape,
                require_fill=description.recognition_method == "color")]
        source_timestamp_s = float(progress["source_timestamp_s"])
        source_observation_id = str(progress["source_observation_id"])
        source_frame_id = progress.get("source_frame_id")
        offset_x, offset_y = int(progress.get("offset_x", 0)), int(progress.get("offset_y", 0))
        if timestamp_s - source_timestamp_s > .6:
            self.processing_stats["expired_searches"] += 1
            self._component_progress.pop(description.entity_type, None)
            return list(self.tracks.values())
        self._component_progress.pop(description.entity_type, None)
        self._last_update_search_completed = True
        return self._associate(components, description, source_observation_id,
            source_timestamp_s, offset_x, offset_y, frame_id=source_frame_id)

    @staticmethod
    def _shape_matches(component: VisualComponent, shape: str, *,
                       require_fill: bool = True) -> bool:
        if shape == "any":
            return True
        x0, y0, x1, y1 = component.bbox
        width, height = max(1, x1-x0), max(1, y1-y0)
        ratio = width / height
        occupancy = component.area / (width * height)
        if shape == "square":
            return .7 <= ratio <= 1.5 and (not require_fill or occupancy >= .25)
        if shape == "horizontal":
            return ratio >= 1.5
        if shape == "vertical":
            return ratio <= 2 / 3
        if shape == "roundish":
            return .65 <= ratio <= 1.5 and (not require_fill or occupancy >= .25)
        return False

    @staticmethod
    def _template_matches(image: Image.Image, description: VisualEntityDescription,
                          offset_x: int, offset_y: int,
                          deadline_s: float | None = None,
                          progress: dict[str, Any] | None = None,
                          source_processing_size: tuple[int, int] | None = None,
                          template_source_cache: dict[str, tuple[Image.Image, Image.Image, str, tuple[int, int]]] | None = None
                          ) -> list[VisualComponent]:
        if not description.template_screenshot or not description.template_region:
            if progress is not None:
                progress["complete"] = True
            return []
        from .perception import OBSERVATION_IMAGE_CACHE
        state = progress if progress is not None else {}
        width, height = image.size
        source_key = repr((description.entity_type, description.source_observation_id,
            description.template_screenshot, description.template_region))
        cached_source = (template_source_cache or {}).get(source_key)
        template_stat = None
        if cached_source is None:
            try:
                from pathlib import Path
                stat = Path(description.template_screenshot).stat()
                template_stat = (stat.st_mtime_ns, stat.st_size)
            except OSError:
                state["diagnostics"] = {"template_source_available": False,
                    "search_mode": "local" if state.get("local_track_search") else
                        "global" if state.get("global_search") else "seed_region"}
        signature = (width, height, source_processing_size, description.template_screenshot,
            template_stat, source_key, description.template_region, description.template_threshold,
            description.min_area, description.max_area, description.shape)
        if state.get("signature") != signature:
            source_frame = {key: state[key] for key in (
                "source_image", "source_observation_id", "source_timestamp_s",
                "source_scene_id", "source_geometry", "source_frame_id",
                "source_offset_x", "source_offset_y", "global_search",
                "local_track_search", "coordinate_scale") if key in state}
            state.clear()
            state.update(source_frame)
            state["signature"] = signature
        state.setdefault("complete", False)
        prepared = state.setdefault("prepared", {})
        if "template" not in prepared:
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                return []
            if cached_source is not None:
                template, template_rgb, template_digest, source_template_size = cached_source
                if template_source_cache is not None:
                    template_source_cache.move_to_end(source_key) if hasattr(
                        template_source_cache, "move_to_end") else None
            else:
                try:
                    template_image = OBSERVATION_IMAGE_CACHE.load_grayscale(
                        description.template_screenshot)
                    template_image_rgb = OBSERVATION_IMAGE_CACHE.load(
                        description.template_screenshot)
                except (OSError, ValueError):
                    state["complete"] = True
                    state["invalid_reason"] = "template_unavailable"
                    state.setdefault("diagnostics", {}).update({
                        "template_source_available": False,
                        "search_mode": "local" if state.get("local_track_search") else
                            "global" if state.get("global_search") else "seed_region"})
                    return []
                tx, ty, tw, th = description.template_region
                template = template_image.crop((int(tx*template_image.width), int(ty*template_image.height),
                    int((tx+tw)*template_image.width), int((ty+th)*template_image.height)))
                template_rgb = template_image_rgb.crop((int(tx*template_image_rgb.width),
                    int(ty*template_image_rgb.height),
                    int((tx+tw)*template_image_rgb.width),
                    int((ty+th)*template_image_rgb.height)))
                source_template_size = template_image.size
                template_digest = hashlib.sha256(template.tobytes()).hexdigest()
                if template_source_cache is not None:
                    # Bound the per-tracker cache; entity definitions are
                    # themselves bounded and the retained crop is small.
                    template_source_cache[source_key] = (template, template_rgb, template_digest,
                        source_template_size)
                    while len(template_source_cache) > 32:
                        template_source_cache.pop(next(iter(template_source_cache)))
            if not template.width or not template.height:
                state["complete"] = True
                state["invalid_reason"] = "template_region_empty"
                return []
            if source_processing_size is not None:
                processing_width, processing_height = source_processing_size
                expected_w = max(1, round(template.width * processing_width / max(1, source_template_size[0])))
                expected_h = max(1, round(template.height * processing_height / max(1, source_template_size[1])))
                if (expected_w, expected_h) != template.size:
                    template = template.resize((expected_w, expected_h), Image.Resampling.BILINEAR)
                    template_rgb = template_rgb.resize((expected_w, expected_h),
                        Image.Resampling.BILINEAR)
            prepared["template"] = template
            prepared["template_rgb"] = template_rgb
            prepared["source_template_size"] = template.size
            state.setdefault("diagnostics", {}).update({
                "template_source_available": True,
                "template_source_sha256": template_digest,
                "template_size": list(template.size),
                "search_mode": "local" if state.get("local_track_search") else
                    "global" if state.get("global_search") else "seed_region"})
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                return []
        template = prepared["template"]
        if "roi" not in prepared:
            prepared["roi"] = image.convert("L")
            prepared["roi_rgb"] = image.convert("RGB")
        roi = prepared["roi"]
        width, height = roi.size
        if width < 8 or height < 8:
            state["complete"] = True
            state["invalid_reason"] = "search_region_too_small"
            return []
        if cv2 is not None and np is not None:
            return ObjectTracker._template_matches_native(
                roi, template, description, offset_x, offset_y, deadline_s, state, prepared,
                roi_rgb=prepared["roi_rgb"], template_rgb=prepared["template_rgb"])
        # Larger templates can be searched at quarter resolution with a full
        # coarse-template stride. Keep half resolution and the denser stride
        # for small templates, where further reduction loses too much shape
        # information for reliable boundary matching.
        coarse_scale = 2 if min(template.size) < 16 else 4
        if "coarse_roi" not in prepared:
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                return []
            prepared["coarse_roi"] = roi.resize((max(1, width // coarse_scale),
                max(1, height // coarse_scale)), Image.Resampling.BILINEAR)
        coarse_roi = prepared["coarse_roi"]
        # A bounded three-scale search keeps the complete pass inside the visual
        # worker's freshness horizon while still covering common resize drift.
        global_player_search = bool(state.get("global_search", False) and
                                    description.semantic_role == "player")
        scales = (1.0,) if global_player_search else (.8, 1.0, 1.25)
        if "coarse_pixels" not in prepared:
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                return []
            prepared["coarse_pixels"] = coarse_roi.load()
        prepared_scales = prepared.setdefault("scales", {})
        def covered_positions(limit: int, window: int, step: int) -> tuple[int, ...]:
            last = max(0, limit - window)
            values = list(range(0, last + 1, step))
            if not values or values[-1] != last:
                values.append(last)
            return tuple(values)
        for scale_index, scale in enumerate(scales):
            if scale_index in prepared_scales:
                continue
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                return []
            tw, th = max(8, round(template.width*scale)), max(8, round(template.height*scale))
            if tw > width or th > height:
                prepared_scales[scale_index] = {"size": (tw, th), "skipped": True}
                continue
            candidate = template.resize((tw, th), Image.Resampling.BILINEAR)
            coarse_candidate = candidate.resize((max(3, tw//coarse_scale),
                max(3, th//coarse_scale)), Image.Resampling.BILINEAR)
            coarse_tw, coarse_th = coarse_candidate.size
            if coarse_scale == 2:
                step_x, step_y = max(2, coarse_tw // 2), max(2, coarse_th // 2)
            else:
                step_x, step_y = max(1, coarse_tw), max(1, coarse_th)
            grid_x = covered_positions(coarse_roi.width, coarse_tw, step_x)
            grid_y = covered_positions(coarse_roi.height, coarse_th, step_y)
            sample_x = sorted({round(i*(coarse_tw-1)/3) for i in range(4)})
            sample_y = sorted({round(i*(coarse_th-1)/3) for i in range(4)})
            sample_offsets = [(sx, sy) for sy in sample_y for sx in sample_x]
            coarse_candidate_pixels = coarse_candidate.load()
            candidate_samples = [coarse_candidate_pixels[sx, sy] for sx, sy in sample_offsets]
            template_mean = sum(candidate_samples) / len(candidate_samples)
            template_std = math.sqrt(sum((value-template_mean)**2 for value in candidate_samples) /
                                     len(candidate_samples))
            # Full-resolution verification uses a stable 7x7 sample grid.
            # Reading these pixels directly avoids allocating three Pillow
            # images and building histograms for every candidate coordinate.
            verify_x = sorted({round(i * (tw - 1) / 6) for i in range(7)})
            verify_y = sorted({round(i * (th - 1) / 6) for i in range(7)})
            verify_offsets = [(sx, sy) for sy in verify_y for sx in verify_x]
            candidate_pixels = candidate.load()
            verify_samples = [candidate_pixels[sx, sy] for sx, sy in verify_offsets]
            verify_mean = sum(verify_samples) / len(verify_samples)
            verify_std = math.sqrt(sum((value-verify_mean)**2 for value in verify_samples) /
                                   len(verify_samples))
            prepared_scales[scale_index] = {"size": (tw, th), "candidate": candidate,
                "coarse_candidate": coarse_candidate, "coarse_tw": coarse_tw,
                "coarse_th": coarse_th, "grid_x": grid_x, "grid_y": grid_y,
                "candidate_samples": candidate_samples, "sample_offsets": sample_offsets,
                "template_std": template_std, "verify_offsets": verify_offsets,
                "verify_samples": verify_samples, "verify_mean": verify_mean,
                "verify_std": verify_std}
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                return []
        state.setdefault("scale_index", 0)
        state.setdefault("coarse_cursor", 0)
        state.setdefault("coarse_hits", [])
        state.setdefault("phase", "coarse")
        state.setdefault("refine_cursor", 0)
        state.setdefault("detections", [])
        state.setdefault("refine_regions", None)
        state.setdefault("region_cursor", 0)
        state.setdefault("cell_cursor", 0)
        state.setdefault("refine_points", [])
        state.setdefault("refine_seen", set())
        state.setdefault("nms_sorted", None)
        state.setdefault("nms_cursor", 0)
        state.setdefault("nms_kept", [])
        state.setdefault("region_scale_cursor", 0)
        state.setdefault("region_hits", None)
        state.setdefault("region_hit_cursor", 0)
        state.setdefault("region_peaks", [])
        state.setdefault("region_peak_cursor", 0)
        state["complete"] = False
        for scale_index in range(int(state["scale_index"]), len(scales)):
            scale_data = prepared_scales[scale_index]
            tw, th = scale_data["size"]
            if scale_data.get("skipped"):
                state["scale_index"] = scale_index + 1; state["coarse_cursor"] = 0
                continue
            if tw > width or th > height:
                state["scale_index"] = scale_index + 1; state["coarse_cursor"] = 0
                continue
            coarse_tw, coarse_th = scale_data["coarse_tw"], scale_data["coarse_th"]
            grid_x, grid_y = scale_data["grid_x"], scale_data["grid_y"]
            grid_width, grid_count = len(grid_x), len(grid_x) * len(grid_y)
            coarse_pixels = prepared["coarse_pixels"]
            candidate_samples = scale_data["candidate_samples"]
            template_std = scale_data["template_std"]
            sample_offsets = scale_data["sample_offsets"]
            start = int(state["coarse_cursor"]) if scale_index == int(state["scale_index"]) else 0
            for position_index in range(start, grid_count):
                if deadline_s is not None and time.perf_counter() >= deadline_s:
                    state["scale_index"], state["coarse_cursor"] = scale_index, position_index
                    return []
                x, y = grid_x[position_index % grid_width], grid_y[position_index // grid_width]
                patch_samples = [coarse_pixels[x+sx, y+sy] for sx, sy in sample_offsets]
                diff = sum(abs(a-b) for a, b in zip(patch_samples, candidate_samples)) / len(candidate_samples)
                patch_mean = sum(patch_samples) / len(patch_samples)
                patch_std = math.sqrt(sum((value-patch_mean)**2 for value in patch_samples) /
                                      len(patch_samples))
                contrast = (1.0 if template_std < 1.0 else
                    min(template_std, patch_std) / max(template_std, patch_std, 1.0))
                similarity = (1.0-diff/255.0) * contrast
                # Keep a modest coarse-stage margin below the final threshold,
                # but exclude the large background of weak terrain matches.
                # The final full-resolution threshold remains authoritative.
                coarse_margin = .65 if min(template.size) < 16 else .30
                coarse_floor = .35 if min(template.size) < 16 else .52
                if similarity >= max(coarse_floor,
                                     description.template_threshold-coarse_margin):
                    state["coarse_hits"].append((scale_index, similarity,
                        min(width - tw, x*coarse_scale), min(height - th, y*coarse_scale)))
                    scale_hits = [row for row in state["coarse_hits"] if row[0] == scale_index]
                    if len(scale_hits) > 512:
                        if deadline_s is not None and time.perf_counter() >= deadline_s:
                            state["scale_index"], state["coarse_cursor"] = scale_index, position_index + 1
                            return []
                        keep = set(sorted(scale_hits, key=lambda row: row[1], reverse=True)[:256])
                        state["coarse_hits"] = [row for row in state["coarse_hits"]
                            if row[0] != scale_index or row in keep]
                        if deadline_s is not None and time.perf_counter() >= deadline_s:
                            state["scale_index"], state["coarse_cursor"] = scale_index, position_index + 1
                            return []
            state["scale_index"], state["coarse_cursor"] = scale_index + 1, 0
        if state["phase"] == "coarse":
            state["phase"] = "select_refine_regions"
            state["refine_regions"] = []
        if state["phase"] == "select_refine_regions":
            regions = state["refine_regions"]
            if (description.semantic_role == "player" and
                    state.get("global_search", False)):
                if deadline_s is not None and time.perf_counter() >= deadline_s:
                    return []
                # Rank coarse peaks across scales together. The same object
                # can score poorly at a neighboring scale, so selecting an
                # independent peak for each scale can spend refinement budget
                # on repeated terrain while missing the best cross-scale cue.
                ranked = sorted(state["coarse_hits"], key=lambda row: row[1],
                                reverse=True)
                if ranked:
                    _, _, center_x, center_y = ranked[0]
                    for scale_index, scale in enumerate(scales):
                        tw = max(8, round(template.width * scale))
                        th = max(8, round(template.height * scale))
                        if tw <= width and th <= height:
                            margin_x, margin_y = (tw + 1) // 2 + 2, (th + 1) // 2 + 2
                            regions.append((scale_index,
                                max(0, center_y-margin_y),
                                min(height-th, center_y+margin_y),
                                max(0, center_x-margin_x),
                                min(width-tw, center_x+margin_x)))
                state["region_scale_cursor"] = len(scales)
                state["player_regions_built"] = True
            # Coarse hits overlap heavily. Keep enough distinct peaks for
            # several objects while bounding the expensive full-resolution
            # refinement work for each scale.
            # A player-role definition represents one controlled entity. Keep
            # a few candidates to tolerate coarse-ranking noise while avoiding
            # refining many unrelated terrain textures for a single player.
            max_peaks = 1 if description.semantic_role == "player" else 8
            while (not state.get("player_regions_built", False) and
                   int(state["region_scale_cursor"]) < len(scales)):
                scale_index = int(state["region_scale_cursor"])
                if deadline_s is not None and time.perf_counter() >= deadline_s:
                    return []
                tw = max(8, round(template.width*scales[scale_index]))
                th = max(8, round(template.height*scales[scale_index]))
                if tw > width or th > height:
                    state["region_scale_cursor"] = scale_index + 1
                    continue
                if state.get("region_hits") is None:
                    scale_hits = [row for row in state["coarse_hits"] if row[0] == scale_index]
                    scale_hits.sort(key=lambda row: row[1], reverse=True)
                    if deadline_s is not None and time.perf_counter() >= deadline_s:
                        return []
                    state["region_hits"] = scale_hits
                hits = state["region_hits"]
                peaks = state["region_peaks"]
                while int(state["region_hit_cursor"]) < len(hits):
                    if deadline_s is not None and time.perf_counter() >= deadline_s:
                        return []
                    _, _, x, y = hits[int(state["region_hit_cursor"])]
                    state["region_hit_cursor"] = int(state["region_hit_cursor"]) + 1
                    nearby = [index for index, peak in enumerate(peaks)
                        if math.dist((x, y), (peak[0], peak[1])) <= max(tw, th)*.9]
                    if nearby:
                        # Preserve the full coarse-hit cluster around a peak.
                        # A slightly lower-scoring hit can still be closer to
                        # the true object edge after image resampling.
                        index = nearby[0]
                        px, py, x0, y0, x1, y1 = peaks[index]
                        peaks[index] = (px, py, min(x0, x), min(y0, y),
                                        max(x1, x), max(y1, y))
                    elif len(peaks) < max_peaks:
                        peaks.append((x, y, x, y, x, y))
                while int(state["region_peak_cursor"]) < len(peaks):
                    if deadline_s is not None and time.perf_counter() >= deadline_s:
                        return []
                    cx, cy, cluster_x0, cluster_y0, cluster_x1, cluster_y1 = peaks[
                        int(state["region_peak_cursor"])]
                    # Coarse grid spacing is half a half-resolution template;
                    # localization error is therefore at most roughly a
                    # quarter of a target template. Refine that bounded
                    # neighborhood instead of multiplying work by four.
                    # Coarse positions now advance by one quarter-resolution
                    # template (roughly half an original template width).
                    # Refine the complete nearest-grid cell so objects close
                    # to borders or between grid positions remain detectable.
                    margin_x, margin_y = max(1, (tw + 1) // 2 + 2), max(1, (th + 1) // 2 + 2)
                    regions.append((scale_index,
                        max(0, cluster_y0-margin_y), min(height-th, cluster_y1+margin_y),
                        max(0, cluster_x0-margin_x), min(width-tw, cluster_x1+margin_x)))
                    state["region_peak_cursor"] = int(state["region_peak_cursor"]) + 1
                state["region_scale_cursor"] = scale_index + 1
                state["region_hits"] = None
                state["region_hit_cursor"] = 0
                state["region_peaks"] = []
                state["region_peak_cursor"] = 0
            state["phase"] = "build_refine"
        if state["phase"] == "build_refine":
            regions = state.get("refine_regions") or []
            while int(state["region_cursor"]) < len(regions):
                if deadline_s is not None and time.perf_counter() >= deadline_s:
                    return []
                scale_index, y0, y1, x0, x1 = regions[int(state["region_cursor"])]
                cell_cursor = int(state["cell_cursor"])
                columns = max(0, x1-x0+1)
                area = columns * max(0, y1-y0+1)
                while cell_cursor < area:
                    if deadline_s is not None and time.perf_counter() >= deadline_s:
                        state["cell_cursor"] = cell_cursor
                        return []
                    y, x = divmod(cell_cursor, columns) if columns else (0, 0)
                    point = (scale_index, x0+x, y0+y)
                    if point not in state["refine_seen"]:
                        state["refine_seen"].add(point)
                        state["refine_points"].append(point)
                    cell_cursor += 1
                state["region_cursor"] = int(state["region_cursor"]) + 1
                state["cell_cursor"] = 0
            state["phase"] = "refine"
        roi_pixels = prepared.get("roi_pixels")
        if roi_pixels is None:
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                return []
            roi_pixels = roi.load()
            prepared["roi_pixels"] = roi_pixels
        for point_index in range(int(state["refine_cursor"]), len(state.get("refine_points", ()))):
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                state["refine_cursor"] = point_index
                return []
            scale_index, x, y = state["refine_points"][point_index]
            scale_data = prepared_scales[scale_index]
            tw, th = scale_data["size"]
            pixels = roi_pixels
            patch_samples = [pixels[x+sx, y+sy]
                             for sx, sy in scale_data["verify_offsets"]]
            expected = scale_data["verify_samples"]
            diff = sum(abs(a-b) for a, b in zip(patch_samples, expected)) / len(expected)
            patch_mean = sum(patch_samples) / len(patch_samples)
            pstd = math.sqrt(sum((value-patch_mean)**2 for value in patch_samples) /
                             len(patch_samples))
            tstd = scale_data["verify_std"]
            contrast = (1.0 if tstd < 1.0
                else min(pstd, tstd) / max(pstd, tstd, 1.0))
            similarity = (1.0-diff/255.0) * contrast
            area = tw*th
            component = VisualComponent(area, (x,y,x+tw,y+th), (x+tw/2,y+th/2), similarity, (x,y))
            # Global player reacquisition searches large, highly repetitive
            # scenes. Use a modest global confidence floor to reject the
            # strongest retained-frame terrain matches, while keeping enough
            # tolerance for JPEG and gameplay appearance changes.
            effective_threshold = max(description.template_threshold,
                max(.55, description.template_threshold - .15)
                if description.semantic_role == "player" and
                    state.get("local_track_search", False) else
                description.template_threshold)
            # Template geometry already defines the candidate's pixel bounds.
            # LLM-supplied component area limits are measured on the visible
            # foreground object, while this crop may include transparent or
            # contextual padding; applying component-area limits here can
            # reject every valid match (especially after frame downscaling).
            if similarity >= effective_threshold:
                # The template crop is the identity evidence. Its rectangle may
                # include padding or a nearby reticle even when the described
                # entity shape is roundish/vertical; applying component-shape
                # filters to that crop would reject an otherwise exact match.
                state["detections"].append(VisualComponent(area,
                    (x+offset_x,y+offset_y,x+tw+offset_x,y+th+offset_y),
                    (x+tw/2+offset_x,y+th/2+offset_y), similarity, (x+offset_x,y+offset_y)))
                if len(state["detections"]) > 512:
                    if deadline_s is not None and time.perf_counter() >= deadline_s:
                        state["refine_cursor"] = point_index + 1
                        return []
                    state["detections"] = sorted(state["detections"],
                        key=lambda row: row.confidence, reverse=True)[:256]
                    if deadline_s is not None and time.perf_counter() >= deadline_s:
                        state["refine_cursor"] = point_index + 1
                        return []
        state["refine_cursor"] = len(state.get("refine_points", ()))
        detections = state["detections"]
        if state.get("nms_sorted") is None:
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                state["phase"] = "nms"
                return []
            state["nms_sorted"] = sorted(detections, key=lambda row: row.confidence, reverse=True)
            state["phase"] = "nms"
        kept = state["nms_kept"]
        ordered = state["nms_sorted"]
        while int(state["nms_cursor"]) < len(ordered):
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                return []
            item = ordered[int(state["nms_cursor"])]
            state["nms_cursor"] = int(state["nms_cursor"]) + 1
            x0,y0,x1,y1 = item.bbox
            overlaps = False
            for prior in kept:
                if deadline_s is not None and time.perf_counter() >= deadline_s:
                    state["nms_cursor"] = max(0, int(state["nms_cursor"])-1)
                    return []
                a0,b0,a1,b1 = prior.bbox
                intersection = max(0,min(x1,a1)-max(x0,a0))*max(0,min(y1,b1)-max(y0,b0))
                if intersection / max(1, min(item.area, prior.area)) > .5:
                    overlaps = True; break
            if not overlaps:
                kept.append(item)
            if len(kept) >= 16:
                break
        state["complete"] = True
        return list(kept)

    @staticmethod
    def _template_matches_native(roi: Image.Image, template: Image.Image,
                                 description: VisualEntityDescription,
                                 offset_x: int, offset_y: int,
                                 deadline_s: float | None, state: dict[str, Any],
                                 prepared: dict[str, Any], *,
                                 roi_rgb: Image.Image | None = None,
                                 template_rgb: Image.Image | None = None) -> list[VisualComponent]:
        """Full-region OpenCV correlation with resumable scale-level work."""
        global_player_search = bool(state.get("global_search", False) and
                                    description.semantic_role == "player")
        scales = (1.0,) if global_player_search else (.8, 1.0, 1.25)
        state.setdefault("diagnostics", {}).update({
            "processing_size": [int(roi.width), int(roi.height)],
            "match_scale_count": len(scales),
        })
        if "native_roi" not in prepared:
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                return []
            prepared["native_roi"] = np.asarray(roi, dtype=np.uint8)
        source = prepared["native_roi"]
        template_base = np.asarray(template, dtype=np.uint8)
        source_rgb = (np.asarray(roi_rgb, dtype=np.uint8) if roi_rgb is not None else None)
        template_rgb_base = (np.asarray(template_rgb, dtype=np.uint8)
                             if template_rgb is not None else None)
        # The retained F07 miss reproduced on the global reacquisition pass:
        # grayscale correlation treated a similarly bright floor tile as the
        # player. Keep seeded and track-local matching semantics unchanged.
        chromatic_template = bool(state.get("global_search", False) and
            template_rgb_base is not None and
            float(np.mean(np.max(template_rgb_base, axis=2).astype(np.int16) -
                          np.min(template_rgb_base, axis=2).astype(np.int16))) >= 10.0)
        scale_data = prepared.setdefault("native_scales", {})
        detections = state.setdefault("native_detections", [])
        index = int(state.setdefault("native_scale_index", 0))
        for scale_index in range(index, len(scales)):
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                state["native_scale_index"] = scale_index
                return []
            cached = scale_data.get(scale_index)
            if cached is None:
                factor = scales[scale_index]
                tw, th = max(8, round(template.width * factor)), max(8, round(template.height * factor))
                if tw > source.shape[1] or th > source.shape[0]:
                    scale_data[scale_index] = {"skipped": True}
                    continue
                interpolation = cv2.INTER_AREA if factor < 1 else cv2.INTER_LINEAR
                resized = cv2.resize(template_base, (tw, th), interpolation=interpolation)
                resized_rgb = (cv2.resize(template_rgb_base, (tw, th), interpolation=interpolation)
                               if template_rgb_base is not None else None)
                scale_data[scale_index] = {"template": resized, "template_rgb": resized_rgb,
                    "size": (tw, th)}
                cached = scale_data[scale_index]
            if cached.get("skipped"):
                state["native_scale_index"] = scale_index + 1
                continue
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                state["native_scale_index"] = scale_index
                return []
            target = cached["template"]
            tw, th = cached["size"]
            # Normalized cross-correlation preserves the existing absolute
            # appearance contract better than zero-mean CCOEFF for sprites
            # whose identifying detail occupies a small part of the crop.
            # Uniform templates require normalized squared error because a
            # constant template has no correlation variance.
            method = cv2.TM_CCOEFF_NORMED
            if float(np.std(target)) < 1.0:
                method = cv2.TM_SQDIFF_NORMED
            response = cv2.matchTemplate(source, target, method)
            if method == cv2.TM_SQDIFF_NORMED:
                response = 1.0 - response
            response = np.nan_to_num(response, nan=-1.0, posinf=-1.0, neginf=-1.0)
            _, maximum, _, maximum_location = cv2.minMaxLoc(response)
            threshold = float(description.template_threshold)
            # A recent, confidently tracked player is searched only in its
            # motion-predicted neighborhood. Allow modest sprite animation
            # there; global reacquisition keeps the strict threshold above.
            # This is deliberately local to the existing track and does not
            # change the grounded detector definition.
            if (description.semantic_role == "player" and
                    state.get("local_track_search", False)):
                threshold = max(.55, threshold - .15)
            declared_threshold = float(description.template_threshold)
            relaxed_global_player = bool(global_player_search and
                float(maximum) < declared_threshold)
            fallback_threshold = max(.65, declared_threshold - .15)
            peak_margin = None
            if global_player_search:
                # Animated sprites can fall below their source-template score
                # after moving away from the stale seed region. Permit a
                # bounded fallback only when the best full-frame match is
                # spatially distinctive. Nearby response pixels belong to the
                # same object and are excluded from the runner-up comparison.
                distinct = response.copy()
                radius_x, radius_y = max(1, tw // 2), max(1, th // 2)
                px, py = maximum_location
                distinct[max(0, py-radius_y):min(distinct.shape[0], py+radius_y+1),
                         max(0, px-radius_x):min(distinct.shape[1], px+radius_x+1)] = -1.0
                second_peak = float(np.max(distinct)) if distinct.size else -1.0
                peak_margin = float(maximum) - second_peak
                diagnostics = state.setdefault("diagnostics", {})
                diagnostics.update({
                    "strict_match_score": round(float(maximum), 6),
                    "second_distinct_peak_score": round(second_peak, 6),
                    "distinct_peak_margin": round(peak_margin, 6),
                    "fallback_match_threshold": round(fallback_threshold, 6),
                })
                if (float(maximum) >= (fallback_threshold if relaxed_global_player else declared_threshold)
                        and peak_margin >= .12):
                    threshold = fallback_threshold
                    diagnostics["relaxed_player_match_candidate"] = True
                else:
                    threshold = 1.1
                    diagnostics["relaxed_player_match_rejected_reason"] = (
                        "weak_match" if float(maximum) < fallback_threshold else
                        "ambiguous_global_match")
            diagnostics = state.setdefault("diagnostics", {})
            if float(maximum) >= float(diagnostics.get("maximum_match_score", -1.0)):
                diagnostics["maximum_match_score"] = round(float(maximum), 6)
                diagnostics["best_match_processing_xy"] = [
                    int(maximum_location[0] + offset_x), int(maximum_location[1] + offset_y)]
            diagnostics["match_threshold"] = round(float(threshold), 6)
            diagnostics["search_mode"] = ("local" if state.get("local_track_search") else
                "global" if state.get("global_search") else "seed_region")
            # Local maxima preserve multiple instances while suppressing broad
            # response plateaus before bounded Python-side NMS.
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                # Native work completed; retain its response so resumption does
                # not rerun the same expensive scale.
                cached["response"] = response
            else:
                cached["response"] = response
            kernel = np.ones((3, 3), dtype=np.uint8)
            peaks = cv2.dilate(response, kernel)
            ys, xs = np.where((response >= threshold) & (response >= peaks - 1e-6))
            if global_player_search and threshold <= 1.0:
                # The fallback is for a single source-grounded player identity,
                # not for collecting lookalike objects elsewhere in the scene.
                ys = np.asarray([maximum_location[1]], dtype=np.int64)
                xs = np.asarray([maximum_location[0]], dtype=np.int64)
            if len(xs):
                scores = response[ys, xs]
                if chromatic_template and source_rgb is not None:
                    color_response = cached.get("color_response")
                    if color_response is None:
                        color_method = cv2.TM_CCOEFF_NORMED
                        color_template = cached.get("template_rgb")
                        if color_template is not None and float(np.std(color_template)) < 1.0:
                            color_method = cv2.TM_SQDIFF_NORMED
                        if global_player_search:
                            # The global player path already selected and
                            # spatially validated one unique grayscale peak.
                            # Compare color only at that crop instead of
                            # correlating every color channel across the full
                            # viewport.
                            x, y = int(xs[0]), int(ys[0])
                            candidate_rgb = source_rgb[y:y + th, x:x + tw]
                            color_response = cv2.matchTemplate(candidate_rgb,
                                color_template, color_method)
                        else:
                            if deadline_s is not None and time.perf_counter() >= deadline_s:
                                state["native_scale_index"] = scale_index
                                return []
                            color_response = cv2.matchTemplate(source_rgb,
                                color_template, color_method)
                        if color_method == cv2.TM_SQDIFF_NORMED:
                            color_response = 1.0 - color_response
                        color_response = np.nan_to_num(color_response, nan=-1.0,
                            posinf=-1.0, neginf=-1.0)
                        cached["color_response"] = color_response
                    color_scores = (np.asarray([float(color_response[0, 0])])
                        if global_player_search else color_response[ys, xs])
                    diagnostics = state.setdefault("diagnostics", {})
                    if len(color_scores):
                        diagnostics["best_color_match_score"] = round(float(
                            max(float(diagnostics.get("best_color_match_score", -1.0)),
                                float(np.max(color_scores)))), 6)
                    keep = color_scores >= threshold
                    diagnostics["color_matches_rejected"] = int(
                        diagnostics.get("color_matches_rejected", 0)) + int(np.count_nonzero(~keep))
                    ys, xs, scores, color_scores = (ys[keep], xs[keep], scores[keep],
                                                     color_scores[keep])
                if not len(xs):
                    state["native_scale_index"] = scale_index + 1
                    if deadline_s is not None and time.perf_counter() >= deadline_s:
                        return []
                    continue
                order = np.argsort(scores)[::-1][:256]
                area = tw * th
                # Template region dimensions, not connected-component area
                # thresholds, define the candidate geometry for this method.
                for peak in order:
                    x, y, score = int(xs[peak]), int(ys[peak]), float(scores[peak])
                    detections.append(VisualComponent(area,
                        (x+offset_x, y+offset_y, x+tw+offset_x, y+th+offset_y),
                        (x+tw/2+offset_x, y+th/2+offset_y), score,
                        (x+offset_x, y+offset_y)))
                    if relaxed_global_player:
                        state.setdefault("diagnostics", {})[
                            "relaxed_player_match_accepted"] = True
            state["native_scale_index"] = scale_index + 1
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                return []
        ordered = sorted(detections, key=lambda row: row.confidence, reverse=True)
        if description.semantic_role == "player" and state.get("global_search", False):
            distinct_player_matches: list[VisualComponent] = []
            for item in ordered:
                if all(math.dist(item.centroid, prior.centroid) >=
                       .5 * max(item.bbox[2] - item.bbox[0], item.bbox[3] - item.bbox[1],
                                prior.bbox[2] - prior.bbox[0], prior.bbox[3] - prior.bbox[1])
                       for prior in distinct_player_matches):
                    distinct_player_matches.append(item)
                if len(distinct_player_matches) >= 2:
                    break
            if (len(distinct_player_matches) >= 2 and
                    distinct_player_matches[0].confidence -
                    distinct_player_matches[1].confidence < .12):
                diagnostics = state.setdefault("diagnostics", {})
                diagnostics.update({
                    "relaxed_player_match_accepted": False,
                    "relaxed_player_match_rejected_reason": "ambiguous_global_match",
                    "best_distinct_match_score": round(
                        float(distinct_player_matches[0].confidence), 6),
                    "second_distinct_peak_score": round(
                        float(distinct_player_matches[1].confidence), 6),
                    "distinct_peak_margin": round(float(
                        distinct_player_matches[0].confidence -
                        distinct_player_matches[1].confidence), 6),
                })
                state["complete"] = True
                return []
        kept: list[VisualComponent] = []
        for item in ordered:
            x0, y0, x1, y1 = item.bbox
            overlap = False
            for prior in kept:
                a0, b0, a1, b1 = prior.bbox
                intersection = max(0, min(x1, a1)-max(x0, a0)) * max(0, min(y1, b1)-max(y0, b0))
                if intersection / max(1, min(item.area, prior.area)) > .5:
                    overlap = True
                    break
            if not overlap:
                kept.append(item)
            if len(kept) >= 16:
                break
        state["complete"] = True
        return kept

    def _associate(self, components: list[VisualComponent], description: VisualEntityDescription,
                   observation_id: str, timestamp_s: float,
                   offset_x: int = 0, offset_y: int = 0,
                   frame_id: str | int | None = None) -> list[VisualTrack]:
        forced_player_identity: str | None = None
        if description.semantic_role == "player" and len(components) == 1:
            # A single, definition-threshold appearance match after a brief
            # miss is stronger identity evidence than the motion gate. Fast
            # player motion and dropped visual frames can exceed max_distance;
            # replacing the ID in that case breaks movement and reacquisition
            # provenance. Keep this conservative: require one prior player,
            # one candidate, a fresh prior track, and the detector's full
            # declared confidence threshold.
            prior_rows = [track for track in self.tracks.values()
                if track.entity_type == description.entity_type and
                   track.semantic_role == "player"]
            if len(prior_rows) == 1:
                prior = prior_rows[0]
                age = timestamp_s - prior.last_timestamp_s
                required_score = (description.template_threshold
                    if description.recognition_method == "template" else .8)
                if (0 <= age <= .6 and prior.missed_observations <= self.max_missed and
                        components[0].confidence >= required_score):
                    forced_player_identity = prior.track_id
        # A player semantic describes one controlled entity. Component masks
        # often split its sprite into several colored fragments and may also
        # match unrelated pixels elsewhere after a full-frame reacquisition.
        # Keep a single detection: follow the predicted prior position when
        # available, otherwise prefer the largest well-formed component.
        if description.semantic_role == "player" and len(components) > 1:
            prior_rows = [track for track in self.tracks.values()
                          if track.entity_type == description.entity_type]
            if prior_rows:
                prior = max(prior_rows, key=lambda track: track.confidence)
                horizon = min(max(0.0, timestamp_s - prior.last_timestamp_s), 1.5)
                dx = prior.velocity[0] * horizon
                dy = prior.velocity[1] * horizon
                displacement = math.hypot(dx, dy)
                max_prediction = self.max_distance * .5
                if displacement > max_prediction:
                    scale = max_prediction / displacement
                    dx, dy = dx * scale, dy * scale
                predicted = (prior.centroid[0] + dx, prior.centroid[1] + dy)
                if timestamp_s - prior.last_timestamp_s > .6:
                    # A gap beyond the local prediction window invalidates
                    # positional continuity. Prefer the
                    # strongest global appearance match instead of the nearest
                    # repeated texture around the stale position.
                    strongest = max(components, key=lambda component: component.confidence)
                    required_identity_score = (description.template_threshold
                        if description.recognition_method == "template" else .8)
                    components = ([strongest] if strongest.confidence >= required_identity_score
                                  else [])
                    predicted = None
                if predicted is None:
                    pass
                else:
                    nearest = min(components, key=lambda component: math.dist(
                        (component.centroid[0] + offset_x, component.centroid[1] + offset_y),
                        predicted))
                    if math.dist((nearest.centroid[0] + offset_x,
                                  nearest.centroid[1] + offset_y), predicted) <= self.max_distance:
                        components = [nearest]
                    else:
                        # Never jump an established player identity to an
                        # unrelated same-color component. Keep the prior track
                        # temporarily missed and let bounded rediscovery provide
                        # a fresh seed if the player reappears elsewhere.
                        components = []
            else:
                components = [max(components, key=lambda item: (item.area, item.confidence))]
        # Match globally by predicted centroid, rather than letting component
        # scan order decide which prior identity gets the nearest detection.
        remaining = set(self.tracks)
        updated: dict[str, VisualTrack] = {}
        prepared = []
        for component in components:
            cx, cy = component.centroid[0] + offset_x, component.centroid[1] + offset_y
            bbox = (component.bbox[0] + offset_x, component.bbox[1] + offset_y,
                    component.bbox[2] + offset_x, component.bbox[3] + offset_y)
            prepared.append((component, cx, cy, bbox))
        pairs = []
        for component_index, (_component, cx, cy, _bbox) in enumerate(prepared):
            for track_id in remaining:
                prior_track = self.tracks[track_id]
                dt = max(0.0, timestamp_s - prior_track.last_timestamp_s)
                # Cap prediction horizon so a long occlusion cannot project a
                # track arbitrarily far across the screen.
                horizon = min(dt, 1.5)
                dx = prior_track.velocity[0] * horizon
                dy = prior_track.velocity[1] * horizon
                displacement = math.hypot(dx, dy)
                max_prediction = self.max_distance * .5
                if displacement > max_prediction:
                    scale = max_prediction / displacement
                    dx, dy = dx * scale, dy * scale
                predicted = (prior_track.centroid[0] + dx, prior_track.centroid[1] + dy)
                distance = math.dist((cx, cy), predicted)
                if track_id == forced_player_identity:
                    distance = 0.0
                if (description.semantic_role == "player" and
                        component.confidence >= (description.template_threshold
                            if description.recognition_method == "template" else .8) and
                        timestamp_s - prior_track.last_timestamp_s > .6):
                    distance = 0.0
                pairs.append((distance, component_index, track_id))
        assignments: dict[int, tuple[float, str]] = {}
        assigned_tracks: set[str] = set()
        for distance, component_index, track_id in sorted(pairs):
            if distance > self.max_distance or component_index in assignments or track_id in assigned_tracks:
                continue
            assignments[component_index] = (distance, track_id)
            assigned_tracks.add(track_id)
        for component_index, (component, cx, cy, bbox) in enumerate(prepared):
            distance, track_id = assignments.get(component_index, (float("inf"), ""))
            prior = self.tracks.get(track_id) if track_id else None
            if prior:
                dt = max(1e-3, timestamp_s - prior.last_timestamp_s)
                velocity = ((cx - prior.centroid[0]) / dt, (cy - prior.centroid[1]) / dt)
                confidence = max(.25, min(1.0, prior.confidence * .65 +
                    .2 * (1 - distance / self.max_distance) + .15 * component.confidence))
                remaining.discard(track_id)
            else:
                track_id = f"entity:{self._id_namespace}:{description.entity_type}:{self._next_id}"
                self._next_id += 1
                velocity, confidence = (0.0, 0.0), max(.25, min(1.0, .35 + .65 * component.confidence))
            updated[track_id] = VisualTrack(track_id, description.entity_type,
                description.semantic_role, bbox, (cx, cy),
                velocity, confidence, observation_id, timestamp_s,
                last_frame_id=frame_id)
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
    current_survival_s: float = 0.0
    longest_survival_s: float = 0.0
    death_count: int = 0
    recovery_count: int = 0
    restart_count: int = 0


class SurvivalAssessor:
    """Episode-local survival evidence from public indicators and visual tracks."""
    def __init__(self):
        self.reset()

    def reset(self) -> None:
        self._episode_id: str | None = None
        self._previous_health: float | None = None
        self._previous_threat_distance: float | None = None
        self._previous_threat_id: str | None = None
        self._active_since: float | None = None
        self._current_survival_s = 0.0
        self._longest_survival_s = 0.0
        self._death_count = 0
        self._was_terminal = False
        self._health_identity: tuple[str | None, int | None] = (None, None)
        self._previous_health_timestamp: float | None = None
        self._last_lifecycle_state: str | None = None
        self._recovery_count = 0
        self._restart_count = 0

    def observe(self, *, episode_id: str, timestamp_s: float, lifecycle_state: str,
                health_value: float | None = None,
                health_indicator_id: str | None = None,
                health_indicator_revision: int | None = None,
                player_position: tuple[float, float] | None = None,
                threats: list[VisualTrack] | None = None) -> SurvivalSignal:
        if episode_id != self._episode_id:
            self.reset()
            self._episode_id = episode_id
        evidence = []
        health_identity = (health_indicator_id, health_indicator_revision)
        if health_value is not None and self._health_identity != (None, None) and health_identity != self._health_identity:
            self._previous_health = None
            evidence.append("health indicator identity or revision changed; baseline reset")
        if health_value is not None and self._previous_health_timestamp is not None and timestamp_s < self._previous_health_timestamp:
            health_value = None
            evidence.append("obsolete health measurement ignored")
        if health_value is not None:
            self._health_identity = health_identity
        if lifecycle_state == "active":
            if self._active_since is None:
                self._active_since = timestamp_s
            self._current_survival_s = max(0.0, timestamp_s - self._active_since)
            self._longest_survival_s = max(self._longest_survival_s, self._current_survival_s)
        else:
            self._active_since = None
            self._current_survival_s = 0.0
        health_delta = (health_value - self._previous_health
                        if health_value is not None and self._previous_health is not None else None)
        health_loss = health_delta is not None and health_delta < 0
        if health_delta is not None:
            evidence.append(f"health_delta={health_delta:.4f}")
        closest = None
        closest_id = None
        if player_position is not None and threats:
            eligible = [track for track in threats if track.confidence >= .35 and
                        track.missed_observations == 0 and
                        0 <= timestamp_s - track.last_timestamp_s <= 1.0]
            if eligible:
                nearest = min(eligible, key=lambda track: math.dist(player_position, track.centroid))
                closest = math.dist(player_position, nearest.centroid)
                closest_id = nearest.track_id
                evidence.append(f"nearest_threat_distance={closest:.2f}px")
        closing = (closest is not None and closest_id == self._previous_threat_id and
                   self._previous_threat_distance is not None
                   and closest < self._previous_threat_distance)
        if closing:
            evidence.append("nearest threat is approaching")
        terminal = lifecycle_state in {"failure", "recovery", "recovery_exhausted"}
        death_event = lifecycle_state == "failure" and self._last_lifecycle_state != "failure"
        restart_event = lifecycle_state == "active" and self._last_lifecycle_state in {
            "failure", "recovery", "recovery_exhausted", "title"}
        if death_event:
            self._death_count += 1
            evidence.append("confirmed failure/death transition")
        if lifecycle_state == "recovery" and self._last_lifecycle_state != "recovery":
            self._recovery_count += 1
        if restart_event:
            self._restart_count += 1
            self._previous_health = None
            self._previous_health_timestamp = None
            evidence.append("active gameplay restarted")
        if terminal and not self._was_terminal:
            evidence.append(f"lifecycle={lifecycle_state}")
        self._was_terminal = terminal
        if terminal:
            self._previous_health = None
            self._previous_health_timestamp = None
        elif lifecycle_state == "active" and health_value is not None:
            self._previous_health = health_value
            self._previous_health_timestamp = timestamp_s
        self._previous_threat_distance = closest
        self._previous_threat_id = closest_id
        self._last_lifecycle_state = lifecycle_state
        return SurvivalSignal(health_delta, health_loss, closest, closing,
            bool(death_event or restart_event),
            self._longest_survival_s, tuple(evidence), self._current_survival_s,
            self._longest_survival_s, self._death_count, self._recovery_count,
            self._restart_count)
