"""Episode-local visual entity descriptions and lightweight CPU tracking."""
from __future__ import annotations

from dataclasses import dataclass, field
import math
import logging
import re
import time
import uuid
from typing import Any

from PIL import Image, ImageChops, ImageFilter, ImageStat

from .perception import VisualComponent, color_mask, connected_components

SEMANTIC_ROLES = frozenset({"player", "target", "resource", "threat", "interactable",
                            "objective", "obstacle", "environment"})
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

    @classmethod
    def from_mapping(cls, raw: dict[str, Any], *, observation_id: str,
                     source_screenshot: str) -> "VisualEntityDescription":
        required = {"entity_type", "semantic_role", "source_observation_id",
                    "visual_evidence", "search_region", "recognition_method",
                    "min_area", "max_area", "applicability"}
        optional = {"color_ranges", "color_space", "shape", "template_region", "template_threshold"}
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
            shape, method, max_area, source_screenshot if method == "template" else None,
            tuple(template_region) if template_region else None,
            float(threshold), evidence, tuple(states))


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
        self._id_namespace = uuid.uuid4().hex[:10]
        self._template_progress: dict[str, dict[str, Any]] = {}

    def reset(self) -> None:
        self.tracks.clear()
        self._next_id = 1
        self._template_progress.clear()

    def update(self, image: Image.Image, description: VisualEntityDescription, *,
               observation_id: str, timestamp_s: float, scene_id: str | None = None,
               deadline_s: float | None = None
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
        if description.recognition_method == "template":
            progress = self._template_progress.setdefault(description.entity_type, {})
            components = self._template_matches(image, description, offset_x, offset_y,
                deadline_s=deadline_s, progress=progress)
            if not progress.get("complete", False):
                return list(self.tracks.values())
            self._template_progress.pop(description.entity_type, None)
            return self._associate(components, description, observation_id, timestamp_s)
        if description.recognition_method == "edges":
            edges = image.convert("L").filter(ImageFilter.FIND_EDGES)
            threshold = 32
            mask = edges.point([255 if value >= threshold else 0 for value in range(256)])
        elif description.recognition_method == "color" and description.color_ranges:
            mask = color_mask(image, description.color_ranges, color_space=description.color_space)
        else:
            return list(self.tracks.values())
        components = connected_components(mask, min_area=description.min_area, max_components=128)
        components = [component for component in components
            if (description.max_area is None or component.area <= description.max_area)
            and self._shape_matches(component, description.shape)]
        return self._associate(components, description, observation_id, timestamp_s,
                               offset_x, offset_y)

    @staticmethod
    def _shape_matches(component: VisualComponent, shape: str) -> bool:
        if shape == "any":
            return True
        x0, y0, x1, y1 = component.bbox
        width, height = max(1, x1-x0), max(1, y1-y0)
        ratio = width / height
        occupancy = component.area / (width * height)
        if shape == "square":
            return .7 <= ratio <= 1.43 and occupancy >= .45
        if shape == "horizontal":
            return ratio >= 1.5
        if shape == "vertical":
            return ratio <= 2 / 3
        if shape == "roundish":
            return .75 <= ratio <= 1.33 and occupancy >= .45
        return False

    @staticmethod
    def _template_matches(image: Image.Image, description: VisualEntityDescription,
                          offset_x: int, offset_y: int,
                          deadline_s: float | None = None,
                          progress: dict[str, Any] | None = None) -> list[VisualComponent]:
        if not description.template_screenshot or not description.template_region:
            if progress is not None:
                progress["complete"] = True
            return []
        from .perception import OBSERVATION_IMAGE_CACHE
        template_image = OBSERVATION_IMAGE_CACHE.load(description.template_screenshot)
        tx, ty, tw, th = description.template_region
        template = template_image.crop((int(tx*template_image.width), int(ty*template_image.height),
            int((tx+tw)*template_image.width), int((ty+th)*template_image.height))).convert("L")
        if not template.width or not template.height:
            return []
        roi = image.convert("L")
        width, height = roi.width, roi.height
        if width < 8 or height < 8:
            return []
        coarse_roi = roi.resize((max(1, width // 2), max(1, height // 2)), Image.Resampling.BILINEAR)
        scales = (.65, .8, 1.0, 1.25, 1.5, 2.0)
        state = progress if progress is not None else {}
        signature = (width, height, description.template_screenshot, description.template_region,
                     description.template_threshold, description.min_area, description.max_area)
        if state.get("signature", signature) != signature:
            state.clear()
        state["signature"] = signature
        state.setdefault("scale_index", 0)
        state.setdefault("coarse_cursor", 0)
        state.setdefault("coarse_hits", [])
        state.setdefault("phase", "coarse")
        state.setdefault("refine_cursor", 0)
        state.setdefault("detections", [])
        state["complete"] = False
        for scale_index in range(int(state["scale_index"]), len(scales)):
            scale = scales[scale_index]
            tw, th = max(8, round(template.width*scale)), max(8, round(template.height*scale))
            if tw > width or th > height:
                state["scale_index"] = scale_index + 1; state["coarse_cursor"] = 0
                continue
            candidate = template.resize((tw, th), Image.Resampling.BILINEAR)
            coarse_candidate = candidate.resize((max(4, tw//2), max(4, th//2)), Image.Resampling.BILINEAR)
            coarse_tw, coarse_th = coarse_candidate.size
            step_x, step_y = max(1, coarse_tw//2), max(1, coarse_th//2)
            grid = [(x, y) for y in range(0, coarse_roi.height-coarse_th+1, step_y)
                    for x in range(0, coarse_roi.width-coarse_tw+1, step_x)]
            coarse_std = max(1.0, ImageStat.Stat(coarse_candidate).stddev[0])
            start = int(state["coarse_cursor"]) if scale_index == int(state["scale_index"]) else 0
            for position_index in range(start, len(grid)):
                if deadline_s is not None and time.perf_counter() >= deadline_s:
                    state["scale_index"], state["coarse_cursor"] = scale_index, position_index
                    return []
                x, y = grid[position_index]
                patch = coarse_roi.crop((x, y, x+coarse_tw, y+coarse_th))
                diff = ImageStat.Stat(ImageChops.difference(patch, coarse_candidate)).mean[0]
                patch_std = ImageStat.Stat(patch).stddev[0]
                contrast = min(coarse_std, patch_std) / max(coarse_std, patch_std, 1.0)
                similarity = (1.0-diff/255.0) * contrast
                if similarity >= max(.15, description.template_threshold-.5):
                    state["coarse_hits"].append((scale_index, similarity, x*2, y*2))
                    scale_hits = [row for row in state["coarse_hits"] if row[0] == scale_index]
                    if len(scale_hits) > 512:
                        keep = set(sorted(scale_hits, key=lambda row: row[1], reverse=True)[:256])
                        state["coarse_hits"] = [row for row in state["coarse_hits"]
                            if row[0] != scale_index or row in keep]
            state["scale_index"], state["coarse_cursor"] = scale_index + 1, 0
        if state["phase"] == "coarse":
            points = []
            for scale_index in range(len(scales)):
                tw, th = max(8, round(template.width*scales[scale_index])), max(8, round(template.height*scales[scale_index]))
                if tw > width or th > height:
                    continue
                step_x, step_y = max(1, tw//3), max(1, th//3)
                peaks = []
                for hit_scale, score, x, y in sorted(state["coarse_hits"], key=lambda row: row[1], reverse=True):
                    if hit_scale != scale_index:
                        continue
                    if all(math.dist((x,y),(px,py)) > max(tw,th)*.7 for px,py in peaks):
                        peaks.append((x,y))
                    if len(peaks) >= 48:
                        break
                for cx, cy in peaks:
                    points.extend((scale_index, x, y)
                        for y in range(max(0,cy-step_y), min(height-th,cy+step_y)+1)
                        for x in range(max(0,cx-step_x), min(width-tw,cx+step_x)+1))
            state["refine_points"] = list(dict.fromkeys(points))
            state["phase"] = "refine"
        for point_index in range(int(state["refine_cursor"]), len(state.get("refine_points", ()))):
            if deadline_s is not None and time.perf_counter() >= deadline_s:
                state["refine_cursor"] = point_index
                return []
            scale_index, x, y = state["refine_points"][point_index]
            tw, th = max(8, round(template.width*scales[scale_index])), max(8, round(template.height*scales[scale_index]))
            candidate = template.resize((tw, th), Image.Resampling.BILINEAR)
            patch = roi.crop((x, y, x+tw, y+th))
            diff = ImageStat.Stat(ImageChops.difference(patch, candidate)).mean[0]
            pstd, tstd = ImageStat.Stat(patch).stddev[0], max(1.0, ImageStat.Stat(candidate).stddev[0])
            similarity = (1.0-diff/255.0) * min(pstd,tstd)/max(pstd,tstd,1.0)
            area = tw*th
            component = VisualComponent(area, (x,y,x+tw,y+th), (x+tw/2,y+th/2), similarity, (x,y))
            if (similarity >= description.template_threshold and
                    description.min_area <= area <= (description.max_area or width*height) and
                    ObjectTracker._shape_matches(component, description.shape)):
                state["detections"].append(VisualComponent(area,
                    (x+offset_x,y+offset_y,x+tw+offset_x,y+th+offset_y),
                    (x+tw/2+offset_x,y+th/2+offset_y), similarity, (x+offset_x,y+offset_y)))
        detections = state["detections"]
        state["complete"] = True
        kept = []
        for item in sorted(detections, key=lambda row: row.confidence, reverse=True):
            x0,y0,x1,y1 = item.bbox
            overlaps = False
            for prior in kept:
                a0,b0,a1,b1 = prior.bbox
                intersection = max(0,min(x1,a1)-max(x0,a0))*max(0,min(y1,b1)-max(y0,b0))
                if intersection / max(1, min(item.area, prior.area)) > .5:
                    overlaps = True; break
            if not overlaps:
                kept.append(item)
            if len(kept) >= 16:
                break
        return kept

    def _associate(self, components: list[VisualComponent], description: VisualEntityDescription,
                   observation_id: str, timestamp_s: float,
                   offset_x: int = 0, offset_y: int = 0) -> list[VisualTrack]:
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
                confidence = max(.25, min(1.0, prior.confidence * .65 +
                    .2 * (1 - distance / self.max_distance) + .15 * component.confidence))
                remaining.discard(track_id)
            else:
                track_id = f"entity:{self._id_namespace}:{description.entity_type}:{self._next_id}"
                self._next_id += 1
                velocity, confidence = (0.0, 0.0), max(.25, min(1.0, .35 + .65 * component.confidence))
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
