"""Episode-local colour components and short-range track association."""
from dataclasses import dataclass, replace
from collections import deque
import hashlib
from itertools import count
from math import ceil, dist, exp, floor, hypot, pi, sqrt
from time import monotonic, perf_counter

import cv2
import numpy as np
from scipy.spatial import cKDTree

HUES = {
    "red": ((0, 9), (171, 179)), "orange": ((10, 23),),
    "yellow": ((24, 36),), "green": ((37, 86),), "cyan": ((87, 101),),
    "blue": ((102, 128),), "purple": ((129, 151),), "pink": ((152, 170),),
    "brown": ((4, 23),),
}
COLOURS = (*HUES, "white", "gray", "black")
DESCRIPTOR_CONFIDENCE_MIN = .63
SHAPES = ("round", "rectangular", "elongated")
SIZES = ("tiny", "small", "medium", "large")
SIZE_DIMENSION_RANGES = {
    "tiny": (0.0, .04), "small": (.025, .13),
    "medium": (.07, .30), "large": (.20, .80),
}
MAX_APPEARANCE_DESCRIPTORS = 12
MAX_APPEARANCE_EXAMPLES = 4
MIN_SHAPE_COMPATIBILITY = {"round": .28, "rectangular": .65, "elongated": .58}
MIN_TEMPLATE_VARIANCE = 4.0
MIN_COMPONENT_AREA_PX = 18
MIN_COMPONENT_AREA_FRACTION = .000008


@dataclass(frozen=True)
class Object:
    id: int
    point: tuple[float, float]
    size: float
    confidence: float
    displacement: tuple[float, float] | None
    velocity: tuple[float, float] = (0.0, 0.0)
    age: int = 1
    last_observed_at: float | None = None
    position_uncertainty: float = 0.0
    velocity_uncertainty: float = 0.0
    state_covariance: tuple[float, ...] = ()
    process_noise: float = 25.0
    filtered_point: tuple[float, float] | None = None
    bbox: tuple[int, int, int, int] | None = None
    appearance_similarity: float | None = None
    object_type: str | None = None
    gameplay_role: str | None = None
    semantic_behaviour: str | None = None
    semantic_priority: float | None = None
    semantic_action: str | None = None
    semantic_class_id: str | None = None
    semantic_alternatives: tuple[str, ...] = ()
    detector_provenance: tuple | None = None
    appearance_signature: tuple[float, ...] | None = None
    displacement_start_at: float | None = None
    displacement_end_at: float | None = None
    component_id: int | None = None
    observation_id: str | None = None
    source_observation_id: str | None = None
    detected_at: float | None = None
    reused_unchanged: bool = False

    def predicted_point(self, seconds):
        seconds = max(0.0, float(seconds))
        anchor = self.filtered_point or self.point
        return tuple(value + speed * seconds for value, speed in
                     zip(anchor, self.velocity))

    def forecast_uncertainty(self, seconds):
        """Return position sigma growth from covariance propagation to `seconds`."""
        dt = max(0.0, float(seconds))
        if len(self.state_covariance) == 6:
            px, py, vx, vy, cross_x, cross_y = self.state_covariance
        else:
            px = py = self.position_uncertainty ** 2
            vx = vy = self.velocity_uncertainty ** 2
            cross_x = cross_y = 0.0
        process = max(0.0, self.process_noise) * dt ** 4 / 4.0
        future_x = max(0.0, px + 2 * dt * cross_x + dt ** 2 * vx + process)
        future_y = max(0.0, py + 2 * dt * cross_y + dt ** 2 * vy + process)
        future_sigma = sqrt((future_x + future_y) / 2.0)
        current_sigma = self.position_uncertainty or sqrt(max(0.0, (px + py) / 2.0))
        return max(0.0, future_sigma - current_sigma)


@dataclass
class _TrackState:
    identifier: int
    state: np.ndarray
    covariance: np.ndarray
    timestamp: float
    last_observed_at: float
    last_observed_point: tuple[float, float]
    size: float
    confidence: float
    bbox: tuple[int, int, int, int] = (0, 0, 0, 0)
    age: int = 1
    missed: int = 0
    process_noise: float = 25.0
    measurement_noise: float = 9.0
    confidence_size_floor: float = 18.0

    def predict(self, timestamp):
        dt = max(0.0, float(timestamp) - self.timestamp)
        if dt:
            previous_position = tuple(float(value) for value in self.state[:2, 0])
            transition = np.array(((1, 0, dt, 0), (0, 1, 0, dt),
                                   (0, 0, 1, 0), (0, 0, 0, 1)), dtype=float)
            q = self.process_noise
            block = np.array(((dt ** 4 / 4, dt ** 3 / 2),
                              (dt ** 3 / 2, dt ** 2)), dtype=float) * q
            noise = np.zeros((4, 4), dtype=float)
            noise[np.ix_((0, 2), (0, 2))] = block
            noise[np.ix_((1, 3), (1, 3))] = block
            self.state = transition @ self.state
            self.covariance = transition @ self.covariance @ transition.T + noise
            self.timestamp = float(timestamp)
            dx = float(self.state[0, 0]) - previous_position[0]
            dy = float(self.state[1, 0]) - previous_position[1]
            x, y, width, height = self.bbox
            self.bbox = (int(round(x + dx)), int(round(y + dy)), width, height)
        return tuple(float(value) for value in self.state[:2, 0])

    def update(self, point, size, confidence, timestamp, bbox=None):
        measurement = np.asarray(point, dtype=float).reshape(2, 1)
        observation = np.array(((1, 0, 0, 0), (0, 1, 0, 0)), dtype=float)
        noise = np.eye(2, dtype=float) * self.measurement_noise
        innovation = measurement - observation @ self.state
        innovation_covariance = observation @ self.covariance @ observation.T + noise
        gain = self.covariance @ observation.T @ np.linalg.inv(innovation_covariance)
        self.state = self.state + gain @ innovation
        residual = np.eye(4) - gain @ observation
        self.covariance = (residual @ self.covariance @ residual.T +
                           gain @ noise @ gain.T)
        self.covariance = (self.covariance + self.covariance.T) * .5
        self.last_observed_point = tuple(map(float, point))
        self.last_observed_at = float(timestamp)
        self.timestamp = float(timestamp)
        self.size = float(size)
        self.confidence = float(confidence)
        if bbox is not None:
            self.bbox = tuple(int(value) for value in bbox)
        self.age += 1
        self.missed = 0

    def as_object(self, displacement=None, measured_point=None,
                  appearance_similarity=None, displacement_start_at=None,
                  displacement_end_at=None):
        position_sigma = sqrt(max(0.0, float(np.trace(self.covariance[:2, :2]) / 2)))
        velocity_sigma = sqrt(max(0.0, float(np.trace(self.covariance[2:, 2:]) / 2)))
        confidence = self.confidence * exp(-position_sigma / max(
            self.confidence_size_floor, self.size * 1.5))
        point = (tuple(float(value) for value in self.state[:2, 0])
            if measured_point is None else tuple(map(float, measured_point)))
        return Object(self.identifier, point, self.size,
            max(.05, min(.99, confidence)), displacement,
            tuple(float(value) for value in self.state[2:, 0]), self.age,
            self.last_observed_at, position_sigma, velocity_sigma,
            (float(self.covariance[0, 0]), float(self.covariance[1, 1]),
             float(self.covariance[2, 2]), float(self.covariance[3, 3]),
             float(self.covariance[0, 2]), float(self.covariance[1, 3])),
            filtered_point=tuple(float(value) for value in self.state[:2, 0]),
            bbox=self.bbox, appearance_similarity=appearance_similarity,
            displacement_start_at=displacement_start_at,
            displacement_end_at=displacement_end_at,
            process_noise=self.process_noise)


class Detector:
    def __init__(self):
        self.tracks = {}
        self.dormant = {}
        self.ids = count(1)
        self._states = {}
        self._last_timestamp = None
        # Time is the reacquisition bound. An observation-count cutoff is too
        # short for animated or briefly occluded sprites at variable FPS.
        self.max_missed_observations = 2
        self.max_dormant_seconds = 2.5
        self.appearance_templates = {}
        self.track_appearance_templates = {}
        self._last_identifier = 0
        self.component_ids = count(1_000_000_001)
        self.component_memory = {}
        self._component_identity_by_track = {}
        self._last_component_identifier = 1_000_000_000
        self._component_ids_by_frame_bbox = {}
        self._component_boxes_by_frame_id = {}
        self._registered_component_spatial_cache = {}
        self._component_memory_match_cache = {}
        self._component_prediction_radius_cache = {}
        self._component_prediction_radius_cache_observation = None
        self._next_component_spatial_bucket_id = 1
        self._component_frame_token = None
        self._source_frame_fingerprint_cache = {}
        self._source_frame_fingerprint_observation = None
        self._last_registry_expiration_token = None
        self._next_frame_context_id = 1
        self._component_registry_observation_by_colour = {}
        self._component_registry_source_fingerprint = {}
        self._component_registry_tracking_by_colour = {}
        self.component_id_aliases = {}
        self.environment_regions = {}
        self._environment_component_snapshots = {}
        self._next_environment_region_id = 1
        self._component_geometry_cache = {}
        self.lightweight_component_records = {}
        self.camera_displacement = None
        self._shared_working_frame_token = None
        self._shared_working_frame = None
        self._shared_working_hsv = None
        self._shared_source_frame = None
        self.incremental_detection_enabled = True
        self.incremental_full_reconcile_interval = 20
        # Full-resolution descriptor scans and downscaled shared-component
        # scans are separate image streams. Keep their frame-delta histories
        # independent while sharing physical component memory and identities.
        self._incremental_frame_streams = {}
        self._incremental_view_metadata = {}

    def __deepcopy__(self, memo):
        """Copy episode-local tracker state while rebuilding its ID counter."""
        import copy
        clone = type(self)()
        memo[id(self)] = clone
        for name in ("tracks", "dormant", "_states", "_last_timestamp",
                     "max_missed_observations", "max_dormant_seconds",
                     "appearance_templates", "track_appearance_templates",
                     "_last_identifier", "component_memory",
                     "_component_identity_by_track",
                     "_last_component_identifier", "_component_ids_by_frame_bbox",
                     "_component_boxes_by_frame_id",
                     "_registered_component_spatial_cache",
                     "_component_memory_match_cache",
                     "_component_frame_token",
                     "_source_frame_fingerprint_cache",
                     "_source_frame_fingerprint_observation",
                     "_last_registry_expiration_token",
                     "_next_frame_context_id",
                     "_component_registry_observation_by_colour",
                     "_component_registry_source_fingerprint",
                     "_component_registry_tracking_by_colour",
                     "component_id_aliases", "environment_regions",
                     "_component_prediction_radius_cache",
                     "_component_prediction_radius_cache_observation",
                     "_next_component_spatial_bucket_id",
                     "_environment_component_snapshots",
                     "_component_geometry_cache",
                     "lightweight_component_records",
                     "_next_environment_region_id",
                     "_shared_working_frame_token", "_shared_working_frame",
                     "_shared_working_hsv", "_shared_source_frame",
                     "incremental_detection_enabled",
                     "incremental_full_reconcile_interval",
                     "_incremental_frame_streams",
                     "_incremental_view_metadata"):
            setattr(clone, name, copy.deepcopy(getattr(self, name), memo))
        clone.ids = count(clone._last_identifier + 1)
        clone.component_ids = count(clone._last_component_identifier + 1)
        return clone

    def _invalidate_component_memory_index(self, colour):
        """Invalidate one colour's persistent identity index and prediction radii."""
        self._component_memory_match_cache.pop(colour, None)
        self._component_prediction_radius_cache = {
            key: value for key, value in
            self._component_prediction_radius_cache.items()
            if key[0] != colour}

    def _clear_observation_scoped_caches(self, observation_token):
        if observation_token == self._source_frame_fingerprint_observation:
            return
        self._source_frame_fingerprint_observation = observation_token
        self._source_frame_fingerprint_cache.clear()
        self._component_memory_match_cache.clear()
        self._component_prediction_radius_cache.clear()
        self._component_prediction_radius_cache_observation = observation_token

    @staticmethod
    def _component_box_similarity(first, second):
        """Return overlap and normalized center/size differences for two boxes."""
        ax, ay, aw, ah = (float(value) for value in first)
        bx, by, bw, bh = (float(value) for value in second)
        ix1, iy1 = max(ax, bx), max(ay, by)
        ix2, iy2 = min(ax + aw, bx + bw), min(ay + ah, by + bh)
        intersection = max(0.0, ix2 - ix1) * max(0.0, iy2 - iy1)
        union = aw * ah + bw * bh - intersection
        overlap = intersection / union if union > 0.0 else 0.0
        distance = float(np.hypot(ax + aw * .5 - bx - bw * .5,
            ay + ah * .5 - by - bh * .5))
        scale = max(1.0, float(max(aw, ah, bw, bh)))
        size_error = (abs(np.log(max(1.0, aw) / max(1.0, bw))) +
            abs(np.log(max(1.0, ah) / max(1.0, bh))))
        return overlap, distance, scale, size_error

    def _nearby_component_memory(self, colour, bbox, *, now=None,
            observation_id=None):
        """Return an exact superset of colour-compatible spatial memory matches."""
        cache = self._component_memory_match_cache
        observation_token = (("id", str(observation_id))
            if observation_id is not None else
            ("timestamp", float(now)) if now is not None else ("none",))
        if observation_token != self._component_prediction_radius_cache_observation:
            self._component_prediction_radius_cache.clear()
            self._component_prediction_radius_cache_observation = observation_token
        if colour not in cache:
            buckets = {}
            for component_id, record in self.component_memory.items():
                if record.get("colour") != colour:
                    continue
                previous_seen = record.get("last_seen_observation")
                if (now is not None and isinstance(previous_seen, (int, float)) and
                        float(now) - float(previous_seen) > self.max_dormant_seconds):
                    continue
                previous_bbox = tuple(record.get("bbox") or ())
                if len(previous_bbox) != 4:
                    continue
                max_dimension = max(1.0, float(previous_bbox[2]),
                    float(previous_bbox[3]))
                bucket = int(np.ceil(np.log2(max_dimension)))
                buckets.setdefault(bucket, []).append((int(component_id),
                    previous_bbox, record.get("last_seen_observation_id")))
            indexed = []
            for bucket, rows in sorted(buckets.items()):
                boxes = np.asarray([row[1] for row in rows], dtype=float)
                centres = boxes[:, :2] + boxes[:, 2:] * .5
                bucket_id = self._next_component_spatial_bucket_id
                self._next_component_spatial_bucket_id += 1
                indexed.append((bucket_id, float(2 ** bucket), rows,
                    cKDTree(centres)))
            cache[colour] = tuple(indexed)
            self._invalidate_component_memory_index(colour)
            cache[colour] = tuple(indexed)

        x, y, width, height = (float(value) for value in bbox)
        centre = (x + width * .5, y + height * .5)
        current_dimension = max(width, height)
        selected = {}
        for bucket_id, bucket_dimension, rows, tree in cache[colour]:
            overlap_radius = hypot((width + bucket_dimension) * .5,
                (height + bucket_dimension) * .5)
            gate_radius = max(18.0, .75 * max(current_dimension, bucket_dimension))
            frame_dimensions = getattr(self,
                "_component_association_frame_dimensions", (0, 0))
            gate_radius = max(gate_radius, .09 * max(frame_dimensions))
            # Tracking predictions can legitimately move farther than the
            # geometry-only identity gate between observations. Keep indexed
            # lookup as a conservative superset of both gates.
            radius_cache_key = (colour, bucket_id, observation_token)
            prediction_radius = self._component_prediction_radius_cache.get(
                radius_cache_key)
            if prediction_radius is None:
                prediction_radius = 0.0
                if now is not None:
                    for component_id, _previous_bbox, _previous_observation_id in rows:
                        record = self.component_memory.get(component_id, {})
                        state = record.get("tracking_state")
                        if isinstance(state, _TrackState):
                            dt = max(0.0, float(now) - float(state.timestamp))
                            velocity = hypot(float(state.state[2, 0]),
                                float(state.state[3, 0]))
                            prediction_radius = max(prediction_radius,
                                velocity * dt + 4.0 * max(0, int(state.missed)))
                self._component_prediction_radius_cache[radius_cache_key] = \
                    prediction_radius
            gate_radius = max(gate_radius, prediction_radius)
            radius = max(overlap_radius, gate_radius +
                .5 * max(current_dimension, bucket_dimension))
            for index in tree.query_ball_point(centre, radius):
                component_id, previous_bbox, previous_observation_id = rows[index]
                selected[component_id] = (previous_bbox, previous_observation_id)
        return tuple((component_id, *row) for component_id, row in sorted(
            selected.items()))

    def _previous_component_view(self, descriptor):
        """Rebuild a transient descriptor view from persistent component records."""
        metadata = self._incremental_view_metadata.get(descriptor)
        if metadata is None:
            return None
        token = metadata["cache_token"]
        rows = []
        for component_id in metadata["component_ids"]:
            record = self.component_memory.get(component_id)
            view = (record.get("detector_views", {}).get(descriptor)
                if record is not None else None)
            if not isinstance(view, dict) or view.get("cache_token") != token:
                return None
            rows.append(view)
        return {**metadata,
            "candidates": tuple(row["candidate"] for row in rows),
            "appearance": {row["candidate"][4]: row["appearance"] for row in rows},
            "origins": {row["candidate"][4]: row["origin"] for row in rows},
            "objects": tuple(row["object"] for row in rows)}

    @staticmethod
    def _view_key(descriptor, bgr, coordinate_scale):
        """Scope cached detector views to their image and coordinate system."""
        return (tuple(descriptor), tuple(map(int, bgr.shape)), bgr.dtype.str,
            tuple(float(value) for value in coordinate_scale))

    @staticmethod
    def _tracking_key(descriptor, bgr, coordinate_scale):
        """Keep track state separate when one descriptor uses different scales."""
        scale = tuple(float(value) for value in coordinate_scale)
        if scale == (1.0, 1.0):
            return tuple(descriptor)
        return (tuple(descriptor), tuple(map(int, bgr.shape)), bgr.dtype.str, scale)

    def _reconcile_component_ids(self, retained_id, superseded_id):
        """Move every registry reference to one surviving physical identity."""
        retained_id, superseded_id = int(retained_id), int(superseded_id)
        retained_id = self._resolve_component_alias(retained_id)
        superseded_id = self._resolve_component_alias(superseded_id)
        if retained_id == superseded_id:
            return
        retained = self.component_memory.get(retained_id)
        superseded = self.component_memory.get(superseded_id)
        affected_colours = {record.get("colour") for record in
            (retained, superseded) if record is not None and
            record.get("colour") is not None}
        if retained is None:
            retained = {"component_id": retained_id}
            self.component_memory[retained_id] = retained
        if superseded is not None:
            for field in ("descriptors", "llm_descriptors"):
                values = list(retained.get(field, ()))
                values.extend(value for value in superseded.get(field, ())
                    if value not in values)
                if values:
                    retained[field] = tuple(values)
            if (retained.get("llm_descriptor") is None and
                    superseded.get("llm_descriptor") is not None):
                retained["llm_descriptor"] = superseded["llm_descriptor"]
            if superseded.get("group_member_component_ids") is not None:
                group_members = list(retained.get("group_member_component_ids", ()))
                group_members.extend(value for value in
                    superseded["group_member_component_ids"]
                    if value not in group_members)
                retained["group_member_component_ids"] = tuple(sorted(set(
                    retained_id if value == superseded_id else value
                    for value in group_members)))
            for field in ("semantics", "visual_attributes", "detector_views",
                    "descriptor_evaluations", "descriptor_last_seen"):
                merged = dict(superseded.get(field) or {})
                merged.update(retained.get(field) or {})
                if merged:
                    retained[field] = merged
            if (retained.get("tracking_state") is None or
                    float(superseded.get("physical_observation_timestamp", -1)) >
                    float(retained.get("physical_observation_timestamp", -1))):
                retained["tracking_state"] = superseded.get("tracking_state")
            if (retained.get("physical_object") is None or
                    float(superseded.get("physical_observation_timestamp", -1)) >
                    float(retained.get("physical_observation_timestamp", -1))):
                retained["physical_object"] = superseded.get("physical_object")
                for field in ("physical_observation_id",
                        "physical_observation_timestamp",
                        "physical_frame_context_id", "registered_displacement",
                        "registered_displacement_start_at",
                        "registered_displacement_end_at", "bbox", "colour",
                        "pixel_area", "stationary_observation_count",
                        "screen_stationary", "camera_relative_stationary"):
                    if field in superseded:
                        retained[field] = superseded[field]
            retained.setdefault("first_seen_observation",
                superseded.get("first_seen_observation"))
            if superseded.get("last_seen_observation", -float("inf")) > \
                    retained.get("last_seen_observation", -float("inf")):
                for field in ("last_seen_observation", "last_seen_observation_id",
                        "source_observation_id", "detected_at"):
                    if field in superseded:
                        retained[field] = superseded[field]
            retained["visual_revision"] = max(
                int(retained.get("visual_revision", 0)),
                int(superseded.get("visual_revision", 0)))
        for track_key, component_id in tuple(self._component_identity_by_track.items()):
            if component_id == superseded_id:
                self._component_identity_by_track[track_key] = retained_id
        self.component_id_aliases[superseded_id] = retained_id
        for frame_key, component_id in tuple(self._component_ids_by_frame_bbox.items()):
            if component_id == superseded_id:
                self._component_ids_by_frame_bbox[frame_key] = retained_id
        boxes = self._component_boxes_by_frame_id.pop(superseded_id, [])
        retained_boxes = self._component_boxes_by_frame_id.setdefault(retained_id, [])
        retained_boxes.extend(box for box in boxes if box not in retained_boxes)
        for metadata in self._incremental_view_metadata.values():
            component_ids = metadata.get("component_ids")
            if component_ids is not None:
                metadata["component_ids"] = tuple(dict.fromkeys(
                    retained_id if item == superseded_id else item
                    for item in component_ids))
        for stream in self._incremental_frame_streams.values():
            context = stream.get("context")
            if context is None:
                continue
            for rows in context.get("registered_component_extractions", {}).values():
                for row in rows.values():
                    if row.get("component_id") == superseded_id:
                        row["component_id"] = retained_id
                        row["record"] = retained
        for record in self.component_memory.values():
            members = record.get("group_member_component_ids")
            if members is not None:
                record["group_member_component_ids"] = tuple(sorted(set(
                    retained_id if item == superseded_id else item
                    for item in members)))
            physical = record.get("physical_object")
            if isinstance(physical, Object) and physical.component_id == superseded_id:
                record["physical_object"] = replace(physical,
                    component_id=retained_id)
            for view in (record.get("detector_views") or {}).values():
                cached_object = view.get("object") if isinstance(view, dict) else None
                if isinstance(cached_object, Object) and \
                        cached_object.component_id == superseded_id:
                    view["object"] = replace(cached_object,
                        component_id=retained_id)
        for region in self.environment_regions.values():
            members = region.get("component_ids")
            if members is not None:
                region["component_ids"] = tuple(sorted(set(
                    retained_id if item == superseded_id else item
                    for item in members)))
        for track_key, objects in self.tracks.items():
            self.tracks[track_key] = [replace(item, component_id=retained_id)
                if isinstance(item, Object) and item.component_id == superseded_id
                else item for item in objects]
        for track_key, dormant in self.dormant.items():
            self.dormant[track_key] = {
                identifier: (replace(item, component_id=retained_id)
                    if isinstance(item, Object) and item.component_id == superseded_id
                    else item, missed)
                for identifier, (item, missed) in dormant.items()}
        self.component_memory.pop(superseded_id, None)
        retained["component_id"] = retained_id
        self._registered_component_spatial_cache.clear()
        for colour in affected_colours:
            self._invalidate_component_memory_index(colour)

    def _resolve_component_alias(self, component_id):
        """Follow identity reconciliation links to the authoritative ID."""
        component_id = int(component_id)
        trail = []
        while component_id in self.component_id_aliases:
            trail.append(component_id)
            component_id = int(self.component_id_aliases[component_id])
        for alias in trail:
            self.component_id_aliases[alias] = component_id
        return component_id

    def _component_id_for(self, descriptor, track_id, bbox, *, now=None,
            observation_id=None):
        """Associate descriptor tracks with one persistent physical component."""
        descriptor = tuple(descriptor)
        track_key = (descriptor, int(track_id))
        colour = descriptor[0] if descriptor else None
        bbox = tuple(int(value) for value in bbox)
        registered_component_id = self._registered_component_id_for(colour, bbox)
        if registered_component_id is not None:
            previous = self._component_identity_by_track.get(track_key)
            if (previous is not None and
                    self._resolve_component_alias(previous) != registered_component_id):
                self._reconcile_component_ids(previous, registered_component_id)
                registered_component_id = self._resolve_component_alias(previous)
            self._component_identity_by_track[track_key] = registered_component_id
            self._component_ids_by_frame_bbox[(colour, bbox)] = registered_component_id
            return registered_component_id
        component_id = self._component_identity_by_track.get(track_key)
        if component_id is not None:
            component_id = self._resolve_component_alias(component_id)
            self._component_identity_by_track[track_key] = component_id
        if component_id is not None:
            record = self.component_memory.get(component_id)
            if record is not None and record.get("colour") not in (None, colour):
                self._component_identity_by_track.pop(track_key, None)
                component_id = None
        if component_id is not None:
            occupied_boxes = self._component_boxes_by_frame_id.get(component_id, ())
            if any(not self._component_occupancy_matches(bbox, occupied)
                    for occupied in occupied_boxes):
                self._component_identity_by_track.pop(track_key, None)
                component_id = None
            else:
                frame_key = (colour, bbox)
                registered_id = self._component_ids_by_frame_bbox.get(frame_key)
                if registered_id is not None and registered_id != component_id:
                    self._reconcile_component_ids(component_id, registered_id)
                self._component_ids_by_frame_bbox[frame_key] = component_id
                boxes = self._component_boxes_by_frame_id.setdefault(component_id, [])
                if bbox not in boxes:
                    boxes.append(bbox)
                return component_id
        registered_component_id = self._registered_component_id_for(colour, bbox)
        if registered_component_id is not None:
            self._component_identity_by_track[track_key] = registered_component_id
            return registered_component_id
        frame_key = (colour, bbox)
        frame_component_id = self._component_ids_by_frame_bbox.get(frame_key)
        if not self._component_boxes_by_frame_id and self._component_ids_by_frame_bbox:
            for (frame_colour, frame_bbox), existing_id in \
                    self._component_ids_by_frame_bbox.items():
                if frame_colour == colour:
                    self._component_boxes_by_frame_id.setdefault(existing_id, []).append(
                        frame_bbox)
        if component_id is None:
            component_id = frame_component_id
            if component_id is None:
                current_observation_id = (str(observation_id)
                    if observation_id is not None else None)
                matches = []
                for existing_id, previous_bbox, previous_observation_id in \
                        self._nearby_component_memory(colour, bbox, now=now,
                            observation_id=observation_id):
                    record = self.component_memory.get(existing_id)
                    if record is None or record.get("component_kind") == "group":
                        continue
                    overlap, distance, scale, size_error = \
                        self._component_box_similarity(bbox, previous_bbox)
                    same_observation = (current_observation_id is not None and
                        previous_observation_id == current_observation_id)
                    gate = max(4.0, .12 * scale) if same_observation else max(
                        18.0, .75 * scale)
                    if distance > gate and overlap < (.20 if same_observation else .08):
                        continue
                    if size_error > (1.35 if same_observation else 1.8):
                        continue
                    # A distinct component already seen at this observation may
                    # not reuse the same ID unless its own current box matches.
                    occupied_boxes = self._component_boxes_by_frame_id.get(
                        existing_id, ())
                    occupied_elsewhere = any(
                        not self._component_occupancy_matches(bbox, occupied)
                        for occupied in occupied_boxes)
                    if occupied_elsewhere:
                        continue
                    score = (1.0 - overlap + distance / max(1.0, gate) +
                        .25 * size_error)
                    matches.append((score, int(existing_id)))
                if matches:
                    component_id = min(matches)[1]
                else:
                    component_id = next(self.component_ids)
                    self._last_component_identifier = component_id
            self._component_identity_by_track[track_key] = component_id
        self._component_ids_by_frame_bbox[frame_key] = component_id
        boxes = self._component_boxes_by_frame_id.setdefault(component_id, [])
        if bbox not in boxes:
            boxes.append(bbox)
        return component_id

    def _expire_track_identity(self, identifier):
        """Remove every descriptor alias for a shared physical track."""
        identifier = int(identifier)
        for states in self._states.values():
            states.pop(identifier, None)
        for track_key in tuple(self._component_identity_by_track):
            if track_key[1] == identifier:
                self._component_identity_by_track.pop(track_key, None)
        for template_key in tuple(self.track_appearance_templates):
            if template_key[1] == identifier:
                self.track_appearance_templates.pop(template_key, None)

    def _expire_component_registry(self, now):
        """Expire descriptor aliases and physical records on separate clocks."""
        now = float(now)
        removed_colours = set()
        for component_id, record in tuple(self.component_memory.items()):
            descriptor_last_seen = dict(record.get("descriptor_last_seen") or {})
            expired_descriptors = {descriptor for descriptor, last_seen in
                descriptor_last_seen.items()
                if now - float(last_seen) > self.max_dormant_seconds}
            if expired_descriptors:
                record["descriptors"] = tuple(descriptor for descriptor in
                    record.get("descriptors", ())
                    if descriptor not in expired_descriptors)
                record["llm_descriptors"] = tuple(descriptor for descriptor in
                    record.get("llm_descriptors", ())
                    if descriptor not in expired_descriptors)
                for descriptor in expired_descriptors:
                    record["descriptor_last_seen"].pop(descriptor, None)
                    record.get("descriptor_evaluations", {}).pop(descriptor, None)
                    for track_key, mapped_id in tuple(
                            self._component_identity_by_track.items()):
                        if track_key[0] == descriptor and mapped_id == component_id:
                            self._component_identity_by_track.pop(track_key, None)
                    for state_key, states in tuple(self._states.items()):
                        state_descriptor = (state_key[0] if isinstance(state_key,
                            tuple) and state_key and isinstance(state_key[0], tuple)
                            else state_key)
                        if state_descriptor == descriptor:
                            tracking_state = record.get("tracking_state")
                            if tracking_state is not None:
                                states.pop(tracking_state.identifier, None)
                    self.track_appearance_templates.pop((descriptor,
                        getattr(record.get("tracking_state"), "identifier", -1)), None)
                    for view_key in tuple(record.get("detector_views", {})):
                        if view_key and view_key[0] == descriptor:
                            record["detector_views"].pop(view_key, None)
                            self._incremental_view_metadata.pop(view_key, None)
                if record.get("descriptor") in expired_descriptors:
                    remaining = record.get("descriptors", ())
                    record["descriptor"] = remaining[0] if remaining else None
                for track_key, objects in self.tracks.items():
                    key_descriptor = (track_key[0] if isinstance(track_key,
                        tuple) and track_key and isinstance(track_key[0], tuple)
                        else track_key)
                    if key_descriptor == descriptor:
                        self.tracks[track_key] = [item for item in objects
                            if item.component_id != component_id]
                for track_key, dormant in self.dormant.items():
                    key_descriptor = (track_key[0] if isinstance(track_key,
                        tuple) and track_key and isinstance(track_key[0], tuple)
                        else track_key)
                    if key_descriptor == descriptor:
                        self.dormant[track_key] = {identifier: value
                            for identifier, value in dormant.items()
                            if value[0].component_id != component_id}

            last_seen = float(record.get("last_seen_observation", now))
            if now - last_seen <= self.max_dormant_seconds:
                continue
            if record.get("colour") is not None:
                removed_colours.add(record["colour"])
            tracking_state = record.get("tracking_state")
            physical = record.get("physical_object")
            tracking_id = getattr(tracking_state, "identifier", None)
            if tracking_id is None and isinstance(physical, Object):
                tracking_id = physical.id
            if tracking_id is not None:
                self._expire_track_identity(tracking_id)
            for frame_key, mapped_id in tuple(self._component_ids_by_frame_bbox.items()):
                if mapped_id == component_id:
                    self._component_ids_by_frame_bbox.pop(frame_key, None)
            self._component_boxes_by_frame_id.pop(component_id, None)
            self._registered_component_spatial_cache.clear()
            for metadata in self._incremental_view_metadata.values():
                component_ids = metadata.get("component_ids")
                if component_ids is not None:
                    metadata["component_ids"] = tuple(value for value in
                        component_ids if value != component_id)
            for track_key, objects in self.tracks.items():
                self.tracks[track_key] = [item for item in objects
                    if item.component_id != component_id]
            for track_key, dormant in self.dormant.items():
                self.dormant[track_key] = {identifier: value
                    for identifier, value in dormant.items()
                    if value[0].component_id != component_id}
            self.component_memory.pop(component_id, None)
            self.component_id_aliases = {source: target for source, target in
                self.component_id_aliases.items()
                if source != component_id and target != component_id}
            for other in self.component_memory.values():
                members = other.get("group_member_component_ids")
                if members is not None and component_id in members:
                    other["group_member_component_ids"] = tuple(value for value in
                        members if value != component_id)
            for region_id, region in tuple(self.environment_regions.items()):
                members = tuple(value for value in region.get("component_ids", ())
                    if value != component_id)
                if len(members) < 2:
                    self.environment_regions.pop(region_id, None)
                else:
                    region["component_ids"] = members
        registry_track_ids = {getattr(record.get("tracking_state"), "identifier", None)
            for record in self.component_memory.values()}
        for states in tuple(self._states.values()):
            for identifier, state in tuple(states.items()):
                if (identifier not in registry_track_ids and
                        now - float(state.last_observed_at) > self.max_dormant_seconds):
                    self._expire_track_identity(identifier)
        for colour in removed_colours:
            self._invalidate_component_memory_index(colour)

    @classmethod
    def _component_occupancy_matches(cls, bbox, occupied_bbox):
        """Whether two current-frame boxes can describe one physical component."""
        overlap, distance, scale, _size_error = cls._component_box_similarity(
            bbox, occupied_bbox)
        return overlap >= .58 and distance <= .25 * scale

    def _associate_physical_component_batch(self, entries, *, now, observation_id):
        """Assign one-to-one persistent identities to a selected component batch."""
        assigned = [None] * len(entries)
        by_colour = {}
        for index, (colour, bbox, _area, _kind) in enumerate(entries):
            by_colour.setdefault(colour, []).append((index, tuple(map(int, bbox))))
        current_id = str(observation_id) if observation_id is not None else None
        for colour, rows in by_colour.items():
            if rows:
                self._nearby_component_memory(colour, rows[0][1], now=now,
                    observation_id=observation_id)
            used_ids = set()
            unmatched = []
            for index, bbox in rows:
                exact = self._component_ids_by_frame_bbox.get((colour, bbox))
                if exact is not None:
                    exact = self._resolve_component_alias(exact)
                    assigned[index] = exact
                    used_ids.add(exact)
                else:
                    unmatched.append((index, bbox))
            identity_ids = set()
            candidate_edges = [[] for _ in unmatched]
            for local_index, (_index, bbox) in enumerate(unmatched):
                for identity, previous_bbox, previous_observation_id in \
                        self._nearby_component_memory(colour, bbox, now=now,
                            observation_id=observation_id):
                    if identity in used_ids or self.component_memory.get(identity, {}).get(
                            "component_kind") == "group":
                        continue
                    overlap, distance, scale, size_error = \
                        self._component_box_similarity(bbox, previous_bbox)
                    same_observation = (current_id is not None and
                        previous_observation_id == current_id)
                    gate = max(4.0, .12 * scale) if same_observation else max(
                        18.0, .75 * scale)
                    record = self.component_memory.get(identity, {})
                    predicted_distance = distance
                    physical = record.get("physical_object")
                    last_seen = record.get("last_seen_observation")
                    if (not same_observation and isinstance(physical, Object) and
                            isinstance(last_seen, (int, float))):
                        predicted = physical.predicted_point(max(0.0,
                            float(now) - float(last_seen)))
                        observed = (bbox[0] + bbox[2] * .5,
                            bbox[1] + bbox[3] * .5)
                        predicted_distance = dist(predicted, observed)
                    state = record.get("tracking_state")
                    if (not same_observation and isinstance(state, _TrackState)):
                        state_dt = max(0.0, float(now) - float(state.timestamp))
                        predicted = (float(state.state[0, 0]) +
                            float(state.state[2, 0]) * state_dt,
                            float(state.state[1, 0]) +
                            float(state.state[3, 0]) * state_dt)
                        observed = (bbox[0] + bbox[2] * .5,
                            bbox[1] + bbox[3] * .5)
                        predicted_distance = min(predicted_distance,
                            dist(predicted, observed))
                    tracking_gate = max(18.0, .09 * max(
                        getattr(self, "_component_association_frame_dimensions",
                            (0, 0)))) \
                        if isinstance(state, _TrackState) and not same_observation \
                        else gate
                    if isinstance(state, _TrackState) and not same_observation:
                        tracking_gate += 2.0  # source-pixel rounding tolerance
                    if isinstance(state, _TrackState) and not same_observation:
                        tracking_gate += 4.0 * max(0, int(state.missed))
                    size_limit = (2.0 * np.log(3.0)
                        if isinstance(state, _TrackState) and not same_observation
                        else (1.35 if same_observation else 1.8))
                    if (min(distance, predicted_distance) > tracking_gate and
                            overlap < (.20 if same_observation else .08)) or \
                            size_error > size_limit:
                        continue
                    if any(not self._component_occupancy_matches(bbox, occupied)
                            for occupied in self._component_boxes_by_frame_id.get(
                                identity, ())):
                        continue
                    size_cost = (100.0 * size_error
                        if isinstance(state, _TrackState) and not same_observation
                        else .25 * size_error)
                    cost = (1.0 - overlap +
                        predicted_distance / max(1.0, tracking_gate) +
                        size_cost)
                    identity_ids.add(identity)
                    candidate_edges[local_index].append((identity, cost))
            identity_order = sorted(identity_ids)
            identity_index = {identity: index for index, identity in
                enumerate(identity_order)}
            compact_edges = [[(identity_index[identity], cost)
                for identity, cost in edges] for edges in candidate_edges]
            matches = (self._local_assignment(compact_edges)
                if identity_order and any(compact_edges) else {})
            for local_index, identity_idx in matches.items():
                assigned[unmatched[local_index][0]] = identity_order[identity_idx]
                used_ids.add(identity_order[identity_idx])
            for index, _bbox in unmatched:
                if assigned[index] is None:
                    assigned[index] = next(self.component_ids)
                    self._last_component_identifier = assigned[index]
        return assigned

    def _register_physical_component(self, colour, bbox, *, area, now,
            observation_id, visual_fingerprint=None, component_kind="colour",
            assigned_component_id=None, frame_context_id=None,
            lightweight_registration=False):
        """Associate one extracted component and update its physical registry row."""
        bbox = tuple(int(value) for value in bbox)
        frame_key = (colour, bbox)
        component_id = (self._resolve_component_alias(assigned_component_id)
            if assigned_component_id is not None else
            self._component_ids_by_frame_bbox.get(frame_key))
        if component_id is not None:
            component_id = self._resolve_component_alias(component_id)
        if component_id is None:
            current_observation_id = (str(observation_id)
                if observation_id is not None else None)
            matches = []
            for existing_id, previous_bbox, previous_observation_id in \
                    self._nearby_component_memory(colour, bbox, now=now,
                        observation_id=observation_id):
                if self.component_memory.get(existing_id, {}).get(
                        "component_kind") == "group":
                    continue
                overlap, distance, scale, size_error = \
                    self._component_box_similarity(bbox, previous_bbox)
                same_observation = (current_observation_id is not None and
                    previous_observation_id == current_observation_id)
                record = self.component_memory.get(existing_id, {})
                predicted_distance = distance
                physical = record.get("physical_object")
                last_seen = record.get("last_seen_observation")
                if (not same_observation and isinstance(physical, Object) and
                        isinstance(last_seen, (int, float))):
                    predicted = physical.predicted_point(max(0.0,
                        float(now) - float(last_seen)))
                    observed_point = (bbox[0] + bbox[2] * .5,
                        bbox[1] + bbox[3] * .5)
                    predicted_distance = dist(predicted, observed_point)
                gate = max(4.0, .12 * scale) if same_observation else max(
                    18.0, .75 * scale)
                if (min(distance, predicted_distance) > gate and
                        overlap < (.20 if same_observation else .08)):
                    continue
                if size_error > (1.35 if same_observation else 1.8):
                    continue
                occupied_boxes = self._component_boxes_by_frame_id.get(
                    existing_id, ())
                if any(not self._component_occupancy_matches(bbox, occupied)
                        for occupied in occupied_boxes):
                    continue
                score = (1.0 - overlap + min(distance, predicted_distance) /
                    max(1.0, gate) +
                    .25 * size_error)
                matches.append((score, int(existing_id)))
            if matches:
                component_id = min(matches)[1]
            else:
                component_id = next(self.component_ids)
                self._last_component_identifier = component_id
        self._component_ids_by_frame_bbox[frame_key] = component_id
        boxes = self._component_boxes_by_frame_id.setdefault(component_id, [])
        if bbox not in boxes:
            boxes.append(bbox)
        current_observation_id = (str(observation_id)
            if observation_id is not None else None)
        record_is_new = component_id not in self.component_memory
        record = self.component_memory.setdefault(component_id, {
            "component_id": component_id, "bbox": bbox, "colour": colour,
            "component_kind": component_kind,
            "descriptor": None, "llm_descriptor": None, "descriptors": (),
            "first_seen_observation": current_observation_id or now,
            "last_seen_observation": now,
            "last_seen_observation_id": current_observation_id,
            "semantics": {},
        })
        previous_bbox = tuple(record.get("bbox") or ())
        previous_colour = record.get("colour")
        persistent_geometry_changed = (record_is_new or not previous_bbox or
            previous_bbox != bbox or
            previous_colour != colour)
        previous_area = record.get("pixel_area")
        previous_fingerprint = record.get("visual_fingerprint")
        previous_seen_at = record.get("component_observation_timestamp")
        previous_seen_id = record.get("component_observation_id")
        previous_lightweight_position = record.get("lightweight_position")
        previous_lightweight_timestamp = record.get(
            "lightweight_observation_timestamp")
        previous_lightweight_id = record.get("lightweight_observation_id")
        same_physical_observation = (previous_seen_id == current_observation_id
            if current_observation_id is not None else
            previous_seen_at is not None and
            float(previous_seen_at) == float(now))
        visual_changed = (previous_bbox != bbox or previous_area is None or
            int(previous_area) != int(area) or
            (previous_fingerprint is not None and visual_fingerprint is not None and
                previous_fingerprint != visual_fingerprint))
        if persistent_geometry_changed:
            self._registered_component_spatial_cache.pop(colour, None)
            self._invalidate_component_memory_index(colour)
            if previous_colour is not None and previous_colour != colour:
                self._registered_component_spatial_cache.pop(previous_colour, None)
                self._invalidate_component_memory_index(previous_colour)
        attributes = dict(record.get("visual_attributes") or {})
        if visual_changed:
            attributes["shape_features"] = None
            record.pop("descriptor_evaluations", None)
        record["visual_revision"] = int(record.get("visual_revision", 0)) + int(
            visual_changed)
        record.update({"bbox": bbox, "colour": colour,
            "component_kind": record.get("component_kind", component_kind),
            "width": bbox[2], "height": bbox[3], "pixel_area": int(area),
            "last_seen_observation": float(now),
            "last_seen_observation_id": current_observation_id,
            "source_observation_id": current_observation_id,
            "detected_at": float(now), "registry_source": "component_extraction",
            **({"visual_fingerprint": visual_fingerprint}
                if visual_fingerprint is not None else {}),
            "visual_attributes": {**attributes, "width": bbox[2],
                "height": bbox[3], "area": int(area)}})
        previous_observation = record.get("component_observation_id")
        same_geometry = (previous_bbox == bbox and previous_area is not None and
            int(previous_area) == int(area))
        record["stationary_observation_count"] = (
            int(record.get("stationary_observation_count", 0)) + 1
            if same_geometry and previous_seen_at is not None and
                not same_physical_observation
            else 0 if not same_geometry else int(
                record.get("stationary_observation_count", 0)))
        record["screen_stationary"] = record["stationary_observation_count"] >= 2
        record["camera_relative_stationary"] = False
        record["component_observation_id"] = current_observation_id
        record["component_observation_timestamp"] = float(now)
        if (len(previous_bbox) == 4 and previous_seen_at is not None and
                not same_physical_observation):
            old_point = (previous_bbox[0] + previous_bbox[2] * .5,
                previous_bbox[1] + previous_bbox[3] * .5)
            new_point = (bbox[0] + bbox[2] * .5, bbox[1] + bbox[3] * .5)
            registry_delta = (new_point[0] - old_point[0],
                new_point[1] - old_point[1])
            camera_delta = self.camera_displacement
            record["camera_relative_stationary"] = bool(camera_delta is not None and
                hypot(registry_delta[0] - float(camera_delta[0]),
                    registry_delta[1] - float(camera_delta[1])) <= 2.0)
            if not lightweight_registration:
                record["registered_displacement"] = registry_delta
                record["registered_displacement_start_at"] = float(previous_seen_at)
                record["registered_displacement_end_at"] = float(now)
        if lightweight_registration:
            new_position = (bbox[0] + bbox[2] * .5,
                bbox[1] + bbox[3] * .5)
            lightweight_same_observation = (
                previous_lightweight_id == current_observation_id
                if current_observation_id is not None else
                previous_lightweight_timestamp is not None and
                float(previous_lightweight_timestamp) == float(now))
            baseline_position = previous_lightweight_position
            baseline_timestamp = previous_lightweight_timestamp
            if baseline_position is None and len(previous_bbox) == 4 and \
                    previous_seen_at is not None and not same_physical_observation:
                baseline_position = (previous_bbox[0] + previous_bbox[2] * .5,
                    previous_bbox[1] + previous_bbox[3] * .5)
                baseline_timestamp = float(previous_seen_at)
            if not lightweight_same_observation:
                record["lightweight_previous_position"] = baseline_position
                record["lightweight_previous_timestamp"] = baseline_timestamp
            else:
                baseline_position = record.get("lightweight_previous_position")
                baseline_timestamp = record.get("lightweight_previous_timestamp")
            record["lightweight_position"] = new_position
            record["lightweight_observation_id"] = current_observation_id
            record["lightweight_observation_timestamp"] = float(now)
            record["lightweight_frame_context_id"] = (
                int(frame_context_id) if frame_context_id is not None else None)
            record["lightweight"] = True
            if baseline_position is not None and baseline_timestamp is not None and \
                    float(baseline_timestamp) < float(now):
                record["lightweight_displacement"] = (
                    float(new_position[0] - baseline_position[0]),
                    float(new_position[1] - baseline_position[1]))
                record["lightweight_displacement_start_at"] = float(baseline_timestamp)
                record["lightweight_displacement_end_at"] = float(now)
            else:
                record["lightweight_displacement"] = None
                record["lightweight_displacement_start_at"] = None
                record["lightweight_displacement_end_at"] = None
        return record

    @staticmethod
    def _visual_fingerprint(bgr, bbox, component_mask=None):
        """Fingerprint only observed component pixels, excluding its background."""
        x, y, width, height = map(int, bbox)
        crop = bgr[y:y + height, x:x + width]
        digest = hashlib.blake2b(digest_size=12)
        digest.update(np.asarray((width, height), dtype=np.int32).tobytes())
        if component_mask is None:
            digest.update(np.ascontiguousarray(crop).tobytes())
        else:
            mask = np.asarray(component_mask, dtype=bool)
            digest.update(np.packbits(mask).tobytes())
            digest.update(np.ascontiguousarray(crop[mask]).tobytes())
        return digest.digest()

    def _source_frame_fingerprint(self, bgr, frame_context, *,
            representation="source"):
        token = frame_context.get("cache_observation_token",
            frame_context.get("observation_token"))
        self._clear_observation_scoped_caches(token)
        frame_array = np.asarray(bgr)
        key = (int(frame_context["frame_context_id"]),
            (int(frame_array.shape[1]), int(frame_array.shape[0])),
            str(representation))
        cached = self._source_frame_fingerprint_cache.get(key)
        if cached is not None:
            return cached
        frame = np.ascontiguousarray(bgr)
        fingerprint = hashlib.blake2b(frame.data, digest_size=12).digest()
        self._source_frame_fingerprint_cache[key] = fingerprint
        return fingerprint

    def _register_component_sets(self, component_sets, colour, width, height,
            minimum_area, coordinate_scale, now, observation_id, frame_context,
            bgr):
        """Register extracted physical components before descriptor filtering."""
        current_observation_id = (str(observation_id)
            if observation_id is not None else None)
        self.lightweight_component_records = {key: record
            for key, record in self.lightweight_component_records.items()
            if (record.get("extraction_reference") or {}).get(
                "observation_id") == current_observation_id}
        cache = frame_context.setdefault("registered_component_extractions", {})
        scale_x, scale_y = coordinate_scale
        registered = {}
        for components, offset_x, offset_y in component_sets:
            extraction_cache_key = (id(components), colour, int(offset_x), int(offset_y),
                scale_x, scale_y)
            rows = cache.get(extraction_cache_key)
            if rows is None:
                rows = {}
                _kernel_size, count_labels, labels, stats, _centres, _mask, _geometry = components
                for index in range(1, count_labels):
                    x, y, box_width, box_height, area = map(int, stats[index])
                    if (area < minimum_area or
                            area / max(1, width * height) > .24):
                        continue
                    working_bbox = (x + int(offset_x), y + int(offset_y),
                        box_width, box_height)
                    source_bbox = (int(round(working_bbox[0] * scale_x)),
                        int(round(working_bbox[1] * scale_y)),
                        max(1, int(round(box_width * scale_x))),
                        max(1, int(round(box_height * scale_y))))
                    component_record_key = (*extraction_cache_key,
                        int(index))
                    extraction_reference = {
                        "observation_id": (str(observation_id)
                            if observation_id is not None else None),
                        "colour": colour, "working_bbox": working_bbox,
                        "coordinate_scale": (scale_x, scale_y),
                        "component_index": index,
                        "component_record_key": component_record_key}
                    extraction_key = component_record_key
                    record = {"component_id": None, "colour": colour,
                        "bbox": source_bbox,
                        "width": source_bbox[2], "height": source_bbox[3],
                        "pixel_area": int(round(area * scale_x * scale_y)),
                        "visual_attributes": {}, "lightweight": True,
                        "extraction_reference": extraction_reference}
                    rows[index] = {"component_id": None,
                        "bbox": source_bbox,
                        "working_bbox": working_bbox, "area": area,
                        "extraction_key": extraction_key,
                        "extraction_reference": extraction_reference,
                        "record": record}
                cache[extraction_cache_key] = rows
            for row in rows.values():
                if row.get("component_id") is None:
                    self.lightweight_component_records[row["extraction_key"]] = \
                        row["record"]
            registered[(id(components), int(offset_x), int(offset_y))] = rows
        return registered

    def _refresh_environment_regions(self, colour, now, observation_id):
        """Update changed stationary groups with indexed neighbourhood queries."""
        current_id = str(observation_id) if observation_id is not None else None
        components = {}
        for component_id, record in self.component_memory.items():
            if record.get("colour") != colour or record.get("component_kind") == "group":
                continue
            if (record.get("component_observation_id") != current_id and
                    (current_id is not None or record.get(
                        "component_observation_timestamp") != float(now))):
                continue
            stationarity = ("screen" if record.get("screen_stationary") else
                "camera" if record.get("camera_relative_stationary") else None)
            bbox = tuple(record.get("bbox") or ())
            if stationarity is not None and len(bbox) == 4:
                components[int(component_id)] = (record, bbox, stationarity)

        snapshots = getattr(self, "_environment_component_snapshots", {})
        previous_snapshot = snapshots.get(colour, {})
        current_snapshot = {component_id: (bbox, stationarity,
            tuple(record.get("registered_displacement") or (0.0, 0.0)))
            for component_id, (record, bbox, stationarity) in components.items()}
        changed = {component_id for component_id in
            set(previous_snapshot) | set(current_snapshot)
            if previous_snapshot.get(component_id) != current_snapshot.get(component_id)}
        old_regions = {region_id: region for region_id, region in
            self.environment_regions.items() if region.get("colour") == colour}
        if not changed:
            return
        snapshots[colour] = current_snapshot
        self._environment_component_snapshots = snapshots
        affected_region_ids = {region_id for region_id, region in old_regions.items()
            if changed.intersection(region.get("component_ids", ()))}
        affected = set(changed) & set(components)
        for region_id in affected_region_ids:
            affected.update(set(old_regions[region_id].get("component_ids", ())) &
                set(components))

        # The existing colour index bounds candidate neighbours. Exact gap and
        # geometry checks below preserve the prior consolidation thresholds.
        indexed = self._registered_component_spatial_cache.get(colour)
        if indexed is None:
            rows = [(tuple(record.get("bbox") or ()), int(component_id))
                for component_id, record in self.component_memory.items()
                if record.get("colour") == colour and
                    record.get("component_kind") != "group" and
                    len(tuple(record.get("bbox") or ())) == 4]
            if rows:
                boxes = np.asarray([row[0] for row in rows], dtype=float)
                indexed = (rows, cKDTree(boxes[:, :2] + boxes[:, 2:] * .5),
                    float(np.max(boxes[:, 2:])))
                self._registered_component_spatial_cache[colour] = indexed
        if indexed is not None:
            rows, spatial_index, maximum_dimension = indexed
            pending_neighbours = list(affected)
            visited_neighbours = set()
            while pending_neighbours:
                component_id = pending_neighbours.pop()
                if component_id in visited_neighbours:
                    continue
                visited_neighbours.add(component_id)
                if component_id not in components:
                    continue
                _record, bbox, _stationarity = components[component_id]
                centre = (bbox[0] + bbox[2] * .5, bbox[1] + bbox[3] * .5)
                radius = hypot(maximum_dimension, maximum_dimension) + max(
                    2.0, .08 * maximum_dimension)
                for row_index in spatial_index.query_ball_point(centre, radius):
                    neighbour_id = rows[row_index][1]
                    if neighbour_id in components and neighbour_id not in affected:
                        affected.add(neighbour_id)
                        pending_neighbours.append(neighbour_id)
        newly_affected_regions = {region_id for region_id, region in old_regions.items()
            if affected.intersection(region.get("component_ids", ()))}
        affected_region_ids.update(newly_affected_regions)
        for region_id in newly_affected_regions:
            affected.update(set(old_regions[region_id].get("component_ids", ())) &
                set(components))
        affected_rows = [(component_id, *components[component_id])
            for component_id in sorted(affected) if component_id in components]
        affected_row_index_by_component_id = {row[0]: index
            for index, row in enumerate(affected_rows)}
        parent = list(range(len(affected_rows)))

        def root(index):
            while parent[index] != index:
                parent[index] = parent[parent[index]]
                index = parent[index]
            return index

        def union(first, second):
            first_root, second_root = root(first), root(second)
            if first_root != second_root:
                parent[max(first_root, second_root)] = min(first_root, second_root)

        for index, (_component_id, record, bbox, stationarity) in enumerate(affected_rows):
            x, y, width, height = bbox
            candidate_ids = ()
            if indexed is not None:
                rows, spatial_index, maximum_dimension = indexed
                centre = (x + width * .5, y + height * .5)
                radius = hypot(maximum_dimension, maximum_dimension) + max(
                    2.0, .08 * maximum_dimension)
                candidate_ids = (rows[row_index][1] for row_index in
                    spatial_index.query_ball_point(centre, radius))
            for neighbour_id in candidate_ids:
                other_index = affected_row_index_by_component_id.get(neighbour_id)
                if other_index is None or other_index <= index:
                    continue
                _other_id, other_record, other_bbox, other_stationarity = \
                    affected_rows[other_index]
                if stationarity != other_stationarity:
                    continue
                ox, oy, ow, oh = other_bbox
                first_delta = record.get("registered_displacement", (0.0, 0.0))
                second_delta = other_record.get("registered_displacement", (0.0, 0.0))
                if hypot(first_delta[0] - second_delta[0],
                        first_delta[1] - second_delta[1]) > 2.5:
                    continue
                gap_x = max(0, ox - (x + width), x - (ox + ow))
                gap_y = max(0, oy - (y + height), y - (oy + oh))
                if hypot(gap_x, gap_y) > max(2.0, .08 * min(width, height, ow, oh)):
                    continue
                horizontal_neighbours = abs((x + width * .5) -
                    (ox + ow * .5)) >= abs((y + height * .5) -
                    (oy + oh * .5))
                cross_overlap = (max(0, min(y + height, oy + oh) - max(y, oy))
                    if horizontal_neighbours else
                    max(0, min(x + width, ox + ow) - max(x, ox)))
                cross_size = min(height, oh) if horizontal_neighbours else min(width, ow)
                if cross_overlap < .55 * max(1, cross_size):
                    continue
                left, top = min(x, ox), min(y, oy)
                right, bottom = max(x + width, ox + ow), max(y + height, oy + oh)
                combined_area = int(record.get("pixel_area", width * height)) + \
                    int(other_record.get("pixel_area", ow * oh))
                aspect = max((right - left) / max(1, bottom - top),
                    (bottom - top) / max(1, right - left))
                fill = combined_area / max(1, (right - left) * (bottom - top))
                if aspect < 2.2 or fill < .18:
                    continue
                union(index, other_index)
        groups = {}
        for index, row in enumerate(affected_rows):
            groups.setdefault(root(index), []).append(row)
        current_regions = {region_id: region for region_id, region in
            old_regions.items() if region_id not in affected_region_ids}
        region_candidates = []
        for members in groups.values():
            if len(members) < 2:
                continue
            member_ids = tuple(sorted(row[0] for row in members))
            boxes = [row[2] for row in members]
            left, top = min(row[0] for row in boxes), min(row[1] for row in boxes)
            right = max(row[0] + row[2] for row in boxes)
            bottom = max(row[1] + row[3] for row in boxes)
            stationarity = members[0][3]
            region_candidates.append({
                "colour": colour,
                "bbox": (left, top, right - left, bottom - top),
                "area": sum(int(row[1].get("pixel_area", 0)) for row in members),
                "component_ids": member_ids,
                "stationarity": stationarity,
                "last_seen_observation_id": current_id,
                "last_seen_observation": float(now)})

        previous = [(region_id, region) for region_id, region in
            old_regions.items() if region_id in affected_region_ids]
        retained = {}
        if region_candidates and previous:
            weights = np.zeros((len(region_candidates),
                len(previous) + len(region_candidates)), dtype=float)
            for row_index, candidate in enumerate(region_candidates):
                member_ids = set(candidate["component_ids"])
                for column, (_region_id, region) in enumerate(previous):
                    if region.get("stationarity") != candidate["stationarity"]:
                        continue
                    weights[row_index, column] = len(member_ids.intersection(
                        region.get("component_ids", ())))
            from scipy.optimize import linear_sum_assignment
            assigned_rows, assigned_columns = linear_sum_assignment(-weights)
            retained = {int(row): previous[int(column)][0]
                for row, column in zip(assigned_rows, assigned_columns)
                if column < len(previous) and weights[int(row), int(column)] > 0}
        for row_index, region in enumerate(region_candidates):
            region_id = retained.get(row_index)
            if region_id is None:
                region_id = self._next_environment_region_id
                self._next_environment_region_id += 1
            region["region_id"] = int(region_id)
            current_regions[int(region_id)] = region
        self.environment_regions = {region_id: region for region_id, region in
            self.environment_regions.items() if region.get("colour") != colour}
        self.environment_regions.update(current_regions)

    def _component_group_id_for(self, descriptor, track_id, bbox, *, area,
            shape_features, member_ids, now, observation_id, visual_fingerprint):
        """Keep grouped fragment detections in the component lifecycle."""
        descriptor = tuple(descriptor)
        track_key = (descriptor, int(track_id))
        component_id = self._component_identity_by_track.get(track_key)
        record = self.component_memory.get(component_id)
        occupied_boxes = self._component_boxes_by_frame_id.get(component_id, ())
        if any(not self._component_occupancy_matches(bbox, occupied)
                for occupied in occupied_boxes):
            self._component_identity_by_track.pop(track_key, None)
            component_id = None
            record = None
        if record is None or record.get("component_kind") != "group":
            component_id = None
            matches = []
            member_ids = set(map(int, member_ids))
            for existing_id, candidate in self.component_memory.items():
                if (candidate.get("component_kind") != "group" or
                        float(now) - float(candidate.get("last_seen_observation", now)) >
                            self.max_dormant_seconds):
                    continue
                previous_bbox = tuple(candidate.get("bbox") or ())
                if len(previous_bbox) != 4:
                    continue
                overlap, distance, scale, size_error = \
                    self._component_box_similarity(bbox, previous_bbox)
                occupied_boxes = self._component_boxes_by_frame_id.get(
                    existing_id, ())
                if any(not self._component_occupancy_matches(bbox, occupied)
                        for occupied in occupied_boxes):
                    continue
                gate = max(18.0, .75 * scale)
                if (distance > gate and overlap < .08) or size_error > 1.8:
                    continue
                previous_members = set(map(int,
                    candidate.get("group_member_component_ids", ())))
                shared_members = len(member_ids & previous_members)
                if (member_ids and previous_members and not shared_members and
                        overlap < .45):
                    continue
                member_mismatch = (1.0 - shared_members / max(1,
                    min(len(member_ids), len(previous_members)))
                    if member_ids and previous_members else 1.0)
                score = (1.0 - overlap + distance / gate + .25 * size_error +
                    .5 * member_mismatch)
                matches.append((score, int(existing_id)))
            if matches:
                component_id = min(matches)[1]
            else:
                component_id = next(self.component_ids)
                self._last_component_identifier = component_id
            self._component_identity_by_track[track_key] = component_id
            record = self.component_memory.setdefault(component_id, {
                "component_id": component_id, "component_kind": "group",
                "colour": descriptor[0], "descriptor": descriptor,
                "group_descriptor": descriptor, "descriptors": (descriptor,),
                "first_seen_observation": (str(observation_id)
                    if observation_id is not None else float(now)),
                "semantics": {}})
        boxes = self._component_boxes_by_frame_id.setdefault(component_id, [])
        if tuple(map(int, bbox)) not in boxes:
            boxes.append(tuple(map(int, bbox)))
        current_id = str(observation_id) if observation_id is not None else None
        previous_bbox = tuple(record.get("bbox") or ())
        previous_area = record.get("pixel_area")
        previous_fingerprint = record.get("visual_fingerprint")
        visual_changed = (previous_bbox != tuple(bbox) or previous_area is None or
            int(previous_area) != int(area) or
            previous_fingerprint != visual_fingerprint)
        if visual_changed:
            record.pop("descriptor_evaluations", None)
        descriptors = list(record.get("descriptors", ()))
        if descriptor not in descriptors:
            descriptors.append(descriptor)
        record.update({"component_kind": "group", "group_descriptor": descriptor,
            "descriptors": tuple(descriptors),
            "group_member_component_ids": tuple(sorted(set(map(int, member_ids)))),
            "bbox": tuple(map(int, bbox)), "colour": descriptor[0],
            "width": int(bbox[2]), "height": int(bbox[3]),
            "pixel_area": int(area), "visual_fingerprint": visual_fingerprint,
            "visual_revision": int(record.get("visual_revision", 0)) +
                int(visual_changed),
            "visual_attributes": {"shape_features": shape_features,
                "width": int(bbox[2]), "height": int(bbox[3]),
                "area": int(area)},
            "last_seen_observation": float(now),
            "last_seen_observation_id": current_id,
            "source_observation_id": current_id, "detected_at": float(now),
            "registry_source": "grouped_component_extraction"})
        record.setdefault("descriptor_last_seen", {})[descriptor] = float(now)
        return component_id, record

    def _registered_component_id_for(self, colour, bbox):
        """Resolve a candidate through a cached current-frame spatial index."""
        bbox = tuple(int(value) for value in bbox)
        exact_id = self._component_ids_by_frame_bbox.get((colour, bbox))
        if exact_id is not None:
            return exact_id
        cached = self._registered_component_spatial_cache.get(colour)
        if cached is None:
            rows = [(tuple(record.get("bbox") or ()), int(component_id))
                for component_id, record in self.component_memory.items()
                if record.get("colour") == colour and
                    record.get("component_kind") != "group" and
                    len(tuple(record.get("bbox") or ())) == 4]
            if not rows:
                rows = [(registered_bbox, int(component_id))
                    for (registered_colour, registered_bbox), component_id in
                        self._component_ids_by_frame_bbox.items()
                    if registered_colour == colour]
            if not rows:
                return None
            boxes = np.asarray([row[0] for row in rows], dtype=float)
            centres = boxes[:, :2] + boxes[:, 2:] * .5
            cached = (rows, cKDTree(centres), float(np.max(boxes[:, 2:]))
                if len(boxes) else 0.0)
            self._registered_component_spatial_cache[colour] = cached
        rows, spatial_index, maximum_dimension = cached
        x, y, width, height = bbox
        centre = (x + width * .5, y + height * .5)
        # The acceptance gate is .25 * max(box dimension). This radius is an
        # exact superset of that gate for every current-frame registered box.
        radius = .25 * max(float(width), float(height), maximum_dimension)
        matches = []
        for row_index in spatial_index.query_ball_point(centre, radius):
            registered_bbox, component_id = rows[row_index]
            overlap, distance, scale, size_error = self._component_box_similarity(
                bbox, registered_bbox)
            if overlap < .58 or distance > .25 * scale or size_error > 1.35:
                continue
            matches.append((1.0 - overlap + .25 * size_error,
                int(component_id)))
        return self._resolve_component_alias(min(matches)[1]) if matches else None

    def _registered_components_may_group(self, colour, now, observation_id):
        """Check whether this observation has spatially eligible fragments."""
        current_id = str(observation_id) if observation_id is not None else None
        rows = [tuple(record.get("bbox") or ()) for record in
            self.component_memory.values() if record.get("colour") == colour and
            record.get("component_kind") != "group" and
            record.get("physical_observation_id") == current_id and
            (current_id is not None or record.get(
                "physical_observation_timestamp") == float(now))]
        rows = [row for row in rows if len(row) == 4]
        for index, (x, y, width, height) in enumerate(rows):
            first_scale = max(width, height)
            for ox, oy, ow, oh in rows[index + 1:]:
                second_scale = max(ow, oh)
                if max(first_scale, second_scale) / max(1.0,
                        min(first_scale, second_scale)) > 2.5:
                    continue
                gap_x = max(0.0, ox - (x + width), x - (ox + ow))
                gap_y = max(0.0, oy - (y + height), y - (oy + oh))
                gap_limit = max(4.0, .45 * min(hypot(width, height),
                    hypot(ow, oh)))
                if hypot(gap_x, gap_y) <= gap_limit:
                    return True
        return False

    def _registered_descriptor_view(self, bgr, descriptor, *, now,
            observation_id, appearance_cache, template_mask_cache,
            template_gray_cache, include_appearance_signature,
            pipeline_profile, profile_stage, operation_timings_ms,
            frame_context_id, coordinate_scale=(1.0, 1.0), source_hsv=None):
        """Evaluate a descriptor against registered physical observations."""
        colour, shape, size = descriptor
        scale_x, scale_y = map(float, coordinate_scale)
        source_width = max(1, int(round(bgr.shape[1] * scale_x)))
        source_height = max(1, int(round(bgr.shape[0] * scale_y)))
        if (scale_x, scale_y) == (1.0, 1.0):
            source_bgr = bgr
        elif (bgr is self._shared_working_frame and
                self._shared_source_frame is not None and
                self._shared_source_frame.shape[:2] ==
                    (source_height, source_width)):
            source_bgr = self._shared_source_frame
        else:
            source_bgr = cv2.resize(bgr, (source_width, source_height),
                interpolation=cv2.INTER_LINEAR)
        current_id = str(observation_id) if observation_id is not None else None
        rows = [(component_id, record) for component_id, record in
            self.component_memory.items() if record.get("colour") == colour and
                isinstance(record.get("physical_object"), Object) and
                record.get("physical_frame_context_id") == int(frame_context_id) and
                record.get("physical_observation_id") == current_id and
                (current_id is not None or record.get(
                    "physical_observation_timestamp") == float(now))]
        if not rows:
            return None

        started_at = perf_counter()
        frame_shape = (source_height, source_width)
        minimum_area = max(MIN_COMPONENT_AREA_PX,
            int(source_width * source_height * MIN_COMPONENT_AREA_FRACTION))
        candidates = []
        for component_id, record in rows:
            bbox = tuple(int(value) for value in (record.get("bbox") or ()))
            if len(bbox) != 4:
                continue
            box_width, box_height = bbox[2:]
            area = int(record.get("pixel_area", box_width * box_height))
            if area < minimum_area or area / max(1, source_width * source_height) > .24:
                continue
            attributes = record.get("visual_attributes") or {}
            geometry = attributes.get("shape_features")
            if shape is not None and not geometry:
                return None
            evaluation = self._cached_descriptor_evaluation(record, descriptor,
                bbox, frame_shape, geometry or (0.0, 0, 0.0))
            if not evaluation.get("accepted"):
                continue
            physical = record["physical_object"]
            candidates.append((physical.point, max(box_width, box_height), area,
                float(evaluation["confidence"]), bbox))

        candidates.sort(key=lambda row: -row[2])
        kernel_size = min(7, max(3,
            round(min(source_width, source_height) / 150) | 1))
        merge_started = perf_counter()
        candidates = self._merge_components(candidates, kernel_size)
        if operation_timings_ms is not None:
            operation_timings_ms["component_merge_ms"] = (
                operation_timings_ms.get("component_merge_ms", 0.0) +
                (perf_counter() - merge_started) * 1000.0)
        descriptor_examples = self.appearance_templates.get(descriptor, ())
        if descriptor_examples:
            if source_hsv is None:
                source_hsv = cv2.cvtColor(source_bgr, cv2.COLOR_BGR2HSV)
            candidates = self._template_candidates(source_bgr, descriptor, candidates,
                hsv=source_hsv, colour_mask_cache=template_mask_cache,
                gray_cache=template_gray_cache)

        record_by_id = {int(component_id): record for component_id, record in rows}
        group_id_by_bbox = {tuple(record.get("bbox") or ()): int(component_id)
            for component_id, record in rows
            if record.get("component_kind") == "group"}
        current = []
        for point, diameter, area, confidence, bbox in candidates:
            component_id = group_id_by_bbox.get(tuple(bbox))
            if component_id is None:
                component_id = self._registered_component_id_for(colour, bbox)
            record = record_by_id.get(component_id)
            if record is None:
                # An appearance template may discover a component missed by
                # colour segmentation. Give it an ID and a registry-owned track.
                record = self._register_physical_component(colour, bbox,
                    area=area, now=now, observation_id=observation_id,
                    visual_fingerprint=self._visual_fingerprint(source_bgr, bbox),
                    component_kind="template",
                    frame_context_id=frame_context_id)
                component_id = int(record["component_id"])
                if not (record.get("visual_attributes") or {}).get(
                        "shape_features"):
                    x, y, box_width, box_height = bbox
                    crop = source_bgr[y:y + box_height, x:x + box_width]
                    crop_hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
                    component_mask = self._colour_mask(crop_hsv, colour)
                    shape_features = self._shape_features_from_mask(component_mask)
                    record.setdefault("visual_attributes", {})[
                        "shape_features"] = shape_features
                    record.pop("descriptor_evaluations", None)
                if component_id not in record_by_id:
                    state = record.get("tracking_state")
                    if state is None:
                        identifier = next(self.ids)
                        self._last_identifier = identifier
                        state = _TrackState(identifier,
                            np.asarray((*point, 0.0, 0.0), dtype=float).reshape(4, 1),
                            np.diag((9.0, 9.0, 10_000.0, 10_000.0)), now, now,
                            tuple(map(float, point)), float(diameter),
                            float(confidence), bbox)
                        delta = None
                        start_at = None
                        end_at = None
                    elif state.last_observed_at < now:
                        start_at = state.last_observed_at
                        delta = tuple(value - old for value, old in
                            zip(point, state.last_observed_point))
                        state.update(point, diameter, confidence, now, bbox)
                        end_at = now
                    else:
                        start_at = None
                        delta = None
                        end_at = None
                    record["tracking_state"] = state
                    physical = state.as_object(delta, measured_point=point,
                        displacement_start_at=start_at, displacement_end_at=end_at)
                    physical = replace(physical, component_id=component_id,
                        observation_id=current_id, source_observation_id=current_id,
                        detected_at=float(now))
                    record.update({"physical_object": physical,
                        "physical_frame_context_id": int(frame_context_id),
                        "physical_observation_id": current_id,
                        "physical_observation_timestamp": float(now)})
                    record_by_id[component_id] = record
                else:
                    record = record_by_id[component_id]
            physical = record.get("physical_object")
            if not isinstance(physical, Object):
                return None
            if record.get("descriptor") is None:
                record["descriptor"] = descriptor
            associated_descriptors = list(record.get("descriptors", ()))
            if descriptor not in associated_descriptors:
                associated_descriptors.append(descriptor)
                record["descriptors"] = tuple(associated_descriptors)
            record.setdefault("descriptor_last_seen", {})[descriptor] = float(now)
            shared_state = record.get("tracking_state")
            if isinstance(shared_state, _TrackState):
                descriptor_tracking_key = self._tracking_key(descriptor, bgr,
                    (scale_x, scale_y))
                self._states.setdefault(descriptor_tracking_key, {})[
                    shared_state.identifier] = shared_state
                self._component_identity_by_track[(descriptor,
                    shared_state.identifier)] = int(component_id)
            track_examples = self.track_appearance_templates.get(
                (descriptor, physical.id), descriptor_examples)
            similarity = None
            signature = physical.appearance_signature
            if track_examples or include_appearance_signature:
                appearance = self._appearance_data(source_bgr, bbox, appearance_cache,
                    include_features=bool(track_examples), hsv=source_hsv,
                    gray=template_gray_cache.get(id(source_bgr)))
                signature = appearance[1]
                if track_examples:
                    similarity = self._appearance_similarity(appearance[0],
                        track_examples)
            if similarity is not None:
                confidence = min(.99, max(.05,
                    .55 * confidence + .45 * similarity))
            current.append(replace(physical, confidence=confidence,
                appearance_similarity=similarity, detector_provenance=descriptor,
                appearance_signature=signature, component_id=component_id))
            current_candidate = (point, diameter, area, confidence, bbox)
            source_observation_id = (physical.source_observation_id or
                current_id)
            cache_token = (float(now), id(bgr), current_id, (scale_x, scale_y))
            view_key = self._view_key(descriptor, bgr, (scale_x, scale_y))
            record.setdefault("detector_views", {})[view_key] = {
                "cache_token": cache_token, "candidate": current_candidate,
                "appearance": (None, signature),
                "origin": {"source_observation_id": source_observation_id,
                    "detected_at": physical.detected_at},
                "object": current[-1]}

        tracking_key = self._tracking_key(descriptor, bgr, (scale_x, scale_y))
        self.tracks[tracking_key] = current
        if current:
            frame_context = self._prepare_incremental_frame(bgr, now,
                observation_id)
            self._incremental_view_metadata[self._view_key(descriptor, bgr,
                (scale_x, scale_y))] = {"cache_token": (float(now), id(bgr), current_id,
                    (scale_x, scale_y)), "observation_id": float(now),
                "observation_token": frame_context.get("observation_token"),
                "frame_identity": id(bgr), "frame_context_id": int(
                    frame_context["frame_context_id"]),
                "coordinate_scale": (scale_x, scale_y),
                "source_observation_id": current_id,
                "detected_at": float(now),
                "component_ids": tuple(item.component_id for item in current)}
        elapsed_ms = (perf_counter() - started_at) * 1000.0
        if pipeline_profile is not None:
            pipeline_profile.setdefault(f"{profile_stage}_calls", []).append({
                "descriptor": list(descriptor), "colour": colour,
                "candidate_count": len(current), "total_duration_ms": elapsed_ms,
                "incremental_mode": "shared_component_registry",
                "reused_candidate_count": len(current), "association_ms": 0.0,
                "component_identity_matching_ms": 0.0,
                "component_identity_lookup_count": 0,
                "candidate_track_comparison_count": 0,
                "potential_candidate_track_pair_count": 0,
                "association_candidate_count": 0, "association_track_count": 0,
                "eligible_pair_count": 0})
            pipeline_profile.setdefault("p06_calls", []).append({
                "descriptor": list(descriptor), "candidate_count": len(current),
                "track_count": 0, "eligible_pair_count": 0,
                "spatial_query_ms": 0.0, "spatial_query_result_count": 0,
                "spatial_query_group_count": 0, "local_matching_ms": 0.0,
                "local_matching_edge_count": 0, "local_matching_count": 0,
                "association_algorithm": "shared_component_registry"})
        return current

    def _reuse_registered_tracking(self, bgr, descriptor, candidates, *, now,
            observation_id, appearance_cache, include_appearance_signature,
            frame_context_id, coordinate_scale=(1.0, 1.0), source_bgr=None,
            source_hsv=None, source_gray=None):
        """Resolve registered candidates independently through physical IDs."""
        colour, shape, size = descriptor
        current_id = str(observation_id) if observation_id is not None else None
        tracking_key = self._tracking_key(descriptor, bgr, coordinate_scale)
        states = self._states.setdefault(tracking_key, {})
        current = {}
        for index, (point, diameter, area, confidence, bbox) in enumerate(candidates):
            component_id = self._registered_component_id_for(colour, bbox)
            record = (self.component_memory.get(component_id)
                if component_id is not None else None)
            if record is None:
                continue
            state = record.get("tracking_state")
            same_observation = (record.get("physical_observation_id") == current_id
                if current_id is not None else
                record.get("physical_observation_timestamp") is not None and
                float(record["physical_observation_timestamp"]) == float(now))
            authoritative = record.get("physical_object")
            same_frame_context = (record.get("physical_frame_context_id") ==
                int(frame_context_id))
            if (same_observation and same_frame_context and
                    isinstance(authoritative, Object)):
                # Another descriptor has already advanced this physical
                # component for this observation. Reuse all movement fields.
                point = authoritative.point
                delta = authoritative.displacement
                displacement_start_at = authoritative.displacement_start_at
                displacement_end_at = authoritative.displacement_end_at
                if state is None:
                    state = _TrackState(int(component_id),
                        np.asarray((*point, *authoritative.velocity),
                            dtype=float).reshape(4, 1),
                        np.diag((9.0, 9.0, 10_000.0, 10_000.0)),
                        float(now), float(now), tuple(map(float, point)),
                        float(authoritative.size), float(authoritative.confidence),
                        tuple(int(value) for value in (authoritative.bbox or bbox)))
                    record["tracking_state"] = state
            elif state is None:
                state = _TrackState(int(component_id),
                    np.asarray((*point, 0.0, 0.0), dtype=float).reshape(4, 1),
                    np.diag((9.0, 9.0, 10_000.0, 10_000.0)), now, now,
                    tuple(map(float, point)), float(diameter), float(confidence),
                    tuple(int(value) for value in bbox))
                states[state.identifier] = state
                delta = None
                displacement_start_at = None
                displacement_end_at = None
                authoritative = state.as_object(measured_point=point)
            elif same_observation:
                # Changed pixels under the same observation refresh the physical
                # geometry but do not advance the shared tracker a second time.
                delta = (authoritative.displacement if
                    isinstance(authoritative, Object) else None)
                displacement_start_at = (authoritative.displacement_start_at if
                    isinstance(authoritative, Object) else None)
                displacement_end_at = (authoritative.displacement_end_at if
                    isinstance(authoritative, Object) else None)
                if not isinstance(authoritative, Object):
                    authoritative = state.as_object(delta, measured_point=point,
                        displacement_start_at=displacement_start_at,
                        displacement_end_at=displacement_end_at)
                state.state[0, 0], state.state[1, 0] = map(float, point)
                state.last_observed_point = tuple(map(float, point))
                state.bbox = tuple(map(int, bbox))
                state.size = float(diameter)
                state.confidence = float(confidence)
                authoritative = replace(authoritative, point=tuple(map(float, point)),
                    bbox=tuple(map(int, bbox)), size=float(diameter),
                    confidence=float(confidence))
            else:
                displacement_start_at = float(state.last_observed_at)
                state.predict(now)
                delta = tuple(a - b for a, b in
                    zip(point, state.last_observed_point))
                state.update(point, diameter, confidence, now, bbox)
                displacement_end_at = float(now)
                authoritative = state.as_object(delta, measured_point=point,
                    displacement_start_at=displacement_start_at,
                    displacement_end_at=displacement_end_at)
            if not (same_observation and shape is None and size is None):
                states[state.identifier] = state
            self._component_identity_by_track[(descriptor, state.identifier)] = \
                int(component_id)

            descriptor_examples = self.appearance_templates.get(descriptor, ())
            track_examples = self.track_appearance_templates.get(
                (descriptor, state.identifier), descriptor_examples)
            similarity = None
            physical = record.get("physical_object")
            signature = (physical.appearance_signature
                if isinstance(physical, Object) else None)
            if track_examples or include_appearance_signature:
                appearance = self._appearance_data(source_bgr if source_bgr is not None
                    else bgr, bbox, appearance_cache,
                    include_features=bool(track_examples), hsv=source_hsv, gray=source_gray)
                signature = appearance[1]
                if track_examples:
                    similarity = self._appearance_similarity(appearance[0],
                        track_examples)
            if similarity is not None:
                confidence = min(.99, max(.05,
                    .55 * confidence + .45 * similarity))
            if not isinstance(authoritative, Object):
                authoritative = state.as_object(delta, measured_point=point,
                    displacement_start_at=displacement_start_at,
                    displacement_end_at=displacement_end_at)
            authoritative = replace(authoritative,
                component_id=int(component_id), observation_id=current_id,
                source_observation_id=current_id, detected_at=float(now))
            current_object = replace(authoritative, confidence=confidence,
                appearance_similarity=similarity,
                detector_provenance=descriptor,
                appearance_signature=signature)
            current[index] = current_object
            if (not same_observation or not same_frame_context or
                    not isinstance(record.get("physical_object"), Object)):
                record["physical_object"] = authoritative
                record["physical_frame_context_id"] = int(frame_context_id)
            record.update({"tracking_state": state,
                "descriptor": tuple(descriptor),
                "physical_observation_id": current_id,
                "physical_observation_timestamp": float(now),
                "last_seen_observation": float(now),
                "last_seen_observation_id": current_id})
            record["descriptor_last_seen"] = {**record.get(
                "descriptor_last_seen", {}), descriptor: float(now)}
            descriptors = list(record.get("descriptors", ()))
            if descriptor not in descriptors:
                descriptors.append(descriptor)
                record["descriptors"] = tuple(descriptors)

        self.tracks[tracking_key] = [current[index] for index in sorted(current)]
        return current

    def observe_components(self, bgr, *, hsv=None, now=None, observation_id=None,
            colours=COLOURS, operation_timings_ms=None, component_cache=None,
            template_mask_cache=None, appearance_cache=None,
            template_gray_cache=None, pipeline_profile=None, profile_stage="p04",
            max_width=640, track=True, associate_lightweight=False,
            component_ids=None):
        """Return incremental component views from the shared detector collection."""
        if now is None:
            now = monotonic()
        source_height, source_width = bgr.shape[:2]
        current_id = str(observation_id) if observation_id is not None else None
        observation_token = (float(now), current_id)
        scale = (min(1.0, float(max_width) / source_width)
            if max_width is not None and source_width > max_width else 1.0)
        working_token = (id(bgr), float(now),
            None if max_width is None else int(max_width))
        frame_context = self._prepare_incremental_frame(bgr, now, observation_id)
        source_hsv = frame_context.get("source_hsv")
        if source_hsv is None:
            source_hsv = hsv if hsv is not None else cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
            frame_context["source_hsv"] = source_hsv
        source_fingerprint = self._source_frame_fingerprint(bgr, frame_context,
            representation="source")
        if scale < 1.0:
            if (working_token == self._shared_working_frame_token and
                    self._shared_source_frame is not None and
                    np.array_equal(self._shared_source_frame, bgr)):
                working, hsv = (self._shared_working_frame,
                    self._shared_working_hsv)
            else:
                working_width = max(1, int(round(source_width * scale)))
                working_height = max(1, int(round(source_height * scale)))
                working = cv2.resize(bgr, (working_width, working_height),
                    interpolation=cv2.INTER_AREA)
                hsv = cv2.cvtColor(working, cv2.COLOR_BGR2HSV)
                self._shared_working_frame_token = working_token
                self._shared_working_frame = working
                self._shared_working_hsv = hsv
                self._shared_source_frame = bgr.copy()
        else:
            working, hsv = bgr, source_hsv
        component_cache = {} if component_cache is None else component_cache
        template_mask_cache = ({} if template_mask_cache is None else
            template_mask_cache)
        appearance_cache = {} if appearance_cache is None else appearance_cache
        template_gray_cache = {} if template_gray_cache is None else template_gray_cache
        observed = []
        profile_rows = (pipeline_profile.setdefault("shared_component_calls", [])
            if pipeline_profile is not None else None)
        source_coordinate_scale = (source_width / working.shape[1],
            source_height / working.shape[0])
        allowed_component_ids = (None if component_ids is None else
            {self._resolve_component_alias(int(value))
                for value in component_ids})
        if allowed_component_ids == set():
            return ()
        for colour in colours:
            view_key = self._view_key((colour, None, None), working,
                source_coordinate_scale)
            lightweight_metadata = self._incremental_view_metadata.get(view_key)
            lightweight_cache_valid = (lightweight_metadata is not None and
                "lightweight_objects" in lightweight_metadata and
                lightweight_metadata.get("observation_token") ==
                    frame_context.get("observation_token") and
                lightweight_metadata.get("frame_context_id") ==
                    frame_context.get("frame_context_id") and
                lightweight_metadata.get("coordinate_scale") ==
                    source_coordinate_scale and
                lightweight_metadata.get("source_observation_id") == current_id)
            lightweight_cache_ready = (lightweight_cache_valid and
                lightweight_metadata.get("lightweight_association_ready") is True)
            registered_token = self._component_registry_observation_by_colour.get(
                colour)
            registered_current = (isinstance(registered_token, tuple) and
                registered_token and registered_token[0] == observation_token and
                self._component_registry_source_fingerprint.get(colour) ==
                    source_fingerprint and (track or
                    lightweight_cache_valid and (not associate_lightweight or
                        lightweight_cache_ready)) and (not track or
                    self._component_registry_tracking_by_colour.get(colour) ==
                        registered_token))
            if (not track and lightweight_cache_valid and
                    (not associate_lightweight or lightweight_cache_ready)):
                rows = list(lightweight_metadata.get("lightweight_objects", ()))
                if allowed_component_ids is not None:
                    rows = [item for item in rows if item.component_id is not None and
                        self._resolve_component_alias(int(item.component_id)) in
                            allowed_component_ids]
                observed.extend(rows)
                if profile_rows is not None:
                    profile_rows.append({"colour": colour,
                        "candidate_count": len(rows), "registry_reused": True,
                        "lightweight_association_ready": bool(
                            lightweight_cache_ready)})
                continue
            if registered_current:
                if not track:
                    rows = []
                    for view_key, metadata in self._incremental_view_metadata.items():
                        if (view_key[0] == (colour, None, None) and
                                metadata.get("observation_token") == observation_token):
                            rows.extend(metadata.get("lightweight_objects", ()))
                    observed.extend(rows)
                    if profile_rows is not None:
                        profile_rows.append({"colour": colour,
                            "candidate_count": len(rows), "registry_reused": True})
                    continue
                group_members = {int(member_id) for record in
                    self.component_memory.values()
                    if record.get("colour") == colour and
                        record.get("component_kind") == "group" and
                        record.get("physical_observation_id") == current_id
                    for member_id in record.get("group_member_component_ids", ())}
                rows = []
                for component_id, record in self.component_memory.items():
                    observation_field = ("physical_observation_id" if track else
                        "lightweight_observation_id")
                    timestamp_field = ("physical_observation_timestamp" if track else
                        "lightweight_observation_timestamp")
                    if (record.get("colour") != colour or
                            record.get(observation_field) != current_id or
                            current_id is None and record.get(
                                timestamp_field) != float(now) or
                            component_id in group_members):
                        continue
                    physical = record.get("physical_object")
                    if isinstance(physical, Object):
                        rows.append(physical)
                    elif not track and record.get("lightweight"):
                        bbox = tuple(record.get("bbox") or ())
                        if len(bbox) == 4:
                            rows.append(Object(int(component_id),
                                (bbox[0] + bbox[2] * .5,
                                 bbox[1] + bbox[3] * .5),
                                float(max(bbox[2], bbox[3])), .5, bbox=bbox,
                                component_id=int(component_id),
                                observation_id=current_id,
                                source_observation_id=current_id,
                                detected_at=float(now)))
                if allowed_component_ids is not None:
                    rows = [item for item in rows if item.component_id is not None and
                        self._resolve_component_alias(int(item.component_id)) in
                            allowed_component_ids]
                observed.extend(rows)
                if profile_rows is not None:
                    profile_rows.append({"colour": colour,
                        "candidate_count": len(rows),
                        "registry_reused": True})
                continue
            rows = self.detect(working, (colour, None, None), hsv=hsv, now=now,
                observation_id=observation_id, incremental=True,
                coordinate_scale=source_coordinate_scale,
                minimum_component_area_px=max(1, int(
                    MIN_COMPONENT_AREA_PX * scale * scale + .999999)),
                operation_timings_ms=operation_timings_ms,
                component_cache=component_cache,
                template_mask_cache=template_mask_cache,
                appearance_cache=appearance_cache,
                template_gray_cache=template_gray_cache,
                include_appearance_signature=False,
                pipeline_profile=pipeline_profile, profile_stage=profile_stage,
                track=track, source_frame_context=frame_context,
                source_hsv=source_hsv,
                associate_lightweight=associate_lightweight,
                component_ids=component_ids)
            self._component_registry_source_fingerprint[colour] = \
                source_fingerprint
            if allowed_component_ids is not None:
                rows = [item for item in rows if item.component_id is not None and
                    self._resolve_component_alias(int(item.component_id)) in
                        allowed_component_ids]
            observed.extend(rows)
            if profile_rows is not None:
                profile_rows.append({"colour": colour, "candidate_count": len(rows)})
        return tuple(sorted(observed, key=lambda item: (
            item.bbox[1] if item.bbox else item.point[1],
            item.bbox[0] if item.bbox else item.point[0],
            item.component_id or 0)))

    @staticmethod
    def _boxes_intersect(first, second):
        return (first[0] < second[0] + second[2] and
            second[0] < first[0] + first[2] and
            first[1] < second[1] + second[3] and
            second[1] < first[1] + first[3])

    @staticmethod
    def _merge_region_boxes(boxes):
        merged = []
        for box in sorted(boxes, key=lambda item: (item[1], item[0], item[3], item[2])):
            current = list(box)
            changed = True
            while changed:
                changed = False
                retained = []
                for previous in merged:
                    if Detector._boxes_intersect(current, previous):
                        x1, y1 = min(current[0], previous[0]), min(current[1], previous[1])
                        x2 = max(current[0] + current[2], previous[0] + previous[2])
                        y2 = max(current[1] + current[3], previous[1] + previous[3])
                        current = [x1, y1, x2 - x1, y2 - y1]
                        changed = True
                    else:
                        retained.append(previous)
                merged = retained
            merged.append(tuple(current))
        return tuple(merged)

    def _incremental_colour_delta_regions(self, current_hsv, frame_context,
            colour, *, source_hsv=None):
        """Find colour-membership changes omitted by the coarse BGR delta gate."""
        cache = frame_context.setdefault("colour_delta_regions", {})
        if colour in cache:
            return cache[colour]
        previous_frame = frame_context.get("previous_frame")
        if previous_frame is None:
            result = ((), "missing_previous_frame")
            cache[colour] = result
            return result
        previous_hsv = frame_context.get("previous_hsv")
        if previous_hsv is None:
            previous_hsv = cv2.cvtColor(previous_frame, cv2.COLOR_BGR2HSV)
            frame_context["previous_hsv"] = previous_hsv
        if colour == "gray":
            current_gray_hsv = (current_hsv if source_hsv is None else
                source_hsv)
            if previous_hsv.shape[:2] != current_gray_hsv.shape[:2]:
                previous_hsv = cv2.resize(previous_hsv,
                    (current_gray_hsv.shape[1], current_gray_hsv.shape[0]),
                    interpolation=cv2.INTER_LINEAR)
            previous_context_id = frame_context.get(
                "previous_frame_context_id")
            previous_foreground_masks = frame_context.setdefault(
                "previous_foreground_masks", {})
            if previous_context_id is not None:
                previous_mask_key = (int(previous_context_id),
                    int(previous_hsv.shape[1]), int(previous_hsv.shape[0]))
                previous_mask = previous_foreground_masks.get(previous_mask_key)
                if previous_mask is None:
                    previous_base, previous_mask = \
                        self._neutral_gray_foreground_mask(previous_hsv,
                            self._colour_mask(previous_hsv, "gray"),
                            return_base=True)
                    previous_foreground_masks[previous_mask_key] = previous_mask
                    frame_context.setdefault("previous_base_foreground_masks", {})[
                        previous_mask_key] = previous_base
            else:
                previous_base, previous_mask = \
                    self._neutral_gray_foreground_mask(previous_hsv,
                        self._colour_mask(previous_hsv, "gray"), return_base=True)
                previous_foreground_masks[(None, int(previous_hsv.shape[1]),
                    int(previous_hsv.shape[0]))] = previous_mask
                frame_context.setdefault("previous_base_foreground_masks", {})[
                    (None, int(previous_hsv.shape[1]), int(previous_hsv.shape[0]))] = \
                    previous_base
            current_mask = self._gray_foreground_mask(frame_context,
                current_gray_hsv)
            previous_bgr = previous_frame
            current_bgr = frame_context.get("current_frame")
        else:
            previous_mask = self._colour_mask(previous_hsv, colour)
            current_mask = self._colour_mask(current_hsv, colour)
            previous_bgr = previous_frame
            current_bgr = frame_context.get("current_frame")
        changed = cv2.bitwise_xor(previous_mask, current_mask)
        # Include appearance changes inside occupied colour pixels. A sprite
        # can change shade or texture while remaining in the same HSV mask.
        if current_bgr is not None and current_bgr.shape == previous_frame.shape:
            pixel_delta = np.any(cv2.absdiff(previous_frame, current_bgr) > 12,
                axis=2).astype(np.uint8) * cv2.bitwise_or(previous_mask, current_mask)
            changed = cv2.bitwise_or(changed, pixel_delta)
        if not np.any(changed):
            result = ((), None)
            cache[colour] = result
            return result
        changed = cv2.dilate(changed, np.ones((3, 3), np.uint8), iterations=1)
        height, width = changed.shape
        changed_fraction = float(np.count_nonzero(changed)) / max(1, width * height)
        if changed_fraction > .35:
            result = ((), "large_colour_mask_delta")
            cache[colour] = result
            return result
        count_labels, _labels, stats, _centres = cv2.connectedComponentsWithStats(changed)
        boxes = []
        margin = 12
        for index in range(1, count_labels):
            x, y, box_width, box_height, area = map(int, stats[index])
            if area < 2:
                continue
            left, top = max(0, x - margin), max(0, y - margin)
            right = min(width, x + box_width + margin)
            bottom = min(height, y + box_height + margin)
            boxes.append((left, top, right - left, bottom - top))
        regions = self._merge_region_boxes(boxes)
        region_fraction = sum(box[2] * box[3] for box in regions) / max(1,
            width * height)
        if len(regions) > 48 or region_fraction > .45:
            result = ((), "large_or_fragmented_colour_delta")
        else:
            result = (regions, None)
        cache[colour] = result
        return result

    def _shared_incremental_regions(self, frame_context, colour, width, height,
            coordinate_scale, *, current_hsv, source_hsv=None):
        """Combine deltas, then expand and cache one region set per colour."""
        cache = frame_context.setdefault("expanded_regions_by_colour", {})
        scale_key = tuple(float(value) for value in coordinate_scale)
        cache_key = (colour, int(width), int(height), scale_key)
        if cache_key in cache:
            return cache[cache_key]
        if source_hsv is None:
            colour_regions, fallback_reason = self._incremental_colour_delta_regions(
                current_hsv, frame_context, colour)
        else:
            colour_regions, fallback_reason = self._incremental_colour_delta_regions(
                current_hsv, frame_context, colour, source_hsv=source_hsv)
        # Compatibility for small direct callers that provide an already
        # colour-filtered region set without a frame pair. Runtime contexts
        # always carry both frames and use computed colour-specific deltas.
        if ("previous_frame" not in frame_context and
                "regions" in frame_context):
            colour_regions, fallback_reason = frame_context["regions"], None
        if fallback_reason is not None:
            result = {"regions": None, "fallback_reason": fallback_reason}
            cache[cache_key] = result
            return result
        regions = list(colour_regions)
        if colour == "gray":
            scale_x, scale_y = coordinate_scale
            if scale_x != 1.0 or scale_y != 1.0:
                regions = [(int(round(x / scale_x)), int(round(y / scale_y)),
                    max(1, int(round(box_width / scale_x))),
                    max(1, int(round(box_height / scale_y))))
                    for x, y, box_width, box_height in regions]
        if not regions:
            result = {"regions": (), "fallback_reason": None}
            cache[cache_key] = result
            return result
        scale_x, scale_y = coordinate_scale
        component_boxes = []
        for record in self.component_memory.values():
            if record.get("colour") != colour:
                continue
            bbox = record.get("bbox")
            if not bbox or len(bbox) != 4:
                continue
            x, y, box_width, box_height = bbox
            component_boxes.append((int(round(x / scale_x)),
                int(round(y / scale_y)),
                max(1, int(round(box_width / scale_x))),
                max(1, int(round(box_height / scale_y)))))
        margin = 12
        while True:
            additions = []
            for x, y, box_width, box_height in component_boxes:
                box = (x, y, box_width, box_height)
                if not any(self._boxes_intersect(box, region) for region in regions):
                    continue
                left, top = max(0, x - margin), max(0, y - margin)
                right, bottom = min(width, x + box_width + margin), min(
                    height, y + box_height + margin)
                additions.append((left, top, right - left, bottom - top))
            merged = self._merge_region_boxes([*regions, *additions])
            if len(merged) == len(regions) and all(
                    first == second for first, second in zip(merged, regions)):
                break
            regions = list(merged)
        region_fraction = sum(box[2] * box[3] for box in regions) / max(1,
            width * height)
        if len(regions) > 48 or region_fraction > .45:
            result = {"regions": None,
                "fallback_reason": "large_or_fragmented_expanded_colour_delta"}
        else:
            result = {"regions": tuple(regions), "fallback_reason": None}
        cache[cache_key] = result
        return result

    def _prepare_incremental_frame(self, bgr, now, observation_id=None):
        stream_key = (tuple(bgr.shape), bgr.dtype.str)
        stream = self._incremental_frame_streams.get(stream_key, {})
        context = stream.get("context")
        previous = stream.get("frame")
        previous_observation = stream.get("observation")
        sequence = int(stream.get("sequence", 0))
        observation_token = (float(now), str(observation_id)
            if observation_id is not None else None)
        same_frame = (context is not None and
            context.get("observation_token") == observation_token and
            previous is not None and np.array_equal(previous, bgr))
        if same_frame:
            return context
        sequence += 1
        full_frame = (not self.incremental_detection_enabled or previous is None or
            previous.shape != bgr.shape or
            sequence % max(1,
                self.incremental_full_reconcile_interval) == 0)
        reason = ("disabled" if not self.incremental_detection_enabled else
            "initial_or_resize" if previous is None or previous.shape != bgr.shape else
            "periodic_reconcile" if sequence % max(1,
                self.incremental_full_reconcile_interval) == 0 else None)
        # Decide incrementality against each colour mask in
        # _shared_incremental_regions(). Global pixel changes include unrelated
        # animation and camera effects and must not force every colour to rescan.
        regions = ()
        changed_fraction = 1.0 if full_frame else 0.0
        context = {"observation_id": now, "observation_token": observation_token,
            "cache_observation_token": (("id", str(observation_id))
                if observation_id is not None else ("timestamp", float(now))),
            "frame_context_id": self._next_frame_context_id,
            "source_observation_id": (str(observation_id)
                if observation_id is not None else None),
            "previous_observation_id": previous_observation,
            "previous_frame_context_id": (int(context["frame_context_id"])
                if context is not None else None),
            "previous_foreground_masks": (context.setdefault("foreground_masks", {})
                if context is not None else {}),
            "previous_base_foreground_masks": (
                context.setdefault("base_foreground_masks", {})
                if context is not None else {}),
            "frame_identity": id(bgr),
            # Candidate caches are keyed by the caller's decoded-frame object,
            # not by the private copy retained for frame-delta analysis.
            "previous_frame_identity": (context.get("frame_identity")
                if context is not None else None),
            "previous_frame": previous, "current_frame": bgr,
            "regions": regions, "full_frame": full_frame,
            "reason": reason, "changed_fraction": changed_fraction}
        self._next_frame_context_id += 1
        self._incremental_frame_streams[stream_key] = {
            "frame": bgr.copy(), "observation": now, "context": context,
            "sequence": sequence}
        return context

    @staticmethod
    def _appearance_features(bgr, bbox, *, hsv=None, gray=None):
        height, width = bgr.shape[:2]
        x, y, box_width, box_height = (int(round(value)) for value in bbox)
        x1, y1 = max(0, x), max(0, y)
        x2 = min(width, max(x1 + 1, x + box_width))
        y2 = min(height, max(y1 + 1, y + box_height))
        object_width, object_height = x2 - x1, y2 - y1
        pad_x, pad_y = max(2, round(object_width * .25)), max(2, round(object_height * .25))
        region = (slice(max(0, y1 - pad_y), min(height, y2 + pad_y)),
            slice(max(0, x1 - pad_x), min(width, x2 + pad_x)))
        crop = bgr[region]
        if crop.size == 0:
            return None
        hsv_crop = hsv[region] if hsv is not None else cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
        histogram = cv2.calcHist([hsv_crop], [0, 1], None, [18, 8], [0, 180, 0, 256])
        cv2.normalize(histogram, histogram, alpha=1.0, norm_type=cv2.NORM_L1)
        gray = gray[region] if gray is not None else cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
        template = cv2.resize(gray, (28, 28), interpolation=cv2.INTER_AREA)
        template_variance = float(np.var(template))
        _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        moments = cv2.moments(binary)
        hu = cv2.HuMoments(moments).flatten()
        hu = tuple(float(-np.sign(value) * np.log10(abs(value) + 1e-30)) for value in hu)
        return {"histogram": histogram, "template": template,
            "template_raw": gray.copy(), "hu": hu,
            "template_variance": template_variance,
            "template_valid": template_variance >= MIN_TEMPLATE_VARIANCE,
            "aspect": float((x2 - x1) / max(1, y2 - y1)),
            "size": (object_width, object_height),
            "offset": (x1 - max(0, x1 - pad_x), y1 - max(0, y1 - pad_y))}

    @staticmethod
    def _appearance_signature(bgr, bbox, *, hsv=None, gray=None):
        """Build a track signature without unused exemplar shape features."""
        height, width = bgr.shape[:2]
        x, y, box_width, box_height = (int(round(value)) for value in bbox)
        x1, y1 = max(0, x), max(0, y)
        x2 = min(width, max(x1 + 1, x + box_width))
        y2 = min(height, max(y1 + 1, y + box_height))
        pad_x, pad_y = max(2, round((x2 - x1) * .25)), max(2, round((y2 - y1) * .25))
        region = (slice(max(0, y1 - pad_y), min(height, y2 + pad_y)),
            slice(max(0, x1 - pad_x), min(width, x2 + pad_x)))
        crop = bgr[region]
        if crop.size == 0:
            return None
        hsv_crop = hsv[region] if hsv is not None else cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
        histogram = cv2.calcHist([hsv_crop], [0, 1], None, [18, 8], [0, 180, 0, 256])
        cv2.normalize(histogram, histogram, alpha=1.0, norm_type=cv2.NORM_L1)
        gray = gray[region] if gray is not None else cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
        template = cv2.resize(gray, (28, 28), interpolation=cv2.INTER_AREA)
        return tuple(float(value) for value in np.concatenate((histogram.reshape(-1),
            cv2.resize(template, (8, 8)).reshape(-1) / 255.0)))

    @staticmethod
    def _appearance_similarity(sample, examples):
        if sample is None or not examples:
            return None
        scores = []
        for example in examples:
            hist = (cv2.compareHist(sample["histogram"], example["histogram"],
                cv2.HISTCMP_CORREL) + 1.0) * .5
            template_valid = (sample.get("template_valid", False) and
                example.get("template_valid", False))
            if template_valid:
                correlation = float(cv2.matchTemplate(sample["template"],
                    example["template"], cv2.TM_CCOEFF_NORMED)[0, 0])
                template = max(0.0, min(1.0, (correlation + 1.0) * .5))
            else:
                template = None
            shape_distance = sum(abs(a - b) for a, b in zip(sample["hu"], example["hu"]))
            shape = float(np.exp(-shape_distance * .08))
            aspect = float(np.exp(-abs(np.log(max(1e-6,
                sample["aspect"] / max(1e-6, example["aspect"]))))))
            if template is None:
                scores.append((.28 * max(0.0, hist) + .20 * shape + .10 * aspect) / .58)
            else:
                scores.append(.42 * template + .28 * max(0.0, hist) + .20 * shape + .10 * aspect)
        return max(scores)

    @staticmethod
    def _shape_fit(shape, width, height, fill, circularity, corners,
                   aspect_ratio=None):
        ratio = (min(width, height) / max(1.0, max(width, height))
            if aspect_ratio is None else float(aspect_ratio))
        if shape == "round":
            corner_fit = min(1.0, max(0.0, corners / 8.0))
            fill_fit = min(1.0, max(0.0, fill / .50))
            return (.45 * circularity + .30 * ratio + .15 * corner_fit +
                .10 * fill_fit)
        if shape == "rectangular":
            corner_fit = (1.0 if 3 <= corners <= 6 else
                .4 if 7 <= corners <= 8 else 0.0)
            return .20 + .35 * fill + .20 * ratio + .25 * corner_fit
        if shape == "elongated":
            return .25 + .75 * (1.0 - ratio)
        return 1.0

    @staticmethod
    def _shape_compatible(shape, fit, width, height, circularity, corners, fill,
                          aspect_ratio=None, contour_count=1):
        if shape is None:
            return True
        if fit < MIN_SHAPE_COMPATIBILITY[shape]:
            return False
        ratio = (min(width, height) / max(1.0, max(width, height))
            if aspect_ratio is None else float(aspect_ratio))
        if shape == "round":
            solid_round = (circularity >= .50 and fill >= .50 and ratio >= .65)
            polygon_round = corners >= 8 and fill >= .45 and ratio >= .65
            fragmented_round = (1 < contour_count <= 8 and
                circularity >= .55 and fill >= .08 and ratio >= .65)
            irregular_round = (circularity >= .55 and fill >= .40 and
                ratio >= .75)
            return (ratio >= .58 and fill >= .08 and
                (solid_round or polygon_round or fragmented_round or
                    irregular_round))
        if shape == "rectangular":
            return 3 <= corners <= 8 and fill >= .08
        return ratio <= .52

    @staticmethod
    def _size_fit(size, width, height, frame_width, frame_height, shape):
        expected = SIZE_DIMENSION_RANGES.get(size)
        if expected is None:
            return 1.0
        dimension = ((max(width, height) if shape == "elongated" else min(width, height)) /
            min(frame_width, frame_height))
        lower, upper = expected
        if dimension < lower:
            return max(0.0, dimension / max(lower, 1e-9))
        if dimension > upper:
            return max(0.0, upper / dimension)
        return 1.0

    @staticmethod
    def _colour_mask(hsv, colour):
        height, width = hsv.shape[:2]
        if colour in {"red", "orange", "yellow", "pink"}:
            mask = np.zeros((height, width), np.uint8)
            if colour == "red":
                for low, high in HUES["red"]:
                    mask |= cv2.inRange(hsv, (low, 150, 100), (high, 255, 255))
            elif colour == "orange":
                mask = cv2.inRange(hsv, (8, 65, 45), (23, 255, 255))
            elif colour == "yellow":
                mask = cv2.inRange(hsv, (24, 55, 45), (42, 255, 255))
            else:
                mask = cv2.inRange(hsv, (152, 55, 80), (179, 149, 255))
                mask |= cv2.inRange(hsv, (0, 55, 80), (5, 149, 255))
            return mask
        if colour in {"white", "gray", "black"}:
            ranges = {"white": (179, 255), "gray": (48, 178), "black": (0, 47)}
            saturation = 55 if colour == "white" else 72 if colour == "black" else 55
            low, high = ranges[colour]
            return cv2.inRange(hsv, (0, 0, low), (179, saturation, high))
        mask = np.zeros((height, width), np.uint8)
        for low, high in HUES.get(colour, ()):
            minimum_value = 32 if colour == "brown" else 55
            mask |= cv2.inRange(hsv, (low, 75, minimum_value), (high, 255, 255))
        return mask

    @staticmethod
    def _merge_components(candidates, kernel_size):
        """Merge overlapping components using nearby center cells only."""
        merged = []
        cell_size = float(kernel_size * 2)
        cells = {}
        instance_cells = []
        for candidate in candidates:
            point, diameter, area, confidence, bbox = candidate
            cell = (floor(point[0] / cell_size), floor(point[1] / cell_size))
            nearby = set()
            for cell_x in range(cell[0] - 1, cell[0] + 2):
                for cell_y in range(cell[1] - 1, cell[1] + 2):
                    nearby.update(cells.get((cell_x, cell_y), ()))
            match = next((index for index in sorted(nearby)
                if dist(point, merged[index][0]) <= cell_size and
                .15 <= diameter / max(1.0, merged[index][1]) <= 5.0 and
                (bbox[0] < merged[index][4][0] + merged[index][4][2] and
                 bbox[0] + bbox[2] > merged[index][4][0] and
                 bbox[1] < merged[index][4][1] + merged[index][4][3] and
                 bbox[1] + bbox[3] > merged[index][4][1])), None)
            if match is None:
                index = len(merged)
                merged.append(candidate)
                instance_cells.append(cell)
                cells.setdefault(cell, set()).add(index)
                continue
            old_point, old_diameter, old_area, old_confidence, old_bbox = merged[match]
            total_area = old_area + area
            center = tuple((old_point[axis] * old_area + point[axis] * area) /
                max(1, total_area) for axis in (0, 1))
            left, top = min(old_bbox[0], bbox[0]), min(old_bbox[1], bbox[1])
            right, bottom = max(old_bbox[0] + old_bbox[2], bbox[0] + bbox[2]), max(
                old_bbox[1] + old_bbox[3], bbox[1] + bbox[3])
            merged[match] = (center, max(old_diameter, diameter,
                dist(old_point, point) + min(old_diameter, diameter)),
                total_area, max(old_confidence, confidence),
                (left, top, right - left, bottom - top))
            new_cell = (floor(center[0] / cell_size), floor(center[1] / cell_size))
            old_cell = instance_cells[match]
            if new_cell != old_cell:
                cells[old_cell].discard(match)
                cells.setdefault(new_cell, set()).add(match)
                instance_cells[match] = new_cell
        return merged

    @staticmethod
    def _template_descriptor_compatibility(bgr, bbox, descriptor, template_similarity,
            *, hsv=None, colour_mask=None):
        colour, shape, size = descriptor
        x, y, width, height = bbox
        image_height, image_width = bgr.shape[:2]
        x1, y1 = max(0, x), max(0, y)
        x2, y2 = min(image_width, x + width), min(image_height, y + height)
        if x2 <= x1 or y2 <= y1:
            return None
        hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV) if hsv is None else hsv
        colour_mask = (Detector._colour_mask(hsv, colour)
            if colour_mask is None else colour_mask)
        crop = colour_mask[y1:y2, x1:x2]
        colour_fit = float(np.count_nonzero(crop)) / max(1, crop.size)
        if colour_fit < .025 and template_similarity < .94:
            return None
        shape_features = Detector._shape_features_from_mask(crop)
        geometry = Detector._evaluate_descriptor_geometry(descriptor,
            (x1, y1, x2 - x1, y2 - y1), (image_height, image_width),
            shape_features, colour_fit=min(1.0, colour_fit * 4.0))
        if not geometry["compatible"]:
            return None
        size_fit = Detector._size_fit(size, x2 - x1, y2 - y1,
            image_width, image_height, shape)
        if size_fit < .5:
            return None
        return geometry["shape_fit"], size_fit, min(1.0, colour_fit * 4.0)

    def learn_appearance(self, bgr, descriptor, bbox, *, track_id=None):
        """Store multiple CPU appearance examples for a semantic visual type."""
        descriptor = tuple(descriptor)
        sample = self._appearance_features(bgr, bbox)
        if sample is None or not sample.get("template_valid", False):
            return False
        if descriptor not in self.appearance_templates and len(
                self.appearance_templates) >= MAX_APPEARANCE_DESCRIPTORS:
            expired = next(iter(self.appearance_templates))
            self.appearance_templates.pop(expired)
            for key in tuple(self.track_appearance_templates):
                if key[0] == expired:
                    self.track_appearance_templates.pop(key, None)
        self.appearance_templates.setdefault(descriptor,
            deque(maxlen=MAX_APPEARANCE_EXAMPLES)).append(sample)
        for key in tuple(self._incremental_view_metadata):
            if key and key[0] == descriptor:
                self._incremental_view_metadata.pop(key, None)
        for record in self.component_memory.values():
            views = record.get("detector_views")
            if isinstance(views, dict):
                for key in tuple(views):
                    if key and key[0] == descriptor:
                        views.pop(key, None)
        if track_id is not None:
            self.track_appearance_templates.setdefault((descriptor, int(track_id)),
                deque(maxlen=MAX_APPEARANCE_EXAMPLES)).append(sample)
        return True

    def _template_candidates(self, bgr, descriptor, candidates, *, hsv=None,
                             colour_mask_cache=None, gray_cache=None, profile=None):
        examples = self.appearance_templates.get(tuple(descriptor), ())
        if not examples:
            return candidates
        if gray_cache is None:
            gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
        else:
            gray_key = id(bgr)
            gray = gray_cache.get(gray_key)
            if gray is None:
                gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
                gray_cache[gray_key] = gray
        hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV) if hsv is None else hsv
        if colour_mask_cache is None:
            colour_mask_cache = {}
        mask_key = (id(hsv), descriptor[0])
        colour_mask = colour_mask_cache.get(mask_key)
        if colour_mask is None:
            colour_mask = self._colour_mask(hsv, descriptor[0])
            colour_mask_cache[mask_key] = colour_mask
        additions = []
        for example in examples:
            if (not example.get("template_valid", False) or
                    example.get("template_raw") is None):
                continue
            template = example["template_raw"]
            if gray.shape[0] < template.shape[0] or gray.shape[1] < template.shape[1]:
                continue
            match_started_at = perf_counter() if profile is not None else None
            response = cv2.matchTemplate(gray, template, cv2.TM_CCOEFF_NORMED)
            if match_started_at is not None:
                profile["template_matching_ms"] = profile.get(
                    "template_matching_ms", 0.0) + (perf_counter() - match_started_at) * 1000.0
            for _ in range(8):
                _minimum, maximum, _min_location, location = cv2.minMaxLoc(response)
                if maximum < .82:
                    break
                template_width, template_height = example["size"]
                box_width = max(4, int(template_width))
                box_height = max(4, int(template_height))
                match_x, match_y = location
                x = location[0] + int(example["offset"][0])
                y = location[1] + int(example["offset"][1])
                bbox = (x, y, box_width, box_height)
                compatibility = self._template_descriptor_compatibility(
                    bgr, bbox, descriptor, float(maximum), hsv=hsv,
                    colour_mask=colour_mask)
                center = (x + box_width / 2.0, y + box_height / 2.0)
                overlaps = any(abs(center[0] - row[0][0]) <= max(box_width, row[4][2]) * .65
                    and abs(center[1] - row[0][1]) <= max(box_height, row[4][3]) * .65
                    for row in [*candidates, *additions])
                if not overlaps and compatibility is not None:
                    shape_fit, size_fit, colour_fit = compatibility
                    descriptor_fit = .25 + .30 * shape_fit + .30 * size_fit + .15 * colour_fit
                    confidence = min(.97, max(.05,
                        .65 + .35 * (.65 * float(maximum) + .35 * descriptor_fit)))
                    additions.append((center, max(box_width, box_height),
                        box_width * box_height, confidence, bbox))
                cv2.rectangle(response,
                    (max(0, match_x - 3), max(0, match_y - 3)),
                    (min(response.shape[1] - 1, match_x + template.shape[1] + 3),
                     min(response.shape[0] - 1, match_y + template.shape[0] + 3)), -1.0, -1)
        return sorted([*candidates, *additions], key=lambda row: -row[2])[:96]

    def has_track(self, descriptor, identifier):
        """Whether a descriptor track is still inside its active/dormant lifetime."""
        descriptor = tuple(descriptor)
        return any(int(identifier) in states for key, states in self._states.items()
            if key == descriptor or isinstance(key, tuple) and key and
                key[0] == descriptor)

    def has_component(self, component_id):
        """Whether any detector track still owns a physical component identity."""
        component_id = int(component_id)
        return component_id in self.component_memory and component_id in set(
            self._component_identity_by_track.values())

    @staticmethod
    def _local_assignment(candidate_edges, *, profile=None):
        """Choose a minimum-cost one-to-one assignment over sparse local edges."""
        started_at = perf_counter() if profile is not None else None
        ordered_edges = [tuple(sorted(((int(track_index), float(cost))
            for track_index, cost in edges), key=lambda edge: (edge[1], edge[0])))
            for edges in candidate_edges]
        track_ids = sorted({track for edges in ordered_edges
            for track, _cost in edges})
        assignments = {}
        if ordered_edges and track_ids:
            from scipy.optimize import linear_sum_assignment
            track_columns = {track: index for index, track in enumerate(track_ids)}
            max_cost = max((abs(cost) for edges in ordered_edges
                for _track, cost in edges), default=1.0)
            unmatched_cost = (max_cost + 1.0) * (len(ordered_edges) + 1)
            forbidden_cost = unmatched_cost * (len(ordered_edges) + 1)
            costs = np.full((len(ordered_edges), len(track_ids) +
                len(ordered_edges)), forbidden_cost, dtype=float)
            costs[:, len(track_ids):] = unmatched_cost
            for candidate_index, edges in enumerate(ordered_edges):
                for track_id, cost in edges:
                    costs[candidate_index, track_columns[track_id]] = cost
            rows, columns = linear_sum_assignment(costs)
            assignments = {int(row): track_ids[int(column)]
                for row, column in zip(rows, columns)
                if column < len(track_ids) and
                    costs[int(row), int(column)] < forbidden_cost}
        if started_at is not None:
            profile["local_matching_ms"] = profile.get("local_matching_ms", 0.0) + (
                perf_counter() - started_at) * 1000.0
            profile["local_matching_edge_count"] = sum(map(len, ordered_edges))
            profile["local_matching_count"] = len(assignments)
        return assignments

    @staticmethod
    def _colour_mask(hsv, colour):
        """Return the detector's unclosed binary mask for one colour."""
        height, width = hsv.shape[:2]
        if colour == "red":
            mask = np.zeros((height, width), np.uint8)
            for low, high in HUES["red"]:
                mask |= cv2.inRange(hsv, (low, 150, 100), (high, 255, 255))
        elif colour == "pink":
            # Pale magenta sprites can wrap through hue zero after JPEG conversion.
            mask = cv2.inRange(hsv, (152, 55, 80), (179, 149, 255))
            mask |= cv2.inRange(hsv, (0, 55, 80), (5, 149, 255))
        elif colour in {"orange", "yellow"}:
            hue_ranges = ((8, 23),) if colour == "orange" else ((24, 42),)
            mask = np.zeros((height, width), np.uint8)
            saturation_min = 65 if colour == "orange" else 55
            for low, high in hue_ranges:
                mask |= cv2.inRange(hsv, (low, saturation_min, 45),
                    (high, 255, 255))
        elif colour == "white":
            mask = cv2.inRange(hsv, (0, 0, 179), (179, 55, 255))
            mask |= cv2.inRange(hsv, (90, 56, 185), (120, 85, 255))
        elif colour == "gray":
            neutral_gray = cv2.inRange(hsv, (0, 0, 48), (179, 55, 178))
            cool_gray = cv2.inRange(hsv, (90, 56, 185), (120, 85, 255))
            mask = neutral_gray | cool_gray
        elif colour in HUES:
            mask = np.zeros((height, width), np.uint8)
            for low, high in HUES[colour]:
                v_min, v_max = (32, 155) if colour == "brown" else (55, 255)
                mask |= cv2.inRange(hsv, (low, 75, v_min), (high, 255, v_max))
        else:
            v_min, v_max = (0, 47) if colour == "black" else (48, 178)
            mask = cv2.inRange(hsv, (0, 0, v_min), (179, 255, v_max))
        return mask

    @staticmethod
    def _neutral_gray_base_foreground_mask(hsv, mask):
        """Remove only the large border-connected dark background region."""
        height, width = mask.shape[:2]
        low_value = np.where((mask != 0) & (hsv[:, :, 2] < 60), 255, 0).astype(
            np.uint8)
        count_low, low_labels, low_stats, _ = cv2.connectedComponentsWithStats(
            low_value)
        result = mask.copy()
        minimum_background_area = int(mask.size * .24)
        background_mask = np.zeros(mask.shape[:2], dtype=np.uint8)
        for index in range(1, count_low):
            x, y, box_width, box_height, area = map(int, low_stats[index])
            touches_frame = (x == 0 or y == 0 or
                x + box_width >= width or y + box_height >= height)
            if area >= minimum_background_area and touches_frame:
                background_mask[low_labels == index] = 255
                result[low_labels == index] = 0
        return result, background_mask

    @staticmethod
    def _neutral_gray_foreground_mask(hsv, mask, *, previous_hsv=None,
                                      previous_base_foreground_mask=None,
                                      camera_displacement=None, return_base=False):
        """Return final gray foreground and optionally its pre-temporal base."""
        base, background_mask = Detector._neutral_gray_base_foreground_mask(
            hsv, mask)
        result = base.copy()
        height, width = mask.shape[:2]

        # Dark-space textures often break into small gray islands just above
        # the background brightness cutoff. Remove only islands adjacent to
        # the established background, similar in HSV appearance, and stable
        # after camera compensation. Independent moving gray objects remain.
        if (previous_hsv is not None and previous_hsv.shape == hsv.shape and
                camera_displacement is not None and np.any(background_mask)):
            expanded_background = cv2.dilate(background_mask,
                np.ones((7, 7), dtype=np.uint8), iterations=1)
            background_pixels = hsv[background_mask != 0]
            background_appearance = np.median(background_pixels, axis=0)
            prior_mask = (Detector._neutral_gray_base_foreground_mask(
                previous_hsv, Detector._colour_mask(previous_hsv, "gray"))[0]
                if previous_base_foreground_mask is None else
                np.asarray(previous_base_foreground_mask, dtype=np.uint8))
            if prior_mask.shape != hsv.shape[:2]:
                prior_mask = cv2.resize(prior_mask,
                    (width, height), interpolation=cv2.INTER_NEAREST)
            dx, dy = map(float, camera_displacement)
            affine = np.asarray(((1.0, 0.0, dx), (0.0, 1.0, dy)),
                dtype=np.float32)
            prior_mask = cv2.warpAffine(prior_mask, affine, (width, height),
                flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT,
                borderValue=0)
            hue_distance = np.abs(hsv[:, :, 0].astype(np.float32) -
                float(background_appearance[0]))
            hue_distance = np.minimum(hue_distance, 180.0 - hue_distance)
            background_like = ((hue_distance <= 12.0) &
                (np.abs(hsv[:, :, 1].astype(np.float32) -
                    float(background_appearance[1])) <= 20.0) &
                (np.abs(hsv[:, :, 2].astype(np.float32) -
                    float(background_appearance[2])) <= 18.0))
            stable_pixels = ((result != 0) & (prior_mask != 0) &
                (expanded_background != 0) & background_like)
            fragment_count, fragment_labels, fragment_stats, _ = \
                cv2.connectedComponentsWithStats(base)
            stable_counts = np.bincount(
                fragment_labels[stable_pixels], minlength=fragment_count)
            fragment_areas = fragment_stats[:, 4]
            background_fragments = ((fragment_areas <= 160) &
                (stable_counts >= .72 * np.maximum(1, fragment_areas)))
            background_fragments[0] = False
            result[background_fragments[fragment_labels]] = 0
        return (base, result) if return_base else result

    def _gray_foreground_mask(self, frame_context, hsv):
        """Return the source-resolution gray foreground mask for this frame."""
        frame_context_id = int(frame_context["frame_context_id"])
        height, width = hsv.shape[:2]
        key = (frame_context_id, int(width), int(height))
        masks = frame_context.setdefault("foreground_masks", {})
        mask = masks.get(key)
        if mask is None:
            previous_hsv = None
            previous_base_foreground_mask = None
            previous_frame = frame_context.get("previous_frame")
            if previous_frame is not None:
                previous_hsv = frame_context.get("previous_hsv")
                if previous_hsv is None:
                    previous_hsv = cv2.cvtColor(previous_frame, cv2.COLOR_BGR2HSV)
                    frame_context["previous_hsv"] = previous_hsv
                previous_context_id = frame_context.get("previous_frame_context_id")
                previous_key = (int(previous_context_id),
                    int(previous_hsv.shape[1]), int(previous_hsv.shape[0])) \
                    if previous_context_id is not None else None
                previous_masks = frame_context.setdefault("previous_base_foreground_masks", {})
                if previous_context_id is not None:
                    previous_base_foreground_mask = previous_masks.get(previous_key)
                    if previous_base_foreground_mask is None:
                        previous_base_foreground_mask = \
                            self._neutral_gray_base_foreground_mask(previous_hsv,
                                self._colour_mask(previous_hsv, "gray"))[0]
                        previous_masks[previous_key] = previous_base_foreground_mask
            base, mask = self._neutral_gray_foreground_mask(hsv,
                self._colour_mask(hsv, "gray"), previous_hsv=previous_hsv,
                previous_base_foreground_mask=previous_base_foreground_mask,
                camera_displacement=self.camera_displacement, return_base=True)
            frame_context.setdefault("base_foreground_masks", {})[key] = base
            masks[key] = mask
        return mask

    @staticmethod
    def _gray_mask_for_resolution(frame_context, source_mask, width, height):
        """Cache nearest-neighbour representations of the source classification."""
        key = ("gray_representation", int(frame_context["frame_context_id"]),
            int(width), int(height))
        representations = frame_context.setdefault("foreground_mask_representations", {})
        result = representations.get(key)
        if result is None:
            result = (source_mask if source_mask.shape == (height, width) else
                cv2.resize(source_mask, (width, height),
                    interpolation=cv2.INTER_NEAREST))
            representations[key] = result
        return result

    @staticmethod
    def _connected_colour_components(hsv, colour, *, profile=None,
                                    kernel_size_override=None, colour_mask=None):
        """Return the colour mask components shared by shape/size descriptors."""
        height, width = hsv.shape[:2]
        segmentation_started_at = perf_counter() if profile is not None else None
        mask = (Detector._colour_mask(hsv, colour) if colour_mask is None else
            np.asarray(colour_mask, dtype=np.uint8))

        kernel_size = (min(7, max(3, round(min(width, height) / 150) | 1))
            if kernel_size_override is None else int(kernel_size_override))
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE,
            (kernel_size, kernel_size))
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        if segmentation_started_at is not None:
            profile["colour_segmentation_ms"] = (perf_counter() -
                segmentation_started_at) * 1000.0
        components_started_at = perf_counter() if profile is not None else None
        count_labels, labels, stats, centers = cv2.connectedComponentsWithStats(mask)
        if components_started_at is not None:
            profile["component_extraction_ms"] = (perf_counter() -
                components_started_at) * 1000.0
            profile["component_label_count"] = max(0, int(count_labels) - 1)
        return kernel_size, count_labels, labels, stats, centers, mask, {}

    @staticmethod
    def _component_shape_features(labels, index, stats_row):
        x, y, width, height, area = map(int, stats_row)
        component = (labels[y:y + height, x:x + width] == index).astype(np.uint8)
        return Detector._shape_features_from_mask(component, area=area)

    @staticmethod
    def _shape_features_from_mask(component, *, area=None):
        component = np.asarray(component, dtype=np.uint8)
        contours, _ = cv2.findContours(component, cv2.RETR_EXTERNAL,
                                        cv2.CHAIN_APPROX_SIMPLE)
        if not contours:
            return 0.0, 0, 0.0, 0.0, 0
        points = np.concatenate(contours, axis=0)
        hull = cv2.convexHull(points)
        perimeter = cv2.arcLength(hull, True)
        hull_circularity = min(1.0, 4 * pi * cv2.contourArea(hull) /
            max(1.0, perimeter ** 2))
        # Average each fragment's compactness so a broken round sprite keeps
        # its shape evidence instead of inheriting whichever contour was first.
        weights = np.asarray([max(1.0, cv2.contourArea(contour))
            for contour in contours], dtype=float)
        compactness = np.asarray([min(1.0, 4 * pi * cv2.contourArea(contour) /
            max(1.0, cv2.arcLength(contour, True) ** 2))
            for contour in contours], dtype=float)
        circularity = float(np.average(compactness, weights=weights))
        corners = len(cv2.approxPolyDP(hull, .035 * perimeter, True))
        if area is None:
            area = int(np.count_nonzero(component))
        height, width = component.shape[:2]
        fill = min(1.0, float(area) / max(1, width * height))
        coordinates = np.column_stack(np.nonzero(component))
        if len(coordinates) >= 3:
            eigenvalues = np.linalg.eigvalsh(np.cov(coordinates.T))
            aspect = sqrt(max(0.0, float(eigenvalues[0])) /
                max(float(eigenvalues[-1]), 1e-9))
        else:
            aspect = min(width, height) / max(1.0, max(width, height))
        # Keep hull compactness in the cached tuple's first slot for compatibility
        # with existing three-value records while adding fragment-aware attributes.
        circularity = max(circularity, .65 * hull_circularity)
        return circularity, corners, fill, aspect, len(contours)

    @staticmethod
    def _evaluate_descriptor_geometry(descriptor, bbox, frame_shape,
            shape_features, *, size_fit=None, colour_fit=1.0):
        """Apply the established shape, size and confidence rules once."""
        colour, shape, size = descriptor
        frame_height, frame_width = frame_shape
        _x, _y, box_width, box_height = map(int, bbox)
        if size_fit is None:
            size_fit = Detector._size_fit(size, box_width, box_height,
                frame_width, frame_height, shape)
        features = tuple(shape_features or ())
        circularity, corners, fill = (features + (0.0, 0, 0.0))[:3]
        aspect = (float(features[3]) if len(features) > 3 else
            min(box_width, box_height) / max(1.0, max(box_width, box_height)))
        contour_count = int(features[4]) if len(features) > 4 else 1
        shape_fit = Detector._shape_fit(shape, box_width, box_height, fill,
            circularity, corners, aspect)
        compatible = Detector._shape_compatible(shape, shape_fit, box_width,
            box_height, circularity, corners, fill, aspect, contour_count)
        colour_fit = min(1.0, max(0.0, float(colour_fit)))
        confidence = (.25 * colour_fit + .25 * shape_fit +
            .50 * size_fit if compatible else 0.0)
        accepted_size_fit = size_fit if compatible else 0.0
        return {"shape_fit": float(shape_fit),
            "compatible": bool(compatible), "size_fit": float(accepted_size_fit),
            "colour_fit": colour_fit, "aspect_ratio": aspect,
            "contour_count": contour_count,
            "confidence": float(confidence),
            "accepted": bool(compatible and confidence >= DESCRIPTOR_CONFIDENCE_MIN)}

    def _cached_descriptor_evaluation(self, record, descriptor, bbox,
            frame_shape, shape_features, *, size_fit=None):
        """Cache shared descriptor acceptance by current registry revision."""
        revision = int(record.get("visual_revision", 0))
        evaluations = record.setdefault("descriptor_evaluations", {})
        cached = evaluations.get(descriptor)
        if (cached is not None and cached.get("visual_revision") == revision and
                cached.get("frame_shape") == tuple(frame_shape)):
            return cached
        evaluation = self._evaluate_descriptor_geometry(descriptor, bbox,
            frame_shape, shape_features, size_fit=size_fit)
        evaluation.update({"visual_revision": revision,
            "frame_shape": tuple(frame_shape)})
        evaluations[descriptor] = evaluation
        return evaluation

    def _appearance_data(self, bgr, bbox, cache, *, profile=None,
                         include_features=True, hsv=None, gray=None):
        """Reuse appearance features and signature for equal boxes in one frame."""
        if cache is None:
            cache = {}
        key = (id(bgr), tuple(int(value) for value in bbox))
        result = cache.get(key)
        if result is None or include_features and result[0] is None:
            started_at = perf_counter() if profile is not None else None
            representations = {}
            if hsv is not None and hsv.shape[:2] == bgr.shape[:2]:
                representations["hsv"] = hsv
            if gray is not None and gray.shape == bgr.shape[:2]:
                representations["gray"] = gray
            sample = (self._appearance_features(bgr, bbox, **representations)
                if include_features else None)
            signature = (self._appearance_signature(bgr, bbox, **representations)
                if sample is None else
                tuple(float(value) for value in np.concatenate((
                    sample["histogram"].reshape(-1),
                    cv2.resize(sample["template"], (8, 8)).reshape(-1) / 255.0))))
            result = (sample, signature)
            cache[key] = result
            if started_at is not None:
                profile["appearance_feature_ms"] = profile.get(
                    "appearance_feature_ms", 0.0) + (perf_counter() - started_at) * 1000.0
        return result

    def _filter_component_sets(self, component_sets, descriptor, width, height,
                               minimum_area, *, profile=None,
                               registered_components=None,
                               grouped_components=None, source_dimensions=None,
                               coordinate_scale=(1.0, 1.0),
                               source_geometry_mask=None,
                               source_component_labels=None,
                               calculate_shape_features=True):
        colour, shape, size = descriptor
        source_width, source_height = (source_dimensions or (width, height))
        scale_x, scale_y = map(float, coordinate_scale)
        candidates = []
        candidate_descriptor_fits = {}
        shape_size_validation_ms = 0.0
        label_count = 0

        def source_geometry(mask, source_bbox=None):
            if source_geometry_mask is not None and source_bbox is not None:
                source_x, source_y, source_width, source_height = map(int,
                    source_bbox)
                source_crop = source_geometry_mask[source_y:
                    source_y + source_height, source_x:source_x + source_width]
                if source_crop.size and np.any(source_crop):
                    return self._shape_features_from_mask(source_crop,
                        area=int(np.count_nonzero(source_crop)))
            source_shape = (max(1, int(round(mask.shape[0] * scale_y)),),
                max(1, int(round(mask.shape[1] * scale_x))))
            if source_shape != mask.shape:
                mask = cv2.resize(np.asarray(mask, dtype=np.uint8),
                    (source_shape[1], source_shape[0]),
                    interpolation=cv2.INTER_NEAREST)
            return self._shape_features_from_mask(mask,
                area=int(np.count_nonzero(mask)))

        for components, offset_x, offset_y in component_sets:
            kernel_size, count_labels, labels, stats, centers, _mask, geometry_cache = components
            label_count += max(0, count_labels - 1)
            eligible_fragments = []
            registry_rows = (registered_components.get((id(components),
                int(offset_x), int(offset_y)), {})
                if registered_components is not None else None)
            for index in range(1, count_labels):
                registry_row = (registry_rows.get(index)
                    if registry_rows is not None else None)
                if registered_components is not None and registry_row is None:
                    continue
                x, y, box_width, box_height = (registry_row["working_bbox"]
                    if registry_row is not None else tuple(map(int, stats[index, :4])))
                area = (int(registry_row["area"]) if registry_row is not None else
                    int(stats[index, 4]))
                x -= int(offset_x)
                y -= int(offset_y)
                if area < minimum_area or area / (width * height) > .24:
                    continue
                # Keep every minimum-area component eligible for grouping.
                # Individual descriptor acceptance is evaluated below against
                # this component's geometry; grouped candidates are checked
                # later against the union geometry and combined size.
                eligible_fragments.append((index, x, y, box_width, box_height, area))
                size_fit = self._size_fit(size, box_width * scale_x,
                    box_height * scale_y, source_width, source_height, shape)
                record = (registry_row["record"]
                    if registry_row is not None else None)
                source_bbox_key = (int(round((x + int(offset_x)) * scale_x)),
                    int(round((y + int(offset_y)) * scale_y)),
                    max(1, int(round(box_width * scale_x))),
                    max(1, int(round(box_height * scale_y))))
                geometry = ()
                if calculate_shape_features:
                    fragment_mask = labels[y:y + box_height,
                        x:x + box_width] == index
                    geometry_digest = hashlib.blake2b(np.packbits(
                        fragment_mask).tobytes(), digest_size=8).digest()
                    geometry_key = (colour, source_bbox_key, area,
                        geometry_digest)
                    geometry = (geometry_cache.get(index) or
                        self._component_geometry_cache.get(geometry_key))
                    if geometry is None:
                        geometry = source_geometry(fragment_mask.astype(
                            np.uint8), source_bbox_key)
                        geometry_cache[index] = geometry
                        self._component_geometry_cache[geometry_key] = geometry
                        if len(self._component_geometry_cache) > 8192:
                            self._component_geometry_cache.pop(next(iter(
                                self._component_geometry_cache)))
                    else:
                        geometry_cache[index] = geometry
                if registry_row is not None and calculate_shape_features:
                    attributes = record.setdefault(
                        "visual_attributes", {})
                    previous_geometry = attributes.get("shape_features")
                    if (previous_geometry is not None and
                            tuple(previous_geometry) != tuple(geometry)):
                        record["visual_revision"] = int(
                            record.get("visual_revision", 0)) + 1
                        record.pop("descriptor_evaluations", None)
                    attributes["shape_features"] = geometry
                shape_started_at = perf_counter() if profile is not None else None
                evaluation = (self._cached_descriptor_evaluation(record,
                    descriptor, (int(round((x + int(offset_x)) * scale_x)),
                        int(round((y + int(offset_y)) * scale_y)),
                        max(1, int(round(box_width * scale_x))),
                        max(1, int(round(box_height * scale_y))),
                        ), (source_height, source_width), geometry,
                    size_fit=size_fit) if record is not None else
                    self._evaluate_descriptor_geometry(descriptor,
                        (int(round((x + int(offset_x)) * scale_x)),
                            int(round((y + int(offset_y)) * scale_y)),
                            max(1, int(round(box_width * scale_x))),
                            max(1, int(round(box_height * scale_y)))),
                        (source_height, source_width), geometry,
                        size_fit=size_fit))
                shape_fit = float(evaluation["shape_fit"])
                compatible = bool(evaluation["compatible"])
                confidence = float(evaluation["confidence"])
                if shape_started_at is not None:
                    shape_size_validation_ms += (perf_counter() -
                        shape_started_at) * 1000.0
                if not compatible:
                    continue
                if not evaluation.get("accepted"):
                    continue
                point = centers[index]
                candidates.append(((float(point[0]) + offset_x,
                    float(point[1]) + offset_y), max(box_width, box_height), area,
                    confidence, (x + offset_x, y + offset_y,
                        box_width, box_height)))
                candidate_descriptor_fits[(x + offset_x, y + offset_y,
                    box_width, box_height)] = .5 * float(evaluation["shape_fit"]) + \
                    .5 * float(evaluation["size_fit"])

            # Nearby same-colour fragments can form any described object shape.
            # Pair gates use relative component scale and local distance; the
            # descriptor evaluator then validates the combined geometry.
            if shape in SHAPES and len(eligible_fragments) > 1:
                parent = {row[0]: row[0] for row in eligible_fragments}
                by_index = {row[0]: row for row in eligible_fragments}
                source_component_bounds = {}
                if source_geometry_mask is not None and (scale_x != 1.0 or
                        scale_y != 1.0):
                    bounds_cache = geometry_cache.setdefault(
                        "source_component_bounds", {})
                    bounds_cache_key = (int(offset_x), int(offset_y),
                        float(scale_x), float(scale_y))
                    source_component_bounds = bounds_cache.get(bounds_cache_key)
                    if source_component_bounds is None:
                        if source_component_labels is None:
                            source_component_labels = \
                                cv2.connectedComponentsWithStats(
                                    np.asarray(source_geometry_mask,
                                        dtype=np.uint8), 8)[:3]
                        source_count, source_labels, source_stats = \
                            source_component_labels
                        source_component_bounds = {}
                        for fragment_index, fragment_x, fragment_y, \
                                fragment_width, fragment_height, _area in eligible_fragments:
                            source_left = max(0, int(floor((fragment_x + offset_x) * scale_x)))
                            source_top = max(0, int(floor((fragment_y + offset_y) * scale_y)))
                            source_right = min(source_labels.shape[1], int(ceil(
                                (fragment_x + offset_x + fragment_width) * scale_x)))
                            source_bottom = min(source_labels.shape[0], int(ceil(
                                (fragment_y + offset_y + fragment_height) * scale_y)))
                            overlap = source_labels[source_top:source_bottom,
                                source_left:source_right]
                            ids, counts = np.unique(overlap[overlap > 0],
                                return_counts=True)
                            if len(ids):
                                source_id = int(ids[int(np.argmax(counts))])
                                if source_id < source_count:
                                    sx, sy, sw, sh = map(int,
                                        source_stats[source_id, :4])
                                    source_component_bounds[fragment_index] = (
                                        sx, sy, sw, sh)
                        bounds_cache[bounds_cache_key] = source_component_bounds

                def root(index):
                    while parent[index] != index:
                        parent[index] = parent[parent[index]]
                        index = parent[index]
                    return index

                def union(first, second):
                    first_root, second_root = root(first), root(second)
                    if first_root != second_root:
                        parent[max(first_root, second_root)] = min(first_root,
                            second_root)

                cells = {}
                cell_size = 16
                for index, x, y, box_width, box_height, area in eligible_fragments:
                    source_box = source_component_bounds.get(index,
                        (int(round((x + offset_x) * scale_x)),
                         int(round((y + offset_y) * scale_y)),
                         max(1, int(round(box_width * scale_x))),
                         max(1, int(round(box_height * scale_y)))))
                    source_box_width, source_box_height = source_box[2:]
                    component_aspect = min(source_box_width, source_box_height) / max(
                        1.0, max(source_box_width, source_box_height))
                    margin_source = (max(3.0, .50 * min(source_box_width,
                        source_box_height))
                        if shape == "round" and component_aspect <= .55 else
                        max(3.0, .10 * min(source_box_width, source_box_height)))
                    margin_x = margin_source / scale_x
                    margin_y = margin_source / scale_y
                    pair_search_margin_source = max(4.0,
                        .50 * hypot(source_box_width, source_box_height)) + \
                        2.0 * max(scale_x, scale_y)
                    query_margin_x = margin_x + pair_search_margin_source / scale_x
                    query_margin_y = margin_y + pair_search_margin_source / scale_y
                    min_cell_x = floor((x - query_margin_x) / cell_size)
                    max_cell_x = floor((x + box_width + query_margin_x) / cell_size)
                    min_cell_y = floor((y - query_margin_y) / cell_size)
                    max_cell_y = floor((y + box_height + query_margin_y) / cell_size)
                    nearby = set()
                    for cell_x in range(min_cell_x, max_cell_x + 1):
                        for cell_y in range(min_cell_y, max_cell_y + 1):
                            nearby.update(cells.get((cell_x, cell_y), ()))
                    for other_index in sorted(nearby):
                        _, ox, oy, ow, oh, _ = by_index[other_index]
                        other_source_box = source_component_bounds.get(other_index,
                            (int(round((ox + offset_x) * scale_x)),
                             int(round((oy + offset_y) * scale_y)),
                             max(1, int(round(ow * scale_x))),
                             max(1, int(round(oh * scale_y)))))
                        first_width_source, first_height_source = source_box[2:]
                        other_width_source, other_height_source = other_source_box[2:]
                        first_scale = max(first_width_source, first_height_source)
                        other_scale = max(other_width_source, other_height_source)
                        if max(first_scale, other_scale) / max(1.0,
                                min(first_scale, other_scale)) > 2.5:
                            continue
                        gap_x = max(0, other_source_box[0] - (source_box[0] +
                                source_box[2]), source_box[0] -
                                (other_source_box[0] + other_source_box[2]))
                        gap_y = max(0, other_source_box[1] - (source_box[1] +
                                source_box[3]), source_box[1] -
                                (other_source_box[1] + other_source_box[3]))
                        pair_scale = min(hypot(first_width_source,
                            first_height_source), hypot(other_width_source,
                            other_height_source))
                        paired_slender_fragments = (shape == "round" and
                            min(first_width_source, first_height_source) /
                                max(first_width_source, first_height_source, 1) <= .55 and
                            min(other_width_source, other_height_source) /
                                max(other_width_source, other_height_source, 1) <= .55)
                        gap_limit = max(4.0,
                            (.50 if paired_slender_fragments else .45) *
                            pair_scale) + 2.0
                        if hypot(gap_x, gap_y) > gap_limit:
                            continue
                        # Pairwise grouping only establishes spatial continuity.
                        # Apply descriptor size and shape once to the completed
                        # group, since an intermediate pair may still be small.
                        union(index, other_index)
                    for cell_x in range(min_cell_x, max_cell_x + 1):
                        for cell_y in range(min_cell_y, max_cell_y + 1):
                            cells.setdefault((cell_x, cell_y), set()).add(index)

                groups = {}
                for fragment in eligible_fragments:
                    groups.setdefault(root(fragment[0]), []).append(fragment)
                grouped_fragment_boxes = set()
                for group in groups.values():
                    if len(group) < 2:
                        continue
                    if shape == "round" and len(group) == 2:
                        # Two complete nearby round objects are more likely to
                        # be neighbours than fragments. Two partial contours
                        # remain eligible to reconstruct one round object.
                        complete_rounds = True
                        for fragment in group:
                            features = geometry_cache.get(fragment[0])
                            if features is None:
                                fragment_x, fragment_y, fragment_width, \
                                    fragment_height = fragment[1:5]
                                fragment_mask = (labels[
                                    fragment_y:fragment_y + fragment_height,
                                    fragment_x:fragment_x + fragment_width] ==
                                    fragment[0]).astype(np.uint8)
                                source_fragment_bbox = (
                                    int(round((fragment_x + offset_x) * scale_x)),
                                    int(round((fragment_y + offset_y) * scale_y)),
                                    max(1, int(round(fragment_width * scale_x))),
                                    max(1, int(round(fragment_height * scale_y))))
                                features = source_geometry(fragment_mask,
                                    source_fragment_bbox)
                                geometry_cache[fragment[0]] = features
                            circularity, corners, fill = features[:3]
                            aspect = features[3] if len(features) > 3 else 0.0
                            complete_rounds &= (circularity >= .72 and
                                corners >= 8 and fill >= .50 and aspect >= .80)
                        if complete_rounds:
                            continue
                    left = min(row[1] for row in group)
                    top = min(row[2] for row in group)
                    right = max(row[1] + row[3] for row in group)
                    bottom = max(row[2] + row[4] for row in group)
                    box_width, box_height = right - left, bottom - top
                    size_fit = self._size_fit(size, box_width * scale_x,
                        box_height * scale_y, source_width, source_height, shape)
                    if size_fit < .50:
                        continue
                    pixels = np.zeros((box_height, box_width), dtype=np.uint8)
                    for index, x, y, fragment_width, fragment_height, _area in group:
                        fragment_labels = labels[y:y + fragment_height,
                            x:x + fragment_width] == index
                        view = pixels[y - top:y - top + fragment_height,
                            x - left:x - left + fragment_width]
                        view[fragment_labels] = 1
                    grouped_bbox = (left + offset_x, top + offset_y,
                        box_width, box_height)
                    source_grouped_bbox = (int(round(grouped_bbox[0] * scale_x)),
                        int(round(grouped_bbox[1] * scale_y)),
                        max(1, int(round(grouped_bbox[2] * scale_x))),
                        max(1, int(round(grouped_bbox[3] * scale_y)))
                    )
                    shape_features = source_geometry(pixels,
                        source_grouped_bbox)
                    # PCA over separated fragments can report a narrower
                    # principal-axis ratio than the combined object's extent.
                    # Group compatibility uses the union geometry's aspect;
                    # circularity, fill and contour count still reject sparse
                    # or unrelated neighbours.
                    if (shape == "round" and all(
                            min(row[3], row[4]) / max(row[3], row[4], 1) <= .55
                            for row in group)):
                        source_group_width = box_width * scale_x
                        source_group_height = box_height * scale_y
                        group_extent_aspect = min(source_group_width,
                            source_group_height) / max(1.0,
                                max(source_group_width, source_group_height))
                        shape_features = (*shape_features[:3],
                            float(group_extent_aspect), *shape_features[4:])
                    evaluation = self._evaluate_descriptor_geometry(descriptor,
                        source_grouped_bbox, (source_height, source_width), shape_features,
                        size_fit=size_fit)
                    if not evaluation["accepted"]:
                        continue
                    area = sum(row[5] for row in group)
                    confidence = float(evaluation["confidence"])
                    individual_descriptor_fit = max((candidate_descriptor_fits.get(
                        candidate[4], 0.0)
                        for candidate in candidates
                        if candidate[4] in {(row[1] + offset_x, row[2] + offset_y,
                                row[3], row[4]) for row in group}), default=0.0)
                    grouped_descriptor_fit = .5 * float(evaluation["shape_fit"]) + \
                        .5 * float(evaluation["size_fit"])
                    if grouped_descriptor_fit <= individual_descriptor_fit + .01:
                        continue
                    points = np.column_stack(np.nonzero(pixels))
                    if grouped_components is not None:
                        member_ids = []
                        member_extraction_refs = []
                        for fragment in group:
                            registry_row = (registry_rows.get(fragment[0])
                                if registry_rows is not None else None)
                            if registry_row is not None:
                                if registry_row.get("component_id") is not None:
                                    member_ids.append(registry_row["component_id"])
                                if registry_row.get("extraction_key") is not None:
                                    member_extraction_refs.append(
                                        registry_row["extraction_key"])
                        grouped_components[grouped_bbox] = {
                            "area": area,
                            "member_component_ids": tuple(member_ids),
                            "member_extraction_refs": tuple(member_extraction_refs),
                            "shape_features": shape_features,
                        }
                    grouped_fragment_boxes.update((row[1], row[2], row[3], row[4])
                        for row in group)
                    candidates.append(((float(left + points[:, 1].mean() + offset_x),
                        float(top + points[:, 0].mean() + offset_y)),
                        max(box_width, box_height), area, confidence,
                        grouped_bbox))
                    candidate_descriptor_fits[grouped_bbox] = grouped_descriptor_fit
                if grouped_fragment_boxes:
                    candidates = [row for row in candidates if not any(
                        row[4] == (x + offset_x, y + offset_y, box_width, box_height)
                        for x, y, box_width, box_height in grouped_fragment_boxes)]
        if profile is not None:
            profile["component_label_count"] = label_count
            profile["shape_size_validation_ms"] = shape_size_validation_ms
        return candidates

    def detect(self, bgr, descriptor, *, hsv=None, now=None,
               operation_timings_ms=None, component_cache=None,
               template_mask_cache=None, appearance_cache=None,
               template_gray_cache=None, include_appearance_signature=True,
               pipeline_profile=None, profile_stage="p03",
               incremental=True, observation_id=None,
               minimum_component_area_px=MIN_COMPONENT_AREA_PX,
               coordinate_scale=1.0, _registry_population=False, track=True,
               source_frame_context=None, source_hsv=None,
               associate_lightweight=False, component_ids=None):
        if (not isinstance(descriptor, (tuple, list)) or len(descriptor) != 3 or
                descriptor[0] not in COLOURS or
                descriptor[1] is not None and descriptor[1] not in SHAPES or
                descriptor[2] is not None and descriptor[2] not in SIZES):
            raise ValueError("invalid visual object descriptor")
        colour, shape, size = descriptor
        component_cache_was_supplied = component_cache is not None
        component_cache = {} if component_cache is None else component_cache
        template_mask_cache = ({} if template_mask_cache is None else
            template_mask_cache)
        appearance_cache = {} if appearance_cache is None else appearance_cache
        template_gray_cache = ({} if template_gray_cache is None else
            template_gray_cache)
        hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV) if hsv is None else hsv
        if isinstance(coordinate_scale, (tuple, list)):
            source_scale_x, source_scale_y = map(float, coordinate_scale)
        else:
            source_scale_x = source_scale_y = float(coordinate_scale)
        if source_scale_x <= 0.0 or source_scale_y <= 0.0:
            raise ValueError("coordinate_scale values must be positive")
        source_scale = max(source_scale_x, source_scale_y)
        self._component_association_frame_dimensions = (
            max(1, int(round(bgr.shape[1] * source_scale_x))),
            max(1, int(round(bgr.shape[0] * source_scale_y))))
        if now is None:
            now = (self._last_timestamp + 1 / 30 if self._last_timestamp is not None
                   else monotonic())
        now = float(now)
        expiration_token = (("id", str(observation_id))
            if observation_id is not None else ("timestamp", now))
        if expiration_token != self._last_registry_expiration_token:
            self._expire_component_registry(now)
            self._last_registry_expiration_token = expiration_token
        self._clear_observation_scoped_caches(expiration_token)
        self._last_timestamp = now
        descriptor = tuple(descriptor)
        coordinate_scale_pair = (source_scale_x, source_scale_y)
        registered_components = {}
        # Establish the frame context before any registry-backed fast return so
        # all paths advance the same incremental stream and provenance state.
        use_source_context = (colour == "gray" and source_frame_context is not None)
        entry_frame_context = (source_frame_context if use_source_context
            else self._prepare_incremental_frame(bgr, now, observation_id))
        if not component_cache_was_supplied:
            component_cache = entry_frame_context.setdefault(
                "component_extraction_cache", {})
        if coordinate_scale_pair == (1.0, 1.0):
            entry_frame_context.setdefault("source_hsv", hsv)
        if source_hsv is None and use_source_context:
            source_hsv = entry_frame_context.get("source_hsv")
        frame_fingerprint = self._source_frame_fingerprint(bgr,
            entry_frame_context, representation=("source" if
                coordinate_scale_pair == (1.0, 1.0) else "resized"))
        observation_token = (now, str(observation_id)
            if observation_id is not None else None)
        current_id = (str(observation_id) if observation_id is not None else None)
        registry_observation_token = (observation_token,
            entry_frame_context["frame_context_id"])
        if (shape is not None or size is not None) and shape != "elongated":
            registered_view = self._registered_descriptor_view(bgr, descriptor,
                now=now, observation_id=observation_id,
                appearance_cache=appearance_cache,
                template_mask_cache=template_mask_cache,
                template_gray_cache=template_gray_cache,
                include_appearance_signature=include_appearance_signature,
                pipeline_profile=pipeline_profile, profile_stage=profile_stage,
                operation_timings_ms=operation_timings_ms,
                frame_context_id=entry_frame_context["frame_context_id"],
                coordinate_scale=coordinate_scale_pair,
                source_hsv=hsv if coordinate_scale_pair == (1.0, 1.0) else source_hsv)
            fragment_grouping_possible = bool(registered_view is not None and
                shape in SHAPES and size is not None and
                self._registered_components_may_group(colour, now, observation_id))
            if registered_view is not None and not fragment_grouping_possible:
                return registered_view
        detector_started_at = perf_counter() if pipeline_profile is not None else None
        detector_profile = ({"descriptor": list(descriptor), "colour": colour,
            "component_cache_hit": False, "component_label_count": 0,
            "candidate_count_before_template": 0, "candidate_count": 0,
            "total_duration_ms": 0.0,
            "incremental_mode": "full_frame", "changed_region_count": 0,
            "reused_candidate_count": 0, "incremental_fallback_reason": None,
            "colour_segmentation_ms": 0.0, "component_extraction_ms": 0.0,
            "descriptor_filter_ms": 0.0, "shape_size_validation_ms": 0.0,
            "appearance_feature_ms": 0.0, "appearance_similarity_ms": 0.0,
            "template_matching_ms": 0.0, "appearance_template_ms": 0.0,
            "association_ms": 0.0, "candidate_track_comparison_count": 0,
            "component_identity_matching_ms": 0.0,
            "component_identity_lookup_count": 0,
            "potential_candidate_track_pair_count": 0,
            "association_reused_candidate_count": 0,
            "association_candidate_count": 0, "association_track_count": 0,
            "eligibility_check_count": 0, "track_history_lookup_count": 0,
            "track_history_lookup_avoided_count": 0,
            "cost_calculation_count": 0, "eligibility_check_ms": 0.0,
            "track_history_lookup_ms": 0.0, "cost_calculation_ms": 0.0,
            "assignment_preparation_ms": 0.0}
            if pipeline_profile is not None else None)
        hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV) if hsv is None else hsv
        height, width = hsv.shape[:2]
        view_key = self._view_key(descriptor, bgr, coordinate_scale_pair)
        tracking_key = self._tracking_key(descriptor, bgr,
            coordinate_scale_pair)
        frame_context = (entry_frame_context if incremental else
            {**entry_frame_context, "previous_observation_id": None,
                "previous_frame": None, "regions": (), "full_frame": True,
                "reason": "incremental_disabled_for_call", "changed_fraction": 1.0})
        gray_foreground_mask = None
        if colour == "gray":
            gray_source_hsv = hsv if source_hsv is None else source_hsv
            source_gray_mask = self._gray_foreground_mask(entry_frame_context,
                gray_source_hsv)
            gray_foreground_mask = self._gray_mask_for_resolution(
                entry_frame_context, source_gray_mask, width, height)
        source_geometry_mask = None
        source_component_labels = None
        if (shape is not None and coordinate_scale_pair != (1.0, 1.0) and
                source_hsv is not None and
                source_hsv.shape[:2] == (int(round(height * source_scale_y)),
                    int(round(width * source_scale_x)))):
            source_geometry_key = (frame_fingerprint,
                "source_geometry_mask", colour, tuple(source_hsv.shape),
                source_hsv.dtype.str)
            source_geometry_components = component_cache.get(source_geometry_key)
            if source_geometry_components is None:
                if colour == "gray":
                    source_geometry_colour_mask = source_gray_mask
                    source_geometry_components = self._connected_colour_components(
                        source_hsv, colour, colour_mask=source_geometry_colour_mask)
                else:
                    source_geometry_components = self._connected_colour_components(
                        source_hsv, colour)
                component_cache[source_geometry_key] = source_geometry_components
            source_geometry_mask = source_geometry_components[5]
            if source_geometry_components[1] is not None:
                source_component_labels = (int(source_geometry_components[1]),
                    source_geometry_components[2], source_geometry_components[3])
        previous_candidate_cache = (self._previous_component_view(view_key)
            if incremental else None)
        same_observation_frame = (previous_candidate_cache is not None and
            previous_candidate_cache["observation_id"] == now and
            previous_candidate_cache.get("frame_identity") == id(bgr) and
            previous_candidate_cache.get("coordinate_scale") ==
                (source_scale_x, source_scale_y) and
            previous_candidate_cache.get("frame_context_id") ==
                frame_context["frame_context_id"] and
            previous_candidate_cache.get("source_observation_id") ==
                (str(observation_id) if observation_id is not None else None))
        same_observation_cache = (same_observation_frame and
            (not track or previous_candidate_cache.get("tracking_ready", True)) and
            (not (associate_lightweight and not track) or
                previous_candidate_cache.get(
                    "lightweight_association_ready") is True))
        prior_observation_cache = (previous_candidate_cache is not None and
            previous_candidate_cache["observation_id"] ==
                frame_context["previous_observation_id"] and
            previous_candidate_cache.get("frame_identity") ==
                frame_context.get("previous_frame_identity"))
        frame_token = expiration_token
        if self._component_frame_token != frame_token:
            self._component_frame_token = frame_token
            self._component_ids_by_frame_bbox = {}
            self._component_boxes_by_frame_id = {}
            self._registered_component_spatial_cache = {}
            self._component_memory_match_cache.clear()
            self._component_prediction_radius_cache.clear()
        if same_observation_cache and previous_candidate_cache.get("objects") is not None:
            current = list(previous_candidate_cache["objects"])
            if shape is None and size is None:
                self._component_registry_observation_by_colour[colour] = \
                    registry_observation_token
                self._component_registry_source_fingerprint[colour] = \
                    self._source_frame_fingerprint(bgr, entry_frame_context,
                        representation=("source" if coordinate_scale_pair ==
                            (1.0, 1.0) else "resized"))
            if detector_profile is not None:
                detector_profile.update({"incremental_mode": "same_observation_reuse",
                    "reused_candidate_count": len(current),
                    "candidate_count": len(current),
                    "total_duration_ms": (perf_counter() - detector_started_at) * 1000.0})
                p06_profile = {"descriptor": list(descriptor),
                    "candidate_count": len(current), "track_count": 0,
                    "eligible_pair_count": 0, "spatial_query_ms": 0.0,
                    "spatial_query_result_count": 0,
                    "spatial_query_group_count": 0, "local_matching_ms": 0.0,
                    "local_matching_edge_count": 0, "local_matching_count": 0,
                    "association_algorithm": "same_observation_cache"}
                pipeline_profile.setdefault("p06_calls", []).append(p06_profile)
                pipeline_profile.setdefault(f"{profile_stage}_calls", []).append(
                    detector_profile)
            return current
        can_increment = (incremental and (same_observation_frame or
            (self.incremental_detection_enabled and not frame_context["full_frame"] and
                prior_observation_cache))
            )
        regions = ()
        if (can_increment and previous_candidate_cache is not None and
                not same_observation_cache):
            region_result = self._shared_incremental_regions(frame_context, colour,
                width, height, coordinate_scale_pair, current_hsv=hsv,
                source_hsv=source_hsv)
            regions = region_result["regions"]
            if regions is None:
                can_increment = False
                regions = ()
                if detector_profile is not None:
                    detector_profile["incremental_fallback_reason"] = \
                        region_result["fallback_reason"]
        reused_appearance = {}
        candidates = []
        grouped_component_data = {}
        use_cached_candidates = False
        unchanged_candidate_reuse = False
        if can_increment and previous_candidate_cache is not None:
            if same_observation_cache or not regions:
                candidates = list(previous_candidate_cache["candidates"])
                reused_appearance = dict(previous_candidate_cache["appearance"])
                use_cached_candidates = True
                unchanged_candidate_reuse = not same_observation_cache
                if detector_profile is not None:
                    detector_profile["incremental_mode"] = "unchanged_reuse"
                    detector_profile["reused_candidate_count"] = len(candidates)
            else:
                prior_rows = previous_candidate_cache["candidates"]
                old_appearance = previous_candidate_cache["appearance"]
                old_origins = previous_candidate_cache.get("origins", {})
                if sum(box[2] * box[3] for box in regions) > width * height * .45:
                    can_increment = False
                    if detector_profile is not None:
                        detector_profile["incremental_fallback_reason"] = \
                            "candidate_region_expansion_too_large"
                if not can_increment:
                    prior_rows = ()
                for row in prior_rows:
                    if not any(self._boxes_intersect(row[4], region) for region in regions):
                        candidates.append(row)
                        if row[4] in old_appearance:
                            reused_appearance[row[4]] = old_appearance[row[4]]
                candidate_origins = {row[4]: old_origins.get(row[4], {
                    "source_observation_id": previous_candidate_cache.get(
                        "source_observation_id"),
                    "detected_at": previous_candidate_cache.get("detected_at")})
                    for row in candidates}
                component_sets = []
                local_profiles = []
                local_edges_touch = False
                full_kernel_size = min(7, max(3,
                    round(min(width, height) / 150) | 1))
                for region in regions if can_increment else ():
                    x, y, region_width, region_height = region
                    region_key = (frame_fingerprint,
                        "changed_region", colour, tuple(hsv.shape), hsv.dtype.str,
                        region)
                    local_components = (component_cache.get(region_key)
                        if component_cache is not None else None)
                    local_profile = {} if detector_profile is not None else None
                    if local_components is None:
                        region_mask = (gray_foreground_mask[
                            y:y + region_height, x:x + region_width]
                            if gray_foreground_mask is not None else None)
                        component_kwargs = {"profile": local_profile,
                            "kernel_size_override": full_kernel_size}
                        if region_mask is not None:
                            component_kwargs["colour_mask"] = region_mask
                        local_components = self._connected_colour_components(
                            hsv[y:y + region_height, x:x + region_width], colour,
                            **component_kwargs)
                        if component_cache is not None:
                            component_cache[region_key] = local_components
                    elif local_profile is not None:
                        local_profile["colour_segmentation_ms"] = 0.0
                        local_profile["component_extraction_ms"] = 0.0
                        local_profile["component_label_count"] = max(
                            0, int(local_components[1]) - 1)
                    if detector_profile is not None and local_profile is not None:
                        local_profiles.append(local_profile)
                    local_width, local_height = region_width, region_height
                    for component_index in range(1, local_components[1]):
                        cx, cy, cw, ch, area = map(int,
                            local_components[3][component_index])
                        if (area >= max(int(minimum_component_area_px),
                                int(width * height * MIN_COMPONENT_AREA_FRACTION)) and
                                ((cx == 0 and x > 0) or (cy == 0 and y > 0) or
                                    (cx + cw >= local_width and
                                        x + region_width < width) or
                                    (cy + ch >= local_height and
                                        y + region_height < height))):
                            local_edges_touch = True
                            break
                    component_sets.append((local_components, x, y))
                    if local_edges_touch:
                        break
                if local_edges_touch:
                    can_increment = False
                    candidates = []
                    reused_appearance = {}
                    if detector_profile is not None:
                        detector_profile["incremental_fallback_reason"] = \
                            "component_touches_changed_region_edge"
                elif can_increment:
                    filter_started_at = perf_counter() if detector_profile is not None else None
                    local_profile = ({} if detector_profile is not None else None)
                    minimum = max(int(minimum_component_area_px),
                        int(width * height * MIN_COMPONENT_AREA_FRACTION))
                    registered_components = self._register_component_sets(
                        component_sets, colour, width, height, minimum,
                        coordinate_scale_pair, now, observation_id, frame_context,
                        bgr)
                    candidates.extend(self._filter_component_sets(component_sets,
                        descriptor, width, height, minimum, profile=local_profile,
                        registered_components=registered_components,
                        grouped_components=grouped_component_data,
                        source_dimensions=(int(round(width * source_scale_x)),
                            int(round(height * source_scale_y))),
                        coordinate_scale=coordinate_scale_pair,
                        source_geometry_mask=source_geometry_mask,
                        source_component_labels=source_component_labels,
                        calculate_shape_features=(track or shape is not None or
                            size is not None)))
                    for row in candidates:
                        candidate_origins.setdefault(row[4], {
                            "source_observation_id": observation_id,
                            "detected_at": now})
                    if detector_profile is not None:
                        detector_profile["descriptor_filter_ms"] = (
                            perf_counter() - filter_started_at) * 1000.0
                        detector_profile["incremental_mode"] = "changed_regions"
                        detector_profile["changed_region_count"] = len(regions)
                        detector_profile["reused_candidate_count"] = len(
                            previous_candidate_cache["candidates"]) - sum(
                                any(self._boxes_intersect(row[4], region)
                                    for region in regions)
                                for row in previous_candidate_cache["candidates"])
                        for field in ("colour_segmentation_ms",
                                "component_extraction_ms"):
                            detector_profile[field] = detector_profile.get(field, 0.0) + sum(
                                float(row.get(field, 0.0)) for row in local_profiles)
                        if local_profile is not None:
                            detector_profile["descriptor_filter_ms"] = float(
                                local_profile.get("descriptor_filter_ms", 0.0))
                            detector_profile["shape_size_validation_ms"] = float(
                                local_profile.get("shape_size_validation_ms", 0.0))
                            detector_profile["component_label_count"] = sum(
                                int(row.get("component_label_count", 0))
                                for row in local_profiles)
        if not can_increment:
            cache_key = (frame_fingerprint, "full_frame", colour,
                tuple(hsv.shape), hsv.dtype.str)
            components = (component_cache.get(cache_key)
                if component_cache is not None else None)
            if components is None:
                if detector_profile is None:
                    components = (self._connected_colour_components(hsv, colour)
                        if gray_foreground_mask is None else
                        self._connected_colour_components(hsv, colour,
                            colour_mask=gray_foreground_mask))
                else:
                    component_profile = {}
                    component_kwargs = {"profile": component_profile}
                    if gray_foreground_mask is not None:
                        component_kwargs["colour_mask"] = gray_foreground_mask
                    components = self._connected_colour_components(hsv, colour,
                        **component_kwargs)
                    detector_profile.update(component_profile)
                if component_cache is not None:
                    component_cache[cache_key] = components
            elif detector_profile is not None:
                detector_profile["component_cache_hit"] = True
                detector_profile["component_label_count"] = max(
                    0, int(components[1]) - 1)
            minimum = max(int(minimum_component_area_px),
                int(width * height * MIN_COMPONENT_AREA_FRACTION))
            component_sets = ((components, 0, 0),)
            registered_components = self._register_component_sets(component_sets,
                colour, width, height, minimum, coordinate_scale_pair, now,
                observation_id, frame_context, bgr)
            filter_profile = ({} if detector_profile is not None else None)
            filter_started_at = perf_counter() if detector_profile is not None else None
            candidates = self._filter_component_sets(component_sets,
                descriptor, width, height, minimum, profile=filter_profile,
                registered_components=registered_components,
                grouped_components=grouped_component_data,
                source_dimensions=(int(round(width * source_scale_x)),
                    int(round(height * source_scale_y))),
                coordinate_scale=coordinate_scale_pair,
                source_geometry_mask=source_geometry_mask,
                source_component_labels=source_component_labels,
                calculate_shape_features=(track or shape is not None or
                    size is not None))
            candidate_origins = {row[4]: {"source_observation_id": observation_id,
                "detected_at": now} for row in candidates}
            if detector_profile is not None and filter_profile is not None:
                detector_profile["descriptor_filter_ms"] = (
                    perf_counter() - filter_started_at) * 1000.0
                detector_profile["descriptor_filter_ms"] = float(
                    filter_profile.get("descriptor_filter_ms", 0.0))
                detector_profile["shape_size_validation_ms"] = float(
                    filter_profile.get("shape_size_validation_ms", 0.0))
                detector_profile["component_label_count"] = int(
                    filter_profile.get("component_label_count", 0))
                detector_profile["candidate_count_before_template"] = len(candidates)
                if detector_profile["incremental_fallback_reason"] is None:
                    detector_profile["incremental_fallback_reason"] = frame_context["reason"]
        if detector_profile is not None and not use_cached_candidates:
            detector_profile["candidate_count_before_template"] = len(candidates)
        kernel_size = min(7, max(3, round(min(width, height) / 150) | 1))
        if not use_cached_candidates:
            candidates.sort(key=lambda row: -row[2])
            component_merge_started_at = (perf_counter()
                if operation_timings_ms is not None else None)
            merged = self._merge_components(candidates, kernel_size)
            if component_merge_started_at is not None:
                operation_timings_ms["component_merge_ms"] = (
                    operation_timings_ms.get("component_merge_ms", 0.0) +
                    (perf_counter() - component_merge_started_at) * 1000.0)
            template_started_at = perf_counter() if detector_profile is not None else None
            candidates = self._template_candidates(bgr, descriptor, merged,
                hsv=hsv, colour_mask_cache=template_mask_cache,
                gray_cache=template_gray_cache, profile=detector_profile)
            if template_started_at is not None:
                detector_profile["appearance_template_ms"] = (perf_counter() -
                    template_started_at) * 1000.0
        else:
            if detector_profile is not None:
                detector_profile["appearance_template_ms"] = 0.0
        if use_cached_candidates:
            candidate_origins = previous_candidate_cache.get("origins", {})
        if component_ids is not None:
            allowed_ids = {self._resolve_component_alias(int(value))
                for value in component_ids}
            filtered_candidates = []
            filtered_origins = {}
            for row in candidates:
                x, y, box_width, box_height = row[4]
                source_bbox = (int(round(x * source_scale_x)),
                    int(round(y * source_scale_y)),
                    max(1, int(round(box_width * source_scale_x))),
                    max(1, int(round(box_height * source_scale_y))))
                component_id = self._component_ids_by_frame_bbox.get(
                    (colour, source_bbox))
                if component_id is None:
                    component_id = self._registered_component_id_for(
                        colour, source_bbox)
                if component_id is not None and self._resolve_component_alias(
                        component_id) in allowed_ids:
                    filtered_candidates.append(row)
                    filtered_origins[row[4]] = candidate_origins.get(row[4], {
                        "source_observation_id": observation_id,
                        "detected_at": now})
            candidates = filtered_candidates
            candidate_origins = filtered_origins
        if detector_profile is not None:
            detector_profile["candidate_count"] = len(candidates)
        working_candidates = tuple(candidates)
        candidate_origins_by_index = [candidate_origins.get(row[4], {
            "source_observation_id": observation_id, "detected_at": now})
            for row in working_candidates]
        if source_scale_x != 1.0 or source_scale_y != 1.0:
            source_candidates = []
            for point, _diameter, area, confidence, bbox in working_candidates:
                x, y, box_width, box_height = bbox
                source_bbox = (int(round(x * source_scale_x)),
                    int(round(y * source_scale_y)),
                    max(1, int(round(box_width * source_scale_x))),
                    max(1, int(round(box_height * source_scale_y))))
                source_candidates.append((
                    (float(point[0] * source_scale_x),
                     float(point[1] * source_scale_y)),
                    float(max(source_bbox[2], source_bbox[3])), area, confidence,
                    source_bbox))
            candidates = source_candidates
        source_frame = (bgr if (source_scale_x, source_scale_y) == (1.0, 1.0)
            else cv2.resize(bgr,
                (max(1, int(round(width * source_scale_x))),
                 max(1, int(round(height * source_scale_y)))),
                interpolation=cv2.INTER_LINEAR))
        extraction_rows = {row["extraction_key"]: row
            for rows in registered_components.values() for row in rows.values()}
        extraction_rows_by_bbox = {}
        for row in extraction_rows.values():
            extraction_rows_by_bbox.setdefault(tuple(row["bbox"]), row)
        if track:
            selected = {}
            candidate_only = []
            for index, candidate in enumerate(candidates):
                working_bbox = working_candidates[index][4]
                grouped_data = grouped_component_data.get(working_bbox)
                if grouped_data is not None:
                    for extraction_key in grouped_data.get(
                            "member_extraction_refs", ()):
                        if extraction_key in extraction_rows:
                            selected[extraction_key] = extraction_rows[extraction_key]
                    continue
                source_bbox = tuple(map(int, candidate[4]))
                row = extraction_rows_by_bbox.get(source_bbox)
                if row is None:
                    candidate_only.append((source_bbox, int(candidate[2])))
                else:
                    selected[row["extraction_key"]] = row
            selected_items = list(selected.items())
            entries = [(colour, tuple(row["bbox"]),
                int(row["record"]["pixel_area"]), "colour")
                for _key, row in selected_items]
            entries.extend((colour, bbox, area, "colour")
                for bbox, area in candidate_only)
            assigned_ids = self._associate_physical_component_batch(entries,
                now=now, observation_id=observation_id)
            for (_key, row), component_id in zip(selected_items, assigned_ids):
                extraction_attributes = dict(row["record"].get(
                    "visual_attributes") or {})
                record = self._register_physical_component(colour, row["bbox"],
                    area=int(row["record"]["pixel_area"]), now=now,
                    observation_id=observation_id,
                    assigned_component_id=component_id,
                    frame_context_id=frame_context["frame_context_id"])
                if extraction_attributes:
                    record["visual_attributes"] = {**record.get(
                        "visual_attributes", {}), **extraction_attributes}
                record["extraction_reference"] = row["extraction_reference"]
                row["component_id"], row["record"] = component_id, record
                self.lightweight_component_records.pop(row["extraction_key"], None)
            for (bbox, area), component_id in zip(candidate_only,
                    assigned_ids[len(selected_items):]):
                self._register_physical_component(colour, bbox, area=area,
                    now=now, observation_id=observation_id,
                    assigned_component_id=component_id,
                    frame_context_id=frame_context["frame_context_id"])
            for grouped_data in grouped_component_data.values():
                grouped_data["member_component_ids"] = tuple(sorted(set(
                    extraction_rows[key]["component_id"] for key in
                    grouped_data.get("member_extraction_refs", ())
                    if key in extraction_rows and
                    extraction_rows[key].get("component_id") is not None)))
            self._refresh_environment_regions(colour, now, observation_id)
        self._component_registry_observation_by_colour[colour] = \
            registry_observation_token
        self._component_registry_source_fingerprint[colour] = \
            self._source_frame_fingerprint(bgr, entry_frame_context,
                representation=("source" if coordinate_scale_pair ==
                    (1.0, 1.0) else "resized"))
        if not track:
            lightweight = []
            current_id = str(observation_id) if observation_id is not None else None
            promoted_records = {}
            if associate_lightweight and candidates:
                selected_rows = []
                candidate_rows = []
                extraction_rows = {row["extraction_key"]: row
                    for rows in registered_components.values()
                    for row in rows.values()}
                extraction_rows_by_bbox = {}
                for row in extraction_rows.values():
                    extraction_rows_by_bbox.setdefault(tuple(row["bbox"]), row)
                candidate_only = []
                for point, diameter, area, confidence, bbox in candidates:
                    source_bbox = tuple(map(int, bbox))
                    row = extraction_rows_by_bbox.get(source_bbox)
                    if row is None:
                        candidate_only.append((source_bbox, int(area)))
                        candidate_rows.append((source_bbox, None))
                    else:
                        selected_rows.append(row)
                        candidate_rows.append((source_bbox, row))
                entries = [(colour, tuple(row["bbox"]),
                    int(row["record"]["pixel_area"]), "colour")
                    for row in selected_rows]
                entries.extend((colour, bbox, area, "colour")
                    for bbox, area in candidate_only)
                assigned_ids = self._associate_physical_component_batch(entries,
                    now=now, observation_id=observation_id)
                row_ids = {}
                for row, component_id in zip(selected_rows, assigned_ids):
                    record = self._register_physical_component(colour,
                        row["bbox"], area=int(row["record"]["pixel_area"]),
                        now=now, observation_id=observation_id,
                        assigned_component_id=component_id,
                        frame_context_id=entry_frame_context["frame_context_id"],
                        lightweight_registration=True)
                    row_ids[row["extraction_key"]] = int(component_id)
                for row, component_id in zip(candidate_only,
                        assigned_ids[len(selected_rows):]):
                    bbox, area = row
                    record = self._register_physical_component(colour, bbox,
                        area=area, now=now, observation_id=observation_id,
                        assigned_component_id=component_id,
                        frame_context_id=entry_frame_context["frame_context_id"],
                        lightweight_registration=True)
                    row_ids[bbox] = int(component_id)
                for bbox, row in candidate_rows:
                    if row is not None:
                        promoted_records[bbox] = self.component_memory.get(
                            row_ids[row["extraction_key"]])
                    else:
                        promoted_records[bbox] = self.component_memory.get(
                            row_ids[bbox])
            for index, (point, diameter, area, confidence, bbox) in enumerate(candidates):
                source_bbox = tuple(map(int, bbox))
                record = promoted_records.get(source_bbox)
                component_id = (int(record["component_id"]) if record is not None
                    else None)
                displacement = None
                start_timestamp = end_timestamp = None
                if record is not None:
                    displacement = record.get("lightweight_displacement")
                    start_timestamp = record.get(
                        "lightweight_displacement_start_at")
                    end_timestamp = record.get("lightweight_displacement_end_at")
                    if record.get("lightweight_observation_id") != current_id and \
                            current_id is not None:
                        displacement = None
                        start_timestamp = end_timestamp = None
                lightweight.append(Object(-(index + 1), tuple(map(float, point)),
                    float(diameter), float(confidence), displacement,
                    bbox=source_bbox,
                    displacement_start_at=start_timestamp,
                    displacement_end_at=end_timestamp,
                    component_id=component_id, observation_id=current_id,
                    source_observation_id=current_id, detected_at=float(now)))
            cache_token = (float(now), id(bgr), current_id,
                (source_scale_x, source_scale_y))
            lightweight_association_ready = bool(associate_lightweight and
                all(item.component_id is not None for item in lightweight))
            lightweight_metadata = dict(
                self._incremental_view_metadata.get(view_key) or {})
            lightweight_metadata.update({
                "cache_token": cache_token, "observation_id": float(now),
                "observation_token": frame_context.get("observation_token"),
                "frame_identity": id(bgr), "frame_context_id": int(
                    frame_context["frame_context_id"]),
                "coordinate_scale": (source_scale_x, source_scale_y),
                "source_observation_id": current_id, "detected_at": float(now),
                "component_ids": tuple(item.component_id for item in lightweight
                    if item.component_id is not None),
                "lightweight_objects": tuple(lightweight),
                "lightweight_association_ready": lightweight_association_ready,
                "lightweight_displacement_intervals": tuple(
                    (item.component_id, item.displacement_start_at,
                        item.displacement_end_at)
                    for item in lightweight if item.component_id is not None)})
            lightweight_metadata["tracking_ready"] = False
            self._incremental_view_metadata[view_key] = lightweight_metadata
            self._component_registry_observation_by_colour[colour] = \
                registry_observation_token
            self._component_registry_source_fingerprint[colour] = \
                self._source_frame_fingerprint(bgr, entry_frame_context,
                    representation=("source" if coordinate_scale_pair ==
                        (1.0, 1.0) else "resized"))
            if detector_profile is not None:
                detector_profile.update({"tracking_skipped": True,
                    "lightweight_component_count": len(lightweight),
                    "candidate_count": len(lightweight),
                    "total_duration_ms": (perf_counter() - detector_started_at) * 1000.0})
                pipeline_profile.setdefault(f"{profile_stage}_calls", []).append(
                    detector_profile)
            return lightweight
        # Fingerprint only descriptor-accepted candidates. Rejected colour
        # components remain lightweight records and are promoted if a later
        # descriptor or motion-discovery stage needs them.
        for working_row in working_candidates:
            x, y, box_width, box_height = working_row[4]
            source_bbox = (int(round(x * source_scale_x)),
                int(round(y * source_scale_y)),
                max(1, int(round(box_width * source_scale_x))),
                max(1, int(round(box_height * source_scale_y))))
            component_id = self._component_ids_by_frame_bbox.get(
                (colour, source_bbox))
            if component_id is None:
                component_id = self._registered_component_id_for(colour, source_bbox)
            record = self.component_memory.get(component_id)
            if record is None or record.get("component_kind") == "group":
                continue
            fingerprint = self._visual_fingerprint(source_frame, source_bbox)
            if record.get("visual_fingerprint") != fingerprint:
                record["visual_revision"] = int(record.get("visual_revision", 0)) + 1
                record.pop("descriptor_evaluations", None)
                record["visual_fingerprint"] = fingerprint
        registered_objects = {}
        has_current_physical_object = any(
            (record := self.component_memory.get(
                self._component_ids_by_frame_bbox.get((colour,
                    tuple(map(int, candidate[4])))))) is not None and
            isinstance(record.get("physical_object"), Object) and
            (record.get("physical_observation_id") == current_id
                if current_id is not None else
                record.get("physical_observation_timestamp") is not None and
                float(record["physical_observation_timestamp"]) == float(now))
            for candidate in candidates)
        source_appearance_hsv = hsv if coordinate_scale_pair == (1.0, 1.0) else source_hsv
        source_appearance_gray = template_gray_cache.get(id(source_frame))
        if shape is not None or size is not None or has_current_physical_object:
            registered_objects = self._reuse_registered_tracking(bgr, descriptor,
                candidates, now=now, observation_id=observation_id,
                appearance_cache=appearance_cache,
                include_appearance_signature=include_appearance_signature,
                frame_context_id=entry_frame_context["frame_context_id"],
                coordinate_scale=coordinate_scale_pair, source_bgr=source_frame,
                source_hsv=source_appearance_hsv, source_gray=source_appearance_gray)
        if registered_objects:
            for index, item in tuple(registered_objects.items()):
                origin = candidate_origins_by_index[index]
                source_observation_id = origin.get("source_observation_id")
                reused = (source_observation_id is not None and
                    current_id is not None and
                    str(source_observation_id) != current_id)
                if reused:
                    registered_objects[index] = replace(item,
                        source_observation_id=str(source_observation_id),
                        detected_at=float(origin.get("detected_at", now)),
                        reused_unchanged=True)
            if len(registered_objects) == len(candidates):
                shared_objects = [registered_objects[index]
                    for index in range(len(candidates))]
                if detector_profile is not None:
                    detector_profile.update({
                        "candidate_count": len(shared_objects),
                        "total_duration_ms": (perf_counter() -
                            detector_started_at) * 1000.0,
                        "incremental_mode": (detector_profile.get(
                            "incremental_mode") if detector_profile.get(
                                "incremental_mode") in {"changed_regions",
                                    "unchanged_reuse"} else
                            "shared_component_registry"),
                        "reused_candidate_count": len(shared_objects),
                        "association_ms": 0.0,
                        "component_identity_matching_ms": 0.0,
                        "component_identity_lookup_count": 0,
                        "candidate_track_comparison_count": 0,
                        "potential_candidate_track_pair_count": 0,
                        "association_reused_candidate_count": len(shared_objects),
                        "association_candidate_count": 0,
                        "association_track_count": 0,
                        "eligible_pair_count": 0})
                    pipeline_profile.setdefault(
                        f"{profile_stage}_calls", []).append(detector_profile)
                if pipeline_profile is not None:
                    incremental_mode = detector_profile.get("incremental_mode")
                    association_algorithm = (
                        "unchanged_track_identity_reuse"
                        if incremental_mode == "unchanged_reuse" else
                        "shared_component_registry")
                    pipeline_profile.setdefault("p06_calls", []).append({
                        "descriptor": list(descriptor),
                        "candidate_count": len(shared_objects), "track_count": 0,
                        "eligible_pair_count": 0, "spatial_query_ms": 0.0,
                        "spatial_query_result_count": 0,
                        "spatial_query_group_count": 0, "local_matching_ms": 0.0,
                        "local_matching_edge_count": 0, "local_matching_count": 0,
                        "association_algorithm": association_algorithm})
                cache_token = (float(now), id(bgr), current_id,
                    (source_scale_x, source_scale_y))
                for index, item in enumerate(shared_objects):
                    record = self.component_memory.get(item.component_id)
                    if record is not None:
                        record.setdefault("detector_views", {})[view_key] = {
                            "cache_token": cache_token,
                            "candidate": working_candidates[index],
                            "appearance": (item.appearance_similarity,
                                item.appearance_signature),
                            "origin": candidate_origins_by_index[index],
                            "object": item}
                self._incremental_view_metadata[view_key] = {
                    "cache_token": cache_token, "observation_id": float(now),
                    "observation_token": frame_context.get("observation_token"),
                    "frame_identity": id(bgr), "frame_context_id": int(
                        frame_context["frame_context_id"]),
                    "source_observation_id": current_id, "detected_at": float(now),
                    "coordinate_scale": (source_scale_x, source_scale_y),
                    "component_ids": tuple(item.component_id for item in shared_objects),
                    "tracking_ready": True}
                if shape is None and size is None:
                    self._component_registry_tracking_by_colour[colour] = \
                        registry_observation_token
                return shared_objects
        reused_appearance_by_bbox = reused_appearance
        association_started_at = (perf_counter()
            if operation_timings_ms is not None or detector_profile is not None else None)
        states = self._states.setdefault(tracking_key, {})
        candidate_registered_ids = {}
        candidate_physical_status = {}
        for index, candidate in enumerate(candidates):
            candidate_bbox = tuple(map(int, candidate[4]))
            component_id = self._component_ids_by_frame_bbox.get(
                (colour, candidate_bbox))
            if component_id is None:
                component_id = self._registered_component_id_for(colour,
                    candidate_bbox)
            if component_id is None:
                continue
            component_id = self._resolve_component_alias(component_id)
            candidate_registered_ids[index] = component_id
            record = self.component_memory.get(component_id, {})
            physical_object = record.get("physical_object")
            physical_object_exists = isinstance(physical_object, Object)
            physical_observation_matches = (
                record.get("physical_observation_id") == current_id
                if current_id is not None else
                record.get("physical_observation_timestamp") is not None and
                float(record["physical_observation_timestamp"]) == float(now))
            physical_frame_context_matches = (
                record.get("physical_frame_context_id") ==
                int(entry_frame_context["frame_context_id"]))
            candidate_physical_status[index] = (record,
                physical_object_exists, physical_observation_matches,
                physical_frame_context_matches)
            physical_state = record.get("tracking_state")
            if physical_state is None:
                point, diameter, _area, confidence, bbox = candidate
                physical_state = _TrackState(int(component_id),
                    np.asarray((*point, 0.0, 0.0), dtype=float).reshape(4, 1),
                    np.diag((9.0 * source_scale ** 2,
                        9.0 * source_scale ** 2,
                        10_000.0 * source_scale ** 2,
                        10_000.0 * source_scale ** 2)), now, now,
                    tuple(map(float, point)), float(diameter), float(confidence),
                    tuple(map(int, bbox)))
                record["tracking_state"] = physical_state
            if physical_state is not None:
                states.setdefault(physical_state.identifier, physical_state)
        same_observation_state_ids = {id(record.get("tracking_state"))
            for record, has_physical_object, same_observation, _same_context
            in candidate_physical_status.values()
            if has_physical_object and same_observation and
            record.get("tracking_state") is not None}
        for identifier, state in tuple(states.items()):
            if id(state) not in same_observation_state_ids:
                state.predict(now)
        previous = tuple(states.values())
        if detector_profile is not None:
            detector_profile["track_count"] = len(previous)
        limit = .09 * max(width, height)
        candidate_edges = [[] for _ in candidates]
        if appearance_cache is None:
            appearance_cache = {}
        appearance_data = [None] * len(candidates)
        appearance_ready = [False] * len(candidates)
        for candidate_index, candidate in enumerate(candidates):
            cached_appearance = reused_appearance_by_bbox.get(
                working_candidates[candidate_index][4])
            if cached_appearance is not None:
                appearance_data[candidate_index] = cached_appearance
                appearance_ready[candidate_index] = True
        descriptor_examples = self.appearance_templates.get(descriptor, ())
        history_started_at = perf_counter() if detector_profile is not None else None
        track_examples_by_index = [self.track_appearance_templates.get(
            (descriptor, state.identifier), descriptor_examples) for state in previous]
        has_track_examples = any(track_examples_by_index)
        if history_started_at is not None:
            detector_profile["track_history_lookup_ms"] += (
                perf_counter() - history_started_at) * 1000.0
            detector_profile["track_history_lookup_count"] = len(previous)

        def appearance_for(index):
            if not appearance_ready[index]:
                needs_features = bool(descriptor_examples or has_track_examples)
                x, y, w, h = working_candidates[index][4]
                source_bbox = (round(x * source_scale_x), round(y * source_scale_y),
                    max(1, round(w * source_scale_x)), max(1, round(h * source_scale_y)))
                appearance_data[index] = self._appearance_data(source_frame, source_bbox,
                    appearance_cache, profile=detector_profile, include_features=needs_features,
                    hsv=source_appearance_hsv, gray=source_appearance_gray)
                appearance_ready[index] = True
            return appearance_data[index]

        associated = {}
        matched = set()
        direct_objects = dict(registered_objects)
        for index, item in direct_objects.items():
            state = self.component_memory.get(item.component_id, {}).get(
                "tracking_state")
            if state is not None:
                associated[index] = state
                matched.add(state.identifier)
        state_by_identity = {state.identifier: state for state in previous}
        for index, component_id in candidate_registered_ids.items():
            if index in associated:
                continue
            physical_state = self.component_memory.get(component_id, {}).get(
                "tracking_state")
            if physical_state is not None and physical_state.identifier in state_by_identity:
                state = state_by_identity[physical_state.identifier]
                associated[index] = state
                matched.add(state.identifier)
        unchanged_track_reuse = False
        if unchanged_candidate_reuse and previous_candidate_cache is not None:
            cached_objects = previous_candidate_cache.get("objects", ())
            if len(cached_objects) == len(candidates):
                for index, cached_object in enumerate(cached_objects):
                    state = states.get(cached_object.id)
                    if state is None:
                        break
                    associated[index] = state
                    matched.add(state.identifier)
                else:
                    unchanged_track_reuse = True
            if not unchanged_track_reuse:
                associated.clear()
                matched.clear()
        elif (can_increment and previous_candidate_cache is not None and regions and
                previous_candidate_cache.get("objects")):
            cached_by_bbox = {}
            for cached_row, cached_object in zip(
                    previous_candidate_cache.get("candidates", ()),
                    previous_candidate_cache.get("objects", ())):
                cached_by_bbox[tuple(cached_row[4])] = cached_object
            for index, row in enumerate(candidates):
                bbox = tuple(row[4])
                if any(self._boxes_intersect(bbox, region) for region in regions):
                    continue
                cached_object = cached_by_bbox.get(bbox)
                state = states.get(cached_object.id) if cached_object is not None else None
                if state is not None:
                    associated[index] = state
                    matched.add(state.identifier)
            unchanged_track_reuse = len(associated) == len(candidates)
        reused_candidate_indices = set(associated)
        available_track_indices = [index for index, state in enumerate(previous)
            if state.identifier not in matched]
        association_candidate_indices = [index for index in range(len(candidates))
            if index not in reused_candidate_indices]

        appearance_started_at = perf_counter() if detector_profile is not None else None
        appearance_scores = [self._appearance_similarity(
            appearance_for(index)[0], descriptor_examples)
            for index in range(len(candidates))] if descriptor_examples else [
                None] * len(candidates)
        if appearance_started_at is not None:
            detector_profile["appearance_similarity_ms"] += (perf_counter() -
                appearance_started_at) * 1000.0
        if association_candidate_indices and available_track_indices:
            spatial_query_started_at = perf_counter() if detector_profile is not None else None
            predicted_points = [tuple(float(value) for value in state.state[:2, 0])
                for state in previous]
            track_slacks = [min(16.0, state.missed * 4.0 +
                .15 * hypot(state.state[2, 0] / source_scale_x,
                    state.state[3, 0] / source_scale_y)) for state in previous]
            group_count = min(8, max(1, (len(available_track_indices) + 127) // 128))
            ordered_tracks = sorted(available_track_indices, key=lambda track_index: (
                previous[track_index].size,
                track_slacks[track_index], track_index))
            group_width = max(1, (len(ordered_tracks) + group_count - 1) // group_count)
            spatial_groups = []
            for start in range(0, len(ordered_tracks), group_width):
                track_indices = ordered_tracks[start:start + group_width]
                maximum_track_size = max(previous[i].size / source_scale
                    for i in track_indices)
                maximum_prediction_slack = max(track_slacks[i] for i in track_indices)
                spatial_groups.append((track_indices,
                    cKDTree([predicted_points[i] for i in track_indices]),
                    maximum_track_size, maximum_prediction_slack))
            spatial_query_results = 0
            candidate_points = np.asarray([candidates[index][0]
                for index in association_candidate_indices], dtype=float)
            candidate_diameters = [candidates[index][1]
                for index in association_candidate_indices]
            comparisons = 0
            eligibility_checks = 0
            cost_calculations = 0
            for track_indices, spatial_index, maximum_track_size, maximum_prediction_slack in spatial_groups:
                # Batch each group's candidate queries. The per-candidate radius
                # remains a conservative upper bound; exact track gates below
                # still define the eligible graph.
                radii = np.asarray([source_scale * (
                    max(14.0, min(limit,
                    1.5 * (working_candidates[index][1] + maximum_track_size) +
                        12.0)) + maximum_prediction_slack)
                    for index in association_candidate_indices],
                    dtype=float)
                nearby_by_candidate = spatial_index.query_ball_point(
                    candidate_points, radii)
                for query_index, nearby_tracks in enumerate(nearby_by_candidate):
                    index = association_candidate_indices[query_index]
                    spatial_query_results += len(nearby_tracks)
                    comparisons += len(nearby_tracks)
                    point = candidates[index][0]
                    diameter = candidates[index][1]
                    for local_track_index in nearby_tracks:
                        eligibility_started_at = (perf_counter()
                            if detector_profile is not None else None)
                        eligibility_checks += 1
                        track_index = track_indices[local_track_index]
                        state = previous[track_index]
                        predicted = predicted_points[track_index]
                        delta_x = point[0] - predicted[0]
                        delta_y = point[1] - predicted[1]
                        size_ratio = diameter / max(1.0, state.size)
                        x, y, box_width, box_height = candidates[index][4]
                        tx, ty, track_width, track_height = state.bbox
                        intersection = max(0, min(x + box_width,
                            tx + track_width) - max(x, tx)) * max(0,
                            min(y + box_height, ty + track_height) - max(y, ty))
                        union = box_width * box_height + track_width * track_height - intersection
                        overlap = intersection / union if union > 0 else 0.0
                        local_limit = max(14.0, min(limit,
                            1.5 * (working_candidates[index][1] +
                                state.size / source_scale) + 12.0))
                        exact_radius = local_limit + track_slacks[track_index]
                        normalized_x = delta_x / source_scale_x
                        normalized_y = delta_y / source_scale_y
                        near = (normalized_x * normalized_x +
                            normalized_y * normalized_y <= exact_radius * exact_radius)
                        eligible = ((near or overlap >= .05) and
                            .30 <= size_ratio <= 3.0)
                        if eligibility_started_at is not None:
                            detector_profile["eligibility_check_ms"] += (
                                perf_counter() - eligibility_started_at) * 1000.0
                        if not eligible:
                            continue
                        cost_started_at = (perf_counter()
                            if detector_profile is not None else None)
                        distance = hypot(normalized_x, normalized_y)
                        size_error = abs(np.log(max(1e-6, size_ratio)))
                        track_examples = track_examples_by_index[track_index]
                        similarity_started_at = (perf_counter()
                            if detector_profile is not None else None)
                        appearance = self._appearance_similarity(
                            appearance_for(index)[0] if track_examples else None,
                            track_examples)
                        if similarity_started_at is not None:
                            detector_profile["appearance_similarity_ms"] += (
                                perf_counter() - similarity_started_at) * 1000.0
                        appearance_penalty = ((1.0 - appearance) * 30.0
                            if appearance is not None else 0.0)
                        cost = (distance + 100.0 * size_error + appearance_penalty -
                            8.0 * overlap + state.identifier * 1e-9 + index * 1e-10)
                        candidate_edges[index].append((track_index, cost))
                        cost_calculations += 1
                        if cost_started_at is not None:
                            detector_profile["cost_calculation_ms"] += (
                                perf_counter() - cost_started_at) * 1000.0
            if detector_profile is not None:
                detector_profile["candidate_track_comparison_count"] = comparisons
                detector_profile["potential_candidate_track_pair_count"] = (
                    len(association_candidate_indices) * len(available_track_indices))
                detector_profile["eligibility_check_count"] = eligibility_checks
                detector_profile["cost_calculation_count"] = cost_calculations
                detector_profile["association_reused_candidate_count"] = len(
                    reused_candidate_indices)
                detector_profile["association_candidate_count"] = len(
                    association_candidate_indices)
                detector_profile["association_track_count"] = len(
                    available_track_indices)
                detector_profile["track_history_lookup_avoided_count"] = max(
                    0, cost_calculations - len(previous))
            if spatial_query_started_at is not None:
                detector_profile["spatial_query_ms"] = (perf_counter() -
                    spatial_query_started_at) * 1000.0
                detector_profile["spatial_query_result_count"] = spatial_query_results
                detector_profile["spatial_query_group_count"] = len(spatial_groups)
        elif detector_profile is not None:
            detector_profile["spatial_query_ms"] = 0.0
            detector_profile["potential_candidate_track_pair_count"] = 0
            detector_profile["association_reused_candidate_count"] = len(
                reused_candidate_indices)
            detector_profile["association_candidate_count"] = len(
                association_candidate_indices)
            detector_profile["association_track_count"] = len(
                available_track_indices)
        if include_appearance_signature:
            for index in range(len(candidates)):
                appearance_for(index)
        p06_profile = ({"spatial_query_ms": float(detector_profile.get(
            "spatial_query_ms", 0.0)),
            "spatial_query_result_count": int(detector_profile.get(
                "spatial_query_result_count", 0)),
            "spatial_query_group_count": int(detector_profile.get(
                "spatial_query_group_count", 0)), "local_matching_ms": 0.0,
            "local_matching_edge_count": 0, "local_matching_count": 0}
            if detector_profile is not None else None)
        if unchanged_track_reuse:
            if p06_profile is not None:
                p06_profile["association_algorithm"] = \
                    "unchanged_track_identity_reuse"
        else:
            for index, track_index in self._local_assignment(
                    candidate_edges, profile=p06_profile).items():
                state = previous[track_index]
                associated[index] = state
                matched.add(state.identifier)
        if detector_profile is not None:
            detector_profile["spatial_query_result_count"] = int(p06_profile.get(
                "spatial_query_result_count", 0))
            detector_profile["assignment_preparation_ms"] = (
                float(p06_profile.get("local_matching_ms", 0.0)))
        current = []
        for index, (point, diameter, area, confidence, bbox) in enumerate(candidates):
            if index in direct_objects:
                current.append(direct_objects[index])
                continue
            state = associated.get(index)
            physical_status = candidate_physical_status.get(index)
            if physical_status is not None:
                physical_record, has_physical_object, same_observation, \
                    same_frame_context = physical_status
                authoritative_state = physical_record.get("tracking_state")
                if (has_physical_object and same_observation and
                        authoritative_state is not None):
                    state = authoritative_state
                    associated[index] = state
            similarity = appearance_scores[index]
            if similarity is not None:
                confidence = min(.99, max(.05, .55 * confidence + .45 * similarity))
            if state is None:
                component_id_hint = candidate_registered_ids.get(index)
                identifier = (int(component_id_hint) if component_id_hint is not None
                    and int(component_id_hint) not in states else next(self.ids))
                if identifier < 0 or identifier < self._last_identifier:
                    identifier = next(self.ids)
                self._last_identifier = max(self._last_identifier, identifier)
                state = _TrackState(identifier,
                    np.asarray((*point, 0.0, 0.0), dtype=float).reshape(4, 1),
                    np.diag((9.0 * source_scale ** 2,
                        9.0 * source_scale ** 2,
                        10_000.0 * source_scale ** 2,
                        10_000.0 * source_scale ** 2)), now, now,
                    tuple(map(float, point)), float(diameter), float(confidence),
                    tuple(int(value) for value in bbox),
                    process_noise=25.0 * source_scale ** 2,
                    measurement_noise=9.0 * source_scale ** 2,
                    confidence_size_floor=18.0 * source_scale)
                provisional_record = self.component_memory.get(
                    candidate_registered_ids.get(index), {})
                provisional_delta = provisional_record.get(
                    "lightweight_displacement")
                provisional_start = provisional_record.get(
                    "lightweight_displacement_start_at")
                provisional_end = provisional_record.get(
                    "lightweight_displacement_end_at")
                provisional_current = (
                    provisional_record.get("lightweight_observation_id") ==
                        current_id if current_id is not None else
                    provisional_record.get("lightweight_observation_timestamp") is not None
                        and float(provisional_record[
                            "lightweight_observation_timestamp"]) == float(now))
                if (provisional_current and provisional_delta is not None and
                        provisional_start is not None and provisional_end is not None and
                        float(provisional_end) > float(provisional_start)):
                    elapsed = float(provisional_end) - float(provisional_start)
                    state.state[2, 0] = float(provisional_delta[0]) / elapsed
                    state.state[3, 0] = float(provisional_delta[1]) / elapsed
                states[identifier] = state
                matched.add(identifier)
                delta = None
                displacement_start_at = None
                displacement_end_at = None
            elif (physical_status is not None and
                    physical_status[1] and physical_status[2]):
                authoritative = physical_status[0]["physical_object"]
                delta = authoritative.displacement
                displacement_start_at = authoritative.displacement_start_at
                displacement_end_at = authoritative.displacement_end_at
            elif float(state.last_observed_at) == float(now):
                # The physical registry or another descriptor view already
                # updated this shared component during this observation.
                delta = None
                displacement_start_at = None
                displacement_end_at = None
            else:
                displacement_start_at = state.last_observed_at
                delta = tuple(a - b for a, b in
                    zip(point, state.last_observed_point))
                state.update(point, diameter,
                    min(.99, confidence + (.04 if area >= 12 else 0.0)), now, bbox)
                displacement_end_at = now
            signature = (appearance_data[index][1]
                if include_appearance_signature else None)
            component_identity_started_at = (perf_counter()
                if detector_profile is not None else None)
            grouped_data = grouped_component_data.get(
                working_candidates[index][4])
            if grouped_data is not None:
                x, y, box_width, box_height = bbox
                visual_bbox = (int(round(x / source_scale_x)),
                    int(round(y / source_scale_y)),
                    max(1, int(round(box_width / source_scale_x))),
                    max(1, int(round(box_height / source_scale_y))))
                component_id, _group_record = self._component_group_id_for(
                    descriptor, state.identifier, bbox,
                    area=int(round(grouped_data["area"] * source_scale_x *
                        source_scale_y)),
                    shape_features=grouped_data["shape_features"],
                    member_ids=grouped_data["member_component_ids"], now=now,
                    observation_id=observation_id,
                    visual_fingerprint=self._visual_fingerprint(bgr,
                        visual_bbox))
            else:
                component_id = self._component_id_for(descriptor,
                    state.identifier, bbox, now=now,
                    observation_id=observation_id)
            if delta is None:
                registered_record = self.component_memory.get(component_id, {})
                provisional_delta = registered_record.get(
                    "lightweight_displacement")
                provisional_start = registered_record.get(
                    "lightweight_displacement_start_at")
                provisional_end = registered_record.get(
                    "lightweight_displacement_end_at")
                provisional_current = (
                    registered_record.get("lightweight_observation_id") ==
                        current_id if current_id is not None else
                    registered_record.get("lightweight_observation_timestamp") is not None
                        and float(registered_record[
                            "lightweight_observation_timestamp"]) == float(now))
                if (provisional_current and provisional_delta is not None and
                        provisional_end is not None and
                        abs(float(provisional_end) - float(now)) <= 1e-6 and
                        not (physical_status is not None and
                            physical_status[1] and physical_status[2])):
                    delta = tuple(map(float, provisional_delta))
                    displacement_start_at = (float(provisional_start)
                        if provisional_start is not None else None)
                    displacement_end_at = float(provisional_end)
                registered_start = registered_record.get(
                    "registered_displacement_start_at")
                registered_end = registered_record.get(
                    "registered_displacement_end_at")
                registered_delta = registered_record.get("registered_displacement")
                if (delta is None and registered_delta is not None and registered_end is not None and
                        abs(float(registered_end) - float(now)) <= 1e-6):
                    delta = tuple(map(float, registered_delta))
                    displacement_start_at = (float(registered_start)
                        if registered_start is not None else None)
                    displacement_end_at = float(registered_end)
            if component_identity_started_at is not None:
                detector_profile["component_identity_matching_ms"] += (
                    perf_counter() - component_identity_started_at) * 1000.0
                detector_profile["component_identity_lookup_count"] += 1
            origin = candidate_origins_by_index[index]
            source_observation_id = origin.get("source_observation_id")
            detected_at = origin.get("detected_at", now)
            current_observation_id = (str(observation_id)
                if observation_id is not None else None)
            reused_unchanged = (source_observation_id is not None and
                (current_observation_id is None or
                    str(source_observation_id) != current_observation_id))
            current_object = replace(state.as_object(delta, measured_point=point,
                appearance_similarity=similarity,
                displacement_start_at=displacement_start_at,
                displacement_end_at=displacement_end_at), detector_provenance=descriptor,
                appearance_signature=signature, component_id=component_id,
                observation_id=current_observation_id,
                source_observation_id=(str(source_observation_id)
                    if source_observation_id is not None else current_observation_id),
                detected_at=float(detected_at), reused_unchanged=reused_unchanged)
            record = self.component_memory.setdefault(component_id, {
                "component_id": component_id,
                "bbox": tuple(int(value) for value in bbox),
                "colour": colour,
                "descriptor": tuple(descriptor) if descriptor is not None else None,
                "llm_descriptor": None,
                "descriptors": (),
                "first_seen_observation": (current_observation_id or now),
                "last_seen_observation": now,
                "last_seen_observation_id": current_observation_id,
                "source_observation_id": current_object.source_observation_id,
                "detected_at": current_object.detected_at,
                "semantics": {},
            })
            has_physical_object = isinstance(record.get("physical_object"), Object)
            physical_observation_matches = (
                record.get("physical_observation_id") == current_observation_id
                if current_observation_id is not None else
                record.get("physical_observation_timestamp") is not None and
                float(record["physical_observation_timestamp"]) == float(now))
            physical_frame_context_matches = (
                record.get("physical_frame_context_id") ==
                int(entry_frame_context["frame_context_id"]))
            seen_descriptors = list(record.get("descriptors", ()))
            if not _registry_population and tuple(descriptor) not in seen_descriptors:
                seen_descriptors.append(tuple(descriptor))
            record.update({"bbox": tuple(int(value) for value in bbox),
                "colour": colour, "descriptors": tuple(seen_descriptors),
                "lightweight": False,
                "last_seen_observation": now,
                "last_seen_observation_id": current_observation_id,
                "source_observation_id": current_object.source_observation_id,
                "detected_at": current_object.detected_at,
                "reused_unchanged": reused_unchanged})
            if record.get("descriptor") is None and not _registry_population:
                record["descriptor"] = tuple(descriptor)
            if not _registry_population:
                record.setdefault("descriptor_last_seen", {})[
                    tuple(descriptor)] = float(now)
            if not has_physical_object or not physical_observation_matches:
                record["tracking_state"] = state
                record["physical_object"] = current_object
                record["physical_frame_context_id"] = int(
                    entry_frame_context["frame_context_id"])
                record["physical_observation_id"] = current_observation_id
                record["physical_observation_timestamp"] = float(now)
            elif not physical_frame_context_matches:
                # A changed frame representation for the same observation
                # refreshes geometry without advancing movement or tracker
                # evidence a second time.
                authoritative = record["physical_object"]
                state = record.get("tracking_state") or state
                if state is not None:
                    state.state[0, 0], state.state[1, 0] = map(float, point)
                    state.last_observed_point = tuple(map(float, point))
                    state.bbox = tuple(map(int, bbox))
                    state.size = float(diameter)
                    state.confidence = float(confidence)
                    record["tracking_state"] = state
                refreshed = replace(authoritative, point=tuple(map(float, point)),
                    bbox=tuple(map(int, bbox)), size=float(diameter),
                    confidence=float(confidence), component_id=int(component_id),
                    observation_id=current_observation_id,
                    source_observation_id=current_object.source_observation_id,
                    detected_at=float(detected_at),
                    reused_unchanged=reused_unchanged)
                record["physical_object"] = refreshed
                record["physical_frame_context_id"] = int(
                    entry_frame_context["frame_context_id"])
                current_object = replace(refreshed, confidence=confidence,
                    appearance_similarity=similarity,
                    detector_provenance=descriptor,
                    appearance_signature=signature)
            else:
                # Same physical observation and frame context: the existing
                # object owns movement fields; this view adds only descriptor
                # specific metadata.
                authoritative = record["physical_object"]
                if record.get("tracking_state") is None:
                    record["tracking_state"] = state
                current_object = replace(authoritative,
                    appearance_similarity=similarity,
                    detector_provenance=descriptor,
                    appearance_signature=signature)
            cache_token = (now, id(bgr), current_observation_id,
                (source_scale_x, source_scale_y))
            record.setdefault("detector_views", {})[view_key] = {
                "cache_token": cache_token,
                "candidate": working_candidates[index],
                "appearance": appearance_data[index],
                "origin": candidate_origins_by_index[index],
                "object": current_object,
            }
            current.append(current_object)
        if incremental:
            cache_token = (now, id(bgr),
                str(observation_id) if observation_id is not None else None,
                (source_scale_x, source_scale_y))
            self._incremental_view_metadata[view_key] = {
                "cache_token": cache_token,
                "observation_id": now,
                "observation_token": frame_context.get("observation_token"),
                "frame_identity": id(bgr),
                "frame_context_id": int(frame_context["frame_context_id"]),
                "coordinate_scale": (source_scale_x, source_scale_y),
                "source_observation_id": (str(observation_id)
                    if observation_id is not None else None),
                "detected_at": now,
                "component_ids": tuple(item.component_id for item in current),
                "tracking_ready": True,
            }
        dormant = {}
        for identifier, state in tuple(states.items()):
            if identifier not in matched and state.missed < self.max_missed_observations:
                state.missed += 1
                state.age += 1
                if now - state.last_observed_at <= self.max_dormant_seconds:
                    displacement = tuple(a - b for a, b in
                        zip(state.state[:2, 0], state.last_observed_point))
                    dormant[identifier] = (state.as_object(displacement), state.missed)
        self.tracks[tracking_key] = current
        self.dormant[tracking_key] = dormant
        self._component_registry_observation_by_colour[colour] = \
            registry_observation_token
        self._component_registry_source_fingerprint[colour] = \
            self._source_frame_fingerprint(bgr, entry_frame_context,
                representation=("source" if coordinate_scale_pair ==
                    (1.0, 1.0) else "resized"))
        if shape is None and size is None:
            self._component_registry_tracking_by_colour[colour] = \
                registry_observation_token
        if association_started_at is not None and operation_timings_ms is not None:
            operation_timings_ms["candidate_association_ms"] = (
                operation_timings_ms.get("candidate_association_ms", 0.0) +
                (perf_counter() - association_started_at) * 1000.0)
        if detector_profile is not None:
            detector_profile["eligible_pair_count"] = sum(
                len(edges) for edges in candidate_edges)
            detector_profile["association_ms"] = (perf_counter() -
                association_started_at) * 1000.0 if association_started_at is not None else 0.0
            detector_profile["total_duration_ms"] = (perf_counter() -
                detector_started_at) * 1000.0
            p06_profile.update({"descriptor": list(descriptor),
                "candidate_count": len(candidates), "track_count": len(previous),
                "association_candidate_count": len(association_candidate_indices),
                "association_reused_candidate_count": len(reused_candidate_indices),
                "association_track_count": len(available_track_indices),
                "eligible_pair_count": sum(len(edges) for edges in candidate_edges),
                "spatial_query_result_count": int(detector_profile.get(
                    "spatial_query_result_count", 0)),
                "spatial_query_group_count": int(detector_profile.get(
                    "spatial_query_group_count", 0)),
                "association_algorithm": ("unchanged_track_identity_reuse"
                    if unchanged_track_reuse else
                    "partial_unchanged_track_identity_reuse"
                    if reused_candidate_indices else
                    "deterministic_local_matching")})
            pipeline_profile.setdefault("p06_calls", []).append(p06_profile)
            pipeline_profile.setdefault(f"{profile_stage}_calls", []).append(detector_profile)
        return current
